"""Deterministic consolidated DTCG Design Tokens JSON builder for Personal Design System.

Merges the 11 modular DTCG source files across primitive, semantic, and component
layers into a single consolidated JSON bundle at build/tokens/tokens.json (or a
validated --output path), preserving DTCG structure, metadata, and token aliases
without including theme configurations.
"""

import argparse
import copy
import json
import os
import re
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from validate_primitives import load_json_strict

ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / "build"
DEFAULT_OUTPUT_PATH = BUILD_DIR / "tokens" / "tokens.json"

GENERATED_FILE_MODE = 0o644
GENERATED_DIR_MODE = 0o755

ROOT_GROUPS = (
    "primitive",
    "semantic",
    "component",
)

SOURCE_GROUPS = (
    (
        "primitive",
        (
            "tokens/primitives/color.json",
            "tokens/primitives/spacing.json",
            "tokens/primitives/typography.json",
        ),
    ),
    (
        "semantic",
        (
            "tokens/semantic/color.json",
            "tokens/semantic/dimension.json",
            "tokens/semantic/typography.json",
        ),
    ),
    (
        "component",
        (
            "tokens/components/button.json",
            "tokens/components/checkbox.json",
            "tokens/components/input.json",
            "tokens/components/select.json",
            "tokens/components/textarea.json",
        ),
    ),
)

DTCG_ALIAS_PATTERN = re.compile(r"^\{([^{}]+)\}$")


def apply_permissions(path, mode):
    if os.name == "nt":
        return
    try:
        os.chmod(path, mode)
    except NotImplementedError:
        return
    except OSError as error:
        raise OSError(
            f"Failed to set permissions {oct(mode)} on '{path}': {error}"
        ) from error


def format_path(path_parts):
    return ".".join(path_parts) if path_parts else "<root>"


def format_source_label(path, repo_root=ROOT):
    path_obj = Path(path)
    try:
        return path_obj.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        return path_obj.as_posix()


def resolve_output_path(output_path=None):
    if output_path is None:
        output_path = DEFAULT_OUTPUT_PATH
    if not isinstance(output_path, (str, os.PathLike)):
        raise ValueError("Invalid --output: expected a filesystem path")

    raw = os.fspath(output_path)
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Invalid --output: path must not be empty")
    if "\x00" in raw:
        raise ValueError("Invalid --output: path contains null byte")

    target = Path(raw).expanduser().resolve()
    if target == target.parent:
        raise ValueError(
            f"Invalid --output '{target}': cannot use filesystem root"
        )

    resolved_root = ROOT.resolve()
    if target == resolved_root or target in resolved_root.parents:
        raise ValueError(
            f"Invalid --output '{target}': cannot target repository root or its ancestor"
        )

    resolved_build = resolved_root / BUILD_DIR.relative_to(ROOT)
    is_inside_root = resolved_root in target.parents
    is_inside_build = resolved_build in target.parents
    if is_inside_root and not is_inside_build:
        raise ValueError(
            f"Invalid --output '{target}': output files inside the repository "
            f"must be within '{resolved_build}'"
        )

    if target.exists() and target.is_dir():
        raise ValueError(
            f"Invalid --output '{target}': path exists and is a directory"
        )
    for ancestor in target.parents:
        if ancestor.exists() and not ancestor.is_dir():
            raise ValueError(
                f"Invalid --output '{target}': ancestor '{ancestor}' is not a directory"
            )
    return target


def save_json_atomic(path, data):
    parent = path.parent
    missing_parents = []
    current = parent
    while not current.exists():
        missing_parents.append(current)
        if current == current.parent:
            break
        current = current.parent

    parent.mkdir(parents=True, exist_ok=True)
    for created_dir in reversed(missing_parents):
        apply_permissions(created_dir, GENERATED_DIR_MODE)

    content = json.dumps(data, indent=2) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp-", suffix=".json", dir=parent)
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(content)
        apply_permissions(tmp_path, GENERATED_FILE_MODE)
        os.replace(tmp_path, path)
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


def validate_dtcg_tree_structure(node, path_parts, source_label):
    if not isinstance(node, dict):
        raise ValueError(
            f"Invalid token group node at '{format_path(path_parts)}' in "
            f"'{source_label}': expected object, got {type(node).__name__}"
        )

    non_meta_keys = [key for key in node if not key.startswith("$")]
    if "$value" in node:
        if non_meta_keys:
            raise ValueError(
                f"Malformed token node at '{format_path(path_parts)}' in "
                f"'{source_label}': defines '$value' alongside child key(s) "
                f"{', '.join(non_meta_keys)}"
            )
        return

    for key in non_meta_keys:
        validate_dtcg_tree_structure(node[key], path_parts + (key,), source_label)


def collect_tokens(node, path_parts=()):
    """Collect all DTCG token leaves as a mapping of dot-path -> token object."""
    tokens = {}
    if not isinstance(node, dict):
        return tokens

    if "$value" in node:
        tokens[format_path(path_parts)] = node
        return tokens

    for key, value in node.items():
        if key.startswith("$"):
            continue
        tokens.update(collect_tokens(value, path_parts + (key,)))
    return tokens


