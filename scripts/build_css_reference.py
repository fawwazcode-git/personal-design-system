"""Deterministic generator and parity validator for docs/CSS-VARIABLE-REFERENCE.md.

Derives all 254 public CSS Custom Properties (118 semantic + 136 component) directly
from authoritative DTCG JSON sources via scripts/build_css.py's naming and semantic
partition logic, excluding the 160 internal primitive variables (primitives.css).

Usage:
  python3 scripts/build_css_reference.py              # generate docs/CSS-VARIABLE-REFERENCE.md
  python3 scripts/build_css_reference.py --check      # verify parity against sources and build/css/
"""
import argparse
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from build_css import (
    CSS_OUTPUT,
    CSS_PREFIX,
    CSS_SCHEMA_VERSION,
    collect_fresh_themes_and_sources,
    partition_semantic_tokens,
    token_path_to_css_var,
)
from build_theme import (
    ROOT,
    SEMANTIC_FILES,
    TOKENS,
    collect_semantic_contract,
    load_token_layer,
)
from validate_components import (
    discover_component_files,
    load_and_validate_component_files,
)

DEFAULT_OUTPUT = ROOT / "docs" / "CSS-VARIABLE-REFERENCE.md"

EXPECTED_SEMANTIC_COUNT = 118
EXPECTED_COMPONENT_COUNT = 136
EXPECTED_TOTAL_COUNT = EXPECTED_SEMANTIC_COUNT + EXPECTED_COMPONENT_COUNT

PUBLIC_CSS_VAR_PATTERN = re.compile(
    r"^--pds-(?:semantic|component)-[a-z0-9]+(?:-[a-z0-9]+)*$"
)
INTERNAL_PRIMITIVE_PREFIX = f"{CSS_PREFIX}-internal-primitive-"
CSS_COMMENT_PATTERN = re.compile(r"/\*.*?\*/", re.S)
CSS_DECL_PATTERN = re.compile(r"(?:^|[{;\s])(--[^\s:;{}]+)\s*:", re.M)

SEMANTIC_CATEGORY_TITLES = {
    "color": "Color",
    "dimension": "Dimension",
    "typography": "Typography",
}

SEMANTIC_GROUP_ORDER = {
    "color": (
        "text",
        "surface",
        "border",
        "focus",
        "action",
        "success",
        "error",
        "warning",
        "info",
    ),
    "dimension": (
        "spacing",
        "radius",
        "inset",
        "borderWidth",
        "focus",
    ),
    "typography": (
        "fontFamily",
        "fontSize",
        "fontWeight",
        "lineHeight",
        "letterSpacing",
    ),
}

LAYER_AXIS_LABELS = {
    "invariant": "`pds.base` (invariant)",
    "modeNeutral": "`pds.mode` (mode + neutral)",
    "brandOnly": "`pds.brand` (brand palette)",
    "brandCoupled": "`pds.brand` (mode + brand + neutral)",
}


def walk_descriptions(node, prefix=()):
    """Extract authoritative $description text for every token leaf."""
    if not isinstance(node, dict):
        return {}
    if "$value" in node:
        raw = node.get("$description", "")
        desc = " ".join(str(raw).split()) if isinstance(raw, str) else ""
        return {prefix: desc}
    descriptions = {}
    for key in sorted(k for k in node if not k.startswith("$")):
        descriptions.update(walk_descriptions(node[key], prefix + (key,)))
    return descriptions


def escape_md_cell(text):
    return text.replace("|", "\\|").strip()


def validate_public_css_var_name(css_var, expected_layer, source_path):
    if not isinstance(css_var, str) or not css_var:
        raise ValueError(f"Empty or non-string CSS variable for '{source_path}'")
    if css_var.startswith(INTERNAL_PRIMITIVE_PREFIX):
        raise ValueError(
            f"Internal primitive variable '{css_var}' must not appear in public reference"
        )
    if not PUBLIC_CSS_VAR_PATTERN.fullmatch(css_var):
        raise ValueError(
            f"Malformed public CSS variable name '{css_var}' for '{source_path}'"
        )
    required_prefix = f"{CSS_PREFIX}-{expected_layer}-"
    if not css_var.startswith(required_prefix):
        raise ValueError(
            f"CSS variable '{css_var}' does not match expected layer prefix '{required_prefix}'"
        )


