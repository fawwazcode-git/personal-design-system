
# Visual Effects Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Conceptual Foundation (Border Width & Radius Partially Tokenized) |
| Last Updated | 2026-12-26 |
| Decision Status | Conceptual Guidance (Partially Implemented in `semantic.dimension`) |
| Related Documents | [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md), [COLOR-FOUNDATION.md](../color/COLOR-FOUNDATION.md), [TYPOGRAPHY-FOUNDATION.md](../typography/TYPOGRAPHY-FOUNDATION.md), [SPACING-FOUNDATION.md](../spacing/SPACING-FOUNDATION.md), [ACCESSIBILITY-FOUNDATION.md](../accessibility/ACCESSIBILITY-FOUNDATION.md), [TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md) |

---

## 1. Purpose

The Visual Effects Foundation defines visual treatments used to establish depth, emphasis, separation, and visual identity across the design system.

It standardizes shadows, borders, radii, opacity, overlays, gradients, and other visual treatments.

Visual effects must support content hierarchy and usability rather than introduce unnecessary decoration.

## 2. Core Principles

- Purposeful Decoration.
- Visual Consistency.
- Controlled Complexity.
- Performance Awareness.
- Accessibility.
- Contextual Application.
- Reusable Definitions.

Every visual effect must have a clear design purpose.

## 3. Visual Effects Architecture

The visual effects system consists of:

1. Borders.
2. Border Radius.
3. Shadows.
4. Elevation.
5. Opacity.
6. Overlays.
7. Gradients.
8. Blur Effects.
9. Focus Treatments.
10. Motion-Related Effects.

## 4. Border System

Borders establish separation and component boundaries.

### 4.1 Border Width Scale

**Implemented JSON tokens** ([tokens/semantic/dimension.json](../../tokens/semantic/dimension.json)):
- `semantic.dimension.borderWidth.none` → `0px` (`{primitive.spacing.none}`)
- `semantic.dimension.borderWidth.default` → `2px` (`{primitive.spacing.xxs}`) — used across Button (`primary`/`secondary`), Input, Select, and Textarea v1.
- `semantic.dimension.focus.ringWidth` and `semantic.dimension.focus.ringOffset` → `2px` (`{primitive.spacing.xxs}`).

**Conceptual border width reference** *(for future extension — `1px` and `4px` are not yet tokenized in JSON)*:

| Conceptual Level | Reference Value | Intended Usage |
|---|---:|---|
| None | `0px` | No visible border *(implemented as `borderWidth.none`)* |
| Thin | `1px` | Hairline dividers *(Planned / Not Implemented as token)* |
| Default / Medium | `2px` | Standard interactive component borders & focus rings *(implemented as `borderWidth.default`)* |
| Thick | `4px` | Strong visual emphasis *(Planned / Not Implemented as token)* |

### 4.2 Border Rules

- Use borders to communicate meaningful boundaries.
- Prefer consistent border widths.
- Avoid unnecessary decorative borders.
- Maintain sufficient contrast against adjacent surfaces.
- Do not use borders as the only indicator of component state when additional feedback is necessary.

## 5. Border Radius System

Border radius defines the curvature of component corners.

### 5.1 Radius Scale *(Implemented in JSON)*

Implemented in [tokens/primitives/spacing.json](../../tokens/primitives/spacing.json) (`primitive.radius.*`, `8` tokens) and [tokens/semantic/dimension.json](../../tokens/semantic/dimension.json) (`semantic.dimension.radius.*`, `7` tokens):

| Primitive (`primitive.radius.*`) | Semantic (`semantic.dimension.radius.*`) | Value | Usage |
|---|---|---:|---|
| `none` | `none` | `0px` | Sharp corners |
| `xs` | `subtle` | `2px` | Subtle rounding |
| `sm` | `small` | `4px` | Small controls |
| `md` | `medium` | `8px` | Standard components (Button, Input, Select, Textarea v1) |
| `lg` | `large` | `12px` | Cards and panels |
| `xl` | `extraLarge` | `16px` | Large containers |
| `xxl` | *(primitive only)* | `24px` | Prominent surfaces |
| `full` | `full` | `9999px` | Pills and circular elements |

### 5.2 Radius Rules