def _record_origins(node, path_parts, source_label, origin_map):
    origin_map[path_parts] = source_label
    if not isinstance(node, dict) or "$value" in node:
        return
    for key, value in node.items():
        child_path = path_parts + (key,)
        if key.startswith("$"):
            origin_map[child_path] = source_label
        else:
            _record_origins(value, child_path, source_label, origin_map)


def merge_token_trees(target, source, path_parts, source_label, origin_map):
    """Recursively merge a DTCG token tree into target, rejecting conflicts/duplicates."""
    for key, src_value in source.items():
        child_path = path_parts + (key,)
        location = format_path(child_path)

        if key not in target:
            target[key] = copy.deepcopy(src_value)
            if key.startswith("$"):
                origin_map[child_path] = source_label
            else:
                _record_origins(src_value, child_path, source_label, origin_map)
            continue

        existing_value = target[key]
        existing_origin = origin_map.get(child_path, "<unknown>")

        if key.startswith("$"):
            raise ValueError(
                f"Duplicate or conflicting metadata key '{key}' at '{location}': "
                f"already defined in '{existing_origin}', duplicated in '{source_label}'"
            )

        if not isinstance(existing_value, dict) or not isinstance(src_value, dict):
            raise ValueError(
                f"Conflicting definition at '{location}': "
                f"already defined in '{existing_origin}', conflicted by '{source_label}'"
            )

        existing_is_token = "$value" in existing_value
        src_is_token = "$value" in src_value

        if existing_is_token and src_is_token:
            raise ValueError(
                f"Duplicate token definition at '{location}': "
                f"already defined in '{existing_origin}', duplicated in '{source_label}'"
            )

        if existing_is_token != src_is_token:
            existing_kind = "token" if existing_is_token else "group"
            src_kind = "token" if src_is_token else "group"
            raise ValueError(
                f"Structural conflict at '{location}': "
                f"{existing_kind} in '{existing_origin}' vs {src_kind} in '{source_label}'"
            )

        merge_token_trees(
            existing_value,
            src_value,
            child_path,
            source_label,
            origin_map,
        )


def resolve_source_groups(source_groups=None, repo_root=ROOT):
    if source_groups is None:
        source_groups = SOURCE_GROUPS

    resolved = []
    seen_paths = set()
    for root_group, rel_paths in source_groups:
        if root_group not in ROOT_GROUPS:
            raise ValueError(
                f"Unsupported root group '{root_group}': "
                f"expected one of {', '.join(ROOT_GROUPS)}"
            )
        group_paths = []
        for entry in rel_paths:
            path = Path(entry)
            if not path.is_absolute():
                path = repo_root / path
            canonical = path.resolve()
            if canonical in seen_paths:
                raise ValueError(
                    f"Duplicate source file configured: '{format_source_label(canonical, repo_root)}'"
                )
            seen_paths.add(canonical)
            group_paths.append(canonical)
        resolved.append((root_group, tuple(group_paths)))

    configured_roots = tuple(group for group, _ in resolved)
    if configured_roots != ROOT_GROUPS:
        raise ValueError(
            f"Root group configuration mismatch: expected {ROOT_GROUPS}, got {configured_roots}"
        )
    return tuple(resolved)


def validate_consolidated_bundle(consolidated, source_tokens_by_group, source_token_map):
    actual_roots = tuple(consolidated.keys())
    if actual_roots != ROOT_GROUPS:
        raise ValueError(
            f"Invalid consolidated root structure: expected {ROOT_GROUPS}, got {actual_roots}"
        )

    consolidated_counts = {}
    consolidated_token_map = {}

    for root_group in ROOT_GROUPS:
        group_node = consolidated[root_group]
        if not isinstance(group_node, dict) or not group_node:
            raise ValueError(
                f"Consolidated root group '{root_group}' must be a non-empty object"
            )
        group_tokens = collect_tokens(group_node, (root_group,))
        consolidated_counts[root_group] = len(group_tokens)
        expected_group_count = source_tokens_by_group[root_group]
        if consolidated_counts[root_group] != expected_group_count:
            raise ValueError(
                f"Token count mismatch in group '{root_group}': "
                f"sources={expected_group_count}, consolidated={consolidated_counts[root_group]}"
            )
        consolidated_token_map.update(group_tokens)

    total_source_tokens = sum(source_tokens_by_group.values())
    total_consolidated_tokens = len(consolidated_token_map)
    if total_consolidated_tokens != total_source_tokens:
        raise ValueError(
            f"Total token count mismatch: "
            f"sources={total_source_tokens}, consolidated={total_consolidated_tokens}"
        )

    if set(consolidated_token_map.keys()) != set(source_token_map.keys()):
        missing = sorted(set(source_token_map.keys()) - set(consolidated_token_map.keys()))
        extra = sorted(set(consolidated_token_map.keys()) - set(source_token_map.keys()))
        raise ValueError(
            f"Consolidated token key set mismatch (missing={missing}, extra={extra})"
        )

    alias_count = 0
    for token_path, (expected_token, source_label) in source_token_map.items():
        actual_token = consolidated_token_map[token_path]
        if actual_token != expected_token:
            raise ValueError(
                f"Token preservation check failed at '{token_path}' from '{source_label}'"
            )

        value = actual_token["$value"]
        if isinstance(value, str):
            match = DTCG_ALIAS_PATTERN.fullmatch(value)
            if match:
                alias_count += 1
                target_path = match.group(1)
                if target_path not in consolidated_token_map:
                    raise ValueError(
                        f"Unresolved token alias '{value}' at '{token_path}' "
                        f"(source: '{source_label}')"
                    )

    return {
        "countsByGroup": consolidated_counts,
        "totalTokens": total_consolidated_tokens,
        "aliasCount": alias_count,
    }


