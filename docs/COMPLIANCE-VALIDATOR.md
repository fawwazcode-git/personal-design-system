# PDS Compliance Validator Guide
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Operational Validator Guide |
| Version | 0.3.0 |
| Status | Implemented (M8.1 — Static Contract Validator) |
| Last Updated | 2027-01-02 |
| Script | [scripts/validate_pds_compliance.py](../scripts/validate_pds_compliance.py) |
| Test Suite | [validation/compliance/test_validate_pds_compliance.py](../validation/compliance/test_validate_pds_compliance.py) |
| Related Documents | [AGENTS.md](../AGENTS.md), [AI-AGENT-USAGE.md](AI-AGENT-USAGE.md), [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md), [USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md) |

---

## 1. Purpose & Verification Boundary

[scripts/validate_pds_compliance.py](../scripts/validate_pds_compliance.py) is a deterministic, zero-dependency (Python `3.10+` standard library only) static compliance validator that checks whether an application or AI coding agent consumes `@fawwazcode-git/personal-design-system` (`v0.3.0`) according to its published contracts.

> **Verification Boundary:** This validator performs **static PDS token, CSS variable, theme attribute, and import contract checks only**. Passing compliance validation does **not** verify rendered browser layout, visual hierarchy, keyboard navigation, `200%` zoom / `320px` reflow, ARIA runtime behavior, or screen-reader announcements, and does **not** establish full WCAG 2.2 AA conformance.

---

## 2. Repository Mode vs. Consumer Mode

The validator supports two explicit execution contexts via `--mode {auto,repo,consumer}` (`auto` is default):

| Mode | When Selected (`auto`) | Contract Source of Truth | Default Scanned Scope |
|---|---|---|---|
| **Repository Mode (`repo`)** | Target is the PDS repository root (`tokens/themes/themes.json` + `package.json` matching `@fawwazcode-git/personal-design-system`) | Authoritative modular `tokens/` JSON (`414` tokens → `254` public CSS vars, `160` internal primitives, `120` themes, `5` component namespaces) and `package.json` (`12` exports) via existing repo helpers (`build_css.py`, `build_theme.py`, `validate_components.py`) | Consumer-facing repository examples (e.g., `examples/html-smoke/index.html`); skips internal repo directories (`tokens/`, `scripts/`, `docs/`, `skills/`, `.agents/`, `build/`, `validation/`, etc.) |
| **Consumer Mode (`consumer`)** | Any external application directory or file | Installed npm package at `<target>/node_modules/@fawwazcode-git/personal-design-system/` (`build/css/manifest.json`, `build/css/base.css`, `build/css/components/*.css`, `build/css/primitives.css`, `package.json`) — never assumes `tokens/`, `scripts/`, `docs/`, or `build/themes/` exist in `node_modules/`. Falls back to local PDS repo contract with an `INFO` (`PDS-ENV-001`) notice if `node_modules/` is absent. | Application source files (`.css`, `.scss`, `.sass`, `.less`, `.html`, `.htm`, `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.mts`, `.cts`, `.tsx`, `.vue`, `.svelte`, `.astro`); skips `node_modules/`, `dist/`, `build/`, `vendor/`, minified assets (`*.min.css`, `*.min.js`), and auto-generated PDS CSS files. |

---

## 3. CLI Usage

Run from the PDS repository root (or invoke `scripts/validate_pds_compliance.py` directly against any external project):

```bash
# Repository mode (default target = repository root)
npm run validate:compliance
python3 scripts/validate_pds_compliance.py

# Consumer project mode (external app directory)
python3 scripts/validate_pds_compliance.py --target /path/to/consumer-app

# Strict mode (fail on WARNING findings in addition to ERRORs)
python3 scripts/validate_pds_compliance.py --target /path/to/consumer-app --strict

# Machine-readable JSON output
python3 scripts/validate_pds_compliance.py --target /path/to/consumer-app --format json

# Explicit installed package override and additional ignored directories
python3 scripts/validate_pds_compliance.py \
  --target /path/to/consumer-app \
  --pds-package /path/to/consumer-app/node_modules/@fawwazcode-git/personal-design-system \
  --ignore-dir storybook-static

# Run validator unit & consumer fixture tests
npm run test:compliance
```

