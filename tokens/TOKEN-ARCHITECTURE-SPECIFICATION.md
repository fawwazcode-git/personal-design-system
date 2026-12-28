
# TOKEN ARCHITECTURE SPECIFICATION

| Property | Value |
|---|---|
| Document ID | TOK-ARCH-001 |
| Version | 0.1.0 |
| Status | Draft |
| Decision Status | Approved Draft |
| Last Updated | 2026-12-28 |
| Format | JSON |
| Architecture | Platform-Agnostic |

---

## 1. Purpose

This document defines the architecture, organization, naming conventions, reference system, metadata, validation rules, versioning, and governance of the Personal Design System token system.

The token architecture serves as the machine-readable foundation for design decisions.

It must support:
- AI-assisted design generation.
- Consistent design implementation.
- Multi-platform compatibility.
- Reusable design values.
- Automated validation.
- Future expansion.

## 2. Core Principles

The token system follows these principles:

1. JSON is the primary source of truth.
2. Token architecture must remain platform-agnostic.
3. Token definitions must be reusable and consistent.
4. Semantic meaning must be separated from raw values.
5. References must be explicit and traceable.
6. Invalid or circular references are prohibited.
7. Accessibility and quality take priority over visual preference.
8. All changes must follow governance rules.

## 3. Token Architecture

The architecture consists of four logical layers.

### 3.1 Primitive Tokens

Primitive tokens contain raw design values without semantic meaning.

Examples:
- Raw colors.
- Base spacing values.
- Font families.
- Font weights.
- Radius values.
- Shadow values.

Example:

```json
{
  "primitive": {
    "color": {
      "blue500": {
        "$value": {
          "colorSpace": "srgb",
          "components": [0.231373, 0.509804, 0.964706],
          "hex": "#3B82F6"
        },
        "$type": "color"
      },
      "gray900": {
        "$value": {
          "colorSpace": "srgb",
          "components": [0.066667, 0.094118, 0.152941],
          "hex": "#111827"
        },
        "$type": "color"
      }
    }
  }
}
```

### 3.2 Semantic Tokens

Semantic tokens describe the purpose of a design value.

Examples:
- Primary text.
- Secondary text.
- Background surface.
- Primary action.
- Border default.

Example:

```json
{
  "semantic": {
    "color": {
      "textPrimary": {
        "$value": "{primitive.color.gray900}",
        "$type": "color"
      },
      "actionPrimary": {
        "$value": "{primitive.color.blue500}",
        "$type": "color"
      }
    }
  }
}
```

> **Note:** The examples in Sections 3.1 and 3.2 are illustrative architecture examples. They do not represent the exact token paths currently implemented in the JSON files. Refer to Section 3.2.1 for the current implementation structure and actual token paths.

### 3.2.1 Current Color Token Implementation

The current JSON implementation uses the Primitive → Semantic architecture defined in this specification.

Physical file organization:

- `tokens/primitives/color.json`
- `tokens/semantic/color.json`

Logical Primitive namespace:

`primitive.color`

The current Primitive Color implementation contains 116 tokens:

| Group | Structure | Token Count |
|---|---|---:|
| Brand palettes | `brandPalettes` | 60 |
| Neutral profiles | `neutralProfiles` | 36 |
| Status color families | `green`, `red`, `amber`, `blue` | 20 |
| **Total** | | **116** |

Status color families use five scales:

- `scale50`
- `scale200`
- `scale400`
- `scale600`
- `scale800`

Example logical paths:

- `primitive.color.brandPalettes`
- `primitive.color.neutralProfiles`
- `primitive.color.green.scale600`
- `primitive.color.red.scale600`
- `primitive.color.amber.scale600`
- `primitive.color.blue.scale600`

Logical Semantic namespace:

`semantic.color`

The current Semantic Color implementation contains 70 tokens:

| Group | Structure | Token Count |
|---|---|---:|
| Text | `text` | 6 |
| Surface | `surface` | 5 |
| Border | `border` | 4 |
| Focus | `focus` | 2 |
| Action | `action` | 37 |
| Status | `success`, `error`, `warning`, `info` | 16 |
| **Total** | | **70** |

Example logical paths:

- `semantic.color.text.error`
- `semantic.color.success.default`
- `semantic.color.error.default`
- `semantic.color.warning.default`
- `semantic.color.info.default`

Error text on neutral surfaces (`semantic.color.text.error`):

- **Purpose:** Mode-aware error text displayed directly on neutral surfaces (`surface.canvas`, `surface.default`, `surface.subtle`, and `surface.muted`).
- **Light mode mapping (`tokens/semantic/color.json` and `tokens/themes/modes/light.json`):** `{primitive.color.red.scale800}`.
- **Dark mode override (`tokens/themes/modes/dark.json`):** `{primitive.color.red.scale200}`.
- **Role separation:** `semantic.color.error.foreground` remains unchanged and is reserved for readable error text paired with `semantic.color.error.background`; `semantic.color.text.error` is dedicated to error text displayed on neutral surfaces.
- **Accessibility validation:** `semantic.color.text.error` is audited against `surface.canvas`, `surface.default`, `surface.subtle`, and `surface.muted` using the WCAG 2.2 SC 1.4.3 normal text minimum threshold (`4.5:1`), passing `480/480` contrast pairs across all `120/120` theme combinations without altering `semantic.color.error.foreground`.

Semantic tokens reference Primitive tokens through aliases. Status color families are independent Primitive values and must not depend on brand palette selections.

Implementation counts describe the current JSON files, not the completion of the entire token architecture.

### 3.2.2 Current Primitive Spacing, Primitive Typography, and Semantic Layer Inventory

#### Primitive Spacing & Radius Implementation

Physical file organization:

- `tokens/primitives/spacing.json`

Logical Primitive namespaces:

- `primitive.spacing` (`13` tokens: `none`, `xxs`, `xs`, `sm`, `md`, `lg`, `xl`, `xxl`, `xxxl`, `xxxxl`, `xxxxxl`, `xxxxxxl`, `xxxxxxxl`; `0px`–`96px`)
- `primitive.radius` (`8` tokens: `none`, `xs`, `sm`, `md`, `lg`, `xl`, `xxl`, `full`; `0px`–`9999px`)

The current `tokens/primitives/spacing.json` file contains **21 tokens**, all inheriting group-level `$type: "dimension"` with `unit: "px"`.

#### Primitive Typography Implementation

Physical file organization:

- `tokens/primitives/typography.json`

Logical Primitive namespace:

`primitive.typography`

The current Primitive Typography implementation contains **23 tokens**:

| Group | `$type` | Token Count |
|---|---|---:|
| Font family (`sans`, `serif`, `mono`) | `fontFamily` | 3 |
| Font weight (`regular`, `medium`, `semibold`, `bold`) | `fontWeight` | 4 |
| Font size (`xs`–`xxxxxl`, `rem`) | `dimension` | 9 |
| Line height (`tight`, `snug`, `normal`, `relaxed`) | `number` | 4 |
| Letter spacing (`tight`, `normal`, `wide`, `rem`) | `dimension` | 3 |
| **Total** | | **23** |

Current Primitive Token layer inventory totals **160 tokens**:

