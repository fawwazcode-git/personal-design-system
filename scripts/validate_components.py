import argparse
import copy
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from validate_primitives import (
    SUPPORTED_PRIMITIVE_TYPES,
    format_location,
    load_json_no_duplicates,
    record_issue,
    rel_label,
    validate_color_value,
    validate_dimension_value,
    validate_font_family_value,
    validate_font_weight_value,
    validate_metadata,
    validate_name,
    validate_number_value,
)

ROOT = Path(__file__).resolve().parents[1]
COMPONENTS_DIR = ROOT / "tokens" / "components"
SINGLE_REFERENCE_PATTERN = re.compile(r"\{([^{}]+)\}")
ANY_REFERENCE_PATTERN = re.compile(r"\{[^{}]+\}")


def discover_component_files(components_dir=COMPONENTS_DIR):
    directory = Path(components_dir)
    if not directory.exists() or not directory.is_dir():
        return []
    return sorted(directory.glob("*.json"))


def _get_tree_token_value(tree, path_parts):
    current = tree
    for part in path_parts:
        if not isinstance(current, dict) or part not in current:
            return None, False
        current = current[part]
    if isinstance(current, dict) and "$value" in current:
        return current["$value"], True
    return current, True


def _detect_reference_cycle(start_path, initial_ref, comp_refs, semantic_tree):
    visited = [start_path]
    seen = {start_path}
    current_ref = initial_ref

    while current_ref is not None:
        if current_ref in seen:
            cycle_start = visited.index(current_ref)
            return visited[cycle_start:] + [current_ref]

        visited.append(current_ref)
        seen.add(current_ref)

        if current_ref in comp_refs:
            current_ref = comp_refs[current_ref]
            continue

        if semantic_tree is not None and current_ref.startswith("semantic."):
            sem_parts = current_ref.split(".")[1:]
            value, found = _get_tree_token_value(semantic_tree, sem_parts)
            if found and isinstance(value, str):
                match = SINGLE_REFERENCE_PATTERN.fullmatch(value)
                if match:
                    current_ref = match.group(1)
                    continue

        break

    return None


def _collect_component_node(
    node,
    file_label,
    path_parts,
    inherited_type,
    issues,
    seen_token_paths,
    tokens_to_validate,
    comp_refs,
    counters,
):
    location = format_location(path_parts)
    validate_metadata(node, file_label, location, issues)

    effective_type = inherited_type
    if "$type" in node:
        declared_type = node["$type"]
        if (
            not isinstance(declared_type, str)
            or declared_type not in SUPPORTED_PRIMITIVE_TYPES
        ):
            record_issue(
                issues,
                "VAL-003",
                "HIGH",
                file_label,
                location,
                f"Invalid or unsupported $type: {declared_type!r} "
                f"(supported types: {', '.join(sorted(SUPPORTED_PRIMITIVE_TYPES))}).",
            )
            effective_type = None
        else:
            if inherited_type is not None and declared_type != inherited_type:
                record_issue(
                    issues,
                    "VAL-003",
                    "HIGH",
                    file_label,
                    location,
                    f"Declared $type '{declared_type}' conflicts with inherited group "
                    f"$type '{inherited_type}'.",
                )
            effective_type = declared_type

    is_token = "$value" in node
    child_keys = [k for k in node if not k.startswith("$")]

    if is_token:
        counters["total"] += 1
        token_issues = []

        if child_keys:
            token_issues.append((
                "VAL-002",
                "CRITICAL",
                f"Token object must not contain non-metadata child key(s): "
                f"{', '.join(child_keys)}.",
            ))

        if location in seen_token_paths:
            prev_file = seen_token_paths[location]
            token_issues.append((
                "VAL-009",
                "HIGH",
                f"Duplicate logical token path '{location}' "
                f"(already defined in {prev_file}).",
            ))
        else:
            seen_token_paths[location] = file_label

        if effective_type is None and "$type" not in node:
            token_issues.append((
                "VAL-003",
                "HIGH",
                "Component token is missing a resolvable $type "
                "(neither declared nor inherited).",
            ))

        raw_value = node["$value"]
        ref_path = None
        if isinstance(raw_value, str):
            match = SINGLE_REFERENCE_PATTERN.fullmatch(raw_value)
            if match:
                ref_path = match.group(1)
                comp_refs[location] = ref_path

        tokens_to_validate.append({
            "file": file_label,
            "pathParts": list(path_parts),
            "location": location,
            "effectiveType": effective_type,
            "rawValue": raw_value,
            "refPath": ref_path,
            "preIssues": token_issues,
        })
        return

    if not child_keys:
        if path_parts:
            record_issue(
                issues,
                "VAL-002",
                "CRITICAL",
                file_label,
                location,
                "Token or group definition is missing '$value' "
                "(and has no child definitions).",
            )
        return

    for key in child_keys:
        child = node[key]
        child_path = path_parts + [key]
        validate_name(key, file_label, child_path, issues)
        if isinstance(child, dict):
            _collect_component_node(
                child,
                file_label,
                child_path,
                effective_type,
                issues,
                seen_token_paths,
                tokens_to_validate,
                comp_refs,
                counters,
            )
        else:
            record_issue(
                issues,
                "VAL-002",
                "CRITICAL",
                file_label,
                format_location(child_path),
                f"Token or group value must be a JSON object, got {type(child).__name__}.",
            )


