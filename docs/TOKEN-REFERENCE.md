# TOKEN REFERENCE
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Token Reference |
| Version | 0.1.0 |
| Status | Draft |
| Related Document | MASTER-SPECIFICATION.md |
| Token Architecture | Primitive → Semantic → Component |
| Source Format | JSON DTCG |

---

# 1. TOKEN STATUS

| Status | Meaning |
|---|---|
| Approved Draft | Conceptually agreed, pending implementation and validation |
| Pending Specification | Value or rule has not yet been finalized |
| Active | Implemented and ready for use |
| Deprecated | No longer recommended |

All values in this document are conceptual defaults unless explicitly marked otherwise.

# 2. TOKEN ARCHITECTURE

Three token layers:

1. Primitive Tokens — raw design values.
2. Semantic Tokens — values assigned to meaningful design roles.
3. Component Tokens — values specific to component properties and states.

Dependency direction:

Primitive → Semantic → Component.

Circular dependencies are prohibited.

## 2.1 Current JSON Implementation

The current color token implementation is organized into two JSON files:

| File | Logical Namespace | Token Count |
|---|---|---:|
| `tokens/primitives/color.json` | `primitive.color` | 107 |
| `tokens/semantic/color.json` | `semantic.color` | 16 |
| **Total** | | **123** |

### Primitive Color Structure

The Primitive Color namespace contains:

- `brandPalettes`: 60 tokens across 20 brand palettes.
- `neutralProfiles`: 27 tokens across 3 neutral profiles.
- Status color families (`green`, `red`, `amber`, and `blue`): 20 tokens across five scales (`50`, `200`, `400`, `600`, and `800`).

### Semantic Color Structure

The Semantic Color namespace contains 16 tokens:

- `success`: default, background, foreground, border.
- `error`: default, background, foreground, border.
- `warning`: default, background, foreground, border.
- `info`: default, background, foreground, border.

Semantic color values reference Primitive Color tokens through aliases.

These counts represent the current implementation only. They do not indicate that all token categories in this reference document have been implemented.

# 3. COLOR PALETTE TOKENS

Each palette contains Primary, Secondary, and Accent roles.

## 3.1 Technology & Corporate

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Corporate Blue | #142B4A | #2563EB | #06B6D4 |
| Cyber Tech | #0B1120 | #1D4ED8 | #22D3EE |
| Modern SaaS | #334155 | #3B82F6 | #38BDF8 |

## 3.2 Nature & Sustainability

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Forest Green | #183A2D | #3F7652 | #A3B18A |
| Fresh Organic | #52796F | #84A98C | #E9C46A |
| Earthy Natural | #606C38 | #A68A64 | #DDA15E |

## 3.3 Luxury & Premium

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Classic Luxury | #171717 | #C5A46D | #F5F0E8 |
| Modern Luxury | #292524 | #A8A29E | #D6C5A5 |
| Soft Luxury | #6B5B50 | #B8A99A | #F1E9DC |

## 3.4 Food & Beverage

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Coffee & Warm | #5C4033 | #C4A484 | #D97745 |
| Fresh & Natural | #52796F | #CAD2C5 | #E9C46A |
| Modern & Playful | #F26B5B | #F4A261 | #264653 |
| Artisan & Rustic | #9C4A32 | #B08968 | #E6CCB2 |

## 3.5 Creative & Digital

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Digital Violet | #312E81 | #6366F1 | #A78BFA |
| Vibrant Creative | #E63946 | #F4A261 | #6A4C93 |
| Modern Gradient | #2563EB | #7C3AED | #06B6D4 |

## 3.6 Minimal & Editorial

| Palette | Primary | Secondary | Accent |
|---|---|---|---|
| Pure Minimal | #171717 | #737373 | #D4D4D4 |
| Editorial Classic | #292524 | #A8A29E | #B08968 |
| Warm Minimal | #57534E | #A8A29E | #D6C5B5 |
| Monochrome | #000000 | #666666 | #FFFFFF |