def collect_reference_data():
    """Collect authoritative semantic (118) and component (136) CSS variable mappings."""
    fresh = collect_fresh_themes_and_sources()
    semantic_contract = fresh["semanticContract"]
    component_aliases = fresh["componentAliases"]
    themes = fresh["themes"]

    partition = partition_semantic_tokens(themes, semantic_contract.keys())
    axis_by_path = {}
    for bucket, paths in partition.items():
        for path_parts in paths:
            axis_by_path[path_parts] = bucket

    # Load authoritative descriptions directly from modular JSON sources.
    semantic_tree = load_token_layer("semantic", "semantic", SEMANTIC_FILES)
    semantic_descriptions = walk_descriptions(semantic_tree)

    component_files = discover_component_files(TOKENS / "components")
    comp_validation = load_and_validate_component_files(
        component_files,
        collect_semantic_contract(semantic_tree),
        semantic_tree=semantic_tree,
        raise_on_error=True,
    )
    component_descriptions = {}
    for comp_name, comp_tree in sorted(comp_validation["components"].items()):
        for path_parts, desc in walk_descriptions(comp_tree).items():
            component_descriptions[(comp_name,) + path_parts] = desc

    # Build semantic rows (118)
    semantic_rows = []
    seen_vars = {}
    seen_sources = {}
    for path_parts in sorted(semantic_contract.keys()):
        source_path = f"semantic.{'.'.join(path_parts)}"
        if not path_parts or path_parts[0] not in SEMANTIC_CATEGORY_TITLES:
            category_label = path_parts[0] if path_parts else "<empty>"
            raise ValueError(
                f"Unknown semantic category '{category_label}' for '{source_path}' "
                f"(expected one of {', '.join(sorted(SEMANTIC_CATEGORY_TITLES))})"
            )
        css_var = token_path_to_css_var("semantic", path_parts)
        validate_public_css_var_name(css_var, "semantic", source_path)

        if css_var in seen_vars:
            raise ValueError(
                f"Duplicate CSS variable '{css_var}' ({seen_vars[css_var]} vs {source_path})"
            )
        if source_path in seen_sources:
            raise ValueError(f"Duplicate source token path '{source_path}'")
        seen_vars[css_var] = source_path
        seen_sources[source_path] = css_var

        bucket = axis_by_path.get(path_parts)
        if bucket not in LAYER_AXIS_LABELS:
            raise ValueError(f"Missing semantic partition bucket for '{source_path}'")

        semantic_rows.append(
            {
                "cssVar": css_var,
                "sourcePath": source_path,
                "category": path_parts[0],
                "group": path_parts[1],
                "layerAxis": LAYER_AXIS_LABELS[bucket],
                "description": semantic_descriptions.get(path_parts, ""),
            }
        )

    semantic_var_set = {row["cssVar"] for row in semantic_rows}

    # Build component rows (136)
    component_rows = []
    for comp_name in sorted(component_aliases.keys()):
        aliases = component_aliases[comp_name]
        stylesheet = f"build/css/components/{comp_name}.css"
        for path_parts in sorted(aliases.keys()):
            source_path = f"component.{'.'.join(path_parts)}"
            css_var = token_path_to_css_var("component", path_parts)
            validate_public_css_var_name(css_var, "component", source_path)

            if css_var in seen_vars:
                raise ValueError(
                    f"Duplicate CSS variable '{css_var}' ({seen_vars[css_var]} vs {source_path})"
                )
            if source_path in seen_sources:
                raise ValueError(f"Duplicate source token path '{source_path}'")
            seen_vars[css_var] = source_path
            seen_sources[source_path] = css_var

            sem_parts = aliases[path_parts]
            sem_var = token_path_to_css_var("semantic", sem_parts)
            if sem_var not in semantic_var_set:
                raise ValueError(
                    f"Component variable '{css_var}' references unknown semantic variable '{sem_var}'"
                )

            component_rows.append(
                {
                    "cssVar": css_var,
                    "sourcePath": source_path,
                    "component": comp_name,
                    "semanticAlias": f"var({sem_var})",
                    "stylesheet": stylesheet,
                    "description": component_descriptions.get(path_parts, ""),
                }
            )

    if len(semantic_rows) != EXPECTED_SEMANTIC_COUNT:
        raise ValueError(
            f"Expected {EXPECTED_SEMANTIC_COUNT} semantic CSS variables, got {len(semantic_rows)}"
        )
    if len(component_rows) != EXPECTED_COMPONENT_COUNT:
        raise ValueError(
            f"Expected {EXPECTED_COMPONENT_COUNT} component CSS variables, got {len(component_rows)}"
        )
    if len(semantic_rows) + len(component_rows) != EXPECTED_TOTAL_COUNT:
        raise ValueError(
            f"Expected {EXPECTED_TOTAL_COUNT} total public CSS variables, "
            f"got {len(semantic_rows) + len(component_rows)}"
        )

    return {
        "semanticRows": semantic_rows,
        "componentRows": component_rows,
        "partitionCounts": {k: len(v) for k, v in partition.items()},
        "componentNames": sorted(component_aliases.keys()),
    }


