import argparse
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FILES = [
    ROOT / "tokens" / "primitives" / "color.json",
    ROOT / "tokens" / "primitives" / "spacing.json",
    ROOT / "tokens" / "primitives" / "typography.json",
]

SUPPORTED_PRIMITIVE_TYPES = {
    "color",
    "dimension",
    "fontFamily",
    "fontWeight",
    "number",
}

ALLOWED_META_KEYS = {
    "$value",
    "$type",
    "$description",
    "$deprecated",
    "$extensions",
}

DTCG_COLOR_SPACES = {
    "srgb",
    "srgb-linear",
    "display-p3",
    "a98-rgb",
    "prophoto-rgb",
    "rec2020",
    "lab",
    "oklab",
    "xyz",
    "xyz-d50",
    "xyz-d65",
    "hsl",
    "hwb",
    "lch",
    "oklch",
}

NORMALIZED_RGB_SPACES = {
    "srgb",
    "srgb-linear",
    "display-p3",
    "a98-rgb",
    "prophoto-rgb",
    "rec2020",
}

DTCG_DIMENSION_UNITS = {"px", "rem"}

DTCG_FONT_WEIGHT_ALIASES = {
    "thin",
    "hairline",
    "extra-light",
    "ultra-light",
    "light",
    "normal",
    "regular",
    "book",
    "medium",
    "semi-bold",
    "demi-bold",
    "bold",
    "extra-bold",
    "ultra-bold",
    "black",
    "heavy",
    "extra-black",
    "ultra-black",
}

CAMEL_CASE_PATTERN = re.compile(r"[a-z][a-zA-Z0-9]*")
HEX_COLOR_PATTERN = re.compile(r"#[0-9A-Fa-f]{6}")
CURLY_REF_PATTERN = re.compile(r"\{[^{}]+\}")
SRGB_COMPONENT_TOLERANCE = 1e-4


