# AI Agent Usage Guide
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Operational AI Agent Guide |
| Version | 0.2.0 |
| Status | Active MVP Agent Guide |
| Last Updated | 2026-12-28 |
| Audience | AI Coding Agents & Human Reviewers |
| Related Documents | [README.md](../README.md), [USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md), [INTEGRATION-RECIPES.md](INTEGRATION-RECIPES.md), [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md), [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md), [TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) |

---

## A. Purpose & Operating Principles

This guide defines exact operational rules for AI coding agents consuming or maintaining the Personal Design System. Treat the repository's JSON files and Python scripts as the source of truth; never assume undocumented features exist.

Core operating principles:

- **Modern Minimalist visual direction:** Prioritize clarity, hierarchy, and functional structure over decorative effects.
- **Adaptive layouts:** Adapt density, columns, and spacing to content and viewport needs while preserving shared foundations.
- **Balanced neutral and accent colors:** Build surfaces, text, and boundaries on the selected neutral profile; use brand colors selectively for identity and primary actions; keep status colors semantically independent.
- **Accessibility by design:** Treat WCAG 2.2 Level AA as a hard constraint, never an optional polish pass.
- **Layered token architecture (`Primitive → Semantic → Component`):** Themes compose alternative semantic mappings without altering semantic contracts.
- **Declarative visual contracts, not UI components:** The repository's `414` source tokens (`160` Primitive, `118` Semantic, `136` Component) and `120` built theme JSON files define visual values only. They are **not** ready-made React, Vue, HTML, CSS, or Flutter components.

> **Implementation Boundary:** Consolidated DTCG Design Tokens JSON (`build/tokens/tokens.json`, exported as `@fawwazcode-git/personal-design-system/tokens`), resolved theme JSON (`build/themes/*.json`), and layered CSS Custom Properties (`build/css/`) are **Implemented & Automated-Validated**. Additional platform transformers (`TypeScript`, `Dart`), JSON Pointer (`$ref`), standard DTCG Resolver Module 2025.10 documents, production UI component libraries, and `SKILL.md` automated AI skill packages remain **Planned / Not Implemented**.

---

## B. Mandatory AI Agent Workflow

Follow these nine steps in order on every UI implementation or token task:

1. **Understand project requirements:** Identify product goals, target users, medium, brand tone, required modes (`light`, `dark`, or both), and functional scope.
2. **Inspect project structure and technology stack:** Determine the consuming framework (e.g., plain HTML/CSS, React, Next.js, Tailwind, Flutter) and how styles or JSON theme files are loaded.
3. **Read relevant Design System documentation:** Load only the documents needed for the current task using the Context-Efficient Reading Strategy below.
4. **Identify theme configuration:** Select `mode`, `brandPalette` (`category` + `id`), and `neutralProfile` from [tokens/themes/themes.json](../tokens/themes/themes.json), or use `theme.registry.default` when no custom theme is specified.
5. **Select semantic tokens first:** Map page canvas, surfaces, text hierarchy, borders, spacing, radii, and typography to `theme.semantic.*`.
6. **Apply component tokens where appropriate:** For Button, Checkbox, Input, Select, and Textarea controls, consume `theme.component.{button,checkbox,input,select,textarea}.*` rather than recreating mappings manually.
7. **Implement responsive and accessible behavior:** Build semantic HTML, keyboard interactions, visible focus indicators, form label/error bindings, and adaptive layouts in the consuming application.
8. **Validate the result:** Run the repository's automated scripts for any token/theme changes and perform required UI/browser verification for consumer code.
9. **Explain important design decisions:** Report chosen theme configuration, tokens applied, validation evidence, known testing boundaries, and any justified deviations.

### Context-Efficient Reading Strategy

Do **not** read every token JSON file or all 120 generated `build/themes/*.json` files on every task. Load only what matches your task:

| Task Type | Files to Read First | Skip Unless Needed |
|---|---|---|
| **Building or styling consumer UI** | [docs/AI-AGENT-USAGE.md](AI-AGENT-USAGE.md), [docs/USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md), [docs/TOKEN-REFERENCE.md](TOKEN-REFERENCE.md), and **only the 1–2 selected** `build/themes/<theme>.json` files | Raw `tokens/primitives/*.json`, all other 118 built themes |
| **Selecting a theme for a new project** | [docs/USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md) §7 and [tokens/themes/themes.json](../tokens/themes/themes.json) | `scripts/*.py`, unrelated foundation docs |
| **Editing or adding tokens** | [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) + only the specific `tokens/{primitives,semantic,components,themes}/*.json` files being edited | Unrelated component files and conceptual foundations |
| **Designing responsive layouts or visual effects** | Relevant conceptual guide in [foundations/](../foundations/) + [tokens/semantic/dimension.json](../tokens/semantic/dimension.json) | `tokens/primitives/color.json`, `scripts/audit_theme_accessibility.py` |

---

## C. Token Selection Rules

1. **Never use Primitive tokens directly in consumer UI** (e.g., `primitive.color.blue.scale600` or `primitive.spacing.md`) unless explicitly requested and justified. Primitives are raw palette and scale building blocks, not theme-aware UI contracts.
2. **Prefer Semantic tokens (`theme.semantic.*`) for general UI:** Use `semantic.color.{text,surface,border,focus,action,success,error,warning,info}`, `semantic.dimension.{spacing,radius,inset,borderWidth,focus}`, and `semantic.typography.*`.
   - Use `semantic.color.text.error` for error text displayed on neutral surfaces (`surface.{canvas,default,subtle,muted}`).
   - Reserve `semantic.color.error.foreground` for text rendered on `semantic.color.error.background`.
3. **Use Component tokens (`theme.component.*`) for matching controls:** Use `component.button`, `component.checkbox`, `component.input`, `component.select`, and `component.textarea` when implementing those five components.
4. **Never reference another component namespace:** Component-to-component references (e.g., `component.textarea` referencing `{component.input.*}`) and cross-component token mixing (e.g., applying `component.button.*` colors to an `<input>`) are prohibited.
5. **Never invent token names:** Only use token paths verified in [docs/TOKEN-REFERENCE.md](TOKEN-REFERENCE.md), `tokens/**/*.json`, or `build/themes/*.json`. Do not fabricate paths such as `semantic.color.text.link`, `semantic.color.border.error`, `component.card.*`, or `component.badge.*`.
6. **Avoid arbitrary hardcoded values when an implemented token applies:** Do not hardcode `#171717`, `12px`, `8px`, or `1.5` when `semantic.color.text.primary`, `semantic.dimension.inset.comfortable`, `semantic.dimension.radius.medium`, or `semantic.typography.lineHeight.body` already exists.
7. **Explain justified hardcoded values:** If a design requirement falls outside implemented tokens (for example, container max-widths, breakpoints, box-shadows, or transition durations where JSON tokens are **Planned / Not Implemented**), state the hardcoded value, its rationale, and the conceptual foundation document referenced.
8. **Preserve strict `camelCase` naming:** All token keys and identifiers in JSON sources and registry arguments are case-sensitive `camelCase` (`VAL-006`; e.g., `modernSaas`, `pureNeutral`, `focusRingOffset`).

---

## D. Theme Selection & Consumption

Theme composition is controlled by three independent dimensions registered in [tokens/themes/themes.json](../tokens/themes/themes.json) (`2 × 20 × 3 = 120` combinations):

- **Mode (`2`):** `light` or `dark`.
- **Brand Palette (`20` across `6` categories):** `technologyCorporate`, `natureSustainability`, `luxuryPremium`, `foodBeverage`, `creativeDigital`, `minimalEditorial` (see exact palette IDs in [docs/USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md) §7.2).
- **Neutral Profile (`3`):** `pureNeutral`, `coolNeutral`, `warmNeutral`.
- **Authoritative Default (`theme.registry.default`):** `light` / `technologyCorporate.corporateBlue` / `pureNeutral`.