def render_reference_markdown(data):
    """Deterministically render docs/CSS-VARIABLE-REFERENCE.md without raw HEX/px duplication."""
    semantic_rows = data["semanticRows"]
    component_rows = data["componentRows"]
    partition_counts = data["partitionCounts"]
    component_names = data["componentNames"]

    lines = [
        "# CSS Variable Reference",
        "## Personal Design System",
        "",
        "<!-- Auto-generated by scripts/build_css_reference.py — DO NOT EDIT MANUALLY. -->",
        "<!-- Regenerate: python3 scripts/build_css_reference.py | Verify: python3 scripts/build_css_reference.py --check -->",
        "",
        "| Metadata | Value |",
        "|---|---|",
        "| Document Type | Public CSS Custom Properties Reference (Generated) |",
        "| Public CSS Variables | `254` (`118` semantic + `136` component) |",
        "| Excluded Internal Variables | `160` (`--pds-internal-primitive-*` in opt-in `build/css/primitives.css`) |",
        f"| CSS Schema Version | `{CSS_SCHEMA_VERSION}` |",
        "| Authoritative Source | Modular DTCG JSON under `tokens/` via `scripts/build_css.py` |",
        "| Generator / Validator | `scripts/build_css_reference.py` (`--check`) |",
        "| Related Documents | [README.md](../README.md), [USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md), [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md), [TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) |",
        "",
        "---",
        "",
        "## Overview & Naming Contract",
        "",
        "This reference catalogs all **`254` public CSS Custom Properties** emitted by `scripts/build_css.py` into `build/css/` and distributed via `@fawwazcode-git/personal-design-system/css` exports:",
        "",
        "- **Naming formula (`camelCase` → `kebab-case`):**",
        "  - `semantic.<path>` → `--pds-semantic-<kebab-path>` (`118` variables)",
        "  - `component.<path>` → `--pds-component-<kebab-path>` (`136` variables, pure `var(--pds-semantic-...)` aliases)",
        "- **Cascade layer partition (`@layer pds.primitives, pds.base, pds.mode, pds.brand, pds.components;`):**",
        f"  - `pds.base` (invariant across all `120` themes): `{partition_counts['invariant']}` semantic variables",
        f"  - `pds.mode` (determined by `data-pds-mode` + `data-pds-neutral`): `{partition_counts['modeNeutral']}` semantic variables",
        f"  - `pds.brand` (determined by `data-pds-brand` alone): `{partition_counts['brandOnly']}` semantic variables",
        f"  - `pds.brand` (3-way WCAG contrast-coupled `mode` + `brand` + `neutral`): `{partition_counts['brandCoupled']}` semantic variables",
        f"  - `pds.components` (semantic aliases across `{len(component_names)}` components): `{len(component_rows)}` component variables",
        "- **Internal primitives excluded:** The `160` `--pds-internal-primitive-*` variables in opt-in `build/css/primitives.css` are internal building blocks and intentionally omitted from this public reference.",
        "- **No duplicated raw values:** Resolved HEX colors and pixel/rem values vary across `120` theme combinations and remain authoritative in `tokens/` and generated `build/css/` files (see [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) for source token scales).",
        "",
        "---",
        "",
        f"## 1. Semantic CSS Variables (`{len(semantic_rows)}`)",
        "",
    ]

    # Group semantic rows by category and canonical group order
    unknown_categories = sorted(
        {r["category"] for r in semantic_rows} - set(SEMANTIC_CATEGORY_TITLES)
    )
    if unknown_categories:
        raise ValueError(
            f"Unknown semantic category(ies) in reference data: {', '.join(unknown_categories)}"
        )
    for category in ("color", "dimension", "typography"):
        cat_rows = [r for r in semantic_rows if r["category"] == category]
        cat_title = SEMANTIC_CATEGORY_TITLES[category]
        lines.append(f"### 1.{('color', 'dimension', 'typography').index(category) + 1} Semantic {cat_title} (`{len(cat_rows)}`)")
        lines.append("")

        ordered_groups = list(SEMANTIC_GROUP_ORDER[category])
        extra_groups = sorted({r["group"] for r in cat_rows} - set(ordered_groups))
        for group in ordered_groups + extra_groups:
            group_rows = [r for r in cat_rows if r["group"] == group]
            if not group_rows:
                continue
            lines.append(f"#### `semantic.{category}.{group}` (`{len(group_rows)}`)")
            lines.append("")
            lines.append("| CSS Variable | Source Token Path | Layer / Theme Axis | Description |")
            lines.append("|---|---|---|---|")
            for row in sorted(group_rows, key=lambda r: r["cssVar"]):
                desc = escape_md_cell(row["description"]) or "—"
                lines.append(
                    f"| `{row['cssVar']}` | `{row['sourcePath']}` | {row['layerAxis']} | {desc} |"
                )
            lines.append("")

    lines.extend(
        [
            "---",
            "",
            f"## 2. Component CSS Variables (`{len(component_rows)}`)",
            "",
            "Component variables live in `@layer pds.components` and re-evaluate `var(--pds-semantic-...)` aliases on `:root, [data-pds-mode], [data-pds-brand], [data-pds-neutral]`.",
            "",
        ]
    )

    for idx, comp_name in enumerate(component_names, 1):
        comp_rows = [r for r in component_rows if r["component"] == comp_name]
        title = comp_name[:1].upper() + comp_name[1:]
        lines.append(f"### 2.{idx} {title} (`component.{comp_name}` — `{len(comp_rows)}`)")
        lines.append("")
        lines.append(f"Stylesheet: `build/css/components/{comp_name}.css` (npm export `@fawwazcode-git/personal-design-system/css/components/{comp_name}.css`).")
        lines.append("")
        lines.append("| CSS Variable | Source Token Path | Semantic Alias | Description |")
        lines.append("|---|---|---|---|")
        for row in sorted(comp_rows, key=lambda r: r["cssVar"]):
            desc = escape_md_cell(row["description"]) or "—"
            lines.append(
                f"| `{row['cssVar']}` | `{row['sourcePath']}` | `{row['semanticAlias']}` | {desc} |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def parse_reference_tables(markdown_text):
    """Parse all variable table rows from a CSS Variable Reference markdown document.

    Detects malformed rows, malformed variable names, internal primitive leaks,
    and duplicate variables or source token paths.
    """
    errors = []
    semantic_entries = {}
    component_entries = {}
    seen_vars = set()
    seen_sources = set()

    current_section = None  # "semantic" or "component"
    in_table = False

    for lineno, raw_line in enumerate(markdown_text.splitlines(), 1):
        line = raw_line.strip()
        if line.startswith("## 1. Semantic CSS Variables"):
            current_section = "semantic"
            in_table = False
            continue
        if line.startswith("## 2. Component CSS Variables"):
            current_section = "component"
            in_table = False
            continue
        if line.startswith("## ") and not line.startswith(("## 1.", "## 2.")):
            current_section = None
            in_table = False
            continue

        if current_section is None:
            continue

        if line.startswith("| CSS Variable |"):
            in_table = True
            continue
        if in_table and line.startswith("|---"):
            continue
        if in_table and not line.startswith("|"):
            in_table = False
            continue
        if not in_table:
            continue

        # Parse 4-column table row (handle escaped \| inside description)
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip("|"))]
        if len(cells) != 4:
            errors.append(
                f"Line {lineno}: Malformed table row (expected 4 columns, got {len(cells)}): {line}"
            )
            continue

        col_var, col_src, col_third, _col_desc = cells
        m_var = re.fullmatch(r"`([^`]+)`", col_var)
        m_src = re.fullmatch(r"`([^`]+)`", col_src)
        if not m_var:
            errors.append(f"Line {lineno}: Malformed CSS variable cell (expected backticked name): {col_var!r}")
            continue
        if not m_src:
            errors.append(f"Line {lineno}: Malformed source token path cell (expected backticked path): {col_src!r}")
            continue

        css_var = m_var.group(1)
        source_path = m_src.group(1)

        if css_var.startswith(INTERNAL_PRIMITIVE_PREFIX):
            errors.append(
                f"Line {lineno}: Internal primitive variable '{css_var}' is prohibited in public reference"
            )
            continue
        if not PUBLIC_CSS_VAR_PATTERN.fullmatch(css_var):
            errors.append(
                f"Line {lineno}: Malformed public CSS variable name '{css_var}'"
            )
            continue

        if css_var in seen_vars:
            errors.append(f"Line {lineno}: Duplicate CSS variable '{css_var}'")
            continue
        if source_path in seen_sources:
            errors.append(f"Line {lineno}: Duplicate source token path '{source_path}'")
            continue
        seen_vars.add(css_var)
        seen_sources.add(source_path)

        if current_section == "semantic":
            if not css_var.startswith(f"{CSS_PREFIX}-semantic-"):
                errors.append(
                    f"Line {lineno}: Non-semantic variable '{css_var}' in Semantic section"
                )
                continue
            if not source_path.startswith("semantic."):
                errors.append(
                    f"Line {lineno}: Invalid semantic source path '{source_path}' for '{css_var}'"
                )
                continue
            semantic_entries[css_var] = {
                "sourcePath": source_path,
                "layerAxis": col_third,
                "line": lineno,
            }
        else:
            if not css_var.startswith(f"{CSS_PREFIX}-component-"):
                errors.append(
                    f"Line {lineno}: Non-component variable '{css_var}' in Component section"
                )
                continue
            if not source_path.startswith("component."):
                errors.append(
                    f"Line {lineno}: Invalid component source path '{source_path}' for '{css_var}'"
                )
                continue
            m_alias = re.fullmatch(r"`(var\(--pds-semantic-[a-z0-9]+(?:-[a-z0-9]+)*\))`", col_third)
            if not m_alias:
                errors.append(
                    f"Line {lineno}: Malformed semantic alias cell for '{css_var}': {col_third!r}"
                )
                continue
            component_entries[css_var] = {
                "sourcePath": source_path,
                "semanticAlias": m_alias.group(1),
                "line": lineno,
            }

    return semantic_entries, component_entries, errors


