# Personal Design System

A modular, platform-agnostic JSON design token system for human developers and AI agents, built on the DTCG Design Tokens Format Module 2025.10 baseline.

## Overview & Purpose

Personal Design System provides a machine-readable, accessibility-validated token foundation designed to keep visual decisions consistent across projects without locking every project into a single look.

Core principles:

- **Design Identity:** Modern Minimalist — clarity and structure before decoration.
- **Design Approach:** Adaptive — composable themes without breaking core rules.
- **Color Approach:** Balanced — neutral foundation, selectable brand identity, independent semantic status colors.
- **Layered Token Architecture:** `Primitive → Semantic → Component`, with themes providing composable semantic mappings.
- **Accessibility by Design:** WCAG 2.2 Level AA contrast targets (`4.5:1` normal text, `3:1` UI components and focus indicators) validated across all supported theme combinations.

## Current Implementation & Token Inventory

The repository currently implements **414 source tokens** across three token layers, a deterministic **consolidated Design Tokens JSON** bundle (`build/tokens/tokens.json`), a **120-combination** deterministic JSON theme builder, a contrast-preserving **CSS Custom Properties** distribution pipeline (`38` generated files under `build/css/`), and an automated WCAG 2.2 contrast auditor:

| Layer | Files | Token Count |
|---|---|---:|
| **Primitive** | `tokens/primitives/{color,spacing,typography}.json` (`116` color, `21` spacing/radius, `23` typography) | **160** |
| **Semantic** | `tokens/semantic/{color,dimension,typography}.json` (`70` color, `26` dimension, `22` typography) | **118** |
| **Component** | `tokens/components/{button,checkbox,input,select,textarea}.json` (`5` components) | **136** |
| **Total Source Tokens** | **11 modular token source files** | **414** |

### Implemented Component Token Sets

Component token files define declarative visual contracts referencing `{semantic.*}` tokens only. They are **not** ready-made UI framework components (such as React, Vue, or CSS libraries).

| Component | Namespace | Source File | Tokens | Scope (v1) |
|---|---|---|---:|---|
| **Button v1** | `component.button` | [tokens/components/button.json](tokens/components/button.json) | 41 | `base` + `primary`, `secondary`, `tertiary` variants (`default`, `hover`, `active`, `disabled`, additive `focus`) |
| **Checkbox v1** | `component.checkbox` | [tokens/components/checkbox.json](tokens/components/checkbox.json) | 20 | Single binary checkbox control (`base`, `state.{unchecked,checked,focus}`, `validation.error`) |
| **Input v1** | `component.input` | [tokens/components/input.json](tokens/components/input.json) | 24 | Single-line text input (`base`, `state`, `validation`) |
| **Select v1** | `component.select` | [tokens/components/select.json](tokens/components/select.json) | 27 | Trigger-focused single-selection control with trailing indicator (`base`, `state`, `validation`) |
| **Textarea v1** | `component.textarea` | [tokens/components/textarea.json](tokens/components/textarea.json) | 24 | Multiline text input (`base`, `state`, `validation`) |

### Theme System

Theme composition combines three independent dimensions defined in [tokens/themes/themes.json](tokens/themes/themes.json):

- **2 Modes:** `light`, `dark`
- **20 Brand Palettes** across **6 categories** (`technologyCorporate`, `natureSustainability`, `luxuryPremium`, `foodBeverage`, `creativeDigital`, `minimalEditorial`)
- **3 Neutral Profiles:** `pureNeutral`, `coolNeutral`, `warmNeutral`
- **Total:** `2 × 20 × 3 = 120` supported theme combinations
- **Default Configuration (`theme.registry.default`):** `light` / `technologyCorporate.corporateBlue` / `pureNeutral`

## Repository Structure

