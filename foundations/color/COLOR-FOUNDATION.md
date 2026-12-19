
# Color Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Draft |
| Decision Status | Approved Draft |
| Related Documents | MASTER-SPECIFICATION.md, DECISION-REGISTER.md, TOKEN-REFERENCE.md |

---

## 1. Purpose

The Color Foundation defines a reusable, adaptive color system for all supported design profiles and mediums.

It establishes color selection principles, palette collections, neutral colors, semantic colors, text colors, border colors, theme behavior, and accessibility requirements.

## 2. Core Principles

- Context-Based Color Selection.
- Balanced Color Usage.
- Consistent Semantic Meaning.
- Theme Independence.
- Accessibility Before Decoration.
- Adaptability Across Design Profiles and Mediums.

Color consistency does not require every project to use the same palette.

## 3. Color System Architecture

The color system consists of:

1. Brand Color Palettes.
2. Neutral Color System.
3. Semantic Color System.
4. Text Color System.
5. Border Color System.
6. Theme Management.
7. Color Usage Rules.
8. Accessibility and Contrast Validation.

## 4. Brand Color Palettes

The system uses multiple palette families.

AI selects a suitable palette based on:
- Brand identity.
- Target audience.
- Industry context.
- Project objectives.
- Desired visual mood.
- Accessibility requirements.

Industry categories are references, not mandatory mappings.

### 4.1 Technology & Corporate

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Corporate Blue | #142B4A | #2563EB | #06B6D4 |
| Cyber Tech | #0B1120 | #1D4ED8 | #22D3EE |
| Modern SaaS | #334155 | #3B82F6 | #38BDF8 |

### 4.2 Nature & Sustainability

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Forest Green | #183A2D | #3F7652 | #A3B18A |
| Fresh Organic | #52796F | #84A98C | #E9C46A |
| Earthy Natural | #606C38 | #A68A64 | #DDA15E |

### 4.3 Luxury & Premium

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Classic Luxury | #171717 | #C5A46D | #F5F0E8 |
| Modern Luxury | #292524 | #A8A29E | #D6C5A5 |
| Soft Luxury | #6B5B50 | #B8A99A | #F1E9DC |

### 4.4 Food & Beverage

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Coffee & Warm | #5C4033 | #C4A484 | #D97745 |
| Fresh & Natural | #52796F | #CAD2C5 | #E9C46A |
| Modern & Playful | #F26B5B | #F4A261 | #264653 |
| Artisan & Rustic | #9C4A32 | #B08968 | #E6CCB2 |

### 4.5 Creative & Digital

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Digital Violet | #312E81 | #6366F1 | #A78BFA |
| Vibrant Creative | #E63946 | #F4A261 | #6A4C93 |
| Modern Gradient | #2563EB | #7C3AED | #06B6D4 |

### 4.6 Minimal & Editorial

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Pure Minimal | #171717 | #737373 | #D4D4D4 |
| Editorial Classic | #292524 | #A8A29E | #B08968 |
| Warm Minimal | #57534E | #A8A29E | #D6C5B5 |
| Monochrome | #000000 | #666666 | #FFFFFF |

Each palette defines three initial brand colors:
- Primary.
- Secondary.
- Accent.

Neutral colors are managed separately.

These palette values are conceptual defaults and must undergo contrast testing before implementation.

## 5. Neutral Color System

Three neutral profiles are available.

### 5.1 Pure Neutral

| Token | HEX |
|---|---|
| Neutral 950 | #0A0A0A |
| Neutral 900 | #171717 |
| Neutral 700 | #404040 |
| Neutral 500 | #737373 |
| Neutral 300 | #D4D4D4 |
| Neutral 200 | #E5E5E5 |
| Neutral 100 | #F5F5F5 |
| Neutral 50 | #FAFAFA |
| White | #FFFFFF |

### 5.2 Cool Neutral

| Token | HEX |
|---|---|
| Neutral 950 | #0B1120 |
| Neutral 900 | #111827 |
| Neutral 700 | #374151 |
| Neutral 500 | #6B7280 |
| Neutral 300 | #CBD5E1 |
| Neutral 200 | #E2E8F0 |
| Neutral 100 | #F1F5F9 |
| Neutral 50 | #F8FAFC |
| White | #FFFFFF |

