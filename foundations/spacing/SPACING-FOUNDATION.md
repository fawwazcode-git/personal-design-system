
# Spacing Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Draft |
| Decision Status | Proposed Draft |
| Related Documents | MASTER-SPECIFICATION.md, DECISION-REGISTER.md, TOKEN-REFERENCE.md |

---

## 1. Purpose

The Spacing Foundation defines a consistent and adaptive spacing system for all supported design profiles and mediums.

It establishes spacing scales, layout gaps, padding, margins, component spacing, density profiles, and responsive spacing behavior.

## 2. Core Principles

- Consistency Before Arbitrary Values.
- Clear Visual Grouping.
- Predictable Spacing Relationships.
- Responsive Adaptability.
- Content-Driven Layout.
- Balanced Visual Density.
- Accessibility and Readability.

Spacing should establish visual relationships rather than merely fill empty space.

## 3. Spacing Architecture

The system consists of:

1. Base Unit.
2. Spacing Scale.
3. Semantic Spacing Tokens.
4. Component Spacing.
5. Layout Spacing.
6. Responsive Spacing.
7. Density Profiles.
8. Validation Rules.

## 4. Base Unit

The default spacing base unit is **4 px**.

The system uses a 4 px foundation to establish predictable spacing relationships.

An 8 px rhythm may be used for larger structural spacing.

Rules:
- Prefer values from the defined spacing scale.
- Avoid arbitrary spacing values when an existing token is appropriate.
- Allow contextual exceptions when the layout requires them.
- Maintain visual consistency between related components.

## 5. Spacing Scale

The initial spacing scale is:

| Token | Value |
|---|---:|
| space-0 | 0 px |
| space-1 | 4 px |
| space-2 | 8 px |
| space-3 | 12 px |
| space-4 | 16 px |
| space-5 | 20 px |
| space-6 | 24 px |
| space-8 | 32 px |
| space-10 | 40 px |
| space-12 | 48 px |
| space-16 | 64 px |
| space-20 | 80 px |
| space-24 | 96 px |
| space-32 | 128 px |

### 5.1 Scale Rules

- The scale is based on a 4 px base unit.
- Not every spacing value must be used in every project.
- Small values support compact relationships.
- Medium values support component and section spacing.
- Large values support page-level separation.
- Values may be extended when justified by project requirements.

## 6. Semantic Spacing Tokens

Semantic tokens describe spacing by purpose rather than raw numerical value.

Initial semantic roles:

| Token | Default Reference | Purpose |
|---|---|---|
| spacing-inline-xs | space-1 | Minimal inline separation |
| spacing-inline-sm | space-2 | Compact inline separation |
| spacing-inline-md | space-3 | Standard inline separation |
| spacing-inline-lg | space-4 | Generous inline separation |
| spacing-stack-xs | space-2 | Tight vertical grouping |
| spacing-stack-sm | space-3 | Compact vertical grouping |
| spacing-stack-md | space-4 | Standard vertical grouping |
| spacing-stack-lg | space-6 | Generous vertical grouping |
| spacing-section-sm | space-8 | Small section separation |
| spacing-section-md | space-12 | Standard section separation |
| spacing-section-lg | space-16 | Large section separation |
| spacing-container | space-6 | Default container padding |

These are initial mappings. Semantic values may adapt to the selected medium and density profile.

## 7. Component Spacing

Component spacing establishes internal and external relationships.

### 7.1 Buttons

| Button Size | Vertical Padding | Horizontal Padding |
|---|---:|---:|
| Small | 8 px | 12 px |
| Medium | 10 px | 16 px |
| Large | 12 px | 24 px |

Button dimensions must also account for typography, borders, icons, and minimum target size.

### 7.2 Form Controls

| Element | Default Spacing |
|---|---:|
| Label to Input | 8 px |
| Input Internal Horizontal Padding | 12 px |
| Input Internal Vertical Padding | 10 px |
| Input to Helper Text | 4 px |
| Form Field to Form Field | 16 px |

### 7.3 Cards

| Element | Default Spacing |
|---|---:|
| Card Internal Padding | 24 px |
| Card Title to Description | 8 px |
| Card Content to Actions | 16 px |
| Card to Card | 16 px |

### 7.4 Component Rules

- Preserve predictable internal spacing.
- Use spacing to establish hierarchy.
- Avoid inconsistent padding between similar components.
- Adapt component spacing to density requirements.
- Do not reduce interactive target dimensions below accessibility requirements.

## 8. Layout Spacing

Layout spacing controls relationships between larger structural elements.

### 8.1 Page Layout

