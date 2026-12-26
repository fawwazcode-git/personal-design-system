"""Independent validator and 120-theme cascade parity verifier for generated PDS CSS.

Independently validates the constrained CSS subset under build/css/ without
importing naming or serialization helpers from scripts/build_css.py:
- Structural CSS grammar, strict quoted font-family syntax, and type-aware values.
- Explicit per-file @layer verification and global @layer order declaration.
- Duplicate property declarations and independent naming collision checks.
- Unresolved var() and DTCG {...} references.
- Complete manifest.json schema, metadata, partition, and inventory validation.
- Independent 120-theme parity against freshly built build_theme.py outputs
  (14,160 semantic + 16,320 component = 30,480 checks) and 160 primitive tokens.
- Omitted default attributes, multi-level scoped theme roots, nested partial
  theme roots (brand-only, mode-only, neutral-only), and nested WCAG contrast.
"""
import argparse
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from audit_theme_accessibility import contrast_ratio
from build_theme import (
    BUILD_DIR,
    PRIMITIVE_FILES,
    ROOT,
    THEME_OUTPUT_SCHEMA_VERSION,
    build as build_theme_combination,
    load_and_validate_registry,
    load_token_layer,
)
from validate_primitives import SUPPORTED_PRIMITIVE_TYPES, load_json_strict

DEFAULT_CSS_DIR = BUILD_DIR / "css"
EXPECTED_CSS_SCHEMA_VERSION = "1.0.0"
EXPECTED_CSS_PREFIX = "--pds"
EXPECTED_CSS_LAYERS = (
    "pds.primitives",
    "pds.base",
    "pds.mode",
    "pds.brand",
    "pds.components",
)

CAMEL_SPLIT_RE = re.compile(r"([a-z0-9])([A-Z])")
CSS_VAR_NAME_RE = re.compile(
    r"^--pds-(?:semantic|component|internal-primitive)-[a-z0-9-]+$"
)
VAR_CALL_RE = re.compile(r"^var\((--pds-semantic-[a-z0-9-]+)\)$")
HEX_VALUE_RE = re.compile(r"^#[0-9A-F]{6}$")
DIM_VALUE_RE = re.compile(r"^-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:px|rem)$")
NUM_VALUE_RE = re.compile(r"^(?:0|[1-9][0-9]*)(?:\.[0-9]+)?$")
UNQUOTED_FONT_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
QUOTED_FONT_RE = re.compile(r'^"(?:[^"\\]|\\["\\])+"$')
IMPORT_RE = re.compile(r'^@import\s+"\./([^"]+\.css)"\s*;$')
LAYER_ORDER_RE = re.compile(r"^@layer\s+([A-Za-z0-9_.,\s-]+)\s*;$")
LAYER_BLOCK_RE = re.compile(r"^@layer\s+([A-Za-z0-9_.-]+)\s*\{$")
DTCG_REF_LEAK_RE = re.compile(r"\{[A-Za-z][A-Za-z0-9_.]*\}")

SIMPLE_SELECTOR_TOKEN_RE = re.compile(
    r":root"
    r"|:not\(\[(data-pds-(?:mode|brand|neutral))\]\)"
    r"|\[(data-pds-(?:mode|brand|neutral))(?:=\"([A-Za-z][A-Za-z0-9]*)\")?\]"
)


def independent_kebab(segment):
    return CAMEL_SPLIT_RE.sub(r"\1-\2", segment).lower()


def independent_css_var_name(layer, path_parts):
    prefix_map = {
        "semantic": f"{EXPECTED_CSS_PREFIX}-semantic",
        "component": f"{EXPECTED_CSS_PREFIX}-component",
        "primitive": f"{EXPECTED_CSS_PREFIX}-internal-primitive",
    }
    if layer not in prefix_map:
        raise ValueError(f"Unsupported layer: {layer!r}")
    return prefix_map[layer] + "-" + "-".join(independent_kebab(p) for p in path_parts)


def independent_format_value(value, effective_type, label):
    if effective_type == "color":
        if not isinstance(value, dict) or not isinstance(value.get("hex"), str):
            raise ValueError(f"Invalid color object at '{label}'")
        return value["hex"].upper()
    if effective_type == "dimension":
        if (
            not isinstance(value, dict)
            or "value" not in value
            or "unit" not in value
            or isinstance(value["value"], bool)
        ):
            raise ValueError(f"Invalid dimension object at '{label}'")
        num = value["value"]
        if isinstance(num, float) and num.is_integer():
            num = int(num)
        return f"{num}{value['unit']}"
    if effective_type == "fontFamily":
        families = [value] if isinstance(value, str) else value
        if not isinstance(families, list) or not families:
            raise ValueError(f"Invalid fontFamily at '{label}'")
        out = []
        for fam in families:
            escaped = fam.replace("\\", "\\\\").replace('"', '\\"')
            if re.search(r"[^A-Za-z0-9_-]", fam):
                out.append(f'"{escaped}"')
            else:
                out.append(fam)
        return ", ".join(out)
    if effective_type in ("fontWeight", "number"):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Invalid {effective_type} at '{label}'")
        num = int(value) if isinstance(value, float) and value.is_integer() else value
        return str(num)
    raise ValueError(f"Unsupported effective $type {effective_type!r} at '{label}'")


def walk_dtcg_leaves(node, prefix=(), inherited_type=None):
    if not isinstance(node, dict):
        return
    eff_type = node.get("$type", inherited_type)
    if "$value" in node:
        if eff_type not in SUPPORTED_PRIMITIVE_TYPES:
            raise ValueError(
                f"Missing or unsupported effective $type {eff_type!r} at '{'.'.join(prefix)}'"
            )
        yield prefix, node["$value"], eff_type
        return
    for key in sorted(k for k in node if not k.startswith("$")):
        yield from walk_dtcg_leaves(node[key], prefix + (key,), eff_type)