def collect_built_css_public_vars(css_dir):
    """Collect and validate all CSS custom property declarations in build/css/ (excluding primitives.css).

    Returns (declared_public_vars, css_errors). Any non---pds- prefix, uppercase/malformed
    public variable name, or --pds-internal-primitive-* declaration outside primitives.css
    is reported as an explicit validation error rather than silently skipped.
    """
    css_dir = Path(css_dir)
    if not css_dir.is_dir():
        raise FileNotFoundError(
            f"CSS distribution directory not found: {css_dir} (run 'python3 scripts/build_css.py' or 'npm run build:css' first)"
        )
    declared = set()
    css_errors = []
    seen_errors = set()
    required_prefix = f"{CSS_PREFIX}-"

    def record_error(message):
        if message not in seen_errors:
            seen_errors.add(message)
            css_errors.append(message)

    for css_file in sorted(css_dir.rglob("*.css")):
        if css_file.name == "primitives.css":
            continue
        rel_path = css_file.relative_to(css_dir).as_posix()
        text = CSS_COMMENT_PATTERN.sub("", css_file.read_text(encoding="utf-8"))
        for match in CSS_DECL_PATTERN.finditer(text):
            var_name = match.group(1)
            if var_name.startswith(INTERNAL_PRIMITIVE_PREFIX):
                record_error(
                    f"Built CSS '{rel_path}': internal primitive variable '{var_name}' is prohibited outside primitives.css"
                )
            elif not var_name.startswith(required_prefix):
                record_error(
                    f"Built CSS '{rel_path}': unexpected non-{required_prefix} custom property '{var_name}'"
                )
            elif not PUBLIC_CSS_VAR_PATTERN.fullmatch(var_name):
                record_error(
                    f"Built CSS '{rel_path}': malformed or invalid public CSS variable '{var_name}'"
                )
            else:
                declared.add(var_name)
    return declared, css_errors