# 4. NEUTRAL COLOR TOKENS

## 4.1 Pure Neutral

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

## 4.2 Cool Neutral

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

## 4.3 Warm Neutral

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

# 5. SEMANTIC COLOR TOKENS

| Category | Default | Background | Foreground | Border |
|---|---|---|---|---|
| Success | #15803D | #F0FDF4 | #166534 | #BBF7D0 |
| Error | #DC2626 | #FEF2F2 | #991B1B | #FECACA |
| Warning | #D97706 | #FFFBEB | #92400E | #FDE68A |
| Info | #2563EB | #EFF6FF | #1E40AF | #BFDBFE |

Semantic roles remain independent of the selected brand palette.

# 6. TEXT COLOR TOKENS

Token names:
- text-primary
- text-secondary
- text-tertiary
- text-disabled
- text-inverse
- text-link

## 6.1 Light Mode

| Profile | Primary | Secondary | Tertiary | Disabled | Inverse | Link |
|---|---|---|---|---|---|---|
| Pure | #171717 | #404040 | #737373 | #A3A3A3 | #FFFFFF | #2563EB |
| Cool | #111827 | #374151 | #6B7280 | #9CA3AF | #FFFFFF | #2563EB |
| Warm | #292524 | #57534E | #78716C | #A8A29E | #FFFFFF | #2563EB |

## 6.2 Dark Mode

| Profile | Primary | Secondary | Tertiary | Disabled | Inverse | Link |
|---|---|---|---|---|---|---|
| Pure | #FAFAFA | #D4D4D4 | #A3A3A3 | #737373 | #171717 | #60A5FA |
| Cool | #F9FAFB | #D1D5DB | #9CA3AF | #6B7280 | #111827 | #60A5FA |
| Warm | #FAFAF9 | #D6D3D1 | #A8A29E | #78716C | #292524 | #60A5FA |

# 7. BORDER COLOR TOKENS

Token names:
- border-default
- border-subtle
- border-strong
- border-focus
- border-disabled
- border-error

## 7.1 Light Mode

| Profile | Default | Subtle | Strong | Focus | Disabled | Error |
|---|---|---|---|---|---|---|
| Pure | #D4D4D4 | #E5E5E5 | #A3A3A3 | #2563EB | #E5E5E5 | #DC2626 |
| Cool | #CBD5E1 | #E2E8F0 | #94A3B8 | #2563EB | #E2E8F0 | #DC2626 |
| Warm | #D6D3D1 | #E7E5E4 | #A8A29E | #2563EB | #E7E5E4 | #DC2626 |

## 7.2 Dark Mode

| Profile | Default | Subtle | Strong | Focus | Disabled | Error |
|---|---|---|---|---|---|---|
| Pure | #404040 | #262626 | #737373 | #60A5FA | #262626 | #F87171 |
| Cool | #374151 | #1F2937 | #6B7280 | #60A5FA | #1F2937 | #F87171 |
| Warm | #57534E | #44403C | #78716C | #60A5FA | #44403C | #F87171 |

# 8. TYPOGRAPHY TOKENS

## 8.1 Font Families

| Font | Role | Fallback |
|---|---|---|
| Inter | General UI | Arial |
| Manrope | Modern & Expressive | Arial |
| Plus Jakarta Sans | Friendly & Modern | Arial |
| Lora | Editorial Serif | Georgia |
| Playfair Display | Display Serif | Georgia |
| JetBrains Mono | Technical | Consolas |

## 8.2 Typography Scale

| Token | Value |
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

Display may expand to 56–72 px when justified. These values are flexible defaults.

## 8.3 Font Weights

| Token | Value |
|---|---:|
| Regular | 400 |
| Medium | 500 |
| SemiBold | 600 |
| Bold | 700 |
| ExtraBold | 800 |

## 8.4 Line Height

| Token | Value |
|---|---:|
| Display | 1.1 |
| Heading | 1.2 |
| Body Large | 1.6 |
| Body | 1.5 |
| Body Small | 1.5 |
| Caption | 1.4 |

