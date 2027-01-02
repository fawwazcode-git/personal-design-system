# TOKEN REFERENCE
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Token Reference |
| Version | 0.3.0 |
| Status | Active MVP Reference |
| Last Updated | 2027-01-02 |
| Related Documents | [TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md), [USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md), [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md), [MASTER-SPECIFICATION.md](MASTER-SPECIFICATION.md) |
| Token Architecture | Primitive → Semantic → Component (with Composable Themes) |
| Source Format | DTCG Design Tokens Format Module 2025.10 (JSON) |

---

## 1. Purpose & Source of Truth

This document is the human-readable reference for all tokens currently implemented in the modular JSON source files under `tokens/`.

- **Authoritative Source of Truth:** The modular JSON files under `tokens/primitives/`, `tokens/semantic/`, `tokens/components/`, and `tokens/themes/` are authoritative. When verifying exact sRGB components or full brand palette definitions, inspect the JSON source files directly.
- **Declarative Boundary:** Token definitions are platform-agnostic visual contracts. They are **not** production UI components. Consolidated DTCG Design Tokens JSON (`build/tokens/tokens.json`, exported as `@fawwazcode-git/personal-design-system/tokens`), resolved per-theme JSON (`build/themes/*.json`), and layered CSS Custom Properties (`build/css/`) are generated distribution outputs derived from the modular `tokens/` sources; `TypeScript`/`Dart` transformers remain **Planned / Not Implemented**.
- **Lifecycle Status:**

| Status | Meaning |
|---|---|
| Active | Implemented in modular JSON and validated by repository scripts |
| Planned / Not Implemented | Conceptually defined in specification or foundations, not yet present in JSON or build scripts |
| Deprecated | Marked with `$deprecated` and scheduled for migration/removal |

---

## 2. Current Implementation Inventory (`414` Source Tokens)

| Layer | File | Logical Namespace | Token Count | Status |
|---|---|---|---:|---|
| **Primitive** | [tokens/primitives/color.json](../tokens/primitives/color.json) | `primitive.color` | 116 | Active |
| **Primitive** | [tokens/primitives/spacing.json](../tokens/primitives/spacing.json) | `primitive.spacing`, `primitive.radius` | 21 | Active |
| **Primitive** | [tokens/primitives/typography.json](../tokens/primitives/typography.json) | `primitive.typography` | 23 | Active |
| **Primitive Subtotal** | **3 files** | | **160** | |
| **Semantic** | [tokens/semantic/color.json](../tokens/semantic/color.json) | `semantic.color` | 70 | Active |
| **Semantic** | [tokens/semantic/dimension.json](../tokens/semantic/dimension.json) | `semantic.dimension` | 26 | Active |
| **Semantic** | [tokens/semantic/typography.json](../tokens/semantic/typography.json) | `semantic.typography` | 22 | Active |
| **Semantic Subtotal** | **3 files** | | **118** | |
| **Component** | [tokens/components/button.json](../tokens/components/button.json) | `component.button` | 41 | Active |
| **Component** | [tokens/components/checkbox.json](../tokens/components/checkbox.json) | `component.checkbox` | 20 | Active |
| **Component** | [tokens/components/input.json](../tokens/components/input.json) | `component.input` | 24 | Active |
| **Component** | [tokens/components/select.json](../tokens/components/select.json) | `component.select` | 27 | Active |
| **Component** | [tokens/components/textarea.json](../tokens/components/textarea.json) | `component.textarea` | 24 | Active |
| **Component Subtotal** | **5 files** | | **136** | |
| **Total Source Tokens** | **11 modular JSON files** | | **414** | **Active** |

Theme composition adds `2` modes × `20` brand palettes × `3` neutral profiles = **`120` supported theme combinations**, registered in [tokens/themes/themes.json](../tokens/themes/themes.json).

---

## 3. Primitive Color Tokens (`primitive.color` — `116` Tokens)

Source: [tokens/primitives/color.json](../tokens/primitives/color.json). Every color token uses the DTCG `color` structure (`colorSpace: "srgb"`, normalized `components`, and 6-digit `hex`).

