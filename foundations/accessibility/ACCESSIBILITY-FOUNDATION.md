
# Accessibility Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Active MVP Foundation (Automated Token Contrast Validated) |
| Last Updated | 2026-12-26 |
| Decision Status | Active Conceptual Standard (Automated Contrast Gate Implemented) |
| Related Documents | [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md), [COLOR-FOUNDATION.md](../color/COLOR-FOUNDATION.md), [TYPOGRAPHY-FOUNDATION.md](../typography/TYPOGRAPHY-FOUNDATION.md), [SPACING-FOUNDATION.md](../spacing/SPACING-FOUNDATION.md), [USAGE-AND-THEME-GUIDE.md](../../docs/USAGE-AND-THEME-GUIDE.md) |

---

## 1. Purpose

The Accessibility Foundation defines requirements and principles that make the design system usable by people with different abilities, interaction methods, and assistive technologies.

Accessibility must be considered throughout the design process rather than added as a final correction.

## 2. Core Principles

- Perceivable Information.
- Operable Interfaces.
- Understandable Content.
- Robust Implementation.
- Inclusive Design.
- Consistent Interaction.
- Accessible Defaults.

The system uses the four principles of the Web Content Accessibility Guidelines (WCAG) as its primary accessibility framework.

## 3. Accessibility Standards

### 3.1 Target Conformance

The initial target for web interfaces is WCAG 2.2 Level AA.

This target covers relevant requirements for:

- Text and non-text contrast.
- Keyboard accessibility.
- Focus visibility.
- Text resizing.
- Content reflow.
- Form labels and instructions.
- Navigation consistency.
- Accessible interaction targets.

### 3.2 Conformance Rules

- Accessibility requirements must not be weakened for visual preference.
- Exceptions must be documented and justified.
- Automated testing alone is insufficient.
- Manual testing is required for meaningful validation.
- Conformance claims must be based on actual implementation testing.

## 4. Color Accessibility

Color must communicate information without relying on color alone.

### 4.1 Text Contrast

Minimum WCAG AA contrast ratios:

| Content | Minimum Contrast |
|---|---:|
| Normal Text | 4.5:1 |
| Large Text | 3:1 |
| UI Components and Graphical Objects | 3:1 |

Large text generally means at least 24 CSS px regular or approximately 18.67 CSS px bold.

### 4.2 Color Usage Rules

- Do not communicate status through color alone.
- Pair status colors with labels, icons, or other visual indicators.
- Preserve sufficient contrast in all supported themes.
- Validate text and background combinations.
- Avoid low-contrast decorative text when it conveys information.

### 4.3 Theme Accessibility

Every supported theme must be tested independently.

Dark mode must not be assumed accessible simply because light mode passes contrast checks.

## 5. Typography Accessibility

Typography must support readability and comprehension.

### 5.1 Requirements

- Use readable font sizes.
- Maintain sufficient line height.
- Avoid excessively long text lines.
- Preserve clear heading hierarchy.
- Avoid unnecessary decorative typefaces for long-form content.
- Do not communicate meaning through font weight alone.

### 5.2 Text Resizing

Content must remain usable when text is resized up to 200%.

Text resizing must not cause:

- Clipped content.
- Overlapping elements.
- Hidden information.
- Unusable controls.

### 5.3 Readability

Typography should support:

- Clear letterforms.
- Appropriate line spacing.
- Predictable text hierarchy.
- Consistent text alignment.
- Readable paragraph widths.

## 6. Layout Accessibility

Layout decisions must preserve content relationships and reading order.

### 6.1 Requirements

- Preserve logical reading order.
- Avoid unnecessary content rearrangement.
- Maintain meaningful heading structure.
- Prevent essential content from being clipped.
- Support reflow at narrow viewport widths.
- Avoid horizontal scrolling for ordinary text content.

### 6.2 Responsive Reflow

At a viewport width equivalent to 320 CSS px, ordinary content should reflow without requiring horizontal scrolling, except for content that inherently requires two-dimensional presentation.

Examples of possible exceptions include:

- Complex data tables.
- Maps.
- Diagrams.
- Other content requiring two-dimensional layout.

Exceptions must still provide usable access to information.

## 7. Keyboard Accessibility

All essential interface functionality must be operable using a keyboard.

### 7.1 Requirements