| Primitive Namespace(s) | Physical File | Token Count |
|---|---|---:|
| `primitive.color` | `tokens/primitives/color.json` | 116 |
| `primitive.spacing`, `primitive.radius` | `tokens/primitives/spacing.json` | 21 |
| `primitive.typography` | `tokens/primitives/typography.json` | 23 |
| **Total Primitive Tokens** | | **160** |

#### Semantic Dimension Implementation

Physical file organization:

- `tokens/semantic/dimension.json`

Logical Semantic namespace:

`semantic.dimension`

The current Semantic Dimension implementation contains 26 tokens:

| Group | Structure | Token Count |
|---|---|---:|
| Spacing | `spacing` (`inline`, `block`, `section`, `layout`) | 11 |
| Radius | `radius` | 7 |
| Inset | `inset` (`compact`, `default`, `comfortable`, `spacious`) | 4 |
| Border width | `borderWidth` (`none`, `default`) | 2 |
| Focus | `focus` (`ringWidth`, `ringOffset`) | 2 |
| **Total** | | **26** |

All Semantic Dimension tokens reference Primitive dimension tokens in `tokens/primitives/spacing.json` through `{primitive.*}` aliases and inherit group-level `$type: "dimension"`.

Current Semantic Token layer inventory totals **118 tokens**:

| Semantic Namespace | Physical File | Token Count |
|---|---|---:|
| `semantic.color` | `tokens/semantic/color.json` | 70 |
| `semantic.dimension` | `tokens/semantic/dimension.json` | 26 |
| `semantic.typography` | `tokens/semantic/typography.json` | 22 |
| **Total Semantic Tokens** | | **118** |

Across all three source layers, the current repository implements **414 source tokens** (`160` Primitive + `118` Semantic + `136` Component).

### 3.3 Component Tokens

Component tokens define values associated with specific UI components.

Examples:
- Primary button background.
- Card background.
- Input border.
- Navigation item text.

Component tokens should reference semantic tokens rather than directly referencing primitive values.

Example:

```json
{
  "component": {
    "button": {
      "primary": {
        "background": {
          "$value": "{semantic.color.actionPrimary}",
          "$type": "color"
        }
      }
    }
  }
}
```

> **Note:** The example above is illustrative. Refer to Section 3.3.1 for the implemented Component Token structure and actual token paths.

#### 3.3.1 Current Component Token Implementation

The Component Token layer currently implements **Button v1** (`41` tokens), **Checkbox v1** (`20` tokens), **Input v1** (`24` tokens), **Select v1** (`27` tokens), and **Textarea v1** (`24` tokens), totaling **136 Component tokens** across **5 components**. These JSON token definitions are declarative visual contracts and are **not** production UI components (runtime rendering, DOM semantics, and interactive behavior remain the responsibility of consumer applications).

##### Button v1

Physical file organization:

- `tokens/components/button.json`

Logical Component namespace:

`component.button`

The current Button v1 implementation contains 41 tokens:

| Group | Structure | Token Count |
|---|---|---:|
| Shared base | `component.button.base` (`radius`, `padding`, `focusRingWidth`, `focusRingOffset`, `typography`, `state.focus`) | 12 |
| Primary variant | `component.button.variant.primary` (`borderWidth` + sparse states `default`, `hover`, `active`, `disabled`) | 11 |
| Secondary variant | `component.button.variant.secondary` (`borderWidth` + sparse states `default`, `hover`, `active`, `disabled`) | 11 |
| Tertiary variant | `component.button.variant.tertiary` (sparse states `default`, `hover`, `active`, `disabled`; borderless) | 7 |
| **Total** | | **41** |

##### Input v1 (Single-Line Text Input)

Physical file organization:

- `tokens/components/input.json`

Logical Component namespace:

`component.input`

The current Input v1 implementation contains 24 tokens across three top-level groups (`base`, `state`, and `validation`):

| Group | Structure | Token Count |
|---|---|---:|
| Shared base | `component.input.base` (`radius`, `borderWidth`, `padding.{horizontal, vertical}`, `focusRingWidth`, `focusRingOffset`, `typography.{fontFamily, fontSize, fontWeight, lineHeight, letterSpacing}`) | 11 |
| Interaction states | `component.input.state` (`$type: "color"`: `default.{background, text, placeholder, border}`, sparse `hover.{border}`, additive `focus.{ring, offset}`, `disabled.{background, text, placeholder, border}`) | 11 |
| Validation states | `component.input.validation` (`$type: "color"`: sparse `error.{border}`, `success.{border}`) | 2 |
| **Total** | | **24** |

Semantic references used by `component.input`:

- **Base (`11` tokens):**
  - `base.radius` → `{semantic.dimension.radius.medium}`
  - `base.borderWidth` → `{semantic.dimension.borderWidth.default}`
  - `base.padding.horizontal` → `{semantic.dimension.inset.comfortable}`
  - `base.padding.vertical` → `{semantic.dimension.inset.default}`
  - `base.focusRingWidth` → `{semantic.dimension.focus.ringWidth}`
  - `base.focusRingOffset` → `{semantic.dimension.focus.ringOffset}`
  - `base.typography.fontFamily` → `{semantic.typography.fontFamily.body}`
  - `base.typography.fontSize` → `{semantic.typography.fontSize.body}`
  - `base.typography.fontWeight` → `{semantic.typography.fontWeight.regular}`
  - `base.typography.lineHeight` → `{semantic.typography.lineHeight.body}`
  - `base.typography.letterSpacing` → `{semantic.typography.letterSpacing.normal}`
- **Interaction states (`11` tokens):**
  - `state.default.{background, text, placeholder, border}` → `{semantic.color.surface.default}`, `{semantic.color.text.primary}`, `{semantic.color.text.tertiary}`, `{semantic.color.border.default}`
  - `state.hover.border` → `{semantic.color.border.strong}` *(sparse override: hover modifies border only)*
  - `state.focus.{ring, offset}` → `{semantic.color.focus.ring}`, `{semantic.color.focus.offset}` *(additive focus indicator)*
  - `state.disabled.{background, text, placeholder, border}` → `{semantic.color.surface.muted}`, `{semantic.color.text.disabled}`, `{semantic.color.text.disabled}`, `{semantic.color.border.disabled}` *(disabled placeholder explicitly uses `semantic.color.text.disabled`)*
- **Validation states (`2` tokens):**
  - `validation.error.border` → `{semantic.color.error.border}` *(sparse override: border only; does not change text or background)*
  - `validation.success.border` → `{semantic.color.success.border}` *(sparse override: border only; does not change text or background)*

Input v1 state precedence contract for UI consumers:

- Consumer UI border precedence: `disabled > error > success > hover > default` (`disabled` overrides all interaction and validation states; `error` takes precedence over `success`).
- Focus indicator (`state.focus.ring` and `state.focus.offset`) is additive and remains visible during `error` and `success` states, suppressed only when `disabled`.
- **Boundary note:** Component token JSON definitions are declarative; runtime interaction handling and state precedence evaluation are the responsibility of UI consumers and are not executed or runtime-tested by the token builder.

##### Select v1 (Trigger-Focused Single-Selection Select)

Physical file organization:

- `tokens/components/select.json`

Logical Component namespace:

`component.select`