def collect_independent_ground_truth():
    """Independently derive expected values and DTCG types from build_theme.py and tokens/."""
    combinations, expected_count, default_cfg, _ = load_and_validate_registry()

    # Primitives directly from tokens/primitives/*.json
    primitive_tree = load_token_layer("primitives", "primitive", PRIMITIVE_FILES)
    primitive_expected = {}
    expected_types = {}
    seen_vars = {}

    for path_parts, val, eff_type in walk_dtcg_leaves(primitive_tree):
        css_var = independent_css_var_name("primitive", path_parts)
        if css_var in seen_vars:
            raise ValueError(
                f"CSS variable collision '{css_var}': {seen_vars[css_var]} vs primitive.{'.'.join(path_parts)}"
            )
        seen_vars[css_var] = f"primitive.{'.'.join(path_parts)}"
        primitive_expected[css_var] = independent_format_value(
            val, eff_type, f"primitive.{'.'.join(path_parts)}"
        )
        expected_types[css_var] = eff_type

    # Resolved 120 themes directly from build_theme.build() (both semantic and component!)
    themes_semantic = {}
    themes_component = {}
    palette_categories = {}
    modes = set()
    neutrals = set()
    component_names = set()

    for combo in combinations:
        mode = combo["mode"]
        category = combo["brandPalette"]["category"]
        palette_id = combo["brandPalette"]["id"]
        neutral = combo["neutralProfile"]

        payload = build_theme_combination(mode, category, palette_id, neutral)
        if payload.get("schemaVersion") != THEME_OUTPUT_SCHEMA_VERSION:
            raise ValueError(
                f"Unexpected theme schemaVersion {payload.get('schemaVersion')!r} for "
                f"{mode}/{category}/{palette_id}/{neutral}"
            )
        theme_obj = payload["theme"]

        sem_map = {}
        for path_parts, val, eff_type in walk_dtcg_leaves(theme_obj["semantic"]):
            css_var = independent_css_var_name("semantic", path_parts)
            if css_var in seen_vars and seen_vars[css_var] != f"semantic.{'.'.join(path_parts)}":
                raise ValueError(
                    f"CSS variable collision '{css_var}': {seen_vars[css_var]} vs semantic.{'.'.join(path_parts)}"
                )
            seen_vars[css_var] = f"semantic.{'.'.join(path_parts)}"
            sem_map[css_var] = independent_format_value(
                val, eff_type, f"semantic.{'.'.join(path_parts)}"
            )
            expected_types[css_var] = eff_type

        comp_map = {}
        for comp_name, comp_tree in sorted(theme_obj.get("component", {}).items()):
            component_names.add(comp_name)
            for path_parts, val, eff_type in walk_dtcg_leaves(comp_tree):
                full_parts = (comp_name,) + path_parts
                css_var = independent_css_var_name("component", full_parts)
                if css_var in seen_vars and seen_vars[css_var] != f"component.{'.'.join(full_parts)}":
                    raise ValueError(
                        f"CSS variable collision '{css_var}': {seen_vars[css_var]} vs component.{'.'.join(full_parts)}"
                    )
                seen_vars[css_var] = f"component.{'.'.join(full_parts)}"
                comp_map[css_var] = independent_format_value(
                    val, eff_type, f"component.{'.'.join(full_parts)}"
                )
                expected_types[css_var] = "componentAlias"

        themes_semantic[(mode, palette_id, neutral)] = sem_map
        themes_component[(mode, palette_id, neutral)] = comp_map
        palette_categories[palette_id] = category
        modes.add(mode)
        neutrals.add(neutral)

    if len(themes_semantic) != expected_count:
        raise ValueError(f"Expected {expected_count} themes, got {len(themes_semantic)}")

    # Independently compute expected semantic partition counts
    sample_sem_vars = sorted(next(iter(themes_semantic.values())).keys())
    part_counts = {"invariant": 0, "modeNeutral": 0, "brandOnly": 0, "brandCoupled": 0}
    for var in sample_sem_vars:
        vals = {k: themes_semantic[k][var] for k in themes_semantic}
        if len(set(vals.values())) == 1:
            part_counts["invariant"] += 1
            continue

        def determined_by(proj):
            seen = {}
            for k, v in vals.items():
                pk = proj(k)
                if pk in seen and seen[pk] != v:
                    return False
                seen[pk] = v
            return True

        if determined_by(lambda k: (k[0], k[2])):
            part_counts["modeNeutral"] += 1
        elif determined_by(lambda k: (k[1],)):
            part_counts["brandOnly"] += 1
        else:
            part_counts["brandCoupled"] += 1

    return {
        "default": default_cfg,
        "modes": sorted(modes),
        "neutrals": sorted(neutrals),
        "paletteCategories": dict(sorted(palette_categories.items())),
        "componentNames": sorted(component_names),
        "primitiveExpected": primitive_expected,
        "themesSemantic": themes_semantic,
        "themesComponent": themes_component,
        "expectedTypes": expected_types,
        "semanticPartition": part_counts,
    }


def strip_css_comments(text, file_label, errors):
    output = []
    index = 0
    length = len(text)
    while index < length:
        if text.startswith("/*", index):
            end = text.find("*/", index + 2)
            if end == -1:
                errors.append(f"{file_label}: unclosed CSS comment at offset {index}")
                break
            output.append("\n" * text[index : end + 2].count("\n"))
            index = end + 2
        else:
            output.append(text[index])
            index += 1
    return "".join(output)


def check_balanced_delimiters(text, file_label, errors):
    brace_depth = 0
    paren_depth = 0
    in_string = False
    escaped = False
    for ch in text:
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch == "{":
            brace_depth += 1
        elif ch == "}":
            brace_depth -= 1
            if brace_depth < 0:
                errors.append(f"{file_label}: unmatched closing brace '}}'")
                return False
        elif ch == "(":
            paren_depth += 1
        elif ch == ")":
            paren_depth -= 1
            if paren_depth < 0:
                errors.append(f"{file_label}: unmatched closing parenthesis ')'")
                return False
    if in_string:
        errors.append(f"{file_label}: unclosed string literal")
        return False
    if brace_depth != 0:
        errors.append(f"{file_label}: unbalanced braces (depth={brace_depth})")
        return False
    if paren_depth != 0:
        errors.append(f"{file_label}: unbalanced parentheses (depth={paren_depth})")
        return False
    return True


def parse_selector(selector_str, file_label, errors):
    cleaned = selector_str.strip()
    if not cleaned:
        errors.append(f"{file_label}: empty selector")
        return None

    pos = 0
    requires_root = False
    present_attrs = {}
    absent_attrs = set()
    specificity = [0, 0, 0]

    while pos < len(cleaned):
        match = SIMPLE_SELECTOR_TOKEN_RE.match(cleaned, pos)
        if not match:
            errors.append(
                f"{file_label}: unsupported selector syntax {cleaned!r} at offset {pos}"
            )
            return None
        token = match.group(0)
        if token == ":root":
            requires_root = True
            specificity[1] += 1
        elif match.group(1):
            absent_attrs.add(match.group(1))
            specificity[1] += 1
        elif match.group(2):
            attr_name = match.group(2)
            attr_val = match.group(3)
            if attr_name in present_attrs and present_attrs[attr_name] != attr_val:
                errors.append(
                    f"{file_label}: conflicting attribute predicate in selector {cleaned!r}"
                )
                return None
            present_attrs[attr_name] = attr_val
            specificity[1] += 1
        pos = match.end()

    return {
        "raw": cleaned,
        "requiresRoot": requires_root,
        "presentAttrs": present_attrs,
        "absentAttrs": absent_attrs,
        "specificity": tuple(specificity),
    }