## 8.5 Letter Spacing

| Token | Value |
|---|---:|
| Display | -0.03em |
| H1–H2 | -0.02em |
| H3–H4 | -0.01em |
| Body | 0em |
| Body Small | 0em |
| Caption | +0.01em |
| Label / Overline | +0.05em |

# 9. SPACING TOKENS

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

# 10. SPACING APPLICATION DEFAULTS

## 10.1 Component Padding

| Component | Size | Proposed Padding |
|---|---|---|
| Button | Small | 8–12 px vertical, 12–16 px horizontal |
| Button | Medium | 12 px vertical, 20–24 px horizontal |
| Button | Large | 16 px vertical, 24–32 px horizontal |
| Card | Small | 16 px |
| Card | Medium | 24 px |
| Card | Large | 32 px |
| Input | Default | 12–16 px |

Status: Approved Draft.

These values are contextual defaults, not mandatory dimensions.

## 10.2 Component Spacing

| Relationship | Proposed Spacing |
|---|---:|
| Icon–Text | 8 px |
| Label–Input | 8 px |
| Heading–Description | 8–12 px |
| Form Input Spacing | 16–24 px |
| Card Gap | 16–24 px |
| Section Gap | 48–96 px |

Status: Approved Draft.

## 10.3 Responsive Spacing

| Element | Mobile | Tablet | Desktop |
|---|---:|---:|---:|
| Page Padding | 16 px | 24 px | 32 px |
| Card Padding | 16 px | 20 px | 24 px |
| Section Gap | 32–48 px | 40–64 px | 48–96 px |
| Component Gap | 12–16 px | 16–20 px | 16–24 px |

Large Desktop page padding remains 40–48 px as a contextual default.

Status: Approved Draft.

# 11. LAYOUT TOKENS & DEFAULTS

## 11.1 Container Widths

| Token | Value |
|---|---:|
| Narrow | 640 px |
| Medium | 768 px |
| Wide | 1024 px |
| Extra Wide | 1280 px |
| Full Width | 1440 px or more |

## 11.2 Page Padding

| Viewport | Value |
|---|---:|
| Mobile | 16 px |
| Tablet | 24 px |
| Laptop | 32 px |
| Large Desktop | 40–48 px |

## 11.3 Grid Defaults

| Viewport | Columns |
|---|---:|
| Mobile | 4 |
| Tablet | 8 |
| Desktop | 12 |

## 11.4 Column Gutter

| Viewport | Value |
|---|---:|
| Mobile | 16 px |
| Tablet | 20 px |
| Laptop | 24 px |
| Large Desktop | 32 px |

## 11.5 Breakpoints

| Breakpoint | Value |
|---|---|
| Mobile | <640 px |
| Tablet | 640–1023 px |
| Desktop | ≥1024 px |
| Wide Desktop | ≥1280 px |

These are starting defaults, not rigid device rules.

# 12. BORDER & RADIUS TOKENS

## 12.1 Border Width

| Token | Value |
|---|---:|
| None | 0 px |
| Thin | 1 px |
| Medium | 2 px |
| Thick | 4 px |

## 12.2 Radius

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

# 13. SHADOW & ELEVATION

## 13.1 Elevation

| Level | Usage |
|---|---|
| 0 | Base Surface |
| 1 | Card |
| 2 | Dropdown |
| 3 | Floating Action Button |
| 4 | Modal / Dialog |

## 13.2 Shadow Tokens

- None
- XS
- SM
- MD
- LG
- XL

Exact blur, spread, opacity, and color values:

**Status: Pending Specification.**

They must be defined and tested before implementation.

# 14. ICON TOKENS

| Token | Value |
|---|---:|
| XS | 12 px |
| SM | 16 px |
| MD | 20 px |
| LG | 24 px |
| XL | 32 px |
| 2XL | 48 px |

Default style: Outline.

Filled and Duotone are permitted when justified.