def _validate_resolved_value(value, expected_type, file_label, location):
    errors = []
    if expected_type == "color":
        validate_color_value(value, file_label, location, errors)
    elif expected_type == "dimension":
        validate_dimension_value(value, errors)
    elif expected_type == "fontFamily":
        validate_font_family_value(value, errors)
    elif expected_type == "fontWeight":
        validate_font_weight_value(value, errors)
    elif expected_type == "number":
        validate_number_value(value, errors)
    else:
        errors.append(f"Unsupported expected $type '{expected_type}'.")
    return errors


def load_and_validate_component_files(
    file_paths,
    semantic_contract,
    semantic_tree=None,
    raise_on_error=False,
):
    issues = []
    seen_token_paths = {}
    file_issues_map = {}
    file_counters = {}
    tokens_to_validate = []
    comp_refs = {}
    assembled_components = {}
    seen_component_namespaces = {}

    for path in file_paths:
        path = Path(path)
        label = rel_label(path)
        file_issues = []
        counters = {"total": 0, "passed": 0, "failed": 0}
        file_issues_map[label] = file_issues
        file_counters[label] = counters

        data = load_json_no_duplicates(path, label, file_issues)
        if data is None:
            continue

        top_non_meta = [k for k in data if not k.startswith("$")]
        if "component" not in data or not isinstance(data.get("component"), dict):
            record_issue(
                file_issues,
                "VAL-002",
                "CRITICAL",
                label,
                "<root>",
                "Component token file must contain a top-level 'component' object.",
            )
            continue

        extra_roots = [k for k in top_non_meta if k != "component"]
        if extra_roots:
            record_issue(
                file_issues,
                "VAL-002",
                "CRITICAL",
                label,
                "<root>",
                f"Unexpected top-level key(s) in component file: {', '.join(extra_roots)} "
                "(only 'component' is allowed).",
            )

        validate_metadata(data, label, "<root>", file_issues)

        comp_root = data["component"]
        for comp_name, comp_body in comp_root.items():
            if comp_name.startswith("$"):
                continue
            if comp_name in seen_component_namespaces:
                record_issue(
                    file_issues,
                    "VAL-009",
                    "HIGH",
                    label,
                    f"component.{comp_name}",
                    f"Duplicate component namespace 'component.{comp_name}' "
                    f"(already defined in {seen_component_namespaces[comp_name]}).",
                )
            else:
                seen_component_namespaces[comp_name] = label
                assembled_components[comp_name] = comp_body

        _collect_component_node(
            comp_root,
            label,
            ["component"],
            None,
            file_issues,
            seen_token_paths,
            tokens_to_validate,
            comp_refs,
            counters,
        )

    component_contract = {}

    for token in tokens_to_validate:
        label = token["file"]
        file_issues = file_issues_map[label]
        counters = file_counters[label]
        location = token["location"]
        effective_type = token["effectiveType"]
        raw_value = token["rawValue"]
        ref_path = token["refPath"]

        token_failed = False

        def token_fail(rule_id, severity, message):
            nonlocal token_failed
            token_failed = True
            record_issue(file_issues, rule_id, severity, label, location, message)

        for rule_id, severity, message in token["preIssues"]:
            token_fail(rule_id, severity, message)

        if ref_path is None:
            token_fail(
                "VAL-007",
                "CRITICAL",
                f"Component token must reference a semantic token ({{semantic.*}}); "
                f"raw literal value {raw_value!r} is prohibited.",
            )
        else:
            cycle = _detect_reference_cycle(
                location, ref_path, comp_refs, semantic_tree
            )
            if cycle is not None:
                token_fail(
                    "VAL-005",
                    "CRITICAL",
                    f"Circular reference detected: {' -> '.join(cycle)}.",
                )

            ref_parts = ref_path.split(".")
            root_ns = ref_parts[0] if ref_parts else ""

            if root_ns == "primitive":
                token_fail(
                    "VAL-004",
                    "CRITICAL",
                    f"Dependency violation: component tokens must not reference "
                    f"primitive tokens directly ('{{{ref_path}}}').",
                )
            elif root_ns == "component":
                if ref_path == location:
                    token_fail(
                        "VAL-004",
                        "CRITICAL",
                        f"Dependency violation: component token self-reference "
                        f"is prohibited ('{{{ref_path}}}').",
                    )
                else:
                    token_fail(
                        "VAL-004",
                        "CRITICAL",
                        f"Dependency violation: component tokens must not reference "
                        f"other component tokens ('{{{ref_path}}}').",
                    )
            elif root_ns == "theme":
                token_fail(
                    "VAL-004",
                    "CRITICAL",
                    f"Dependency violation: component tokens must not reference "
                    f"theme tokens directly ('{{{ref_path}}}').",
                )
            elif root_ns != "semantic":
                token_fail(
                    "VAL-004",
                    "CRITICAL",
                    f"Dependency violation: component tokens may reference "
                    f"semantic tokens only, got '{{{ref_path}}}'.",
                )
            else:
                sem_tuple = tuple(ref_parts[1:])
                if sem_tuple not in semantic_contract:
                    token_fail(
                        "VAL-004",
                        "CRITICAL",
                        f"Missing semantic reference: '{{{ref_path}}}' does not "
                        "exist in the semantic contract.",
                    )
                else:
                    target_type = semantic_contract[sem_tuple]
                    if effective_type is not None and effective_type != target_type:
                        token_fail(
                            "VAL-011",
                            "HIGH",
                            f"Type mismatch: component token has effective $type "
                            f"'{effective_type}', but semantic target '{{{ref_path}}}' "
                            f"has $type '{target_type}'.",
                        )

        if token_failed:
            counters["failed"] += 1
        else:
            counters["passed"] += 1
            component_contract[tuple(token["pathParts"][1:])] = effective_type

    file_results = []
    total_tokens = 0
    total_passed = 0
    total_failed = 0

    for path in file_paths:
        label = rel_label(Path(path))
        file_issues = file_issues_map[label]
        counters = file_counters[label]
        issues.extend(file_issues)
        total_tokens += counters["total"]
        total_passed += counters["passed"]
        total_failed += counters["failed"]
        file_results.append({
            "file": label,
            "tokens": counters["total"],
            "passed": counters["passed"],
            "failed": counters["failed"],
            "issueCount": len(file_issues),
        })

    result = {
        "files": file_results,
        "totalTokens": total_tokens,
        "passedTokens": total_passed,
        "failedTokens": total_failed,
        "issues": issues,
        "components": assembled_components,
        "componentContract": component_contract,
    }

    if raise_on_error and issues:
        formatted = "; ".join(
            f"[{item['ruleId']}][{item['severity']}] "
            f"{item['file']} :: {item['location']} — {item['message']}"
            for item in issues[:5]
        )
        suffix = f" (+{len(issues) - 5} more)" if len(issues) > 5 else ""
        raise ValueError(f"Component token validation failed: {formatted}{suffix}")

    return result