def split_css_comma_list(value):
    """Split a CSS comma-separated list while respecting double-quoted strings."""
    parts = []
    current = []
    in_quotes = False
    escaped = False
    for ch in value:
        if in_quotes:
            current.append(ch)
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_quotes = False
        else:
            if ch == '"':
                in_quotes = True
                current.append(ch)
            elif ch == ",":
                parts.append("".join(current).strip())
                current = []
            else:
                current.append(ch)
    if in_quotes:
        return None
    parts.append("".join(current).strip())
    return parts


def is_valid_font_family_value(value):
    parts = split_css_comma_list(value)
    if not parts or any(not p for p in parts):
        return False
    for part in parts:
        if QUOTED_FONT_RE.fullmatch(part):
            continue
        if UNQUOTED_FONT_RE.fullmatch(part):
            continue
        return False
    return True


def validate_css_property_value(prop, value, file_label, errors, expected_types=None):
    if prop == "color-scheme":
        if value not in ("light", "dark"):
            errors.append(f"{file_label}: invalid color-scheme value {value!r}")
        return

    if not CSS_VAR_NAME_RE.fullmatch(prop):
        errors.append(f"{file_label}: invalid custom property name {prop!r}")
        return

    if DTCG_REF_LEAK_RE.search(value):
        errors.append(
            f"{file_label}: unresolved DTCG reference leaked into {prop}: {value!r}"
        )
        return

    expected_type = expected_types.get(prop) if expected_types is not None else None
    if expected_types is not None and expected_type is None:
        errors.append(
            f"{file_label}: unknown custom property {prop!r} not backed by any source token"
        )
        return

    if prop.startswith("--pds-component-") or expected_type == "componentAlias":
        if not VAR_CALL_RE.fullmatch(value):
            errors.append(
                f"{file_label}: component property {prop} must be a var(--pds-semantic-...) alias, got {value!r}"
            )
        return

    if expected_type == "color":
        if not HEX_VALUE_RE.fullmatch(value):
            errors.append(
                f"{file_label}: invalid color CSS value for {prop}: {value!r} (expected #RRGGBB)"
            )
        return

    if expected_type == "dimension":
        if not DIM_VALUE_RE.fullmatch(value):
            errors.append(
                f"{file_label}: invalid dimension CSS value for {prop}: {value!r} (expected px or rem)"
            )
        return

    if expected_type in ("fontWeight", "number"):
        if not NUM_VALUE_RE.fullmatch(value):
            errors.append(
                f"{file_label}: invalid {expected_type} CSS value for {prop}: {value!r}"
            )
        return

    if expected_type == "fontFamily":
        if not is_valid_font_family_value(value):
            errors.append(
                f"{file_label}: invalid fontFamily CSS value for {prop}: {value!r}"
            )
        return

    # Fallback when called without expected_types (strict syntax check)
    if (
        HEX_VALUE_RE.fullmatch(value)
        or DIM_VALUE_RE.fullmatch(value)
        or NUM_VALUE_RE.fullmatch(value)
        or is_valid_font_family_value(value)
    ):
        return

    errors.append(f"{file_label}: invalid CSS value for {prop}: {value!r}")


def parse_css_file(css_path, css_root, errors, expected_types=None):
    rel_label = str(css_path.relative_to(css_root).as_posix())
    raw_text = css_path.read_text(encoding="utf-8")

    if DTCG_REF_LEAK_RE.search(raw_text):
        errors.append(f"{rel_label}: contains raw DTCG '{{...}}' reference string")

    stripped = strip_css_comments(raw_text, rel_label, errors)
    if not check_balanced_delimiters(stripped, rel_label, errors):
        return {
            "file": rel_label,
            "layerOrders": [],
            "imports": [],
            "rules": [],
            "layersUsed": [],
        }

    layer_orders = []
    imports = []
    rules = []
    layers_used = []

    lines = [line.strip() for line in stripped.splitlines() if line.strip()]
    idx = 0
    while idx < len(lines):
        line = lines[idx]

        imp_match = IMPORT_RE.fullmatch(line)
        if imp_match:
            imports.append(imp_match.group(1))
            idx += 1
            continue

        order_match = LAYER_ORDER_RE.fullmatch(line)
        if order_match:
            order_list = [
                item.strip() for item in order_match.group(1).split(",") if item.strip()
            ]
            layer_orders.append(tuple(order_list))
            idx += 1
            continue

        block_match = LAYER_BLOCK_RE.fullmatch(line)
        if block_match:
            layer_name = block_match.group(1)
            layers_used.append(layer_name)
            idx += 1
            while idx < len(lines) and lines[idx] != "}":
                selector_lines = []
                while idx < len(lines) and "{" not in lines[idx] and lines[idx] != "}":
                    selector_lines.append(lines[idx])
                    idx += 1
                if idx >= len(lines) or lines[idx] == "}":
                    errors.append(
                        f"{rel_label}: malformed rule block inside @layer {layer_name}"
                    )
                    break
                header_line = lines[idx]
                before_brace, _, after_brace = header_line.partition("{")
                if before_brace.strip():
                    selector_lines.append(before_brace.strip())
                if after_brace.strip():
                    errors.append(
                        f"{rel_label}: unexpected trailing content after '{{': {after_brace!r}"
                    )
                selector_text = " ".join(selector_lines)
                parsed_selectors = []
                for sel_part in selector_text.split(","):
                    parsed = parse_selector(sel_part, rel_label, errors)
                    if parsed is not None:
                        parsed_selectors.append(parsed)
                idx += 1

                decls = {}
                while idx < len(lines) and lines[idx] != "}":
                    decl_line = lines[idx]
                    if not decl_line.endswith(";"):
                        errors.append(
                            f"{rel_label}: declaration missing trailing ';': {decl_line!r}"
                        )
                        idx += 1
                        continue
                    body = decl_line[:-1]
                    if ":" not in body:
                        errors.append(
                            f"{rel_label}: invalid declaration syntax: {decl_line!r}"
                        )
                        idx += 1
                        continue
                    prop, _, val = body.partition(":")
                    prop = prop.strip()
                    val = val.strip()
                    if prop in decls:
                        errors.append(
                            f"{rel_label}: duplicate property '{prop}' in rule '{selector_text}'"
                        )
                    validate_css_property_value(
                        prop, val, rel_label, errors, expected_types=expected_types
                    )
                    decls[prop] = val
                    idx += 1

                if idx >= len(lines) or lines[idx] != "}":
                    errors.append(
                        f"{rel_label}: unclosed rule block for selector '{selector_text}'"
                    )
                    break
                rules.append({
                    "file": rel_label,
                    "layer": layer_name,
                    "selectors": parsed_selectors,
                    "declarations": decls,
                })
                idx += 1

            if idx >= len(lines) or lines[idx] != "}":
                errors.append(f"{rel_label}: unclosed @layer {layer_name} block")
                break
            idx += 1
            continue

        errors.append(f"{rel_label}: unexpected top-level CSS statement: {line!r}")
        idx += 1

    return {
        "file": rel_label,
        "layerOrders": layer_orders,
        "imports": imports,
        "rules": rules,
        "layersUsed": layers_used,
    }