The current Select v1 implementation contains 27 tokens across three top-level groups (`base`, `state`, and `validation`):

| Group | Structure | Token Count |
|---|---|---:|
| Shared base | `component.select.base` (`radius`, `borderWidth`, `padding.{horizontal, vertical}`, `indicatorGap`, `focusRingWidth`, `focusRingOffset`, `typography.{fontFamily, fontSize, fontWeight, lineHeight, letterSpacing}`) | 12 |
| Interaction states | `component.select.state` (`$type: "color"`: `default.{background, text, placeholder, border, indicator}`, sparse `hover.{border}`, additive `focus.{ring, offset}`, `disabled.{background, text, placeholder, border, indicator}`) | 13 |
| Validation states | `component.select.validation` (`$type: "color"`: sparse `error.{border}`, `success.{border}`) | 2 |
| **Total** | | **27** |

Semantic references used by `component.select`:

- **Base (`12` tokens):**
  - `base.radius` → `{semantic.dimension.radius.medium}`
  - `base.borderWidth` → `{semantic.dimension.borderWidth.default}`
  - `base.padding.horizontal` → `{semantic.dimension.inset.comfortable}`
  - `base.padding.vertical` → `{semantic.dimension.inset.default}`
  - `base.indicatorGap` → `{semantic.dimension.spacing.inline.default}`
  - `base.focusRingWidth` → `{semantic.dimension.focus.ringWidth}`
  - `base.focusRingOffset` → `{semantic.dimension.focus.ringOffset}`
  - `base.typography.fontFamily` → `{semantic.typography.fontFamily.body}`
  - `base.typography.fontSize` → `{semantic.typography.fontSize.body}`
  - `base.typography.fontWeight` → `{semantic.typography.fontWeight.regular}`
  - `base.typography.lineHeight` → `{semantic.typography.lineHeight.body}`
  - `base.typography.letterSpacing` → `{semantic.typography.letterSpacing.normal}`
- **Interaction states (`13` tokens):**
  - `state.default.{background, text, placeholder, border, indicator}` → `{semantic.color.surface.default}`, `{semantic.color.text.primary}`, `{semantic.color.text.tertiary}`, `{semantic.color.border.default}`, `{semantic.color.text.secondary}`
  - `state.hover.border` → `{semantic.color.border.strong}` *(sparse override: hover modifies border only)*
  - `state.focus.{ring, offset}` → `{semantic.color.focus.ring}`, `{semantic.color.focus.offset}` *(additive focus indicator)*
  - `state.disabled.{background, text, placeholder, border, indicator}` → `{semantic.color.surface.muted}`, `{semantic.color.text.disabled}`, `{semantic.color.text.disabled}`, `{semantic.color.border.disabled}`, `{semantic.color.text.disabled}` *(disabled placeholder and chevron indicator explicitly use `semantic.color.text.disabled`)*
- **Validation states (`2` tokens):**
  - `validation.error.border` → `{semantic.color.error.border}` *(sparse override: border only; does not change text or background)*
  - `validation.success.border` → `{semantic.color.success.border}` *(sparse override: border only; does not change text or background)*

Select v1 scope boundaries and consumer UI contract:

- **Scope:** Trigger-focused single-selection control with placeholder, trailing chevron indicator, interaction states (`default`, `hover`, `focus`, `disabled`), and validation states (`error`, `success`). Complex custom dropdown menus, multi-select, searchable select, and grouped options are out of scope for Select v1.
- **Consumer UI precedence:** Border precedence follows `disabled > error > success > hover > default`, while `state.focus.{ring, offset}` is additive (visible during `error` and `success`, suppressed when `disabled`).
- **Boundary note:** Dropdown open/close behavior, keyboard navigation, option selection, and runtime state precedence are the responsibility of UI consumers and are not executed or runtime-tested by the token builder.

##### Textarea v1 (Multiline Text Input)

Physical file organization:

- `tokens/components/textarea.json`

Logical Component namespace:

`component.textarea`

The current Textarea v1 implementation contains 24 tokens across three top-level groups (`base`, `state`, and `validation`):

| Group | Structure | Token Count |
|---|---|---:|
| Shared base | `component.textarea.base` (`radius`, `borderWidth`, `padding.{horizontal, vertical}`, `focusRingWidth`, `focusRingOffset`, `typography.{fontFamily, fontSize, fontWeight, lineHeight, letterSpacing}`) | 11 |
| Interaction states | `component.textarea.state` (`$type: "color"`: `default.{background, text, placeholder, border}`, sparse `hover.{border}`, additive `focus.{ring, offset}`, `disabled.{background, text, placeholder, border}`) | 11 |
| Validation states | `component.textarea.validation` (`$type: "color"`: sparse `error.{border}`, `success.{border}`) | 2 |
| **Total** | | **24** |

Semantic references used by `component.textarea`:

- **Base (`11` tokens):**
  - `base.radius` → `{semantic.dimension.radius.medium}`
  - `base.borderWidth` → `{semantic.dimension.borderWidth.default}`
  - `base.padding.horizontal` → `{semantic.dimension.inset.comfortable}`
  - `base.padding.vertical` → `{semantic.dimension.inset.comfortable}` *(comfortable vertical inset for multiline text ergonomics)*
  - `base.focusRingWidth` → `{semantic.dimension.focus.ringWidth}`
  - `base.focusRingOffset` → `{semantic.dimension.focus.ringOffset}`
  - `base.typography.fontFamily` → `{semantic.typography.fontFamily.body}`
  - `base.typography.fontSize` → `{semantic.typography.fontSize.body}`
  - `base.typography.fontWeight` → `{semantic.typography.fontWeight.regular}`
  - `base.typography.lineHeight` → `{semantic.typography.lineHeight.body}`
  - `base.typography.letterSpacing` → `{semantic.typography.letterSpacing.normal}`
- **Interaction states (`11` tokens):**
  - `state.default.{background, text, placeholder, border}` → `{semantic.color.surface.default}`, `{semantic.color.text.primary}`, `{semantic.color.text.tertiary}`, `{semantic.color.border.default}`
  - `state.hover.border` → `{semantic.color.border.strong}` *(sparse override: hover modifies border only)*
  - `state.focus.{ring, offset}` → `{semantic.color.focus.ring}`, `{semantic.color.focus.offset}` *(additive focus indicator)*
  - `state.disabled.{background, text, placeholder, border}` → `{semantic.color.surface.muted}`, `{semantic.color.text.disabled}`, `{semantic.color.text.disabled}`, `{semantic.color.border.disabled}` *(disabled placeholder explicitly uses `semantic.color.text.disabled`)*
- **Validation states (`2` tokens):**
  - `validation.error.border` → `{semantic.color.error.border}` *(sparse override: border only; does not change text or background)*
  - `validation.success.border` → `{semantic.color.success.border}` *(sparse override: border only; does not change text or background)*

Textarea v1 scope boundaries and consumer UI contract:

- **Scope:** Multiline text input with placeholder, interaction states (`default`, `hover`, `focus`, `disabled`), and validation states (`error`, `success`). Each component token references `{semantic.*}` directly (no Component-to-Component references to `component.input`).
- **Consumer UI precedence:** Border precedence follows `disabled > error > success > hover > default`, while `state.focus.{ring, offset}` is additive (visible during `error` and `success`, suppressed when `disabled`).
- **Boundary note:** Component token JSON definitions are declarative visual contracts; runtime behaviors such as resize handle control, row count and auto-grow sizing, overflow/scrolling, character counting, keyboard handling, and runtime state precedence evaluation are the responsibility of UI consumers and are not executed or runtime-tested by the token builder.