- All interactive elements must be keyboard accessible.
- Keyboard focus must follow a logical sequence.
- Focus must not become trapped unintentionally.
- Users must be able to identify the currently focused element.
- Essential functionality must not require a mouse.

### 7.2 Keyboard Interaction

The system should support standard keyboard interaction patterns where appropriate:

- Tab: Move focus forward.
- Shift + Tab: Move focus backward.
- Enter: Activate applicable controls.
- Space: Activate applicable controls.
- Arrow Keys: Navigate applicable composite widgets.
- Escape: Close dismissible interfaces where appropriate.

Keyboard behavior must follow the semantics of the component.

## 8. Focus Indicators

Focus indicators must be clearly visible.

### 8.1 Requirements

- Provide visible focus styling.
- Maintain sufficient contrast.
- Avoid removing browser focus indicators without replacement.
- Prevent focused elements from being obscured.
- Use consistent focus behavior across components.

### 8.2 Focus States

Interactive components should define:

- Default.
- Hover.
- Focus.
- Active.
- Disabled.

Focus must remain distinguishable from hover and active states.

## 9. Semantic Structure

Interfaces must use meaningful semantic structures.

### 9.1 Requirements

- Use appropriate HTML elements.
- Preserve heading hierarchy.
- Use buttons for actions.
- Use links for navigation.
- Associate form controls with labels.
- Provide accessible names for interactive controls.
- Avoid unnecessary custom interactive elements.

Visual appearance must not replace semantic meaning.

## 10. Screen Reader Support

Components must expose meaningful information to assistive technologies.

### 10.1 Requirements

- Provide accessible names.
- Provide descriptions when necessary.
- Use appropriate semantic roles.
- Announce important status changes.
- Avoid redundant announcements.
- Ensure meaningful images have appropriate text alternatives.

### 10.2 Images

Images should be classified by purpose:

| Image Type | Accessibility Treatment |
|---|---|
| Informative | Meaningful alternative text |
| Decorative | Empty alternative text |
| Functional | Alternative text describing the function |
| Complex | Additional textual explanation where necessary |

## 11. Forms Accessibility

Forms must provide clear instructions and error handling.

### 11.1 Requirements

- Provide visible labels.
- Identify required fields.
- Explain expected input formats.
- Associate errors with relevant fields.
- Provide understandable error messages.
- Preserve entered information when validation fails where possible.
- Support keyboard navigation.

### 11.2 Validation Feedback

Validation feedback must:

- Identify the affected field.
- Explain the problem.
- Provide correction guidance when appropriate.
- Avoid relying exclusively on color.
- Be available to assistive technologies.

## 12. Interactive Component Accessibility

Interactive components must preserve usability across different input methods.

### 12.1 Buttons

- Use semantic button elements.
- Provide clear accessible names.
- Maintain visible focus.
- Avoid ambiguous labels.

### 12.2 Links

- Use descriptive link text.
- Avoid unclear labels such as generic repeated phrases.
- Preserve keyboard accessibility.
- Indicate destinations or behavior where necessary.

### 12.3 Dialogs and Modals

- Provide an accessible name.
- Manage focus appropriately.
- Keep keyboard interaction predictable.
- Support dismissal where appropriate.
- Return focus to a meaningful location after closing.

### 12.4 Tooltips

- Do not make essential information available only through hover.
- Support appropriate keyboard access.
- Avoid interactions that disappear before users can access the information.

## 13. Touch Accessibility

Touch interactions must remain practical and predictable.

### 13.1 Requirements

- Provide sufficiently large interaction targets.
- Avoid placing unrelated controls too close together.
- Support alternative interaction methods where appropriate.
- Do not require complex gestures for essential functionality.

WCAG 2.2 Level AA generally requires targets to be at least 24 by 24 CSS px, subject to defined exceptions.

Larger targets are recommended where practical.

## 14. Motion and Animation Accessibility

Motion must not interfere with usability.

### 14.1 Requirements

- Avoid unnecessary animation.
- Respect reduced-motion preferences.
- Avoid flashing content that could create accessibility risks.
- Keep essential information available without animation.
- Avoid motion that prevents users from completing tasks.

### 14.2 Reduced Motion

Where motion is not essential, provide an alternative experience when users indicate a preference for reduced motion.

## 15. Content Accessibility

Content must be understandable and structured.

### 15.1 Requirements

- Use clear language.
- Maintain descriptive headings.
- Provide meaningful instructions.
- Avoid ambiguous interface messages.
- Identify language changes where appropriate.
- Use consistent terminology.

