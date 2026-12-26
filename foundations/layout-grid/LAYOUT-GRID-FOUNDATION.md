
# Layout & Grid Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Conceptual Foundation (Layout/Breakpoint Tokens Planned) |
| Last Updated | 2026-12-26 |
| Decision Status | Conceptual Guidance (Consumes Implemented `semantic.dimension.spacing.*`) |
| Related Documents | [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md), [DECISION-REGISTER.md](../../docs/DECISION-REGISTER.md), [TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md), [SPACING-FOUNDATION.md](../spacing/SPACING-FOUNDATION.md), [RESPONSIVE-FOUNDATION.md](../responsive/RESPONSIVE-FOUNDATION.md) |

---

## 1. Purpose

The Layout & Grid Foundation defines structural layout rules for organizing content, components, and visual hierarchy across supported design profiles and mediums.

It establishes container behavior, grid structures, columns, gutters, alignment, content width, and layout adaptation.

## 2. Core Principles

- Content-First Layout.
- Consistent Alignment.
- Predictable Grid Structure.
- Responsive Adaptability.
- Visual Hierarchy.
- Controlled Content Width.
- Structural Consistency.

Layout should organize information clearly rather than force content into an arbitrary structure.

## 3. Layout Architecture

The layout system consists of:

1. Layout Containers.
2. Grid System.
3. Column Structure.
4. Gutter System.
5. Alignment Rules.
6. Content Width.
7. Breakpoint Relationships.
8. Layout Profiles.
9. Responsive Adaptation.

## 4. Container System

Containers control the maximum content width and horizontal alignment of page content.

### 4.1 Container Types

| Container | Purpose |
|---|---|
| Fluid | Uses available viewport width |
| Standard | Provides controlled content width |
| Narrow | Supports focused reading |
| Wide | Supports dashboards and complex layouts |
| Full Width | Uses the entire available content area |

### 4.2 Conceptual Container Widths *(Aligned with `MASTER-SPECIFICATION.md` §2.4.1 — No Container JSON Tokens Yet)*

| Container | Maximum Width |
|---|---:|
| Narrow | 640 px |
| Standard | 960 px |
| Wide | 1200 px |
| Extra Wide | 1440 px |
| Fluid | 100% |

These values are conceptual starting guidelines and may adapt to content and medium. Container width tokens are **Planned / Not Implemented**.

### 4.3 Container Rules

- Center containers when appropriate.
- Maintain consistent horizontal padding.
- Prevent content from exceeding intended reading widths.
- Use fluid containers when the content requires them.
- Avoid unnecessary full-width text layouts.
- Account for sidebars and navigation regions.

## 5. Grid System

The default web layout uses a 12-column grid.

### 5.1 Grid Configuration

| Property | Default |
|---|---|
| Columns | 12 |
| Alignment | Flexible |
| Gutter | 24 px |
| Container | Standard or Wide |
| Column Width | Flexible |

### 5.2 Grid Variations

| Grid | Recommended Context |
|---|---|
| 2 Columns | Simple content layouts |
| 3 Columns | Cards and feature groups |
| 4 Columns | Compact dashboards |
| 6 Columns | Split content and complex layouts |
| 12 Columns | General responsive web layouts |

The 12-column grid is a default structure, not a mandatory layout for every project.

### 5.3 Grid Rules

- Use consistent gutters.
- Preserve logical content alignment.
- Avoid unnecessary nested grids.
- Allow content-driven column widths where appropriate.
- Prevent uneven spacing without design justification.

## 6. Gutter System

Gutters define the separation between grid columns.

| Gutter Profile | Default Value |
|---|---:|
| Compact | 12 px |
| Standard | 24 px |
| Spacious | 32 px |
| Editorial | 40 px |

### 6.1 Gutter Rules

- Select gutters based on content density.
- Keep related columns visually connected.
- Maintain sufficient separation between unrelated content.
- Adapt gutters to available viewport width.
- Avoid horizontal overflow.

Gutter values may reference the Spacing Foundation scale.

## 7. Alignment Rules

Alignment establishes relationships between content elements.

### 7.1 Primary Alignment Types

- Left Alignment.
- Center Alignment.
- Right Alignment.
- Vertical Alignment.
- Baseline Alignment.
- Grid Alignment.

### 7.2 Alignment Principles

- Alignment represents information structure, not merely symmetry.
- Related elements should share logical alignment.
- Headings should align with their associated content.
- Form controls should maintain consistent alignment.
- Grid-based content should follow predictable boundaries.
- Center alignment should be used when it supports the content purpose.

### 7.3 Alignment Exceptions

Asymmetric layouts are allowed when they improve:
- Information hierarchy.
- Visual balance.
- Content flow.
- Brand expression.
- Reading direction.

Exceptions must not compromise usability.

## 8. Content Width

Content width affects readability and information density.

### 8.1 Recommended Widths

| Content Type | Recommended Maximum Width |
|---|---:|
| Long-form Reading | 640–720 px |
| General Content | 960 px |
| Dashboard Content | 1200–1440 px |
| Wide Data Visualization | Context-dependent |
| Full-width Media | Available container width |

These values are starting references, not strict restrictions.

### 8.2 Content Width Rules

- Prioritize readability for long-form text.
- Allow wider layouts for data-heavy interfaces.
- Avoid excessively long text lines.
- Preserve sufficient whitespace.
- Adapt width to content complexity.

## 9. Breakpoint Relationships

The layout system uses responsive viewport categories.

### 9.1 Initial Breakpoint Reference

| Category | Viewport Width |
|---|---:|
| Small | Below 640 px |
| Medium | 640–1023 px |
| Large | 1024–1279 px |
| Extra Large | 1280 px and above |

These are initial reference values and must be validated against actual content.