- Use consistent radius tokens.
- Maintain visual relationships between nested components.
- Avoid excessive rounding without a design reason.
- Apply radius based on component context.
- Do not use radius alone to communicate component meaning.

## 6. Shadow System *(Conceptual Guidance — Planned / Not Implemented as JSON Tokens)*

Shadows communicate separation and visual depth.

### 6.1 Conceptual Shadow Levels

| Level | Intended Usage |
|---|---|
| None | Flat surfaces |
| XS | Subtle separation |
| SM | Small cards and controls |
| MD | Elevated cards and menus |
| LG | Popovers and floating panels |
| XL | Dialogs and prominent overlays |

Exact shadow values (blur, spread, offset, opacity, and DTCG composite `shadow` tokens) are **Planned / Not Implemented** in `tokens/`.

### 6.2 Shadow Rules

- Use shadows only when they improve visual hierarchy.
- Avoid excessive shadow intensity.
- Maintain consistency across similar components.
- Consider different rendering behavior across themes.
- Do not rely on shadows alone to communicate important boundaries.

## 7. Elevation System *(Conceptual Guidance — Planned / Not Implemented as JSON Tokens)*

Elevation represents the perceived depth relationship between interface surfaces (aligned with [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md) §2.6).

### 7.1 Elevation Levels

| Level | Context |
|---|---|
| Level 0 | Base background |
| Level 1 | Standard surface |
| Level 2 | Raised card |
| Level 3 | Floating component / dropdown |
| Level 4 | Modal or dialog |
| Level 5 | Highest-priority overlay |

### 7.2 Elevation Rules

- Higher elevation should indicate a meaningful layering relationship.
- Avoid unnecessary elevation levels.
- Maintain predictable stacking behavior.
- Use elevation consistently across related components.
- Do not use visual elevation as a replacement for logical interaction hierarchy.

## 8. Opacity System *(Conceptual Guidance — Planned / Not Implemented as JSON Tokens)*

Opacity controls the transparency of visual elements. No opacity tokens currently exist in `tokens/`.

### 8.1 Conceptual Opacity Reference

| Level | Value |
|---|---:|
| 0 | 0% |
| 10 | 10% |
| 20 | 20% |
| 40 | 40% |
| 60 | 60% |
| 80 | 80% |
| 100 | 100% |

### 8.2 Opacity Rules

- Use opacity intentionally.
- Preserve readability of important content.
- Avoid reducing the opacity of essential information.
- Validate contrast after transparency is applied.
- Avoid using opacity as the only disabled-state indicator.

## 9. Overlay System

Overlays separate foreground content from the underlying interface.

### 9.1 Common Overlay Types

- Modal Backdrop.
- Drawer Backdrop.
- Dropdown Layer.
- Tooltip Layer.
- Notification Layer.

### 9.2 Overlay Rules

- Maintain clear foreground and background separation.
- Avoid obscuring essential context unnecessarily.
- Preserve sufficient contrast.
- Ensure overlay interactions remain accessible.
- Define appropriate dismissal and focus behavior.

## 10. Gradient System

Gradients provide controlled color transitions.

### 10.1 Gradient Types

| Type | Usage |
|---|---|
| Linear | Directional color transitions |
| Radial | Focused visual emphasis |
| Conic | Specialized visual compositions |

### 10.2 Gradient Rules

- Use gradients with a clear visual purpose.
- Avoid excessive color transitions.
- Preserve text readability when placed over gradients.
- Maintain brand color consistency.
- Validate contrast across the entire text background region.

Gradients must not replace semantic color roles.

## 11. Blur Effects

Blur effects may be used to establish depth or separate visual layers.

### 11.1 Supported Contexts

- Background overlays.
- Decorative surfaces.
- Floating interface elements.
- Specialized visual treatments.

### 11.2 Blur Rules

- Avoid unnecessary blur.
- Preserve readability.
- Consider rendering performance.
- Provide a usable fallback when blur is unsupported.
- Do not make essential information dependent on blur effects.

## 12. Focus and State Treatments

Visual effects may help communicate interactive component states.

### 12.1 Supported States

- Default.
- Hover.
- Focus.
- Active.
- Disabled.
- Selected.
- Error.
- Success.
- Warning.