### 3.1 Brand Palettes (`60` Tokens)

`primitive.color.brandPalettes.<category>.<palette>.<role>` defines `3` roles (`primary`, `secondary`, `accent`) for each of the `20` palettes across `6` categories:

| Category (`camelCase`) | Registered Palette IDs (`camelCase`) | Tokens |
|---|---|---:|
| `technologyCorporate` | `corporateBlue`, `cyberTech`, `modernSaas` | 9 |
| `natureSustainability` | `forestGreen`, `freshOrganic`, `earthyNatural` | 9 |
| `luxuryPremium` | `classicLuxury`, `modernLuxury`, `softLuxury` | 9 |
| `foodBeverage` | `coffeeWarm`, `freshNatural`, `modernPlayful`, `artisanRustic` | 12 |
| `creativeDigital` | `digitalViolet`, `vibrantCreative`, `modernGradient` | 9 |
| `minimalEditorial` | `pureMinimal`, `editorialClassic`, `warmMinimal`, `monochrome` | 12 |

Refer to [tokens/primitives/color.json](../tokens/primitives/color.json) for exact sRGB and HEX values of all 60 brand palette tokens, and [tokens/themes/configurations/brand-palettes.json](../tokens/themes/configurations/brand-palettes.json) for palette configuration references.

### 3.2 Neutral Profiles (`36` Tokens)

`primitive.color.neutralProfiles.<profile>.<step>` defines `12` neutral steps for each of the `3` profiles (including `neutral800`, `neutral600`, and `neutral400` added for WCAG 2.2 AA contrast across Light and Dark modes):

| Step (`camelCase`) | `pureNeutral` | `coolNeutral` | `warmNeutral` |
|---|---|---|---|
| `neutral950` | `#0A0A0A` | `#0B1120` | `#1C1917` |
| `neutral900` | `#171717` | `#111827` | `#292524` |
| `neutral800` | `#303030` | `#263244` | `#3B3530` |
| `neutral700` | `#404040` | `#374151` | `#57534E` |
| `neutral600` | `#525252` | `#4B5563` | `#625B56` |
| `neutral500` | `#737373` | `#6B7280` | `#78716C` |
| `neutral400` | `#8A8A8A` | `#7C8A9A` | `#918A84` |
| `neutral300` | `#D4D4D4` | `#CBD5E1` | `#D6D3D1` |
| `neutral200` | `#E5E5E5` | `#E2E8F0` | `#E7E5E4` |
| `neutral100` | `#F5F5F5` | `#F1F5F9` | `#F5F5F4` |
| `neutral50` | `#FAFAFA` | `#F8FAFC` | `#FAFAF9` |
| `white` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |

### 3.3 Status Color Families (`20` Tokens)

`primitive.color.<family>.<scale>` defines `5` scales (`scale50`, `scale200`, `scale400`, `scale600`, `scale800`) for each of the `4` status families. Status families are independent of brand palette selection.

| Family | `scale50` | `scale200` | `scale400` | `scale600` | `scale800` |
|---|---|---|---|---|---|
| `green` | `#F0FDF4` | `#BBF7D0` | `#4B9467` | `#15803D` | `#166534` |
| `red` | `#FEF2F2` | `#FECACA` | `#C56666` | `#DC2626` | `#991B1B` |
| `amber` | `#FFFBEB` | `#FDE68A` | `#B67938` | `#D97706` | `#92400E` |
| `blue` | `#EFF6FF` | `#BFDBFE` | `#6180D0` | `#2563EB` | `#1E40AF` |

---

## 4. Primitive Spacing & Radius Tokens (`21` Tokens)

Source: [tokens/primitives/spacing.json](../tokens/primitives/spacing.json) (all tokens inherit `$type: "dimension"` with `unit: "px"`).

### 4.1 Spacing (`primitive.spacing` — `13` Tokens)