def load_entry_point_rules(
    entry_rel_path, css_root, parsed_cache, errors, expected_types=None, stack=None
):
    stack = stack or []
    entry_path = (css_root / entry_rel_path).resolve()
    css_root_resolved = css_root.resolve()
    if css_root_resolved not in entry_path.parents and entry_path != css_root_resolved:
        errors.append(f"Import escapes CSS root: {entry_rel_path}")
        return [], []
    if not entry_path.exists():
        errors.append(f"Missing CSS file referenced by import: {entry_rel_path}")
        return [], []

    rel_norm = str(entry_path.relative_to(css_root_resolved).as_posix())
    if rel_norm in stack:
        errors.append(f"Circular CSS @import detected: {' -> '.join(stack + [rel_norm])}")
        return [], []

    parsed = parsed_cache.get(rel_norm)
    if parsed is None:
        parsed = parse_css_file(
            entry_path, css_root_resolved, errors, expected_types=expected_types
        )
        parsed_cache[rel_norm] = parsed

    layer_orders = list(parsed["layerOrders"])
    rules = []

    parent_rel = Path(rel_norm).parent
    for imp in parsed["imports"]:
        child_rel = str((parent_rel / imp).as_posix())
        child_orders, child_rules = load_entry_point_rules(
            child_rel,
            css_root_resolved,
            parsed_cache,
            errors,
            expected_types=expected_types,
            stack=stack + [rel_norm],
        )
        layer_orders.extend(child_orders)
        rules.extend(child_rules)

    rules.extend(parsed["rules"])
    return layer_orders, rules


def selector_matches_element(selector, element):
    if selector["requiresRoot"] and not element["isRoot"]:
        return False
    attrs = element["attrs"]
    for absent_name in selector["absentAttrs"]:
        if absent_name in attrs:
            return False
    for attr_name, expected_val in selector["presentAttrs"].items():
        if attr_name not in attrs:
            return False
        if expected_val is not None and attrs[attr_name] != expected_val:
            return False
    return True


def evaluate_cascade_chain(elements, rules, layer_order):
    """Simulate CSS cascade, inheritance, and local var() evaluation across nested elements."""
    layer_rank = {name: idx for idx, name in enumerate(layer_order)}
    computed_per_element = []
    parent_computed = {}

    for element in elements:
        element_props = dict(parent_computed)

        matched = []
        for source_idx, rule in enumerate(rules):
            rank = layer_rank.get(rule["layer"])
            if rank is None:
                raise ValueError(f"Rule uses undeclared layer {rule['layer']!r}")
            best_spec = None
            for sel in rule["selectors"]:
                if selector_matches_element(sel, element):
                    if best_spec is None or sel["specificity"] > best_spec:
                        best_spec = sel["specificity"]
            if best_spec is not None:
                matched.append((rank, best_spec, source_idx, rule["declarations"]))

        matched.sort(key=lambda item: (item[0], item[1], item[2]))
        declared_on_element = {}
        for _, _, _, decls in matched:
            for prop, val in decls.items():
                declared_on_element[prop] = val
                element_props[prop] = val

        resolved = dict(element_props)

        def resolve_prop(prop_name, seen=None):
            seen = seen or set()
            val = resolved[prop_name]
            match = VAR_CALL_RE.fullmatch(val)
            if not match:
                return val
            target = match.group(1)
            if target in seen:
                raise ValueError(f"Circular var() reference: {target}")
            if target not in resolved:
                raise ValueError(f"Unresolved var({target}) referenced by {prop_name}")
            return resolve_prop(target, seen | {prop_name})

        for prop in list(declared_on_element):
            resolved[prop] = resolve_prop(prop)

        computed_per_element.append(resolved)
        parent_computed = resolved

    return computed_per_element