### 12.2 State Rules

- Use consistent state treatments.
- Preserve visible focus indicators.
- Do not communicate state through color alone.
- Ensure state changes are visually distinguishable.
- Maintain accessible contrast.

Focus treatments must follow Accessibility Foundation requirements.

## 13. Motion-Related Visual Effects

Visual effects may include transitions and animation.

### 13.1 Principles

- Motion must serve a functional or communicative purpose.
- Avoid unnecessary decorative animation.
- Keep transitions predictable.
- Avoid motion that interferes with interaction.
- Respect reduced-motion preferences.

### 13.2 Transition Properties

Common transition properties include:

- Opacity.
- Transform.
- Color.
- Background color.
- Border color.
- Shadow.

### 13.3 Motion Rules

- Avoid excessive simultaneous transitions.
- Maintain consistent timing.
- Do not animate essential information out of view.
- Provide reduced-motion alternatives where appropriate.
- Avoid flashing or potentially harmful motion patterns.

## 14. Theme Adaptation

Visual effects must adapt to supported themes.

### 14.1 Light Theme

- Use subtle surface separation.
- Maintain visible borders.
- Avoid excessive shadow contrast.

### 14.2 Dark Theme

- Do not assume shadows provide sufficient separation.
- Use surface and border distinctions where appropriate.
- Preserve contrast between foreground and background.
- Avoid overly bright effects.

### 14.3 Theme Rules

- Define theme-aware effect tokens.
- Validate every supported theme.
- Avoid hardcoded effects when semantic tokens are available.
- Preserve component state visibility.

## 15. Performance Considerations

Visual effects must not unnecessarily reduce rendering performance.

### 15.1 Guidelines

- Avoid excessive blur.
- Limit expensive animated effects.
- Use simple effects when they provide equivalent results.
- Consider rendering performance on lower-powered devices.
- Avoid unnecessary layered effects.
- Test effects in realistic interface conditions.

## 16. Cross-Medium Considerations

Visual effects differ depending on the output medium.

| Medium | Visual Effects Focus |
|---|---|
| Web UI | Borders, shadows, radius, overlays, transitions |
| Presentation | Shadows, borders, gradients, emphasis |
| Documents | Borders, subtle backgrounds, separators |
| Branding | Gradients, opacity, visual treatments |
| Data Visualization | Grid lines, emphasis, highlights, opacity |

Effects must be adapted to the capabilities and limitations of each medium.

## 17. Accessibility Requirements

Visual effects must support accessible interaction and content consumption.

Requirements:

- Preserve sufficient contrast.
- Maintain visible focus indicators.
- Avoid relying on shadows alone for important boundaries.
- Avoid excessive motion.
- Respect reduced-motion preferences.
- Preserve readability over gradients and overlays.
- Do not use opacity to make essential information difficult to perceive.
- Ensure component states remain distinguishable.

See `foundations/accessibility/ACCESSIBILITY-FOUNDATION.md`.

## 18. Token Relationship & Implementation Status

Visual effects are split clearly between **Implemented JSON tokens** and **Planned / Not Implemented conceptual categories**:

| Area | Status | Authoritative Source / Notes |
|---|---|---|
| Border Radius (`primitive.radius` 8, `semantic.dimension.radius` 7) | **Implemented & Automated Validated** | `tokens/primitives/spacing.json`, `tokens/semantic/dimension.json` |
| Border Width (`semantic.dimension.borderWidth.{none, default}`) | **Implemented & Automated Validated** | `tokens/semantic/dimension.json` (`0px`, `2px`) |
| Focus Ring & Offset Dimensions + Colors | **Implemented & Automated Validated** | `tokens/semantic/dimension.json`, `tokens/semantic/color.json`, `audit_theme_accessibility.py --strict` |
| Shadow, Elevation, Opacity, Overlay, Gradient, Blur, Motion | **Planned / Not Implemented** | Conceptual consumer guidance only; no JSON tokens exist yet |

## 19. Document Status

- **Document Version:** 0.1.0
- **Status:** Conceptual Foundation (Border Width, Radius & Focus Indicators Tokenized; Shadow/Opacity/Overlay/Motion Planned)
- **Authoritative Token Reference:** [docs/TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md)
