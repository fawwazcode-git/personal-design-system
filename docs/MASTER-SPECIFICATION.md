# PERSONAL DESIGN SYSTEM
## Master Specification

| Metadata | Value |
|---|---|
| Document Type | Master Specification |
| Version | 0.3.0 |
| Status | Active Conceptual Specification (MVP Token Layer Implemented) |
| Last Updated | 2027-01-02 |
| Design Direction | Modern Minimalist |
| Design Approach | Adaptive |
| Color Approach | Balanced |
| Scope | Multi-Medium Design System |
| Primary Users | Human Designers, Developers & AI Agents |
| Source of Truth | GitHub Repository (`tokens/` modular JSON for implemented token values) |

---

# PART 1 — SYSTEM OVERVIEW

## 1.1 Purpose

Personal Design System is a reusable design system built to produce consistent, adaptive, maintainable, and accessible designs across digital and visual media.

It is designed to help human creators and AI agents build:
- Websites and web applications.
- Dashboards and SaaS interfaces.
- Presentations.
- Documents.
- Branding and visual identity systems.
- Data visualizations.
- Creative digital projects.

## 1.2 Core Design Direction

**Modern Minimalist**
- Prioritizes clarity and structural legibility.
- Uses visual elements purposefully.
- Avoids decoration without functional intent.
- Preserves both visual and functional quality.

**Balanced Color Approach**
- Neutral colors establish the visual foundation.
- Primary colors establish brand identity.
- Secondary and accent colors support visual hierarchy.
- Semantic colors preserve consistent functional meaning independently of brand choice.

**Adaptive Design Approach**
- Adapts to project context, density, and brand character.
- Avoids forcing every project to look identical.
- Preserves core accessibility and quality constraints across variations.

## 1.3 Core Principles

1. Consistency Without Uniformity.
2. Context Before Decoration.
3. Function Before Appearance.
4. Accessibility by Design.
5. Reusability Without Over-Abstraction.
6. Quality Before Aesthetics.
7. Adaptation Without Breaking Core Rules.

## 1.4 System Scope

The conceptual system spans eight layers (with current MVP implementation status noted):

1. Core Foundations *(conceptual specifications under `foundations/`, partially tokenized)*.
2. Design Tokens *(**Implemented MVP:** 414 source tokens, consolidated DTCG JSON bundle in `build/tokens/tokens.json`, 120-combination JSON theme builder, and layered CSS Custom Properties distribution in `build/css/`)*.
3. Component System *(**Partially Implemented:** 5 declarative component token sets — Button, Checkbox, Input, Select, Textarea; runtime UI libraries are Planned / Not Implemented)*.
4. Design Profiles *(conceptual guidance in Part 4)*.
5. Medium-Specific Architecture *(conceptual guidance in Part 5)*.
6. Governance & AI Rules *(conceptual rules in Part 6 + operational agent guide in [AI-AGENT-USAGE.md](AI-AGENT-USAGE.md))*.
7. Validation & QA *(**Partially Implemented:** automated token validators, strict WCAG 2.2 AA contrast audit across 120 themes, M8.1 static PDS compliance validator [`scripts/validate_pds_compliance.py`], and M8.2 empirical consumer validation PASS; full manual WCAG 2.2 AA certification, assistive technology testing, and negative-control consumer compliance testing remain outstanding)*.
8. AI Skill *(**Implemented — Repository-Only, M6–M8 Complete:** `skills/personal-design-system/SKILL.md` registered via `.agents/skills.json`, verified in Google Antigravity [M7] and empirically validated [M8.2]; operational rules in [AGENTS.md](../AGENTS.md) and [AI-AGENT-USAGE.md](AI-AGENT-USAGE.md))*.

---

# PART 2 — CORE FOUNDATIONS

> **Source of Truth Note:** Exact implemented token paths, HEX values, dimensions, and typography values live in the authoritative JSON files under `tokens/` and are summarized in [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) and [TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md). Part 2 establishes conceptual rules and architectural structure without duplicating exhaustive raw token tables.

## 2.1 Color Foundation

### 2.1.1 Color Architecture

The color system uses a Multi-Palette Design System approach.

Designers and AI agents select a palette based on:
- Brand identity.
- Target audience.
- Industry and project context.
- Project objectives.
- Visual character and mood.
- Accessibility requirements.

Industry category must never be the sole criterion for palette selection.

### 2.1.2 Palette Collections (`20` Palettes across `6` Categories — Implemented)

Each brand palette defines three roles (`primary`, `secondary`, `accent`) in `tokens/primitives/color.json` (`60` tokens total) and is registered in `tokens/themes/themes.json`:

- `technologyCorporate` (3): `corporateBlue`, `cyberTech`, `modernSaas`
- `natureSustainability` (3): `forestGreen`, `freshOrganic`, `earthyNatural`
- `luxuryPremium` (3): `classicLuxury`, `modernLuxury`, `softLuxury`
- `foodBeverage` (4): `coffeeWarm`, `freshNatural`, `modernPlayful`, `artisanRustic`
- `creativeDigital` (3): `digitalViolet`, `vibrantCreative`, `modernGradient`
- `minimalEditorial` (4): `pureMinimal`, `editorialClassic`, `warmMinimal`, `monochrome`

