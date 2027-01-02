---
name: personal-design-system
description: >-
  Use when building, styling, or updating application UI with
  @fawwazcode-git/personal-design-system (PDS v0.3.0). Guides npm package
  inspection, theme configuration (120 WCAG-audited themes), public CSS Custom
  Properties (--pds-semantic-*, --pds-component-*), component token contracts,
  Tailwind CSS v4 integration, WCAG 2.2 AA accessibility, and verification.
---

# Personal Design System (PDS v0.3.0) — Consumer UI Skill

Use this skill as an **External Consumer / Vibe-Coding Agent** building or styling application interfaces with `@fawwazcode-git/personal-design-system`.

> **Role Boundary:** If you are maintaining the `personal-design-system` repository itself (editing `tokens/`, `scripts/`, or repository docs), follow root `AGENTS.md` and `docs/AI-AGENT-USAGE.md` (Part B) instead of this consumer skill.

## Verified PDS v0.3.0 Contract

- **Pure Design Tokens, Not a UI Framework:** Ships `414` DTCG tokens (`160` primitive, `118` semantic, `136` component), `254` public CSS Custom Properties (`118` `--pds-semantic-*`, `136` `--pds-component-*`), `120` WCAG 2.2 AA contrast-audited themes (`2` modes × `20` brand palettes × `3` neutral profiles), `5` component token sets (`button`, `checkbox`, `input`, `select`, `textarea`), and `12` npm subpath exports with zero runtime dependencies.
- **DTCG Standards Boundary:** Implements a **DTCG Format Module 2025.10** baseline (basic types + curly-brace `{...}` aliases). **DTCG Resolver Module 2025.10**, JSON Pointer `$ref`, `TypeScript`/`Dart` token transformers, shadow/elevation/opacity/blur/motion/layout/breakpoint JSON tokens, and prebuilt UI components are **not implemented**.
- **Progressive Disclosure References (read on demand only):**
  - Package exports, layer order & `120` theme IDs: [references/theme-and-exports.md](./references/theme-and-exports.md)
  - Component contracts, semantic composition & Tailwind v4: [references/component-contracts.md](./references/component-contracts.md)
  - Antigravity discovery & consumer installation: [references/discovery-and-installation.md](./references/discovery-and-installation.md)

---

## Mandatory Workflow: Inspect → Understand → Plan → Implement → Validate → Report

### 1. Inspect

Before writing any code or CSS:

1. **Detect PDS availability:**
   - Check `package.json` and `node_modules/@fawwazcode-git/personal-design-system/` for an installed npm package.
   - Check whether you are inside the PDS repository itself (`tokens/themes/themes.json`, `scripts/`).
   - In an npm consumer project, **never assume `tokens/`, `scripts/`, `docs/`, or `build/themes/` exist locally** — the npm package ships only `44` distribution files (`build/css/*`, `build/tokens/tokens.json`, `types/css-side-effect.d.mts`, `package.json`, `README.md`, `CHANGELOG.md`, `LICENSE`).
2. **Inspect the host project:** Identify the existing framework, bundler, TypeScript config, CSS architecture (plain CSS, CSS Modules, Tailwind CSS v4, etc.), and conventions. **Preserve the host project's architecture** — do not replace frameworks or rewrite unrelated files.
3. **Inspect installed PDS files directly:**
   - Read `node_modules/@fawwazcode-git/personal-design-system/build/css/manifest.json` for exact schema versions, cascade layer order, `data-pds-*` attributes, default theme, `6` mode files, `20` brand IDs, and `5` component files.
   - Verify exact public CSS variable names in `node_modules/@fawwazcode-git/personal-design-system/build/css/base.css` (`118` `--pds-semantic-*`) and `build/css/components/*.css` (`136` `--pds-component-*`).

### 2. Understand

- Clarify the user's UI goal, responsive layout needs, interaction states, and required theme(s) (`light`, `dark`, brand palette, neutral profile).
- Map UI controls to the `5` existing component contracts (`button`, `checkbox`, `input`, `select`, `textarea`) and plan all other UI elements (cards, modals, badges, alerts, navbars, tables) using `--pds-semantic-*` tokens.

### 3. Plan

Choose the exact CSS import strategy before editing (details in [references/theme-and-exports.md](./references/theme-and-exports.md)):

- **Default theme only (`light` / `corporateBlue` / `pureNeutral`):** `@import "@fawwazcode-git/personal-design-system/css";`. *(Warning: setting non-default `data-pds-*` attributes with `/css` silently falls back to defaults.)*
- **Multi-theme with a bundler (e.g., Vite):** `@import "@fawwazcode-git/personal-design-system/css/all";`.
- **Selective loading or zero-bundler plain HTML:** Always load `@fawwazcode-git/personal-design-system/css/layers.css` **first**, followed by `base.css`, required `modes/*.css`, required `brands/*.css`, and needed `components/*.css`.
- **Never** import the bare package root (`@fawwazcode-git/personal-design-system` throws `ERR_PACKAGE_PATH_NOT_EXPORTED`), **never** consume `--pds-internal-primitive-*` (`primitives.css`), and **never** pass raw `{...}` alias strings from `/tokens` directly to inline CSS styles.

### 4. Implement