def validate_manifest(manifest, truth, target_dir, errors):
    if not isinstance(manifest, dict):
        errors.append("manifest.json: root must be a JSON object")
        return set()

    if manifest.get("cssSchemaVersion") != EXPECTED_CSS_SCHEMA_VERSION:
        errors.append(
            f"manifest.json cssSchemaVersion mismatch: got {manifest.get('cssSchemaVersion')!r}, "
            f"expected {EXPECTED_CSS_SCHEMA_VERSION!r}"
        )
    if manifest.get("themeSchemaVersion") != THEME_OUTPUT_SCHEMA_VERSION:
        errors.append(
            f"manifest.json themeSchemaVersion mismatch: got {manifest.get('themeSchemaVersion')!r}, "
            f"expected {THEME_OUTPUT_SCHEMA_VERSION!r}"
        )
    if manifest.get("prefix") != EXPECTED_CSS_PREFIX:
        errors.append(
            f"manifest.json prefix mismatch: got {manifest.get('prefix')!r}, expected {EXPECTED_CSS_PREFIX!r}"
        )
    if tuple(manifest.get("layers", ())) != EXPECTED_CSS_LAYERS:
        errors.append(
            f"manifest.json layers mismatch: got {manifest.get('layers')!r}, expected {list(EXPECTED_CSS_LAYERS)!r}"
        )

    # Validate attributes contract
    attrs = manifest.get("attributes")
    if (
        not isinstance(attrs, dict)
        or attrs.get("mode") != "data-pds-mode"
        or attrs.get("brand") != "data-pds-brand"
        or attrs.get("neutral") != "data-pds-neutral"
        or not isinstance(attrs.get("scopingRule"), str)
        or not attrs["scopingRule"].strip()
    ):
        errors.append(f"manifest.json attributes contract invalid: {attrs!r}")

    # Validate defaultTheme against registry
    default_cfg = truth["default"]
    expected_default = {
        "mode": default_cfg["mode"],
        "brandPalette": {
            "category": default_cfg["brandPalette"]["category"],
            "id": default_cfg["brandPalette"]["id"],
        },
        "neutralProfile": default_cfg["neutralProfile"],
    }
    if manifest.get("defaultTheme") != expected_default:
        errors.append(
            f"manifest.json defaultTheme mismatch: got {manifest.get('defaultTheme')!r}, "
            f"expected {expected_default!r}"
        )

    # Validate tokenCounts and themeCount
    prim_count = len(truth["primitiveExpected"])
    sem_count = len(next(iter(truth["themesSemantic"].values())))
    comp_count = len(next(iter(truth["themesComponent"].values())))
    expected_counts = {
        "primitive": prim_count,
        "semantic": sem_count,
        "component": comp_count,
        "total": prim_count + sem_count + comp_count,
    }
    if manifest.get("tokenCounts") != expected_counts:
        errors.append(
            f"manifest.json tokenCounts mismatch: got {manifest.get('tokenCounts')!r}, "
            f"expected {expected_counts!r}"
        )
    if manifest.get("themeCount") != len(truth["themesSemantic"]):
        errors.append(
            f"manifest.json themeCount mismatch: got {manifest.get('themeCount')!r}, "
            f"expected {len(truth['themesSemantic'])}"
        )

    # Validate semanticPartition
    if manifest.get("semanticPartition") != truth["semanticPartition"]:
        errors.append(
            f"manifest.json semanticPartition mismatch: got {manifest.get('semanticPartition')!r}, "
            f"expected {truth['semanticPartition']!r}"
        )

    # Validate entryPoints
    expected_entry_points = {
        "default": "index.css",
        "allThemes": "all-themes.css",
        "layers": "layers.css",
        "base": "base.css",
        "components": "components/index.css",
        "primitivesInternal": "primitives.css",
    }
    if manifest.get("entryPoints") != expected_entry_points:
        errors.append(
            f"manifest.json entryPoints mismatch: got {manifest.get('entryPoints')!r}, "
            f"expected {expected_entry_points!r}"
        )

    # Validate files inventory and brands[*].category
    expected_modes = sorted(
        f"modes/{m}-{n}.css" for m in truth["modes"] for n in truth["neutrals"]
    )
    expected_brands = [
        {"id": pid, "category": cat, "file": f"brands/{pid}.css"}
        for pid, cat in sorted(truth["paletteCategories"].items())
    ]
    expected_components = sorted(
        f"components/{c}.css" for c in truth["componentNames"]
    )
    files_obj = manifest.get("files")
    if not isinstance(files_obj, dict):
        errors.append("manifest.json missing 'files' object")
        return set()

    if files_obj.get("modes") != expected_modes:
        errors.append(
            f"manifest.json files.modes mismatch: got {files_obj.get('modes')!r}"
        )
    if files_obj.get("brands") != expected_brands:
        errors.append(
            "manifest.json files.brands mismatch (id, category, or file path does not match registry)"
        )
    if files_obj.get("components") != expected_components:
        errors.append(
            f"manifest.json files.components mismatch: got {files_obj.get('components')!r}"
        )

    expected_rel_files = (
        {"manifest.json"}
        | set(expected_entry_points.values())
        | set(expected_modes)
        | {entry["file"] for entry in expected_brands}
        | set(expected_components)
    )
    return expected_rel_files


def validate_file_layers(parsed_cache, errors):
    """Assert each generated CSS file category uses its exact expected @layer."""
    entry_only_files = {"layers.css", "index.css", "all-themes.css", "components/index.css"}
    for rel_path, parsed in sorted(parsed_cache.items()):
        layers = parsed["layersUsed"]
        if rel_path in entry_only_files:
            if layers or parsed["rules"]:
                errors.append(
                    f"{rel_path}: entry-point file must not contain @layer rule blocks (found {layers})"
                )
        elif rel_path == "primitives.css":
            if layers != ["pds.primitives"]:
                errors.append(
                    f"{rel_path}: expected @layer ['pds.primitives'], got {layers}"
                )
        elif rel_path == "base.css":
            if layers != ["pds.base"]:
                errors.append(
                    f"{rel_path}: expected @layer ['pds.base'], got {layers}"
                )
        elif rel_path.startswith("modes/"):
            if layers != ["pds.mode"]:
                errors.append(
                    f"{rel_path}: expected @layer ['pds.mode'], got {layers}"
                )
        elif rel_path.startswith("brands/"):
            if layers != ["pds.brand"]:
                errors.append(
                    f"{rel_path}: expected @layer ['pds.brand'], got {layers}"
                )
        elif rel_path.startswith("components/"):
            if layers != ["pds.components"]:
                errors.append(
                    f"{rel_path}: expected @layer ['pds.components'], got {layers}"
                )
        else:
            errors.append(f"{rel_path}: unexpected CSS file location")