Neutral colors are managed independently. For exact sRGB and HEX values, see [tokens/primitives/color.json](../tokens/primitives/color.json) and [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) §3.1.

### 2.1.3 Neutral Color Profiles (`3` Profiles × `12` Steps — Implemented)

Three neutral profiles are implemented in [tokens/primitives/color.json](../tokens/primitives/color.json) (`36` tokens total):

- `pureNeutral`
- `coolNeutral`
- `warmNeutral`

Each profile provides **12 steps** (`neutral950`, `neutral900`, `neutral800`, `neutral700`, `neutral600`, `neutral500`, `neutral400`, `neutral300`, `neutral200`, `neutral100`, `neutral50`, `white`), including `neutral800`, `neutral600`, and `neutral400` added to satisfy WCAG 2.2 AA contrast across Light and Dark modes. Exact HEX values are maintained in [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) §3.2.

### 2.1.4 Semantic Status Colors (`20` Primitive + `16` Semantic Tokens — Implemented)

Four independent status families (`green` → `success`, `red` → `error`, `amber` → `warning`, `blue` → `info`) each define five primitive scales (`scale50`, `scale200`, `scale400`, `scale600`, `scale800`) mapped to four semantic roles:

- `default` (`scale600`; dark `info.default` overrides to `blue.scale400`)
- `background` (`scale50`)
- `foreground` (`scale800`)
- `border` (`scale400` — calibrated for WCAG 3:1 non-text contrast)

Status colors retain their functional meaning independently of the selected brand palette. See [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) §3.3 and §6 for exact HEX values.

### 2.1.5 Semantic Text, Surface, Border, Focus & Action Roles (`70` Semantic Color Tokens — Implemented)

Implemented `camelCase` semantic color namespaces in [tokens/semantic/color.json](../tokens/semantic/color.json):

- `semantic.color.text` (`6`): `primary`, `secondary`, `tertiary`, `inverse`, `disabled`, `error`.
  - `semantic.color.text.error` (`red.scale800` Light / `red.scale200` Dark) is dedicated to error text on neutral surfaces, kept distinct from `semantic.color.error.foreground` (reserved for text on `error.background`).
  - Conceptual `text-link` is **not implemented** in v1 JSON.
- `semantic.color.surface` (`5`): `canvas`, `default`, `subtle`, `muted`, `inverse`.
- `semantic.color.border` (`4`): `default`, `subtle`, `strong`, `disabled`.
  - Focus indicators live in `semantic.color.focus.{ring, offset}` (`2` tokens), and error borders live in `semantic.color.error.border`, rather than legacy kebab-case `border-focus` / `border-error`.
- `semantic.color.action` (`37`): `primary` (`10`), `secondary` (`10`), `tertiary` (`7`), `destructive` (`10`), bound to the active brand palette and mode mappings during theme composition.

Exact Light and Dark mappings are maintained in [tokens/themes/modes/light.json](../tokens/themes/modes/light.json), [tokens/themes/modes/dark.json](../tokens/themes/modes/dark.json), and [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) §6.

### 2.1.6 Color Usage Rules

Hierarchy:
1. Neutral.
2. Primary.
3. Secondary.
4. Accent.
5. Semantic.

The 60–30–10 rule is a flexible heuristic, not a mandatory formula.

Semantic colors must not be used merely for decoration.

WCAG 2.2 AA baseline:
- Normal text: 4.5:1.
- Large text: 3:1.
- Meaningful UI components, boundaries, and focus indicators: 3:1.

Color alone must not communicate essential information.

### 2.1.7 Dark & Light Mode

- **Implemented static theme modes (`2`):** `light` and `dark`, combined with `20` brand palettes and `3` neutral profiles (`120` theme combinations) in [scripts/build_theme.py](../scripts/build_theme.py).
- **Consumer runtime `System` mode (Planned / Consumer Responsibility):** Detecting OS `prefers-color-scheme` and switching between generated `light` and `dark` theme outputs is handled by the consuming application, not as a static build output.

The same semantic token paths are preserved across modes while their mapped values change. Dark mode must never be treated as a naive inversion of light mode.

### 2.1.8 Color Accessibility Validation

All `120` supported theme combinations are automatically audited by [scripts/audit_theme_accessibility.py](../scripts/audit_theme_accessibility.py) (`--strict`): `14,880` total contrast pairs (`10,920` required pairs, `3,960` exempt informational pairs), with `120/120` themes passing and `0` required failures. Automated token contrast checks do not replace manual browser and assistive-technology accessibility testing in consumer applications.

---

## 2.2 Typography Foundation

### 2.2.1 Implemented Typography Tokens (`23` Primitive + `22` Semantic Tokens)

The v1 JSON implementation ([tokens/primitives/typography.json](../tokens/primitives/typography.json) and [tokens/semantic/typography.json](../tokens/semantic/typography.json)) provides:

