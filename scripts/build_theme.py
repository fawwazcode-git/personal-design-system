import argparse
import colorsys
import copy
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from audit_theme_accessibility import build_theme_filename, validate_registry
from validate_components import (
    discover_component_files,
    load_and_validate_component_files,
    resolve_component_tokens,
)
from validate_primitives import (
    ALLOWED_META_KEYS,
    SUPPORTED_PRIMITIVE_TYPES,
    load_json_strict,
    validate_camel_case_name,
    validate_camel_case_tree,
)

ROOT = Path(__file__).resolve().parents[1]
TOKENS = ROOT / "tokens"
BUILD_DIR = ROOT / "build"
OUTPUT = BUILD_DIR / "themes"

THEME_OUTPUT_SCHEMA_VERSION = "1.0.0"
GENERATED_FILE_MODE = 0o644
GENERATED_DIR_MODE = 0o755

PRIMITIVE_FILES = (
    "color.json",
    "spacing.json",
    "typography.json",
)

SEMANTIC_FILES = (
    "color.json",
    "dimension.json",
    "typography.json",
)

REFERENCE_PATTERN = re.compile(r"\{([^{}]+)\}")
NEUTRAL_REF_PATTERN = re.compile(
    r"\{primitive\.color\.neutralProfiles\.pureNeutral\.([^{}.]+)\}"
)

ALLOWED_BRAND_ROLES = ("primary", "secondary", "accent")

BRAND_OWNED_SEMANTIC_PATHS = frozenset({
    ("color", "action", "primary", "background", "default"),
    ("color", "action", "primary", "background", "hover"),
    ("color", "action", "primary", "background", "active"),
    ("color", "action", "primary", "border", "default"),
    ("color", "action", "primary", "border", "hover"),
    ("color", "action", "primary", "border", "active"),
    ("color", "action", "primary", "foreground", "default"),
    ("color", "action", "secondary", "foreground", "default"),
    ("color", "action", "tertiary", "foreground", "default"),
    ("color", "action", "tertiary", "foreground", "hover"),
    ("color", "action", "tertiary", "foreground", "active"),
})

DTCG_TOKEN_META_KEYS = frozenset({
    "$value",
    "$type",
    "$description",
    "$deprecated",
    "$extensions",
})

def load(path):
    return load_json_strict(path)


def load_token_layer(layer_dir, layer_key, filenames):
    assembled = {}
    for filename in filenames:
        path = TOKENS / layer_dir / filename
        data = load(path)
        validate_camel_case_tree(data, str(path.name))
        if not isinstance(data, dict) or not isinstance(data.get(layer_key), dict):
            raise ValueError(
                f"Invalid {layer_key} token file '{path.name}': "
                f"expected top-level '{layer_key}' object"
            )
        for namespace, content in data[layer_key].items():
            if namespace in assembled:
                raise ValueError(
                    f"Duplicate {layer_key} namespace '{namespace}' in '{path.name}'"
                )
            assembled[namespace] = content
    return assembled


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


def resolve_output_dir(output_dir, *, allow_build_root=True):
    if output_dir is None:
        output_dir = OUTPUT
    if not isinstance(output_dir, (str, os.PathLike)):
        raise ValueError("Invalid --output-dir: expected a filesystem path")
    raw = os.fspath(output_dir)
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Invalid --output-dir: path must not be empty")
    if "\x00" in raw:
        raise ValueError("Invalid --output-dir: path contains null byte")

    target = Path(raw).expanduser().resolve()
    if target == target.parent:
        raise ValueError(
            f"Invalid --output-dir '{target}': cannot use filesystem root"
        )

    resolved_root = ROOT.resolve()
    if target in resolved_root.parents:
        raise ValueError(
            f"Invalid --output-dir '{target}': cannot use an ancestor directory "
            f"of repository root '{resolved_root}'"
        )

    # The allowed build location is the lexical ROOT/build path. It is not
    # resolved, so a ROOT/build symlink into another repository directory
    # cannot widen the allowed area.
    resolved_build = resolved_root / BUILD_DIR.relative_to(ROOT)
    is_inside_root = (target == resolved_root) or (resolved_root in target.parents)
    is_inside_build = (target == resolved_build) or (resolved_build in target.parents)
    if is_inside_root and not is_inside_build:
        raise ValueError(
            f"Invalid --output-dir '{target}': output directories inside the "
            f"repository must be within '{resolved_build}'"
        )
    if not allow_build_root and target == resolved_build:
        raise ValueError(
            f"Invalid --output-dir '{target}': --all requires a subdirectory "
            f"inside '{resolved_build}' (cannot replace '{resolved_build}' itself)"
        )

    if target.exists() and not target.is_dir():
        raise ValueError(
            f"Invalid --output-dir '{target}': path exists and is not a directory"
        )
    for ancestor in target.parents:
        if ancestor.exists() and not ancestor.is_dir():
            raise ValueError(
                f"Invalid --output-dir '{target}': ancestor '{ancestor}' is not a directory"
            )
    return target


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(data, indent=2) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp-", suffix=".json", dir=path.parent)
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(content)
        apply_permissions(tmp_path, GENERATED_FILE_MODE)
        os.replace(tmp_path, path)
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