##### Checkbox v1 (Single Binary Checkbox Control)

Physical file organization:

- `tokens/components/checkbox.json`

Logical Component namespace:

`component.checkbox`

The current Checkbox v1 implementation contains 20 tokens across three top-level groups (`base`, `state`, and `validation`):

| Group | Structure | Token Count |
|---|---|---:|
| Shared base | `component.checkbox.base` (`radius`, `borderWidth`, `focusRingWidth`, `focusRingOffset`) | 4 |
| Interaction & selection states | `component.checkbox.state` (`$type: "color"`: `unchecked.{default, hover, disabled}` [`5`], `checked.{default, hover, disabled}` [`8`], shared additive `focus.{ring, offset}` [`2`]) | 15 |
| Validation state | `component.checkbox.validation` (`$type: "color"`: sparse `error.border`) | 1 |
| **Total** | | **20** |

Semantic references used by `component.checkbox`:

- **Base (`4` tokens):**
  - `base.radius` → `{semantic.dimension.radius.small}` (`4px` square-box corner rounding)
  - `base.borderWidth` → `{semantic.dimension.borderWidth.default}` (`2px` border thickness)
  - `base.focusRingWidth` → `{semantic.dimension.focus.ringWidth}`
  - `base.focusRingOffset` → `{semantic.dimension.focus.ringOffset}`
- **Interaction & selection states (`15` tokens):**
  - `state.unchecked.default.{background, border}` → `{semantic.color.surface.default}`, `{semantic.color.border.default}`
  - `state.unchecked.hover.border` → `{semantic.color.border.strong}` *(sparse override: border only)*
  - `state.unchecked.disabled.{background, border}` → `{semantic.color.surface.muted}`, `{semantic.color.border.disabled}`
  - `state.checked.default.{background, border, checkmark}` → `{semantic.color.action.primary.background.default}`, `{semantic.color.action.primary.border.default}`, `{semantic.color.action.primary.foreground.default}`
  - `state.checked.hover.{background, border}` → `{semantic.color.action.primary.background.hover}`, `{semantic.color.action.primary.border.hover}` *(sparse override: checkmark unchanged)*
  - `state.checked.disabled.{background, border, checkmark}` → `{semantic.color.action.primary.background.disabled}`, `{semantic.color.action.primary.border.disabled}`, `{semantic.color.action.primary.foreground.disabled}`
  - `state.focus.{ring, offset}` → `{semantic.color.focus.ring}`, `{semantic.color.focus.offset}` *(shared additive focus indicator)*
- **Validation state (`1` token):**
  - `validation.error.border` → `{semantic.color.error.border}` *(sparse override: border only; `validation.success` is intentionally omitted for binary Checkbox v1)*

Checkbox v1 scope boundaries and consumer UI contract:

- **Scope:** Single binary checkbox control (`unchecked`, `checked`, `hover`, `focus`, `disabled`, `checkmark`, and `validation.error.border`). Checkbox groups, tri-state `indeterminate`, radio buttons, toggle switches, sizing variants, external label typography, and custom animations are out of scope for v1.
- **Consumer UI precedence:** Within the active selection state (`unchecked` or `checked`), precedence follows `disabled > error (border only) > hover > default`, while `state.focus.{ring, offset}` is additive and suppressed only when `disabled`. Checked checkboxes must always render `base.borderWidth` (`2px`) with `state.checked.*.border` to preserve boundary visibility across dark brand palettes.
- **Boundary note:** Boolean selection state, `<input type="checkbox">` / `<label>` semantics, `Space` keyboard toggling, WCAG 2.2 SC 2.5.8 hit-target sizing (`≥24 × 24 CSS px`), checkmark glyph rendering, and non-color error text (`semantic.color.text.error`) are the responsibility of UI consumers and are not executed by the token builder.

##### Shared Component Validation and Build Resolution Rules

Component → Semantic dependency and resolution rules enforced by the current implementation (`scripts/validate_components.py` and `scripts/build_theme.py`) across all implemented components (`button.json`, `checkbox.json`, `input.json`, `select.json`, and `textarea.json`, `136` tokens total):

- Every component token `$value` must be a single curly-brace `{semantic.*}` reference; direct `{primitive.*}`, `{component.*}` (including self-references), `{theme.*}`, and raw literal values are rejected.
- States use sparse overrides: `default` defines baseline properties, while interaction and validation states define only properties that change.
- Component validation enforces strict JSON parsing (duplicate key detection), `camelCase` naming, group-level `$type` inheritance, semantic target existence, circular reference detection, and `$type` compatibility (`VAL-001`–`VAL-011`).
- During theme composition (`scripts/build_theme.py`), after each theme combination's `theme.semantic` tree is composed and resolved, component tokens are validated against the semantic contract and resolved read-only against that theme's composed `theme.semantic` output into `theme.component` (`theme.component.button`, `theme.component.checkbox`, `theme.component.input`, `theme.component.select`, and `theme.component.textarea`) without modifying `theme.semantic`.
- Resolution runs deterministically across all 120 theme combinations with zero unresolved references; any component validation error halts the build atomically before publishing outputs.

### 3.4 Theme Tokens

Themes provide alternative semantic value mappings while preserving the semantic token contract.

The theme architecture uses three independent configuration dimensions:

1. **Mode:** Defines the visual mode, initially Light and Dark.
2. **Brand Palette:** Defines the brand identity using an available primitive color palette.
3. **Neutral Profile:** Defines the neutral color system using an available primitive neutral profile.

These dimensions must remain independently configurable and composable.

#### Theme Architecture Principles

- Semantic tokens define the stable contract consumed by components.
- Mode configurations provide mode-specific semantic mappings.
- Brand palette configurations select brand-related primitive values.
- Neutral profile configurations select neutral primitive values.
- Theme configurations must not redefine the meaning of semantic tokens.
- All composed themes must preserve semantic token paths and compatible types.
- Theme combinations must be generated deterministically through the build pipeline.

#### Theme Composition

The build pipeline combines the selected mode, brand palette, and neutral profile into a resolved theme.

The composition process must:

1. Load the authoritative semantic token definitions.
2. Load the selected mode configuration.
3. Load the selected brand palette configuration.
4. Load the selected neutral profile configuration.
5. Apply mappings according to the defined token ownership and conflict-resolution rules.
6. Resolve references and validate the resulting theme.
7. Generate the final theme output.