- **Font families (`3` stacks):** `sans` (`Inter`, `Arial`, `sans-serif`), `serif` (`Georgia`, `Times New Roman`, `serif`), `mono` (`SFMono-Regular`, `Consolas`, `Liberation Mono`, `monospace`), mapped to `semantic.typography.fontFamily.{body, heading, code}`.
- **Font weights (`4` levels):** `regular` (`400`), `medium` (`500`), `semibold` (`600`), `bold` (`700`). *(ExtraBold `800` and additional conceptual font families such as Manrope, Plus Jakarta Sans, Lora, Playfair Display, and JetBrains Mono remain conceptual guidance — Planned / Not Implemented in JSON.)*
- **Font sizes (`9` primitive / `8` semantic, `rem` units):** `0.75rem` (`xs` / `caption`) through `3rem` (`xxxxxl`), with `body` = `1rem` (`md`) and `display` = `2.25rem` (`xxxxl`).
- **Line heights (`4` unitless ratios):** `tight` (`1.2`), `snug` (`1.35`), `normal` (`1.5`), `relaxed` (`1.65`), mapped to `compact`, `heading`, `body`, `relaxed`.
- **Letter spacing (`3` values, `rem` units):** `tight` (`-0.025rem`), `normal` (`0rem`), `wide` (`0.025rem`).

See [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) §5 and §8 for complete mappings.

### 2.2.2 Font Pairing Rules

- One font family is the default when sufficient.
- Two primary families may be used when hierarchy or identity requires.
- Font roles must remain clear.
- Monospace may be added for technical content.
- Avoid unnecessary font combinations.

### 2.2.3 Typography Accessibility

- Maintain relevant WCAG 2.2 AA contrast.
- Use readable sizes.
- Maintain logical heading hierarchy.
- Provide comfortable line length and line height.
- Test zoom, reflow, clipping, and responsiveness.
- Presentations must remain readable at viewing distance.
- Documents must be readable in print.

---

## 2.3 Spacing Foundation

### 2.3.1 Implemented Spacing & Semantic Dimension Tokens (`21` Primitive + `26` Semantic)

Base principle: multiples of `4px`, with a `2px` (`xxs`) increment for fine structural adjustments such as borders and focus rings.

- **Implemented `primitive.spacing` (`13` tokens in `tokens/primitives/spacing.json`):** `none` (`0px`), `xxs` (`2px`), `xs` (`4px`), `sm` (`8px`), `md` (`12px`), `lg` (`16px`), `xl` (`24px`), `xxl` (`32px`), `xxxl` (`40px`), `xxxxl` (`48px`), `xxxxxl` (`64px`), `xxxxxxl` (`80px`), `xxxxxxxl` (`96px`).
- **Implemented `semantic.dimension` (`26` tokens in `tokens/semantic/dimension.json`):** `spacing.{inline, block, section, layout}` (`11`), `radius` (`7`), `inset.{compact, default, comfortable, spacious}` (`4`), `borderWidth.{none, default}` (`2`), and `focus.{ringWidth, ringOffset}` (`2`).

See [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) §4 and §7 for exact mappings.

### 2.3.2 Conceptual Spacing & Responsive Guidelines

Component padding and responsive spacing adapt to density and content (see [foundations/spacing/SPACING-FOUNDATION.md](../foundations/spacing/SPACING-FOUNDATION.md)):

- Implemented v1 component insets use `semantic.dimension.inset.*` (`default = 8px`, `comfortable = 12px`, `spacious = 16px`), with Input/Select using `12px × 8px`, Textarea using `12px × 12px`, and Button using `16px × 8px`.
- Responsive page padding, card spacing, and section-gap scales (`Mobile` / `Tablet` / `Desktop`) remain conceptual layout guidelines (not tokenized as responsive breakpoint tokens).

---

## 2.4 Layout & Grid Foundation *(Conceptual Guidance — No Layout/Breakpoint JSON Tokens Implemented)*

### 2.4.1 Container Width (Aligned with `LAYOUT-GRID-FOUNDATION.md`)

| Container | Maximum Width |
|---|---:|
| Narrow | 640 px |
| Standard | 960 px |
| Wide | 1200 px |
| Extra Wide | 1440 px |
| Fluid | 100% |

Page padding reference defaults: Mobile `16px`, Tablet `24px`, Laptop `32px`, Large Desktop `40–48px`. Content width depends on content type, density, columns, viewport, and user goals.

### 2.4.2 Grid Structure

Web defaults:
- Mobile: 4 columns.
- Tablet: 8 columns.
- Desktop: 12 columns.

Common divisions: `12/12`, `6/6`, `8/4`, `4/4/4`, `7/5`, Dashboard `3/6/3`. Grid is a structural tool, not a rigid restriction.

### 2.4.3 Column & Row Gutter

Baseline column gutter: Mobile `16px`, Tablet `20px`, Laptop `24px`, Large Desktop `32px`. Gutter follows layout density and structure; nested grids and dense dashboards may use smaller values.

### 2.4.4 Alignment

Horizontal: Left, Center, Right, Justify. Vertical: Top, Center, Bottom. Text alignment defaults to left; center and justify are used when context supports them. Alignment creates clarity, not merely symmetry.

### 2.4.5 Responsive Layout

Starting content-driven viewport categories (aligned with `LAYOUT-GRID-FOUNDATION.md` and `RESPONSIVE-FOUNDATION.md`):
- Small (Mobile): below 640 px.
- Medium (Tablet): 640–1023 px.
- Large (Desktop): 1024–1279 px.
- Extra Large (Wide Desktop): 1280 px and above.