def load_and_validate_registry():
    registry_path = TOKENS / "themes" / "themes.json"
    registry_data = load(registry_path)
    validate_camel_case_tree(registry_data, str(registry_path.name))
    combinations, expected_count = validate_registry(registry_data)
    registry = registry_data["theme"]["registry"]
    return combinations, expected_count, registry["default"], registry["supportedModes"]

def deep_merge(base, override):
    result = copy.deepcopy(base)
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and "$value" in result[key]:
            merged_token = copy.deepcopy(result[key])
            if isinstance(value, dict) and "$value" in value:
                for meta_key, meta_value in value.items():
                    merged_token[meta_key] = copy.deepcopy(meta_value)
            else:
                merged_token["$value"] = copy.deepcopy(value)
            result[key] = merged_token
        elif key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result

def replace_neutral_refs(node, neutral_profile_map, profile):
    if isinstance(node, dict):
        return {
            key: replace_neutral_refs(value, neutral_profile_map, profile)
            for key, value in node.items()
        }
    if isinstance(node, list):
        return [
            replace_neutral_refs(item, neutral_profile_map, profile)
            for item in node
        ]
    if isinstance(node, str):
        match = NEUTRAL_REF_PATTERN.fullmatch(node)
        if match:
            role = match.group(1)
            if role not in neutral_profile_map:
                raise ValueError(
                    f"Neutral profile '{profile}' is missing role '{role}'"
                )
            target_ref = neutral_profile_map[role]
            if not isinstance(target_ref, str) or not REFERENCE_PATTERN.fullmatch(target_ref):
                raise ValueError(
                    f"Invalid neutral reference for {profile}.{role}: {target_ref!r}"
                )
            return target_ref
    return node

def get_path(data, path):
    current = data
    for part in path:
        current = current[part]
    return current

def set_token_value(data, path, value):
    token = get_path(data, path)
    if not isinstance(token, dict) or "$value" not in token:
        raise ValueError(f"Invalid semantic token path: {'.'.join(path)}")
    token["$value"] = copy.deepcopy(value)


def _validate_node_metadata(node, location, layer_label):
    for key in node:
        if key.startswith("$") and key not in ALLOWED_META_KEYS:
            raise ValueError(
                f"Unsupported metadata property '{key}' at '{location}' in {layer_label}"
            )
    if "$description" in node and not isinstance(node["$description"], str):
        raise ValueError(
            f"Invalid $description at '{location}' in {layer_label}: "
            f"expected string, got {type(node['$description']).__name__}"
        )
    if "$deprecated" in node and not isinstance(node["$deprecated"], (bool, str)):
        raise ValueError(
            f"Invalid $deprecated at '{location}' in {layer_label}: "
            f"expected boolean or string, got {type(node['$deprecated']).__name__}"
        )
    if "$extensions" in node and not isinstance(node["$extensions"], dict):
        raise ValueError(
            f"Invalid $extensions at '{location}' in {layer_label}: "
            f"expected object, got {type(node['$extensions']).__name__}"
        )


def collect_semantic_contract(node, prefix=(), inherited_type=None):
    location = ".".join(prefix) if prefix else "semantic"
    if not isinstance(node, dict):
        raise ValueError(
            f"Invalid semantic foundation node at '{location}': expected an object"
        )

    _validate_node_metadata(node, location, "semantic foundation")

    effective_type = inherited_type
    if "$type" in node:
        declared_type = node["$type"]
        if (
            not isinstance(declared_type, str)
            or declared_type not in SUPPORTED_PRIMITIVE_TYPES
        ):
            raise ValueError(
                f"Invalid or unsupported $type at '{location}' in semantic foundation: "
                f"{declared_type!r}"
            )
        if inherited_type is not None and declared_type != inherited_type:
            raise ValueError(
                f"Conflicting $type at '{location}' in semantic foundation: "
                f"declared '{declared_type}', inherited '{inherited_type}'"
            )
        effective_type = declared_type

    child_keys = [key for key in node if not key.startswith("$")]

    if "$value" in node:
        if child_keys:
            raise ValueError(
                f"Invalid semantic token at '{location}': token object must not "
                f"contain non-metadata child key(s): {', '.join(child_keys)}"
            )
        if effective_type is None:
            raise ValueError(
                f"Semantic token at '{location}' is missing a resolvable $type "
                "(neither declared nor inherited)"
            )
        return {prefix: effective_type}

    if not child_keys:
        if prefix:
            raise ValueError(
                f"Semantic token or group at '{location}' is missing '$value' "
                "(and has no child definitions)"
            )
        raise ValueError("Semantic foundation is empty")

    contract = {}
    for key in child_keys:
        child = node[key]
        child_path = prefix + (key,)
        validate_camel_case_name(key, ".".join(child_path), "semantic foundation")
        child_contract = collect_semantic_contract(
            child, child_path, effective_type
        )
        contract.update(child_contract)
    return contract


