import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEMES_DIR = ROOT / "build" / "themes"
REGISTRY_PATH = ROOT / "tokens" / "themes" / "themes.json"
REPORTS_DIR = ROOT / "build" / "reports"
JSON_REPORT_PATH = REPORTS_DIR / "accessibility-audit.json"
MD_REPORT_PATH = REPORTS_DIR / "accessibility-audit.md"

WCAG_NORMAL_TEXT = 4.5
WCAG_LARGE_TEXT = 3.0
WCAG_NON_TEXT = 3.0

CATEGORIES = ["text", "surface", "action", "status", "border", "focus"]
HEX_COLOR_PATTERN = re.compile(r"#[0-9A-Fa-f]{6}")


def load_json(path):
    try:
        with path.open(encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError as error:
        raise ValueError(f"JSON file not found: {path} ({error})") from error
    except UnicodeDecodeError as error:
        raise ValueError(f"Failed to decode UTF-8 JSON file: {path} ({error})") from error
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in file: {path} ({error})") from error


def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def save_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _validate_hex_value(hex_value, token_path=None):
    context = f" for token '{token_path}'" if token_path else ""
    if not isinstance(hex_value, str):
        raise ValueError(
            f"Invalid HEX color value{context}: expected a string in #RRGGBB format, "
            f"got {type(hex_value).__name__} ({hex_value!r})."
        )
    if not HEX_COLOR_PATTERN.fullmatch(hex_value):
        raise ValueError(
            f"Invalid HEX color value{context}: {hex_value!r} "
            "(expected exactly 6 hexadecimal digits in #RRGGBB format)."
        )
    return hex_value


def hex_to_rgb(hex_value, token_path=None):
    validated = _validate_hex_value(hex_value, token_path=token_path)
    cleaned = validated[1:]
    return tuple(int(cleaned[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def relative_luminance(hex_value):
    channels = hex_to_rgb(hex_value)
    linear = [
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
        for c in channels
    ]
    return sum(weight * value for weight, value in zip((0.2126, 0.7152, 0.0722), linear))


def contrast_ratio(first_hex, second_hex):
    lighter, darker = sorted(
        (relative_luminance(first_hex), relative_luminance(second_hex)),
        reverse=True
    )
    return (lighter + 0.05) / (darker + 0.05)


def extract_hex(node, token_path):
    if isinstance(node, dict):
        if "$value" in node and isinstance(node["$value"], dict) and "hex" in node["$value"]:
            return _validate_hex_value(node["$value"]["hex"], token_path).upper()
        if "hex" in node:
            return _validate_hex_value(node["hex"], token_path).upper()
    raise ValueError(f"Cannot extract HEX color from token: {token_path}")


def get_token_hex(color_tree, path_parts):
    current = color_tree
    for part in path_parts:
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return extract_hex(current, ".".join(path_parts))


def make_check(
    theme_id,
    mode,
    neutral_profile,
    brand_category,
    brand_id,
    category,
    foreground_token,
    foreground_hex,
    background_token,
    background_hex,
    criterion,
    min_ratio,
    required,
    role_note
):
    ratio = contrast_ratio(foreground_hex, background_hex)
    if required:
        status = "PASS" if ratio >= min_ratio else "FAIL"
    else:
        status = "EXEMPT"

    return {
        "theme": theme_id,
        "mode": mode,
        "brandCategory": brand_category,
        "brandId": brand_id,
        "neutralProfile": neutral_profile,
        "category": category,
        "foregroundToken": foreground_token,
        "foregroundHex": foreground_hex,
        "backgroundToken": background_token,
        "backgroundHex": background_hex,
        "contrastRatio": round(ratio, 4),
        "rawRatio": ratio,
        "minRequired": min_ratio,
        "required": required,
        "criterion": criterion,
        "roleNote": role_note,
        "status": status
    }


def format_issue_list(label, items, limit=5):
    preview = ", ".join(items[:limit])
    if len(items) > limit:
        preview += f", ... (+{len(items) - limit} more)"
    return f"{label} ({len(items)}): {preview}"


def format_combination(combo_key):
    mode, category, palette_id, neutral = combo_key
    return f"{mode}/{category}/{palette_id}/{neutral}"


def build_theme_filename(combination):
    return (
        f"{combination['mode']}-"
        f"{combination['brandPalette']['category']}-"
        f"{combination['brandPalette']['id']}-"
        f"{combination['neutralProfile']}.json"
    )


def _require_non_empty_string(value, field_name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Invalid or missing {field_name}: expected a non-empty string.")
    return value


def _validate_string_list(values, field_name):
    if not isinstance(values, list) or not values:
        raise ValueError(f"Invalid or missing {field_name}: expected a non-empty list of strings.")

    seen = set()
    for index, item in enumerate(values):
        _require_non_empty_string(item, f"{field_name}[{index}]")
        if item in seen:
            raise ValueError(f"Duplicate entry in {field_name}: '{item}'.")
        seen.add(item)

    return seen


def validate_registry(registry_data):
    if not isinstance(registry_data, dict):
        raise ValueError("Theme registry root must be a JSON object.")

    theme_node = registry_data.get("theme")
    if not isinstance(theme_node, dict):
        raise ValueError("Theme registry missing required 'theme' object.")

    registry = theme_node.get("registry")
    if not isinstance(registry, dict):
        raise ValueError("Theme registry missing required 'theme.registry' object.")

    supported_modes = registry.get("supportedModes")
    supported_modes_set = _validate_string_list(supported_modes, "supportedModes")

    brand_palettes = registry.get("brandPalettes")
    if not isinstance(brand_palettes, dict) or not brand_palettes:
        raise ValueError("Invalid or missing brandPalettes: expected a non-empty object.")

    brand_palette_sets = {}
    for category, palette_ids in brand_palettes.items():
        _require_non_empty_string(category, "brandPalettes category key")
        brand_palette_sets[category] = _validate_string_list(
            palette_ids, f"brandPalettes.{category}"
        )

    neutral_profiles = registry.get("neutralProfiles")
    neutral_profiles_set = _validate_string_list(neutral_profiles, "neutralProfiles")

    default_cfg = registry.get("default")
    if not isinstance(default_cfg, dict):
        raise ValueError(
            "Theme registry missing required 'default' configuration object."
        )

    default_mode = _require_non_empty_string(
        default_cfg.get("mode"), "default.mode"
    )
    if default_mode not in supported_modes_set:
        raise ValueError(
            f"Unsupported default mode '{default_mode}' "
            f"(allowed: {', '.join(supported_modes)})."
        )

    default_brand = default_cfg.get("brandPalette")
    if not isinstance(default_brand, dict):
        raise ValueError(
            "Invalid or missing default.brandPalette: expected an object."
        )

    default_category = _require_non_empty_string(
        default_brand.get("category"), "default.brandPalette.category"
    )
    if default_category not in brand_palette_sets:
        raise ValueError(
            f"Unknown default brand palette category '{default_category}' "
            f"(allowed: {', '.join(brand_palettes.keys())})."
        )

    default_palette_id = _require_non_empty_string(
        default_brand.get("id"), "default.brandPalette.id"
    )
    if default_palette_id not in brand_palette_sets[default_category]:
        raise ValueError(
            f"Unknown default brand palette '{default_palette_id}' under category "
            f"'{default_category}' (allowed: {', '.join(brand_palettes[default_category])})."
        )

    default_neutral = _require_non_empty_string(
        default_cfg.get("neutralProfile"), "default.neutralProfile"
    )
    if default_neutral not in neutral_profiles_set:
        raise ValueError(
            f"Unsupported default neutral profile '{default_neutral}' "
            f"(allowed: {', '.join(neutral_profiles)})."
        )

    expected_combinations = registry.get("supportedCombinations")
    if not isinstance(expected_combinations, list):
        raise ValueError("Invalid or missing supportedCombinations: expected a list.")

    if "supportedCombinationCount" not in registry:
        raise ValueError("Theme registry missing required 'supportedCombinationCount'.")

    declared_count = registry["supportedCombinationCount"]
    if not isinstance(declared_count, int) or isinstance(declared_count, bool):
        raise ValueError(
            "Invalid supportedCombinationCount: expected an integer, "
            f"got {type(declared_count).__name__} ({declared_count!r})."
        )

    actual_count = len(expected_combinations)
    if declared_count != actual_count:
        raise ValueError(
            f"Theme registry count mismatch: declared {declared_count}, "
            f"found {actual_count} combinations."
        )

    seen_combinations = {}
    for index, combo in enumerate(expected_combinations):
        if not isinstance(combo, dict):
            raise ValueError(
                f"Invalid combination at supportedCombinations[{index}]: expected an object."
            )

        mode = _require_non_empty_string(
            combo.get("mode"), f"supportedCombinations[{index}].mode"
        )
        brand = combo.get("brandPalette")
        if not isinstance(brand, dict):
            raise ValueError(
                f"Invalid or missing supportedCombinations[{index}].brandPalette: "
                "expected an object."
            )

        category = _require_non_empty_string(
            brand.get("category"), f"supportedCombinations[{index}].brandPalette.category"
        )
        palette_id = _require_non_empty_string(
            brand.get("id"), f"supportedCombinations[{index}].brandPalette.id"
        )
        neutral_profile = _require_non_empty_string(
            combo.get("neutralProfile"), f"supportedCombinations[{index}].neutralProfile"
        )

        if mode not in supported_modes_set:
            raise ValueError(
                f"Unsupported mode '{mode}' at supportedCombinations[{index}] "
                f"(allowed: {', '.join(supported_modes)})."
            )

        if category not in brand_palette_sets:
            raise ValueError(
                f"Unknown brand palette category '{category}' at supportedCombinations[{index}] "
                f"(allowed: {', '.join(brand_palettes.keys())})."
            )

        if palette_id not in brand_palette_sets[category]:
            raise ValueError(
                f"Unknown brand palette '{palette_id}' under category '{category}' "
                f"at supportedCombinations[{index}] "
                f"(allowed: {', '.join(brand_palettes[category])})."
            )

        if neutral_profile not in neutral_profiles_set:
            raise ValueError(
                f"Unsupported neutral profile '{neutral_profile}' "
                f"at supportedCombinations[{index}] "
                f"(allowed: {', '.join(neutral_profiles)})."
            )

        combo_key = (mode, category, palette_id, neutral_profile)
        if combo_key in seen_combinations:
            first_index = seen_combinations[combo_key]
            raise ValueError(
                f"Duplicate theme combination '{format_combination(combo_key)}' "
                f"at supportedCombinations[{index}] "
                f"(first defined at index {first_index})."
            )
        seen_combinations[combo_key] = index

    expected_keys = {
        (mode, category, palette_id, neutral)
        for mode in supported_modes
        for category, palette_ids in brand_palettes.items()
        for palette_id in palette_ids
        for neutral in neutral_profiles
    }
    actual_keys = set(seen_combinations.keys())

    missing_combos = sorted(expected_keys - actual_keys)
    unexpected_combos = sorted(actual_keys - expected_keys)
    completeness_issues = []
    if missing_combos:
        completeness_issues.append(
            format_issue_list(
                "Missing theme combinations from Cartesian product",
                [format_combination(k) for k in missing_combos],
            )
        )
    if unexpected_combos:
        completeness_issues.append(
            format_issue_list(
                "Unexpected theme combinations outside Cartesian product",
                [format_combination(k) for k in unexpected_combos],
            )
        )
    if completeness_issues:
        raise ValueError("; ".join(completeness_issues))

    return expected_combinations, actual_count


def validate_built_theme_files(expected_files, themes_dir):
    if not themes_dir.exists() or not themes_dir.is_dir():
        raise ValueError(f"Built themes directory does not exist: {themes_dir}")

    theme_files = sorted(themes_dir.glob("*.json"))
    actual_files = {path.name for path in theme_files}

    missing_files = sorted(expected_files - actual_files)
    extra_files = sorted(actual_files - expected_files)

    issues = []
    if missing_files:
        issues.append(format_issue_list("Missing built theme files", missing_files))
    if extra_files:
        issues.append(format_issue_list("Unexpected extra built theme files", extra_files))

    if issues:
        raise ValueError("; ".join(issues))

    return theme_files


def add_pair_if_present(checks, color_tree, meta, category, fg_parts, bg_parts, criterion, min_ratio, required, role_note):
    fg_hex = get_token_hex(color_tree, fg_parts)
    bg_hex = get_token_hex(color_tree, bg_parts)
    if fg_hex is None or bg_hex is None:
        missing = []

        if fg_hex is None:
            missing.append("color." + ".".join(fg_parts))

        if bg_hex is None:
            missing.append("color." + ".".join(bg_parts))

        if required:
            raise ValueError(
                f"Missing required accessibility token(s) in {meta['file']}: "
                + ", ".join(missing)
            )

        return
    checks.append(
        make_check(
            theme_id=meta["id"],
            mode=meta["mode"],
            neutral_profile=meta["neutralProfile"],
            brand_category=meta["brandCategory"],
            brand_id=meta["brandId"],
            category=category,
            foreground_token="color." + ".".join(fg_parts),
            foreground_hex=fg_hex,
            background_token="color." + ".".join(bg_parts),
            background_hex=bg_hex,
            criterion=criterion,
            min_ratio=min_ratio,
            required=required,
            role_note=role_note
        )
    )


def audit_theme(theme_path):
    try:
        rel_file = str(theme_path.relative_to(ROOT))
    except ValueError:
        rel_file = str(theme_path)

    data = load_json(theme_path)
    if not isinstance(data, dict):
        raise ValueError(f"Invalid theme structure in {rel_file}: root must be a JSON object.")

    theme = data.get("theme")
    if not isinstance(theme, dict):
        raise ValueError(f"Invalid theme structure in {rel_file}: missing or invalid 'theme' object.")

    mode = _require_non_empty_string(theme.get("mode"), f"{rel_file}: theme.mode")

    brand = theme.get("brandPalette")
    if not isinstance(brand, dict):
        raise ValueError(
            f"Invalid theme structure in {rel_file}: missing or invalid 'theme.brandPalette' object."
        )
    brand_category = _require_non_empty_string(
        brand.get("category"), f"{rel_file}: theme.brandPalette.category"
    )
    brand_id = _require_non_empty_string(
        brand.get("id"), f"{rel_file}: theme.brandPalette.id"
    )

    neutral_profile = _require_non_empty_string(
        theme.get("neutralProfile"), f"{rel_file}: theme.neutralProfile"
    )

    semantic = theme.get("semantic")
    if not isinstance(semantic, dict):
        raise ValueError(
            f"Invalid theme structure in {rel_file}: missing or invalid 'theme.semantic' object."
        )

    color_tree = semantic.get("color")
    if not isinstance(color_tree, dict):
        raise ValueError(
            f"Invalid theme structure in {rel_file}: missing or invalid 'theme.semantic.color' object."
        )

    theme_id = theme_path.stem
    meta = {
        "id": theme_id,
        "file": rel_file,
        "mode": mode,
        "brandCategory": brand_category,
        "brandId": brand_id,
        "neutralProfile": neutral_profile
    }

    checks = []
    standard_surfaces = ["canvas", "default", "subtle", "muted"]

    # 1. Text
    for role in ["primary", "secondary", "tertiary", "error"]:
        for surface in standard_surfaces:
            add_pair_if_present(
                checks,
                color_tree,
                meta,
                category="text",
                fg_parts=["text", role],
                bg_parts=["surface", surface],
                criterion="WCAG 2.2 SC 1.4.3 Contrast (Minimum) - Normal Text",
                min_ratio=WCAG_NORMAL_TEXT,
                required=True,
                role_note=f"Teks {role} pada surface.{surface}"
            )

    add_pair_if_present(
        checks,
        color_tree,
        meta,
        category="text",
        fg_parts=["text", "inverse"],
        bg_parts=["surface", "inverse"],
        criterion="WCAG 2.2 SC 1.4.3 Contrast (Minimum) - Normal Text",
        min_ratio=WCAG_NORMAL_TEXT,
        required=True,
        role_note="Teks inverse pada surface.inverse"
    )

    for surface in standard_surfaces:
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="text",
            fg_parts=["text", "disabled"],
            bg_parts=["surface", surface],
            criterion="WCAG 2.2 SC 1.4.3 - Inactive UI Component Exemption",
            min_ratio=None,
            required=False,
            role_note=f"Teks disabled pada surface.{surface} (dikecualikan oleh WCAG 1.4.3)"
        )

    # 2. Surface (surface-to-surface layering is informational unless sole UI boundary)
    surface_pairs = [
        (["surface", "default"], ["surface", "canvas"], "Lapisan surface.default terhadap surface.canvas"),
        (["surface", "subtle"], ["surface", "canvas"], "Lapisan surface.subtle terhadap surface.canvas"),
        (["surface", "muted"], ["surface", "canvas"], "Lapisan surface.muted terhadap surface.canvas"),
        (["surface", "subtle"], ["surface", "default"], "Lapisan surface.subtle terhadap surface.default"),
        (["surface", "muted"], ["surface", "default"], "Lapisan surface.muted terhadap surface.default"),
        (["surface", "inverse"], ["surface", "canvas"], "Pemisahan surface.inverse terhadap surface.canvas"),
        (["surface", "inverse"], ["surface", "default"], "Pemisahan surface.inverse terhadap surface.default")
    ]
    for fg_parts, bg_parts, note in surface_pairs:
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="surface",
            fg_parts=fg_parts,
            bg_parts=bg_parts,
            criterion="Informational - Surface Layering (no mandatory WCAG 1.4.11 ratio)",
            min_ratio=None,
            required=False,
            role_note=note
        )

    # 3. Action
    action_roles = color_tree.get("action", {})
    for action_name in ["primary", "secondary", "tertiary", "destructive"]:
        action_node = action_roles.get(action_name, {})
        backgrounds = action_node.get("background", {})
        foregrounds = action_node.get("foreground", {})
        borders = action_node.get("border", {})

        for state in ["default", "hover", "active"]:
            if state in backgrounds:
                fg_state = state if state in foregrounds else "default"
                if fg_state in foregrounds:
                    add_pair_if_present(
                        checks,
                        color_tree,
                        meta,
                        category="action",
                        fg_parts=["action", action_name, "foreground", fg_state],
                        bg_parts=["action", action_name, "background", state],
                        criterion="WCAG 2.2 SC 1.4.3 Contrast (Minimum) - Normal Text",
                        min_ratio=WCAG_NORMAL_TEXT,
                        required=True,
                        role_note=f"Label action.{action_name} ({state}) terhadap background sendiri"
                    )

        # Disabled foreground
        if "disabled" in foregrounds:
            if "disabled" in backgrounds:
                add_pair_if_present(
                    checks,
                    color_tree,
                    meta,
                    category="action",
                    fg_parts=["action", action_name, "foreground", "disabled"],
                    bg_parts=["action", action_name, "background", "disabled"],
                    criterion="WCAG 2.2 SC 1.4.3 - Inactive UI Component Exemption",
                    min_ratio=None,
                    required=False,
                    role_note=f"Label disabled action.{action_name} terhadap background.disabled (dikecualikan)"
                )
            else:
                for surface in ["canvas", "default"]:
                    add_pair_if_present(
                        checks,
                        color_tree,
                        meta,
                        category="action",
                        fg_parts=["action", action_name, "foreground", "disabled"],
                        bg_parts=["surface", surface],
                        criterion="WCAG 2.2 SC 1.4.3 - Inactive UI Component Exemption",
                        min_ratio=None,
                        required=False,
                        role_note=f"Label disabled action.{action_name} pada surface.{surface} (dikecualikan)"
                    )

        # Borders for actions that define them
        for state in ["default", "hover", "active"]:
            if state in borders:
                # Exterior boundary against surrounding surfaces
                for surface in ["canvas", "default"]:
                    add_pair_if_present(
                        checks,
                        color_tree,
                        meta,
                        category="action",
                        fg_parts=["action", action_name, "border", state],
                        bg_parts=["surface", surface],
                        criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - UI Component Boundary",
                        min_ratio=WCAG_NON_TEXT,
                        required=True,
                        role_note=f"Batas luar action.{action_name} ({state}) terhadap surface.{surface}"
                    )

                # Interior boundary only for outlined actions whose border differs from fill
                if state in backgrounds:
                    border_hex = get_token_hex(color_tree, ["action", action_name, "border", state])
                    bg_hex = get_token_hex(color_tree, ["action", action_name, "background", state])
                    if action_name == "secondary":
                        add_pair_if_present(
                            checks,
                            color_tree,
                            meta,
                            category="action",
                            fg_parts=["action", action_name, "border", state],
                            bg_parts=["action", action_name, "background", state],
                            criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - UI Component Boundary",
                            min_ratio=WCAG_NON_TEXT,
                            required=True,
                            role_note=f"Batas dalam action.{action_name} ({state}) terhadap background sendiri"
                        )

        if "disabled" in borders:
            for surface in ["canvas", "default"]:
                add_pair_if_present(
                    checks,
                    color_tree,
                    meta,
                    category="action",
                    fg_parts=["action", action_name, "border", "disabled"],
                    bg_parts=["surface", surface],
                    criterion="WCAG 2.2 SC 1.4.11 - Inactive UI Component Exemption",
                    min_ratio=None,
                    required=False,
                    role_note=f"Border disabled action.{action_name} pada surface.{surface} (dikecualikan)"
                )
            if action_name == "secondary" and "disabled" in backgrounds:
                add_pair_if_present(
                    checks,
                    color_tree,
                    meta,
                    category="action",
                    fg_parts=["action", action_name, "border", "disabled"],
                    bg_parts=["action", action_name, "background", "disabled"],
                    criterion="WCAG 2.2 SC 1.4.11 - Inactive UI Component Exemption",
                    min_ratio=None,
                    required=False,
                    role_note=f"Border disabled action.{action_name} terhadap background.disabled (dikecualikan)"
                )

    # 4. Status
    for status_name in ["success", "error", "warning", "info"]:
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="status",
            fg_parts=[status_name, "foreground"],
            bg_parts=[status_name, "background"],
            criterion="WCAG 2.2 SC 1.4.3 Contrast (Minimum) - Normal Text",
            min_ratio=WCAG_NORMAL_TEXT,
            required=True,
            role_note=f"Teks status {status_name} pada {status_name}.background"
        )
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="status",
            fg_parts=[status_name, "default"],
            bg_parts=[status_name, "background"],
            criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - Graphical Object / Indicator",
            min_ratio=WCAG_NON_TEXT,
            required=True,
            role_note=f"Indikator {status_name}.default pada {status_name}.background"
        )
        for surface in ["canvas", "default"]:
            add_pair_if_present(
                checks,
                color_tree,
                meta,
                category="status",
                fg_parts=[status_name, "default"],
                bg_parts=["surface", surface],
                criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - Graphical Object / Indicator",
                min_ratio=WCAG_NON_TEXT,
                required=True,
                role_note=f"Indikator {status_name}.default pada surface.{surface}"
            )
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="status",
            fg_parts=[status_name, "border"],
            bg_parts=[status_name, "background"],
            criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - Status Boundary",
            min_ratio=WCAG_NON_TEXT,
            required=True,
            role_note=f"Border {status_name}.border terhadap {status_name}.background"
        )
        for surface in ["canvas", "default"]:
            add_pair_if_present(
                checks,
                color_tree,
                meta,
                category="status",
                fg_parts=[status_name, "border"],
                bg_parts=["surface", surface],
                criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - Status Boundary",
                min_ratio=WCAG_NON_TEXT,
                required=True,
                role_note=f"Border {status_name}.border terhadap surface.{surface}"
            )

    # 5. Border
    for role in ["default", "strong"]:
        for surface in standard_surfaces:
            add_pair_if_present(
                checks,
                color_tree,
                meta,
                category="border",
                fg_parts=["border", role],
                bg_parts=["surface", surface],
                criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - UI Component Boundary",
                min_ratio=WCAG_NON_TEXT,
                required=True,
                role_note=f"Border {role} terhadap surface.{surface}"
            )

    for surface in standard_surfaces:
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="border",
            fg_parts=["border", "subtle"],
            bg_parts=["surface", surface],
            criterion="Informational - Decorative / Low-emphasis Boundary",
            min_ratio=None,
            required=False,
            role_note=f"Border subtle dekoratif terhadap surface.{surface} (bukan batas kontrol wajib)"
        )
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="border",
            fg_parts=["border", "disabled"],
            bg_parts=["surface", surface],
            criterion="WCAG 2.2 SC 1.4.11 - Inactive UI Component Exemption",
            min_ratio=None,
            required=False,
            role_note=f"Border disabled pada surface.{surface} (dikecualikan)"
        )

    # 6. Focus
    add_pair_if_present(
        checks,
        color_tree,
        meta,
        category="focus",
        fg_parts=["focus", "ring"],
        bg_parts=["focus", "offset"],
        criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - Focus Indicator",
        min_ratio=WCAG_NON_TEXT,
        required=True,
        role_note="Indikator focus.ring terhadap focus.offset"
    )
    for surface in standard_surfaces:
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="focus",
            fg_parts=["focus", "ring"],
            bg_parts=["surface", surface],
            criterion="WCAG 2.2 SC 1.4.11 Non-text Contrast - Focus Indicator",
            min_ratio=WCAG_NON_TEXT,
            required=True,
            role_note=f"Indikator focus.ring terhadap surface.{surface}"
        )
    for surface in ["canvas", "default"]:
        add_pair_if_present(
            checks,
            color_tree,
            meta,
            category="focus",
            fg_parts=["focus", "offset"],
            bg_parts=["surface", surface],
            criterion="Informational - Focus Offset Separation",
            min_ratio=None,
            required=False,
            role_note=f"focus.offset sengaja menyatu/dekat dengan surface.{surface} untuk pemisahan halo"
        )

    return meta, checks