| Token | Value | Token | Value |
|---|---:|---|---:|
| `none` | `0px` | `xxl` | `32px` |
| `xxs` | `2px` | `xxxl` | `40px` |
| `xs` | `4px` | `xxxxl` | `48px` |
| `sm` | `8px` | `xxxxxl` | `64px` |
| `md` | `12px` | `xxxxxxl` | `80px` |
| `lg` | `16px` | `xxxxxxxl` | `96px` |
| `xl` | `24px` | | |

### 4.2 Radius (`primitive.radius` — `8` Tokens)

| Token | Value | Token | Value |
|---|---:|---|---:|
| `none` | `0px` | `lg` | `12px` |
| `xs` | `2px` | `xl` | `16px` |
| `sm` | `4px` | `xxl` | `24px` |
| `md` | `8px` | `full` | `9999px` |

---

## 5. Primitive Typography Tokens (`primitive.typography` — `23` Tokens)

Source: [tokens/primitives/typography.json](../tokens/primitives/typography.json).

| Group | `$type` | Count | Implemented Tokens & Values |
|---|---|---:|---|
| `fontFamily` | `fontFamily` | 3 | `sans`: `["Inter", "Arial", "sans-serif"]`; `serif`: `["Georgia", "Times New Roman", "serif"]`; `mono`: `["SFMono-Regular", "Consolas", "Liberation Mono", "monospace"]` |
| `fontWeight` | `fontWeight` | 4 | `regular`: `400`, `medium`: `500`, `semibold`: `600`, `bold`: `700` *(weight `800` is not implemented in v1)* |
| `fontSize` | `dimension` | 9 | `xs`: `0.75rem`, `sm`: `0.875rem`, `md`: `1rem`, `lg`: `1.125rem`, `xl`: `1.25rem`, `xxl`: `1.5rem`, `xxxl`: `1.875rem`, `xxxxl`: `2.25rem`, `xxxxxl`: `3rem` |
| `lineHeight` | `number` | 4 | `tight`: `1.2`, `snug`: `1.35`, `normal`: `1.5`, `relaxed`: `1.65` |
| `letterSpacing` | `dimension` | 3 | `tight`: `-0.025rem`, `normal`: `0rem`, `wide`: `0.025rem` |

---

## 6. Semantic Color Tokens (`semantic.color` — `70` Tokens)

Source foundation: [tokens/semantic/color.json](../tokens/semantic/color.json). Mode mappings: [tokens/themes/modes/light.json](../tokens/themes/modes/light.json) and [tokens/themes/modes/dark.json](../tokens/themes/modes/dark.json). Neutral profile references resolve to the active neutral profile during theme composition in [scripts/build_theme.py](../scripts/build_theme.py).

| Group | Count | Roles (`camelCase`) | Light Mapping | Dark Mapping |
|---|---:|---|---|---|
| `text` | 6 | `primary`, `secondary`, `tertiary`, `inverse`, `disabled`, `error` | `neutral900`, `neutral700`, `neutral600`, `white`, `neutral500`, `red.scale800` | `neutral50`, `neutral300`, `neutral300`, `neutral900`, `neutral500`, `red.scale200` |
| `surface` | 5 | `canvas`, `default`, `subtle`, `muted`, `inverse` | `white`, `white`, `neutral50`, `neutral100`, `neutral900` | `neutral950`, `neutral900`, `neutral900`, `neutral800`, `white` |
| `border` | 4 | `default`, `subtle`, `strong`, `disabled` | `neutral400`, `neutral200`, `neutral500`, `neutral200` | `neutral400`, `neutral700`, `neutral300`, `neutral700` |
| `focus` | 2 | `ring`, `offset` | `blue.scale600`, `white` | `blue.scale400`, `neutral950` |
| `action` | 37 | `primary` (10), `secondary` (10), `tertiary` (7), `destructive` (10) | Foundation defaults + `light.json` + brand palette binding (`apply_brand()`) | Foundation defaults + `dark.json` overrides + mode-aware brand binding (`apply_brand()`) |
| `success` | 4 | `default`, `background`, `foreground`, `border` | `green.scale600`, `scale50`, `scale800`, `scale400` | Same as foundation |
| `error` | 4 | `default`, `background`, `foreground`, `border` | `red.scale600`, `scale50`, `scale800`, `scale400` | Same as foundation |
| `warning` | 4 | `default`, `background`, `foreground`, `border` | `amber.scale600`, `scale50`, `scale800`, `scale400` | Same as foundation |
| `info` | 4 | `default`, `background`, `foreground`, `border` | `blue.scale600`, `scale50`, `scale800`, `scale400` | `default` overridden to `blue.scale400`; `background`/`foreground`/`border` unchanged |