The resolved theme is generated output, not an independently maintained source of truth. In the current implementation (`scripts/build_theme.py`), resolved theme outputs are generated as per-combination JSON files in `build/themes/<mode>-<category>-<palette>-<neutral>.json` and are contrast-audited across all 120 combinations by `scripts/audit_theme_accessibility.py --strict`. Each generated file carries a top-level `"schemaVersion"` (currently `"1.0.0"`) alongside `"theme"`, and every `theme.semantic` and `theme.component` leaf keeps the DTCG token object structure (`"$value"` plus `"$description"`) after mode overrides and brand binding. The default output directory is `build/themes/`; `--output-dir` may select `build/` descendants (with `--all` requiring a subdirectory inside `build/`) or non-ancestor directories outside the repository, and resolved paths pointing to repository ancestors or inside the repository outside `build/` are rejected (see `docs/USAGE-AND-THEME-GUIDE.md` §5.4). For web distribution, `scripts/build_css.py` generates a contrast-preserving five-layer CSS Custom Properties bundle under `build/css/` (`38` files, `cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`), verified across all 120 combinations (`30,480/30,480` parity) by `scripts/validate_css.py` (see `docs/USAGE-AND-THEME-GUIDE.md` §5.5).

#### Token Ownership and Conflict Resolution

Each theme configuration dimension has a distinct responsibility within theme composition.

- **Mode:** Owns mode-specific semantic mappings for surfaces, text, borders, focus indicators, and mode-dependent interactive states.
- **Brand Palette:** Supplies primitive brand color selections for semantic brand roles, including primary, secondary, and accent.
- **Neutral Profile:** Supplies primitive neutral color selections used by mode-specific semantic mappings for text, surfaces, borders, and other neutral roles.

Ownership rules:

1. Each semantic token path must have exactly one authoritative owner within a resolved theme.
2. Mode configurations own semantic token mappings for mode-dependent roles.
3. Brand Palette configurations must only select primitive brand values and must not directly override semantic token paths.
4. Neutral Profile configurations must only select primitive neutral values and must not directly override semantic token paths.
5. Mode mappings may consume values from the selected Brand Palette and Neutral Profile.
6. Configuration dimensions must not create overlapping ownership of semantic token paths.
7. The semantic foundation provides default values when no applicable theme mapping exists.
8. Theme composition must fail when ownership conflicts or unresolved assignments occur.
9. No configuration dimension may silently override another dimension outside its assigned responsibility.

#### Theme Combination Support

The architecture must support:

- 2 initial modes.
- 20 initial brand palettes.
- 3 initial neutral profiles.

The expected initial configuration space is 120 combinations (2 modes × 20 brand palettes × 3 neutral profiles).

The architecture must not require manually maintained files for every possible combination.

#### Accessibility Requirements

Every supported theme combination must undergo applicable accessibility validation.

Color contrast validation must include text, interactive states, borders, focus indicators, and other applicable semantic color roles.

A theme combination that fails a required accessibility threshold must not be approved for release.

Component tokens continue referencing semantic tokens and must not require separate definitions for each theme unless a genuine component-specific exception exists.

## 4. Dependency Rules

The recommended dependency relationship is:

Primitive → Semantic → Component

Theme provides alternative mappings for Semantic tokens.

Rules:

1. Primitive tokens must not reference semantic, component, or theme tokens.
2. Semantic tokens may reference primitive tokens.
3. Component tokens may reference semantic tokens only.
4. Component tokens must not reference primitive tokens directly.
5. Component tokens must not reference other component tokens.
6. Mode configurations may define alternative semantic token mappings using valid primitive values or references.
7. Mode configurations must preserve the semantic token paths and compatible types defined by the semantic foundation.
8. Brand palette configurations must select existing primitive brand palette values and must not directly override semantic token paths.
9. Neutral profile configurations must select existing primitive neutral profile values and must not directly override semantic token paths.
10. Theme configurations must not reference component tokens or other themes.
11. Mode, brand palette, and neutral profile configurations must remain independently configurable.
12. Theme composition must follow explicitly defined token ownership and conflict-resolution rules.
13. Theme configuration references must resolve to existing and compatible primitive tokens.
14. Circular references and dependency cycles are prohibited.
15. Missing or ambiguous references must fail validation.
16. Theme combinations must be generated deterministically.
17. Cross-layer references must follow the defined dependency rules.

## 5. Naming Convention

Token names use nested JSON objects with camelCase properties.

Recommended naming structure:

`category.role.variant.state`

The naming structure represents a relative token path within its logical namespace. The logical namespace is defined separately and is not included in this naming pattern.

Example:

```json
{
  "color": {
    "text": {
      "primary": {}
    }
  }
}
```

Rules:

- Use camelCase for JSON property names.
- Apply `camelCase` consistently across all token layers: Primitive, Semantic, Component, and Theme.
- Token and group names must not begin with `$`.
- Token and group names must not contain `{`, `}`, or `.`.
- Token and group names must be unique within their respective group.
- Logical namespace prefixes must not be duplicated inside token names.
- Use descriptive names.
- Avoid ambiguous abbreviations.
- Avoid unnecessary duplication.
- Maintain consistent terminology.
- Do not encode visual appearance into semantic names when a functional name is more appropriate.

## 6. Token Reference Strategy

This architecture distinguishes two DTCG reference mechanisms: curly-brace token aliases and JSON Pointer (`$ref`) references.

### Reference Mechanisms

1. **Curly-Brace References (Implemented)**
   - Used for token-to-token aliases across all current JSON source files.
   - Reference the complete logical token path.
   - Example: `{primitive.color.green.scale600}`, `{semantic.color.text.primary}`.
   - Currently validated and resolved by `scripts/validate_primitives.py`, `scripts/validate_components.py`, and `scripts/build_theme.py`.

2. **JSON Pointer References (`$ref`) — Planned / Not Implemented**
   - A separate DTCG mechanism expressed through the `$ref` property using JSON Pointer syntax (for example, `#/primitive/color/green/scale600`).
   - Not used in current token JSON files and **not yet implemented** in `scripts/build_theme.py`, `scripts/validate_primitives.py`, or `scripts/validate_components.py`.

### Reference Path Convention

Curly-brace references must include the logical layer as the root path.

Examples:

- `{primitive.color.green.scale600}`
- `{semantic.color.text.primary}`
- `{component.button.variant.primary.default.background}`

The layer prefix identifies the token namespace and prevents ambiguity across modular files.

When JSON Pointer (`$ref`) support is implemented in a future stage, it must follow the applicable JSON Pointer and DTCG rules without breaking existing curly-brace resolution.

Reference resolution must map logical paths to the corresponding token definitions, regardless of their physical file locations.

Example:

```json
{
  "primitive": {
    "color": {
      "gray900": {
        "$value": {
          "colorSpace": "srgb",
          "components": [0.066667, 0.094118, 0.152941],
          "hex": "#111827"
        },
        "$type": "color"
      }
    }
  },
  "semantic": {
    "color": {
      "textPrimary": {
        "$value": "{primitive.color.gray900}",
        "$type": "color"
      }
    }
  }
}
```

### Reference Rules

- Every reference must resolve to exactly one valid target.
- Curly-brace references must use the complete logical namespace path.
- If JSON Pointer (`$ref`) resolution is added in a future stage, it must follow the applicable JSON Pointer and DTCG rules.
- Reference resolution must preserve compatible token types where type compatibility applies.
- Circular references and dependency cycles are prohibited.
- Reference resolution must be deterministic and independent of physical file organization.
- Broken, ambiguous, or unresolved references must produce validation errors.
- Token references must not create dependencies that violate the Token Architecture dependency rules.
- All implemented reference mechanisms must be covered by automated reference resolution and validation (currently curly-brace references; JSON Pointer `$ref` remains Planned / Not Implemented).
- Custom reference behavior must be explicitly documented and must not silently override standard DTCG behavior.