### 5.3 Warm Neutral

| Token | HEX |
|---|---|
| Neutral 950 | #1C1917 |
| Neutral 900 | #292524 |
| Neutral 700 | #57534E |
| Neutral 500 | #78716C |
| Neutral 300 | #D6D3D1 |
| Neutral 200 | #E7E5E4 |
| Neutral 100 | #F5F5F4 |
| Neutral 50 | #FAFAF9 |
| White | #FFFFFF |

Neutral profiles provide the foundation for backgrounds, surfaces, text, and borders.

## 6. Semantic Color System

Semantic colors communicate system meaning independently of brand palettes.

Four categories are defined:

- Success.
- Error.
- Warning.
- Info.

Each category uses four roles:

- **Default:** The primary status color used for icons, indicators, and informative visual elements.
- **Background:** The background color of a status-related component.
- **Foreground:** The text and content color displayed on the status background.
- **Border:** The border color used to separate status-related components. When a border is necessary to identify a component or communicate information, it must achieve at least 3:1 contrast against adjacent colors. Decorative borders are not required to meet this threshold.

### 6.1 Primitive-to-Semantic Mapping

The current JSON implementation separates status color values into Primitive Color families and Semantic Color roles.

Primitive status color families:

| Semantic Category | Primitive Family |
|---|---|
| Success | `primitive.color.green` |
| Error | `primitive.color.red` |
| Warning | `primitive.color.amber` |
| Info | `primitive.color.blue` |

Each family provides five primitive scales, with four mapped to Semantic Color roles:

| Semantic Role | Primitive Scale |
|---|---|
| Default | `600` |
| Background | `50` |
| Foreground | `800` |
| Border | `400` |

The mapping is implemented through aliases in:

- `tokens/primitives/color.json`
- `tokens/semantic/color.json`

This separation allows Semantic Color roles to maintain consistent system meaning independently of the selected brand palette.

Role usage requirements:

- Default must provide sufficient contrast against its adjacent background when used as an informative visual element.
- Background must support readable foreground content.
- Foreground must meet WCAG 2.2 AA text contrast requirements against its intended background: 4.5:1 for normal text and 3:1 for large text.
- Border must provide sufficient contrast when it is necessary to identify a component or communicate meaningful information.
- Decorative use alone must not determine semantic color selection.

Semantic colors must not be used purely for decoration.

## 7. Text Color System

Text colors use six semantic roles:

- text-primary
- text-secondary
- text-tertiary
- text-disabled
- text-inverse
- text-link

### 7.1 Light Mode

| Neutral Profile | Primary | Secondary | Tertiary | Disabled | Inverse | Link |
|---|---|---|---|---|---|---|
| Pure | #171717 | #404040 | #737373 | #A3A3A3 | #FFFFFF | #2563EB |
| Cool | #111827 | #374151 | #6B7280 | #9CA3AF | #FFFFFF | #2563EB |
| Warm | #292524 | #57534E | #78716C | #A8A29E | #FFFFFF | #2563EB |

### 7.2 Dark Mode

| Neutral Profile | Primary | Secondary | Tertiary | Disabled | Inverse | Link |
|---|---|---|---|---|---|---|
| Pure | #FAFAFA | #D4D4D4 | #A3A3A3 | #737373 | #171717 | #60A5FA |
| Cool | #F9FAFB | #D1D5DB | #9CA3AF | #6B7280 | #111827 | #60A5FA |
| Warm | #FAFAF9 | #D6D3D1 | #A8A29E | #78716C | #292524 | #60A5FA |

Disabled text requires careful contrast evaluation and must remain distinguishable from active content.

## 8. Border Color System

Six semantic roles are defined:

- border-default
- border-subtle
- border-strong
- border-focus
- border-disabled
- border-error

### 8.1 Light Mode

| Neutral Profile | Default | Subtle | Strong | Focus | Disabled | Error |
|---|---|---|---|---|---|---|
| Pure | #D4D4D4 | #E5E5E5 | #A3A3A3 | #2563EB | #E5E5E5 | #DC2626 |
| Cool | #CBD5E1 | #E2E8F0 | #94A3B8 | #2563EB | #E2E8F0 | #DC2626 |
| Warm | #D6D3D1 | #E7E5E4 | #A8A29E | #2563EB | #E7E5E4 | #DC2626 |