### Key Naming & Role Clarifications

- **No kebab-case names in JSON:** All semantic paths use `camelCase` dot hierarchy (e.g., `semantic.color.text.primary`, `semantic.color.border.default`, `semantic.color.focus.ring`). Legacy conceptual names `text-link`, `border-focus`, and `border-error` are **not** implemented in `semantic.color`; focus tokens live under `semantic.color.focus.*` and error borders live under `semantic.color.error.border`.
- **`semantic.color.text.error` vs `semantic.color.error.foreground`:**
  - `semantic.color.text.error` (`red.scale800` in Light, `red.scale200` in Dark) is dedicated to error messages rendered directly on neutral surfaces (`surface.canvas`, `surface.default`, `surface.subtle`, `surface.muted`). It passes WCAG 2.2 AA `4.5:1` across all `480/480` theme-surface pairs.
  - `semantic.color.error.foreground` (`red.scale800`) remains unchanged and is reserved specifically for readable text rendered on `semantic.color.error.background` (`red.scale50`).

---

## 7. Semantic Dimension Tokens (`semantic.dimension` — `26` Tokens)

Source: [tokens/semantic/dimension.json](../tokens/semantic/dimension.json) (all tokens inherit `$type: "dimension"`).

| Group | Count | Mappings to Primitive Tokens |
|---|---:|---|
| `spacing.inline` | 3 | `compact` → `spacing.xs` (`4px`), `default` → `spacing.sm` (`8px`), `comfortable` → `spacing.md` (`12px`) |
| `spacing.block` | 3 | `compact` → `spacing.sm` (`8px`), `default` → `spacing.md` (`12px`), `comfortable` → `spacing.lg` (`16px`) |
| `spacing.section` | 3 | `compact` → `spacing.xl` (`24px`), `default` → `spacing.xxxl` (`40px`), `spacious` → `spacing.xxxxl` (`48px`) |
| `spacing.layout` | 2 | `pageGutter` → `spacing.xl` (`24px`), `contentGap` → `spacing.xxl` (`32px`) |
| `radius` | 7 | `none` (`0px`), `subtle` → `radius.xs` (`2px`), `small` → `radius.sm` (`4px`), `medium` → `radius.md` (`8px`), `large` → `radius.lg` (`12px`), `extraLarge` → `radius.xl` (`16px`), `full` (`9999px`) |
| `inset` | 4 | `compact` → `spacing.xs` (`4px`), `default` → `spacing.sm` (`8px`), `comfortable` → `spacing.md` (`12px`), `spacious` → `spacing.lg` (`16px`) |
| `borderWidth` | 2 | `none` → `spacing.none` (`0px`), `default` → `spacing.xxs` (`2px`) |
| `focus` | 2 | `ringWidth` → `spacing.xxs` (`2px`), `ringOffset` → `spacing.xxs` (`2px`) |

---

## 8. Semantic Typography Tokens (`semantic.typography` — `22` Tokens)

Source: [tokens/semantic/typography.json](../tokens/semantic/typography.json).