def get_token_with_inherited_type(roots, path_parts):
    current = roots
    inherited_type = None
    for part in path_parts:
        if not isinstance(current, dict) or part not in current:
            raise ValueError(f"Reference target not found: {'.'.join(path_parts)}")
        current = current[part]
        if isinstance(current, dict) and "$type" in current:
            inherited_type = current["$type"]
    if not isinstance(current, dict) or "$value" not in current:
        raise ValueError(
            f"Reference does not point to a token: {'.'.join(path_parts)}"
        )
    return current["$value"], inherited_type


def resolve_token_with_type(reference, roots, stack=None):
    stack = stack or set()
    match = REFERENCE_PATTERN.fullmatch(reference)
    if not match:
        raise ValueError(f"Invalid token reference syntax: {reference!r}")

    ref_path = match.group(1)
    if ref_path in stack:
        raise ValueError(f"Circular reference detected: {ref_path}")

    target_value, target_type = get_token_with_inherited_type(
        roots, ref_path.split(".")
    )
    if isinstance(target_value, str) and REFERENCE_PATTERN.fullmatch(target_value):
        resolved_value, resolved_type = resolve_token_with_type(
            target_value, roots, stack | {ref_path}
        )
        return resolved_value, target_type or resolved_type

    return target_value, target_type


def is_value_compatible_with_type(value, expected_type):
    if expected_type == "color":
        return (
            isinstance(value, dict)
            and "colorSpace" in value
            and "components" in value
            and isinstance(value.get("hex"), str)
        )
    if expected_type == "dimension":
        return isinstance(value, dict) and "value" in value and "unit" in value
    if expected_type == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected_type == "fontWeight":
        return (
            (isinstance(value, (int, float)) and not isinstance(value, bool))
            or isinstance(value, str)
        )
    if expected_type == "fontFamily":
        return isinstance(value, str) or isinstance(value, list)
    return False


def validate_neutral_profile_config(neutral_profile_map, profile, roots):
    if not isinstance(neutral_profile_map, dict):
        raise ValueError(f"Invalid neutral profile configuration: {profile}")

    forbidden_roots = {"semantic", "component", "theme"}
    for role, target_ref in neutral_profile_map.items():
        if (
            not isinstance(role, str)
            or not role
            or role.startswith("$")
            or any(ch in role for ch in (".", "{", "}"))
            or role in forbidden_roots
        ):
            raise ValueError(
                f"Neutral profile '{profile}' contains unauthorized or invalid key '{role}': "
                "neutral profiles may only declare primitive neutral role selections"
            )

        if not isinstance(target_ref, str) or not REFERENCE_PATTERN.fullmatch(target_ref):
            raise ValueError(
                f"Invalid neutral reference for {profile}.{role}: {target_ref!r}"
            )

        ref_path = REFERENCE_PATTERN.fullmatch(target_ref).group(1)
        if not ref_path.startswith("primitive.color.neutralProfiles."):
            raise ValueError(
                f"Neutral profile '{profile}.{role}' must reference "
                f"primitive.color.neutralProfiles.* tokens, got '{target_ref}'"
            )

        primitive_roots = {"primitive": roots.get("primitive", {})}
        _, target_type = resolve_token_with_type(target_ref, primitive_roots)
        if target_type != "color":
            raise ValueError(
                f"Neutral profile '{profile}.{role}' references incompatible type "
                f"'{target_type}' (expected 'color'): '{target_ref}'"
            )


def validate_brand_palette_config(brand_palette_map, category, palette_id, roots):
    if not isinstance(brand_palette_map, dict):
        raise ValueError(
            f"Invalid brand palette configuration: {category}.{palette_id}"
        )

    extra_roles = sorted(set(brand_palette_map.keys()) - set(ALLOWED_BRAND_ROLES))
    if extra_roles:
        raise ValueError(
            f"Brand palette '{category}.{palette_id}' contains unauthorized key(s): "
            f"{', '.join(extra_roles)} "
            "(brand palettes may only select primary, secondary, and accent)"
        )

    primitive_roots = {"primitive": roots.get("primitive", {})}
    for role in ALLOWED_BRAND_ROLES:
        if role not in brand_palette_map:
            raise ValueError(
                f"Brand palette '{category}.{palette_id}' is missing role '{role}'"
            )
        target_ref = brand_palette_map[role]
        if not isinstance(target_ref, str) or not REFERENCE_PATTERN.fullmatch(target_ref):
            raise ValueError(
                f"Invalid token reference for brandPalettes.{category}.{palette_id}.{role}: "
                f"{target_ref!r}"
            )
        ref_path = REFERENCE_PATTERN.fullmatch(target_ref).group(1)
        if not ref_path.startswith("primitive.color.brandPalettes."):
            raise ValueError(
                f"Brand palette '{category}.{palette_id}.{role}' must reference "
                f"primitive.color.brandPalettes.* tokens, got '{target_ref}'"
            )
        _, target_type = resolve_token_with_type(target_ref, primitive_roots)
        if target_type != "color":
            raise ValueError(
                f"Brand palette '{category}.{palette_id}.{role}' references incompatible type "
                f"'{target_type}' (expected 'color'): '{target_ref}'"
            )


