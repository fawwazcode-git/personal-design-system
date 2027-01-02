# AI Agent Usage Guide
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Operational AI Agent Guide |
| Version | 0.3.0 |
| Status | Active v0.3.0 AI Agent Guide (M6–M8 Complete) |
| Last Updated | 2027-01-02 |
| Audience | AI Coding Agents (External Consumers & Repository Maintainers) and Human Reviewers |
| Related Documents | [AGENTS.md](../AGENTS.md), [README.md](../README.md), [USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md), [INTEGRATION-RECIPES.md](INTEGRATION-RECIPES.md), [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md), [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md), [COMPLIANCE-VALIDATOR.md](COMPLIANCE-VALIDATOR.md), [M8.2-EMPIRICAL-VALIDATION-REPORT.md](M8.2-EMPIRICAL-VALIDATION-REPORT.md), [DECISION-REGISTER.md](DECISION-REGISTER.md), [TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) |

---

## 1. Purpose, Core Principles & Role Selector

This guide defines exact operational rules for AI coding agents working with `@fawwazcode-git/personal-design-system` (`v0.3.0`). Always verify capabilities against actual package exports, CSS files, or repository sources; never assume undocumented features exist.

### Core Design & Architecture Principles

- **Modern Minimalist direction:** Prioritize clarity, hierarchy, and functional structure before decoration.
- **Adaptive layouts:** Adapt density, columns, and spacing to content and viewport needs while preserving shared foundations.
- **Balanced color architecture:** Build surfaces, text, and boundaries on the selected neutral profile; use brand colors selectively for identity and primary actions; keep semantic status colors independent of brand choice.
- **Accessibility by design:** Treat WCAG 2.2 Level AA (`4.5:1` normal text, `3:1` large text, UI boundaries, and focus indicators) as a hard constraint in both `light` and `dark` modes.
- **Layered token architecture (`Primitive → Semantic → Component`):** Themes compose alternative semantic mappings without breaking semantic contracts.
- **Pure design tokens, not a UI component library:** PDS distributes `414` DTCG tokens (`160` primitive, `118` semantic, `136` component), `254` public CSS Custom Properties (`--pds-semantic-*`, `--pds-component-*`), and `120` WCAG-audited theme combinations. It does **not** ship React, Vue, HTML, Flutter, or CSS utility components.

> **Implementation Boundary (`v0.3.0` / `DEC-096`, `DEC-101` — AI Agent Integration M6–M8 COMPLETE):**
> - **Implemented & Validated:** Layered CSS Custom Properties (`build/css/`, `38` files, `254` public variables, `120` themes), consolidated DTCG JSON bundle (`build/tokens/tokens.json`, `414` tokens with `254` raw curly-brace aliases preserved), per-theme resolved JSON (`build/themes/*.json` via repository CLI or GitHub Releases), TypeScript side-effect CSS module declaration (`types/css-side-effect.d.mts`), generated public CSS variable reference ([docs/CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md)), verified ecosystem recipes ([docs/INTEGRATION-RECIPES.md](INTEGRATION-RECIPES.md)), and **repository-only** AI Agent Integration deliverables (**M6** [AGENTS.md](../AGENTS.md) & upgraded guide — PASS; **M7** [skills/personal-design-system/SKILL.md](../skills/personal-design-system/SKILL.md) via [.agents/skills.json](../.agents/skills.json) — PASS; **M8.1** [scripts/validate_pds_compliance.py](../scripts/validate_pds_compliance.py) & [docs/COMPLIANCE-VALIDATOR.md](COMPLIANCE-VALIDATOR.md) — PASS; **M8.2** empirical consumer vibe-coding validation in [docs/M8.2-EMPIRICAL-VALIDATION-REPORT.md](M8.2-EMPIRICAL-VALIDATION-REPORT.md) — PASS). None of the M6–M8 repository-only AI files are bundled in the `44`-file `v0.3.0` npm tarball.
> - **Planned / Not Implemented & Outstanding Verification Boundaries:** DTCG Resolver Module 2025.10 standard resolver documents, JSON Pointer (`$ref`) resolution, additional platform transformers (`TypeScript`, `Dart`), shadow/elevation/opacity/blur/motion/layout/breakpoint JSON tokens, UI framework component libraries, full manual WCAG 2.2 AA certification, assistive technology testing (screen readers, `200%` text-only zoom, forced-colors mode), and negative-control empirical consumer testing of the compliance validator.

### Choose Your Role First