## 16. Accessibility Across Mediums

Accessibility requirements vary by output medium.

| Medium | Accessibility Focus |
|---|---|
| Web UI | Semantic structure, keyboard, screen readers |
| Presentation | Readable text, contrast, logical slide order |
| Documents | Heading structure, readable typography, document semantics |
| Branding | Contrast, legibility, scalable assets |
| Data Visualization | Labels, patterns, descriptions, accessible data alternatives |

The implementation must respect the accessibility capabilities of each medium.

## 17. Accessibility Validation

Accessibility validation should combine automated and manual testing.

### 17.1 Automated Testing

Automated checks may identify:

- Missing accessible names.
- Insufficient color contrast.
- Invalid semantic structures.
- Certain ARIA implementation issues.
- Some keyboard accessibility problems.

Automated tools cannot verify every accessibility requirement.

### 17.2 Manual Testing

Manual validation should include:

- Keyboard-only navigation.
- Focus visibility.
- Screen reader checks.
- Text resizing.
- Browser zoom.
- Responsive reflow.
- Form error handling.
- Reduced-motion behavior.
- Reading order.

### 17.3 Validation Tools

Possible tools include:

- axe DevTools.
- Lighthouse Accessibility Audit.
- WAVE.
- Browser developer tools.
- Screen reader software.

Tools support evaluation but do not independently establish WCAG conformance.

## 18. Accessibility Validation Status

Automated token-level contrast validation is implemented and enforced via [scripts/audit_theme_accessibility.py](../../scripts/audit_theme_accessibility.py) (`--strict`):

- **Themes audited:** `120 / 120` theme combinations (`2` modes × `20` brand palettes × `3` neutral profiles) — **`120` PASS, `0` FAIL**.
- **Total contrast pairs checked:** `14,880` (`10,920` required pairs + `3,960` exempt/informational pairs).
- **Required WCAG 2.2 AA pairs passing:** **`10,920 / 10,920` (`0` contrast failures)** across `text` (`2,040`), `action` (`3,960`), `status` (`3,360`), `border` (`960`), and `focus` (`600`), including `semantic.color.text.error` on neutral surfaces (`480/480` PASS at ≥4.5:1).

| Validation Area | Layer | Status |
|---|---|---|
| Token color contrast (`120` themes, `10,920` required pairs) | Automated Token Audit | **PASS (`0` failures)** |
| Focus ring & offset token contrast (`600` required pairs) | Automated Token Audit | **PASS (`0` failures)** |
| Typography readability (rendered browser check) | Consumer UI / Manual | Pending Consumer UI Testing |
| Text resizing (`200%`) & zoom | Consumer UI / Manual | Pending Consumer UI Testing |
| Responsive reflow (`320 CSS px`) | Consumer UI / Manual | Pending Consumer UI Testing |
| Keyboard navigation & focus order | Consumer UI / Manual | Pending Consumer UI Testing |
| Rendered focus visibility & non-obscured focus | Consumer UI / Manual | Pending Consumer UI Testing |
| Semantic HTML structure & ARIA | Consumer UI / Manual | Pending Consumer UI Testing |
| Screen reader support | Consumer UI / Manual | Pending Consumer UI Testing |
| Form labels, instructions & error associations | Consumer UI / Manual | Pending Consumer UI Testing |
| Interactive component runtime behavior | Consumer UI / Manual | Pending Consumer UI Testing |
| Touch target dimensions (`≥24 × 24 CSS px`) | Consumer UI / Manual | Pending Consumer UI Testing |
| Reduced-motion behavior (`prefers-reduced-motion`) | Consumer UI / Manual | Pending Consumer UI Testing |
| Cross-medium accessibility | Consumer UI / Manual | Pending Consumer UI Testing |

## 19. Document Status

- **Document Version:** 0.1.0
- **Document Status:** Active MVP Foundation (Automated Token Contrast Validated)
- **Automated Token Audit Status:** **PASS** (`120/120` themes, `14,880` total pairs, `10,920/10,920` required pairs, `0` failures via `scripts/audit_theme_accessibility.py --strict`).
- **Manual / Runtime UI Validation Status:** Pending Consumer UI Testing. Automated token contrast checks verify resolved token color pairs only and **do not** replace browser, keyboard, zoom/reflow, or assistive-technology testing in consuming applications.