def validate_mode_mappings(mode_mapping, semantic_contract, roots, mode, prefix=()):
    if not isinstance(mode_mapping, dict):
        raise ValueError(
            f"Invalid mode mapping for mode '{mode}' at "
            f"'{'.'.join(prefix) or 'semantic'}': expected an object"
        )

    group_prefixes = {path[:len(prefix) + 1] for path in semantic_contract if len(path) > len(prefix)}
    overridden = set()

    for key, value in mode_mapping.items():
        if key.startswith("$"):
            raise ValueError(
                f"Mode '{mode}' may not override metadata key '{key}' at "
                f"'{'.'.join(prefix) or 'semantic'}'"
            )

        path = prefix + (key,)
        dotted = ".".join(path)

        if path[0] != "color":
            if path in semantic_contract or path in group_prefixes:
                raise ValueError(
                    f"Ownership violation: mode '{mode}' may only override "
                    f"semantic.color paths, not '{dotted}'"
                )
            raise ValueError(
                f"Invalid semantic path in mode '{mode}': '{dotted}' "
                "does not exist in semantic foundation"
            )

        if path in semantic_contract:
            expected_type = semantic_contract[path]
            if path in BRAND_OWNED_SEMANTIC_PATHS:
                raise ValueError(
                    f"Ownership conflict: mode '{mode}' may not override "
                    f"brand-owned semantic path '{dotted}'"
                )

            if isinstance(value, dict) and "$value" in value:
                extra_meta = [
                    k for k in value if k.startswith("$") and k not in DTCG_TOKEN_META_KEYS
                ]
                non_meta = [k for k in value if not k.startswith("$")]
                if extra_meta or non_meta:
                    raise ValueError(
                        f"Invalid token override in mode '{mode}' at '{dotted}': "
                        f"unexpected key(s) {', '.join(extra_meta + non_meta)}"
                    )
                _validate_node_metadata(value, dotted, f"mode '{mode}'")
                if "$type" in value and value["$type"] != expected_type:
                    raise ValueError(
                        f"Incompatible type in mode '{mode}' at '{dotted}': "
                        f"declared '{value['$type']}', expected '{expected_type}'"
                    )
                mapping_value = value["$value"]
            elif isinstance(value, dict) and not is_value_compatible_with_type(value, expected_type):
                raise ValueError(
                    f"Invalid or incompatible value in mode '{mode}' at '{dotted}': "
                    f"expected '{expected_type}' token value or reference"
                )
            else:
                mapping_value = value

            if isinstance(mapping_value, str) and REFERENCE_PATTERN.fullmatch(mapping_value):
                ref_path = REFERENCE_PATTERN.fullmatch(mapping_value).group(1)
                if not ref_path.startswith("primitive."):
                    raise ValueError(
                        f"Invalid dependency in mode '{mode}' at '{dotted}': "
                        f"mode mappings may only reference primitive tokens, "
                        f"got '{mapping_value}'"
                    )
                primitive_roots = {"primitive": roots.get("primitive", {})}
                resolved_value, target_type = resolve_token_with_type(
                    mapping_value, primitive_roots
                )
                if target_type != expected_type:
                    raise ValueError(
                        f"Incompatible type in mode '{mode}' at '{dotted}': "
                        f"reference '{mapping_value}' resolves to '{target_type}', "
                        f"expected '{expected_type}'"
                    )
                if not is_value_compatible_with_type(resolved_value, expected_type):
                    raise ValueError(
                        f"Incompatible resolved value in mode '{mode}' at '{dotted}' "
                        f"for type '{expected_type}'"
                    )
            elif not is_value_compatible_with_type(mapping_value, expected_type):
                raise ValueError(
                    f"Incompatible value in mode '{mode}' at '{dotted}': "
                    f"expected '{expected_type}' value or reference, got {type(mapping_value).__name__}"
                )

            overridden.add(path)
        elif path in group_prefixes:
            if not isinstance(value, dict):
                raise ValueError(
                    f"Invalid mode mapping for mode '{mode}' at group '{dotted}': "
                    "expected an object"
                )
            overridden.update(
                validate_mode_mappings(value, semantic_contract, roots, mode, path)
            )
        else:
            raise ValueError(
                f"Invalid semantic path in mode '{mode}': '{dotted}' "
                "does not exist in semantic foundation"
            )

    return overridden


def set_brand_token_value(semantic, path, value, semantic_contract):
    path_tuple = tuple(path)
    dotted = ".".join(path_tuple)
    if path_tuple not in BRAND_OWNED_SEMANTIC_PATHS:
        raise ValueError(
            f"Unauthorized brand binding to semantic path: '{dotted}'"
        )
    if path_tuple not in semantic_contract:
        raise ValueError(
            f"Invalid semantic token path for brand binding: '{dotted}'"
        )
    expected_type = semantic_contract[path_tuple]
    if expected_type != "color":
        raise ValueError(
            f"Incompatible semantic token type for brand binding at '{dotted}': "
            f"expected 'color', got '{expected_type}'"
        )
    set_token_value(semantic, path, value)


