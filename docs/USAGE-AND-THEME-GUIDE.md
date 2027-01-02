# Usage & Theme Guide

Operational guide for consuming `@fawwazcode-git/personal-design-system` CSS and JSON distributions in applications, and for validating tokens, building resolved themes, and running strict WCAG 2.2 accessibility audits in the repository.

> **Start Here by Role:**
> - **External npm Consumers (no Python required):** Jump directly to [§5.5 Layered CSS Custom Properties](#55-build--consume-layered-css-custom-properties-buildcss) and [§5.6 npm Package Installation & Exports](#56-npm-package-installation--exports-fawwazcode-gitpersonal-design-system), then reference [docs/INTEGRATION-RECIPES.md](INTEGRATION-RECIPES.md) (Vite 8, TypeScript, Tailwind CSS v4, Vanilla JS), [§7 Theme Configuration](#7-theme-configuration), [§10 Component State Contract](#10-component-state-contract), and [§12.1 Consumer Troubleshooting](#121-consumer-troubleshooting-npm-package).
> - **Repository Maintainers (Python 3.10+ CLI):** Start at [§1 Prerequisites & Setup](#1-prerequisites--setup) through [§6 Running Strict Accessibility Audits](#6-running-strict-accessibility-audits) and [§12.2 Maintainer Troubleshooting](#122-maintainer-troubleshooting-repository-cli).

---

## 1. Prerequisites & Setup

- **Python:** Python **3.10+** (`python3`).
- **Dependencies:** None. All eight CLI scripts in `scripts/` use the Python standard library exclusively (`argparse`, `json`, `pathlib`, `re`, `tempfile`, etc.).
- **Working Directory:** Run commands from the repository root (`personal-design-system/`).
- **Generated Directory:** Build outputs and audit reports are written to `build/` (`build/tokens/`, `build/themes/`, `build/css/`, and `build/reports/`), which is gitignored and regenerated deterministically from `tokens/`.

Verify your Python environment:

```bash
python3 --version
```

---

## 2. Quick Start

Run the full verification and build pipeline from the repository root:

```bash
python3 scripts/validate_primitives.py
python3 scripts/validate_components.py
python3 scripts/build_tokens.py
python3 scripts/build_theme.py --all
python3 scripts/audit_theme_accessibility.py --strict
python3 scripts/build_css.py
python3 scripts/validate_css.py
python3 scripts/build_css_reference.py --check
```

Expected results on a clean baseline:

- Primitive validation: `3` files, `160` tokens PASS, `0` FAIL.
- Component validation: `5` files (`button`, `checkbox`, `input`, `select`, `textarea`), `136` tokens PASS, `0` FAIL.
- Consolidated tokens build: `11` modular source files merged into `build/tokens/tokens.json` (`414` tokens: `160` primitive, `118` semantic, `136` component; `254` aliases preserved; `120` theme configurations excluded).
- Theme build: `120 / 120` combinations PASS, written to `build/themes/*.json`.
- Accessibility audit (`--strict`): `120 / 120` themes PASS, `10,920 / 10,920` required contrast pairs PASS, `0` FAIL.
- CSS build: `38` files (`37` CSS + `manifest.json`) written to `build/css/`, covering all `120` themes.
- CSS validation: `160 / 160` primitive parity, `30,480 / 30,480` theme parity (`14,160` semantic + `16,320` component), `0` errors PASS.
- CSS variable reference check: `254 / 254` public CSS variables (`118` semantic + `136` component), `0` errors PASS.

---

## 3. Validating Primitive Tokens

Command:

```bash
python3 scripts/validate_primitives.py
```

Optional positional arguments allow validating specific primitive files instead of the default set (`tokens/primitives/color.json`, `tokens/primitives/spacing.json`, `tokens/primitives/typography.json`):

```bash
python3 scripts/validate_primitives.py tokens/primitives/color.json
```

What it validates (aligned with DTCG Format Module 2025.10 and `TOK-ARCH-001`):

- Strict JSON syntax and duplicate JSON key rejection (`VAL-001`, `VAL-009`).
- `camelCase` naming convention and forbidden characters (`VAL-006`).
- Presence of `$value` and resolvable effective `$type` including group-level inheritance (`VAL-002`, `VAL-003`).
- Value structure and constraints for `color` (`colorSpace`, `components`, `hex` consistency), `dimension` (`value`, `unit`), `fontFamily`, `fontWeight`, and `number` (`VAL-007`).
- Prohibition of cross-layer references from primitives (`VAL-004`).

Exit code is `0` on `PASS` and non-zero on any validation issue.

---

## 4. Validating Component Tokens

Command:

```bash
python3 scripts/validate_components.py
```

Optional positional arguments allow validating specific component files instead of the default discovery (`tokens/components/*.json`):

```bash
python3 scripts/validate_components.py tokens/components/textarea.json
```

What it validates:

- Strict JSON parsing and duplicate key rejection (`VAL-001`, `VAL-009`).
- `camelCase` naming and DTCG token/group structure (`VAL-002`, `VAL-003`, `VAL-006`).
- Strict **Component → Semantic** dependency rule: every component `$value` must be a single `{semantic.*}` reference. Direct `{primitive.*}`, `{component.*}` (including self-references), `{theme.*}`, and raw literal values are rejected (`VAL-004`, `VAL-007`).
- Target existence across all 118 semantic tokens (`color`, `dimension`, `typography`) and circular reference detection (`VAL-004`, `VAL-005`).
- Effective `$type` compatibility between referencing component tokens and target semantic tokens (`VAL-011`).

Exit code is `0` on `PASS` and non-zero on any failure.

---

## 5. Building Themes

The theme builder is [scripts/build_theme.py](../scripts/build_theme.py). Run `python3 scripts/build_theme.py --help` to inspect all supported flags:

```text
--mode MODE
--category CATEGORY
--palette PALETTE
--neutral NEUTRAL
--output-dir OUTPUT_DIR
--all
```

### 5.1 Build the Default Theme

Running without flags reads `theme.registry.default` from [tokens/themes/themes.json](../tokens/themes/themes.json) (`light` / `technologyCorporate` / `corporateBlue` / `pureNeutral`):

```bash
python3 scripts/build_theme.py
```

Output path:

```text
build/themes/light-technologyCorporate-corporateBlue-pureNeutral.json
```

### 5.2 Build a Single Custom Combination

Pass any subset of `--mode`, `--category`, `--palette`, and `--neutral`. Omitted flags fall back to `theme.registry.default`:

```bash
python3 scripts/build_theme.py \
  --mode dark \
  --category creativeDigital \
  --palette digitalViolet \
  --neutral coolNeutral
```

Output path:

```text
build/themes/dark-creativeDigital-digitalViolet-coolNeutral.json
```

### 5.3 Build All 120 Registered Combinations

```bash
python3 scripts/build_theme.py --all
```

Behavior:

- Validates the theme registry (`supportedCombinationCount`, duplicate combination detection, reference validity, full Cartesian coverage).
- Runs pre-resolution structural validation and ownership rules across all 120 combinations.
- Validates and resolves all implemented component token files (`tokens/components/*.json`) read-only against each theme's composed `theme.semantic` tree without modifying `theme.semantic`.
- Publishes outputs atomically from a temporary staging directory into `build/themes/` (or the directory given by `--output-dir`, see §5.4) only if all `120 / 120` combinations succeed. Any failure aborts the build with a non-zero exit code without publishing partial outputs.

> **Current Output Boundary:** `scripts/build_theme.py` produces per-theme resolved JSON files (default `build/themes/`). For the consolidated DTCG Design Tokens JSON bundle (`build/tokens/tokens.json`), use `scripts/build_tokens.py` (see §5.6). For web CSS Custom Properties distribution (`build/css/`), use `scripts/build_css.py` (see §5.5). Additional platform transformers (`TypeScript`, `Dart`) remain **Planned / Not Implemented**.

### 5.4 Choose the Output Directory (`--output-dir`)

By default, themes are written to `build/themes/`. Use `--output-dir PATH` to write them elsewhere. It works with single-theme builds and with `--all`:

```bash
python3 scripts/build_theme.py --all --output-dir /tmp/pds-themes
python3 scripts/build_theme.py --mode dark --output-dir build/custom
```

Restrictions (enforced by `resolve_output_dir()`; the default path goes through the same validation as an explicit `--output-dir`):

| Output directory | Result |
|---|---|
| Omitted (default `build/themes/`) | Accepted |
| Strict descendant of `build/` (for example `build/custom`) | Accepted |
| `build/` itself | Accepted for single-theme builds; **rejected for `--all`** (prevents replacing `build/` and deleting `build/reports/`) |
| Any directory outside the repository that is not an ancestor of the repository root (for example `/tmp/pds-themes`) | Accepted |
| Repository root, any ancestor of the repository root (for example `..`, `../..`, `~`), `scripts/`, `docs/`, `.git/`, `tokens/`, or any other repository path outside `build/` | Rejected: `THEME BUILD FAILED: Invalid --output-dir ...`, exit code `1` |
| A symlink (or a symlinked `build/`) whose resolved target is an ancestor of the repository root, or inside the repository outside `build/` (or `build/` itself under `--all`) | Rejected |
| A symlink whose resolved target is outside the repository (and not an ancestor of the repository root) | Accepted |
| Empty path, path containing a null byte, filesystem root, or a path that (or whose ancestor) is not a directory | Rejected |

The path is resolved (symlinks followed) before the check, and the allowed in-repository area is the literal `<repo>/build` path.

Notes:

- **`--all` replaces the target directory.** The 120 files are built in a staging directory next to the target, then swapped in atomically. Any other file already inside the target directory is removed. Use a dedicated directory.
- A single-theme build writes only one file and leaves other files in the directory untouched.
- **Permissions (POSIX):** each generated JSON file is set to `0644`. With `--all`, the published directory is set to `0755`. A failed `chmod` aborts the build with an error; on Windows, permission changes are skipped.
- `scripts/audit_theme_accessibility.py` reads only `build/themes/`. To audit themes, build them into the default directory.

### 5.5 Build & Consume Layered CSS Custom Properties (`build/css/`)

The CSS distribution builder is [scripts/build_css.py](../scripts/build_css.py) and its validator is [scripts/validate_css.py](../scripts/validate_css.py):

```bash
python3 scripts/build_css.py                             # writes build/css/ (38 files); npm run build:css
python3 scripts/build_css.py --output-dir /tmp/pds-css   # custom output dir (same safety rules as §5.4 --all)
python3 scripts/validate_css.py                          # verifies syntax, @layer order, 30,480/30,480 parity
python3 scripts/build_css_reference.py                   # regenerates docs/CSS-VARIABLE-REFERENCE.md (npm run build:css-reference)
python3 scripts/build_css_reference.py --check           # verifies 254/254 reference parity (npm run validate:css-reference; requires build/css/)
```

`build_css.py` builds all `120` resolved themes freshly from authoritative `tokens/` sources (preventing stale `build/themes/*.json` consumption), validates `themeSchemaVersion == "1.0.0"`, and emits `38` deterministic files (`0644` files, `0755` directories, atomic swap):

- `manifest.json` (`cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`, token counts, file index)
- `layers.css`: `@layer pds.primitives, pds.base, pds.mode, pds.brand, pds.components;` — **must always be loaded first** when selectively importing individual CSS files so the five cascade layers stay in deterministic priority order regardless of import order.
- `base.css`: all `118` semantic tokens for `theme.registry.default` (`light` / `corporateBlue` / `pureNeutral`) + `color-scheme: light`, bound to `:root, [data-pds-mode], [data-pds-brand], [data-pds-neutral]` so nested theme roots cleanly reset omitted attributes to defaults.
- `modes/*.css` (`6` files): `2` modes × `3` neutral profiles (`42` mode/neutral tokens + `4` default-brand 3-way fallbacks + `color-scheme`)
- `brands/*.css` (`20` files): `4` brand-only tokens + `4` three-way `(mode, brandPalette, neutralProfile)` WCAG contrast-adjusted foreground tokens with default-attribute fallback selectors
- `components/index.css` and `components/{button,checkbox,input,select,textarea}.css` (`6` files): pure `var(--pds-semantic-...)` aliases for all `136` component tokens, bound to `:root, [data-pds-mode], [data-pds-brand], [data-pds-neutral]`
- `primitives.css` (opt-in only, **not** imported by `index.css` or `all-themes.css`): `160` internal `--pds-internal-primitive-*` tokens
- Entry points: `index.css` (default theme + all `5` components) and `all-themes.css` (all `120` theme combinations)

**Naming contract:** `semantic.<path>` → `--pds-semantic-<kebab-path>`, `component.<path>` → `--pds-component-<kebab-path>`, `primitive.<path>` → `--pds-internal-primitive-<kebab-path>` (strict `camelCase` → `kebab-case`, e.g., `--pds-semantic-color-text-primary`, `--pds-component-button-base-focus-ring-width`). For the complete generated catalog of all `254` public CSS custom properties (`118` semantic + `136` component), see [docs/CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md). Regenerate it with `npm run build:css-reference` (`python3 scripts/build_css_reference.py`) and verify parity with `npm run validate:css-reference` (`python3 scripts/build_css_reference.py --check`). Standalone `--check` / `npm run validate:css-reference` validates live parity against `build/css/`, so `build/css/` must exist first — run `npm run build:css` (`python3 scripts/build_css.py`) whenever CSS artifacts have not been built yet or need rebuilding (`npm run validate` runs `npm run build:css` automatically beforehand).

**Theme selection (zero JavaScript required for static themes):**

```html
<!-- Default theme (no attributes needed): light / corporateBlue / pureNeutral -->
<html>

<!-- Partial override: omitted attributes fall back to registry defaults -->
<html data-pds-mode="dark" data-pds-brand="digitalViolet">

<!-- Explicit combination or nested scoped container -->
<section data-pds-mode="dark" data-pds-brand="digitalViolet" data-pds-neutral="warmNeutral">
```

**Using CSS Custom Properties (`--pds-semantic-*` and `--pds-component-*`):**

```css
.panel {
  background: var(--pds-semantic-color-surface-default);
  color: var(--pds-semantic-color-text-primary);
  border: 1px solid var(--pds-semantic-color-border-default);
}

.btn-primary {
  background: var(--pds-component-button-variant-primary-default-background);
  color: var(--pds-component-button-variant-primary-default-text);
  border: var(--pds-component-button-variant-primary-border-width) solid
    var(--pds-component-button-variant-primary-default-border);
  border-radius: var(--pds-component-button-base-radius);
  padding: var(--pds-component-button-base-padding-vertical)
    var(--pds-component-button-base-padding-horizontal);
}

.btn-primary:hover {
  background: var(--pds-component-button-variant-primary-hover-background);
  border-color: var(--pds-component-button-variant-primary-hover-border);
}
```

> **Scoping, Silent Fallback & Import Order Rules:**
> - **Silent fallback on `/css` (`index.css`):** `index.css` (`@fawwazcode-git/personal-design-system/css`) loads **only** `layers.css`, `base.css`, and `components/index.css` (the default `light` / `corporateBlue` / `pureNeutral` theme). Setting `data-pds-mode="dark"`, `data-pds-brand="..."`, or `data-pds-neutral="..."` without importing `all-themes.css` (`/css/all`) or the matching `modes/*.css` and `brands/*.css` will **silently fall back** to default values with no browser or CSS error.
> - **Co-located attributes:** Always **co-locate** `data-pds-mode`, `data-pds-brand`, and `data-pds-neutral` on the **same theme root element** (`<html>`, `<body>`, or a self-contained nested container). All attribute values are **case-sensitive `camelCase`** (see §7 or `manifest.json`). Because `base.css` resets semantic defaults and `components/*.css` re-evaluates component `var()` aliases on `:root, [data-pds-mode], [data-pds-brand], [data-pds-neutral]`, nested partial theme roots (such as `<section data-pds-brand="forestGreen">` or `<section data-pds-mode="light">` inside a dark parent) safely fall back to `theme.registry.default` for omitted attributes without leaking parent colors.
> - **Import order & bundler vs. no-bundler:** When selectively importing individual files (instead of `index.css` or `all-themes.css`), always load `layers.css` **first**. With a CSS bundler, `all-themes.css` inlines its internal `@import` chain at build time; in plain HTML without a bundler, `all-themes.css` chains `35` CSS files via relative `@import` (`29` in `all-themes.css` + `5` in `components/index.css`), so prefer loading selective files (`layers.css`, `base.css`, the required `modes/*.css` / `brands/*.css`, and needed `components/*.css`). Requires browsers supporting CSS `@layer` (Chrome 99+, Firefox 97+, Safari 15.4+, Edge 99+).

### 5.6 npm Package Installation & Exports (`@fawwazcode-git/personal-design-system`)

Consumers installing the public npm package (`MIT` License, zero runtime dependencies) do **not** require Python:

```bash
npm install @fawwazcode-git/personal-design-system
```

Supported `package.json` export subpaths (`12` total, mapped directly to `build/css/`, `build/tokens/`, and `package.json`). Importing the bare package name `@fawwazcode-git/personal-design-system` or unexported internal paths (such as `/build/tokens/tokens.json`) is intentionally rejected with `ERR_PACKAGE_PATH_NOT_EXPORTED`:

| Import Subpath | Package Target | Purpose |
|---|---|---|
| `@fawwazcode-git/personal-design-system/css` | `./build/css/index.css` | Default theme (`light` / `corporateBlue` / `pureNeutral`) + all `5` components (also `"style"` field) |
| `@fawwazcode-git/personal-design-system/css/all` | `./build/css/all-themes.css` | All `120` theme combinations (`layers` + `base` + `6` modes + `20` brands + `5` components) |
| `@fawwazcode-git/personal-design-system/css/layers.css` | `./build/css/layers.css` | Mandatory first import for selective loading (`@layer` priority lock) |
| `@fawwazcode-git/personal-design-system/css/base.css` | `./build/css/base.css` | Default `118` semantic tokens on `:root` and `[data-pds-*]` theme roots |
| `@fawwazcode-git/personal-design-system/css/primitives.css` | `./build/css/primitives.css` | Opt-in internal primitives (`--pds-internal-primitive-*`) |
| `@fawwazcode-git/personal-design-system/css/manifest.json` | `./build/css/manifest.json` | Machine-readable metadata & schema compatibility |
| `@fawwazcode-git/personal-design-system/css/modes/*.css` | `./build/css/modes/*.css` | `6` mode × neutral files |
| `@fawwazcode-git/personal-design-system/css/brands/*.css` | `./build/css/brands/*.css` | `20` brand palette files (with 3-way contrast rules) |
| `@fawwazcode-git/personal-design-system/css/components` | `./build/css/components/index.css` | All `5` component alias sheets |
| `@fawwazcode-git/personal-design-system/css/components/*.css` | `./build/css/components/*.css` | Individual component alias sheets (`button`, `checkbox`, `input`, `select`, `textarea`) |
| `@fawwazcode-git/personal-design-system/tokens` | `./build/tokens/tokens.json` | Consolidated DTCG Design Tokens JSON (`414` tokens under `primitive`, `semantic`, `component`; `254` aliases preserved; `120` theme configs excluded) |
| `@fawwazcode-git/personal-design-system/package.json` | `./package.json` | Package metadata |

**Choosing between `/css`, `/css/all`, and `/tokens`:**

- Use `@fawwazcode-git/personal-design-system/css` for web apps that only need the default theme (`light` / `corporateBlue` / `pureNeutral`).
- Use `@fawwazcode-git/personal-design-system/css/all` (or selective `/css/layers.css` + `/css/base.css` + `/css/modes/*.css` + `/css/brands/*.css` + `/css/components/*.css`) for web apps that switch mode, brand palette, or neutral profile.
- Use `@fawwazcode-git/personal-design-system/tokens` for DTCG token pipelines, tooling, or inspection. Unlike `build/themes/*.json` (per-theme resolved values), `/tokens` intentionally preserves all **`254` raw DTCG curly-brace aliases** (`"{primitive...}"`, `"{semantic...}"`) on semantic and component tokens without resolving them — do not pass raw alias strings directly to CSS inline styles in JS.

**Reading the theme index (`@fawwazcode-git/personal-design-system/css/manifest.json`):**

```js
// Inspect valid brand IDs, mode/component files, layer order, and schema versions locally
const manifest = require("@fawwazcode-git/personal-design-system/css/manifest.json");
const brandIds = manifest.files.brands.map((brand) => brand.id); // 20 valid data-pds-brand values
```

**Consuming the consolidated tokens JSON (`@fawwazcode-git/personal-design-system/tokens`):**

```js
// CommonJS
const tokens = require("@fawwazcode-git/personal-design-system/tokens");
const buttonRadius = tokens.component.button.base.radius.$value; // "{semantic.dimension.radius.medium}"
```

```js
// ESM (JSON import attributes — stable by default in Node.js 18.20.5+, 20.18.3+, 22.12.0+, 23.1.0+, 24+)
import tokens from "@fawwazcode-git/personal-design-system/tokens" with { type: "json" };
const errorText = tokens.semantic.color.text.error.$value; // "{primitive.color.red.scale800}"
```

`build/tokens/tokens.json` is built deterministically from the `11` authoritative modular source files (`tokens/{primitives,semantic,components}/*.json`) via `python3 scripts/build_tokens.py` (or `npm run build:tokens`). Unlike the modular source files under `tokens/`, `build/tokens/tokens.json` is a generated distribution bundle (gitignored, never edited manually) that preserves all `$value`, `$type`, `$description`, and `254` curly-brace token aliases unchanged without including the `120` theme configurations (`tokens/themes/`).

**Package contents & exclusions:** The published npm tarball contains **44 files** (`38` files under `build/css/`, `1` `build/tokens/tokens.json`, `1` `types/css-side-effect.d.mts` side-effect-only CSS declaration, plus `package.json`, `README.md`, `CHANGELOG.md`, and `LICENSE`). It explicitly excludes `scripts/`, `tokens/`, `build/themes/`, `build/reports/`, `docs/`, `examples/`, `foundations/`, and `.github/`. Extensionless CSS exports (`./css`, `./css/all`, `./css/components`) use `types/css-side-effect.d.mts`, while JSON exports (`./tokens`, `./css/manifest.json`) infer concrete types via TypeScript's `resolveJsonModule: true` without shipping separate `.d.ts` wrappers (see [docs/INTEGRATION-RECIPES.md §2](INTEGRATION-RECIPES.md#2-typescript)).

**Version compatibility:** Package version follows SemVer (`MAJOR.MINOR.PATCH`; initial release `0.1.0`, the `0.2.0` release adding the consolidated `./tokens` export, and `0.3.0` adding conditional TypeScript side-effect declarations for extensionless CSS exports), while `build/css/manifest.json` tracks `cssSchemaVersion: "1.0.0"` and `themeSchemaVersion: "1.0.0"`. Additive tokens, palettes, and components bump package `MINOR` without changing schema version `1.0.0`; breaking variable/attribute/layer/export changes require a schema and package breaking bump. A zero-bundler consumer example lives at [examples/html-smoke/index.html](../examples/html-smoke/index.html).

---

## 6. Running Strict Accessibility Audits

The accessibility auditor is [scripts/audit_theme_accessibility.py](../scripts/audit_theme_accessibility.py). All 120 themes must be built in `build/themes/` before running the audit.

Informational run (generates reports without failing exit code on contrast errors):

```bash
python3 scripts/audit_theme_accessibility.py
```

Strict gate (recommended for validation and CI — exits with status `1` if any required WCAG 2.2 contrast check fails):

```bash
python3 scripts/audit_theme_accessibility.py --strict
```

What it audits:

- Theme registry integrity (`120` expected combinations, no duplicates, valid references).
- WCAG 2.2 relative luminance contrast ratios across all `120` themes (`14,880` total pairs: `10,920` required pairs + `3,960` exempt/informational pairs):
  - Normal text (including `text.primary`, `text.secondary`, `text.tertiary`, `text.error`, action foregrounds, and status foregrounds): minimum **`4.5:1`** (WCAG 2.2 SC 1.4.3).
  - Non-text UI boundaries, status indicators, and focus indicators: minimum **`3.0:1`** (WCAG 2.2 SC 1.4.11).
- Writes detailed outputs to:
  - `build/reports/accessibility-audit.json`
  - `build/reports/accessibility-audit.md`

> **Scope Note:** Automated contrast auditing validates color contrast across all 120 themes, but does not replace manual UI accessibility testing (keyboard navigation, screen readers, reflow, and zoom) in consumer applications.

---

## 7. Theme Configuration

[tokens/themes/themes.json](../tokens/themes/themes.json) is the single source of truth for supported theme combinations and the default selection (`theme.registry.default`).

### 7.1 Modes (`2`)

- `light` — mapped in `tokens/themes/modes/light.json`
- `dark` — mapped in `tokens/themes/modes/dark.json`

> **Note:** Automatic `System` (`prefers-color-scheme`) switching is a runtime consumer concern (**Planned / Not Implemented** as a static build mode). Consumer applications switch between the resolved `light` and `dark` theme outputs at runtime.

### 7.2 Brand Palettes (`20` across `6` Categories)

Configured in `tokens/themes/configurations/brand-palettes.json` and registered in `tokens/themes/themes.json`:

| Category (`--category`) | Palette IDs (`--palette`) | Count |
|---|---|---:|
| `technologyCorporate` | `corporateBlue`, `cyberTech`, `modernSaas` | 3 |
| `natureSustainability` | `forestGreen`, `freshOrganic`, `earthyNatural` | 3 |
| `luxuryPremium` | `classicLuxury`, `modernLuxury`, `softLuxury` | 3 |
| `foodBeverage` | `coffeeWarm`, `freshNatural`, `modernPlayful`, `artisanRustic` | 4 |
| `creativeDigital` | `digitalViolet`, `vibrantCreative`, `modernGradient` | 3 |
| `minimalEditorial` | `pureMinimal`, `editorialClassic`, `warmMinimal`, `monochrome` | 4 |

### 7.3 Neutral Profiles (`3`)

Configured in `tokens/themes/configurations/neutral-profiles.json`:

- `pureNeutral`
- `coolNeutral`
- `warmNeutral`

### 7.4 Ownership Rules Summary

- **Semantic Foundation** (`tokens/semantic/*.json`) owns the stable semantic contract and default values.
- **Mode Configurations** (`tokens/themes/modes/*.json`) own mode-dependent semantic color mappings.
- **Brand Palettes** supply primitive brand color references only; they cannot directly override arbitrary semantic paths.
- **Neutral Profiles** supply primitive neutral color references only; they cannot directly override semantic paths.

For detailed token values and architecture rules, see [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) and [docs/TOKEN-REFERENCE.md](TOKEN-REFERENCE.md).

---

## 8. Reading & Consuming `build/themes/*.json`

Each generated theme file follows the naming pattern:

```text
build/themes/<mode>-<category>-<palette>-<neutral>.json
```

Top-level JSON schema:

`schemaVersion` is the version of this theme output contract (currently `"1.0.0"`). It is a top-level sibling of `theme`, not part of the DTCG token tree.

```json
{
  "schemaVersion": "1.0.0",
  "theme": {
    "mode": "light",
    "brandPalette": {
      "category": "technologyCorporate",
      "id": "corporateBlue",
      "primary": { "colorSpace": "srgb", "components": [0.078431, 0.168627, 0.290196], "hex": "#142B4A" },
      "secondary": { "colorSpace": "srgb", "components": [0.145098, 0.388235, 0.921569], "hex": "#2563EB" },
      "accent": { "colorSpace": "srgb", "components": [0.023529, 0.713725, 0.831373], "hex": "#06B6D4" }
    },
    "neutralProfile": "pureNeutral",
    "semantic": { "color": {}, "dimension": {}, "typography": {} },
    "component": { "button": {}, "checkbox": {}, "input": {}, "select": {}, "textarea": {} }
  }
}
```

### Important Consumption Detail: Token Leaf Structure

Every token leaf in a generated theme file keeps the DTCG token object structure, including after mode overrides and brand binding:

- All `118` tokens in `theme.semantic.*` and all `136` tokens in `theme.component.*` are token objects containing `"$value"` and `"$description"`. This includes mode-overridden and brand-bound color tokens such as `theme.semantic.color.text.primary` or `theme.semantic.color.surface.default`.
- Mode overrides and brand binding replace only `"$value"`; the `"$description"` is preserved. There are no bare color objects at semantic leaf positions.
- `"$type"` is not repeated on every leaf. In `theme.semantic.*` it is declared on ancestor groups (for example `theme.semantic.color.text.$type`); in `theme.component.*` it appears on some leaves and otherwise comes from the group. Resolve the effective `$type` from the leaf or its nearest ancestor group.
- `theme.brandPalette.primary|secondary|accent` are plain color value objects (`{ colorSpace, components, hex }`), not token objects.

Read resolved values from `"$value"`. The helper below also tolerates a bare value and is optional:

```js
function unwrapToken(node) {
  return node && typeof node === "object" && "$value" in node ? node.$value : node;
}

// Example: reading component and semantic values from a parsed build/themes/*.json
const buttonBgHex = unwrapToken(theme.component.button.variant.primary.default.background).hex;
const textareaPadV = unwrapToken(theme.component.textarea.base.padding.vertical); // { value: 12, unit: "px" }
const bodyTextHex = unwrapToken(theme.semantic.color.text.primary).hex;
```

### Resolved Value Shapes by Token Type

| Effective `$type` | Unwrapped Value Shape | Example |
|---|---|---|
| `color` | `{ colorSpace, components, hex }` | `{ "colorSpace": "srgb", "components": [0.090196, 0.090196, 0.090196], "hex": "#171717" }` |
| `dimension` | `{ value, unit }` | `{ "value": 12, "unit": "px" }` or `{ "value": 1, "unit": "rem" }` |
| `fontFamily` | `string[]` | `["Inter", "Arial", "sans-serif"]` |
| `fontWeight` | `number` | `400`, `500`, `600`, `700` |
| `number` | `number` | `1.5` |

---

## 9. Structure of `theme.semantic.*` and `theme.component.*`

### 9.1 `theme.semantic.*` (`118` tokens)

- `theme.semantic.color` (`70`): `text`, `surface`, `border`, `focus`, `action` (`primary`, `secondary`, `tertiary`, `destructive`), `success`, `error`, `warning`, `info`.
- `theme.semantic.dimension` (`26`): `spacing` (`inline`, `block`, `section`, `layout`), `radius`, `inset`, `borderWidth`, `focus` (`ringWidth`, `ringOffset`).
- `theme.semantic.typography` (`22`): `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`.

> **Usage Note:** For error messages rendered directly on neutral surfaces (`surface.canvas`, `surface.default`, `surface.subtle`, `surface.muted`), use `theme.semantic.color.text.error`. Reserve `theme.semantic.color.error.foreground` for text rendered on `theme.semantic.color.error.background`.

### 9.2 `theme.component.*` (`136` tokens across `5` components)

Prefer consuming `theme.component.<name>.*` for implemented components, and fall back to `theme.semantic.*` for layouts or custom components not yet represented in `tokens/components/`.

- **`theme.component.button`** (`41` tokens):
  - `base`: `radius`, `padding.{horizontal,vertical}`, `focusRingWidth`, `focusRingOffset`, `typography.*`, `state.focus.{ring,offset}`
  - `variant.{primary,secondary,tertiary}`: `borderWidth` (`primary` and `secondary` only; `tertiary` is borderless) + `default`, `hover`, `active`, `disabled`
- **`theme.component.checkbox`** (`20` tokens):
  - `base`: `radius` (`radius.small`, `4px`), `borderWidth`, `focusRingWidth`, `focusRingOffset`
  - `state`: `unchecked.{default.{background,border}, hover.border, disabled.{background,border}}`, `checked.{default.{background,border,checkmark}, hover.{background,border}, disabled.{background,border,checkmark}}`, shared additive `focus.{ring,offset}`
  - `validation`: `error.border`
- **`theme.component.input`** (`24` tokens):
  - `base`: `radius`, `borderWidth`, `padding.{horizontal,vertical}`, `focusRingWidth`, `focusRingOffset`, `typography.*`
  - `state`: `default.{background,text,placeholder,border}`, `hover.border`, `focus.{ring,offset}`, `disabled.{background,text,placeholder,border}`
  - `validation`: `error.border`, `success.border`
- **`theme.component.select`** (`27` tokens):
  - Same structure as `input`, plus `base.indicatorGap`, `state.default.indicator`, and `state.disabled.indicator` for the trailing dropdown chevron indicator.
- **`theme.component.textarea`** (`24` tokens):
  - Same structure as `input`, with comfortable vertical padding (`padding.vertical` mapped to `semantic.dimension.inset.comfortable`) for multiline ergonomics.

---

## 10. Component State Contract

Component tokens use **sparse overrides**: `default` defines the baseline properties, and interaction/validation states specify only the properties that change.

### Form Controls (`input`, `select`, `textarea`)

- **State precedence (highest to lowest):**
  `disabled > error > success > hover > default`
  - `disabled` overrides all interaction and validation states (including placeholder color and Select's trailing indicator, both mapped to `semantic.color.text.disabled`).
  - `error` takes precedence over `success` if both flags are present.
  - `hover`, `error`, and `success` override `border` only; they do not change `background` or `text`.
- **Additive focus ring:**
  - `state.focus.ring` and `state.focus.offset` (paired with `base.focusRingWidth` and `base.focusRingOffset`) are **additive** rather than replacing `border`.
  - The focus ring must remain visible when focused in `default`, `hover`, `error`, or `success` states, and is suppressed only when `disabled`.

### Button (`button`)

- **State precedence (highest to lowest):**
  `disabled > active > hover > default`
- **Additive focus ring:**
  - `base.state.focus.{ring,offset}` (with `base.focusRingWidth` and `base.focusRingOffset`) is additive across all variants and suppressed when `disabled`.

### Checkbox (`checkbox`)

- **State precedence (within active selection branch `unchecked` or `checked`, highest to lowest):**
  `disabled > error (border only) > hover > default`
  - `disabled` overrides all interaction and validation states (for both `unchecked` and `checked`, including `checked.disabled.checkmark`).
  - `validation.error.border` overrides `border` only; never modifies `background` or `checkmark`.
  - Checked checkboxes must always render `base.borderWidth` (`2px`) with `state.checked.*.border` to maintain visible boundaries across dark brand palettes.
- **Additive focus ring:**
  - `state.focus.{ring,offset}` (with `base.focusRingWidth` and `base.focusRingOffset`) is additive across `unchecked`, `checked`, `hover`, and `error`, and suppressed only when `disabled`.

---

## 11. Token vs. Consumer Runtime Responsibility Boundary

Design tokens in this repository are **declarative visual contracts**, not executable UI components.

| Responsibility | Design Tokens (This Repository) | Consumer Application / UI Runtime |
|---|---|---|
| Visual values (colors, spacing, radii, typography) | Defined, validated, and resolved across 120 themes | Reads resolved JSON and maps values to platform styles (CSS, React, Flutter, etc.) |
| State precedence (`disabled > error > success > hover > default`) | Documented contract; sparse token definitions | Evaluates live component state and applies the winning token values |
| Focus visibility & keyboard access | Provides focus ring/offset colors and dimensions | Manages focus order, `:focus-visible`, keyboard shortcuts (`Tab`, `Enter`, `Space`, `Escape`, arrow keys) |
| Component behavior | Out of scope | Handles button click/submit, Select dropdown open/close & option list, Textarea resize/rows/auto-grow/scrolling/character count |
| Accessibility semantics | Contrast verified across 120 themes | Provides semantic HTML, `<label>` association, ARIA attributes, error announcements, screen reader & reflow testing |
| Theme switching (`System` mode) | Generates static `light` and `dark` resolved JSON | Detects OS `prefers-color-scheme` and loads the matching theme file |

---

## 12. Troubleshooting

### 12.1 Consumer Troubleshooting (npm Package)

#### `ERR_PACKAGE_PATH_NOT_EXPORTED` when importing the package
- **Cause:** Importing the bare package name (`@fawwazcode-git/personal-design-system`) or an unexported internal path (such as `@fawwazcode-git/personal-design-system/build/tokens/tokens.json` or `/build/css/index.css`). The package intentionally omits a `"."` main entry and restricts access to its `12` explicit subpath exports.
- **Fix:** Use one of the `12` documented export subpaths in §5.6 (for example `@fawwazcode-git/personal-design-system/css/all`, `@fawwazcode-git/personal-design-system/css`, `@fawwazcode-git/personal-design-system/tokens`, or `@fawwazcode-git/personal-design-system/css/manifest.json`).

#### `data-pds-mode="dark"`, `data-pds-brand`, or `data-pds-neutral` has no visual effect (silent fallback)
- **Cause 1:** You imported `@fawwazcode-git/personal-design-system/css` (`build/css/index.css`), which contains **only** the default theme (`light` / `corporateBlue` / `pureNeutral`) and does not include `modes/*.css` or `brands/*.css`.
- **Cause 2:** A typo or wrong casing in an attribute value (values are case-sensitive `camelCase`, e.g., `modernSaas` not `modernSaaS`, `digitalViolet` not `digital-violet`), or the attributes are split across different parent/child elements instead of co-located on the same theme root.
- **Fix:** Import `@fawwazcode-git/personal-design-system/css/all` (or selectively import `layers.css`, `base.css`, and the specific `modes/*.css` / `brands/*.css` files), verify exact IDs in §7 or `@fawwazcode-git/personal-design-system/css/manifest.json`, and place all active `data-pds-*` attributes on the same element.

#### Unexpected CSS override order when using selective imports
- **Cause:** Importing `modes/*.css`, `brands/*.css`, `base.css`, or `components/*.css` before `layers.css`, allowing browser layer declaration order to depend on file load order.
- **Fix:** Always import `@fawwazcode-git/personal-design-system/css/layers.css` first.

#### `@fawwazcode-git/personal-design-system/tokens` returns `"{primitive...}"` or `"{semantic...}"` strings instead of HEX or pixel values
- **Cause:** By design, `/tokens` distributes the consolidated DTCG source contract with all `254` semantic and component token aliases preserved unresolved (and excludes the `120` theme configurations).
- **Fix:** For web styling, consume CSS Custom Properties via `/css` or `/css/all` (`var(--pds-semantic-*)`, `var(--pds-component-*)`). If you need resolved per-theme JSON values, download `pds-themes-json-v*.tar.gz` from GitHub Releases or run `scripts/build_theme.py` in the repository.

#### ESM `import ... from "@fawwazcode-git/personal-design-system/tokens"` fails with a JSON import attribute syntax or module error
- **Cause:** Static ESM JSON imports require `with { type: "json" }` (stable by default in Node.js `v18.20.5+`, `v20.18.3+`, `v22.12.0+`, `v23.1.0+`, and `24+`).
- **Fix:** Include `with { type: "json" }` on supported Node.js versions, or load the file via CommonJS `require("@fawwazcode-git/personal-design-system/tokens")` / `fs.readFileSync(require.resolve(...))`.

#### TypeScript module resolution errors on CSS or JSON imports
- **Cause:** Extensionless CSS exports (`./css`, `./css/all`, `./css/components`) use the package's bundled `types/css-side-effect.d.mts` declaration (side-effect-only; default or named JS imports are intentionally rejected with `TS1192`/`TS2305`/`TS1286`), `.css`-suffixed subpaths require bundler CSS types (such as `"types": ["vite/client"]`), and JSON exports (`./tokens`, `./css/manifest.json`) require `"resolveJsonModule": true`.
- **Fix:** Configure `tsconfig.json` and side-effect CSS imports according to [docs/INTEGRATION-RECIPES.md §2 (TypeScript)](INTEGRATION-RECIPES.md#2-typescript).

---

### 12.2 Maintainer Troubleshooting (Repository CLI)

#### `audit_theme_accessibility.py` fails with missing theme files
- **Cause:** `build/themes/` is empty or stale (for example, right after cloning, since `build/` is gitignored).
- **Fix:** Run `python3 scripts/build_theme.py --all` before running `python3 scripts/audit_theme_accessibility.py --strict`.

#### `THEME BUILD FAILED: Unsupported mode / Unknown category / Unknown palette / Unknown neutral profile`
- **Cause:** One of `--mode`, `--category`, `--palette`, or `--neutral` does not match an identifier in [tokens/themes/themes.json](../tokens/themes/themes.json) (all identifiers are case-sensitive `camelCase`).
- **Fix:** Check Section 7 above or inspect `tokens/themes/themes.json` for exact spelling (e.g., `modernSaas`, not `modernSaaS`; `technologyCorporate`, not `technology-corporate`).

#### `validate_components.py` fails with `VAL-004` or `VAL-007`
- **Cause:** A component token uses a raw literal value (e.g., `"#FFFFFF"` or `"8px"`), a `{primitive.*}` reference, a `{component.*}` reference, or a missing `{semantic.*}` path.
- **Fix:** Replace the `$value` with an existing `{semantic.*}` reference whose effective `$type` matches the component token's `$type` (`VAL-011`).

#### `validate_primitives.py` or `validate_components.py` fails with `VAL-009` (duplicate key) or `VAL-006` (naming)
- **Cause:** A JSON object contains duplicate property names or a non-`camelCase` key (such as `snake_case`, `kebab-case`, or forbidden characters `$`, `{`, `}`, `.`).
- **Fix:** Remove the duplicate key or rename the token/group key to strict `camelCase`.

#### `validate_primitives.py` fails with `VAL-007` on a color token
- **Cause:** The `components` sRGB float array `[r, g, b]` does not match the `hex` value (or `colorSpace` is not `"srgb"`).
- **Fix:** Ensure `components` contains normalized sRGB values in `[0, 1]` corresponding to the 6-digit `#RRGGBB` hex string.

#### `build_theme.py` fails with `Invalid --output-dir`
- **Cause:** The `--output-dir` path is an ancestor of the repository root (`..`, `../..`, `~`), is inside the repository outside `build/`, targets `build/` itself with `--all`, resolves (through a symlink, including a symlinked `build/`) into any of those prohibited paths, is empty or contains a null byte, is the filesystem root, or exists (or has an ancestor) that is not a directory.
- **Fix:** Use the default `build/themes/`, a subdirectory under `build/` (for example `build/custom`), or a non-ancestor directory outside the repository. See §5.4.

#### `build_theme.py` fails with an ownership or semantic contract error
- **Cause:** A brand palette or neutral profile attempts to reference outside `primitive.color.brandPalettes.*` / `primitive.color.neutralProfiles.*`, or a mode file overrides an invalid semantic path or incompatible type.
- **Fix:** Keep brand/neutral configurations strictly mapped to their respective primitive namespaces, and ensure mode overrides only target existing semantic paths with matching `$type`.

#### `audit_theme_accessibility.py --strict` exits with status `1`
- **Cause:** One or more required foreground/background pairs fell below WCAG 2.2 AA thresholds (`4.5:1` for normal text, `3.0:1` for UI borders/indicators/focus rings).
- **Fix:** Inspect `build/reports/accessibility-audit.md` or `build/reports/accessibility-audit.json` to locate the failing theme combination and token pair, adjust the underlying semantic or mode mapping, rebuild with `python3 scripts/build_theme.py --all`, and re-run `--strict`.