1. **Apply themes correctly:** Co-locate case-sensitive `camelCase` attributes (`data-pds-mode`, `data-pds-brand`, `data-pds-neutral`) on the same theme root element (`<html>`, `<body>`, or a self-contained nested container).
2. **Style with verified public variables only:**
   - Layout, surfaces, text, borders, radii, spacing, and typography → `--pds-semantic-*`.
   - Error text on neutral surfaces (`canvas`, `default`, `subtle`, `muted`) → `--pds-semantic-color-text-error` (reserve `--pds-semantic-color-error-foreground` for `--pds-semantic-color-error-background`).
   - Button, Checkbox, Input, Select, Textarea → `--pds-component-<name>-*` enforcing full state precedence (`disabled` highest) and additive `:focus-visible` rings (see [references/component-contracts.md](./references/component-contracts.md)).
   - Never mix component namespaces and never invent `--pds-*` variables or component prefixes.
   - Avoid hardcoded colors, radii, font sizes, or spacing where a PDS variable exists. Only use hardcoded values for unimplemented categories (breakpoints, container max-widths, box-shadows, opacity, blur, transitions), keep them Modern Minimalist, and document the rationale.
3. **Tailwind CSS v4 compatibility:** Either import order with `@import "tailwindcss";` is valid; always wrap reusable custom classes that consume `--pds-*` inside `@layer components` so Tailwind `@layer utilities` overrides remain predictable.
4. **Build accessible, responsive interfaces:** Use semantic HTML (`<button>`, `<input>`, `<select>`, `<textarea>`, `<label for>`, landmarks), full keyboard operability, visible `:focus-visible` rings, non-color validation feedback (`aria-describedby`, `aria-invalid="true"`, error text), mobile-first layouts with no horizontal overflow at `320 CSS px`, `light`/`dark` compatibility, and `prefers-reduced-motion`.

### 5. Validate

- **Token & variable audit:** Confirm every `var(--pds-*)` in your changes exists in `build/css/base.css` or `build/css/components/*.css`, with `0` `--pds-internal-primitive-*` usages.
- **Theme & import audit:** Confirm all `data-pds-*` values match `manifest.json` in exact `camelCase`, are co-located on theme roots, and match the CSS import mode (no non-default attributes on `/css`; `layers.css` loaded first for selective imports).
- **Automated compliance validator (when available):** If you have access to the PDS repository's `scripts/validate_pds_compliance.py`, run `python3 scripts/validate_pds_compliance.py --target <project-dir>` (add `--format json` for machine-readable output or `--strict` to fail on warnings; see `docs/COMPLIANCE-VALIDATOR.md` in the PDS repo).
- **Host project checks:** Run the host project's build, typecheck, or lint commands when available.
- **Honest verification boundary:** Automated static/build checks and PDS's token contrast audit do **not** verify rendered browser layout, keyboard navigation, `200%` zoom / `320px` reflow, ARIA behavior, or screen-reader announcements. Report unexecuted manual checks explicitly.

### 6. Report

End every completed UI task with a concise structured summary covering:

1. **Theme selected:** `mode`, `brand`, `neutral`, and CSS import strategy used.
2. **Public variables used:** Semantic and component `--pds-*` groups applied, plus any justified hardcoded values for unimplemented categories.
3. **Components & patterns applied:** Which of the `5` component contracts and which semantic-composed patterns were built.
4. **Accessibility checks performed:** Semantic HTML, labels/ARIA, keyboard focus, non-color feedback, and light/dark considerations.
5. **Validation results:** Exact commands run and observed results.
6. **Known limitations:** Any unexecuted manual browser/assistive-tech checks or unsupported PDS capabilities encountered.

---

## Explicit Fallback Behavior

- **PDS is not installed:** Do not invent package paths, fake CSS variables, or install packages silently. Inform the user that `@fawwazcode-git/personal-design-system` is not installed and recommend `npm install @fawwazcode-git/personal-design-system` (or confirm if they intend to work inside the PDS repo).
- **Requested token or component does not exist:** Do not fabricate names (e.g., `--pds-semantic-color-text-link`, `--pds-semantic-color-border-error`, `--pds-component-card-*`, `--pds-component-modal-*`, `--pds-component-badge-*`). Compose using verified `--pds-semantic-*` variables and state the boundary transparently.
- **Theme configuration is unclear:** Inspect `manifest.json` (or `tokens/themes/themes.json` inside the PDS repo). If unspecified by the user, use the authoritative default (`light` / `corporateBlue` / `pureNeutral`) and note it in the report.
- **Unsupported capability is requested:** Explain the `v0.3.0` limitation clearly (e.g., no prebuilt React/Vue components, no DTCG Resolver Module 2025.10 / `$ref`, no `TypeScript`/`Dart` token outputs, no static `System` mode, no shadow/motion/breakpoint JSON tokens).
- **Consumer-to-source boundary:** Never silently edit PDS source tokens (`tokens/`), build scripts, or architecture during a consumer application task.

---

## Example Prompts That Should Activate This Skill

- *"Build a responsive login and settings form in this Vite + TypeScript app using `@fawwazcode-git/personal-design-system` with dark mode and the `digitalViolet` brand palette."*
- *"Style these cards, alerts, and primary/secondary buttons with Personal Design System CSS variables and Tailwind CSS v4 so theme switching works cleanly."*
- *"Add a light/dark and brand switcher (`corporateBlue`, `forestGreen`, `modernSaas`) to our Vanilla HTML/JS page using PDS selective CSS imports."*
- *"Audit our existing CSS files for hardcoded colors and migrate them to valid `--pds-semantic-*` and `--pds-component-*` variables without changing our framework."*