Interactive target dimensions must be specified separately from visible icon dimensions.

# 15. MOTION TOKENS

## 15.1 Duration

| Token | Value |
|---|---:|
| Instant | 0 ms |
| Fast | 100–150 ms |
| Normal | 200–300 ms |
| Moderate | 300–400 ms |
| Slow | 400–600 ms |

## 15.2 Easing

| Token | Usage |
|---|---|
| Ease Out | Entering |
| Ease In | Exiting |
| Ease In Out | Two-way transition |
| Linear | Constant progress |

Exact easing curves and implementation values:

**Status: Pending Specification.**

# 16. THEME MANAGEMENT

Supported modes:
- Light.
- Dark.
- System.

Color Profile, Theme Mode, and Semantic Mapping are independent and composable.

Explicit user selection overrides system preference.

Fallback mode: Light.

Every supported combination must be tested.

# 17. TOKEN NAMING CONVENTION

## 17.1 JSON Source Naming

- Use camelCase for JSON token properties.
- Use English.
- Use descriptive names.
- Primitive names describe category and value.
- Semantic names describe purpose.
- Component names describe component, property, and state.
- Avoid ambiguous abbreviations and duplicated names.

## 17.2 Platform Output Naming

- Platform-specific naming conventions are applied during token transformation.
- CSS Custom Properties use kebab-case.
- Other platforms may use their native naming conventions.
- Platform transformations must preserve the original token identity and semantic meaning.

Example:

| Source JSON | CSS Custom Property |
|---|---|
| `textPrimary` | `--text-primary` |
| `backgroundDefault` | `--background-default` |
| `borderStrong` | `--border-strong` |

# 18. TOKEN IMPLEMENTATION RULES

- JSON DTCG is the machine-readable source of token values.
- Markdown documents explain token usage.
- CSS Custom Properties are generated from JSON.
- Semantic tokens map themes.
- Component tokens are created only when necessary.
- Avoid hardcoding when an approved token exists.
- References must resolve.
- Circular dependencies are prohibited.

# 19. TOKEN LIFECYCLE

| Status | Meaning |
|---|---|
| Experimental | Under exploration |
| Draft | Proposed, not ready |
| Active | Implemented and ready for use |
| Deprecated | No longer recommended |

Token lifecycle is separate from document governance status.

# 20. VALIDATION CHECKLIST

- [ ] JSON structure is valid.
- [ ] DTCG compatibility is checked.
- [ ] Token types are correct.
- [ ] References resolve.
- [ ] No circular dependencies exist.
- [ ] Naming convention is consistent.
- [ ] Theme mappings are valid.
- [ ] Palette combinations are tested.
- [ ] Contrast requirements are checked.
- [ ] Focus indicators are validated.
- [ ] Responsive combinations are tested.
- [ ] Documentation is synchronized.
- [ ] Deprecated tokens have migration guidance where possible.

# 21. PENDING SPECIFICATIONS

The following values or implementation details have not been finalized:

| Item | Status |
|---|---|
| Shadow blur, spread, opacity, color | Pending Specification |
| Exact easing curves | Pending Specification |
| Interactive target dimensions | Requires detailed specification |
| Complete component token mappings | Pending Specification |
| JSON DTCG implementation | Partially Implemented |
| CSS variable generation | Pending Implementation |
| Full color contrast matrix | Pending Validation |
| Token combination testing | Pending Validation |

# 22. CURRENT TOKEN STATUS

**Document Version:** 0.1.0

**Document Status:** Draft.

**Decision Status:** Conceptually agreed upon.

**Implementation Status:** Partially implemented. Primitive Color and Semantic Color tokens are available in JSON. Other token categories and complete token mappings remain pending.

**Validation Status:** Partial technical validation completed. Full DTCG compatibility, complete contrast validation, and broader token combination testing remain pending.

The values in this document are approved conceptual defaults where marked accordingly. Pending specifications must not be treated as finalized tokens.

**Source of Truth:** JSON DTCG after implementation and publication.