Breakpoints are content-driven starting references, not rigid device labels. Responsive design must preserve functionality, avoid unintended overflow, maintain hierarchy, and be tested across intermediate viewport widths.

### 2.4.6 Responsive Testing

Test multiple viewport widths, long text, large tables, images and dynamic content, navigation and interactions, keyboard accessibility, zoom and readability, and cross-browser behavior. Responsive design must be tested, not assumed.

---

## 2.5 Accessibility Foundation

Accessibility is a Hard Constraint (WCAG 2.2 Level AA target).

Requirements:
- Relevant WCAG 2.2 contrast (`4.5:1` normal text, `3:1` large text, `3:1` UI components and focus indicators — automated across `120` themes by `scripts/audit_theme_accessibility.py --strict`).
- Keyboard accessibility, visible focus, and logical reading/focus order.
- Semantic HTML structure, accessible labels, and alternative text for informative images.
- Reduced motion support, clear error/status feedback, and screen reader compatibility.

Do not rely solely on color, animation, sound, or hover to communicate essential information. Automated token contrast checks do not replace manual browser and assistive-technology testing.

---

## 2.6 Visual Effects Foundation

### Border Width & Radius (Partially Implemented in JSON)

- **Implemented Border Width (`semantic.dimension.borderWidth`):** `none` (`0px`) and `default` (`2px`, mapped to `primitive.spacing.xxs`). Conceptual foundation reference widths (`0px`, `1px`, `2px`, `4px`) remain guidance for custom UI.
- **Implemented Radius (`primitive.radius` / `semantic.dimension.radius`):** `none` (`0px`), `xs` / `subtle` (`2px`), `sm` / `small` (`4px`), `md` / `medium` (`8px`), `lg` / `large` (`12px`), `xl` / `extraLarge` (`16px`), `xxl` (`24px`, primitive only), `full` (`9999px`).

### Elevation, Shadows, Iconography, Imagery & Motion *(Conceptual Guidance — Planned / Not Implemented as JSON Tokens)*

**Elevation Levels (Aligned with `VISUAL-EFFECTS-FOUNDATION.md`):**
- Level 0: Base background.
- Level 1: Standard surface.
- Level 2: Raised card.
- Level 3: Floating component / dropdown.
- Level 4: Modal or dialog.
- Level 5: Highest-priority overlay.

**Shadows:** Conceptual scale (`none`, `xs`, `sm`, `md`, `lg`, `xl`); exact blur, spread, opacity, and color tokens are **Planned / Not Implemented**.

**Iconography:** Outline (default), Filled, Duotone when purposeful; suggested sizes `12px`–`48px`; suggested libraries Lucide, Material Symbols, Phosphor Icons. Not yet tokenized in JSON.

**Imagery & Illustration:** Photography, Illustration, 3D Graphics, Decorative Graphics; common ratios `1:1`, `4:3`, `3:2`, `16:9`, `9:16`, Flexible; require appropriate resolution, alt text, licensing, and optimized formats (WebP/AVIF where supported).

**Motion & Animation:** Conceptual durations (`0ms`, `100–150ms`, `200–300ms`, `300–400ms`, `400–600ms`) and easing (`Ease Out`, `Ease In`, `Ease In Out`, `Linear`). Must remain purposeful, performant, and responsive to `prefers-reduced-motion`. Not yet tokenized in JSON.

### Visual Effects Principle

Visual Effects Must Strengthen the Design, Never Compete With It.

---

## 2.7 Core Foundation Consistency Rules

- Core Foundation is the shared default.
- Profiles may adapt the foundation with justification.
- Adaptations must not violate Hard Constraints.
- Token use must remain consistent.
- Cross-medium implementations may differ while preserving shared principles.
- Significant deviations must be documented.

---

# PART 3 — COMPONENT SYSTEM

## 3.1 Component Architecture

Three levels:

**Primitive**
- Button.
- Input.
- Icon.
- Badge.

**Composite**
- Search Bar.
- Form Field.
- Card.

**Section**
- Navbar.
- Hero.
- Footer.
- Dashboard Sidebar.

Naming:
- English.
- PascalCase for component names.
- Semantic and functional names.
- Variants instead of separate names for visual-only differences.

Component metadata includes purpose, variants, states, properties, behavior, and accessibility requirements as applicable.

## 3.2 Component Variants

> **Current v1 Token Implementation:** Five declarative component token sets are implemented under `tokens/components/` (`136` tokens total): `component.button` (`41` tokens: `primary`, `secondary`, borderless `tertiary`), `component.checkbox` (`20`: single binary checkbox control), `component.input` (`24`), `component.select` (`27`), and `component.textarea` (`24`). Semantic `action.destructive.*` tokens also exist, while `Ghost` buttons and executable UI component libraries remain **Planned / Not Implemented**.

Conceptual Button variants:
- Primary.
- Secondary.
- Tertiary.
- Destructive.
- Ghost.

Suggested sizes:
- Small: 32 px.
- Medium: 40 px.
- Large: 48 px.

Variant, size, and state are independent axes.

## 3.3 Component States