| Element | Default Spacing |
|---|---:|
| Page Horizontal Padding | 24 px |
| Page Vertical Padding | 32 px |
| Section Gap | 48 px |
| Major Section Gap | 64 px |
| Content Group Gap | 24 px |

### 8.2 Grid Gaps

| Layout Context | Default Gap |
|---|---:|
| Compact Grid | 12 px |
| Standard Grid | 16 px |
| Spacious Grid | 24 px |
| Large Editorial Grid | 32 px |

### 8.3 Layout Rules

- Use consistent alignment and spacing relationships.
- Avoid excessive empty space without purpose.
- Prioritize content hierarchy.
- Adapt gaps according to available viewport space.
- Maintain comfortable separation between unrelated content.

## 9. Responsive Spacing

Spacing must adapt to viewport size and content requirements.

### 9.1 Responsive Guidelines

**Small Viewports**
- Reduce page-level padding where appropriate.
- Maintain sufficient component spacing.
- Prevent horizontal overflow.
- Preserve touch target requirements.

**Medium Viewports**
- Use balanced container spacing.
- Adjust grid gaps based on available width.
- Maintain readable content density.

**Large Viewports**
- Allow larger section separation.
- Use controlled content widths.
- Avoid excessive stretching of content.
- Preserve consistent alignment.

### 9.2 Responsive Rules

- Responsive spacing should use defined tokens where possible.
- Fluid spacing may be used when justified.
- Avoid abrupt spacing changes between breakpoints.
- Content requirements take priority over rigid numerical rules.

## 10. Density Profiles

Three density profiles are supported.

### 10.1 Compact

Intended for:
- Data-dense dashboards.
- Administrative interfaces.
- Technical tables.
- Information-heavy applications.

Characteristics:
- Reduced non-essential spacing.
- Compact component layouts.
- Efficient information presentation.

Compact density must not compromise readability or accessibility.

### 10.2 Comfortable

Intended for:
- General web applications.
- SaaS interfaces.
- Business applications.
- General informational interfaces.

Characteristics:
- Balanced component spacing.
- Clear grouping.
- Comfortable reading and interaction.

This is the default density profile.

### 10.3 Spacious

Intended for:
- Editorial layouts.
- Marketing websites.
- Premium experiences.
- Presentation-oriented interfaces.

Characteristics:
- Generous whitespace.
- Strong visual separation.
- Reduced information density.

## 11. Spacing Usage Rules

- Prefer semantic spacing tokens.
- Use consistent spacing between related elements.
- Maintain clear visual grouping.
- Avoid arbitrary one-off values.
- Use whitespace intentionally.
- Keep interactive elements sufficiently separated.
- Do not use spacing as a substitute for clear information architecture.

## 12. Accessibility Requirements

Spacing must support comfortable interaction and content comprehension.

Requirements:
- Interactive targets must meet applicable WCAG 2.2 target-size requirements.
- Provide sufficient separation between interactive elements.
- Avoid text clipping caused by fixed dimensions.
- Support text resizing and zoom.
- Preserve readable content flow.
- Ensure spacing changes do not hide information.

Spacing alone does not establish accessibility compliance.

## 13. Token Relationship

Spacing values will eventually be implemented through the Design Token architecture:

Primitive → Semantic → Component.

The JSON DTCG token package will become the machine-readable source of truth after implementation.

This document defines human-readable spacing rules and specifications.

See:
- `docs/TOKEN-REFERENCE.md`
- `docs/MASTER-SPECIFICATION.md`

## 14. Validation Checklist

Spacing validation must include:

- Base unit consistency.
- Spacing scale consistency.
- Semantic token mappings.
- Component padding and gaps.
- Page and section spacing.
- Grid spacing.
- Responsive behavior.
- Compact, Comfortable, and Spacious density.
- Interactive target dimensions.
- Text resizing and zoom.
- Content overflow.
- Visual consistency across mediums.

A spacing specification is not technically validated until it has been tested in actual implementations.

## 15. Validation Status

| Validation Area | Status |
|---|---|
| Base unit | Proposed Draft |
| Spacing scale | Proposed Draft |
| Semantic spacing | Proposed Draft |
| Component spacing | Proposed Draft |
| Layout spacing | Proposed Draft |
| Responsive spacing | Proposed Draft |
| Density profiles | Proposed Draft |
| Accessibility rules | Proposed Draft |
| Token implementation | Pending Implementation |
| Responsive testing | Pending Validation |
| Component testing | Pending Validation |

## 16. Document Status

**Document Version:** 0.1.0

**Document Status:** Draft

**Decision Status:** Proposed Draft

**Implementation Status:** Not yet implemented as a complete spacing token package.

**Validation Status:** Pending technical verification.

This specification is a proposed foundation and requires review before being treated as an approved system standard.