def strip_raw_ratio(entry):
    return {k: v for k, v in entry.items() if k != "rawRatio"}


def summarize_results(theme_metas, all_checks, expected_count):
    total_pairs = len(all_checks)
    required_checks = [c for c in all_checks if c["required"]]
    exempt_checks = [c for c in all_checks if not c["required"]]
    passed_checks = [c for c in required_checks if c["status"] == "PASS"]
    failed_checks = [c for c in required_checks if c["status"] == "FAIL"]

    lowest_required = min(required_checks, key=lambda c: c["rawRatio"]) if required_checks else None
    lowest_overall = min(all_checks, key=lambda c: c["rawRatio"]) if all_checks else None

    by_category = {}
    for category in CATEGORIES:
        cat_all = [c for c in all_checks if c["category"] == category]
        cat_req = [c for c in cat_all if c["required"]]
        cat_pass = [c for c in cat_req if c["status"] == "PASS"]
        cat_fail = [c for c in cat_req if c["status"] == "FAIL"]
        cat_exempt = [c for c in cat_all if not c["required"]]
        cat_lowest_req = min(cat_req, key=lambda c: c["rawRatio"]) if cat_req else None
        cat_lowest_all = min(cat_all, key=lambda c: c["rawRatio"]) if cat_all else None

        by_category[category] = {
            "totalPairs": len(cat_all),
            "requiredPairs": len(cat_req),
            "pass": len(cat_pass),
            "fail": len(cat_fail),
            "exempt": len(cat_exempt),
            "lowestRequiredContrast": strip_raw_ratio(cat_lowest_req) if cat_lowest_req else None,
            "lowestOverallContrast": strip_raw_ratio(cat_lowest_all) if cat_lowest_all else None
        }

    by_mode = {}
    for mode in ["light", "dark"]:
        mode_themes = [m for m in theme_metas if m["mode"] == mode]
        mode_all = [c for c in all_checks if c["mode"] == mode]
        mode_req = [c for c in mode_all if c["required"]]
        mode_pass = [c for c in mode_req if c["status"] == "PASS"]
        mode_fail = [c for c in mode_req if c["status"] == "FAIL"]
        mode_exempt = [c for c in mode_all if not c["required"]]
        mode_lowest = min(mode_req, key=lambda c: c["rawRatio"]) if mode_req else None
        by_mode[mode] = {
            "themesAudited": len(mode_themes),
            "totalPairs": len(mode_all),
            "requiredPairs": len(mode_req),
            "pass": len(mode_pass),
            "fail": len(mode_fail),
            "exempt": len(mode_exempt),
            "lowestRequiredContrast": strip_raw_ratio(mode_lowest) if mode_lowest else None
        }

    grouped_map = defaultdict(list)
    for item in failed_checks:
        key = (
            item["mode"],
            item["category"],
            item["foregroundToken"],
            item["backgroundToken"],
            item["minRequired"],
            item["criterion"]
        )
        grouped_map[key].append(item)

    grouped_failures = []
    for key, items in grouped_map.items():
        mode, category, fg_token, bg_token, min_req, criterion = key
        ratios = [i["rawRatio"] for i in items]
        min_item = min(items, key=lambda i: i["rawRatio"])
        max_item = max(items, key=lambda i: i["rawRatio"])
        grouped_failures.append({
            "mode": mode,
            "category": category,
            "foregroundToken": fg_token,
            "backgroundToken": bg_token,
            "minRequired": min_req,
            "criterion": criterion,
            "failureCount": len(items),
            "minContrastRatio": round(min(ratios), 4),
            "maxContrastRatio": round(max(ratios), 4),
            "sampleLowest": {
                "theme": min_item["theme"],
                "foregroundHex": min_item["foregroundHex"],
                "backgroundHex": min_item["backgroundHex"],
                "contrastRatio": min_item["contrastRatio"]
            },
            "sampleHighest": {
                "theme": max_item["theme"],
                "foregroundHex": max_item["foregroundHex"],
                "backgroundHex": max_item["backgroundHex"],
                "contrastRatio": max_item["contrastRatio"]
            },
            "affectedThemes": sorted(i["theme"] for i in items)
        })

    grouped_failures.sort(key=lambda g: (g["minContrastRatio"], g["category"], g["mode"], g["foregroundToken"]))

    themes_with_failures = Counter(item["theme"] for item in failed_checks)
    theme_summary = []
    for meta in sorted(theme_metas, key=lambda m: m["id"]):
        t_id = meta["id"]
        t_all = [c for c in all_checks if c["theme"] == t_id]
        t_req = [c for c in t_all if c["required"]]
        t_pass = sum(1 for c in t_req if c["status"] == "PASS")
        t_fail = sum(1 for c in t_req if c["status"] == "FAIL")
        t_exempt = len(t_all) - len(t_req)
        t_lowest = min(t_req, key=lambda c: c["rawRatio"]) if t_req else None
        theme_summary.append({
            **meta,
            "totalPairs": len(t_all),
            "requiredPairs": len(t_req),
            "pass": t_pass,
            "fail": t_fail,
            "exempt": t_exempt,
            "status": "PASS" if t_fail == 0 else "FAIL",
            "lowestRequiredContrast": {
                "foregroundToken": t_lowest["foregroundToken"],
                "backgroundToken": t_lowest["backgroundToken"],
                "contrastRatio": t_lowest["contrastRatio"],
                "minRequired": t_lowest["minRequired"]
            } if t_lowest else None
        })

    return {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "standard": {
            "name": "WCAG 2.2 Level AA",
            "algorithm": "Relative luminance sRGB (IEC 61966-2-1 linearization with threshold 0.04045; weights R=0.2126, G=0.7152, B=0.0722; contrast = (L1 + 0.05) / (L2 + 0.05))",
            "thresholds": {
                "normalText": WCAG_NORMAL_TEXT,
                "largeText": WCAG_LARGE_TEXT,
                "uiComponentAndGraphicalObjects": WCAG_NON_TEXT,
                "focusIndicator": WCAG_NON_TEXT
            },
            "exemptions": [
                "text.disabled, action.*.foreground.disabled, action.*.border.disabled, border.disabled (WCAG 2.2 SC 1.4.3 / 1.4.11 inactive UI component exemption)",
                "border.subtle (low-emphasis decorative divider unless sole UI boundary)",
                "surface-to-surface elevation layers (informational unless sole UI boundary)",
                "focus.offset vs adjacent surface (intentionally matched/close to separate focus ring)"
            ]
        },
        "summary": {
            "expectedThemes": expected_count,
            "themesAudited": len(theme_metas),
            "themesPassed": sum(1 for t in theme_summary if t["fail"] == 0),
            "themesFailed": len(themes_with_failures),
            "totalPairsChecked": total_pairs,
            "requiredPairsChecked": len(required_checks),
            "exemptPairsChecked": len(exempt_checks),
            "passCount": len(passed_checks),
            "failCount": len(failed_checks),
            "overallStatus": "PASS" if len(failed_checks) == 0 and len(theme_metas) == expected_count else "FAIL",
            "lowestRequiredContrast": strip_raw_ratio(lowest_required) if lowest_required else None,
            "lowestOverallContrast": strip_raw_ratio(lowest_overall) if lowest_overall else None
        },
        "byMode": by_mode,
        "byCategory": by_category,
        "groupedFailures": grouped_failures,
        "themeSummary": theme_summary,
        "failures": [strip_raw_ratio(item) for item in sorted(
            failed_checks,
            key=lambda c: (c["rawRatio"], c["theme"], c["category"], c["foregroundToken"])
        )]
    }