## 7. Token Metadata

Tokens use the following metadata conventions:

| Property | Purpose |
|---|---|
| `$value` | Token value |
| `$type` | Token type |
| `$description` | Token description |
| `$deprecated` | Deprecation indicator |
| `$extensions` | Custom metadata namespace |

Metadata rules:

- Standard DTCG properties must retain their defined meanings and value structures.
- `$type` may be declared at token or group level and inherited by descendant tokens according to DTCG rules.
- Token-level `$type` declarations must not conflict with inherited group types.
- `$extensions` must use documented, uniquely namespaced keys.
- Custom metadata must not redefine or override standard DTCG properties.

Example:

```json
{
  "semantic": {
    "color": {
      "textPrimary": {
        "$value": "{primitive.color.gray900}",
        "$type": "color",
        "$description": "Primary text color",
        "$extensions": {
          "personalDesignSystem": {
            "status": "stable"
          }
        }
      }
    }
  }
}
```

Custom metadata must use the `$extensions` namespace to avoid conflicts with standard token properties.

Deprecation metadata:

- `$deprecated` identifies a token or group that should no longer be used.
- The value may be a boolean or a string containing the deprecation reason, according to the applicable DTCG specification.
- Deprecated tokens may remain available for backward compatibility.
- Deprecated tokens must not be used in new implementations.
- Deprecation should include migration guidance when a replacement is available.
- Removal of deprecated tokens must follow the versioning and migration policy.

## 8. Token File Organization

The token system uses modular JSON files.

```text
tokens/
├── TOKEN-ARCHITECTURE-SPECIFICATION.md
├── primitives/
│   ├── color.json
│   ├── typography.json
│   └── spacing.json
├── semantic/
│   ├── color.json
│   ├── typography.json
│   └── dimension.json
├── components/
│   ├── button.json
│   ├── checkbox.json
│   ├── input.json
│   ├── select.json
│   └── textarea.json
└── themes/
    ├── modes/
    │   ├── light.json
    │   └── dark.json
    ├── configurations/
    │   ├── brand-palettes.json
    │   └── neutral-profiles.json
    └── themes.json
```

Logical Namespace Mapping:

Logical token namespaces use singular names, while physical directories may use plural names.

| Logical Namespace | Physical Directory |
|---|---|
| `primitive` | `primitives/` |
| `semantic` | `semantic/` |
| `component` | `components/` |
| `theme` | `themes/` |

Physical directory names do not change logical token namespaces.

Token references must always use logical namespace paths, regardless of their physical file locations.

File responsibilities:

- `primitives/`: Raw design values.
- `semantic/`: Purpose-based design values and the stable semantic token contract.
- `components/`: Component-specific tokens that reference semantic tokens (currently `components/button.json` for `component.button`, `components/checkbox.json` for `component.checkbox`, `components/input.json` for `component.input`, `components/select.json` for `component.select`, and `components/textarea.json` for `component.textarea`).
- `themes/modes/`: Mode-specific semantic mappings for Light and Dark.
- `themes/configurations/brand-palettes.json`: Available brand palette identifiers and their references to primitive brand palette values.
- `themes/configurations/neutral-profiles.json`: Available neutral profile identifiers and their references to primitive neutral values.
- `themes/themes.json`: Theme registry containing available configuration identifiers, supported combinations, and the sole authoritative default configuration (`theme.registry.default`).
- `build/tokens/tokens.json`: Generated consolidated DTCG Design Tokens JSON bundle produced deterministically by `scripts/build_tokens.py` from the `11` authoritative modular source files (gitignored; exported via `@fawwazcode-git/personal-design-system/tokens`). Contains top-level `primitive`, `semantic`, and `component` groups (`414` tokens: `160` primitive, `118` semantic, `136` component), preserving all `$value`, `$type`, `$description`, and `254` curly-brace token aliases unchanged while excluding the `120` theme configurations (`tokens/themes/`).
- `build/themes/<mode>-<category>-<palette>-<neutral>.json`: Generated per-combination resolved theme JSON outputs produced by `scripts/build_theme.py` (gitignored).
- `build/css/`: Generated layered CSS Custom Properties distribution (`38` files including `manifest.json`, `layers.css`, `base.css`, opt-in `primitives.css`, `index.css`, `all-themes.css`, `modes/`, `brands/`, `components/`) produced by `scripts/build_css.py` and verified by `scripts/validate_css.py` (gitignored).

Theme configuration files are authoritative configuration inputs, not independent semantic token definitions.

Mode files own mode-specific semantic mappings. Brand palette and neutral profile files only select existing primitive values.

The theme registry must identify available modes, brand palettes, and neutral profiles.

The default configuration (`theme.registry.default` in `themes/themes.json`) is the sole authoritative default selection and must reference valid existing mode, brand palette, and neutral profile identifiers.

The build pipeline must generate resolved theme outputs from these configuration inputs.

Resolved theme outputs must not become competing sources of truth.

Source and generation rules:

- Modular token files are the authoritative source of truth.
- Generated outputs must be produced through the defined build pipeline.
- Generation must be deterministic.
- Manual modifications to generated outputs are prohibited.
- Changes to modular source files must be reflected in the next generated output.

## 9. Token Type System

The architecture supports the token types defined in the DTCG Design Tokens Format Module 2025.10:

| Type | Purpose | Classification |
|---|---|---|
| `color` | Color values | DTCG Basic |
| `dimension` | Sizes, spacing, radius | DTCG Basic |
| `fontFamily` | Font families | DTCG Basic |
| `fontWeight` | Font weights | DTCG Basic |
| `number` | Numeric values | DTCG Basic |
| `duration` | Animation duration | DTCG Basic |
| `cubicBezier` | Animation curves | DTCG Basic |
| `strokeStyle` | Line and border styles | DTCG Composite |
| `shadow` | Shadow definitions | DTCG Composite |
| `border` | Border definitions | DTCG Composite |
| `typography` | Typography combinations | DTCG Composite |
| `transition` | Transition definitions | DTCG Composite |
| `gradient` | Gradient definitions | DTCG Composite |


### Custom Token Types

Custom token types are system-defined extensions and are not part of the standard DTCG type list.

Rules:

1. Custom types must use clearly documented identifiers.
2. Custom types must define their value structure.
3. Custom types must define validation requirements.
4. Custom types must have explicit transformation rules for supported platforms.
5. Custom types must not be presented as DTCG standard types.

Type rules:

1. Every token must have a determinable type through an explicit declaration, group-level inheritance, or reference resolution.
2. Values must conform to the complete structure and constraints defined for their declared type.
3. Type validation must check required properties, allowed values, units, and numeric ranges where applicable.
4. Composite types must validate their required sub-properties and nested value structures.
5. Type compatibility must be preserved when resolving token references.
6. Tools must not infer token types by inspecting values.
7. Custom types must remain distinguishable from standard DTCG types.
8. Unsupported types must be rejected or handled through explicitly documented transformation rules.

## 10. Validation Rules

