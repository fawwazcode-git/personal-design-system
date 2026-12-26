
# Responsive Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Conceptual Foundation (Consumer Runtime Behavior; Breakpoint Tokens Planned) |
| Last Updated | 2026-12-26 |
| Decision Status | Conceptual Guidance (Aligned with `LAYOUT-GRID-FOUNDATION.md`) |
| Related Documents | [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md), [TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md), [SPACING-FOUNDATION.md](../spacing/SPACING-FOUNDATION.md), [LAYOUT-GRID-FOUNDATION.md](../layout-grid/LAYOUT-GRID-FOUNDATION.md), [AI-AGENT-USAGE.md](../../docs/AI-AGENT-USAGE.md) |

---

## 1. Purpose

The Responsive Foundation defines how design structures, components, and content adapt across different viewport sizes and interaction contexts.

It establishes responsive behavior to maintain usability, readability, accessibility, and visual consistency across supported devices and mediums.

## 2. Core Principles

- Content-Driven Adaptation.
- Mobile-First Consideration.
- Flexible Layouts.
- Progressive Enhancement.
- Consistent User Experience.
- Accessible Interaction.
- No Unnecessary Complexity.

Responsive design must prioritize content and usability rather than imitate specific device dimensions.

## 3. Responsive Architecture

The responsive system consists of:

1. Viewport Categories.
2. Breakpoint Rules.
3. Fluid Sizing.
4. Responsive Containers.
5. Grid Adaptation.
6. Component Adaptation.
7. Typography Adaptation.
8. Navigation Adaptation.
9. Interaction Adaptation.
10. Accessibility Validation.

## 4. Viewport Categories *(Conceptual Starting References — Aligned with `LAYOUT-GRID-FOUNDATION.md` & `MASTER-SPECIFICATION.md`)*

The system uses the following initial content-driven viewport categories. Breakpoint values are **conceptual consumer guidance** and are **not yet tokenized** in `tokens/`:

| Category | Width |
|---|---:|
| Small | Below 640 px |
| Medium | 640–1023 px |
| Large | 1024–1279 px |
| Extra Large | 1280 px and above |

These values align with [LAYOUT-GRID-FOUNDATION.md](../layout-grid/LAYOUT-GRID-FOUNDATION.md) §9.1 and [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md) §2.4.5.

They are not strict device classifications. Actual breakpoints should be determined by content requirements.

## 5. Breakpoint Rules

### 5.1 General Rules

- Breakpoints should be introduced when the current layout no longer works effectively.
- Avoid adding breakpoints without a clear purpose.
- Components may have independent responsive thresholds.
- Breakpoint transitions should preserve content hierarchy.
- Avoid abrupt or confusing layout changes.

### 5.2 Breakpoint Responsibilities

| Category | General Behavior |
|---|---|
| Small | Prioritize single-column content and essential interactions |
| Medium | Introduce flexible multi-column structures where appropriate |
| Large | Support wider content and more complex layouts |
| Extra Large | Use available space without stretching content unnecessarily |

### 5.3 Breakpoint Consistency

- Use shared breakpoint tokens where appropriate.
- Avoid inconsistent breakpoint values across related components.
- Document justified exceptions.
- Test widths immediately before and after each breakpoint.

## 6. Fluid Sizing

Fluid sizing allows elements to adapt continuously within defined limits.

### 6.1 Supported Approaches

- Percentage-based sizing.
- Flexible grid units.
- Minimum and maximum width constraints.
- Content-based sizing.
- Fluid spacing.
- Fluid typography where appropriate.

### 6.2 Fluid Sizing Rules

- Prefer flexible dimensions when content requires adaptation.
- Use maximum width constraints to preserve readability.
- Prevent elements from becoming excessively narrow.
- Avoid fixed dimensions that cause overflow.
- Preserve minimum usability requirements.

### 6.3 Bounded Fluid Values

Fluid values should have appropriate minimum and maximum boundaries.

For example:

- Content width should not exceed its intended container.
- Typography should remain readable at supported viewport sizes.
- Spacing should not become excessively large or small.
- Interactive components should retain usable dimensions.

## 7. Responsive Container Behavior

Containers must adapt to available viewport space.

### 7.1 Small Viewports

- Use available width efficiently.
- Maintain consistent horizontal padding.
- Prevent content from touching viewport edges.
- Avoid unnecessary nested containers.

### 7.2 Medium Viewports

- Increase available content width where appropriate.
- Introduce multi-column structures when useful.
- Preserve balanced horizontal spacing.

### 7.3 Large Viewports

- Apply defined maximum container widths.
- Support more complex content structures.
- Maintain consistent alignment.

### 7.4 Extra Large Viewports

- Prevent excessive content stretching.
- Use whitespace intentionally.
- Preserve readable text widths.
- Allow wider data-oriented layouts when justified.

## 8. Responsive Grid Adaptation

Grid structures must adapt to available space.

### 8.1 General Adaptation

| Viewport | Suggested Grid Behavior |
|---|---|
| Small | Single-column or simplified grid |
| Medium | Flexible two-column or simplified multi-column grid |
| Large | Standard multi-column grid |
| Extra Large | Full grid system where appropriate |

These are recommended patterns, not mandatory column counts.

### 8.2 Grid Rules

- Preserve logical content order.
- Reduce columns when space becomes insufficient.
- Maintain consistent gutters.
- Prevent content compression.
- Avoid horizontal overflow.
- Allow content-specific grid configurations.

## 9. Responsive Component Behavior

Components must adapt without losing their purpose or usability.

### 9.1 Cards

- Adapt card width to available space.
- Stack cards when necessary.
- Preserve internal spacing.
- Avoid excessively narrow card content.