| Group | `$type` | Count | Mappings to `primitive.typography.*` |
|---|---|---:|---|
| `fontFamily` | `fontFamily` | 3 | `body` → `sans`, `heading` → `sans`, `code` → `mono` |
| `fontSize` | `dimension` | 8 | `caption` → `xs`, `bodySmall` → `sm`, `body` → `md`, `bodyLarge` → `lg`, `headingSmall` → `xl`, `headingMedium` → `xxl`, `headingLarge` → `xxxl`, `display` → `xxxxl` |
| `fontWeight` | `fontWeight` | 4 | `regular` → `regular`, `medium` → `medium`, `semibold` → `semibold`, `bold` → `bold` |
| `lineHeight` | `number` | 4 | `compact` → `tight` (`1.2`), `heading` → `snug` (`1.35`), `body` → `normal` (`1.5`), `relaxed` → `relaxed` (`1.65`) |
| `letterSpacing` | `dimension` | 3 | `tight` → `tight` (`-0.025rem`), `normal` → `normal` (`0rem`), `wide` → `wide` (`0.025rem`) |

---

## 9. Component Tokens (`component.*` — `136` Tokens across `5` Components)

Every component token `$value` must be a single `{semantic.*}` curly-brace reference (`{primitive.*}`, `{component.*}`, `{theme.*}`, and raw literals are rejected by [scripts/validate_components.py](../scripts/validate_components.py)).

| Namespace | File | Tokens | Group Breakdown | Highlights |
|---|---|---:|---|---|
| `component.button` | [tokens/components/button.json](../tokens/components/button.json) | 41 | `base` (12), `variant.primary` (11), `variant.secondary` (11), `variant.tertiary` (7) | Sparse interaction states (`default`, `hover`, `active`, `disabled`); additive `base.state.focus`; borderless `tertiary` |
| `component.checkbox` | [tokens/components/checkbox.json](../tokens/components/checkbox.json) | 20 | `base` (4), `state` (15: `unchecked` 5, `checked` 8, `focus` 2), `validation` (1) | Single binary checkbox control (`radius.small` `4px`); brand-aware `checked` via `action.primary.*`; sparse `hover` & `error.border`; additive `focus` |
| `component.input` | [tokens/components/input.json](../tokens/components/input.json) | 24 | `base` (11), `state` (11), `validation` (2) | Single-line text input (`padding.vertical` → `inset.default`); sparse `hover`/`error`/`success` border overrides; additive `focus`; `disabled.placeholder` → `text.disabled` |
| `component.select` | [tokens/components/select.json](../tokens/components/select.json) | 27 | `base` (12), `state` (13), `validation` (2) | Trigger-focused single-select; adds `base.indicatorGap`, `state.default.indicator`, and `state.disabled.indicator` (`text.disabled`) |
| `component.textarea` | [tokens/components/textarea.json](../tokens/components/textarea.json) | 24 | `base` (11), `state` (11), `validation` (2) | Multiline text input (`padding.vertical` → `inset.comfortable`, `lineHeight` → `lineHeight.body`); independent `{semantic.*}` references |

For complete per-token component mappings and consumer UI state precedence contracts (`disabled > error > success > hover > default` and additive focus rings), see [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) §3.3.1 and [docs/USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md) §9–§11.

---

## 10. Theme System, Validation & Build Outputs

- **Registry & Default:** [tokens/themes/themes.json](../tokens/themes/themes.json) registers all `120` combinations (`2` modes × `20` brand palettes × `3` neutral profiles) and holds the sole default configuration (`theme.registry.default`: `light` / `technologyCorporate.corporateBlue` / `pureNeutral`).
- **Validators:**
  - [scripts/validate_primitives.py](../scripts/validate_primitives.py) validates all `160` Primitive tokens.
  - [scripts/validate_components.py](../scripts/validate_components.py) validates all `136` Component tokens.
- **Consolidated Tokens Builder:** [scripts/build_tokens.py](../scripts/build_tokens.py) deterministically merges the `11` authoritative modular source files into `build/tokens/tokens.json` (`primitive`, `semantic`, `component` roots; `414` tokens: `160` primitive, `118` semantic, `136` component; `254` curly-brace aliases preserved unchanged; `120` theme configurations excluded), distributed via the `@fawwazcode-git/personal-design-system/tokens` (`./tokens`) package export.
- **Theme Builder:** [scripts/build_theme.py](../scripts/build_theme.py) composes themes deterministically and resolves implemented component tokens read-only into `build/themes/<mode>-<category>-<palette>-<neutral>.json` (`schemaVersion: "1.0.0"`).
- **CSS Distribution Builder & Validator:** [scripts/build_css.py](../scripts/build_css.py) generates `38` layered CSS files (`build/css/`, `cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`) covering all `120` themes; [scripts/validate_css.py](../scripts/validate_css.py) verifies syntax, `@layer` order, `160/160` primitive parity, and `30,480/30,480` theme parity.
- **Accessibility Auditor:** [scripts/audit_theme_accessibility.py](../scripts/audit_theme_accessibility.py) (`--strict`) audits WCAG 2.2 AA contrast across all `120` themes (`14,880` total pairs; `10,920` required pairs) and writes reports to `build/reports/accessibility-audit.{json,md}`.