| ID | Rule | Severity |
|---|---|---|
| VAL-001 | All source files must contain valid JSON syntax | Critical |
| VAL-002 | Every token definition must contain `$value` | Critical |
| VAL-003 | Every token must have a valid and resolvable `$type`, either explicitly declared or inherited according to DTCG rules | High |
| VAL-004 | All token references must resolve to existing token definitions | Critical |
| VAL-005 | Circular token references are prohibited | Critical |
| VAL-006 | Token paths and names must follow the defined naming convention | High |
| VAL-007 | Token values must conform to the schema and constraints of their declared type | High |
| VAL-008 | Deprecated tokens must not be referenced by new token definitions or implementations | High |
| VAL-009 | Duplicate token paths and duplicate JSON object keys are prohibited | High |
| VAL-010 | Theme overrides must preserve the semantic token names and compatible types they override | High |
| VAL-011 | Token references must preserve compatible types between referenced and referencing tokens | High |

Validation behavior:

- Critical errors must block the build.
- High errors must block approval.
- Medium issues must generate warnings.
- Validation results must identify the rule ID, affected file or token path, severity, and a descriptive error message.
- All validation results must be reportable.
- Validation must not silently ignore unsupported or malformed token definitions.

## 11. Versioning Strategy

Token releases follow Semantic Versioning:

`MAJOR.MINOR.PATCH`

| Version | Meaning |
|---|---|
| MAJOR | Breaking changes |
| MINOR | Backward-compatible additions |
| PATCH | Non-breaking corrections |

Additional rules:

1. MAJOR versions must be incremented when changes introduce breaking incompatibilities, including token removal, token renaming, incompatible type changes, or changes that alter established token semantics.
2. MINOR versions must be incremented when new tokens, token groups, or backward-compatible capabilities are added.
3. PATCH versions must be incremented for non-breaking corrections, documentation fixes, and metadata updates that do not alter established token behavior.
4. Deprecated tokens must be identified and documented before removal.
5. Token removal must follow the deprecation and migration policy.
6. Breaking changes must include migration guidance and affected token references.
7. All releases must be recorded in the changelog with their version, date, and relevant changes.
8. Token version and Design System version must be independently identifiable and traceable.
9. Version increments must follow the highest-impact change included in a release.

## 12. Platform Compatibility

The core token architecture must remain platform-agnostic.

### Technical Platforms

Technical platforms represent implementation environments that consume generated design tokens.

| Platform | Potential Output |
|---|---|
| Web UI | JSON, CSS Variables |
| React | JSON, TypeScript |
| Flutter | JSON, Dart |

### Integration Targets

Integration targets represent design contexts or AI-assisted workflows that consume the core token architecture through appropriate JSON-based representations or generated outputs.

| Integration Target | Potential Output |
|---|---|
| Presentation | JSON |
| Branding | JSON |
| AI Integration | JSON |

Integration requirements must preserve the established token structure, naming conventions, and semantic meaning.

### Compatibility Rules

- JSON source files remain the authoritative source of truth.
- All platform outputs must be generated from the modular source tokens through the defined build pipeline.
- Transformations must preserve token values, semantic meaning, relationships, and type compatibility.
- Platform-specific adaptations must not violate Foundation rules or established token semantics.
- Unsupported token types or features must be explicitly handled through documented transformation, fallback, or rejection rules.
- Platform-specific outputs must not introduce conflicting definitions or become independent sources of truth.
- Generated outputs must be validated against the compatibility requirements of their target platforms.
- Platform-specific limitations and deviations must be documented.
- New platform integrations must reuse the core token architecture rather than introducing conflicting architecture rules.

## 13. Build Pipeline

The token build process follows this sequence:

1. Source JSON loading and modular source merging.
2. JSON syntax validation.
3. Pre-resolution structural validation.
4. Theme configuration loading.
5. Theme composition.
6. Reference resolution.
7. Post-resolution token integrity and type validation.
8. Theme contract validation.
9. Theme accessibility validation.
10. Platform transformation.
11. Output generation.
12. Final validation.

### Pipeline Stages

- **Source JSON Loading and Modular Source Merging:** Load authoritative modular token files and merge them into the consolidated logical token structure.
- **JSON Syntax Validation:** Verify that all source files contain valid JSON syntax and structure.
- **Pre-resolution Structural Validation:** Check token definitions, required properties, naming conventions, duplicate keys, and basic structural requirements before resolving references.
- **Theme Configuration Loading:** Load and validate the selected mode, brand palette, and neutral profile configurations.
- **Theme Composition:** Combine the selected configurations using the defined token ownership and conflict-resolution rules.
- **Reference Resolution:** Resolve curly-brace references according to DTCG Format Module rules (currently implemented in `scripts/build_theme.py`). JSON Pointer (`$ref`) resolution is **Planned / Not Implemented**.
- **Post-resolution Token Integrity and Type Validation:** Verify reference integrity, circular dependencies, resolved token types, type compatibility, and theme override integrity.
- **Theme Contract Validation:** Verify that the resolved theme preserves the required semantic token paths and compatible token types.
- **Theme Accessibility Validation:** Validate applicable color contrast requirements for every supported theme combination (`scripts/audit_theme_accessibility.py --strict`).
- **Resolved Theme Generation:** Generate deterministic resolved JSON theme outputs in `build/themes/` for supported configurations, resolving implemented component tokens (`tokens/components/*.json`) read-only against each combination's composed `theme.semantic` output into `theme.component` without modifying `theme.semantic`.
- **Platform Transformation:** Layered CSS Custom Properties generation is implemented (`scripts/build_css.py` → `build/css/`, validated by `scripts/validate_css.py`). Additional platform targets (`TypeScript`, `Dart`) remain **Planned / Not Implemented**.
- **Output Generation:** Currently generates the consolidated DTCG Design Tokens JSON bundle in `build/tokens/tokens.json` (`scripts/build_tokens.py`, preserving `414` tokens and `254` aliases without theme configurations), resolved per-theme JSON files in `build/themes/`, layered CSS Custom Properties in `build/css/`, and audit reports in `build/reports/`. Additional platform outputs (`TypeScript`, `Dart`) remain **Planned / Not Implemented**.
- **Final Validation:** Verify generated outputs against their target requirements and compatibility rules.

### Pipeline Requirements

- The pipeline must be modular and tool-agnostic.
- Each pipeline stage must have clearly defined inputs, outputs, and validation responsibilities.
- A failed validation stage must stop the build process.
- Failed builds must not publish incomplete or invalid generated outputs.
- Reference resolution and platform transformations must produce deterministic results.
- Generated outputs must undergo final validation against their target platform requirements.
- Build failures must provide descriptive diagnostic information, including the failed stage and affected token paths where applicable.
- Build tools and platform-specific transformation configurations will be selected during implementation.
- The pipeline must support reproducible builds using the same source files and configuration.
- Theme composition must be deterministic and reproducible.
- Invalid or conflicting theme configurations must fail the build.
- Theme composition must not silently discard semantic token definitions.
- All supported theme combinations must pass the required accessibility validation before release.
- The build pipeline must report the selected configuration and any validation failures.

## 14. Token Governance

All token changes must follow governance rules.

### Ownership

Every token must have:

- A clearly defined purpose and category.
- A descriptive and consistent name.
- A designated maintenance responsibility.
- Appropriate documentation describing its intended use.