def verify_semantic_contract(
    semantic_contract, composed_semantic, mode_overridden_paths=None
):
    if not isinstance(composed_semantic, dict):
        raise ValueError(
            "Invalid composed semantic structure: expected an object"
        )

    _ = mode_overridden_paths
    missing = []
    missing_value = []
    incompatible_type = []

    for path_tuple, expected_type in sorted(semantic_contract.items()):
        dotted = ".".join(path_tuple)
        current = composed_semantic
        inherited_type = None
        found = True

        for part in path_tuple:
            if not isinstance(current, dict) or part not in current:
                found = False
                break
            if "$type" in current:
                inherited_type = current["$type"]
            current = current[part]

        if not found:
            missing.append(dotted)
            continue

        if isinstance(current, dict):
            if "$value" not in current:
                missing_value.append(dotted)
                continue
            effective_type = current["$type"] if "$type" in current else inherited_type
            if effective_type != expected_type:
                incompatible_type.append(
                    f"{dotted} (expected '{expected_type}', got '{effective_type}')"
                )
        else:
            missing_value.append(dotted)

    errors = []
    if missing:
        errors.append(
            "Semantic foundation token(s) were discarded during composition: "
            + ", ".join(missing)
        )
    if missing_value:
        errors.append(
            "Semantic token(s) missing '$value' token structure after composition: "
            + ", ".join(missing_value)
        )
    if incompatible_type:
        errors.append(
            "Semantic token(s) have incompatible effective $type after composition: "
            + ", ".join(incompatible_type)
        )

    if errors:
        raise ValueError("; ".join(errors))


def validate_semantic_references(
    semantic_contract, composed_semantic, primitive_roots
):
    for path_tuple, expected_type in sorted(semantic_contract.items()):
        dotted = ".".join(path_tuple)
        node = get_path(composed_semantic, path_tuple)
        raw_value = (
            node["$value"]
            if isinstance(node, dict) and "$value" in node
            else node
        )

        if isinstance(raw_value, str) and REFERENCE_PATTERN.fullmatch(raw_value):
            ref_path = REFERENCE_PATTERN.fullmatch(raw_value).group(1)
            if not ref_path.startswith("primitive."):
                raise ValueError(
                    f"Invalid semantic reference at '{dotted}': "
                    f"semantic tokens must reference primitive tokens, got '{raw_value}'"
                )
            resolved_value, target_type = resolve_token_with_type(
                raw_value, primitive_roots
            )
            if target_type != expected_type:
                raise ValueError(
                    f"Incompatible reference type at semantic token '{dotted}': "
                    f"reference '{raw_value}' resolves to '{target_type}', "
                    f"expected '{expected_type}'"
                )
            if not is_value_compatible_with_type(resolved_value, expected_type):
                raise ValueError(
                    f"Incompatible resolved value at semantic token '{dotted}' "
                    f"for type '{expected_type}'"
                )
        elif not is_value_compatible_with_type(raw_value, expected_type):
            raise ValueError(
                f"Incompatible value at semantic token '{dotted}': "
                f"expected '{expected_type}' value or reference, "
                f"got {type(raw_value).__name__}"
            )

def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i+2], 16) / 255 for i in (0, 2, 4))

def rgb_hex(rgb):
    return "#" + "".join(
        f"{round(max(0, min(1, channel)) * 255):02X}"
        for channel in rgb
    )

def luminance(hex_value):
    channels = hex_rgb(hex_value)
    linear = [
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
        for c in channels
    ]
    return sum(a * b for a, b in zip(linear, (0.2126, 0.7152, 0.0722)))

def contrast(first, second):
    a, b = sorted([luminance(first), luminance(second)], reverse=True)
    return (a + 0.05) / (b + 0.05)

def darken(hex_value, factor):
    r, g, b = hex_rgb(hex_value)
    h, lightness, saturation = colorsys.rgb_to_hls(r, g, b)
    rgb = colorsys.hls_to_rgb(h, lightness * factor, saturation)
    return rgb_hex(rgb)

def lighten(hex_value, factor):
    r, g, b = hex_rgb(hex_value)
    h, lightness, saturation = colorsys.rgb_to_hls(r, g, b)
    rgb = colorsys.hls_to_rgb(
        h, lightness + (1 - lightness) * factor, saturation
    )
    return rgb_hex(rgb)

def color_value(value, label="color"):
    if not isinstance(value, dict) or "hex" not in value:
        raise ValueError(
            f"Expected a DTCG color value with HEX representation for {label}"
        )
    return value


def resolve_configured_token(reference, roots, label):
    if not isinstance(reference, str) or not REFERENCE_PATTERN.fullmatch(reference):
        raise ValueError(f"Invalid token reference for {label}: {reference!r}")
    return resolve_references(reference, roots)