---

## 4. Supported Validation Rules

| Rule ID | Rule Group | Severity | What It Checks |
|---|---|---|---|
| `PDS-VAR-001` | **Rule A — Unknown PDS CSS Variables** | `ERROR` | Detects any `var(--pds-*)` reference or `--pds-*:` declaration not present in the `254` authoritative public PDS variables (excluding unrelated custom vars such as `--app-*` or `--tw-*`). Suggests closest valid PDS variable. |
| `PDS-VAR-002` | **Rule A — PDS Variable Redeclaration** | `WARNING` | Flags consumer stylesheets directly redeclaring `--pds-semantic-*` or `--pds-component-*` instead of selecting themes via `data-pds-*` attributes. |
| `PDS-PRIM-001` | **Rule B — Internal Primitive Usage** | `ERROR` | Detects direct usage of `--pds-internal-primitive-*` in application styles (not theme-aware; breaks mode/brand/neutral switching). Skips PDS's own generated `build/css/primitives.css`. |
| `PDS-COLOR-001` | **Rule C — Hardcoded Colors (Conservative)** | `WARNING` | Flags hardcoded CSS color literals (`#hex`, `rgb()`, `rgba()`, `hsl()`, `hsla()`, `oklch()`, `oklab()`, `lch()`, `lab()`, and CSS named colors) in color-bearing declarations and suggests an actionable `--pds-semantic-*` replacement. Excludes `transparent`, `currentColor`, CSS keywords (`inherit`/`initial`/`unset`/`none`), `url(...)` image assets, gradients, `box-shadow`/`drop-shadow`, non-`--pds-*` custom properties (e.g., `--brand-logo-gold`), generated/vendor/minified files, and explicit inline `/* pds-ignore-color: <reason> */` (or `/* pds-ignore */`) exceptions. |
| `PDS-THEME-001` | **Rule D — Invalid Theme IDs** | `ERROR` | Validates `data-pds-mode`, `data-pds-brand`, `data-pds-neutral` (HTML attributes, `dataset.pds*`, and `setAttribute()`) against exact case-sensitive `camelCase` registry values (`2` modes, `20` brands, `3` neutrals). Suggests closest valid ID (e.g., `modernSaaS` → `modernSaas`). |
| `PDS-THEME-002` | **Rule D — Unknown Theme Attribute** | `ERROR` | Flags unknown `data-pds-*` attributes (e.g., `data-pds-theme`, `data-pds-palette`). |
| `PDS-THEME-003` | **Rule D — Split Root Theme Attributes** | `WARNING` | Flags `<html>` and `<body>` splitting complementary `data-pds-*` attributes across separate elements instead of co-locating them on one theme root. |
| `PDS-IMPORT-001` | **Rule E — Invalid Package/CSS Import** | `ERROR` | Flags bare package imports (`@fawwazcode-git/personal-design-system`) or unexported/invalid CSS subpaths while allowing valid bundler suffixes (such as `?inline`, `?url`, `~`). |
| `PDS-IMPORT-002` | **Rule E — Missing `layers.css` First** | `ERROR` | Flags selective PDS CSS imports (`base.css`, `modes/*.css`, `brands/*.css`, `components/*.css`) that omit `layers.css` or place it after another PDS stylesheet. |
| `PDS-IMPORT-003` | **Rule E — Silent `/css` Theme Fallback** | `WARNING` | Flags projects importing default-only `/css` (`index.css`) while using non-default `data-pds-mode`, `data-pds-brand`, or `data-pds-neutral` attributes without `/css/all` or matching selective sheets. |
| `PDS-IMPORT-004` | **Rule E — Internal `primitives.css` Import** | `WARNING` | Flags application imports of opt-in `@fawwazcode-git/personal-design-system/css/primitives.css`. |
| `PDS-IMPORT-005` | **Rule E — Zero-Bundler `all-themes.css` Link** | `INFO` | Notes plain HTML `<link>` loading `all-themes.css` (chains `35` relative `@import` files without a bundler). |
| `PDS-COMP-001` | **Rule F — Nonexistent Component Namespace** | `ERROR` | Flags `--pds-component-<name>-*` referencing a component not in PDS v0.3.0 (`button`, `checkbox`, `input`, `select`, `textarea`), reminding consumers to compose custom UI from `--pds-semantic-*`. |
| `PDS-COMP-002` | **Rule F — Unknown Component Token** | `ERROR` | Flags unknown `--pds-component-<name>-*` tokens inside a valid component namespace (e.g., `--pds-component-button-variant-ghost-background`) and suggests closest real tokens. |
| `PDS-ENV-001` | **Environment Notice** | `INFO` | Emitted in consumer mode when `node_modules/@fawwazcode-git/personal-design-system` is absent and the validator falls back to the local PDS repo contract. |

