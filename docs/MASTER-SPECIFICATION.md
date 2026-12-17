# PERSONAL DESIGN SYSTEM
## Master Specification

| Metadata | Value |
|---|---|
| Document Type | Master Specification |
| Version | 0.1.0 |
| Status | Draft |
| Design Direction | Modern Minimalist |
| Design Approach | Adaptive |
| Color Approach | Balanced |
| Scope | Multi-Medium Design System |
| Primary Users | Human Designers & AI Agents |
| Source of Truth | GitHub Repository (after publication) |

---

# PART 1 — SYSTEM OVERVIEW

## 1.1 Purpose

Personal Design System adalah sistem desain yang dapat digunakan kembali untuk menghasilkan desain yang konsisten, adaptif, mudah dipelihara, dan berkualitas.

Sistem ini dirancang untuk membantu manusia dan AI menghasilkan:
- Website dan web application.
- Dashboard dan SaaS.
- Presentation.
- Documents.
- Branding dan visual identity.
- Data visualization.
- Creative digital projects.

## 1.2 Core Design Direction

**Modern Minimalist**
- Mengutamakan kejelasan dan struktur.
- Menggunakan elemen visual secara terukur.
- Menghindari dekorasi yang tidak memiliki tujuan.
- Mempertahankan kualitas visual dan fungsional.

**Balanced Color Approach**
- Neutral colors menjadi dasar.
- Primary colors membangun identitas.
- Secondary dan accent colors mendukung hierarki.
- Semantic colors mempertahankan makna fungsional.

**Adaptive Design Approach**
- Sistem menyesuaikan konteks proyek.
- Tidak semua proyek harus terlihat sama.
- Prinsip dan kualitas tetap konsisten meskipun implementasi berbeda.

## 1.3 Core Principles

1. Consistency Without Uniformity.
2. Context Before Decoration.
3. Function Before Appearance.
4. Accessibility by Design.
5. Reusability Without Over-Abstraction.
6. Quality Before Aesthetics.
7. Adaptation Without Breaking Core Rules.

## 1.4 System Scope

Sistem memiliki delapan lapisan utama:

1. Core Foundation.
2. Design Tokens.
3. Component System.
4. Design Profiles.
5. Medium-Specific Architecture.
6. Governance & AI Rules.
7. Validation & QA.
8. AI Skill.

---

# PART 2 — CORE FOUNDATIONS

## 2.1 Color Foundation

### 2.1.1 Color Architecture

Sistem warna menggunakan pendekatan Multi-Palette Design System.

AI memilih palette berdasarkan:
- Brand identity.
- Target audience.
- Industry dan project context.
- Project objectives.
- Visual character dan mood.
- Accessibility requirements.

Industry tidak boleh menjadi satu-satunya dasar pemilihan palette.

### 2.1.2 Palette Collections

Setiap palette memiliki tiga peran utama:
- Primary.
- Secondary.
- Accent.

Neutral colors dikelola secara terpisah.

#### Technology & Corporate

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Corporate Blue | #142B4A | #2563EB | #06B6D4 |
| Cyber Tech | #0B1120 | #1D4ED8 | #22D3EE |
| Modern SaaS | #334155 | #3B82F6 | #38BDF8 |

#### Nature & Sustainability

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Forest Green | #183A2D | #3F7652 | #A3B18A |
| Fresh Organic | #52796F | #84A98C | #E9C46A |
| Earthy Natural | #606C38 | #A68A64 | #DDA15E |

#### Luxury & Premium

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Classic Luxury | #171717 | #C5A46D | #F5F0E8 |
| Modern Luxury | #292524 | #A8A29E | #D6C5A5 |
| Soft Luxury | #6B5B50 | #B8A99A | #F1E9DC |

#### Food & Beverage

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Coffee & Warm | #5C4033 | #C4A484 | #D97745 |
| Fresh & Natural | #52796F | #CAD2C5 | #E9C46A |
| Modern & Playful | #F26B5B | #F4A261 | #264653 |
| Artisan & Rustic | #9C4A32 | #B08968 | #E6CCB2 |

#### Creative & Digital

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Digital Violet | #312E81 | #6366F1 | #A78BFA |
| Vibrant Creative | #E63946 | #F4A261 | #6A4C93 |
| Modern Gradient | #2563EB | #7C3AED | #06B6D4 |

#### Minimal & Editorial

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Pure Minimal | #171717 | #737373 | #D4D4D4 |
| Editorial Classic | #292524 | #A8A29E | #B08968 |
| Warm Minimal | #57534E | #A8A29E | #D6C5B5 |
| Monochrome | #000000 | #666666 | #FFFFFF |