---

## 11. Naming & Reference Conventions

- **JSON Property Naming:** Strict `camelCase` across all layers (`primitive`, `semantic`, `component`, `theme`), enforced by automated validators (`VAL-006`).
- **Reference Syntax (Implemented):** Curly-brace logical-path aliases such as `{primitive.color.green.scale600}` and `{semantic.color.text.primary}`.
- **JSON Pointer (`$ref`) Syntax:** **Planned / Not Implemented** in current scripts.
- **CSS Custom Property Output Naming (Implemented via `scripts/build_css.py`):** Deterministic `camelCase` → `kebab-case` mapping with explicit layer prefixes: `--pds-semantic-<kebab-path>` (public semantic), `--pds-component-<kebab-path>` (public component `var()` alias), and `--pds-internal-primitive-<kebab-path>` (opt-in internal `primitives.css`). See [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md) for the complete generated catalog of all `254` public CSS variables (`118` semantic + `136` component).
- **Additional Platform Output Naming (`TypeScript`, `Dart`):** **Planned / Not Implemented**.

---

## 12. Implemented vs. Planned Capabilities

| Capability | Status | Notes |
|---|---|---|
| Primitive Color (`116`), Spacing/Radius (`21`), Typography (`23`) | **Active** | Validated by `scripts/validate_primitives.py` |
| Semantic Color (`70`), Dimension (`26`), Typography (`22`) | **Active** | Verified during theme build and component validation |
| Component Tokens: Button (`41`), Checkbox (`20`), Input (`24`), Select (`27`), Textarea (`24`) | **Active** | Validated by `scripts/validate_components.py` and resolved across `120` themes |
| 120-Combination JSON Theme Builder (`build/themes/*.json`) | **Active** | Deterministic atomic build via `scripts/build_theme.py` |
| Automated WCAG 2.2 AA Contrast Audit (`120` themes) | **Active** | `scripts/audit_theme_accessibility.py --strict` |
| Shadow, Elevation, Opacity, Overlay, Blur, Motion JSON Tokens | **Planned / Not Implemented** | Conceptual guidelines in `foundations/visual-effects/` |
| Layout, Container, Grid, Breakpoint, Icon Size JSON Tokens | **Planned / Not Implemented** | Conceptual guidelines in `foundations/layout-grid/` and `foundations/responsive/` |
| Layered CSS Custom Properties Distribution (`build/css/`, `38` files, `120` themes) | **Active** | `scripts/build_css.py` + `scripts/validate_css.py` (`30,480/30,480` parity PASS) |
| Consolidated Design Tokens JSON Bundle (`build/tokens/tokens.json`) | **Active** | `scripts/build_tokens.py` (`414` tokens under `primitive`, `semantic`, `component`; `254` aliases preserved; `120` themes excluded; exported via `./tokens`) |
| Additional Platform Transformers (`TypeScript`, `Dart`) | **Planned / Not Implemented** | Current generated outputs are consolidated DTCG JSON, per-theme resolved JSON, and layered CSS |
| JSON Pointer (`$ref`) & DTCG Resolver Module 2025.10 Document | **Planned / Not Implemented** | Current builder uses curly-brace aliases and `tokens/themes/themes.json` |
| Production UI Framework Components & Manual Assistive-Tech Audit | **Planned / Not Implemented** | Responsibility of consumer applications / future UI packages |
