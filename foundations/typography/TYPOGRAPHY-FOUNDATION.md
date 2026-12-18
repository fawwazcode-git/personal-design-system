
# Typography Foundation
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

The Typography Foundation defines a consistent, readable, and adaptable typography system for all supported design profiles and mediums.

It establishes font selection, typography hierarchy, sizing, weights, line height, letter spacing, font pairing, and accessibility requirements.

## 2. Core Principles

- Readability Before Decoration.
- Clear Visual Hierarchy.
- Consistency Across Projects.
- Context-Based Font Selection.
- Responsive Typography.
- Accessibility and Legibility.
- Medium-Specific Adaptation.

Typography consistency does not require every project to use identical font families.

## 3. Typography Architecture

The system consists of:

1. Core Typography.
2. Typography Scale.
3. Font Families.
4. Font Weights.
5. Line Height.
6. Letter Spacing.
7. Typography Profiles.
8. Font Pairing Rules.
9. Accessibility and Readability.

Core typography establishes shared defaults. Typography profiles adapt font character to project context.

## 4. Typography Scale

The following scale defines initial default sizes.

| Token | Size |
|---|---:|
| Display | 48 px |
| H1 | 36 px |
| H2 | 30 px |
| H3 | 24 px |
| H4 | 20 px |
| Body Large | 18 px |
| Body | 16 px |
| Body Small | 14 px |
| Caption | 12 px |

### 4.1 Scale Rules

- Sizes are flexible defaults, not absolute restrictions.
- Display typography may use 56–72 px when justified.
- Caption 12 px is a recommended lower bound, not a universal restriction.
- Maintain a clear hierarchy between headings and body text.
- Avoid unnecessary typography sizes.
- Use fluid or responsive typography where appropriate.

### 4.2 Medium Adaptation

**Web & UI**
- Use responsive typography.
- Preserve readability across viewport sizes.
- Prevent clipping and overflow.

**Presentation**
- Prioritize readability from a distance.
- Avoid excessively small text.
- Use clear slide title and content hierarchy.

**Documents**
- Consider print size and page dimensions.
- Maintain comfortable paragraph readability.
- Use consistent heading hierarchy.

## 5. Font Families

The initial font registry contains six font families.

| Font Family | Profile | Fallback |
|---|---|---|
| Inter | General UI | Arial |
| Manrope | Modern & Expressive | Arial |
| Plus Jakarta Sans | Friendly & Modern | Arial |
| Lora | Editorial Serif | Georgia |
| Playfair Display | Display Serif | Georgia |
| JetBrains Mono | Technical | Consolas |

### 5.1 Font Selection Rules

- Select fonts based on project context and visual identity.
- Sans-serif is the general default for UI and informational content.
- Serif may be used for editorial or expressive hierarchy.
- Monospace is intended for code, technical data, and appropriate technical elements.
- Check font availability, licensing, and embedding requirements.
- Fallback fonts must preserve acceptable readability.

Font availability is not guaranteed across devices.

### 5.2 Typography Profiles

**General UI**
- Inter.
- Clear and neutral.
- Suitable for interfaces and informational content.

**Modern & Expressive**
- Manrope.
- Contemporary and distinctive.
- Suitable for modern digital products.

**Friendly & Modern**
- Plus Jakarta Sans.
- Approachable and readable.
- Suitable for education and modern services.

**Editorial Serif**
- Lora.
- Suitable for long-form editorial content.

**Display Serif**
- Playfair Display.
- Suitable for selected headings and visual emphasis.

**Technical**
- JetBrains Mono.
- Suitable for code and technical information.

These profiles are references, not mandatory font assignments.

## 6. Font Weight System

The system defines five weight levels.

| Weight | Numeric Value |
|---|---:|
| Regular | 400 |
| Medium | 500 |
| SemiBold | 600 |
| Bold | 700 |
| ExtraBold | 800 |

### 6.1 Weight Rules

- Use weights that are actually available in the selected font.
- Avoid excessive weight variation.
- Use stronger weights for hierarchy and emphasis.
- Maintain readability and consistent visual balance.
- Do not rely on font weight alone to communicate meaning.

## 7. Line Height System

| Typography Role | Line Height |
|---|---:|
| Display | 1.1 |
| Heading | 1.2 |
| Body Large | 1.6 |
| Body | 1.5 |
| Body Small | 1.5 |
| Caption | 1.4 |

