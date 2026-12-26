# Typography Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Active MVP Foundation (Core Typography Tokenized) |
| Last Updated | 2026-12-26 |
| Related Documents | [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md), [DECISION-REGISTER.md](../../docs/DECISION-REGISTER.md), [TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md), [TOKEN-ARCHITECTURE-SPECIFICATION.md](../../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) |

---

## 1. Purpose

The Typography Foundation defines a consistent, readable, and adaptable typography system across design profiles and mediums. It documents both the **currently implemented typography JSON tokens** (`23` primitive + `22` semantic tokens) and **conceptual / future typography guidelines**.

---

## 2. Core Principles

- Readability Before Decoration.
- Clear Visual Hierarchy.
- Consistency Across Projects.
- Context-Based Font Selection.
- Responsive Typography.
- Accessibility and Legibility.
- Medium-Specific Adaptation.

---

## 3. Implemented Typography Tokens (`23` Primitive + `22` Semantic)

Authoritative sources: [tokens/primitives/typography.json](../../tokens/primitives/typography.json) and [tokens/semantic/typography.json](../../tokens/semantic/typography.json) (validated by `scripts/validate_primitives.py` and resolved across all `120` themes by `scripts/build_theme.py`).

### 3.1 Font Families (`3` Primitive + `3` Semantic Tokens)

| Primitive (`primitive.typography.fontFamily.*`) | Implemented Font Stack | Semantic Mapping (`semantic.typography.fontFamily.*`) |
|---|---|---|
| `sans` | `["Inter", "Arial", "sans-serif"]` | `body`, `heading` |
| `serif` | `["Georgia", "Times New Roman", "serif"]` | *(available for editorial adaptation)* |
| `mono` | `["SFMono-Regular", "Consolas", "Liberation Mono", "monospace"]` | `code` |

### 3.2 Font Weights (`4` Primitive + `4` Semantic Tokens)

| Token (`primitive` & `semantic.typography.fontWeight.*`) | Numeric Value | Usage |
|---|---:|---|
| `regular` | `400` | Default body text |
| `medium` | `500` | Medium emphasis and interactive controls |
| `semibold` | `600` | Strong emphasis and compact headings |
| `bold` | `700` | Highest standard emphasis and prominent headings |

### 3.3 Font Sizes (`9` Primitive + `8` Semantic Tokens, `rem`)

| Primitive (`primitive.typography.fontSize.*`) | Value | Semantic Mapping (`semantic.typography.fontSize.*`) |
|---|---:|---|
| `xs` | `0.75rem` | `caption` |
| `sm` | `0.875rem` | `bodySmall` |
| `md` | `1rem` | `body` |
| `lg` | `1.125rem` | `bodyLarge` |
| `xl` | `1.25rem` | `headingSmall` |
| `xxl` | `1.5rem` | `headingMedium` |
| `xxxl` | `1.875rem` | `headingLarge` |
| `xxxxl` | `2.25rem` | `display` |
| `xxxxxl` | `3rem` | *(primitive scale step for large display headings)* |

### 3.4 Line Heights (`4` Primitive + `4` Semantic Tokens, Unitless `number`)

| Primitive (`primitive.typography.lineHeight.*`) | Value | Semantic Mapping (`semantic.typography.lineHeight.*`) |
|---|---:|---|
| `tight` | `1.2` | `compact` |
| `snug` | `1.35` | `heading` |
| `normal` | `1.5` | `body` |
| `relaxed` | `1.65` | `relaxed` |

### 3.5 Letter Spacing (`3` Primitive + `3` Semantic Tokens, `rem`)

| Primitive (`primitive.typography.letterSpacing.*`) | Value | Semantic Mapping (`semantic.typography.letterSpacing.*`) |
|---|---:|---|
| `tight` | `-0.025rem` | `tight` |
| `normal` | `0rem` | `normal` |
| `wide` | `0.025rem` | `wide` |

See [docs/TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md) §5 and §8 for the full summary.

---

## 4. Conceptual / Planned Typography Capabilities (Not Yet Tokenized)

The following typography capabilities are documented as conceptual design guidance and are **Planned / Not Implemented** in `tokens/`:

- **Extended Brand/Editorial Font Registry:** Additional candidate typefaces (Manrope, Plus Jakarta Sans, Lora, Playfair Display, JetBrains Mono) remain conceptual references; verify licensing, loading, and fallback behavior in consuming projects.
- **ExtraBold Weight (`800`):** Not included in v1 JSON (`400`–`700` implemented).
- **Composite DTCG `typography` Tokens:** Current JSON uses individual atomic tokens (`fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`); DTCG composite `typography` tokens are Planned / Not Implemented.
- **Fluid / Responsive Typography Tokens:** Dynamic viewport scaling (`clamp()` / responsive scales) is handled by consumer applications.

---

## 5. Font Pairing & Medium Adaptation Guidelines

### 5.1 Font Pairing Rules
- Prefer a single primary font family when it provides sufficient hierarchy and character.
- Use at most two primary font families when distinct editorial or brand hierarchy justifies it, plus monospace for code/technical data.
- Define explicit roles for each family and verify fallback readability across platforms.

### 5.2 Medium Adaptation
- **Web & UI:** Preserve responsive readability, prevent clipping/overflow, and test `200%` text resize and `400%` zoom reflow.
- **Presentation:** Prioritize legibility at viewing distance and clear slide title hierarchy.
- **Documents:** Verify print readability, paragraph line length (`640–720px` web reading reference), and page breaks.

---

## 6. Accessibility & Readability

- Follow WCAG 2.2 AA contrast targets (`4.5:1` normal text, `3:1` large text).
- Preserve logical heading structure (`h1`–`h6`) and readable line heights (`1.5` default body).
- Never rely on font weight or typographic styling alone to communicate essential meaning.
- Verify rendered legibility, zoom, and reflow in target browsers and devices.

---

## 7. Implementation & Validation Status

| Area | Status | Notes |
|---|---|---|
| Primitive Typography JSON (`23` tokens) | **Implemented & Automated Validated** | `scripts/validate_primitives.py` |
| Semantic Typography JSON (`22` tokens) | **Implemented & Automated Validated** | Resolved across `120` themes via `scripts/build_theme.py` |
| Component typography bindings (Button, Input, Select, Textarea) | **Implemented & Automated Validated** | `scripts/validate_components.py` |
| Extended font registry, weight `800`, composite `typography` tokens | **Planned / Not Implemented** | Conceptual guidance only |
| Browser font rendering, zoom, and responsive reflow tests | **Consumer UI Responsibility (Manual Pending)** | Must be tested in consuming applications |

---

## 8. Document Status

- **Document Version:** 0.1.0
- **Status:** Active MVP Foundation (Core Typography Tokenized)
- **Authoritative Token Sources:** [tokens/primitives/typography.json](../../tokens/primitives/typography.json), [tokens/semantic/typography.json](../../tokens/semantic/typography.json)