### 2.1.3 Neutral Color Profiles

**Pure Neutral**
- 950: #0A0A0A
- 900: #171717
- 700: #404040
- 500: #737373
- 300: #D4D4D4
- 200: #E5E5E5
- 100: #F5F5F5
- 50: #FAFAFA
- White: #FFFFFF

**Cool Neutral**
- 950: #0B1120
- 900: #111827
- 700: #374151
- 500: #6B7280
- 300: #CBD5E1
- 200: #E2E8F0
- 100: #F1F5F9
- 50: #F8FAFC
- White: #FFFFFF

**Warm Neutral**
- 950: #1C1917
- 900: #292524
- 700: #57534E
- 500: #78716C
- 300: #D6D3D1
- 200: #E7E5E4
- 100: #F5F5F4
- 50: #FAFAF9
- White: #FFFFFF

### 2.1.4 Semantic Colors

| Category | Default | Background | Foreground | Border |
|---|---|---|---|---|
| Success | #15803D | #F0FDF4 | #166534 | #BBF7D0 |
| Error | #DC2626 | #FEF2F2 | #991B1B | #FECACA |
| Warning | #D97706 | #FFFBEB | #92400E | #FDE68A |
| Info | #2563EB | #EFF6FF | #1E40AF | #BFDBFE |

Semantic colors retain their meaning independently of the selected brand palette.

### 2.1.5 Text Color Tokens

Tokens:
- text-primary
- text-secondary
- text-tertiary
- text-disabled
- text-inverse
- text-link

Light mode:

| Profile | Primary | Secondary | Tertiary | Disabled | Inverse | Link |
|---|---|---|---|---|---|---|
| Pure | #171717 | #404040 | #737373 | #A3A3A3 | #FFFFFF | #2563EB |
| Cool | #111827 | #374151 | #6B7280 | #9CA3AF | #FFFFFF | #2563EB |
| Warm | #292524 | #57534E | #78716C | #A8A29E | #FFFFFF | #2563EB |

Dark mode:

| Profile | Primary | Secondary | Tertiary | Disabled | Inverse | Link |
|---|---|---|---|---|---|---|
| Pure | #FAFAFA | #D4D4D4 | #A3A3A3 | #737373 | #171717 | #60A5FA |
| Cool | #F9FAFB | #D1D5DB | #9CA3AF | #6B7280 | #111827 | #60A5FA |
| Warm | #FAFAF9 | #D6D3D1 | #A8A29E | #78716C | #292524 | #60A5FA |

### 2.1.6 Border Color Tokens

Tokens:
- border-default
- border-subtle
- border-strong
- border-focus
- border-disabled
- border-error

Light mode:

| Profile | Default | Subtle | Strong | Focus | Disabled | Error |
|---|---|---|---|---|---|---|
| Pure | #D4D4D4 | #E5E5E5 | #A3A3A3 | #2563EB | #E5E5E5 | #DC2626 |
| Cool | #CBD5E1 | #E2E8F0 | #94A3B8 | #2563EB | #E2E8F0 | #DC2626 |
| Warm | #D6D3D1 | #E7E5E4 | #A8A29E | #2563EB | #E7E5E4 | #DC2626 |

Dark mode:

| Profile | Default | Subtle | Strong | Focus | Disabled | Error |
|---|---|---|---|---|---|---|
| Pure | #404040 | #262626 | #737373 | #60A5FA | #262626 | #F87171 |
| Cool | #374151 | #1F2937 | #6B7280 | #60A5FA | #1F2937 | #F87171 |
| Warm | #57534E | #44403C | #78716C | #60A5FA | #44403C | #F87171 |

### 2.1.7 Color Usage Rules

Hierarchy:
1. Neutral.
2. Primary.
3. Secondary.
4. Accent.
5. Semantic.

The 60–30–10 rule is a flexible heuristic, not a mandatory formula.

Semantic colors must not be used merely for decoration.

WCAG AA baseline:
- Normal text: 4.5:1.
- Large text: 3:1.
- Meaningful UI components and indicators: 3:1.

Color alone must not communicate essential information.

### 2.1.8 Dark & Light Mode

Supported modes:
- Light.
- Dark.
- System.

The same semantic token names are retained across modes, while their mapped values change.

System mode follows the operating system preference. Explicit user selection takes priority.

Dark mode must not be treated as a simple inversion of light mode.

### 2.1.9 Color Accessibility Validation

