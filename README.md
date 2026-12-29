# Personal Design System

A modular, platform-agnostic design token system for human developers and AI agents, built on the DTCG Design Tokens Format Module 2025.10 baseline.

> **Pure Design Tokens, Not a UI Component Library:** `@fawwazcode-git/personal-design-system` distributes prebuilt **CSS Custom Properties** (`--pds-semantic-*`, `--pds-component-*`) and a **consolidated DTCG Design Tokens JSON** bundle (`414` tokens). It does **not** ship ready-made HTML/React/Vue components or prebuilt CSS utility classes.

---

## Quick Start (npm Consumers)

Web and Node.js consumers do **not** need Python. The public npm package (`@fawwazcode-git/personal-design-system`, MIT License) has **zero runtime dependencies**:

```bash
npm install @fawwazcode-git/personal-design-system
```

### Which Export Should I Use?

Choose the subpath export that matches your use case (importing the bare package name `@fawwazcode-git/personal-design-system` is intentionally disallowed and throws `ERR_PACKAGE_PATH_NOT_EXPORTED`):

| Export Subpath | What It Contains | Best For |
|---|---|---|
| `@fawwazcode-git/personal-design-system/css` | Default theme (`light` / `corporateBlue` / `pureNeutral`) + all `5` component alias sheets | Fast start when you only need the single default theme |
| `@fawwazcode-git/personal-design-system/css/all` | All `120` theme combinations (`2` modes × `3` neutral profiles × `20` brand palettes) + all `5` components | Multi-theme web apps using `data-pds-mode`, `data-pds-brand`, or `data-pds-neutral` |
| `@fawwazcode-git/personal-design-system/tokens` | Consolidated DTCG JSON (`414` tokens) with **`254` raw curly-brace aliases preserved** (`{...}`), no theme configs | DTCG tooling, token pipelines, and design-token inspection *(not pre-resolved HEX strings for direct JS inline styles)* |