Token groups must maintain consistent ownership and organization.

### Change Control

All token changes must undergo review before approval.

Change proposals must identify:

- The reason and intended outcome of the change.
- The affected tokens, references, and dependencies.
- Potential impact on foundations, accessibility, and platform compatibility.
- Backward compatibility and versioning implications.

Changes must pass the applicable validation requirements before approval.

### Deprecation

Deprecated tokens must be identified and documented before removal.

Deprecation records should include:

- The reason for deprecation.
- A replacement token, when available.
- Migration guidance for affected implementations.
- The intended removal path according to the versioning policy.

Deprecated tokens must follow the metadata and migration requirements defined in this architecture.

### Consistency

Token changes must be checked against:
- Design Foundations.
- Design Profiles.
- Medium Specifications.
- Accessibility requirements.
- Existing token dependencies.
- Token naming and reference conventions.
- Token type compatibility and validation requirements.

### Conflict Resolution

Conflict resolution must follow the established priority hierarchy.

Priority order:

1. Quality and Accessibility.
2. Core Foundation defaults.
3. Primary Profile.
4. Secondary Profiles.
5. Creative Exploration.

Resolution rules:

1. Identify the conflicting rules or requirements.
2. Assess their impact on quality, accessibility, consistency, and project requirements.
3. Apply the rule with the highest priority.
4. Adapt lower-priority rules where possible without violating higher-priority requirements.
5. Allow contextual overrides when requirements are compatible with the project context and do not create a true conflict.
6. Explain unresolved conflicts and request clarification when necessary.

Conflict resolution must preserve accessibility, design consistency, and the intended purpose of the token architecture.

When token decisions conflict with established design rules, the approved Conflict Resolution hierarchy must be followed.

Quality and accessibility take priority over visual preference.

## 15. Design Token Standards

The architecture uses the Design Tokens Community Group (DTCG) specifications as its interoperability reference.

### Specification Baseline

DTCG Format Module support and DTCG Resolver Module support are distinct capabilities and must not be conflated:

- **DTCG Design Tokens Format Module 2025.10 (Partially Implemented Baseline):** Used by current modular JSON files and validators (`scripts/validate_primitives.py`, `scripts/validate_components.py`) for token structure (`$value`, `$type`, `$description`), group-level `$type` inheritance, basic types (`color`, `dimension`, `fontFamily`, `fontWeight`, `number`), and curly-brace token references. Composite types and JSON Pointer `$ref` are not yet implemented.
- **DTCG Resolver Module 2025.10 (Planned / Not Implemented):** Standard DTCG resolver documents are not yet implemented. Current 120-combination theme resolution is implemented via the repository's custom registry (`tokens/themes/themes.json`) and Python builder (`scripts/build_theme.py`).
- The architecture must distinguish DTCG requirements from internal Personal Design System conventions.
- Internal conventions may impose stricter requirements but must not be presented as DTCG requirements.
- Custom metadata, extensions, and implementation-specific behavior must be documented.

### Compatibility Requirements

- Token definitions must be validated against the applicable DTCG specification requirements.
- Reference resolution and token type handling must follow the applicable DTCG rules.
- Unsupported features must be explicitly documented and handled.
- Platform transformations must preserve token meaning and compatible value structures.
- Compatibility must be evaluated against the selected specification version and supported tooling.

### Conformance Status

This architecture uses DTCG as its interoperability baseline but does not claim full DTCG conformance until technical validation has been completed.

Any deviations from the applicable DTCG specifications must be documented and evaluated for their impact on interoperability.

The DTCG specifications are Community Group reports and must not be described as W3C Standards.

## 16. Implementation Boundaries

This specification defines token architecture rules and tracks the current implementation boundary accurately.

### Currently Implemented (MVP)

- `160` Primitive tokens (`tokens/primitives/{color,spacing,typography}.json`).
- `118` Semantic tokens (`tokens/semantic/{color,dimension,typography}.json`).
- `136` Component tokens across `5` declarative component sets (`tokens/components/{button,checkbox,input,select,textarea}.json`).
- Consolidated DTCG Design Tokens JSON bundle builder (`scripts/build_tokens.py` → `build/tokens/tokens.json`: `414` tokens under `primitive`, `semantic`, `component`; `254` aliases preserved; `120` theme configurations excluded; exported via `@fawwazcode-git/personal-design-system/tokens`).
- `120`-combination theme registry and deterministic JSON theme builder (`tokens/themes/` + `scripts/build_theme.py` → `build/themes/*.json`).
- Contrast-preserving layered CSS Custom Properties distribution builder and 120-theme parity validator (`scripts/build_css.py`, `scripts/validate_css.py` → `build/css/`).
- Automated validators (`scripts/validate_primitives.py`, `scripts/validate_components.py`) and strict WCAG 2.2 AA contrast auditor (`scripts/audit_theme_accessibility.py --strict`).

### Planned / Not Implemented

- Additional platform token generators (`TypeScript`, `Dart`).
- JSON Pointer (`$ref`) resolution and standard DTCG Resolver Module 2025.10 resolver documents.
- Composite DTCG token types (`shadow`, `border`, `typography`, `transition`, `gradient`) and shadow/elevation/opacity/motion/layout/breakpoint token packages.
- Additional component token sets beyond Button, Checkbox, Input, Select, and Textarea.
- Production UI framework components (token definitions are declarative visual contracts, not executable UI widgets).

Implementation boundary rules:

- This specification defines architectural requirements independently of specific implementation tools.
- Implementation stages must follow the architecture, dependency rules, naming conventions, and validation requirements defined in this document.
- Implementation decisions must not silently override approved architectural rules.
- Any required architectural changes must undergo the established change control and conflict resolution processes.
- Implementation progress does not imply DTCG conformance until the required technical validation has been completed.

## 17. Acceptance Criteria

The architecture is ready for implementation when the following requirements are satisfied.

### Architecture Readiness

- All four logical token layers are documented.
- Token dependency rules are defined.
- Naming conventions are consistent across all token layers.
- Token reference conventions and resolution requirements are defined.
- Metadata structure and usage rules are documented.
- Supported token types and type constraints are identified.
- Validation rules, severity levels, and expected behavior are documented.
- Versioning and migration rules are established.
- Platform compatibility requirements are defined.
- Build pipeline stages and responsibilities are documented.
- Governance, change control, and conflict resolution rules are established.
- Implementation boundaries and DTCG compatibility requirements are documented.

### Implementation Verification

The following requirements must be verified after implementation:

- All token references resolve successfully, including curly-brace and JSON Pointer references.
- Circular references and dependency cycles are detected.
- Reference type compatibility is verified.
- Token definitions pass the applicable validation rules.
- Duplicate token paths and duplicate JSON object keys are detected.
- Deprecated token usage is checked according to the established validation rules.
- Theme overrides preserve semantic token names and compatible types.
- Validation results are reportable and identify affected tokens or files.
- Generated outputs are deterministic and pass target platform validation.
- DTCG compatibility is tested against the selected specification baseline.
- Documented deviations and unsupported features are handled according to the architecture.

Technical conformance must not be claimed until the required implementation and verification activities have been completed.

---

**Document Status:** Approved Draft

**Version:** 0.1.0