---

## 5. Severity Model & Deterministic Exit Codes

| Severity | Meaning | Default Mode Exit Code | `--strict` Mode Exit Code |
|---|---|---:|---:|
| `ERROR` | Clear PDS contract violation (invented `--pds-*`, primitive leak, invalid theme ID, bad import, missing `layers.css`, invalid component token) | `1` (`FAIL`) | `1` (`FAIL`) |
| `WARNING` | Likely violation or reviewable issue (hardcoded color, silent `/css` fallback, split `<html>`/`<body>` attributes, `primitives.css` import, `--pds-*` redeclaration) | `0` (`PASS`) | `1` (`FAIL`) |
| `INFO` | Informational guidance (zero-bundler `all-themes.css` waterfall, contract fallback notice) | `0` (`PASS`) | `0` (`PASS`) |
| *(Runtime / CLI error)* | Invalid arguments, nonexistent `--target`, or unreadable contract | `2` | `2` |

---

## 6. Machine-Readable JSON Output

Running with `--format json` prints deterministic, sorted JSON (`schemaVersion: "1.0.0"`):

```json
{
  "schemaVersion": "1.0.0",
  "mode": "consumer",
  "strict": false,
  "target": "/path/to/consumer-app",
  "contractSource": "installed npm package (/path/to/consumer-app/node_modules/@fawwazcode-git/personal-design-system)",
  "contractStats": {
    "publicCssVariables": 254,
    "semanticVariables": 118,
    "componentVariables": 136,
    "internalPrimitiveVariables": 160,
    "componentNamespaces": ["button", "checkbox", "input", "select", "textarea"],
    "themeCombinations": 120,
    "packageExports": 12
  },
  "summary": {
    "filesScanned": 3,
    "filesSkipped": 5,
    "totalFindings": 0,
    "status": "PASS",
    "exitCode": 0
  },
  "countsBySeverity": { "ERROR": 0, "WARNING": 0, "INFO": 0 },
  "countsByRule": {},
  "findings": [],
  "skippedFiles": [],
  "verificationBoundary": "Static PDS contract validation only. Does not verify rendered browser layout, keyboard navigation, 200% zoom / 320px reflow, ARIA runtime behavior, or screen-reader output."
}
```

---

## 7. Known Limitations

- **Static lexical analysis, not a full CSS/JS AST evaluator:** Dynamic runtime string concatenation (e.g., `` `--pds-component-${kind}-bg` `` or computed `dataset.pdsBrand = getBrand()`) is not evaluated statically.
- **Tailwind arbitrary utility classes:** Arbitrary Tailwind classes such as `text-[#171717]` or `bg-[#ffffff]` inside HTML/JSX `class` attributes are not currently parsed by Rule C (which inspects CSS declarations and `<style>` blocks).
- **No runtime browser or accessibility testing:** Does not compute browser cascade resolution, runtime contrast, keyboard focus order, reflow, or screen-reader semantics, and does not establish full manual WCAG 2.2 AA certification.
- **Empirical negative-control testing not yet established:** M8.2 ([docs/M8.2-EMPIRICAL-VALIDATION-REPORT.md](M8.2-EMPIRICAL-VALIDATION-REPORT.md)) validated the tool as a positive control on a real consumer application (`0` findings); negative-control empirical testing on intentionally flawed real-world consumer projects (beyond M8.1's synthetic unit fixtures) remains outstanding.
- **Repository-only tooling (`DEC-101`):** `scripts/validate_pds_compliance.py` is kept outside the `44`-file npm tarball and adds zero runtime dependencies to `@fawwazcode-git/personal-design-system`.