def is_real_number(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def format_location(path_parts):
    return ".".join(path_parts) if path_parts else "<root>"


def record_issue(issues, rule_id, severity, file_label, location, message):
    issues.append({
        "ruleId": rule_id,
        "severity": severity,
        "file": file_label,
        "location": location,
        "message": message,
    })


def parse_json_no_duplicates(raw_text):
    dup_errors = []

    def object_pairs_hook(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                dup_errors.append(key)
            obj[key] = value
        return obj

    data = json.loads(raw_text, object_pairs_hook=object_pairs_hook)
    return data, dup_errors


def load_json_strict(path):
    try:
        raw_text = path.read_text(encoding="utf-8")
    except FileNotFoundError as error:
        raise ValueError(f"JSON file not found: {path} ({error})") from error
    except UnicodeDecodeError as error:
        raise ValueError(
            f"Failed to decode UTF-8 JSON file: {path} ({error})"
        ) from error

    try:
        data, dup_errors = parse_json_no_duplicates(raw_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON syntax in {path} at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error

    if dup_errors:
        unique_dups = ", ".join(dict.fromkeys(dup_errors))
        raise ValueError(
            f"Duplicate JSON object key(s) in {path}: {unique_dups}"
        )

    if not isinstance(data, dict):
        raise ValueError(
            f"Root JSON value in {path} must be an object, "
            f"got {type(data).__name__}."
        )

    return data


def validate_camel_case_name(name, location, source_label):
    if any(ch in name for ch in ("{", "}", ".")):
        raise ValueError(
            f"Invalid name '{name}' at '{location}' in {source_label}: "
            "contains forbidden character(s) ({, }, or .)."
        )
    if not CAMEL_CASE_PATTERN.fullmatch(name):
        raise ValueError(
            f"Invalid name '{name}' at '{location}' in {source_label}: "
            "does not follow camelCase convention."
        )


def validate_camel_case_tree(node, source_label, prefix=()):
    if isinstance(node, dict):
        for key, value in node.items():
            if key.startswith("$"):
                continue
            child_path = prefix + (key,)
            validate_camel_case_name(key, ".".join(child_path), source_label)
            if isinstance(value, (dict, list)):
                validate_camel_case_tree(value, source_label, child_path)
    elif isinstance(node, list):
        for index, item in enumerate(node):
            if isinstance(item, (dict, list)):
                validate_camel_case_tree(
                    item, source_label, prefix + (f"[{index}]",)
                )


def load_json_no_duplicates(path, file_label, issues):
    try:
        raw_text = path.read_text(encoding="utf-8")
    except FileNotFoundError as error:
        record_issue(
            issues,
            "VAL-001",
            "CRITICAL",
            file_label,
            "<file>",
            f"File not found: {error}",
        )
        return None
    except UnicodeDecodeError as error:
        record_issue(
            issues,
            "VAL-001",
            "CRITICAL",
            file_label,
            "<file>",
            f"Invalid UTF-8 encoding: {error}",
        )
        return None

    try:
        data, dup_errors = parse_json_no_duplicates(raw_text)
    except json.JSONDecodeError as error:
        record_issue(
            issues,
            "VAL-001",
            "CRITICAL",
            file_label,
            f"line {error.lineno}, column {error.colno}",
            f"Invalid JSON syntax: {error.msg}",
        )
        return None

    if dup_errors:
        for dup_key in dup_errors:
            record_issue(
                issues,
                "VAL-009",
                "HIGH",
                file_label,
                dup_key,
                f"Duplicate JSON object key '{dup_key}' detected.",
            )

    if not isinstance(data, dict):
        record_issue(
            issues,
            "VAL-001",
            "CRITICAL",
            file_label,
            "<root>",
            f"Root JSON value must be an object, got {type(data).__name__}.",
        )
        return None

    return data


def validate_name(name, file_label, path_parts, issues):
    location = format_location(path_parts)
    if any(ch in name for ch in ("{", "}", ".")):
        record_issue(
            issues,
            "VAL-006",
            "HIGH",
            file_label,
            location,
            f"Name '{name}' contains forbidden character(s) ({{, }}, or .).",
        )
        return

    if not CAMEL_CASE_PATTERN.fullmatch(name):
        record_issue(
            issues,
            "VAL-006",
            "HIGH",
            file_label,
            location,
            f"Name '{name}' does not follow camelCase convention.",
        )


def validate_color_value(value, file_label, location, errors):
    if not isinstance(value, dict):
        errors.append(
            f"Expected color $value to be an object, got {type(value).__name__}."
        )
        return

    allowed_keys = {"colorSpace", "components", "alpha", "hex"}
    extra_keys = sorted(set(value.keys()) - allowed_keys)
    if extra_keys:
        errors.append(
            f"Unexpected color property(ies): {', '.join(extra_keys)}."
        )

    color_space = value.get("colorSpace")
    if not isinstance(color_space, str) or color_space not in DTCG_COLOR_SPACES:
        errors.append(
            f"Invalid or missing colorSpace: {color_space!r} "
            f"(expected one of: {', '.join(sorted(DTCG_COLOR_SPACES))})."
        )
        return

    components = value.get("components")
    if not isinstance(components, list) or len(components) != 3:
        errors.append(
            "Invalid or missing components: expected a list of 3 numeric values "
            f"(or 'none'), got {components!r}."
        )
        valid_components = False
    else:
        valid_components = True
        for index, comp in enumerate(components):
            if comp == "none":
                continue
            if not is_real_number(comp):
                errors.append(
                    f"Invalid color component at index {index}: {comp!r} "
                    "(expected finite number or 'none')."
                )
                valid_components = False
            elif color_space in NORMALIZED_RGB_SPACES and not (0.0 <= comp <= 1.0):
                errors.append(
                    f"Color component at index {index} ({comp}) out of range [0, 1] "
                    f"for colorSpace '{color_space}'."
                )
                valid_components = False

    if "alpha" in value:
        alpha = value["alpha"]
        if not is_real_number(alpha) or not (0.0 <= alpha <= 1.0):
            errors.append(
                f"Invalid alpha value: {alpha!r} (expected finite number in [0, 1])."
            )

    has_hex = "hex" in value
    if color_space == "srgb" and not has_hex:
        errors.append(
            "Missing required 'hex' property for srgb primitive color token."
        )
        return

    if has_hex:
        hex_value = value["hex"]
        if not isinstance(hex_value, str) or not HEX_COLOR_PATTERN.fullmatch(hex_value):
            errors.append(
                f"Invalid hex value: {hex_value!r} "
                "(expected 6 hexadecimal digits in #RRGGBB format)."
            )
            return

        if color_space == "srgb" and valid_components:
            cleaned = hex_value[1:]
            expected = [int(cleaned[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
            for idx, (actual_c, expected_c) in enumerate(zip(components, expected)):
                if actual_c == "none":
                    continue
                if abs(actual_c - expected_c) > SRGB_COMPONENT_TOLERANCE:
                    errors.append(
                        f"sRGB component[{idx}] ({actual_c}) does not match "
                        f"hex '{hex_value}' (expected ~{expected_c:.6f}, "
                        f"diff {abs(actual_c - expected_c):.6f} > {SRGB_COMPONENT_TOLERANCE})."
                    )


def validate_dimension_value(value, errors):
    if not isinstance(value, dict):
        errors.append(
            f"Expected dimension $value to be an object with 'value' and 'unit', "
            f"got {type(value).__name__} ({value!r})."
        )
        return

    extra_keys = sorted(set(value.keys()) - {"value", "unit"})
    if extra_keys:
        errors.append(
            f"Unexpected dimension property(ies): {', '.join(extra_keys)}."
        )

    if "value" not in value:
        errors.append("Missing required dimension property 'value'.")
    elif not is_real_number(value["value"]):
        errors.append(
            f"Invalid dimension value: {value['value']!r} (expected finite number)."
        )

    if "unit" not in value:
        errors.append("Missing required dimension property 'unit'.")
    elif not isinstance(value["unit"], str) or value["unit"] not in DTCG_DIMENSION_UNITS:
        errors.append(
            f"Invalid dimension unit: {value['unit']!r} "
            f"(expected one of: {', '.join(sorted(DTCG_DIMENSION_UNITS))})."
        )


def validate_font_family_value(value, errors):
    if isinstance(value, str):
        if not value.strip():
            errors.append("fontFamily string must not be empty.")
        return

    if isinstance(value, list):
        if not value:
            errors.append("fontFamily array must not be empty.")
            return
        seen = set()
        for index, item in enumerate(value):
            if not isinstance(item, str) or not item.strip():
                errors.append(
                    f"Invalid fontFamily item at index {index}: {item!r} "
                    "(expected non-empty string)."
                )
            elif item in seen:
                errors.append(
                    f"Duplicate fontFamily entry '{item}' at index {index}."
                )
            else:
                seen.add(item)
        return

    errors.append(
        f"Invalid fontFamily $value: expected non-empty string or array of "
        f"non-empty strings, got {type(value).__name__} ({value!r})."
    )


def validate_font_weight_value(value, errors):
    if is_real_number(value):
        if not (1 <= value <= 1000):
            errors.append(
                f"fontWeight numeric value {value!r} out of DTCG range [1, 1000]."
            )
        return

    if isinstance(value, str):
        if value not in DTCG_FONT_WEIGHT_ALIASES:
            errors.append(
                f"Invalid fontWeight alias: {value!r} "
                f"(expected one of: {', '.join(sorted(DTCG_FONT_WEIGHT_ALIASES))})."
            )
        return

    errors.append(
        f"Invalid fontWeight $value: expected number in [1, 1000] or DTCG alias, "
        f"got {type(value).__name__} ({value!r})."
    )


def validate_number_value(value, errors):
    if not is_real_number(value):
        errors.append(
            f"Invalid number $value: expected finite number, "
            f"got {type(value).__name__} ({value!r})."
        )


def validate_metadata(node, file_label, location, issues):
    if "$description" in node and not isinstance(node["$description"], str):
        record_issue(
            issues,
            "VAL-007",
            "HIGH",
            file_label,
            location,
            f"Invalid $description: expected string, got {type(node['$description']).__name__}.",
        )

    if "$deprecated" in node and not isinstance(node["$deprecated"], (bool, str)):
        record_issue(
            issues,
            "VAL-007",
            "HIGH",
            file_label,
            location,
            f"Invalid $deprecated: expected boolean or string, got {type(node['$deprecated']).__name__}.",
        )

    if "$extensions" in node and not isinstance(node["$extensions"], dict):
        record_issue(
            issues,
            "VAL-007",
            "HIGH",
            file_label,
            location,
            f"Invalid $extensions: expected object, got {type(node['$extensions']).__name__}.",
        )

    for key in node:
        if key.startswith("$") and key not in ALLOWED_META_KEYS:
            record_issue(
                issues,
                "VAL-002",
                "HIGH",
                file_label,
                location,
                f"Unsupported metadata property '{key}'.",
            )


def contains_reference(value):
    if isinstance(value, str):
        return bool(CURLY_REF_PATTERN.search(value))
    if isinstance(value, list):
        return any(contains_reference(item) for item in value)
    if isinstance(value, dict):
        return any(contains_reference(v) for v in value.values())
    return False


def validate_node(
    node,
    file_label,
    path_parts,
    inherited_type,
    issues,
    seen_token_paths,
    counters,
):
    location = format_location(path_parts)
    validate_metadata(node, file_label, location, issues)

    effective_type = inherited_type
    if "$type" in node:
        declared_type = node["$type"]
        if not isinstance(declared_type, str) or declared_type not in SUPPORTED_PRIMITIVE_TYPES:
            record_issue(
                issues,
                "VAL-003",
                "HIGH",
                file_label,
                location,
                f"Invalid or unsupported $type: {declared_type!r} "
                f"(supported primitive types: {', '.join(sorted(SUPPORTED_PRIMITIVE_TYPES))}).",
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
        token_failed = False

        def token_fail(rule_id, severity, message):
            nonlocal token_failed
            token_failed = True
            record_issue(issues, rule_id, severity, file_label, location, message)

        if child_keys:
            token_fail(
                "VAL-002",
                "CRITICAL",
                f"Token object must not contain non-metadata child key(s): "
                f"{', '.join(child_keys)}.",
            )

        if location in seen_token_paths:
            prev_file = seen_token_paths[location]
            token_fail(
                "VAL-009",
                "HIGH",
                f"Duplicate logical token path '{location}' "
                f"(already defined in {prev_file}).",
            )
        else:
            seen_token_paths[location] = file_label

        value = node["$value"]
        if contains_reference(value):
            token_fail(
                "VAL-004",
                "CRITICAL",
                "Primitive token must not contain token references in $value.",
            )

        if effective_type is None:
            if "$type" not in node:
                token_fail(
                    "VAL-003",
                    "HIGH",
                    "Token is missing a resolvable $type (neither declared nor inherited).",
                )
        else:
            value_errors = []
            if effective_type == "color":
                validate_color_value(value, file_label, location, value_errors)
            elif effective_type == "dimension":
                validate_dimension_value(value, value_errors)
            elif effective_type == "fontFamily":
                validate_font_family_value(value, value_errors)
            elif effective_type == "fontWeight":
                validate_font_weight_value(value, value_errors)
            elif effective_type == "number":
                validate_number_value(value, value_errors)

            for err in value_errors:
                token_fail("VAL-007", "HIGH", err)

        if token_failed:
            counters["failed"] += 1
        else:
            counters["passed"] += 1
        return

    if not child_keys:
        if path_parts:
            record_issue(
                issues,
                "VAL-002",
                "CRITICAL",
                file_label,
                location,
                "Token or group definition is missing '$value' (and has no child definitions).",
            )
        return

    for key in child_keys:
        child = node[key]
        child_path = path_parts + [key]
        validate_name(key, file_label, child_path, issues)
        if isinstance(child, dict):
            validate_node(
                child,
                file_label,
                child_path,
                effective_type,
                issues,
                seen_token_paths,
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


def rel_label(path):
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def validate_files(file_paths):
    issues = []
    seen_token_paths = {}
    file_results = []
    total_tokens = 0
    total_passed = 0
    total_failed = 0

    for path in file_paths:
        label = rel_label(path)
        file_issues = []
        counters = {"total": 0, "passed": 0, "failed": 0}

        data = load_json_no_duplicates(path, label, file_issues)
        if data is not None:
            validate_node(
                data,
                label,
                [],
                None,
                file_issues,
                seen_token_paths,
                counters,
            )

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

    return {
        "files": file_results,
        "totalTokens": total_tokens,
        "passedTokens": total_passed,
        "failedTokens": total_failed,
        "issues": issues,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Validate Primitive Design Tokens against DTCG 2025.10 and TOK-ARCH-001 rules."
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Optional primitive JSON files to validate (defaults to color.json, spacing.json, typography.json).",
    )
    args = parser.parse_args()

    targets = [Path(f).resolve() for f in args.files] if args.files else DEFAULT_FILES
    result = validate_files(targets)

    print("========== PRIMITIVE TOKENS VALIDATION ==========")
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