Standard states:
- Default.
- Hover.
- Focus.
- Active.
- Disabled.
- Loading.

Feedback states:
- Success.
- Error.
- Warning.
- Empty.
- Selected.

Not every component requires every state.

Loading and Disabled are different states and may coexist.

## 3.4 Component Behavior

Every interactive component should define:
- Trigger.
- Action.
- Expected result.
- Feedback.
- Failure handling.
- Valid state transitions.

Keyboard behavior must be considered.

Animation does not prove that an operation succeeded.

## 3.5 Reusability & Composition

- Reuse repeated patterns.
- Avoid unnecessary duplication.
- Avoid over-abstraction.
- Give components clear responsibilities.
- Prefer composition for complex components.
- Minimize dependencies.
- Do not force reuse for unique project components.

## 3.6 Component Accessibility

- Keyboard support.
- Logical focus order.
- Visible focus.
- Semantic HTML and appropriate roles.
- Accessible labels.
- Accessible names for icon-only buttons.
- Clear errors and status changes.
- Accessible modal focus management.
- Screen reader testing.
- Automated and manual checks.

---

# PART 4 — DESIGN PROFILES

## 4.1 Design Profile Architecture

Four layers:
1. Core Foundation.
2. Design Profile.
3. Project Context.
4. Component Implementation.

One Primary Profile is mandatory.

Secondary Profiles may be used where relevant. They do not automatically replace the Primary Profile.

Profiles adapt to context rather than functioning as fixed templates.

## 4.2 Technology & Corporate

Identity:
- Professional.
- Modern.
- Trustworthy.
- Clean.
- Structured.

Guidelines:
- Neutral base.
- Primary colors support identity and actions.
- Blue is suggested, not mandatory.
- Inter, Manrope, and Plus Jakarta Sans are suitable candidates.
- Structured grids and clear alignment.
- Professional photography, diagrams, and data visualization where relevant.
- Subtle functional motion.

Use cases:
- Company websites.
- Education institutions.
- Professional services.
- Company profiles.
- Information portals.
- B2B landing pages.

Avoid unnecessary gradients, excessive accents, dense layouts, and distracting effects.

## 4.3 SaaS & Dashboard

Identity:
- Functional.
- Modern.
- Clean.
- Data-driven.
- Efficient.

Guidelines:
- Adapt information density to task complexity.
- Use structured grids and optional sidebars.
- Prioritize tables, charts, KPI cards, filters, and navigation.
- Use JetBrains Mono selectively for technical data.
- Keep status colors consistent.
- Do not add charts without a meaningful purpose.

Use cases:
- SaaS.
- Admin systems.
- Cloud management.
- Analytics.
- Monitoring.
- CRM/ERP.
- Developer tools.

## 4.4 Luxury & Premium

Identity:
- Elegant.
- Sophisticated.
- Refined.
- Exclusive.
- Timeless.

Guidelines:
- Quality comes from composition, typography, materials, and detail.
- Gold is optional, not mandatory.
- Use whitespace intentionally.
- Editorial layouts and controlled asymmetry are permitted.
- Product and editorial photography should be purposeful.
- Motion should be subtle.

Use cases:
- Luxury brands.
- Premium products.
- Hotels and hospitality.
- Fashion and lifestyle.
- High-end portfolios.

## 4.5 Food & Beverage

Identity:
- Appetizing.
- Welcoming.
- Expressive.
- Fresh.
- Memorable.

Adaptive priorities:
- Brand First.
- Product First.
- Combination of both.

Guidelines:
- Warm colors are not mandatory.
- Product names and prices must be easy to find.
- Product imagery should be relevant.
- Menu categories must be clear.
- Ordering features must be functional if presented as real interactions.

Common components:
- Menu Card.
- Product Card.
- Category Navigation.
- Price Label.
- Promo Banner.
- Order Button.
- Review Card.
- Location & Hours.

## 4.6 Creative & Digital

Identity:
- Expressive.
- Experimental.
- Innovative.
- Distinctive.

Guidelines:
- Creativity must strengthen identity, not create clutter.
- Expressive palettes and gradients are permitted.
- Asymmetric and editorial layouts are permitted.
- Layering and full-bleed composition may be used.
- Motion can be expressive but must remain purposeful.
- Accessibility and performance remain mandatory.

Common components:
- Creative Hero.
- Portfolio Grid.
- Project Showcase.
- Masonry Gallery.
- Interactive Card.
- Creative Navigation.
- Testimonial.
- CTA Section.

## 4.7 Minimal & Editorial

Identity:
- Minimal.
- Elegant.
- Calm.
- Structured.
- Timeless.

Guidelines:
- Minimalism means clarity, not simply fewer elements.
- Use whitespace to organize content.
- Editorial typography may combine serif and sans-serif.
- Long-form content must remain readable.
- Navigation and hierarchy must remain clear.
- Imagery must have a clear purpose.

Common components:
- Article Card.
- Editorial Header.
- Article Body.
- Table of Contents.
- Quote Block.
- Image Caption.
- Author Profile.
- Pagination.
- Minimal Navigation.
- Footer.

---

# PART 5 — MEDIUM-SPECIFIC ARCHITECTURE