AI agents interact with PDS in **two distinct contexts**. Follow the section that matches your workspace:

| Role | Where You Are Running | Files Available Locally | Follow |
|---|---|---|---|
| **External Consumer / Vibe-Coding Agent** | An application project that installed `@fawwazcode-git/personal-design-system` from npm | Only the `44`-file npm package in `node_modules/@fawwazcode-git/personal-design-system/` (`build/css/*`, `build/tokens/tokens.json`, `types/css-side-effect.d.mts`, `package.json`, `README.md`, `CHANGELOG.md`, `LICENSE`). **`tokens/`, `scripts/`, `docs/`, and `build/themes/` are NOT present.** | **[Part A](#part-a--external-consumer--vibe-coding-agent)** |
| **Repository Maintainer Agent** | Inside the `personal-design-system` Git repository | Full source tree: `tokens/`, `scripts/` (`9` Python stdlib CLI scripts), `docs/`, `foundations/`, `types/`, `examples/`, `skills/`, `.agents/`, `validation/`, `.github/`, and gitignored `build/`. | **[Part B](#part-b--repository-maintainer-agent)** |

---

# Part A — External Consumer / Vibe-Coding Agent

Use this workflow when generating or styling web applications that consume `@fawwazcode-git/personal-design-system` from npm. **Never assume `tokens/`, `scripts/`, or `build/themes/` exist in a consumer project**, and never ask a web consumer to install Python.

## A.1 Install & Choose the Right Package Export

Install the zero-dependency npm package:

```bash
npm install @fawwazcode-git/personal-design-system
```

Importing the bare package name (`@fawwazcode-git/personal-design-system`) or unexported internal paths (such as `/build/css/index.css` or `/build/tokens/tokens.json`) is intentionally disallowed and throws `ERR_PACKAGE_PATH_NOT_EXPORTED`. Use only the `12` declared subpath exports:

| Export Subpath | Contains | When to Use |
|---|---|---|
| `@fawwazcode-git/personal-design-system/css` | Default theme (`light` / `corporateBlue` / `pureNeutral`) + all `5` components | Single-theme apps that never switch mode, brand, or neutral profile |
| `@fawwazcode-git/personal-design-system/css/all` | All `120` theme combinations (`layers` + `base` + `6` modes + `20` brands + `5` components) | Multi-theme web apps using a CSS bundler (e.g., Vite) with `data-pds-*` switching |
| `@fawwazcode-git/personal-design-system/css/layers.css` | `@layer` priority declaration | **Mandatory first import** when using selective CSS subpaths |
| `@fawwazcode-git/personal-design-system/css/base.css` | Default `118` semantic variables + `color-scheme: light` | Selective loading baseline |
| `@fawwazcode-git/personal-design-system/css/modes/*.css` | `6` mode × neutral files (`{light,dark}-{pureNeutral,coolNeutral,warmNeutral}.css`) | Selective loading of needed mode/neutral pairs |
| `@fawwazcode-git/personal-design-system/css/brands/*.css` | `20` brand palette files (`<brandId>.css`, including 3-way WCAG contrast rules) | Selective loading of needed brand palettes |
| `@fawwazcode-git/personal-design-system/css/components` | All `5` component alias sheets | Selective loading with all components |
| `@fawwazcode-git/personal-design-system/css/components/*.css` | Individual component alias sheets (`button`, `checkbox`, `input`, `select`, `textarea`) | Selective loading of specific component contracts |
| `@fawwazcode-git/personal-design-system/css/primitives.css` | `160` opt-in `--pds-internal-primitive-*` vars | Internal tooling only — **never consume in consumer UI styles** |
| `@fawwazcode-git/personal-design-system/css/manifest.json` | Machine-readable schema, layer order, attributes, default theme, and file/brand index | Programmatic or agent discovery of valid themes and files |
| `@fawwazcode-git/personal-design-system/tokens` | Consolidated DTCG JSON (`414` tokens, **`254` raw `{...}` aliases preserved**) | DTCG tooling/inspection only — **not** resolved HEX/px strings for direct JS inline styles |
| `@fawwazcode-git/personal-design-system/package.json` | Package metadata | Tooling inspection |

### Critical CSS Import Rules

1. **Avoid silent fallback on `/css`:** `@fawwazcode-git/personal-design-system/css` bundles only the default theme (`light` / `corporateBlue` / `pureNeutral`). Setting `data-pds-mode="dark"`, `data-pds-brand`, or `data-pds-neutral` while importing `/css` silently falls back to defaults with no error. Use `/css/all` (bundled) or selective imports whenever switching themes.
2. **Preserve cascade layer order (`layers.css` first):** PDS defines five ordered CSS Cascade Layers:
   ```css
   @layer pds.primitives, pds.base, pds.mode, pds.brand, pds.components;
   ```
   When importing individual files selectively, **always import `layers.css` first**:
   ```css
   @import "@fawwazcode-git/personal-design-system/css/layers.css";
   @import "@fawwazcode-git/personal-design-system/css/base.css";
   @import "@fawwazcode-git/personal-design-system/css/modes/dark-coolNeutral.css";
   @import "@fawwazcode-git/personal-design-system/css/brands/digitalViolet.css";
   @import "@fawwazcode-git/personal-design-system/css/components/button.css";
   ```
3. **Bundler vs. zero-bundler HTML:** With a bundler (such as Vite 8), `@import "@fawwazcode-git/personal-design-system/css/all";` inlines its internal `@import` chain at build time. In plain HTML without a bundler, `all-themes.css` chains `35` relative `@import` files (`29` + `5` in `components/index.css`); prefer selective `<link rel="stylesheet">` tags starting with `layers.css` and `base.css`.
4. **TypeScript compatibility (`v0.3.0`):** Extensionless CSS exports (`./css`, `./css/all`, `./css/components`) ship `types/css-side-effect.d.mts` (`export {};`) for side-effect imports under `noUncheckedSideEffectImports: true` (default/named JS imports from CSS are rejected). `.css`-suffixed subpaths require bundler types (e.g., `"types": ["vite/client"]`). JSON exports (`./tokens`, `./css/manifest.json`) infer concrete types with `"resolveJsonModule": true` (and ESM requires `with { type: "json" }` in Node.js). See [docs/INTEGRATION-RECIPES.md §2](INTEGRATION-RECIPES.md#2-typescript).

## A.2 Theme Configuration & Reading `manifest.json`

Theme composition combines three independent, **case-sensitive `camelCase`** HTML attributes **co-located on the same theme root element** (`<html>`, `<body>`, or a self-contained nested container):

```html
<html lang="en" data-pds-mode="dark" data-pds-brand="digitalViolet" data-pds-neutral="coolNeutral">
```

- **`data-pds-mode` (`2`):** `light` *(default)*, `dark`
- **`data-pds-neutral` (`3`):** `pureNeutral` *(default)*, `coolNeutral`, `warmNeutral`
- **`data-pds-brand` (`20` across `6` categories):**
  - `technologyCorporate`: `corporateBlue` *(default)*, `cyberTech`, `modernSaas`
  - `natureSustainability`: `forestGreen`, `freshOrganic`, `earthyNatural`
  - `luxuryPremium`: `classicLuxury`, `modernLuxury`, `softLuxury`
  - `foodBeverage`: `coffeeWarm`, `freshNatural`, `modernPlayful`, `artisanRustic`
  - `creativeDigital`: `digitalViolet`, `vibrantCreative`, `modernGradient`
  - `minimalEditorial`: `pureMinimal`, `editorialClassic`, `warmMinimal`, `monochrome`

Omitted attributes safely fall back to `light` / `corporateBlue` / `pureNeutral` (even on nested containers inside a dark parent). Mistyped casing (e.g., `modernSaaS` or `digital-violet`) or split attributes across parent/child elements silently fall back to defaults.

**Discover valid theme IDs and files directly from the installed package via `manifest.json`:**

```js
// ESM (Node.js / Vite):
import manifest from "@fawwazcode-git/personal-design-system/css/manifest.json" with { type: "json" };

// Inspect exact supported brand IDs, mode files, component files, layers, and defaultTheme
const validBrands = manifest.files.brands.map((b) => b.id);
```

In a consumer repo without network access, inspect `node_modules/@fawwazcode-git/personal-design-system/build/css/manifest.json` directly before setting any `data-pds-*` attribute.

> **Need pre-resolved per-theme JSON values (e.g., `#171717`) for non-CSS platforms?** Download `pds-themes-json-v*.tar.gz` from GitHub Releases rather than reading raw `{...}` aliases from `/tokens`. OS `prefers-color-scheme` (`System` mode) detection is a consumer runtime responsibility.

## A.3 Discovering & Using Public CSS Variables (`254` Total)

Never guess or invent `--pds-*` variable names. Verify every variable against the authoritative source available in your environment:

- **External npm consumers (local installed package):** Inspect the installed CSS files under `node_modules/@fawwazcode-git/personal-design-system/build/css/` — specifically `base.css` (all `118` `--pds-semantic-*` variables) and `components/*.css` (all `136` `--pds-component-*` variables), excluding `primitives.css`. Do **not** assume `docs/CSS-VARIABLE-REFERENCE.md` exists inside the installed npm package (`docs/` is excluded from the `44`-file npm tarball).
- **Repository maintainers (or online GitHub reference):** Use [docs/CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md) (the generated `254`-variable catalog in the repository) alongside generated `build/css/` files.

### Consumer Variable Selection Rules

1. **Never use `--pds-internal-primitive-*` (`primitives.css`) in UI styles.** Primitives are not theme-aware.
2. **Use `--pds-component-<name>-*` for the `5` implemented component contracts:** `button`, `checkbox`, `input`, `select`, `textarea`. Never cross-mix namespaces (e.g., do not style an `<input>` with `--pds-component-button-*`).
3. **Use `--pds-semantic-*` for all other UI elements** (pages, cards, modals, badges, alerts, navbars, sidebars, tables, typography, spacing, borders, radii):
   - Surfaces & text: `--pds-semantic-color-surface-{canvas,default,subtle,muted,inverse}`, `--pds-semantic-color-text-{primary,secondary,tertiary,inverse,disabled,error}`.
   - **Error text rule:** Use `--pds-semantic-color-text-error` for error text on neutral surfaces (`canvas`, `default`, `subtle`, `muted`). Reserve `--pds-semantic-color-error-foreground` for text rendered on `--pds-semantic-color-error-background`.
   - Borders & focus: `--pds-semantic-color-border-{default,subtle,strong,disabled}`, `--pds-semantic-color-focus-{ring,offset}`, `--pds-semantic-dimension-border-width-{none,default}`, `--pds-semantic-dimension-focus-{ring-width,ring-offset}`.
   - Spacing & radii: `--pds-semantic-dimension-spacing-{inline,block,section,layout}-*`, `--pds-semantic-dimension-inset-{compact,default,comfortable,spacious}`, `--pds-semantic-dimension-radius-{none,subtle,small,medium,large,extra-large,full}`.
   - Typography: `--pds-semantic-typography-{font-family,font-size,font-weight,line-height,letter-spacing}-*`.
4. **Never invent token or component names:** Paths like `--pds-semantic-color-text-link`, `--pds-semantic-color-border-error`, `--pds-component-card-*`, `--pds-component-modal-*`, or `--pds-component-badge-*` do **not** exist.
5. **Avoid arbitrary hardcoded values when a PDS variable exists:** Do not hardcode `#171717`, `#ffffff`, `8px`, `12px`, or `1.5` where semantic tokens apply. When a requirement falls outside implemented JSON tokens (breakpoints, container max-widths, box-shadows, opacity, blur, transitions), keep values minimal, follow Modern Minimalist restraint, and document the rationale.

## A.4 Component Token Contracts (`5` Implemented Components)

Only five component namespaces exist (`136` variables total):

| Component | CSS Prefix | Vars | Implemented Structure |
|---|---|---:|---|
| **Button v1** | `--pds-component-button-*` | 41 | `base` + `variant-{primary,secondary,tertiary}` (`tertiary` is borderless) |
| **Checkbox v1** | `--pds-component-checkbox-*` | 20 | Single binary control (`base`, `state-{unchecked,checked,focus}`, `validation-error-border`) |
| **Input v1** | `--pds-component-input-*` | 24 | Single-line text input (`base`, `state`, `validation-{error,success}-border`) |
| **Select v1** | `--pds-component-select-*` | 27 | Trigger-focused select (+ `base-indicator-gap`, `state-{default,disabled}-indicator`) |
| **Textarea v1** | `--pds-component-textarea-*` | 24 | Multiline input (`padding-vertical` → `inset.comfortable`, `line-height` → `body`) |

### Mandatory State Precedence & Focus Rules

Component variables define sparse overrides (`default` holds baseline values; other states override only changed properties). Consumer CSS/JS must enforce:

- **Button:** `disabled > active > hover > default`
- **Checkbox (within `unchecked` or `checked` branch):** `disabled > error (border only) > hover > default`
  - Always render `--pds-component-checkbox-base-border-width` (`2px`) with `--pds-component-checkbox-state-checked-*-border` on checked checkboxes so boundaries stay visible across dark brand palettes. Pair error borders with `--pds-semantic-color-text-error`.
- **Input / Select / Textarea:** `disabled > error > success > hover > default`
  - `hover`, `error`, and `success` modify `border` only; `disabled` overrides everything (including `placeholder` and Select's trailing `indicator`).
- **Additive focus ring:** Apply `focus-ring`, `focus-ring-width`, and `focus-ring-offset` additively (e.g., via `:focus-visible` `outline` + `outline-offset`) across `default`, `hover`, `error`, and `success`, suppressing it only when `disabled`.

## A.5 Tailwind CSS v4 Integration

Verified with Tailwind CSS `4.3.5` + `@tailwindcss/vite` `4.3.5` + Vite `8.4.6` (see [docs/INTEGRATION-RECIPES.md §3](INTEGRATION-RECIPES.md#3-tailwind-css-v4)):

- **Both CSS import orders are supported** (`@import "tailwindcss";` before or after `@import "@fawwazcode-git/personal-design-system/css/all";`) because PDS layers emit only `--pds-*` custom properties and `color-scheme`.
- **Always place custom PDS component classes inside `@layer components`:** Under CSS Cascade Layers, unlayered CSS overrides Tailwind's `@layer utilities`. Wrapping `.pds-btn` or `.pds-card` in `@layer components` allows Tailwind utility overrides (like `rounded-full` or `w-full`) to work predictably.
- **Consume PDS tokens in utilities or CSS rules:** e.g., `bg-[var(--pds-semantic-color-surface-canvas)] text-[var(--pds-semantic-color-text-primary)]`.

## A.6 Consumer Accessibility, Responsive & Validation Requirements

Because PDS ships declarative tokens only, the consuming application owns runtime behavior and UI accessibility:

- **Semantic HTML & ARIA:** Use native `<button>`, `<input>`, `<select>`, `<textarea>`, `<label for="...">`, landmarks, and logical headings; link validation errors with `aria-describedby` and `aria-invalid="true"`; add ARIA only where native HTML is insufficient.
- **Never rely on color alone:** Pair error/success borders with clear text (`--pds-semantic-color-text-error`) and/or icons.
- **Keyboard & focus:** Ensure full keyboard operability (`Tab`/`Shift+Tab`, `Enter`/`Space`, `Escape`/arrows where applicable) and visible `:focus-visible` rings; never remove outlines without a compliant replacement.
- **Responsive design:** Design mobile-first, avoid horizontal overflow at `320 CSS px`, keep readable line lengths (`640–720px` reference for prose), and respect `prefers-reduced-motion`.
- **Consumer verification checklist:** Verify that every `var(--pds-*)` exists in `build/css/`, zero `--pds-internal-primitive-*` vars are used, `data-pds-*` values match `manifest.json` in exact `camelCase`, both `light` and `dark` themes render cleanly, and manual browser/keyboard/zoom/screen-reader checks are explicitly distinguished from automated PDS contrast checks.

---

# Part B — Repository Maintainer Agent

Use this workflow when modifying files **inside** the `personal-design-system` repository. Always read [AGENTS.md](../AGENTS.md) first and load only the files relevant to your task.

## B.1 Repository Architecture & Context-Efficient Reading

- **Authoritative Token Sources (`tokens/`):**
  - `tokens/primitives/{color,spacing,typography}.json` (`160` tokens)
  - `tokens/semantic/{color,dimension,typography}.json` (`118` tokens)
  - `tokens/components/{button,checkbox,input,select,textarea}.json` (`136` tokens)
  - `tokens/themes/{themes.json,modes/{light,dark}.json,configurations/{brand-palettes,neutral-profiles}.json}` (`120` theme combinations)
- **Generated Outputs (`build/` — gitignored, never hand-edited):** `build/tokens/tokens.json`, `build/themes/*.json`, `build/css/` (`38` files), `build/reports/`.
- **Tooling (`scripts/`):** `9` Python `3.10+` standard-library-only scripts (`8` core token/theme/CSS/audit scripts + `validate_pds_compliance.py`; zero external dependencies).
- **Context-efficient reading:**
  - Editing tokens → read [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) + only the target `tokens/**/*.json` files.
  - Editing themes/CSS/packaging → read [docs/USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md), [package.json](../package.json), and relevant `scripts/*.py`.
  - Auditing or referencing public CSS variables → use [docs/CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md) alongside generated `build/css/` files (`base.css` and `components/*.css`).
  - Never read all `120` generated `build/themes/*.json` files on routine tasks.

## B.2 Token Architecture & DTCG Standards Rules

- Enforce strict `Primitive → Semantic → Component` layering and `{semantic.*}`-only references in `tokens/components/*.json` (`VAL-004`, `VAL-005`, `VAL-007`, `VAL-011`).
- Enforce strict `camelCase` naming (`VAL-006`) and reject duplicate JSON keys (`VAL-009`).
- Keep [tokens/themes/themes.json](../tokens/themes/themes.json) (`theme.registry.default`) as the sole authoritative theme registry and default (`light` / `technologyCorporate.corporateBlue` / `pureNeutral`).
- Preserve the DTCG standards boundary (`DEC-096`): current implementation uses **DTCG Format Module 2025.10** (basic types + curly-brace `{...}` aliases); **DTCG Resolver Module 2025.10** and JSON Pointer `$ref` remain **Planned / Not Implemented**.

## B.3 Theme Generation (`scripts/build_theme.py`)

```bash
python3 scripts/build_theme.py                                                          # default theme
python3 scripts/build_theme.py --mode dark --category creativeDigital \
  --palette digitalViolet --neutral coolNeutral                                         # single combination
python3 scripts/build_theme.py --all                                                    # all 120 themes (atomic)
python3 scripts/build_theme.py --all --output-dir /tmp/pds-themes                       # custom non-ancestor dir
```

- Every generated `build/themes/*.json` file emits top-level `"schemaVersion": "1.0.0"` and `"theme"`, preserving DTCG `{"$value", "$description"}` objects on all `118` semantic and `136` component leaves.
- `--output-dir` safety: inside the repo, only `build/` descendants are allowed (`--all` requires a strict subdirectory of `build/` so `build/reports/` is never deleted); repo ancestors and symlinks into prohibited paths are rejected; `--all` atomically replaces the target directory; `audit_theme_accessibility.py` audits `build/themes/` only.

## B.4 Validation & Build Pipeline (`9` Python Scripts & npm Scripts)

Run from the repository root (Python `3.10+`, stdlib only):

```bash
# Full verification pipeline (recommended before any commit/PR)
npm run validate

# Compliance validator & unit/fixture tests (M8.1)
npm run validate:compliance
npm run test:compliance

# Equivalent individual commands:
python3 scripts/validate_primitives.py          # npm run validate:primitives (160 tokens)
python3 scripts/validate_components.py          # npm run validate:components (136 tokens)
python3 scripts/build_tokens.py                 # npm run build:tokens (414 tokens, 254 aliases)
python3 scripts/build_theme.py --all            # npm run build:themes (120 themes)
python3 scripts/audit_theme_accessibility.py --strict  # npm run audit:a11y (10,920 required pairs)
python3 scripts/build_css.py                    # npm run build:css (38 files, 120 themes)
python3 scripts/validate_css.py                 # npm run validate:css (30,480/30,480 parity)
python3 scripts/build_css_reference.py --check  # npm run validate:css-reference (254/254 vars; requires build/css/)
python3 scripts/validate_pds_compliance.py      # npm run validate:compliance (static PDS compliance)
```

- To regenerate [docs/CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md) after intentional token/CSS changes, run `npm run build:css && npm run build:css-reference` (never edit that file manually).
- Standalone `npm run validate:css-reference` validates live parity against `build/css/`, so `build/css/` must exist first.

### Automated vs. Manual Verification Matrix

| Check | Coverage | How to Run |
|---|---|---|
| JSON syntax, duplicate keys (`VAL-009`), `camelCase` (`VAL-006`), DTCG `$type`/value rules | Automated | `npm run validate:primitives`, `npm run validate:components` |
| Component `{semantic.*}`-only rule, cycles, `$type` compatibility (`VAL-004`, `VAL-005`, `VAL-011`) | Automated | `npm run validate:components` |
| Consolidated DTCG JSON bundle (`414` tokens, `254` aliases, no themes) | Automated | `npm run build:tokens` |
| Theme registry (`120` combinations), ownership rules, deterministic atomic resolution | Automated | `npm run build:themes` |
| WCAG 2.2 AA contrast across `120` themes (`14,880` total / `10,920` required pairs) | Automated | `npm run audit:a11y` |
| Layered CSS syntax, `@layer` order, `160/160` primitive & `30,480/30,480` theme parity | Automated | `npm run build:css && npm run validate:css` |
| Public CSS variable reference parity (`254/254` public vars, `0` leaked primitives) | Automated | `npm run validate:css-reference` |
| Rendered UI layout, browser zoom/reflow, keyboard nav, focus visibility, ARIA, screen reader | **Manual / Consumer App Tests** | Browser DevTools, keyboard walkthrough, axe/Lighthouse, assistive tech |

## B.5 Documentation, Release & Packaging Constraints

- **Governance:** Record meaningful architectural decisions as sequential `DEC-102+` entries in [docs/DECISION-REGISTER.md](DECISION-REGISTER.md); never silently modify approved decisions or mark Planned features as Implemented.
- **44-File npm Tarball Contract (`DEC-099`, `DEC-100`, `DEC-101`):** `package.json` `"files"` ships exactly `44` files (`38` in `build/css/`, `build/tokens/tokens.json`, `types/css-side-effect.d.mts`, `package.json`, `README.md`, `CHANGELOG.md`, `LICENSE`) and `12` explicit `"exports"` subpaths (no bare `"."` export). [.github/workflows/ci.yml](../.github/workflows/ci.yml) and [.github/workflows/release.yml](../.github/workflows/release.yml) hard-fail on any tarball inventory mismatch or leaked repo paths (`docs/`, `scripts/`, `tokens/`, `examples/`, `foundations/`, `build/themes/`, `build/reports/`, `.github/`).
- **Repository-Only AI Assets (`DEC-101`):** Keep `AGENTS.md`, `docs/`, `skills/`, `.agents/`, `scripts/validate_pds_compliance.py`, and `validation/` out of the npm tarball unless explicitly approved for a future package release.
- **Release Safety:** Never commit, push, create tags, modify `package.json` exports, or publish npm packages without explicit approval.

---

# Part C — Shared Anti-Patterns, Output Expectations & Prompt Blocks

## C.1 Anti-Patterns & Failure Prevention

| Anti-Pattern | Avoid | Correct Approach |
|---|---|---|
| **1. Silent fallback on `/css`** | Importing `/css` (`index.css`) while setting `data-pds-mode="dark"` or `data-pds-brand` | Import `/css/all` (bundled) or selective `layers.css` + `base.css` + needed `modes/*.css` + `brands/*.css`. |
| **2. Missing `layers.css` in selective imports** | Importing `base.css`, `modes/*.css`, or `brands/*.css` without `layers.css` first | Always import `@fawwazcode-git/personal-design-system/css/layers.css` first. |
| **3. Direct primitive usage in UI** | Using `--pds-internal-primitive-*` or `primitive.*` in app styles | Consume `--pds-semantic-*` and `--pds-component-*` so all `120` themes work. |
| **4. Invented tokens or components** | Using `--pds-semantic-color-text-link`, `--pds-component-card-*`, or `modernSaaS` | Verify variables against installed `node_modules/@fawwazcode-git/personal-design-system/build/css/` (external npm consumers) or [docs/CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md) and `build/css/` (repository maintainers), and verify theme IDs against `manifest.json`. |
| **5. Passing raw `/tokens` aliases to CSS** | `element.style.color = tokens.semantic.color.text.primary.$value` (`"{primitive...}"`) | Use `/css` or `/css/all` CSS variables in web apps; `/tokens` intentionally preserves raw DTCG aliases. |
| **6. Unlayered CSS breaking Tailwind v4** | Writing `.pds-btn { ... }` outside `@layer components` alongside Tailwind utilities | Wrap custom PDS component classes in `@layer components` so Tailwind `@layer utilities` can override them. |
| **7. Ignoring dark mode or disabled/error states** | Hardcoding `#FFFFFF` or styling only `default`/`hover` | Use PDS variables across `light`/`dark` and enforce full state precedence + additive `:focus-visible` ring. |
| **8. Over-claiming accessibility or DTCG compliance** | Claiming "WCAG 2.2 AA compliant" from `audit:a11y` alone, or claiming DTCG Resolver Module 2025.10 support | Separate automated token contrast checks from manual browser/AT tests; state Format-only DTCG baseline accurately. |
| **9. Editing generated artifacts manually** | Hand-editing `build/*` or `docs/CSS-VARIABLE-REFERENCE.md` | Edit `tokens/` sources and regenerate via `npm run build` / `npm run build:css-reference`. |
| **10. Assuming repo files exist in npm installs** | Telling a consumer project to read `tokens/themes/themes.json` or run `scripts/build_theme.py` | In consumer projects, rely strictly on the `12` npm exports (`build/css/manifest.json`, `/css/all`, `/tokens`). |

## C.2 AI Agent Output Expectations

Every completed task using PDS should demonstrate:

1. **Verified token/variable usage:** Only real `--pds-semantic-*` / `--pds-component-*` (or verified `tokens/` paths) with zero invented names and zero primitive leaks.
2. **Correct theme integration:** Co-located, case-sensitive `camelCase` `data-pds-*` attributes and matching `/css/all` or `layers.css`-first selective imports.
3. **Full state & accessibility coverage:** Semantic HTML, keyboard usability, visible additive focus rings, accessible form labels/error associations (`--pds-semantic-color-text-error`), and `light`/`dark` compatibility.
4. **Minimal, justified hardcoded values:** Restricted strictly to unimplemented token categories (breakpoints, layout max-widths, shadows, motion) and explicitly explained.
5. **Honest validation reporting:** Exact commands run and observed results, clearly distinguishing automated checks from unexecuted manual browser/assistive-technology checks.

## C.3 Prompt-Ready Agent Instructions

*(Note: Google Antigravity users can load [skills/personal-design-system/SKILL.md](../skills/personal-design-system/SKILL.md) directly via `.agents/skills.json` or `.agents/skills/personal-design-system/`; other agents can copy the applicable prompt block below into their project instructions.)*

### Option 1 — External Consumer / Vibe-Coding Project Prompt

```markdown
You are building UI using `@fawwazcode-git/personal-design-system` (v0.3.0, pure CSS Custom Properties & DTCG tokens — NOT a UI component library).

Non-negotiable rules:
1. CSS-first integration: import `@fawwazcode-git/personal-design-system/css/all` when switching themes (importing `/css` silently falls back to light/corporateBlue/pureNeutral). For selective imports, ALWAYS import `/css/layers.css` first. Never import the bare package root.
2. Co-locate case-sensitive `camelCase` attributes (`data-pds-mode`, `data-pds-brand`, `data-pds-neutral`) on the same theme root element. Verify valid brand IDs in `@fawwazcode-git/personal-design-system/css/manifest.json`.
3. Consume ONLY verified public `--pds-semantic-*` (118) and `--pds-component-*` (136) variables by inspecting the installed CSS files under `node_modules/@fawwazcode-git/personal-design-system/build/css/` (`base.css` and `components/*.css`; do not assume `docs/CSS-VARIABLE-REFERENCE.md` exists inside the npm package). Never use `--pds-internal-primitive-*` and never invent variable or component names.
4. Only five component token sets exist: `button`, `checkbox`, `input`, `select`, `textarea`. Compose all other UI (cards, modals, badges, navbars) from `--pds-semantic-*`. Do not pass raw `{...}` aliases from `/tokens` directly to inline styles.
5. Enforce state precedence (`disabled > active > hover > default` for Button; `disabled > error > hover > default` per branch for Checkbox; `disabled > error > success > hover > default` for Input/Select/Textarea) with additive `:focus-visible` rings suppressed only when disabled. Use `--pds-semantic-color-text-error` for error text on neutral surfaces.
6. With Tailwind CSS v4, place custom PDS component classes inside `@layer components` so Tailwind utilities can override them cleanly.
7. Implement semantic HTML, keyboard navigation, accessible labels/ARIA, responsive reflow, and light/dark compatibility. Explicitly justify any hardcoded values (allowed only for unimplemented categories like breakpoints/shadows/max-widths) and separate automated checks from manual browser/AT checks.
```

### Option 2 — PDS Repository Maintainer Prompt

```markdown
You are maintaining the `personal-design-system` repository. Read `AGENTS.md` and `docs/AI-AGENT-USAGE.md` (Part B) first.

Non-negotiable rules:
1. Edit authoritative sources under `tokens/` (`414` tokens) or `scripts/` (Python 3.10+ stdlib only); never hand-edit `build/` or generated `docs/CSS-VARIABLE-REFERENCE.md`.
2. Preserve `Primitive → Semantic → Component`, `{semantic.*}`-only component references, strict `camelCase` (`VAL-006`), and the DTCG Format-only boundary (do not claim DTCG Resolver Module 2025.10 or `$ref` support).
3. Preserve the `v0.3.0` 44-file npm tarball contract, `12` package exports, and repository-only AI asset boundary (`DEC-101`) unless explicitly approved.
4. Run `npm run validate` (which includes `validate:primitives`, `validate:components`, `build:tokens`, `build:themes`, `audit:a11y`, `build:css`, `validate:css`, and `validate:css-reference`) after any token, theme, script, or reference change.
5. Report exact commands and observed outputs, separating automated token/contrast checks from unexecuted manual UI/assistive-technology checks.
```