All supported combinations must be checked:
- Palette.
- Neutral profile.
- Semantic mapping.
- Light and Dark modes.
- Text and background combinations.
- UI component boundaries.
- Focus indicators.

Failing values must be corrected before implementation is considered validated.

---

## 2.2 Typography Foundation

### 2.2.1 Font Families

| Font | Role | Fallback |
|---|---|---|
| Inter | General UI | Arial |
| Manrope | Modern & Expressive | Arial |
| Plus Jakarta Sans | Friendly & Modern | Arial |
| Lora | Editorial Serif | Georgia |
| Playfair Display | Display Serif | Georgia |
| JetBrains Mono | Technical | Consolas |

Font availability, licensing, and embedding must be checked for each implementation.

### 2.2.2 Typography Scale v0.2

| Level | Default Size |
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

Sizes are flexible defaults. Display may increase to 56–72 px when justified.

### 2.2.3 Font Weights

- Regular: 400.
- Medium: 500.
- SemiBold: 600.
- Bold: 700.
- ExtraBold: 800.

### 2.2.4 Line Height

| Text Type | Line Height |
|---|---:|
| Display | 1.1 |
| Heading | 1.2 |
| Body Large | 1.6 |
| Body | 1.5 |
| Body Small | 1.5 |
| Caption | 1.4 |

### 2.2.5 Letter Spacing

| Text Type | Letter Spacing |
|---|---:|
| Display | -0.03em |
| H1–H2 | -0.02em |
| H3–H4 | -0.01em |
| Body | 0em |
| Body Small | 0em |
| Caption | +0.01em |
| Label / Overline | +0.05em |

Values may adapt to font characteristics and medium.

### 2.2.6 Font Pairing Rules

- One font family is the default when sufficient.
- Two primary families may be used when hierarchy or identity requires.
- Font roles must remain clear.
- Monospace may be added for technical content.
- Avoid unnecessary font combinations.

### 2.2.7 Typography Accessibility

- Maintain relevant WCAG contrast.
- Use readable sizes.
- Maintain logical heading hierarchy.
- Provide comfortable line length and line height.
- Test zoom, reflow, clipping, and responsiveness.
- Presentations must remain readable at viewing distance.
- Documents must be readable in print.

---

## 2.3 Spacing Foundation

### 2.3.1 Spacing Scale v0.2

| Token | Value |
|---|---:|
| 4XS | 2 px |
| 3XS | 4 px |
| 2XS | 8 px |
| XS | 12 px |
| SM | 16 px |
| MD | 24 px |
| LG | 32 px |
| XL | 48 px |
| 2XL | 64 px |
| 3XL | 96 px |

Base principle: multiples of 4 px, with 2 px available for extra-small adjustments.

Custom values are permitted when justified.

### 2.3.2 Spacing Application

Suggested component padding:

| Component | Suggested Padding |
|---|---|
| Small Button | 8–12 px vertical, 12–16 px horizontal |
| Medium Button | 12 px vertical, 20–24 px horizontal |
| Large Button | 16 px vertical, 24–32 px horizontal |
| Small Card | 16 px |
| Medium Card | 24 px |
| Large Card | 32 px |
| Input Field | 12–16 px |

Suggested component gaps:
- Icon–text: 8 px.
- Label–input: 8 px.
- Heading–description: 8–12 px.
- Form inputs: 16–24 px.
- Card gap: 16–24 px.
- Section gap: 48–96 px.

### 2.3.3 Responsive Spacing

| Element | Mobile | Tablet | Desktop |
|---|---:|---:|---:|
| Page Padding | 16 px | 24 px | 32 px |
| Card Padding | 16 px | 20 px | 24 px |
| Section Gap | 32–48 px | 40–64 px | 48–96 px |
| Component Gap | 12–16 px | 16–20 px | 16–24 px |

Spacing adapts to density and content. Not every dimension must scale proportionally.

---

## 2.4 Layout & Grid Foundation

### 2.4.1 Container Width

| Container | Maximum Width |
|---|---:|
| Narrow | 640 px |
| Medium | 768 px |
| Wide | 1024 px |
| Extra Wide | 1280 px |
| Full Width | 1440 px or more |

Page padding:
- Mobile: 16 px.
- Tablet: 24 px.
- Laptop: 32 px.
- Large Desktop: 40–48 px.

Content width depends on content type, density, columns, viewport, and user goals.

### 2.4.2 Grid Structure

Web defaults:
- Mobile: 4 columns.
- Tablet: 8 columns.
- Desktop: 12 columns.