```text
personal-design-system/
├── .github/workflows/                         # CI verification and tag-triggered release workflows
├── LICENSE                                    # MIT License (Copyright 2026 Muhammad Ghani Al Fawwazi)
├── package.json                               # Public npm package manifest (@fawwazcode-git/personal-design-system)
├── README.md                                  # Project entry point
├── CHANGELOG.md                               # Version history
├── docs/
│   ├── USAGE-AND-THEME-GUIDE.md               # Operational CLI, theme, and consumption guide
│   ├── AI-AGENT-USAGE.md                      # Operational guide and rules for AI coding agents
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
│   └── audit_theme_accessibility.py
├── tokens/                                    # Authoritative modular DTCG JSON sources
│   ├── TOKEN-ARCHITECTURE-SPECIFICATION.md    # Authoritative token architecture specification
│   ├── primitives/                            # color.json, spacing.json, typography.json
│   ├── semantic/                              # color.json, dimension.json, typography.json
│   ├── components/                            # button.json, checkbox.json, input.json, select.json, textarea.json
│   └── themes/                                # themes.json, modes/, configurations/
└── build/                                     # Generated outputs (gitignored): tokens/tokens.json, themes/*.json, css/*, reports/*
```

## npm Installation & CSS Consumption (Consumers)

Web consumers do **not** need Python to consume prebuilt CSS Custom Properties from npm (`@fawwazcode-git/personal-design-system`, zero runtime dependencies):

```bash
npm install @fawwazcode-git/personal-design-system
```

Import the default theme (`light` / `corporateBlue` / `pureNeutral` + all `5` components) or all `120` themes:

```css
/* Default theme + all 5 components */
@import "@fawwazcode-git/personal-design-system/css";

/* Or all 120 theme combinations */
@import "@fawwazcode-git/personal-design-system/css/all";
```

For selective loading, **always import `layers.css` first**:

```css
@import "@fawwazcode-git/personal-design-system/css/layers.css";
@import "@fawwazcode-git/personal-design-system/css/base.css";
@import "@fawwazcode-git/personal-design-system/css/modes/dark-warmNeutral.css";
@import "@fawwazcode-git/personal-design-system/css/brands/digitalViolet.css";
@import "@fawwazcode-git/personal-design-system/css/components/button.css";
```

Select themes by co-locating `data-pds-mode`, `data-pds-brand`, and `data-pds-neutral` on `<html>`, `<body>`, or a nested container (omitted attributes fall back to `light` / `corporateBlue` / `pureNeutral`):

```html
<html data-pds-mode="dark" data-pds-brand="digitalViolet" data-pds-neutral="coolNeutral">
  <body>
    <button class="btn-primary">Save changes</button>
  </body>
</html>
```

Consume public `--pds-semantic-*` and `--pds-component-*` custom properties in your stylesheet:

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

The npm tarball contains **43 files**: `build/css/` (`38` CSS + `manifest.json` files), `build/tokens/tokens.json` (`1` consolidated DTCG JSON bundle), `package.json`, `README.md`, `CHANGELOG.md`, and `LICENSE` — excluding `scripts/`, `tokens/`, `build/themes/`, and `build/reports/`. See [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md) §5.5–§5.6 for scoping details and version compatibility.

### Consolidated Design Tokens JSON

After installing `@fawwazcode-git/personal-design-system` via `npm install` above, JavaScript and Node.js consumers can access the consolidated DTCG Design Tokens JSON bundle through the `@fawwazcode-git/personal-design-system/tokens` package export (mapped to `build/tokens/tokens.json`):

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

Key characteristics of the consolidated JSON bundle:

- **Root Structure:** Contains three top-level groups matching the layered architecture — `primitive`, `semantic`, and `component`.
- **Token Coverage:** Consolidates all **414** modular source tokens (`160` primitive, `118` semantic, `136` component) across the 11 authoritative source files.
- **Preserved Aliases & DTCG Metadata:** All `254` DTCG curly-brace token aliases (`118` semantic + `136` component), along with `$value`, `$type`, and `$description` metadata, are preserved unchanged without resolution.
- **Theme Boundary:** The `120` theme configurations are **not** included in the consolidated JSON bundle; theme distributions remain separate (layered CSS in `build/css/` via the CSS exports above, and per-theme resolved JSON in `build/themes/` via `scripts/build_theme.py`).

### Package Exports

All `12` subpaths declared in [package.json](package.json) `"exports"`:

| Export Subpath | Target | Purpose |
|---|---|---|
| `./css` | `./build/css/index.css` | Default theme (`light` / `corporateBlue` / `pureNeutral`) + all `5` components |
| `./css/all` | `./build/css/all-themes.css` | All `120` theme combinations (`layers` + `base` + `6` modes + `20` brands + `5` components) |
| `./css/layers.css` | `./build/css/layers.css` | Mandatory first import for selective loading (`@layer` priority order) |
| `./css/base.css` | `./build/css/base.css` | Default `118` semantic tokens on `:root` and `[data-pds-*]` theme roots |
| `./css/primitives.css` | `./build/css/primitives.css` | Opt-in internal primitive variables (`--pds-internal-primitive-*`) |
| `./css/manifest.json` | `./build/css/manifest.json` | Machine-readable CSS distribution metadata and schema versions |
| `./css/modes/*.css` | `./build/css/modes/*.css` | `6` mode × neutral profile stylesheets |
| `./css/brands/*.css` | `./build/css/brands/*.css` | `20` brand palette stylesheets (including 3-way contrast rules) |
| `./css/components` | `./build/css/components/index.css` | All `5` component alias stylesheets |
| `./css/components/*.css` | `./build/css/components/*.css` | Individual component stylesheets (`button`, `checkbox`, `input`, `select`, `textarea`) |
| `./tokens` | `./build/tokens/tokens.json` | Consolidated DTCG Design Tokens JSON (`414` tokens, `254` aliases preserved) |
| `./package.json` | `./package.json` | Package metadata |

### Compatibility

- **Browsers (CSS Cascade Layers `@layer`):** Chrome `99+`, Firefox `97+`, Safari `15.4+`, Edge `99+` (Baseline Widely Available per MDN Web Docs).
- **Node.js (Consolidated JSON `/tokens`):** ESM JSON import attributes (`with { type: "json" }`) are stable by default in Node.js `v18.20.5+`, `v20.18.3+`, `v22.12.0+`, `v23.1.0+`, and `24+` (experimental support began in `v18.20.0`, `v20.10.0`, and `v21.0.0`). CommonJS `require()` works in Node.js versions supporting `package.json` `"exports"`.
- **Python:** Python `3.10+` (standard library only) is required **only for repository maintainers** running validation and build scripts, **not** for npm package consumers.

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
python3 scripts/build_css.py
python3 scripts/validate_css.py
```

To build only the default theme (`light-technologyCorporate-corporateBlue-pureNeutral.json`):

```bash
python3 scripts/build_theme.py
```

For full CLI options, theme selection, output JSON consumption, component state contracts, and troubleshooting, see [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md).

## Primary Documentation

- **Operational & Theme Guide:** [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md)
- **AI Agent Usage Guide:** [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md)
- **Token Architecture Specification:** [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md)
- **Token Reference:** [docs/TOKEN-REFERENCE.md](docs/TOKEN-REFERENCE.md)
- **Master Specification:** [docs/MASTER-SPECIFICATION.md](docs/MASTER-SPECIFICATION.md)
- **Decision Register:** [docs/DECISION-REGISTER.md](docs/DECISION-REGISTER.md)
- **Changelog:** [CHANGELOG.md](CHANGELOG.md)
- **Foundations:** [foundations/](foundations/)

## Project Status & MVP Boundaries

**Status:** Active MVP development — Primitive, Semantic, Consolidated Design Tokens JSON (`build/tokens/tokens.json`), Theme composition (120 combinations), layered CSS Custom Properties distribution (`build/css/`), automated WCAG 2.2 AA contrast auditing, and five Component token sets (`button`, `checkbox`, `input`, `select`, `textarea`) are implemented and validated.

### Planned / Not Implemented

The following capabilities are **not** yet implemented in this repository:

- Additional platform token transformers (`TypeScript`, `Dart`) — **Planned / Not Implemented** (layered CSS Custom Properties are implemented in `scripts/build_css.py` → `build/css/`).
- DTCG Resolver Module 2025.10 standard resolver document and JSON Pointer (`$ref`) resolution — **Planned / Not Implemented** (current builder resolves curly-brace `{...}` references using `tokens/themes/themes.json`).
- Ready-made UI framework components (HTML/CSS/React/Flutter runtime widgets) — **Planned / Not Implemented**.
- Additional component token sets beyond Button, Checkbox, Input, Select, and Textarea — **Planned / Not Implemented**.
- Shadow, elevation, opacity, overlay, blur, motion, layout, and breakpoint JSON token packages — **Planned / Not Implemented**.
- Dedicated AI skill package (`SKILL.md`) — **Planned / Not Implemented** (interim operational rules live in [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md)).

## License

Licensed under the [MIT License](LICENSE) — Copyright (c) 2026 Muhammad Ghani Al Fawwazi.

## Documentation Language

Repository documentation is written in English.