def _resolve_component_node(node, resolved_semantic, component_contract, prefix=()):
    if isinstance(node, dict) and "$value" in node:
        raw_value = node["$value"]
        dotted = "component." + ".".join(prefix)
        match = (
            SINGLE_REFERENCE_PATTERN.fullmatch(raw_value)
            if isinstance(raw_value, str)
            else None
        )
        if not match or not match.group(1).startswith("semantic."):
            raise ValueError(
                f"Invalid component token reference at '{dotted}': {raw_value!r}"
            )

        ref_path = match.group(1)
        sem_parts = ref_path.split(".")[1:]
        resolved_val, found = _get_tree_token_value(resolved_semantic, sem_parts)
        if not found:
            raise ValueError(
                f"Unresolved semantic target '{ref_path}' for component token '{dotted}' "
                "in composed theme."
            )

        if isinstance(resolved_val, str) and ANY_REFERENCE_PATTERN.search(resolved_val):
            raise ValueError(
                f"Semantic target '{ref_path}' for component token '{dotted}' "
                f"still contains unresolved reference: {resolved_val!r}"
            )

        expected_type = component_contract.get(prefix)
        if expected_type is not None:
            value_errors = _validate_resolved_value(
                resolved_val, expected_type, "composed-theme", dotted
            )
            if value_errors:
                raise ValueError(
                    f"Resolved value type error at '{dotted}' (expected '{expected_type}'): "
                    + "; ".join(value_errors)
                )

        resolved_token = copy.deepcopy(node)
        resolved_token["$value"] = copy.deepcopy(resolved_val)
        return resolved_token

    if isinstance(node, dict):
        result = {}
        for key, value in node.items():
            if key.startswith("$"):
                result[key] = copy.deepcopy(value)
            else:
                result[key] = _resolve_component_node(
                    value, resolved_semantic, component_contract, prefix + (key,)
                )
        return result

    return copy.deepcopy(node)