## 5.1 Multi-Medium Architecture

Shared Foundation:
- Color.
- Typography.
- Spacing.
- Visual Hierarchy.
- Alignment.
- Design Principles.
- Accessibility.

Medium-Specific Architecture:
- Web & UI.
- Presentation.
- Documents.
- Branding.
- Data Visualization.

Shared identity does not require identical layouts across media.

## 5.2 Web & UI Design Foundation

Priorities:
- Responsive layout.
- Clear navigation.
- Functional interactions.
- Accessible components.
- Performance.
- Consistent token implementation.

Validate viewport behavior, interaction, loading, keyboard navigation, and content hierarchy.

## 5.3 Presentation Design Foundation

Slide structures may include:
- Title.
- Agenda.
- Section Divider.
- Content.
- Data/Chart.
- Comparison.
- Process/Timeline.
- Conclusion/Closing.

Rules:
- One primary message per slide.
- Strong title and supporting information.
- Readability at viewing distance.
- Avoid overcrowding.
- Maintain narrative flow.
- Prevent clipping and collisions.

A slide is not a document copied onto a screen.

## 5.4 Document Design Foundation

Structure may include:
- Title.
- Table of Contents.
- Introduction.
- Main Sections.
- Tables and Figures.
- References.
- Appendix.

Rules:
- A4, Letter, or custom page size as appropriate.
- Controlled margins and columns.
- Logical heading hierarchy.
- Readable paragraph spacing and line length.
- Consistent captions, lists, tables, and page numbering.
- Check export compatibility and print readability.

## 5.5 Branding & Visual Identity Foundation

Brand identity:
- Purpose and positioning.
- Personality.
- Target audience.
- Values.
- Voice.
- Visual identity.

Visual identity:
- Logo.
- Color palette.
- Typography.
- Imagery.
- Graphic elements.
- Layout language.

Logo rules should define variations, minimum size, clear space, backgrounds, placement, and incorrect use.

Adaptation modes:
- Existing Brand.
- New Brand.
- Brand Refresh.

Provided brand guidelines take priority where compatible with Hard Constraints.

## 5.6 Data Visualization Foundation

Supported types:
- Bar.
- Line.
- Pie/Donut.
- Area.
- Scatter.
- Table.
- KPI Card.
- Flowchart.

Principles:
- Accuracy.
- Clarity.
- Relevance.
- Consistency.
- Accessibility.
- Simplicity.

Validation:
- Source clarity.
- Appropriate axes and scales.
- Readable labels.
- Appropriate chart selection.
- Accurate data representation.
- Non-color alternatives.

## 5.7 Cross-Medium Design Principles

1. Visual Consistency.
2. Medium Adaptation.
3. Content First.
4. Accessibility.
5. Output Quality.

Do not force every identity element into every medium.

---

# PART 6 — GOVERNANCE & AI RULES

## 6.1 Design System Governance

Version format: MAJOR.MINOR.PATCH.

Governance statuses:
- Experimental.
- Draft.
- Approved.
- Deprecated.
- Archived.

Token lifecycle statuses:
- Experimental.
- Draft.
- Active.
- Deprecated.

Approved means the rule or documentation has been accepted. Active means a token is ready for implementation.

Validated and Released describe validation and publication readiness, not approval.

AI must not silently modify Approved standards.

## 6.2 AI Design Decision & Execution Rules

Operational workflow:

1. Understand Project Brief.
2. Analyze Project Context.
3. Select Design Profiles.
4. Define Design Direction.
5. Apply Design Tokens & Components.
6. Implement Design.
7. Evaluate & Refine.
8. Deliver.

Significant decisions require user approval.

If information is missing:
- Ask when the missing information materially affects the result.
- Otherwise state the assumption.

## 6.3 Conflict Resolution & Rule Hierarchy

### Layer A — Hard Constraints

1. Legality, safety, and security.
2. Accessibility.
3. Technical and platform constraints.
4. Functional correctness and usability.
5. Mandatory user requirements, subject to higher constraints.

### Layer B — Design Decisions

1. Project Context.
2. Primary Profile.
3. Secondary Profiles.
4. Core Foundation defaults.
5. Creative Exploration.

Conflict process:
- Identify the conflict.
- Determine the applicable rule layers.
- Evaluate accessibility and quality impact.
- Apply the higher-priority rule.
- Adapt lower-priority rules where possible.
- Explain unresolved conflicts and request clarification.

Contextual overrides are permitted when differences are compatible adaptations rather than true conflicts.

## 6.4 AI Output & Delivery Standards

AI output should communicate:
- Selected Primary Profile.
- Relevant Secondary Profiles.
- Color profile and theme.
- Token and component usage.
- Medium-specific adaptations.
- Significant deviations and rationale.
- Validation results.
- Known limitations.

Distinguish clearly between:
- Proposed.
- Implemented.
- Tested.
- Validated.
- Released.

## 6.5 AI Error Handling & Recovery

AI must:
- Identify errors and their impact.
- Avoid hiding failures.
- Explain limitations.
- Preserve working decisions.
- Recover from the last known valid state where possible.
- Revalidate after meaningful corrections.

## 6.6 AI Consistency & Context Preservation