def validate_reference_document(doc_path, data, expected_md, css_dir=None):
    """Validate an existing CSS Variable Reference document for structural, mapping, CSS, and freshness parity."""
    errors = []
    doc_path = Path(doc_path)
    if not doc_path.is_file():
        return [f"Documentation file does not exist: {doc_path}"]

    actual_md = doc_path.read_text(encoding="utf-8")
    sem_parsed, comp_parsed, parse_errors = parse_reference_tables(actual_md)
    errors.extend(parse_errors)

    expected_sem = {r["cssVar"]: r for r in data["semanticRows"]}
    expected_comp = {r["cssVar"]: r for r in data["componentRows"]}

    # Missing & unknown semantic variables
    missing_sem = sorted(set(expected_sem) - set(sem_parsed))
    unknown_sem = sorted(set(sem_parsed) - set(expected_sem))
    if missing_sem:
        errors.append(
            f"Missing {len(missing_sem)} semantic CSS variable(s): {', '.join(missing_sem[:10])}"
        )
    if unknown_sem:
        errors.append(
            f"Unknown {len(unknown_sem)} semantic CSS variable(s): {', '.join(unknown_sem[:10])}"
        )

    # Missing & unknown component variables
    missing_comp = sorted(set(expected_comp) - set(comp_parsed))
    unknown_comp = sorted(set(comp_parsed) - set(expected_comp))
    if missing_comp:
        errors.append(
            f"Missing {len(missing_comp)} component CSS variable(s): {', '.join(missing_comp[:10])}"
        )
    if unknown_comp:
        errors.append(
            f"Unknown {len(unknown_comp)} component CSS variable(s): {', '.join(unknown_comp[:10])}"
        )

    # Mapping accuracy checks
    for css_var, exp in expected_sem.items():
        got = sem_parsed.get(css_var)
        if not got:
            continue
        if got["sourcePath"] != exp["sourcePath"]:
            errors.append(
                f"Invalid semantic mapping for '{css_var}': documented '{got['sourcePath']}', expected '{exp['sourcePath']}'"
            )
        if got["layerAxis"] != exp["layerAxis"]:
            errors.append(
                f"Invalid layer/axis for '{css_var}': documented '{got['layerAxis']}', expected '{exp['layerAxis']}'"
            )

    for css_var, exp in expected_comp.items():
        got = comp_parsed.get(css_var)
        if not got:
            continue
        if got["sourcePath"] != exp["sourcePath"]:
            errors.append(
                f"Invalid component mapping for '{css_var}': documented '{got['sourcePath']}', expected '{exp['sourcePath']}'"
            )
        if got["semanticAlias"] != exp["semanticAlias"]:
            errors.append(
                f"Invalid semantic alias for '{css_var}': documented '{got['semanticAlias']}', expected '{exp['semanticAlias']}'"
            )

    # Cross-check against built CSS files when css_dir is provided
    if css_dir is not None:
        try:
            built_vars, css_scan_errors = collect_built_css_public_vars(css_dir)
        except FileNotFoundError as exc:
            errors.append(str(exc))
        else:
            errors.extend(css_scan_errors)
            doc_all = set(sem_parsed) | set(comp_parsed)
            missing_in_doc = sorted(built_vars - doc_all)
            missing_in_css = sorted(doc_all - built_vars)
            if missing_in_doc:
                errors.append(
                    f"Built CSS contains {len(missing_in_doc)} undocumented public variable(s): {', '.join(missing_in_doc[:10])}"
                )
            if missing_in_css:
                errors.append(
                    f"Document lists {len(missing_in_css)} variable(s) not declared in {css_dir}: {', '.join(missing_in_css[:10])}"
                )

    # Exact deterministic freshness check (detects stale metadata, headings, or descriptions)
    if actual_md != expected_md:
        errors.append(
            f"Stale documentation detected in {doc_path}: content differs from deterministic generator output. "
            f"Run 'python3 scripts/build_css_reference.py' to regenerate."
        )

    return errors


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate or validate docs/CSS-VARIABLE-REFERENCE.md (254 public CSS variables)."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate existing reference document against authoritative sources and build/css/ without writing.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Output markdown path (default: docs/CSS-VARIABLE-REFERENCE.md).",
    )
    parser.add_argument(
        "--css-dir",
        type=Path,
        default=CSS_OUTPUT,
        help="Built CSS directory for live parity check in --check mode (default: build/css).",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        data = collect_reference_data()
        expected_md = render_reference_markdown(data)
    except Exception as exc:
        print(f"CSS VARIABLE REFERENCE FAILED: {exc}", file=sys.stderr)
        return 1

    sem_count = len(data["semanticRows"])
    comp_count = len(data["componentRows"])
    total_count = sem_count + comp_count

    if args.check:
        errors = validate_reference_document(
            args.output,
            data,
            expected_md,
            css_dir=args.css_dir,
        )
        print("========== CSS VARIABLE REFERENCE CHECK ==========")
        print(f"Target file:         {args.output}")
        print(f"CSS directory:       {args.css_dir}")
        print(f"Semantic variables:  {sem_count}/{EXPECTED_SEMANTIC_COUNT}")
        print(f"Component variables: {comp_count}/{EXPECTED_COMPONENT_COUNT}")
        print(f"Total public vars:   {total_count}/{EXPECTED_TOTAL_COUNT}")
        print(f"Total errors:        {len(errors)}")
        if errors:
            for err in errors:
                print(f"  [ERROR] {err}", file=sys.stderr)
            print("\nCSS VARIABLE REFERENCE CHECK: FAIL")
            return 1
        print("\nCSS VARIABLE REFERENCE CHECK: PASS")
        return 0

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(expected_md, encoding="utf-8")
    print("========== CSS VARIABLE REFERENCE BUILD ==========")
    print(f"Semantic variables:  {sem_count}")
    print(f"Component variables: {comp_count}")
    print(f"Total public vars:   {total_count}")
    print(f"Output file:         {args.output}")
    print("\nCSS VARIABLE REFERENCE BUILD: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