def make_color(hex_value):
    rgb = hex_rgb(hex_value)
    return {
        "colorSpace": "srgb",
        "components": [round(c, 6) for c in rgb],
        "hex": hex_value
    }

def accessible_text_color(source_hex, backgrounds, mode="light"):
    for step in range(101):
        factor = step / 100

        if mode == "dark":
            candidate = lighten(source_hex, factor)
        else:
            candidate = darken(source_hex, 1 - factor)

        if all(contrast(candidate, bg) >= 4.5 for bg in backgrounds):
            return candidate

    raise ValueError(
        f"Cannot derive accessible text color from {source_hex}"
    )

def apply_brand(
    semantic,
    roots,
    category,
    palette_id,
    brand_palette_map,
    neutral,
    neutral_profile_map,
    mode,
    semantic_contract
):
    validate_brand_palette_config(
        brand_palette_map, category, palette_id, roots
    )

    primary = color_value(
        resolve_configured_token(
            brand_palette_map["primary"],
            roots,
            f"brandPalettes.{category}.{palette_id}.primary"
        ),
        f"brandPalettes.{category}.{palette_id}.primary"
    )
    secondary = color_value(
        resolve_configured_token(
            brand_palette_map["secondary"],
            roots,
            f"brandPalettes.{category}.{palette_id}.secondary"
        ),
        f"brandPalettes.{category}.{palette_id}.secondary"
    )
    accent = color_value(
        resolve_configured_token(
            brand_palette_map["accent"],
            roots,
            f"brandPalettes.{category}.{palette_id}.accent"
        ),
        f"brandPalettes.{category}.{palette_id}.accent"
    )

    def get_neutral_hex(role):
        if role not in neutral_profile_map:
            raise ValueError(
                f"Neutral profile '{neutral}' is missing role '{role}'"
            )
        value = resolve_configured_token(
            neutral_profile_map[role],
            roots,
            f"neutralProfiles.{neutral}.{role}"
        )
        return color_value(value, f"neutralProfiles.{neutral}.{role}")["hex"]

    backgrounds = [
        get_neutral_hex("white"),
        get_neutral_hex("neutral50"),
        get_neutral_hex("neutral100")
    ]

    primary_hex = primary["hex"]
    foreground = None
    primary_states = None

    for candidate in ["#FFFFFF", "#000000"]:
        if candidate == "#FFFFFF":
            states = [
                primary_hex,
                darken(primary_hex, 0.90),
                darken(primary_hex, 0.80)
            ]
        else:
            states = [
                primary_hex,
                lighten(primary_hex, 0.10),
                lighten(primary_hex, 0.20)
            ]

        if all(contrast(candidate, bg) >= 4.5 for bg in states):
            foreground = candidate
            primary_states = states
            break

    if foreground is None or primary_states is None:
        raise ValueError(
            f"Primary palette {palette_id} has no common accessible foreground"
        )

    # Apply brand-derived primary background states.
    for state, hex_value in zip(
        ["default", "hover", "active"],
        primary_states
    ):
        set_brand_token_value(
            semantic,
            ["color", "action", "primary", "background", state],
            make_color(hex_value),
            semantic_contract
        )

    # Use mode-aware neutral colors for accessible primary borders.
    border_role = "neutral300" if mode == "dark" else "neutral700"
    border_hex = get_neutral_hex(border_role)

    for state in ["default", "hover", "active"]:
        set_brand_token_value(
            semantic,
            ["color", "action", "primary", "border", state],
            make_color(border_hex),
            semantic_contract
        )

    set_brand_token_value(
        semantic,
        ["color", "action", "primary", "foreground", "default"],
        make_color(foreground),
        semantic_contract
    )

    if mode == "dark":
        secondary_backgrounds = [
            get_neutral_hex("neutral900"),
            get_neutral_hex("neutral800"),
            get_neutral_hex("neutral700")
        ]
    else:
        secondary_backgrounds = backgrounds

    secondary_text = accessible_text_color(
        secondary["hex"],
        secondary_backgrounds,
        mode
    )

    accent_text = accessible_text_color(
        accent["hex"],
        secondary_backgrounds,
        mode
    )

    set_brand_token_value(
        semantic,
        ["color", "action", "secondary", "foreground", "default"],
        make_color(secondary_text),
        semantic_contract
    )

    for state in ["default", "hover", "active"]:
        set_brand_token_value(
            semantic,
            ["color", "action", "tertiary", "foreground", state],
            make_color(accent_text),
            semantic_contract
        )

    return {
        "category": category,
        "id": palette_id,
        "primary": primary,
        "secondary": secondary,
        "accent": accent
    }