### Consuming Generated `build/themes/*.json`

Generated theme files live at `build/themes/<mode>-<category>-<palette>-<neutral>.json` by default (gitignored; generate them with `python3 scripts/build_theme.py`). The builder accepts `--output-dir PATH` to write elsewhere (see [Section H](#h-validation-workflow) and [docs/USAGE-AND-THEME-GUIDE.md §5.4](USAGE-AND-THEME-GUIDE.md)); never assume themes were generated into a non-default directory unless you passed `--output-dir` yourself.

Every generated file has two top-level keys: `"schemaVersion"` (currently `"1.0.0"`, the theme output contract version) and `"theme"` (`mode`, `brandPalette`, `neutralProfile`, `semantic`, `component`).

Both resolved subtrees use the same DTCG token leaf structure:

- **`theme.semantic.*` (`118` tokens):** Contains `color`, `dimension`, and `typography`. **Every** semantic leaf, including mode-overridden and brand-bound color tokens such as `text.primary`, `surface.default`, or `action.primary.background.default`, is a token object `{"$value": ..., "$description": ...}`. Mode overrides and brand bindings replace only `"$value"`; `"$description"` is preserved. Semantic leaves do not carry their own `"$type"`: the effective `$type` is inherited from the nearest ancestor group.
- **`theme.component.*` (`136` tokens):** Contains `button`, `checkbox`, `input`, `select`, and `textarea` resolved read-only against that theme's composed `theme.semantic` tree. Every leaf token is a DTCG object containing `"$value"` and `"$description"`; `"$type"` appears on a leaf or is inherited from its group.

There are no bare (unwrapped) leaves in the semantic or component trees. Always read the resolved value from `"$value"`; the helper below is kept only as a defensive guard:

```js
const unwrap = (node) =>
  node && typeof node === "object" && "$value" in node ? node.$value : node;

// Consumer-side JSON mapping example (for web apps, prefer generated build/css/ Custom Properties)
const cssVars = {
  "--surface-default": unwrap(theme.semantic.color.surface.default).hex,
  "--text-primary": unwrap(theme.semantic.color.text.primary).hex,
  "--text-error": unwrap(theme.semantic.color.text.error).hex,
  "--input-bg": unwrap(theme.component.input.state.default.background).hex,
  "--input-border": unwrap(theme.component.input.state.default.border).hex,
  "--textarea-pad-y": `${unwrap(theme.component.textarea.base.padding.vertical).value}${unwrap(theme.component.textarea.base.padding.vertical).unit}`,
};
```

### Consuming Generated CSS Custom Properties (`build/css/`)

Choose the consumption path that matches your workspace role:

- **External npm Consumers (no Python required):** Install `@fawwazcode-git/personal-design-system` and import prebuilt package exports directly — `@fawwazcode-git/personal-design-system/css` (default theme + all `5` components), `@fawwazcode-git/personal-design-system/css/all` (all `120` themes), selective `/css/{layers,base,modes/*,brands/*,components/*}.css` exports (always loading `/css/layers.css` first), and `@fawwazcode-git/personal-design-system/tokens` for the consolidated DTCG JSON bundle (`414` tokens, `254` aliases preserved).
- **Repository Maintainers (local build):** Generate layered CSS Custom Properties with `python3 scripts/build_css.py` and verify with `python3 scripts/validate_css.py` (outputs to `build/css/index.css`, `build/css/all-themes.css`, and selective `layers.css`, `base.css`, `modes/<mode>-<neutral>.css`, `brands/<paletteId>.css`, and `components/<name>.css`), and generate `build/tokens/tokens.json` with `python3 scripts/build_tokens.py`.

Shared CSS & theme rules for both roles:

- **Public variable prefixes:** `--pds-semantic-*` (`118` tokens) and `--pds-component-*` (`136` `var()` aliases) — see [docs/CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md) for the complete `254`-variable reference. Never consume opt-in `--pds-internal-primitive-*` (`primitives.css`) in UI styles.
- **Theme selection:** Set `data-pds-mode`, `data-pds-brand`, and `data-pds-neutral` (exact `camelCase` registry IDs) **co-located on the same theme root element** (`<html>`, `<body>`, or a nested container). Omitted attributes safely fall back to `theme.registry.default` (`light` / `corporateBlue` / `pureNeutral`).
- **Still consumer responsibilities:** Tailwind theme configs, TypeScript/Dart outputs, OS `prefers-color-scheme` (`System` mode) switching, and runtime HTML/JS/ARIA UI components remain the consuming application's responsibility.

---

## E. Component Implementation Rules

Only five component namespaces exist in `tokens/components/` (`136` tokens total):

| Component | Namespace | Source File | Tokens | Implemented Groups |
|---|---|---|---:|---|
| **Button v1** | `component.button` | [tokens/components/button.json](../tokens/components/button.json) | 41 | `base`, `variant.{primary,secondary,tertiary}` |
| **Checkbox v1** | `component.checkbox` | [tokens/components/checkbox.json](../tokens/components/checkbox.json) | 20 | `base` (`radius.small` `4px`), `state.{unchecked,checked,focus}`, `validation.error` |
| **Input v1** | `component.input` | [tokens/components/input.json](../tokens/components/input.json) | 24 | `base`, `state`, `validation` |
| **Select v1** | `component.select` | [tokens/components/select.json](../tokens/components/select.json) | 27 | `base` (+ `indicatorGap`), `state` (+ `default.indicator`, `disabled.indicator`), `validation` |
| **Textarea v1** | `component.textarea` | [tokens/components/textarea.json](../tokens/components/textarea.json) | 24 | `base` (`padding.vertical` → `inset.comfortable`), `state`, `validation` |

Do **not** invent additional component namespaces (such as `component.card`, `component.modal`, `component.badge`, or `component.formField`); compose those components in consumer code using `theme.semantic.*`.

### State Precedence & Focus Rules

Component tokens define sparse overrides (`default` holds baseline values; other states override only changed properties). Consumer UI code must enforce these state precedence contracts:

- **Button (`component.button`):** `disabled > active > hover > default`
  - `variant.tertiary` is intentionally borderless (`borderWidth` is defined only on `primary` and `secondary`).
- **Checkbox (`component.checkbox`):** Within the active selection branch (`unchecked` or `checked`), `disabled > error (border only) > hover > default`
  - Single binary checkbox control only (no checkbox groups, `indeterminate` state, radio behavior, toggle behavior, or size variants in v1).
  - Always render `base.borderWidth` (`2px`) with `state.checked.*.border` on checked checkboxes to maintain boundary visibility across dark brand palettes; pair `validation.error.border` with non-color error text (`semantic.color.text.error`).
- **Form Controls (`component.input`, `component.select`, `component.textarea`):** `disabled > error > success > hover > default`
  - `hover`, `error`, and `success` modify `border` only; they do not change `background` or `text`.
  - `disabled` overrides all interaction and validation states, including `placeholder` (and Select's trailing `indicator`), mapped to `semantic.color.text.disabled`.
- **Additive focus ring:** `focus.ring` and `focus.offset` (paired with `focusRingWidth` and `focusRingOffset`) are **additive** across all states (`default`, `hover`, `error`, `success`) and are suppressed only when `disabled`.

### Consumer Runtime & Accessibility Responsibilities

Because component JSON files are declarative visual contracts only, the consuming application owns all runtime behavior and accessibility semantics:

- **Runtime behavior:** Button click/submit handling, Select dropdown open/close and option list rendering, Textarea `rows`/resize/auto-grow/scrolling/character count, and live state precedence evaluation.
- **Semantic HTML:** Use native `<button>`, `<input>`, `<select>`, `<textarea>`, and `<label>` elements before reaching for custom widgets.
- **Keyboard interaction:** Support `Tab` / `Shift+Tab` focus traversal, `Enter` / `Space` activation, and native or ARIA-compliant arrow-key / `Escape` navigation where applicable.
- **Visible focus:** Apply the component's focus ring/offset tokens on keyboard focus (e.g., `:focus-visible`); never strip focus outlines without an accessible replacement.
- **Labels & ARIA:** Associate every form control with a visible `<label>`, link error/helper text via `aria-describedby` and `aria-invalid="true"` when invalid, and add ARIA roles/attributes **only** when native HTML semantics are insufficient.

---

## F. Responsive Layout & Visual Design

Apply these guidelines when laying out interfaces:

- **Adaptive layouts:** Design mobile-first and let content determine breakpoints rather than chasing device-specific pixel widths. Starting reference categories are `<640px` (Small / mobile), `640–1023px` (Medium / tablet), `1024–1279px` (Large / desktop), and `≥1280px` (Extra Large / wide desktop).
- **Visual hierarchy and alignment:** Align related elements consistently, preserve readable line lengths for long-form text (`640–720px` reference), and avoid unnecessary decorative clutter.
- **Consistent spacing:** Use implemented `theme.semantic.dimension.spacing.*` (`inline`, `block`, `section`, `layout`) and `theme.semantic.dimension.inset.*` tokens for component padding and layout rhythm.
- **Mobile, tablet, and desktop adaptation:** Stack complex multi-column layouts cleanly on narrow viewports, prevent horizontal overflow at `320 CSS px` for ordinary content, and avoid stretching text or forms edge-to-edge on wide desktops.

### Implemented Tokens vs. Conceptual Foundation Guidance

Distinguish clearly between what is tokenized in JSON and what is currently conceptual documentation:

| Concern | Status | Authoritative Reference |
|---|---|---|
| Inline/block/section/layout spacing, insets, radii, border width, focus ring dimensions (`26` tokens) | **Implemented in JSON** | [tokens/semantic/dimension.json](../tokens/semantic/dimension.json) |
| Typography families, sizes, weights, line heights, letter spacing (`22` tokens) | **Implemented in JSON** | [tokens/semantic/typography.json](../tokens/semantic/typography.json) |
| Container max-widths, 4/8/12-column grid guidance, responsive breakpoints | **Conceptual Guidance (No JSON Tokens Yet)** | [foundations/layout-grid/LAYOUT-GRID-FOUNDATION.md](../foundations/layout-grid/LAYOUT-GRID-FOUNDATION.md), [foundations/responsive/RESPONSIVE-FOUNDATION.md](../foundations/responsive/RESPONSIVE-FOUNDATION.md) |
| Spacing density profiles and extended spacing guidelines | **Conceptual Guidance** | [foundations/spacing/SPACING-FOUNDATION.md](../foundations/spacing/SPACING-FOUNDATION.md) |
| Shadows, elevation levels, opacity, overlays, blur, and motion timing | **Conceptual Guidance (No JSON Tokens Yet)** | [foundations/visual-effects/VISUAL-EFFECTS-FOUNDATION.md](../foundations/visual-effects/VISUAL-EFFECTS-FOUNDATION.md) |

---

## G. Accessibility Requirements

Target **WCAG 2.2 Level AA** across every delivered interface (see [foundations/accessibility/ACCESSIBILITY-FOUNDATION.md](../foundations/accessibility/ACCESSIBILITY-FOUNDATION.md)):

- **Color contrast:** Maintain at least `4.5:1` for normal text, `3:1` for large text, and `3:1` for meaningful UI boundaries, status indicators, and focus indicators in **both** Light and Dark modes.
- **Never rely on color alone:** Pair `validation.error.border` / `validation.success.border` with clear text messages (styled with `semantic.color.text.error` on neutral surfaces) and/or icons.
- **Keyboard accessibility:** Every interactive control must be reachable and operable via keyboard with a logical tab order and no unintentional focus traps.
- **Visible focus:** Render the additive `focus.ring` and `focus.offset` indicator consistently across interactive controls.
- **Semantic HTML & form associations:** Use landmark elements, logical heading levels, programmatic `<label for="...">` associations, required-field indicators, and linked error descriptions.
- **Accessible interaction states:** Keep disabled controls visually distinct via `disabled.*` tokens (do not rely solely on arbitrary CSS `opacity` reductions that degrade contrast unpredictably) and respect `prefers-reduced-motion`.

> **Critical Testing Boundary:** Passing `python3 scripts/audit_theme_accessibility.py --strict` (`120/120` themes, `10,920/10,920` required pairs) verifies **token-level color contrast only**. It does **not** replace browser rendering checks, keyboard-only walkthroughs, `200%` text resize / `320px` reflow checks, or screen-reader testing in the consuming application.

---

## H. Validation Workflow

All repository scripts require **Python 3.10+** (standard library only) and must be executed from the repository root. CLI signatures verified against `--help`:

```bash
# 1. Validate Primitive tokens (defaults to color.json, spacing.json, typography.json)
python3 scripts/validate_primitives.py [files ...]

# 2. Validate Component tokens (defaults to tokens/components/*.json)
python3 scripts/validate_components.py [files ...]

# 3. Build consolidated DTCG Design Tokens JSON into build/tokens/tokens.json (414 tokens, 254 aliases preserved)
python3 scripts/build_tokens.py [--output PATH]

# 4. Build theme(s) into build/themes/*.json (default output directory)
python3 scripts/build_theme.py                                                          # default theme from themes.json
python3 scripts/build_theme.py --mode dark --category creativeDigital \
  --palette digitalViolet --neutral coolNeutral                                         # single custom combination
python3 scripts/build_theme.py --all                                                    # all 120 combinations (atomic)
python3 scripts/build_theme.py --all --output-dir /tmp/pds-themes                       # custom output directory (see restrictions below)

# 5. Run WCAG 2.2 AA contrast audit across all 120 built themes (writes build/reports/*)
python3 scripts/audit_theme_accessibility.py --strict

# 6. Build & validate layered CSS Custom Properties into build/css/ (38 files, 120 themes)
python3 scripts/build_css.py [--output-dir PATH]
python3 scripts/validate_css.py [--css-dir PATH]
```

`--output-dir` rules (verified against `scripts/build_theme.py`):

- Default (no flag): `build/themes/`. The default path goes through the same validation as an explicit path.
- Inside the repository, output must be inside `build/` (`build/` itself is accepted for single-theme builds, while `--all` requires a strict subdirectory inside `build/` so `build/reports/` is not deleted). Repository root, ancestors of the repository root (`..`, `../..`, `~`), `scripts/`, `docs/`, `.git/`, `tokens/`, and any other repository path outside `build/` are rejected (`THEME BUILD FAILED: Invalid --output-dir ...`, exit code `1`).
- Paths are fully resolved before checking, so a symlink (including a symlinked `build/`) that resolves into an ancestor of the repository root or a prohibited repository path is rejected. Symlinks to non-ancestor directories outside the repository are supported.
- Non-ancestor directories outside the repository are supported.
- `--all` replaces the target directory atomically from a staging directory, so any other contents of that directory are removed. Never point `--all --output-dir` at a directory that holds unrelated files. Single-theme builds only write one file.
- `scripts/audit_theme_accessibility.py` reads only `build/themes/`; it cannot audit themes written to a custom `--output-dir`.

### Automated vs. Manual Verification Matrix

| Check | Coverage | How to Run |
|---|---|---|
| JSON syntax, duplicate keys (`VAL-009`), `camelCase` (`VAL-006`), DTCG `$type` & value rules (`VAL-001`–`VAL-007`) | Automated | `scripts/validate_primitives.py`, `scripts/validate_components.py` |
| Component `{semantic.*}`-only dependency, circular references, `$type` compatibility (`VAL-004`, `VAL-005`, `VAL-011`) | Automated | `scripts/validate_components.py` |
| Consolidated DTCG JSON merge (`11` modular sources → `build/tokens/tokens.json`: `414` tokens, `254` aliases, conflict checks, no themes) | Automated | `scripts/build_tokens.py` |
| Theme registry integrity (`120` combinations), ownership rules, deterministic resolution | Automated | `scripts/build_theme.py --all` |
| WCAG 2.2 AA contrast across `120` themes (`10,920` required pairs) | Automated | `scripts/audit_theme_accessibility.py --strict` |
| Layered CSS syntax, `@layer` order, `160/160` primitive & `30,480/30,480` theme parity, omitted defaults, scoped containers | Automated | `scripts/build_css.py`, `scripts/validate_css.py` |
| Rendered UI layout, browser zoom/reflow, keyboard navigation, focus visibility, ARIA, screen reader, light/dark toggle | **Manual / Consumer App Tests** | Browser DevTools, keyboard walkthrough, axe/Lighthouse, assistive technology |

---

## I. Anti-Patterns & Failure Prevention

| Anti-Pattern | Bad Example (Avoid) | Correct Approach |
|---|---|---|
| **1. Primitive colors used directly in UI** | `color: primitive.color.neutralProfiles.pureNeutral.neutral900` | Use `theme.semantic.color.text.primary` so mode and neutral profile switching work automatically. |
| **2. Invented semantic or component names** | `theme.semantic.color.text.link` or `theme.component.card.base.background` | Verify every path in [docs/TOKEN-REFERENCE.md](TOKEN-REFERENCE.md); compose unrepresented UI (like Card) from `theme.semantic.*`. |
| **3. Duplicated tokens** | Adding a new `12px` literal token when `semantic.dimension.inset.comfortable` already exists | Reference existing semantic tokens rather than duplicating identical values. |
| **4. Mixed component namespaces** | Using `component.button.*` tokens on an `<input>`, or referencing `{component.input.*}` inside `textarea.json` | Keep every component bound strictly to its own `component.<name>.*` namespace or `semantic.*`. |
| **5. Ignoring dark mode** | Hardcoding `background: #FFFFFF` on an input or testing only `light-*` theme JSON | Consume `theme.semantic.*` / `theme.component.*` and verify both `light` and `dark` built theme outputs. |
| **6. Ignoring disabled/error states** | Styling only `default` and `hover`, or leaving placeholder colored with `text.tertiary` when disabled | Apply full state precedence (`disabled > error > success > hover > default`), including `disabled.placeholder` (`text.disabled`) and `text.error` messages. |
| **7. Treating token JSON as a component library** | Expecting `select.json` to render a dropdown menu or `textarea.json` to implement auto-resize | Implement DOM structure, interactive behavior, and ARIA in consumer code; bind only visual properties to tokens. |
| **8. Over-claiming accessibility compliance** | Reporting "WCAG 2.2 AA compliant" solely because `audit_theme_accessibility.py --strict` passed | Report automated contrast audit pass separately from untested manual keyboard, reflow, and screen-reader checks. |
| **9. Unnecessary visual effects** | Adding heavy drop-shadows, glassmorphism blur, or decorative gradients by default | Follow Modern Minimalist principles; add visual effects only with clear functional hierarchy and contrast validation. |
| **10. Inconsistent spacing** | Mixing arbitrary `13px`, `19px`, and `27px` gaps across sibling controls | Use `semantic.dimension.spacing.{inline,block,section,layout}` and `semantic.dimension.inset.*` consistently. |

---

## J. AI Agent Output Expectations

Every task completed by an AI coding agent using this Design System should demonstrate:

1. **Consistent visual hierarchy:** Clear separation of canvas, surfaces, typography scales, and action emphasis.
2. **Correct token consumption:** Verified `theme.component.*` and `theme.semantic.*` paths with zero invented names and zero direct primitive leaks.
3. **Responsive behavior:** Clean adaptation across narrow, medium, and wide viewports without unintended horizontal overflow.
4. **Accessible interactions:** Semantic HTML, keyboard usability, visible additive focus rings, proper form labels, and non-color error feedback.
5. **Theme compatibility:** Support for both `light` and `dark` resolved theme outputs (and selectable brand/neutral configurations).
6. **Minimal arbitrary values:** Hardcoded values limited strictly to unimplemented categories (e.g., breakpoints, shadows, layout widths) and explicitly documented.
7. **Clear design decisions:** Explicit summary of chosen theme combination, token mappings, and any justified deviations.
8. **Honest validation evidence:** Exact commands executed and observed outcomes, clearly distinguishing automated token checks from unexecuted manual browser/assistive-technology checks.

---

## Prompt-Ready Agent Instruction

Copy and adapt the block below into an AI coding agent's project instructions when working with this Design System. *(Note: `SKILL.md` and automated AI skill loading are **Planned / Not Implemented**; provide this instruction explicitly in your agent prompt or workspace rules.)*

```markdown
You are implementing UI or token changes using the Personal Design System.

Required reading (context-efficient):
- Read `docs/AI-AGENT-USAGE.md` first.
- Use `docs/TOKEN-REFERENCE.md` and `docs/USAGE-AND-THEME-GUIDE.md` to verify exact token paths and CLI commands.
- Read `tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md` before modifying any token JSON.
- Load only the specific `build/themes/<mode>-<category>-<palette>-<neutral>.json` file(s) required for the active theme.

Non-negotiable rules:
1. Respect `Primitive → Semantic → Component`. Never consume `primitive.*` directly in UI when a semantic or component token applies.
2. Never invent token names, component namespaces, or CLI flags. Only five component namespaces exist: `component.button` (41), `component.checkbox` (20), `component.input` (24), `component.select` (27), and `component.textarea` (24).
3. Treat token JSON files and generated CSS Custom Properties as declarative visual contracts, not ready-made UI components. This repository generates layered CSS Custom Properties in `build/css/` (npm export `@fawwazcode-git/personal-design-system/css`) and the consolidated DTCG Design Tokens JSON bundle in `build/tokens/tokens.json` (npm export `@fawwazcode-git/personal-design-system/tokens`); consume `--pds-semantic-*` / `--pds-component-*` CSS variables in web apps or read JSON tokens for cross-platform styling.
4. Enforce state precedence (`disabled > active > hover > default` for Button; `disabled > error > hover > default` per selection branch for Checkbox; `disabled > error > success > hover > default` for Input/Select/Textarea) with additive focus rings suppressed only when disabled.
5. Implement semantic HTML, keyboard navigation, visible focus, accessible labels/error associations (`semantic.color.text.error` on neutral surfaces), responsive layouts, and Light/Dark theme compatibility.
6. After token or theme edits in the repository, run the full validation and build pipeline (or `npm run validate`):
   - `python3 scripts/validate_primitives.py`
   - `python3 scripts/validate_components.py`
   - `python3 scripts/build_tokens.py`
   - `python3 scripts/build_theme.py --all`
   - `python3 scripts/audit_theme_accessibility.py --strict`
   - `python3 scripts/build_css.py`
   - `python3 scripts/validate_css.py`
7. Report exact validation results, clearly separate automated contrast checks from manual browser/assistive-tech checks, and explicitly justify any hardcoded values or deviations.
```