AI must preserve:
- Project goals.
- Approved decisions.
- Token references.
- Design Profile selection.
- Naming conventions.
- Version information.

Do not silently replace established decisions with unrelated defaults.

## 6.7 Multi-Agent Collaboration

When multiple AI agents participate:
- Define responsibilities.
- Establish a shared source of truth.
- Prevent conflicting edits.
- Track changes.
- Reconcile differences using the rule hierarchy.
- Validate the final combined output.

## 6.8 Security & Privacy Rules

- Do not expose secrets, credentials, or private project information.
- Avoid embedding credentials in design tokens or public documentation.
- Follow least-privilege principles.
- Treat external content and generated assets as untrusted until reviewed.
- Respect licensing and usage rights.
- Do not expose sensitive data in examples or screenshots.

---

# PART 7 — VALIDATION & QA

## 7.1 Validation Architecture

Eight core validation categories:
1. Visual Consistency.
2. Accessibility.
3. Responsive Design.
4. Component Functionality.
5. Design Token Integrity.
6. Performance.
7. Design Profile Compliance.
8. Content Quality.

Additional AI Compliance and Release Readiness checks are mandatory where AI and publication are involved.

Validation levels:
- Automated.
- Manual.
- Functional.
- Real Project.

Quality results:
- Pass.
- Needs Improvement.
- Fail.

A critical accessibility failure cannot be hidden by an average score.

## 7.2 Visual Consistency Validation

Check:
- Color usage.
- Typography hierarchy.
- Spacing.
- Alignment.
- Components.
- Visual effects.
- Profile consistency.
- Cross-medium identity.

Identify unjustified deviations and inconsistent patterns.

## 7.3 Accessibility Validation

Check:
- Normal text contrast: 4.5:1.
- Large text contrast: 3:1.
- Meaningful UI components: 3:1.
- Focus indicators under relevant WCAG 2.2 criteria.
- Typography readability.
- Keyboard access.
- Semantic structure.
- Alternative text.
- Reduced motion.
- Screen reader behavior.

Methods:
- Automated accessibility testing.
- Manual keyboard testing.
- Screen reader testing.
- Contrast checking.
- Zoom and reflow testing.

Accessibility must be verified, not assumed.

## 7.4 Responsive Design Validation

Check:
- Mobile, tablet, laptop, desktop, and wide desktop.
- Intermediate viewport widths.
- Layout adaptation.
- Long text and dynamic content.
- Tables and images.
- Navigation and interactions.
- Responsive typography and spacing.
- Overflow, clipping, and overlap.

Methods:
- Browser DevTools.
- Real device testing.
- Content stress testing.
- Cross-browser testing.

Responsive design must be tested across viewports and content conditions.

## 7.5 Component Functionality Validation

Check:
- Triggers and actions.
- Expected results.
- State transitions.
- Forms and validation.
- Navigation links.
- Dropdowns, tabs, dialogs, and modals.
- Loading and feedback.
- Keyboard interaction.

Methods:
- Unit testing.
- Integration testing.
- Interaction testing.
- Keyboard testing.
- Automated UI testing.

A component is complete only when its behavior works, not just its appearance.

## 7.6 Design Token Integrity Validation

Check:
- JSON DTCG structure.
- Correct data types.
- Naming convention.
- Reference resolution.
- Circular dependencies.
- Theme and profile mappings.
- Component token dependencies.
- Documentation synchronization.

Methods:
- JSON Schema Validation.
- DTCG Compatibility Check.
- Reference Resolution.
- Circular Dependency Check.
- Theme Combination Testing.
- Documentation Comparison.

Every token must be valid, traceable, and consistent.

## 7.7 Performance Validation

Check:
- Asset optimization.
- Code efficiency.
- Dependency usage.
- Animation performance.
- Loading behavior.
- Layout stability.

Web Core Web Vitals targets:

| Metric | Target |
|---|---:|
| LCP | ≤ 2.5 seconds |
| INP | ≤ 200 ms |
| CLS | ≤ 0.1 |

Targets are evaluated at the 75th percentile where applicable.

Methods:
- Lighthouse.
- PageSpeed Insights.
- Browser Performance Tools.
- Bundle Analysis.
- Network Inspection.
- Real Device Testing.

Performance metrics must adapt to the medium.

## 7.8 Design Profile Compliance Validation

Check:
- Primary Profile suitability.
- Secondary Profile relevance.
- Project context alignment.
- Foundation compliance.
- Justification for deviations.
- Hard Constraint compliance.

Profile compliance means following design intent, not copying a template.

## 7.9 Content Quality Validation

Check:
- Accuracy.
- Source traceability where needed.
- Information hierarchy.
- Readability.
- Medium adaptation.
- Visual-content alignment.
- Preservation of original meaning.

Do not fabricate data, claims, or sources.

Good design must communicate accurate and meaningful content.

## 7.10 AI Compliance Validation

Check:
- Hard Constraint compliance.
- Rule hierarchy.
- Token usage.
- Component usage.
- Profile selection.
- Implementation integrity.
- Accurate testing claims.
- Documentation synchronization.

AI must follow the Design System, not silently rewrite it.

## 7.11 Final Quality Gate & Release Readiness