### 9.2 Breakpoint Rules

- Breakpoints should respond to content needs.
- Avoid choosing breakpoints solely based on device names.
- Components may use different adaptation thresholds.
- Layout transitions should preserve content hierarchy.
- Prevent unintended overflow during viewport changes.

## 10. Layout Profiles

The system supports several layout profiles.

### 10.1 Standard Layout

Intended for:
- General websites.
- Business applications.
- Informational interfaces.

Characteristics:
- Controlled content width.
- Consistent alignment.
- Balanced whitespace.

### 10.2 Dashboard Layout

Intended for:
- SaaS applications.
- Analytics platforms.
- Administrative interfaces.

Characteristics:
- Structured content regions.
- Sidebar support.
- Flexible data grids.
- Efficient information density.

### 10.3 Editorial Layout

Intended for:
- Articles.
- Publications.
- Long-form content.
- Digital magazines.

Characteristics:
- Narrow reading columns.
- Strong typography hierarchy.
- Asymmetric compositions where appropriate.

### 10.4 Marketing Layout

Intended for:
- Landing pages.
- Product websites.
- Campaign pages.

Characteristics:
- Strong visual hierarchy.
- Flexible hero sections.
- Distinct content blocks.
- Clear calls to action.

### 10.5 Presentation Layout

Intended for:
- Slide decks.
- Educational presentations.
- Business presentations.

Characteristics:
- Clear content zones.
- Consistent slide margins.
- Controlled information density.
- Strong visual alignment.

These profiles are starting configurations and may be adapted to project requirements.

## 11. Responsive Adaptation

Layouts must adapt to available space and content requirements.

### 11.1 Small Viewports

- Reduce column complexity.
- Stack content when necessary.
- Preserve readable content widths.
- Prevent horizontal scrolling unless the content requires it.
- Maintain sufficient spacing between interactive elements.

### 11.2 Medium Viewports

- Use flexible column structures.
- Adapt sidebars and navigation.
- Preserve visual hierarchy.
- Adjust gutters and container padding.

### 11.3 Large Viewports

- Use wider containers where justified.
- Support multi-column layouts.
- Preserve controlled reading widths.
- Avoid unnecessary stretching.

### 11.4 Responsive Rules

- Use fluid dimensions where appropriate.
- Avoid fixed widths that cause overflow.
- Test intermediate viewport widths.
- Preserve content order and logical reading flow.
- Ensure zoom and reflow behavior remain usable.

## 12. Layout Usage Guidelines

- Select layouts based on content structure.
- Prefer reusable grid patterns.
- Maintain predictable alignment.
- Use containers consistently.
- Avoid unnecessary nesting.
- Adapt layouts to the target medium.
- Prioritize content hierarchy over decorative complexity.

## 13. Accessibility Requirements

Layout decisions must support accessible navigation and content consumption.

Requirements:
- Preserve logical reading order.
- Maintain meaningful heading hierarchy.
- Support keyboard navigation.
- Avoid clipping or hiding essential content.
- Support text resizing and zoom.
- Preserve content relationships when layouts change.
- Avoid communicating relationships through position alone.

Visual order must not conflict with the underlying semantic reading order.

## 14. Token Relationship & Implementation Boundary

Layout design distinguishes three clear categories:

1. **Implemented Semantic Dimensions (Available Now in [tokens/semantic/dimension.json](../../tokens/semantic/dimension.json)):**
   - `semantic.dimension.spacing.layout.pageGutter` (`24px`) and `semantic.dimension.spacing.layout.contentGap` (`32px`).
   - `semantic.dimension.spacing.section.{compact, default, spacious}` (`24px`, `40px`, `48px`).
   - `semantic.dimension.spacing.{inline, block}.*` (`4px`–`16px`) and `semantic.dimension.inset.*` (`4px`–`16px`).
2. **Conceptual Layout Rules (This Document):**
   - Container width guidelines (`640px`–`1440px` / `100%`), 4/8/12-column grid structures, alignment principles, and layout profiles (Standard, Dashboard, Editorial, Marketing, Presentation).
3. **Planned / Not Implemented Layout Tokens:**
   - Container max-width tokens, grid column-count tokens, responsive gutter tokens, and breakpoint JSON tokens do **not** exist in `tokens/`. Consuming applications implement responsive grids and containers directly using CSS/framework layout primitives.

See:
- [docs/TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md)
- [docs/MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md)
- [foundations/spacing/SPACING-FOUNDATION.md](../spacing/SPACING-FOUNDATION.md)
- [foundations/responsive/RESPONSIVE-FOUNDATION.md](../responsive/RESPONSIVE-FOUNDATION.md)

## 15. Validation Status

| Area | Classification | Status |
|---|---|---|
| Layout spacing tokens (`semantic.dimension.spacing.layout.*`, `section.*`) | Implemented JSON Tokens | **Implemented & Automated Validated** |
| Container system, grid architecture, gutters, alignment, layout profiles | Conceptual Layout Guidance | **Conceptual Guidance (No JSON Tokens)** |
| Container width, column, and breakpoint JSON tokens | Future Token Package | **Planned / Not Implemented** |
| Responsive layout, reading order, zoom, and reflow testing | Consumer UI Verification | **Consumer UI Responsibility (Manual Pending)** |

## 16. Document Status

- **Document Version:** 0.1.0
- **Document Status:** Conceptual Foundation (Consumes Implemented `semantic.dimension.spacing.*`; Container/Grid/Breakpoint Tokens Planned)
- **Operational Guidance for AI & Developers:** [docs/AI-AGENT-USAGE.md](../../docs/AI-AGENT-USAGE.md) §F, [docs/USAGE-AND-THEME-GUIDE.md](../../docs/USAGE-AND-THEME-GUIDE.md)