def resolve_references(node, roots, stack=None):
    stack = stack or set()

    if isinstance(node, dict):
        return {
            key: resolve_references(value, roots, stack)
            for key, value in node.items()
        }

    if isinstance(node, list):
        return [resolve_references(item, roots, stack) for item in node]

    if isinstance(node, str):
        match = re.fullmatch(r"\{([^{}]+)\}", node)
        if not match:
            return node

        reference = match.group(1)
        if reference in stack:
            raise ValueError(f"Circular reference detected: {reference}")

        target = get_path(roots, reference.split("."))
        if not isinstance(target, dict) or "$value" not in target:
            raise ValueError(f"Reference does not point to a token: {reference}")

        return resolve_references(
            target["$value"], roots, stack | {reference}
        )

    return node

def check_unresolved(node, location="root"):
    if isinstance(node, dict):
        for key, value in node.items():
            check_unresolved(value, f"{location}.{key}")
    elif isinstance(node, list):
        for index, value in enumerate(node):
            check_unresolved(value, f"{location}[{index}]")
    elif isinstance(node, str) and re.search(r"\{[^{}]+\}", node):
        raise ValueError(f"Unresolved reference at {location}: {node}")

def build(mode, category, palette_id, neutral, components_dir=None):
    if mode not in ["light", "dark"]:
        raise ValueError(f"Unsupported mode: {mode}")

    primitive = load_token_layer("primitives", "primitive", PRIMITIVE_FILES)

    semantic = load_token_layer("semantic", "semantic", SEMANTIC_FILES)

    mode_path = TOKENS / "themes" / "modes" / f"{mode}.json"
    mode_data = load(mode_path)
    validate_camel_case_tree(mode_data, str(mode_path.name))
    if not isinstance(mode_data.get("theme"), dict):
        raise ValueError(
            f"Invalid mode file '{mode_path.name}': missing 'theme' object"
        )
    mode_config = mode_data["theme"]
    mode_meta = mode_config.get("mode")
    if not isinstance(mode_meta, dict) or mode_meta.get("$value") != mode:
        raise ValueError(
            f"Invalid mode metadata in '{mode_path.name}': "
            f"expected theme.mode.$value == '{mode}'"
        )

    brand_path = TOKENS / "themes" / "configurations" / "brand-palettes.json"
    brand_data = load(brand_path)
    validate_camel_case_tree(brand_data, str(brand_path.name))
    if (
        not isinstance(brand_data.get("theme"), dict)
        or not isinstance(brand_data["theme"].get("brandPalettes"), dict)
    ):
        raise ValueError(
            f"Invalid brand configuration '{brand_path.name}': "
            "missing 'theme.brandPalettes' object"
        )
    brand_config = brand_data["theme"]["brandPalettes"]

    neutral_path = TOKENS / "themes" / "configurations" / "neutral-profiles.json"
    neutral_data = load(neutral_path)
    validate_camel_case_tree(neutral_data, str(neutral_path.name))
    if (
        not isinstance(neutral_data.get("theme"), dict)
        or not isinstance(neutral_data["theme"].get("neutralProfiles"), dict)
    ):
        raise ValueError(
            f"Invalid neutral configuration '{neutral_path.name}': "
            "missing 'theme.neutralProfiles' object"
        )
    neutral_config = neutral_data["theme"]["neutralProfiles"]

    if category not in brand_config or palette_id not in brand_config[category]:
        raise ValueError(f"Unknown brand palette: {category}.{palette_id}")

    if neutral not in neutral_config:
        raise ValueError(f"Unknown neutral profile: {neutral}")

    brand_palette_map = brand_config[category][palette_id]
    if not isinstance(brand_palette_map, dict):
        raise ValueError(
            f"Invalid brand palette configuration: {category}.{palette_id}"
        )

    neutral_profile_map = neutral_config[neutral]
    if not isinstance(neutral_profile_map, dict):
        raise ValueError(
            f"Invalid neutral profile configuration: {neutral}"
        )

    semantic_contract = collect_semantic_contract(semantic)

    # Validate ownership boundaries before composition.
    primitive_roots = {"primitive": primitive}
    validation_roots = {
        "primitive": primitive,
        "semantic": semantic
    }
    validate_neutral_profile_config(
        neutral_profile_map, neutral, validation_roots
    )
    validate_brand_palette_config(
        brand_palette_map, category, palette_id, validation_roots
    )

    # Resolve neutral references from the selected neutral profile configuration.
    semantic = replace_neutral_refs(semantic, neutral_profile_map, neutral)

    # Validate and compose mode mappings against the semantic foundation contract.
    if "semantic" not in mode_config or not isinstance(mode_config["semantic"], dict):
        raise ValueError(
            f"Mode '{mode}' is missing a valid 'semantic' mapping object"
        )
    mode_mapping = replace_neutral_refs(
        mode_config["semantic"], neutral_profile_map, neutral
    )
    overridden_paths = validate_mode_mappings(
        mode_mapping,
        semantic_contract,
        {"primitive": primitive, "semantic": semantic},
        mode
    )
    semantic = deep_merge(semantic, mode_mapping)

    roots = {
        "primitive": primitive,
        "semantic": semantic
    }

    # Bind the selected brand palette configuration to brand-owned semantic roles.
    selected_brand = apply_brand(
        semantic,
        roots,
        category,
        palette_id,
        brand_palette_map,
        neutral,
        neutral_profile_map,
        mode,
        semantic_contract
    )

    verify_semantic_contract(semantic_contract, semantic, overridden_paths)
    validate_semantic_references(semantic_contract, semantic, primitive_roots)

    resolved = resolve_references(semantic, roots)
    check_unresolved(resolved)

    theme_output = {
        "mode": mode,
        "brandPalette": selected_brand,
        "neutralProfile": neutral,
        "semantic": resolved,
    }

    component_root_dir = (
        Path(components_dir)
        if components_dir is not None
        else (TOKENS / "components")
    )
    component_files = discover_component_files(component_root_dir)
    if component_files:
        component_validation = load_and_validate_component_files(
            component_files,
            semantic_contract,
            semantic_tree=semantic,
            raise_on_error=True,
        )
        resolved_components = resolve_component_tokens(
            component_validation["components"],
            resolved,
            component_validation["componentContract"],
        )
        check_unresolved(resolved_components, "component")
        theme_output["component"] = resolved_components

    return {
        "schemaVersion": THEME_OUTPUT_SCHEMA_VERSION,
        "theme": theme_output,
    }