### 8.2 Dark Mode

| Neutral Profile | Default | Subtle | Strong | Focus | Disabled | Error |
|---|---|---|---|---|---|---|
| Pure | #404040 | #262626 | #737373 | #60A5FA | #262626 | #F87171 |
| Cool | #374151 | #1F2937 | #6B7280 | #60A5FA | #1F2937 | #F87171 |
| Warm | #57534E | #44403C | #78716C | #60A5FA | #44403C | #F87171 |

Focus indicators must be clearly visible and evaluated against the relevant background and adjacent colors.

## 9. Color Usage Rules

Color hierarchy:

1. Neutral.
2. Primary.
3. Secondary.
4. Accent.
5. Semantic.

The 60–30–10 rule may be used as a flexible visual heuristic, not a mandatory formula.

Additional rules:
- Maintain readable text contrast.
- Use accent colors selectively.
- Keep semantic meanings consistent.
- Do not communicate important status through color alone.
- Avoid unnecessary color variation.
- Select color combinations based on actual context.

## 10. Theme Management

The system supports:

- Light.
- Dark.
- System.

Rules:
- Semantic token names remain consistent across themes.
- Theme mappings determine actual color values.
- Dark mode must not simply invert light mode.
- Explicit user preference takes priority over system preference.
- System mode follows the operating system preference.
- Light mode is the fallback when system preference cannot be detected.

All supported profile and theme combinations require validation.

## 11. Accessibility & Contrast Requirements

The initial accessibility targets follow WCAG AA:

| Element | Minimum Contrast |
|---|---:|
| Normal Text | 4.5:1 |
| Large Text | 3:1 |
| Meaningful UI Components | 3:1 |

Validation must include:
- Light and Dark modes.
- All Neutral Profiles.
- Brand palette combinations.
- Semantic colors.
- Text and border combinations.
- Focus indicators.
- Status indicators and non-color alternatives.

A 3:1 contrast ratio alone does not establish full compliance with all WCAG 2.2 focus appearance requirements.

Any failing combination must be corrected before being treated as validated.

## 12. Token Relationship

Color values are eventually implemented through the Design Token architecture:

Primitive → Semantic → Component.

The JSON DTCG token package will become the machine-readable source of truth after implementation.

This document defines the human-readable color rules and specifications.

See:
- `docs/TOKEN-REFERENCE.md`
- `docs/MASTER-SPECIFICATION.md`

## 13. Validation Status

| Validation Area | Status |
|---|---|
| Palette definitions | Approved Draft |
| Neutral profiles | Approved Draft |
| Semantic colors | Approved Draft |
| Text colors | Approved Draft |
| Border colors | Approved Draft |
| Theme architecture | Approved Draft |
| Contrast testing | Partially Validated |
| Token implementation | Partially Implemented |
| Combination testing | Pending Validation |

The current contrast validation includes testing of:

- Semantic foreground colors against their defined backgrounds.
- Semantic default colors against their defined backgrounds when used as informative visual elements.
- Semantic border colors against their defined backgrounds.

Results:

- All tested foreground combinations meet their applicable text contrast thresholds.
- All tested default combinations meet the 3:1 non-text contrast threshold.
- All four tested semantic border combinations meet the 3:1 non-text contrast threshold against their defined backgrounds.

The tested semantic border contrast ratios are:

| Semantic Category | Contrast Ratio |
|---|---:|
| Success | 3.50:1 |
| Error | 3.51:1 |
| Warning | 3.50:1 |
| Info | 3.50:1 |

Therefore, the tested semantic border values meet the minimum contrast requirement against their defined backgrounds. Other combinations and usage contexts still require validation.

This is a partial validation, not a complete WCAG conformance assessment.

## 14. Document Status

**Document Version:** 0.1.0

**Document Status:** Draft

**Decision Status:** Approved Draft

**Implementation Status:** Partially implemented. Primitive Color and Semantic Color tokens are available in JSON. Remaining color token categories and mappings are pending implementation.

**Validation Status:** Partial technical validation completed. Full contrast validation, broader token combination testing, and DTCG compatibility verification remain pending.

Approval of the conceptual specification does not mean that all color combinations have passed accessibility testing.