def resolve_component_tokens(assembled_components, resolved_semantic, component_contract):
    return _resolve_component_node(
        assembled_components, resolved_semantic, component_contract, ()
    )


def main():
    parser = argparse.ArgumentParser(
        description="Validate Component Design Tokens against DTCG 2025.10 and TOK-ARCH-001 rules."
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Optional component JSON files to validate (defaults to tokens/components/*.json).",
    )
    args = parser.parse_args()

    from build_theme import (
        SEMANTIC_FILES,
        collect_semantic_contract,
        load_token_layer,
    )

    semantic = load_token_layer("semantic", "semantic", SEMANTIC_FILES)
    semantic_contract = collect_semantic_contract(semantic)

    targets = (
        [Path(f).resolve() for f in args.files]
        if args.files
        else discover_component_files()
    )

    result = load_and_validate_component_files(
        targets,
        semantic_contract,
        semantic_tree=semantic,
        raise_on_error=False,
    )

    print("========== COMPONENT TOKENS VALIDATION ==========")
    if not result["files"]:
        print("[INFO] No component token files found in tokens/components/.")
    else:
        for entry in result["files"]:
            status = "PASS" if entry["issueCount"] == 0 else "FAIL"
            print(
                f"[{status}] {entry['file']}: "
                f"tokens={entry['tokens']} pass={entry['passed']} fail={entry['failed']} "
                f"issues={entry['issueCount']}"
            )

    print("\n========== SUMMARY ==========")
    print(f"Files checked:  {len(result['files'])}")
    print(f"Tokens checked: {result['totalTokens']}")
    print(f"Tokens PASS:    {result['passedTokens']}")
    print(f"Tokens FAIL:    {result['failedTokens']}")
    print(f"Total issues:   {len(result['issues'])}")

    if result["issues"]:
        print("\n========== ISSUES ==========")
        for issue in result["issues"]:
            print(
                f"[{issue['ruleId']}][{issue['severity']}] "
                f"{issue['file']} :: {issue['location']} — {issue['message']}"
            )
        print("\nOVERALL STATUS: FAIL")
        raise SystemExit(1)

    print("\nOVERALL STATUS: PASS")


if __name__ == "__main__":
    main()