def build_consolidated_tokens(output_path=None, source_groups=None, repo_root=ROOT):
    target_path = resolve_output_path(output_path)
    resolved_groups = resolve_source_groups(source_groups, repo_root=repo_root)

    consolidated = {root_group: {} for root_group in ROOT_GROUPS}
    origin_map = {}
    source_counts_by_file = []
    source_counts_by_group = {root_group: 0 for root_group in ROOT_GROUPS}
    source_token_map = {}

    for expected_root, paths in resolved_groups:
        if not paths:
            raise ValueError(
                f"No source files configured for root group '{expected_root}'"
            )
        for path in paths:
            source_label = format_source_label(path, repo_root=repo_root)
            data = load_json_strict(path)

            top_keys = tuple(data.keys())
            if top_keys != (expected_root,):
                raise ValueError(
                    f"Invalid root structure in '{source_label}': "
                    f"expected top-level key ('{expected_root}',), got {top_keys}"
                )

            group_payload = data[expected_root]
            if not isinstance(group_payload, dict) or not group_payload:
                raise ValueError(
                    f"Invalid '{expected_root}' group in '{source_label}': "
                    f"expected a non-empty object"
                )

            validate_dtcg_tree_structure(group_payload, (expected_root,), source_label)

            file_tokens = collect_tokens(group_payload, (expected_root,))
            if not file_tokens:
                raise ValueError(
                    f"Source file '{source_label}' contains zero DTCG tokens"
                )

            merge_token_trees(
                consolidated[expected_root],
                group_payload,
                (expected_root,),
                source_label,
                origin_map,
            )

            for token_path, token_obj in file_tokens.items():
                if token_path in source_token_map:
                    prev_source = source_token_map[token_path][1]
                    raise ValueError(
                        f"Duplicate token definition at '{token_path}': "
                        f"already defined in '{prev_source}', duplicated in '{source_label}'"
                    )
                source_token_map[token_path] = (copy.deepcopy(token_obj), source_label)

            file_token_count = len(file_tokens)
            source_counts_by_group[expected_root] += file_token_count
            source_counts_by_file.append({
                "group": expected_root,
                "file": source_label,
                "tokens": file_token_count,
            })

    validation = validate_consolidated_bundle(
        consolidated,
        source_counts_by_group,
        source_token_map,
    )

    save_json_atomic(target_path, consolidated)

    # Re-read the written bundle to ensure valid, duplicate-free JSON on disk.
    persisted = load_json_strict(target_path)
    if persisted != consolidated or tuple(persisted.keys()) != ROOT_GROUPS:
        raise ValueError(
            f"Post-write verification failed for '{target_path}'"
        )

    return {
        "outputPath": target_path,
        "sourceFiles": source_counts_by_file,
        "countsByGroup": validation["countsByGroup"],
        "totalTokens": validation["totalTokens"],
        "aliasCount": validation["aliasCount"],
    }


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Build deterministic consolidated DTCG Design Tokens JSON "
            "from modular primitive, semantic, and component token sources."
        )
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Path where consolidated tokens JSON is written (defaults to build/tokens/tokens.json)",
    )
    args = parser.parse_args()

    result = build_consolidated_tokens(output_path=args.output)
    output_path = result["outputPath"]
    counts = result["countsByGroup"]

    try:
        display_path = output_path.relative_to(ROOT).as_posix()
    except ValueError:
        display_path = output_path.as_posix()

    print("========== CONSOLIDATED TOKENS BUILD ==========")
    print(f"Source files merged: {len(result['sourceFiles'])}")
    print(f"Root groups:         {', '.join(ROOT_GROUPS)}")
    print(
        f"Tokens consolidated: {result['totalTokens']} "
        f"(primitive={counts['primitive']}, "
        f"semantic={counts['semantic']}, "
        f"component={counts['component']})"
    )
    print(f"Aliases preserved:   {result['aliasCount']}")
    print(f"Output file:         {display_path}")
    print("\nCONSOLIDATED TOKENS BUILD: PASS")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, TypeError, OSError) as error:
        raise SystemExit(f"TOKENS BUILD FAILED: {error}")
