# Spacing Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Active MVP Foundation (Core Spacing & Dimension Tokens Implemented) |
| Last Updated | 2026-12-26 |
| Related Documents | [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md), [DECISION-REGISTER.md](../../docs/DECISION-REGISTER.md), [TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md), [TOKEN-ARCHITECTURE-SPECIFICATION.md](../../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) |

---

## 1. Purpose

The Spacing Foundation defines a predictable, adaptive spacing and dimension system across design profiles and mediums. It synchronizes conceptual spacing principles with the **currently implemented dimension tokens** (`21` primitive tokens in `tokens/primitives/spacing.json` and `26` semantic tokens in `tokens/semantic/dimension.json`).

---

## 2. Core Principles

- Consistency Before Arbitrary Values.
- Clear Visual Grouping.
- Predictable Spacing Relationships (`4px` base unit with a `2px` fine-adjustment step).
- Responsive Adaptability.
- Content-Driven Layout.
- Balanced Visual Density.
- Accessibility and Readability.

---

## 3. Base Unit & Implemented Primitive Scale (`21` Tokens)

Authoritative source: [tokens/primitives/spacing.json](../../tokens/primitives/spacing.json) (validated by `scripts/validate_primitives.py`; all tokens use `camelCase` and inherit `$type: "dimension"` with `unit: "px"`).

The base unit is **`4px`**, supplemented by a **`2px` increment (`primitive.spacing.xxs`)** for fine structural adjustments such as border widths and focus ring dimensions.

### 3.1 `primitive.spacing` (`13` Tokens: `none` to `xxxxxxxl`)

| Token | Value | Token | Value |
|---|---:|---|---:|
| `none` | `0px` | `xxl` | `32px` |
| `xxs` | `2px` | `xxxl` | `40px` |
| `xs` | `4px` | `xxxxl` | `48px` |
| `sm` | `8px` | `xxxxxl` | `64px` |
| `md` | `12px` | `xxxxxxl` | `80px` |
| `lg` | `16px` | `xxxxxxxl` | `96px` |
| `xl` | `24px` | | |

### 3.2 `primitive.radius` (`8` Tokens: `none` to `full`)

| Token | Value | Token | Value |
|---|---:|---|---:|
| `none` | `0px` | `lg` | `12px` |
| `xs` | `2px` | `xl` | `16px` |
| `sm` | `4px` | `xxl` | `24px` |
| `md` | `8px` | `full` | `9999px` |

---

## 4. Implemented Semantic Dimension Mappings (`26` Tokens)

Authoritative source: [tokens/semantic/dimension.json](../../tokens/semantic/dimension.json). All semantic tokens use `camelCase` logical paths (obsolete kebab-case draft names such as `space-1`, `spacing-stack-md`, and `spacing-container` are not used in JSON).

| Semantic Group (`semantic.dimension.*`) | Count | Implemented Tokens & Primitive Mappings |
|---|---:|---|
| `spacing.inline` | 3 | `compact` (`xs` = `4px`), `default` (`sm` = `8px`), `comfortable` (`md` = `12px`) |
| `spacing.block` | 3 | `compact` (`sm` = `8px`), `default` (`md` = `12px`), `comfortable` (`lg` = `16px`) |
| `spacing.section` | 3 | `compact` (`xl` = `24px`), `default` (`xxxl` = `40px`), `spacious` (`xxxxl` = `48px`) |
| `spacing.layout` | 2 | `pageGutter` (`xl` = `24px`), `contentGap` (`xxl` = `32px`) |
| `radius` | 7 | `none` (`0px`), `subtle` (`xs` = `2px`), `small` (`sm` = `4px`), `medium` (`md` = `8px`), `large` (`lg` = `12px`), `extraLarge` (`xl` = `16px`), `full` (`9999px`) |
| `inset` | 4 | `compact` (`xs` = `4px`), `default` (`sm` = `8px`), `comfortable` (`md` = `12px`), `spacious` (`lg` = `16px`) |
| `borderWidth` | 2 | `none` (`none` = `0px`), `default` (`xxs` = `2px`) |
| `focus` | 2 | `ringWidth` (`xxs` = `2px`), `ringOffset` (`xxs` = `2px`) |

---

## 5. Component Spacing Applications

### 5.1 Implemented v1 Component Bindings
- **Button (`component.button.base.padding`):** `horizontal` → `inset.spacious` (`16px`), `vertical` → `inset.default` (`8px`).
- **Input (`component.input.base.padding`):** `horizontal` → `inset.comfortable` (`12px`), `vertical` → `inset.default` (`8px`).
- **Select (`component.select.base`):** `padding.horizontal` → `inset.comfortable` (`12px`), `padding.vertical` → `inset.default` (`8px`), `indicatorGap` → `spacing.inline.default` (`8px`).
- **Textarea (`component.textarea.base.padding`):** `horizontal` → `inset.comfortable` (`12px`), `vertical` → `inset.comfortable` (`12px`).

### 5.2 Conceptual Component & Form Composition Guidance
- Label to input gap: `semantic.dimension.spacing.inline.default` / `spacing.block.compact` (`8px`).
- Helper/error text separation: `semantic.dimension.spacing.inline.compact` (`4px`).
- Sibling form field separation: `semantic.dimension.spacing.block.comfortable` (`16px`).
- Card internal padding (conceptual): `24px` (`primitive.spacing.xl` / `spacing.layout.pageGutter`), adapted to density.

---

## 6. Conceptual Responsive Spacing & Density Profiles

Responsive spacing overrides and density modes are **conceptual consumer guidelines** (no dedicated responsive/density JSON token sets are implemented yet):

- **Compact density:** Data-dense dashboards, admin tables; reduces non-essential padding while preserving readability and minimum WCAG 2.2 target sizes (`24 × 24 CSS px` minimum).
- **Comfortable density (default):** General web applications and SaaS interfaces.
- **Spacious density:** Editorial, marketing, and presentation layouts.
- **Responsive adaptation:** Reduce page gutters and section gaps on constrained viewports (`16px` mobile reference) while expanding cleanly on tablet/desktop viewports (`24px`–`32px` reference) without causing horizontal overflow.

---

## 7. Accessibility Requirements

- Interactive targets must meet applicable WCAG 2.2 target-size requirements (`24 × 24 CSS px` minimum, larger recommended where practical).
- Provide sufficient separation between adjacent interactive controls.
- Avoid fixed heights or tight padding that clip text under `200%` text resize or zoom.

---

## 8. Implementation & Validation Status

| Area | Status | Notes |
|---|---|---|
| Primitive Spacing & Radius JSON (`21` tokens) | **Implemented & Automated Validated** | `scripts/validate_primitives.py` |
| Semantic Dimension JSON (`26` tokens) | **Implemented & Automated Validated** | Resolved across `120` themes via `scripts/build_theme.py` |
| Component padding, radius, borderWidth, focus bindings | **Implemented & Automated Validated** | `scripts/validate_components.py` |
| Responsive spacing tokens & density profile tokens | **Planned / Not Implemented** | Conceptual consumer guidance only |
| Target size, zoom, and responsive overflow testing | **Consumer UI Responsibility (Manual Pending)** | Must be tested in consuming applications |

---

## 9. Document Status

- **Document Version:** 0.1.0
- **Status:** Active MVP Foundation (Core Spacing & Dimension Tokens Implemented)
- **Authoritative Token Sources:** [tokens/primitives/spacing.json](../../tokens/primitives/spacing.json), [tokens/semantic/dimension.json](../../tokens/semantic/dimension.json)