> **Need pre-resolved per-theme JSON values (e.g., `"#171717"` instead of `"{primitive...}"`)?** Download the `pds-themes-json-v*.tar.gz` archive attached to [GitHub Releases](https://github.com/fawwazcode-git/personal-design-system/releases), or generate `build/themes/*.json` locally from the repository with `scripts/build_theme.py`.

### 1. Import CSS

```css
/* All 120 theme combinations (recommended if you switch mode, brand, or neutral profile) */
@import "@fawwazcode-git/personal-design-system/css/all";

/* Or default theme only (light / corporateBlue / pureNeutral + all 5 components) */
/* @import "@fawwazcode-git/personal-design-system/css"; */
```

> **Important — Silent Fallback on `/css`:** `@fawwazcode-git/personal-design-system/css` (`build/css/index.css`) bundles **only** the default theme (`layers.css`, `base.css`, and `components/index.css`). Setting `data-pds-mode="dark"`, `data-pds-brand="..."`, or `data-pds-neutral="..."` while importing `/css` will **silently fall back** to `light` / `corporateBlue` / `pureNeutral` with no console or CSS error. Use `/css/all` or selective imports below whenever switching themes.

For selective loading, **always import `layers.css` first** so cascade layer priority (`pds.primitives`, `pds.base`, `pds.mode`, `pds.brand`, `pds.components`) stays deterministic:

```css
@import "@fawwazcode-git/personal-design-system/css/layers.css";
@import "@fawwazcode-git/personal-design-system/css/base.css";
@import "@fawwazcode-git/personal-design-system/css/modes/dark-coolNeutral.css";
@import "@fawwazcode-git/personal-design-system/css/brands/digitalViolet.css";
@import "@fawwazcode-git/personal-design-system/css/components/button.css";
```

**Bundler vs. No-Bundler Guidance:**

- **With a CSS bundler:** `@import "@fawwazcode-git/personal-design-system/css/all"` resolves and inlines its internal relative `@import` chain during bundling.
- **Without a bundler (plain HTML/CSS):** `build/css/all-themes.css` chains `35` CSS files via relative `@import` (`29` in `all-themes.css` + `5` in `components/index.css`). In plain HTML without a bundler, prefer selective `<link rel="stylesheet">` tags (`layers.css`, `base.css`, only the `modes/*.css` and `brands/*.css` you use, and the required `components/*.css`) to avoid a large `@import` request waterfall.

### 2. Apply Theme Attributes & Use CSS Variables

Co-locate `data-pds-mode`, `data-pds-brand`, and `data-pds-neutral` on the **same theme root element** (`<html>`, `<body>`, or a self-contained nested container). Omitted attributes safely fall back to `light` / `corporateBlue` / `pureNeutral`:

```html
<html data-pds-mode="dark" data-pds-brand="digitalViolet" data-pds-neutral="coolNeutral">
  <body>
    <button class="btn-primary">Save changes</button>
  </body>
</html>
```

Consume public `--pds-semantic-*` and `--pds-component-*` custom properties in your stylesheet (for the complete catalog of all `254` public CSS variables — `118` semantic and `136` component — see [docs/CSS-VARIABLE-REFERENCE.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/CSS-VARIABLE-REFERENCE.md)):

```css
body {
  background: var(--pds-semantic-color-surface-canvas);
  color: var(--pds-semantic-color-text-primary);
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

.btn-primary:focus-visible {
  outline: var(--pds-component-button-base-focus-ring-width) solid
    var(--pds-component-button-base-state-focus-ring);
  outline-offset: var(--pds-component-button-base-focus-ring-offset);
}
```

---

## Theme Configuration (`120` Combinations)

Theme composition combines three independent dimensions (`2 × 20 × 3 = 120` WCAG 2.2 AA contrast-audited combinations). All attribute values are **case-sensitive `camelCase`** — mistyped values (such as `digital-violet` or `modernSaaS`) silently fall back to the default theme (`light` / `corporateBlue` / `pureNeutral`):

- **`data-pds-mode` (`2`):** `light` *(default)*, `dark`
- **`data-pds-neutral` (`3`):** `pureNeutral` *(default)*, `coolNeutral`, `warmNeutral`
- **`data-pds-brand` (`20` across `6` categories):**

| Category | Valid `data-pds-brand` IDs (`camelCase`) | Count |
|---|---|---:|
| `technologyCorporate` | `corporateBlue` *(default)*, `cyberTech`, `modernSaas` | 3 |
| `natureSustainability` | `forestGreen`, `freshOrganic`, `earthyNatural` | 3 |
| `luxuryPremium` | `classicLuxury`, `modernLuxury`, `softLuxury` | 3 |
| `foodBeverage` | `coffeeWarm`, `freshNatural`, `modernPlayful`, `artisanRustic` | 4 |
| `creativeDigital` | `digitalViolet`, `vibrantCreative`, `modernGradient` | 3 |
| `minimalEditorial` | `pureMinimal`, `editorialClassic`, `warmMinimal`, `monochrome` | 4 |

### Discovering Themes Locally via `manifest.json`

The package ships a machine-readable index at `@fawwazcode-git/personal-design-system/css/manifest.json` listing schema versions, layer order, HTML attribute names, default theme, and all `6` mode files, `20` brand palette IDs/files, and `5` component files:

```js
// CommonJS (or ESM with `with { type: "json" }`)
const manifest = require("@fawwazcode-git/personal-design-system/css/manifest.json");

console.log(manifest.defaultTheme);                            // { mode: "light", brandPalette: { ... }, neutralProfile: "pureNeutral" }
console.log(manifest.files.brands.map((brand) => brand.id));   // All 20 valid data-pds-brand IDs
```

---

## Consolidated Design Tokens JSON (`/tokens`)

JavaScript and Node.js consumers can access the consolidated DTCG Design Tokens JSON bundle via `@fawwazcode-git/personal-design-system/tokens` (mapped to `build/tokens/tokens.json`):

```js
// ESM (JSON import attributes)
import tokens from "@fawwazcode-git/personal-design-system/tokens" with { type: "json" };

console.log(tokens.primitive.color.blue.scale600.$value.hex); // "#2563EB"
console.log(tokens.semantic.color.text.primary.$value);       // "{primitive.color.neutralProfiles.pureNeutral.neutral900}"
console.log(tokens.component.button.base.radius.$value);      // "{semantic.dimension.radius.medium}"
```

```js
// CommonJS direct import
const tokens = require("@fawwazcode-git/personal-design-system/tokens");

// Or reading and parsing explicitly via require.resolve()
const fs = require("node:fs");
const tokensPath = require.resolve("@fawwazcode-git/personal-design-system/tokens");
const parsedTokens = JSON.parse(fs.readFileSync(tokensPath, "utf8"));
```

Key characteristics of `/tokens`:

- **Root Structure:** Three top-level groups matching the layered architecture — `primitive`, `semantic`, and `component`.
- **Token Coverage:** Consolidates all **414** modular source tokens (`160` primitive, `118` semantic, `136` component) across the `11` authoritative source files.
- **Raw DTCG Aliases Preserved (Not Resolved):** Primitive leaves hold raw DTCG values (such as `{ colorSpace, components, hex }` or `{ value, unit }`), while all **`254`** semantic (`118`) and component (`136`) `$value` fields preserve curly-brace token aliases (`"{primitive...}"`, `"{semantic...}"`) unchanged along with `$type` and `$description` metadata. Do not pass semantic or component `$value` strings from `/tokens` directly to CSS inline styles without resolving them first — use the `/css` exports for direct web styling.
- **Theme Boundary:** The `120` theme configurations are **not** included in `/tokens`; theme distributions remain separate (layered CSS in `build/css/` via the CSS exports above, and per-theme resolved JSON in `build/themes/` via `scripts/build_theme.py` or GitHub Releases).

---

## Package Exports & Tarball Contents

All `12` subpaths declared in [package.json](package.json) `"exports"`:

| Export Subpath | Target | Purpose |
|---|---|---|
| `./css` | `./build/css/index.css` | Default theme (`light` / `corporateBlue` / `pureNeutral`) + all `5` components |
| `./css/all` | `./build/css/all-themes.css` | All `120` theme combinations (`layers` + `base` + `6` modes + `20` brands + `5` components) |
| `./css/layers.css` | `./build/css/layers.css` | Mandatory first import for selective loading (`@layer` priority order) |
| `./css/base.css` | `./build/css/base.css` | Default `118` semantic tokens on `:root` and `[data-pds-*]` theme roots |
| `./css/primitives.css` | `./build/css/primitives.css` | Opt-in internal primitive variables (`--pds-internal-primitive-*`) |
| `./css/manifest.json` | `./build/css/manifest.json` | Machine-readable CSS distribution metadata, schema versions, and theme file index |
| `./css/modes/*.css` | `./build/css/modes/*.css` | `6` mode × neutral profile stylesheets |
| `./css/brands/*.css` | `./build/css/brands/*.css` | `20` brand palette stylesheets (including 3-way contrast rules) |
| `./css/components` | `./build/css/components/index.css` | All `5` component alias stylesheets |
| `./css/components/*.css` | `./build/css/components/*.css` | Individual component stylesheets (`button`, `checkbox`, `input`, `select`, `textarea`) |
| `./tokens` | `./build/tokens/tokens.json` | Consolidated DTCG Design Tokens JSON (`414` tokens, `254` raw aliases preserved) |
| `./package.json` | `./package.json` | Package metadata |

The published npm tarball contains **44 files**: `build/css/` (`38` CSS + `manifest.json` files), `build/tokens/tokens.json` (`1` consolidated DTCG JSON bundle), `types/css-side-effect.d.mts` (`1` side-effect-only CSS module declaration), `package.json`, `README.md`, `CHANGELOG.md`, and `LICENSE` — excluding `scripts/`, `tokens/`, `docs/`, `examples/`, `foundations/`, `build/themes/`, and `build/reports/`.

### Common Consumer Issues

- **`ERR_PACKAGE_PATH_NOT_EXPORTED`:** This package intentionally defines **no default `"."` export** and blocks unexported internal paths such as `/build/tokens/tokens.json`. Always import one of the `12` subpaths in the table above (for example `@fawwazcode-git/personal-design-system/css/all` or `@fawwazcode-git/personal-design-system/tokens`).
- **Theme attributes (`dark` / brand / neutral) have no effect:** Confirm you imported `/css/all` (or the matching `modes/*.css` and `brands/*.css`), not the default-only `/css` entry point; verify exact case-sensitive `camelCase` spelling against the table above or `manifest.json`; and ensure `data-pds-mode`, `data-pds-brand`, and `data-pds-neutral` are co-located on the same element.
- **Unexpected CSS specificity overrides with selective imports:** Always import `@fawwazcode-git/personal-design-system/css/layers.css` first.
- **Raw `"{...}"` strings from `/tokens`:** Expected behavior — `/tokens` preserves raw DTCG aliases. Use `/css` or `/css/all` for web styling.

For additional troubleshooting and scoping rules, see [docs/USAGE-AND-THEME-GUIDE.md §12.1 (Consumer Troubleshooting)](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/USAGE-AND-THEME-GUIDE.md#121-consumer-troubleshooting-npm-package). For tested consumer setups with Vite 8, TypeScript, Tailwind CSS v4, and Vanilla JavaScript, see [docs/INTEGRATION-RECIPES.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/INTEGRATION-RECIPES.md).

---

## Compatibility

- **Browsers (CSS Cascade Layers `@layer`):** Chrome `99+`, Firefox `97+`, Safari `15.4+`, Edge `99+` (Baseline Widely Available per MDN Web Docs).
- **Node.js (Consolidated JSON `/tokens` & `manifest.json`):** ESM JSON import attributes (`with { type: "json" }`) are stable by default in Node.js `v18.20.5+`, `v20.18.3+`, `v22.12.0+`, `v23.1.0+`, and `24+` (experimental support began in `v18.20.0`, `v20.10.0`, and `v21.0.0`). CommonJS `require()` works in Node.js versions supporting `package.json` `"exports"`.
- **TypeScript:** Ships a side-effect-only module declaration (`types/css-side-effect.d.mts`) mapped to the extensionless CSS exports (`./css`, `./css/all`, `./css/components`) for strict `noUncheckedSideEffectImports` compatibility (verified with TypeScript `7.1.2`); JSON exports (`./tokens`, `./css/manifest.json`) infer concrete types with `"resolveJsonModule": true`. See [docs/INTEGRATION-RECIPES.md §2 (TypeScript)](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/INTEGRATION-RECIPES.md#2-typescript).
- **Python:** Python `3.10+` (standard library only) is required **only for repository maintainers** running validation and build scripts, **not** for npm package consumers.

---

## Overview, Token Inventory & Architecture

Personal Design System provides a machine-readable, accessibility-validated token foundation designed to keep visual decisions consistent across projects without locking every project into a single look.

Core principles:

- **Design Identity:** Modern Minimalist — clarity and structure before decoration.
- **Design Approach:** Adaptive — composable themes without breaking core rules.
- **Color Approach:** Balanced — neutral foundation, selectable brand identity, independent semantic status colors.
- **Layered Token Architecture:** `Primitive → Semantic → Component`, with themes providing composable semantic mappings.
- **Accessibility by Design:** WCAG 2.2 Level AA contrast targets (`4.5:1` normal text, `3:1` UI components and focus indicators) validated across all `120` supported theme combinations.

### Source Token Inventory (`414` Tokens)

| Layer | Files | Token Count |
|---|---|---:|
| **Primitive** | `tokens/primitives/{color,spacing,typography}.json` (`116` color, `21` spacing/radius, `23` typography) | **160** |
| **Semantic** | `tokens/semantic/{color,dimension,typography}.json` (`70` color, `26` dimension, `22` typography) | **118** |
| **Component** | `tokens/components/{button,checkbox,input,select,textarea}.json` (`5` components) | **136** |
| **Total Source Tokens** | **11 modular token source files** | **414** |

### Implemented Component Token Sets

Component token files define declarative visual contracts referencing `{semantic.*}` tokens only.

| Component | Namespace | Source File | Tokens | Scope (v1) |
|---|---|---|---:|---|
| **Button v1** | `component.button` | [tokens/components/button.json](https://github.com/fawwazcode-git/personal-design-system/blob/main/tokens/components/button.json) | 41 | `base` + `primary`, `secondary`, `tertiary` variants (`default`, `hover`, `active`, `disabled`, additive `focus`) |
| **Checkbox v1** | `component.checkbox` | [tokens/components/checkbox.json](https://github.com/fawwazcode-git/personal-design-system/blob/main/tokens/components/checkbox.json) | 20 | Single binary checkbox control (`base`, `state.{unchecked,checked,focus}`, `validation.error`) |
| **Input v1** | `component.input` | [tokens/components/input.json](https://github.com/fawwazcode-git/personal-design-system/blob/main/tokens/components/input.json) | 24 | Single-line text input (`base`, `state`, `validation`) |
| **Select v1** | `component.select` | [tokens/components/select.json](https://github.com/fawwazcode-git/personal-design-system/blob/main/tokens/components/select.json) | 27 | Trigger-focused single-selection control with trailing indicator (`base`, `state`, `validation`) |
| **Textarea v1** | `component.textarea` | [tokens/components/textarea.json](https://github.com/fawwazcode-git/personal-design-system/blob/main/tokens/components/textarea.json) | 24 | Multiline text input (`base`, `state`, `validation`) |

---

## Maintainer Quick Start

Requires **Python 3.10+** (standard library only; no external package installation is required). Run all commands from the repository root:

```bash
# 1. Validate Primitive tokens (160 tokens)
python3 scripts/validate_primitives.py

# 2. Validate Component tokens (136 tokens across 5 components)
python3 scripts/validate_components.py

# 3. Build consolidated DTCG Design Tokens JSON into build/tokens/tokens.json (414 tokens)
#    (Optional when running `npm run build` or `npm run validate`, which already invoke `build:tokens`)
python3 scripts/build_tokens.py

# 4. Build all 120 resolved theme JSON files into build/themes/
python3 scripts/build_theme.py --all

# 5. Run strict WCAG 2.2 AA contrast audit across all 120 themes
python3 scripts/audit_theme_accessibility.py --strict

# 6. Build & validate layered CSS Custom Properties into build/css/ (38 files, all 120 themes)
python3 scripts/build_css.py            # or: npm run build:css
python3 scripts/validate_css.py

# 7. Verify generated public CSS Variable Reference (254 public vars; requires build/css/ from step 6)
python3 scripts/build_css_reference.py --check   # or: npm run validate:css-reference (regenerate: npm run build:css-reference)
```

To build only the default theme (`light-technologyCorporate-corporateBlue-pureNeutral.json`):

```bash
python3 scripts/build_theme.py
```

### Repository Structure

```text
personal-design-system/
├── .github/workflows/                         # CI verification and tag-triggered release workflows
├── LICENSE                                    # MIT License (Copyright 2026 Muhammad Ghani Al Fawwazi)
├── package.json                               # Public npm package manifest (@fawwazcode-git/personal-design-system)
├── README.md                                  # Project entry point
├── CHANGELOG.md                               # Version history
├── docs/
│   ├── USAGE-AND-THEME-GUIDE.md               # Operational CLI, theme, and consumption guide
│   ├── INTEGRATION-RECIPES.md                 # Verified Vite 8, TypeScript, Tailwind v4 & Vanilla JS recipes
│   ├── AI-AGENT-USAGE.md                      # Operational guide and rules for AI coding agents
│   ├── CSS-VARIABLE-REFERENCE.md              # Generated reference for all 254 public CSS variables
│   ├── TOKEN-REFERENCE.md                     # Human-readable token reference
│   ├── MASTER-SPECIFICATION.md                # Conceptual system specification
│   └── DECISION-REGISTER.md                   # Design decision register
├── examples/
│   └── html-smoke/index.html                  # Zero-bundler plain-HTML CSS smoke test
├── foundations/                               # Core conceptual design foundation documents
│   ├── accessibility/ACCESSIBILITY-FOUNDATION.md
│   ├── color/COLOR-FOUNDATION.md
│   ├── layout-grid/LAYOUT-GRID-FOUNDATION.md
│   ├── responsive/RESPONSIVE-FOUNDATION.md
│   ├── spacing/SPACING-FOUNDATION.md
│   ├── typography/TYPOGRAPHY-FOUNDATION.md
│   └── visual-effects/VISUAL-EFFECTS-FOUNDATION.md
├── scripts/                                   # Python 3 standard-library validation, build, and audit CLI
│   ├── validate_primitives.py
│   ├── validate_components.py
│   ├── build_tokens.py
│   ├── build_theme.py
│   ├── build_css.py
│   ├── validate_css.py
│   ├── build_css_reference.py
│   └── audit_theme_accessibility.py
├── tokens/                                    # Authoritative modular DTCG JSON sources
│   ├── TOKEN-ARCHITECTURE-SPECIFICATION.md    # Authoritative token architecture specification
│   ├── primitives/                            # color.json, spacing.json, typography.json
│   ├── semantic/                              # color.json, dimension.json, typography.json
│   ├── components/                            # button.json, checkbox.json, input.json, select.json, textarea.json
│   └── themes/                                # themes.json, modes/, configurations/
├── types/
│   └── css-side-effect.d.mts                  # Side-effect-only declaration for extensionless CSS exports
└── build/                                     # Generated outputs (gitignored): tokens/tokens.json, themes/*.json, css/*, reports/*
```

---

## Primary Documentation

- **Operational & Theme Guide:** [docs/USAGE-AND-THEME-GUIDE.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/USAGE-AND-THEME-GUIDE.md)
- **Ecosystem Integration Recipes (Vite 8, TypeScript, Tailwind v4, Vanilla JS):** [docs/INTEGRATION-RECIPES.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/INTEGRATION-RECIPES.md)
- **CSS Variable Reference (`254` Public Variables):** [docs/CSS-VARIABLE-REFERENCE.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/CSS-VARIABLE-REFERENCE.md)
- **AI Agent Usage Guide:** [docs/AI-AGENT-USAGE.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/AI-AGENT-USAGE.md)
- **Token Architecture Specification:** [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md)
- **Token Reference:** [docs/TOKEN-REFERENCE.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/TOKEN-REFERENCE.md)
- **Master Specification:** [docs/MASTER-SPECIFICATION.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/MASTER-SPECIFICATION.md)
- **Decision Register:** [docs/DECISION-REGISTER.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/DECISION-REGISTER.md)
- **Theme Registry Source:** [tokens/themes/themes.json](https://github.com/fawwazcode-git/personal-design-system/blob/main/tokens/themes/themes.json)
- **Plain-HTML Smoke Example:** [examples/html-smoke/index.html](https://github.com/fawwazcode-git/personal-design-system/blob/main/examples/html-smoke/index.html)
- **Changelog:** [CHANGELOG.md](CHANGELOG.md)
- **Foundations:** [foundations/](https://github.com/fawwazcode-git/personal-design-system/tree/main/foundations)

## Project Status & MVP Boundaries

**Status:** Active MVP development — Primitive, Semantic, Consolidated Design Tokens JSON (`build/tokens/tokens.json`), Theme composition (`120` combinations), layered CSS Custom Properties distribution (`build/css/`), automated WCAG 2.2 AA contrast auditing, and five Component token sets (`button`, `checkbox`, `input`, `select`, `textarea`) are implemented and validated.

### Planned / Not Implemented

The following capabilities are **not** yet implemented in this repository:

- Additional platform token transformers (`TypeScript`, `Dart`) — **Planned / Not Implemented** (layered CSS Custom Properties are implemented in `scripts/build_css.py` → `build/css/`).
- DTCG Resolver Module 2025.10 standard resolver document and JSON Pointer (`$ref`) resolution — **Planned / Not Implemented** (current builder resolves curly-brace `{...}` references using `tokens/themes/themes.json`).
- Ready-made UI framework components (HTML/CSS/React/Flutter runtime widgets) — **Planned / Not Implemented**.
- Additional component token sets beyond Button, Checkbox, Input, Select, and Textarea — **Planned / Not Implemented**.
- Shadow, elevation, opacity, overlay, blur, motion, layout, and breakpoint JSON token packages — **Planned / Not Implemented**.
- Dedicated AI skill package (`SKILL.md`) — **Planned / Not Implemented** (interim operational rules live in [docs/AI-AGENT-USAGE.md](https://github.com/fawwazcode-git/personal-design-system/blob/main/docs/AI-AGENT-USAGE.md)).

## License

Licensed under the [MIT License](LICENSE) — Copyright (c) 2026 Muhammad Ghani Al Fawwazi.

## Documentation Language

Repository documentation is written in English.