Common divisions:
- 12/12.
- 6/6.
- 8/4.
- 4/4/4.
- 7/5.
- Dashboard 3/6/3.

Grid is a structural tool, not a rigid restriction.

### 2.4.3 Column & Row Gutter

Baseline column gutter:
- Mobile: 16 px.
- Tablet: 20 px.
- Laptop: 24 px.
- Large Desktop: 32 px.

Gutter follows layout density and structure. Nested grids and dense dashboards may use smaller values.

### 2.4.4 Alignment

Horizontal:
- Left.
- Center.
- Right.
- Justify.

Vertical:
- Top.
- Center.
- Bottom.

Text alignment defaults to left. Center and justify are used when context supports them.

Alignment creates clarity, not merely symmetry.

### 2.4.5 Responsive Layout

Starting breakpoints:
- Mobile: below 640 px.
- Tablet: 640–1023 px.
- Desktop: 1024 px and above.
- Wide Desktop: 1280 px and above.

Breakpoints are content-driven defaults, not mandatory device labels.

Responsive rules:
- Preserve essential functionality.
- Adapt navigation and component arrangement.
- Avoid unintended overflow.
- Maintain hierarchy.
- Test intermediate viewport widths.

### 2.4.6 Responsive Testing

Test:
- Multiple viewport widths.
- Long text.
- Large tables.
- Images and dynamic content.
- Navigation and interactions.
- Keyboard accessibility.
- Zoom and readability.
- Cross-browser behavior.

Responsive design must be tested, not assumed.

---

## 2.5 Accessibility Foundation

Accessibility is a Hard Constraint.

Requirements:
- Relevant WCAG contrast.
- Keyboard accessibility.
- Visible focus.
- Logical reading and focus order.
- Semantic structure.
- Accessible labels.
- Alternative text for informative images.
- Reduced motion support.
- Clear error and status feedback.
- Screen reader compatibility.

Do not rely solely on color, animation, sound, or hover to communicate essential information.

---

## 2.6 Visual Effects Foundation

### Border Width

| Type | Value |
|---|---:|
| None | 0 px |
| Thin | 1 px |
| Medium | 2 px |
| Thick | 4 px |

### Radius

| Token | Value |
|---|---:|
| None | 0 px |
| XS | 4 px |
| SM | 6 px |
| MD | 8 px |
| LG | 12 px |
| XL | 16 px |
| 2XL | 24 px |
| Full | 9999 px |

### Shadow & Elevation

Elevation levels:
- 0: Base surface.
- 1: Card.
- 2: Dropdown.
- 3: Floating Action Button.
- 4: Modal/Dialog.

Shadow tokens:
- None.
- XS.
- SM.
- MD.
- LG.
- XL.

Exact blur, spread, and opacity values remain pending token implementation.

### Iconography

Styles:
- Outline (default).
- Filled.
- Duotone when purposeful.

Sizes:
- XS: 12 px.
- SM: 16 px.
- MD: 20 px.
- LG: 24 px.
- XL: 32 px.
- 2XL: 48 px.

Suggested libraries:
- Lucide.
- Material Symbols.
- Phosphor Icons.

### Imagery & Illustration

Categories:
- Photography.
- Illustration.
- 3D Graphics.
- Decorative Graphics.

Common ratios:
- 1:1.
- 4:3.
- 3:2.
- 16:9.
- 9:16.
- Flexible.

Use appropriate resolution, crop, alt text, licensing, and optimized formats such as WebP or AVIF when supported.

### Motion & Animation

Durations:
- Instant: 0 ms.
- Fast: 100–150 ms.
- Normal: 200–300 ms.
- Moderate: 300–400 ms.
- Slow: 400–600 ms.

Easing:
- Ease Out: entering.
- Ease In: exiting.
- Ease In Out: two-way transitions.
- Linear: constant progress.

Motion must be purposeful, accessible, performant, and responsive to reduced-motion preferences.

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

Button variants:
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

After publication:
- GitHub repository is the source of truth.
- JSON DTCG is the source for token values.
- Markdown documents explain rules and specifications.
- SKILL.md provides AI execution instructions.
- Project implementation remains separate from the specification.

## Planned Supporting Documents

1. `DECISION-REGISTER.md`
2. `TOKEN-REFERENCE.md`
3. `CHANGELOG.md`

## Current Document Status

**Draft — Conceptually assembled from approved decisions.**

Technical verification, token implementation, AI Skill implementation, real-project testing, and release approval remain outstanding.