Release requirements:
- Foundation readiness.
- Token readiness.
- Component readiness.
- AI Skill readiness.
- Validation readiness.
- Documentation and governance readiness.

Release statuses:

| Status | Meaning |
|---|---|
| Draft | Still being prepared |
| Ready for Testing | Ready for validation |
| Validated | Passed the defined validation |
| Released | Officially published |

Release blockers:
- Hard Constraint violations.
- Critical accessibility issues.
- Broken token references.
- Critical functional failures.
- Inconsistent essential documentation.
- Unreliable test results.

Every release must record:
- Version.
- Validation status.
- Unresolved issues.
- Known risks.
- Final decision and rationale.

A Design System is ready for release only when its requirements are verified.

---

# DOCUMENT CONTROL

## Approval and Validation Policy

Approved Draft means the specification has been agreed upon conceptually.

It does not automatically mean:
- Technical implementation is complete.
- Accessibility has passed testing.
- Token files are valid.
- AI Skill has been tested.
- A public release is ready.

## Source of Truth

Current repository source-of-truth structure:
- The GitHub repository (`main`) is the authoritative source of truth.
- Modular DTCG JSON files under `tokens/` (`414` source tokens across Primitive, Semantic, and Component layers plus `tokens/themes/themes.json`) are authoritative for implemented token values.
- Generated distribution outputs (gitignored; never edited manually) include the consolidated DTCG Design Tokens JSON bundle in `build/tokens/tokens.json` (`scripts/build_tokens.py`, exported via `@fawwazcode-git/personal-design-system/tokens`; `414` tokens under `primitive`, `semantic`, `component` with `254` aliases preserved and `120` theme configurations excluded), per-theme resolved JSON files in `build/themes/*.json` (`scripts/build_theme.py`), and layered CSS Custom Properties in `build/css/` (`scripts/build_css.py` / `scripts/validate_css.py`).
- Markdown documents explain rules, architecture, and operational workflows.
- Operational AI agent guidance lives in [AI-AGENT-USAGE.md](AI-AGENT-USAGE.md) alongside repository-level maintainer rules in [AGENTS.md](../AGENTS.md), the Google Antigravity consumer skill in [skills/personal-design-system/SKILL.md](../skills/personal-design-system/SKILL.md) (via [.agents/skills.json](../.agents/skills.json)), and the static compliance validator in [scripts/validate_pds_compliance.py](../scripts/validate_pds_compliance.py) (all repository-only; excluded from the `44`-file `v0.3.0` npm tarball per `DEC-101`).
- Consumer UI implementations remain separate from this token specification repository.

## Supporting Documents

1. [README.md](../README.md)
2. [AGENTS.md](../AGENTS.md)
3. [USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md)
4. [INTEGRATION-RECIPES.md](INTEGRATION-RECIPES.md)
5. [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md)
6. [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md)
7. [AI-AGENT-USAGE.md](AI-AGENT-USAGE.md)
8. [COMPLIANCE-VALIDATOR.md](COMPLIANCE-VALIDATOR.md)
9. [M8.1-COMPLIANCE-VALIDATOR-REPORT.md](M8.1-COMPLIANCE-VALIDATOR-REPORT.md)
10. [M8.2-EMPIRICAL-VALIDATION-REPORT.md](M8.2-EMPIRICAL-VALIDATION-REPORT.md)
11. [TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md)
12. [DECISION-REGISTER.md](DECISION-REGISTER.md)
13. [CHANGELOG.md](../CHANGELOG.md)

## Current Document Status

**Active Conceptual Specification (MVP Token & Theme Layer Implemented; AI Agent Integration M6–M8 Complete).**

- **Implemented & Validated:** `160` Primitive tokens, `118` Semantic tokens, `136` Component tokens (Button, Checkbox, Input, Select, Textarea v1), consolidated DTCG Design Tokens JSON bundle (`scripts/build_tokens.py` → `build/tokens/tokens.json`, `414` tokens, `254` aliases preserved, exported via `./tokens`), `120`-combination deterministic JSON theme builder (`scripts/build_theme.py`), contrast-preserving layered CSS Custom Properties generator and 120-theme parity validator (`scripts/build_css.py`, `scripts/validate_css.py` → `build/css/`), primitive/component validators (`scripts/validate_primitives.py`, `scripts/validate_components.py`), strict WCAG 2.2 AA contrast audit (`scripts/audit_theme_accessibility.py --strict`, `120/120` themes PASS), and repository-only AI Agent Integration **M6–M8** (`AGENTS.md`, upgraded `docs/AI-AGENT-USAGE.md`, `skills/personal-design-system/SKILL.md`, `.agents/skills.json`, `scripts/validate_pds_compliance.py`, and M8.2 empirical consumer validation — all PASS).
- **Planned / Not Implemented & Outstanding Verification Boundaries:** Additional platform transformers (`TypeScript`, `Dart`), JSON Pointer (`$ref`) and DTCG Resolver Module 2025.10 standard resolver documents, shadow/elevation/opacity/motion/layout/breakpoint JSON tokens, production UI framework components, full manual WCAG 2.2 AA certification, assistive technology testing (screen readers, `200%` text-only zoom, forced-colors mode), and negative-control empirical consumer compliance testing.