def format_ratio(value):
    return f"{value:.2f}:1" if value is not None else "N/A"


def build_markdown_report(report):
    summary = report["summary"]
    lowest_req = summary["lowestRequiredContrast"]
    lowest_all = summary["lowestOverallContrast"]

    lines = [
        "# Theme Accessibility Audit Report (WCAG 2.2)",
        "",
        f"- **Generated (UTC):** `{report['generatedAt']}`",
        f"- **Standard:** {report['standard']['name']}",
        f"- **Overall Status:** **{summary['overallStatus']}**",
        f"- **Themes Audited:** {summary['themesAudited']} / {summary['expectedThemes']}",
        f"- **Themes Passing:** {summary['themesPassed']}",
        f"- **Themes Failing:** {summary['themesFailed']}",
        f"- **Total Contrast Pairs Checked:** {summary['totalPairsChecked']} ({summary['requiredPairsChecked']} required, {summary['exemptPairsChecked']} exempt/informational)",
        f"- **PASS:** {summary['passCount']}",
        f"- **FAIL:** {summary['failCount']}",
    ]

    if lowest_req:
        lines.append(
            f"- **Lowest Required Contrast Ratio:** {format_ratio(lowest_req['contrastRatio'])} "
            f"(`{lowest_req['foregroundToken']}` {lowest_req['foregroundHex']} vs "
            f"`{lowest_req['backgroundToken']}` {lowest_req['backgroundHex']}, "
            f"theme `{lowest_req['theme']}`, min {format_ratio(lowest_req['minRequired'])})"
        )
    if lowest_all:
        lines.append(
            f"- **Lowest Overall Contrast Ratio (including exempt):** {format_ratio(lowest_all['contrastRatio'])} "
            f"(`{lowest_all['foregroundToken']}` {lowest_all['foregroundHex']} vs "
            f"`{lowest_all['backgroundToken']}` {lowest_all['backgroundHex']}, "
            f"theme `{lowest_all['theme']}`, status `{lowest_all['status']}`)"
        )

    lines.extend([
        "",
        "## WCAG 2.2 Method & Criteria",
        "",
        f"- **Calculation:** {report['standard']['algorithm']}",
        "- **Normal text (SC 1.4.3):** minimum `4.5:1`",
        "- **Large text (SC 1.4.3):** minimum `3.0:1`",
        "- **UI component boundaries & graphical objects (SC 1.4.11):** minimum `3.0:1`",
        "- **Focus indicator (SC 1.4.11):** minimum `3.0:1` against adjacent colors",
        "",
        "### Exemptions / Informational Checks",
        ""
    ])

    for exemption in report["standard"]["exemptions"]:
        lines.append(f"- {exemption}")

    lines.extend([
        "",
        "## Summary by Mode",
        "",
        "| Mode | Themes | Total Pairs | Required | PASS | FAIL | Exempt | Lowest Required |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"
    ])

    for mode in ["light", "dark"]:
        m = report["byMode"][mode]
        m_low = format_ratio(m["lowestRequiredContrast"]["contrastRatio"]) if m["lowestRequiredContrast"] else "N/A"
        lines.append(
            f"| {mode} | {m['themesAudited']} | {m['totalPairs']} | {m['requiredPairs']} | "
            f"{m['pass']} | {m['fail']} | {m['exempt']} | {m_low} |"
        )

    lines.extend([
        "",
        "## Summary by Category",
        "",
        "| Category | Total Pairs | Required | PASS | FAIL | Exempt | Lowest Required | Lowest Overall |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"
    ])

    for category in CATEGORIES:
        c = report["byCategory"][category]
        c_low_req = format_ratio(c["lowestRequiredContrast"]["contrastRatio"]) if c["lowestRequiredContrast"] else "N/A"
        c_low_all = format_ratio(c["lowestOverallContrast"]["contrastRatio"]) if c["lowestOverallContrast"] else "N/A"
        lines.append(
            f"| {category} | {c['totalPairs']} | {c['requiredPairs']} | "
            f"{c['pass']} | {c['fail']} | {c['exempt']} | {c_low_req} | {c_low_all} |"
        )

    lines.extend([
        "",
        "### Category Pairing Rationale",
        "",
        "- **text:** `text.primary`, `text.secondary`, `text.tertiary` against `surface.canvas`, `default`, `subtle`, `muted` (4.5:1); `text.inverse` against `surface.inverse` (4.5:1); `text.disabled` against standard surfaces (exempt).",
        "- **surface:** layer-to-layer contrast among `canvas`, `default`, `subtle`, `muted`, and `inverse` (informational/exempt unless acting as sole boundary; text readability on each surface is audited under `text` without double counting).",
        "- **action:** `primary`, `secondary`, `tertiary`, `destructive` foreground vs own background (`default`, `hover`, `active` at 4.5:1; `disabled` exempt); borders vs adjacent `surface.canvas`/`surface.default` (3.0:1; `disabled` exempt); `secondary` border also checked against its own `background` (3.0:1).",
        "- **status:** `success`, `error`, `warning`, `info` `foreground` vs `background` (4.5:1); `default` indicator vs `background`, `surface.canvas`, `surface.default` (3.0:1); `border` vs `background`, `surface.canvas`, `surface.default` (3.0:1).",
        "- **border:** `border.default` and `border.strong` against standard surfaces (3.0:1); `border.subtle` and `border.disabled` recorded as exempt/informational.",
        "- **focus:** `focus.ring` against `focus.offset` and standard surfaces (3.0:1); `focus.offset` against `surface.canvas`/`surface.default` recorded as informational/exempt.",
        "",
        "## Grouped Failures",
        ""
    ])

    if not report["groupedFailures"]:
        lines.append("No WCAG 2.2 failures detected.")
    else:
        lines.extend([
            "| Mode | Category | Foreground Token | Background Token | Required | Ratio Range | Failures | Sample Lowest Theme |",
            "|---|---|---|---|---:|---|---:|---|"
        ])
        for g in report["groupedFailures"]:
            sample = g["sampleLowest"]
            ratio_range = (
                format_ratio(g["minContrastRatio"])
                if g["minContrastRatio"] == g["maxContrastRatio"]
                else f"{format_ratio(g['minContrastRatio'])} – {format_ratio(g['maxContrastRatio'])}"
            )
            lines.append(
                f"| {g['mode']} | {g['category']} | `{g['foregroundToken']}` | "
                f"`{g['backgroundToken']}` | {format_ratio(g['minRequired'])} | "
                f"{ratio_range} | {g['failureCount']} | "
                f"`{sample['theme']}` ({sample['foregroundHex']} vs {sample['backgroundHex']}) |"
            )

        lines.extend([
            "",
            "## Affected Themes Detail",
            ""
        ])
        for g in report["groupedFailures"]:
            sample = g["sampleLowest"]
            lines.append(
                f"### [{g['mode']}] {g['category']}: `{g['foregroundToken']}` vs `{g['backgroundToken']}`"
            )
            lines.append("")
            lines.append(f"- **Criterion:** {g['criterion']} (min {format_ratio(g['minRequired'])})")
            lines.append(f"- **Failure count:** {g['failureCount']} theme(s)")
            lines.append(
                f"- **Lowest:** {format_ratio(sample['contrastRatio'])} on `{sample['theme']}` "
                f"(`{sample['foregroundHex']}` vs `{sample['backgroundHex']}`)"
            )
            if len(g["affectedThemes"]) == 60 and g["mode"] in ("light", "dark"):
                lines.append(f"- **Affected themes:** All 60 `{g['mode']}` themes (see full list in `accessibility-audit.json`).")
            else:
                lines.append("- **Affected themes:** " + ", ".join(f"`{t}`" for t in g["affectedThemes"]))
            lines.append("")

    lines.extend([
        "## Per-Theme Audit Overview",
        "",
        f"Full per-theme results and individual failure records for all {summary['themesAudited']} themes are saved in `build/reports/accessibility-audit.json`.",
        "",
        "| Theme | Mode | Required | PASS | FAIL | Status | Lowest Required |",
        "|---|---|---:|---:|---:|---|---|"
    ])

    for t in report["themeSummary"]:
        low = t["lowestRequiredContrast"]
        low_text = f"{format_ratio(low['contrastRatio'])} (`{low['foregroundToken']}` vs `{low['backgroundToken']}`)" if low else "N/A"
        lines.append(
            f"| `{t['id']}` | {t['mode']} | {t['requiredPairs']} | {t['pass']} | {t['fail']} | {t['status']} | {low_text} |"
        )

    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Audit WCAG 2.2 color contrast across all built themes.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with status 1 if any required WCAG 2.2 contrast check fails."
    )
    args = parser.parse_args()

    try:
        registry_data = load_json(REGISTRY_PATH)
        expected_combinations, expected_count = validate_registry(registry_data)
        expected_files = {build_theme_filename(combo) for combo in expected_combinations}
        theme_files = validate_built_theme_files(expected_files, THEMES_DIR)
    except ValueError as error:
        raise SystemExit(f"Accessibility audit failed: {error}") from error

    theme_metas = []
    all_checks = []

    for theme_path in theme_files:
        try:
            meta, checks = audit_theme(theme_path)
        except ValueError as error:
            message = str(error)
            if theme_path.name in message:
                raise SystemExit(f"Accessibility audit failed: {message}") from error
            raise SystemExit(
                f"Accessibility audit failed for {theme_path.name}: {message}"
            ) from error

        theme_metas.append(meta)
        all_checks.extend(checks)

    report = summarize_results(theme_metas, all_checks, expected_count)
    save_json(JSON_REPORT_PATH, report)
    save_text(MD_REPORT_PATH, build_markdown_report(report))

    summary = report["summary"]
    print("========== ACCESSIBILITY AUDIT SUMMARY ==========")
    print(f"Themes audited: {summary['themesAudited']} / {summary['expectedThemes']}")
    print(f"Themes passed:  {summary['themesPassed']}")
    print(f"Themes failed:  {summary['themesFailed']}")
    print(f"Total pairs:    {summary['totalPairsChecked']}")
    print(f"Required pairs: {summary['requiredPairsChecked']}")
    print(f"Exempt pairs:   {summary['exemptPairsChecked']}")
    print(f"PASS:           {summary['passCount']}")
    print(f"FAIL:           {summary['failCount']}")
    print(f"Overall status: {summary['overallStatus']}")

    lowest_req = summary["lowestRequiredContrast"]
    if lowest_req:
        print(
            "Lowest required contrast: "
            f"{lowest_req['contrastRatio']:.2f}:1 "
            f"({lowest_req['foregroundToken']} {lowest_req['foregroundHex']} vs "
            f"{lowest_req['backgroundToken']} {lowest_req['backgroundHex']} "
            f"in {lowest_req['theme']})"
        )

    print("\n========== BY CATEGORY ==========")
    for category in CATEGORIES:
        c = report["byCategory"][category]
        print(
            f"{category:<8} total={c['totalPairs']:<5} req={c['requiredPairs']:<5} "
            f"pass={c['pass']:<5} fail={c['fail']:<5} exempt={c['exempt']:<5}"
        )

    print(f"\nJSON report: {JSON_REPORT_PATH.relative_to(ROOT)}")
    print(f"MD report:   {MD_REPORT_PATH.relative_to(ROOT)}")

    if args.strict and summary["overallStatus"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