def validate_css_distribution(css_dir=None):
    target_dir = Path(css_dir).resolve() if css_dir is not None else DEFAULT_CSS_DIR.resolve()
    errors = []

    if not target_dir.exists() or not target_dir.is_dir():
        return {
            "passed": False,
            "errors": [f"CSS output directory does not exist: {target_dir}"],
            "stats": {},
        }

    manifest_path = target_dir / "manifest.json"
    if not manifest_path.exists():
        return {
            "passed": False,
            "errors": [f"Missing manifest.json in {target_dir}"],
            "stats": {},
        }

    manifest = load_json_strict(manifest_path)
    truth = collect_independent_ground_truth()
    expected_types = truth["expectedTypes"]

    # 1. Manifest & file inventory validation
    expected_rel_files = validate_manifest(manifest, truth, target_dir, errors)
    actual_rel_files = {
        str(p.relative_to(target_dir).as_posix())
        for p in target_dir.rglob("*")
        if p.is_file()
    }
    missing_files = sorted(expected_rel_files - actual_rel_files)
    extra_files = sorted(actual_rel_files - expected_rel_files)
    if missing_files:
        errors.append(f"Missing expected generated file(s): {', '.join(missing_files)}")
    if extra_files:
        errors.append(f"Unexpected extra file(s) in CSS output: {', '.join(extra_files)}")

    # 2. Strict type-aware CSS syntax parsing & per-file @layer verification
    parsed_cache = {}
    css_files = sorted(p for p in target_dir.rglob("*.css") if p.is_file())
    for css_file in css_files:
        rel_norm = str(css_file.relative_to(target_dir).as_posix())
        parsed_cache[rel_norm] = parse_css_file(
            css_file, target_dir, errors, expected_types=expected_types
        )

    validate_file_layers(parsed_cache, errors)

    # 3. Validate layers.css & entry point import contracts
    layers_parsed = parsed_cache.get("layers.css")
    if not layers_parsed or layers_parsed["layerOrders"] != [EXPECTED_CSS_LAYERS]:
        errors.append(
            f"layers.css must declare exact @layer order {', '.join(EXPECTED_CSS_LAYERS)}"
        )

    index_parsed = parsed_cache.get("index.css")
    all_themes_parsed = parsed_cache.get("all-themes.css")
    if index_parsed:
        if not index_parsed["imports"] or index_parsed["imports"][0] != "layers.css":
            errors.append("index.css must import ./layers.css first")
        if "primitives.css" in index_parsed["imports"]:
            errors.append("index.css must not import opt-in primitives.css")
    if all_themes_parsed:
        if not all_themes_parsed["imports"] or all_themes_parsed["imports"][0] != "layers.css":
            errors.append("all-themes.css must import ./layers.css first")
        if "primitives.css" in all_themes_parsed["imports"]:
            errors.append("all-themes.css must not import opt-in primitives.css")

    # 4. Validate primitives.css (160/160 independent parity)
    prim_parsed = parsed_cache.get("primitives.css")
    primitive_checks = 0
    if prim_parsed and len(prim_parsed["rules"]) == 1:
        prim_decls = prim_parsed["rules"][0]["declarations"]
        expected_prim = truth["primitiveExpected"]
        if set(prim_decls.keys()) != set(expected_prim.keys()):
            errors.append(
                f"primitives.css key mismatch: got {len(prim_decls)}, expected {len(expected_prim)}"
            )
        for prop, exp_val in sorted(expected_prim.items()):
            primitive_checks += 1
            if prim_decls.get(prop) != exp_val:
                errors.append(
                    f"primitives.css mismatch for {prop}: got {prim_decls.get(prop)!r}, expected {exp_val!r}"
                )
    elif prim_parsed:
        errors.append("primitives.css must contain exactly one rule block")

    # 5. Validate base.css theme-root coverage & unresolved var() targets
    base_parsed = parsed_cache.get("base.css")
    base_semantic_vars = set()
    if base_parsed and len(base_parsed["rules"]) == 1:
        base_rule = base_parsed["rules"][0]
        base_sel_raws = {s["raw"] for s in base_rule["selectors"]}
        required_base_sels = {":root", "[data-pds-mode]", "[data-pds-brand]", "[data-pds-neutral]"}
        if not required_base_sels.issubset(base_sel_raws):
            errors.append(
                f"base.css must reset semantic tokens on all theme roots {sorted(required_base_sels)}, "
                f"got {sorted(base_sel_raws)}"
            )
        base_semantic_vars = {
            k for k in base_rule["declarations"] if k.startswith("--pds-semantic-")
        }
        expected_sem_count = len(next(iter(truth["themesSemantic"].values())))
        if len(base_semantic_vars) != expected_sem_count:
            errors.append(
                f"base.css semantic count mismatch: got {len(base_semantic_vars)}, expected {expected_sem_count}"
            )
    else:
        errors.append("base.css must contain exactly one rule block")

    for rel_path, parsed in sorted(parsed_cache.items()):
        if not rel_path.startswith("components/") or rel_path == "components/index.css":
            continue
        for rule in parsed["rules"]:
            for prop, val in rule["declarations"].items():
                match = VAR_CALL_RE.fullmatch(val)
                if match and match.group(1) not in base_semantic_vars:
                    errors.append(
                        f"{rel_path}: unresolved var() target {match.group(1)} referenced by {prop}"
                    )

    # 6. Expand entry points and verify full 120-theme parity + scoping + contrast
    index_orders, index_rules = load_entry_point_rules(
        "index.css", target_dir, parsed_cache, errors, expected_types=expected_types
    )
    all_orders, all_rules = load_entry_point_rules(
        "all-themes.css", target_dir, parsed_cache, errors, expected_types=expected_types
    )
    if index_orders != [EXPECTED_CSS_LAYERS]:
        errors.append(f"index.css resolved unexpected @layer order: {index_orders!r}")
    if all_orders != [EXPECTED_CSS_LAYERS]:
        errors.append(f"all-themes.css resolved unexpected @layer order: {all_orders!r}")

    themes_sem = truth["themesSemantic"]
    themes_comp = truth["themesComponent"]
    default_cfg = truth["default"]
    default_mode = default_cfg["mode"]
    default_brand = default_cfg["brandPalette"]["id"]
    default_neutral = default_cfg["neutralProfile"]

    def verify_element_matches(computed, mode, brand, neutral, context_label):
        sem_expected = themes_sem[(mode, brand, neutral)]
        comp_expected = themes_comp[(mode, brand, neutral)]
        sem_ok = 0
        comp_ok = 0
        if computed.get("color-scheme") != mode:
            errors.append(
                f"{context_label}: color-scheme mismatch: got {computed.get('color-scheme')!r}, expected {mode!r}"
            )
        for prop, exp in sem_expected.items():
            got = computed.get(prop)
            if got != exp:
                errors.append(
                    f"{context_label}: semantic mismatch {prop}: got {got!r}, expected {exp!r}"
                )
            else:
                sem_ok += 1
        for prop, exp in comp_expected.items():
            got = computed.get(prop)
            if got != exp:
                errors.append(
                    f"{context_label}: component mismatch {prop}: got {got!r}, expected {exp!r}"
                )
            else:
                comp_ok += 1
        return sem_ok, comp_ok

    def verify_action_text_contrast(computed, context_label):
        pairs = [
            (
                "primary.default",
                "--pds-semantic-color-action-primary-foreground-default",
                "--pds-semantic-color-action-primary-background-default",
            ),
            (
                "secondary.default",
                "--pds-semantic-color-action-secondary-foreground-default",
                "--pds-semantic-color-action-secondary-background-default",
            ),
            (
                "tertiary.default",
                "--pds-semantic-color-action-tertiary-foreground-default",
                "--pds-semantic-color-action-tertiary-background-default",
            ),
            (
                "text.primary/surface.default",
                "--pds-semantic-color-text-primary",
                "--pds-semantic-color-surface-default",
            ),
        ]
        ratios = {}
        for label, fg_var, bg_var in pairs:
            fg = computed.get(fg_var)
            bg = computed.get(bg_var)
            if not (fg and bg and HEX_VALUE_RE.fullmatch(fg) and HEX_VALUE_RE.fullmatch(bg)):
                errors.append(f"{context_label}: invalid hex for contrast pair {label}: fg={fg!r} bg={bg!r}")
                continue
            ratio = contrast_ratio(fg, bg)
            ratios[label] = round(ratio, 2)
            if ratio < 4.5:
                errors.append(
                    f"{context_label}: WCAG AA contrast failure for {label}: "
                    f"fg={fg} vs bg={bg} = {ratio:.2f}:1 (< 4.5:1)"
                )
        return ratios

    semantic_parity_passed = 0
    component_parity_passed = 0
    omitted_attr_cases = 0
    scoped_cases = 0
    nested_contrast_evidence = {}

    if not errors:
        # 6a. All 120 explicit themes on :root (14,160 semantic + 16,320 component = 30,480)
        for (mode, brand, neutral) in sorted(themes_sem.keys()):
            chain = [{
                "isRoot": True,
                "attrs": {
                    "data-pds-mode": mode,
                    "data-pds-brand": brand,
                    "data-pds-neutral": neutral,
                },
            }]
            computed = evaluate_cascade_chain(chain, all_rules, EXPECTED_CSS_LAYERS)[0]
            s_ok, c_ok = verify_element_matches(
                computed, mode, brand, neutral,
                f"explicit :root ({mode}/{brand}/{neutral})"
            )
            semantic_parity_passed += s_ok
            component_parity_passed += c_ok

        # 6b. Default entry point index.css with zero attributes
        default_idx = evaluate_cascade_chain(
            [{"isRoot": True, "attrs": {}}], index_rules, EXPECTED_CSS_LAYERS
        )[0]
        verify_element_matches(
            default_idx, default_mode, default_brand, default_neutral,
            "index.css default :root (no attrs)"
        )
        omitted_attr_cases += 1

        # 6c. Omitted default attributes on :root
        omitted_matrix = [
            ({}, default_mode, default_brand, default_neutral, "no attrs"),
            ({"data-pds-mode": "dark"}, "dark", default_brand, default_neutral, "mode=dark only"),
            ({"data-pds-mode": "light"}, "light", default_brand, default_neutral, "mode=light only"),
            ({"data-pds-neutral": "coolNeutral"}, default_mode, default_brand, "coolNeutral", "neutral=cool only"),
            ({"data-pds-neutral": "warmNeutral"}, default_mode, default_brand, "warmNeutral", "neutral=warm only"),
            ({"data-pds-neutral": "pureNeutral"}, default_mode, default_brand, "pureNeutral", "neutral=pure only"),
            ({"data-pds-mode": "dark", "data-pds-neutral": "warmNeutral"}, "dark", default_brand, "warmNeutral", "mode=dark+neutral=warm"),
        ]
        for brand_id in sorted(truth["paletteCategories"]):
            omitted_matrix.append(
                ({"data-pds-brand": brand_id}, default_mode, brand_id, default_neutral, f"brand={brand_id} only")
            )
            omitted_matrix.append(
                ({"data-pds-mode": "dark", "data-pds-brand": brand_id}, "dark", brand_id, default_neutral, f"mode=dark+brand={brand_id}")
            )
            omitted_matrix.append(
                ({"data-pds-brand": brand_id, "data-pds-neutral": "warmNeutral"}, default_mode, brand_id, "warmNeutral", f"brand={brand_id}+neutral=warm")
            )

        for attrs, exp_m, exp_b, exp_n, label in omitted_matrix:
            computed = evaluate_cascade_chain(
                [{"isRoot": True, "attrs": attrs}], all_rules, EXPECTED_CSS_LAYERS
            )[0]
            verify_element_matches(
                computed, exp_m, exp_b, exp_n, f"omitted-attrs ({label})"
            )
            omitted_attr_cases += 1

        # 6d. Scoped theme roots (full AND nested partial theme roots — I-01 regressions)
        dark_dv_warm = {
            "isRoot": True,
            "attrs": {
                "data-pds-mode": "dark",
                "data-pds-brand": "digitalViolet",
                "data-pds-neutral": "warmNeutral",
            },
        }

        # S1: Default :root -> full dark/digitalViolet/warmNeutral on <body>
        s1 = evaluate_cascade_chain(
            [{"isRoot": True, "attrs": {}}, {**dark_dv_warm, "isRoot": False}],
            all_rules, EXPECTED_CSS_LAYERS,
        )
        verify_element_matches(s1[0], default_mode, default_brand, default_neutral, "scoped S1 :root")
        verify_element_matches(s1[1], "dark", "digitalViolet", "warmNeutral", "scoped S1 body")
        scoped_cases += 1

        # S2: Dark :root -> body -> full light/corporateBlue/pureNeutral on <section>
        s2 = evaluate_cascade_chain(
            [
                dark_dv_warm,
                {"isRoot": False, "attrs": {}},
                {
                    "isRoot": False,
                    "attrs": {
                        "data-pds-mode": "light",
                        "data-pds-brand": "corporateBlue",
                        "data-pds-neutral": "pureNeutral",
                    },
                },
            ],
            all_rules, EXPECTED_CSS_LAYERS,
        )
        verify_element_matches(s2[1], "dark", "digitalViolet", "warmNeutral", "scoped S2 inherited body")
        verify_element_matches(s2[2], "light", "corporateBlue", "pureNeutral", "scoped S2 light section")
        scoped_cases += 1

        # S3: 3-level nested full theme switching
        s3 = evaluate_cascade_chain(
            [
                {"isRoot": True, "attrs": {"data-pds-mode": "light", "data-pds-brand": "modernSaas", "data-pds-neutral": "coolNeutral"}},
                {"isRoot": False, "attrs": {"data-pds-mode": "dark", "data-pds-brand": "vibrantCreative", "data-pds-neutral": "warmNeutral"}},
                {"isRoot": False, "attrs": {"data-pds-mode": "light", "data-pds-brand": "forestGreen", "data-pds-neutral": "pureNeutral"}},
            ],
            all_rules, EXPECTED_CSS_LAYERS,
        )
        verify_element_matches(s3[0], "light", "modernSaas", "coolNeutral", "scoped S3 level-1")
        verify_element_matches(s3[1], "dark", "vibrantCreative", "warmNeutral", "scoped S3 level-2")
        verify_element_matches(s3[2], "light", "forestGreen", "pureNeutral", "scoped S3 level-3")
        scoped_cases += 1

        # S4 (I-01 regression #1): Nested brand-only forestGreen inside dark/digitalViolet/warmNeutral
        s4 = evaluate_cascade_chain(
            [dark_dv_warm, {"isRoot": False, "attrs": {"data-pds-brand": "forestGreen"}}],
            all_rules, EXPECTED_CSS_LAYERS,
        )
        verify_element_matches(s4[1], default_mode, "forestGreen", default_neutral, "scoped S4 nested forestGreen")
        nested_contrast_evidence["nested_forestGreen_in_dark_dv_warm"] = verify_action_text_contrast(
            s4[1], "scoped S4 nested forestGreen"
        )
        scoped_cases += 1

        # S5 (I-01 regression #2): Nested mode-only light inside dark/digitalViolet/warmNeutral
        s5 = evaluate_cascade_chain(
            [dark_dv_warm, {"isRoot": False, "attrs": {"data-pds-mode": "light"}}],
            all_rules, EXPECTED_CSS_LAYERS,
        )
        verify_element_matches(s5[1], "light", default_brand, default_neutral, "scoped S5 nested mode=light")
        nested_contrast_evidence["nested_mode_light_in_dark_dv_warm"] = verify_action_text_contrast(
            s5[1], "scoped S5 nested mode=light"
        )
        scoped_cases += 1

        # S6 (I-01 regression #3): Nested neutral-only coolNeutral inside dark/digitalViolet/warmNeutral
        s6 = evaluate_cascade_chain(
            [dark_dv_warm, {"isRoot": False, "attrs": {"data-pds-neutral": "coolNeutral"}}],
            all_rules, EXPECTED_CSS_LAYERS,
        )
        verify_element_matches(s6[1], default_mode, default_brand, "coolNeutral", "scoped S6 nested neutral=coolNeutral")
        nested_contrast_evidence["nested_neutral_cool_in_dark_dv_warm"] = verify_action_text_contrast(
            s6[1], "scoped S6 nested neutral=coolNeutral"
        )
        scoped_cases += 1

        # S7 (I-01 regression #4): Nested 2-attr (mode=dark + brand=forestGreen, neutral omitted) inside light/digitalViolet/warmNeutral
        s7 = evaluate_cascade_chain(
            [
                {"isRoot": True, "attrs": {"data-pds-mode": "light", "data-pds-brand": "digitalViolet", "data-pds-neutral": "warmNeutral"}},
                {"isRoot": False, "attrs": {"data-pds-mode": "dark", "data-pds-brand": "forestGreen"}},
            ],
            all_rules, EXPECTED_CSS_LAYERS,
        )
        verify_element_matches(s7[1], "dark", "forestGreen", default_neutral, "scoped S7 nested dark+forestGreen")
        nested_contrast_evidence["nested_dark_forestGreen_in_light_dv_warm"] = verify_action_text_contrast(
            s7[1], "scoped S7 nested dark+forestGreen"
        )
        scoped_cases += 1

    expected_sem_parity = len(next(iter(themes_sem.values()))) * len(themes_sem)
    expected_comp_parity = len(next(iter(themes_comp.values()))) * len(themes_comp)

    return {
        "passed": len(errors) == 0,
        "errors": errors,
        "stats": {
            "cssDir": str(target_dir),
            "cssFilesChecked": len(css_files),
            "totalFilesOnDisk": len(actual_rel_files),
            "primitiveChecks": primitive_checks,
            "semanticParityPassed": semantic_parity_passed,
            "semanticParityExpected": expected_sem_parity,
            "componentParityPassed": component_parity_passed,
            "componentParityExpected": expected_comp_parity,
            "totalParityPassed": semantic_parity_passed + component_parity_passed,
            "totalParityExpected": expected_sem_parity + expected_comp_parity,
            "omittedAttributeCases": omitted_attr_cases,
            "scopedContainerCases": scoped_cases,
            "nestedContrastEvidence": nested_contrast_evidence,
        },
    }