### 7.1 Line Height Rules

- Line height must support readability.
- Large headings may use tighter line height.
- Long-form content requires comfortable spacing.
- Adjust line height according to font characteristics and medium.
- Prevent text collision and clipping.

## 8. Letter Spacing System

| Typography Role | Letter Spacing |
|---|---:|
| Display | -0.03em |
| H1–H2 | -0.02em |
| H3–H4 | -0.01em |
| Body | 0em |
| Body Small | 0em |
| Caption | +0.01em |
| Label / Overline | +0.05em |

### 8.1 Letter Spacing Rules

- Tight tracking is suitable for selected large headings.
- Body text generally uses normal letter spacing.
- Positive tracking may support uppercase labels.
- Avoid excessive letter spacing.
- Adapt tracking to the selected font and actual rendered output.

## 9. Font Pairing Rules

### 9.1 Single-Family Default

Using one font family is preferred when it provides sufficient hierarchy and character.

### 9.2 Two-Family Pairing

Use two primary font families when distinct roles or visual character justify the pairing.

Examples:
- Inter + Playfair Display.
- Manrope + Lora.
- Plus Jakarta Sans + Inter.

These are examples, not mandatory combinations.

### 9.3 Pairing Constraints

- Maximum two primary font families per design.
- Monospace may be added for code or technical elements.
- Define clear roles for each font.
- Maintain visual compatibility.
- Avoid unnecessary font combinations.
- Adapt pairings to the medium.

## 10. Accessibility & Readability

Typography must support accessible and comfortable reading.

### 10.1 Contrast

Follow WCAG AA contrast targets:

| Text Type | Minimum Contrast |
|---|---:|
| Normal Text | 4.5:1 |
| Large Text | 3:1 |

### 10.2 Readability Rules

- 16 px is the default Body size for general UI, not a universal requirement.
- Avoid excessively small important text.
- Maintain comfortable line length.
- Use sufficient line height.
- Preserve logical heading hierarchy.
- Do not rely on typography styling alone to communicate meaning.

### 10.3 Responsive Readability

For web interfaces:
- Test text at different viewport widths.
- Test zoom and reflow.
- Prevent clipping and horizontal overflow.
- Consider WCAG reflow requirements, including 400% zoom where applicable.

For presentations:
- Test viewing distance.
- Keep important information readable when projected.

For documents:
- Test print readability.
- Check page breaks and text layout.

## 11. Typography Usage Guidelines

- Use hierarchy consistently.
- Avoid excessive font sizes and weights.
- Maintain sufficient contrast.
- Use font pairing intentionally.
- Preserve readability across mediums.
- Adapt typography to project identity without breaking core hierarchy.
- Do not use decorative typography at the expense of clarity.

## 12. Validation Checklist

Typography validation must include:

- Font availability and fallback behavior.
- Correct typography scale.
- Heading hierarchy.
- Font weight availability.
- Line height and letter spacing.
- Contrast compliance.
- Responsive readability.
- Zoom and reflow behavior.
- Presentation viewing distance.
- Document print readability.
- Text clipping and overflow.
- Cross-browser rendering where applicable.

A specification is not considered technically validated until it has been tested.

## 13. Token Relationship

Typography values will eventually be implemented through the Design Token architecture:

Primitive → Semantic → Component.

The JSON DTCG token package will become the machine-readable source of truth after implementation.

This document defines human-readable typography rules and specifications.

See:
- `docs/TOKEN-REFERENCE.md`
- `docs/MASTER-SPECIFICATION.md`

## 14. Validation Status

| Validation Area | Status |
|---|---|
| Typography architecture | Approved Draft |
| Typography scale | Approved Draft |
| Font families | Approved Draft |
| Font weights | Approved Draft |
| Line height | Approved Draft |
| Letter spacing | Approved Draft |
| Font pairing | Approved Draft |
| Accessibility rules | Approved Draft |
| Font rendering tests | Pending Validation |
| Responsive typography tests | Pending Validation |
| Token implementation | Pending Implementation |

## 15. Document Status

**Document Version:** 0.1.0

**Document Status:** Draft

**Decision Status:** Approved Draft

**Implementation Status:** Not yet implemented as a complete typography token package.

**Validation Status:** Pending technical verification.

Approval of the conceptual specification does not mean all typography combinations have passed technical or accessibility testing.