def publish_directory_atomically(staging_dir, target_dir):
    apply_permissions(staging_dir, GENERATED_DIR_MODE)
    if not target_dir.exists():
        staging_dir.rename(target_dir)
        return

    backup_dir = target_dir.parent / f".backup-{staging_dir.name}"
    target_dir.rename(backup_dir)
    try:
        staging_dir.rename(target_dir)
    except Exception:
        if not target_dir.exists() and backup_dir.exists():
            backup_dir.rename(target_dir)
        raise
    shutil.rmtree(backup_dir, ignore_errors=True)


def build_all_themes(components_dir=None, output_dir=None):
    combinations, expected_count, _, _ = load_and_validate_registry()

    target_output = resolve_output_dir(output_dir, allow_build_root=False)
    target_output.parent.mkdir(parents=True, exist_ok=True)
    staging_dir = Path(
        tempfile.mkdtemp(prefix=".themes-staging-", dir=target_output.parent)
    )
    passed = 0
    failed = []

    try:
        for combination in combinations:
            mode = combination["mode"]
            category = combination["brandPalette"]["category"]
            palette = combination["brandPalette"]["id"]
            neutral = combination["neutralProfile"]

            try:
                result = build(
                    mode,
                    category,
                    palette,
                    neutral,
                    components_dir=components_dir,
                )
                filename = build_theme_filename(combination)
                save(staging_dir / filename, result)
                passed += 1
            except (KeyError, ValueError, TypeError) as error:
                failed.append(
                    (mode, category, palette, neutral, str(error))
                )

        print("========== THEME BUILD SUMMARY ==========")
        print(f"Total combinations: {expected_count}")
        print(f"Passed: {passed}")
        print(f"Failed: {len(failed)}")

        if failed:
            print("\n========== FAILED COMBINATIONS ==========")
            for mode, category, palette, neutral, error in failed:
                print(
                    f"{mode}/{category}/{palette}/{neutral}: {error}"
                )
            raise SystemExit(1)

        publish_directory_atomically(staging_dir, target_output)
        print("\nALL THEME COMBINATIONS: PASS")
    finally:
        if staging_dir.exists():
            shutil.rmtree(staging_dir, ignore_errors=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", default=None)
    parser.add_argument("--category", default=None)
    parser.add_argument("--palette", default=None)
    parser.add_argument("--neutral", default=None)
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory where generated theme JSON files are written (defaults to build/themes)"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Build all registered theme combinations"
    )
    args = parser.parse_args()

    target_output = resolve_output_dir(
        args.output_dir,
        allow_build_root=not args.all,
    )

    if args.all:
        build_all_themes(output_dir=target_output)
        return

    _, _, default_cfg, supported_modes = load_and_validate_registry()
    mode = args.mode if args.mode is not None else default_cfg["mode"]
    category = (
        args.category
        if args.category is not None
        else default_cfg["brandPalette"]["category"]
    )
    palette = (
        args.palette
        if args.palette is not None
        else default_cfg["brandPalette"]["id"]
    )
    neutral = (
        args.neutral
        if args.neutral is not None
        else default_cfg["neutralProfile"]
    )

    if mode not in supported_modes:
        raise ValueError(
            f"Unsupported mode: {mode} (allowed: {', '.join(supported_modes)})"
        )

    result = build(mode, category, palette, neutral)

    filename = f"{mode}-{category}-{palette}-{neutral}.json"
    output_path = target_output / filename
    save(output_path, result)

    print("THEME COMPOSITION: PASS")
    print(f"Mode: {mode}")
    print(f"Brand: {category}/{palette}")
    print(f"Neutral: {neutral}")
    try:
        display_path = output_path.relative_to(ROOT)
    except ValueError:
        display_path = output_path
    print(f"Output: {display_path}")

if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, TypeError, OSError) as error:
        raise SystemExit(f"THEME BUILD FAILED: {error}")