def main():
    parser = argparse.ArgumentParser(
        description="Independently validate generated CSS Custom Properties distribution and verify 120-theme parity."
    )
    parser.add_argument(
        "--css-dir",
        default=None,
        help="Path to generated CSS directory (defaults to build/css)",
    )
    args = parser.parse_args()

    result = validate_css_distribution(css_dir=args.css_dir)
    stats = result["stats"]

    print("========== CSS DISTRIBUTION VALIDATION ==========")
    if stats:
        try:
            display_dir = Path(stats["cssDir"]).relative_to(ROOT)
        except ValueError:
            display_dir = stats["cssDir"]
        print(f"Target directory:        {display_dir}")
        print(f"Files checked:           {stats['totalFilesOnDisk']} ({stats['cssFilesChecked']} CSS + manifest.json)")
        print(f"Primitive parity:        {stats['primitiveChecks']}/160")
        print(
            f"Semantic parity:         {stats['semanticParityPassed']:,}/{stats['semanticParityExpected']:,}"
        )
        print(
            f"Component parity:        {stats['componentParityPassed']:,}/{stats['componentParityExpected']:,}"
        )
        print(
            f"Total theme parity:      {stats['totalParityPassed']:,}/{stats['totalParityExpected']:,}"
        )
        print(f"Omitted-attribute cases: {stats['omittedAttributeCases']} PASS" if result["passed"] else f"Omitted-attribute cases: {stats['omittedAttributeCases']}")
        print(f"Scoped-container cases:  {stats['scopedContainerCases']} PASS" if result["passed"] else f"Scoped-container cases:  {stats['scopedContainerCases']}")
    print(f"Total errors:            {len(result['errors'])}")

    if result["errors"]:
        print("\n========== VALIDATION ERRORS ==========")
        for err in result["errors"][:50]:
            print(f"- {err}")
        if len(result["errors"]) > 50:
            print(f"... and {len(result['errors']) - 50} more error(s)")
        print("\nOVERALL STATUS: FAIL")
        raise SystemExit(1)

    print("\nOVERALL STATUS: PASS")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, TypeError, OSError) as error:
        raise SystemExit(f"CSS VALIDATION FAILED: {error}")