### 9.2 Forms

- Allow form fields to use available width.
- Preserve readable labels.
- Maintain consistent field spacing.
- Prevent controls from becoming difficult to use.

### 9.3 Tables

- Preserve access to essential information.
- Use horizontal scrolling when appropriate.
- Consider alternative layouts for narrow viewports.
- Avoid hiding important data without a clear alternative.

### 9.4 Buttons

- Preserve readable labels.
- Maintain usable interactive dimensions.
- Allow button groups to wrap or stack when necessary.
- Avoid unintended text clipping.

### 9.5 Navigation

- Adapt navigation based on available space.
- Preserve access to important destinations.
- Maintain logical navigation order.
- Ensure collapsed navigation remains accessible.

## 10. Responsive Typography

Typography must remain readable across viewport sizes.

### 10.1 Rules

- Preserve the intended type hierarchy.
- Adjust typography when necessary.
- Prevent headings from overflowing.
- Maintain appropriate line length.
- Preserve sufficient line height.
- Avoid reducing text size excessively to fit content.

### 10.2 Fluid Typography

Fluid typography may be used when it improves continuity across viewport sizes.

Requirements:

- Define minimum and maximum font sizes.
- Preserve hierarchy between text roles.
- Maintain readability at zoomed sizes.
- Avoid unpredictable scaling.

Typography values must reference Typography Foundation tokens.

## 11. Responsive Spacing

Spacing must adapt to available space without breaking visual relationships.

### 11.1 Rules

- Use shared spacing tokens.
- Reduce excessive whitespace on constrained viewports.
- Preserve sufficient separation between interactive elements.
- Maintain consistent internal component spacing.
- Avoid arbitrary spacing overrides.

### 11.2 Spacing Relationship

Responsive spacing must remain consistent with:

`foundations/spacing/SPACING-FOUNDATION.md`

Responsive layouts may select different semantic spacing values when justified by viewport constraints.

## 12. Responsive Interaction

Interaction patterns must remain usable across different input contexts.

### 12.1 Interaction Rules

- Support pointer and keyboard interaction.
- Do not rely exclusively on hover.
- Ensure essential actions remain discoverable.
- Preserve visible focus indicators.
- Prevent interactive elements from overlapping.
- Maintain adequate spacing between interactive controls.

### 12.2 Input Contexts

The design system should consider:

- Mouse and trackpad.
- Touchscreen.
- Keyboard navigation.
- Assistive technology.

Input context should influence interaction behavior without unnecessarily fragmenting the design system.

## 13. Responsive Images and Media

Images and media must adapt to their containers.

### 13.1 Rules

- Preserve intended aspect ratios.
- Prevent unexpected distortion.
- Use appropriate cropping behavior.
- Avoid unnecessary large media downloads.
- Maintain readable text when placed over images.
- Provide alternative text where appropriate.

### 13.2 Media Adaptation

Media behavior may include:

- Fluid width.
- Maximum dimensions.
- Aspect-ratio constraints.
- Responsive image sources.
- Contextual cropping.

## 14. Responsive Accessibility

Responsive behavior must preserve accessibility.

Requirements:

- Support text resizing and browser zoom.
- Preserve logical reading order.
- Avoid horizontal scrolling for ordinary text content.
- Keep essential controls accessible.
- Support keyboard navigation.
- Preserve visible focus states.
- Avoid content loss during layout transitions.
- Support reflow at narrow viewport widths.

Responsive changes must not reduce accessibility.

## 15. Cross-Medium Considerations

Responsive behavior differs depending on the output medium.

| Medium | Adaptation Focus |
|---|---|
| Web UI | Viewport and interaction adaptation |
| Presentation | Slide dimensions and content hierarchy |
| Documents | Page dimensions and reading flow |
| Branding | Flexible asset compositions |
| Data Visualization | Data readability and chart adaptation |

Responsive rules must respect the capabilities and limitations of each medium.

## 16. Responsive Validation

Every responsive implementation should be tested across:

- Minimum supported viewport.
- Small viewport.
- Medium viewport.
- Large viewport.
- Extra large viewport.
- Intermediate widths.
- Browser zoom.
- Keyboard navigation.
- Touch interaction where applicable.
- Long content.
- Localization and longer text.
- Overflow behavior.

Testing must focus on actual content behavior, not only predefined viewport presets.

## 17. Repository Tokens vs. Consumer Responsive Responsibility

Responsive behavior is primarily a **consumer application runtime responsibility**, supported by static semantic and component tokens from this repository:

| Capability | Owner / Status |
|---|---|
| Static spacing, inset, radius, typography, and color tokens (`394` source tokens across `120` themes) | **Implemented in Repository** (`tokens/`, `build/themes/*.json`) |
| Media queries, container queries, fluid sizing (`clamp()`), grid/navigation/table adaptation | **Consumer Application Runtime** |
| OS `prefers-color-scheme` (`System` mode) switching between `light` and `dark` built theme JSONs | **Consumer Application Runtime** |
| Breakpoint, container-width, and fluid responsive JSON token packages | **Planned / Not Implemented** |
| Multi-viewport, zoom (`200%`/`400%`), reflow (`320px`), touch, and overflow testing | **Consumer Application QA (Manual Pending)** |

## 18. Document Status

- **Document Version:** 0.1.0
- **Document Status:** Conceptual Foundation (Consumer Runtime Behavior; Breakpoint Tokens Planned)
- **Related Operational Guides:** [docs/USAGE-AND-THEME-GUIDE.md](../../docs/USAGE-AND-THEME-GUIDE.md), [docs/AI-AGENT-USAGE.md](../../docs/AI-AGENT-USAGE.md) §F
