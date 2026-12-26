# Color Foundation
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Design Foundation |
| Version | 0.1.0 |
| Status | Active MVP Foundation (Tokenized & Automated Contrast Validated) |
| Last Updated | 2026-12-26 |
| Related Documents | [MASTER-SPECIFICATION.md](../../docs/MASTER-SPECIFICATION.md), [DECISION-REGISTER.md](../../docs/DECISION-REGISTER.md), [TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md), [TOKEN-ARCHITECTURE-SPECIFICATION.md](../../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) |

---

## 1. Purpose

The Color Foundation defines a reusable, adaptive color system for all supported design profiles and mediums. It establishes color selection principles, brand palette architecture, neutral profiles, semantic color roles, theme composition behavior, and WCAG 2.2 AA accessibility rules.

---

## 2. Core Principles

- Context-Based Color Selection.
- Balanced Color Usage.
- Consistent Semantic Meaning.
- Theme Independence (status colors never depend on brand palette selection).
- Accessibility Before Decoration.
- Adaptability Across Design Profiles and Mediums.

Color consistency does not require every project to use the same palette.

---

## 3. Color System Architecture (`116` Primitive + `70` Semantic Tokens)

The implemented color layer in [tokens/primitives/color.json](../../tokens/primitives/color.json) and [tokens/semantic/color.json](../../tokens/semantic/color.json) consists of:

1. **Brand Color Palettes** (`60` primitive tokens).
2. **Neutral Color Profiles** (`36` primitive tokens — 12 steps × 3 profiles).
3. **Status Color Families** (`20` primitive tokens — 5 scales × 4 families).
4. **Semantic Color Roles** (`70` semantic tokens across `text`, `surface`, `border`, `focus`, `action`, `success`, `error`, `warning`, `info`).
5. **Composable Theme Modes** (`light` and `dark` across `120` theme combinations).
6. **Automated Contrast Validation** (`scripts/audit_theme_accessibility.py --strict`).

---

## 4. Brand Color Palettes (`20` Palettes across `6` Categories)

Palettes are selected based on brand identity, target audience, project context, objectives, visual character, and accessibility — never industry alone. Each palette defines three `camelCase` roles (`primary`, `secondary`, `accent`) in `primitive.color.brandPalettes.<category>.<palette>.<role>`:

- `technologyCorporate` (`3`): `corporateBlue`, `cyberTech`, `modernSaas`
- `natureSustainability` (`3`): `forestGreen`, `freshOrganic`, `earthyNatural`
- `luxuryPremium` (`3`): `classicLuxury`, `modernLuxury`, `softLuxury`
- `foodBeverage` (`4`): `coffeeWarm`, `freshNatural`, `modernPlayful`, `artisanRustic`
- `creativeDigital` (`3`): `digitalViolet`, `vibrantCreative`, `modernGradient`
- `minimalEditorial` (`4`): `pureMinimal`, `editorialClassic`, `warmMinimal`, `monochrome`

Brand palette configurations in [tokens/themes/configurations/brand-palettes.json](../../tokens/themes/configurations/brand-palettes.json) select primitive brand colors only and do not directly override arbitrary semantic paths. For exact sRGB and HEX values, see [tokens/primitives/color.json](../../tokens/primitives/color.json) and [docs/TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md) §3.1.

---

## 5. Neutral Color System (`3` Profiles × `12` Steps = `36` Tokens)

Three neutral profiles are implemented in [tokens/primitives/color.json](../../tokens/primitives/color.json) and configured in [tokens/themes/configurations/neutral-profiles.json](../../tokens/themes/configurations/neutral-profiles.json):

- `pureNeutral`
- `coolNeutral`
- `warmNeutral`

Each profile provides **12 steps** (`neutral950`, `neutral900`, `neutral800`, `neutral700`, `neutral600`, `neutral500`, `neutral400`, `neutral300`, `neutral200`, `neutral100`, `neutral50`, `white`). Steps `neutral400`, `neutral600`, and `neutral800` were added beyond the initial 9-step draft to ensure WCAG 2.2 AA contrast across Light and Dark surfaces, borders, and tertiary/placeholder text. See [docs/TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md) §3.2 for exact HEX values.

---

## 6. Status Color Families & Primitive-to-Semantic Mapping

Status colors communicate system meaning independently of brand palette selection across four families (`green` → `success`, `red` → `error`, `amber` → `warning`, `blue` → `info`).

Each family provides **five `camelCase` primitive scales** (`scale50`, `scale200`, `scale400`, `scale600`, `scale800`):

| Family | `scale50` | `scale200` | `scale400` | `scale600` | `scale800` |
|---|---|---|---|---|---|
| `primitive.color.green` (`success`) | `#F0FDF4` | `#BBF7D0` | `#4B9467` | `#15803D` | `#166534` |
| `primitive.color.red` (`error`) | `#FEF2F2` | `#FECACA` | `#C56666` | `#DC2626` | `#991B1B` |
| `primitive.color.amber` (`warning`) | `#FFFBEB` | `#FDE68A` | `#B67938` | `#D97706` | `#92400E` |
| `primitive.color.blue` (`info`) | `#EFF6FF` | `#BFDBFE` | `#6180D0` | `#2563EB` | `#1E40AF` |

Semantic status role mappings:

- `default` → `scale600` *(in dark mode, `semantic.color.info.default` overrides to `primitive.color.blue.scale400` for dark-surface contrast)*
- `background` → `scale50`
- `foreground` → `scale800` *(readable text paired with `*.background`)*
- `border` → `scale400` *(calibrated for ≥3:1 non-text contrast)*

Status colors must not be used purely for decoration, and essential status must never rely on color alone.

---

## 7. Semantic Text, Surface, Border, Focus & Action Roles (`70` Tokens)

All semantic color paths use `camelCase` in [tokens/semantic/color.json](../../tokens/semantic/color.json):

- **`semantic.color.text` (`6` tokens):** `primary`, `secondary`, `tertiary`, `inverse`, `disabled`, `error`.
  - **`semantic.color.text.error`:** Mode-aware error text displayed directly on neutral surfaces (`surface.canvas`, `surface.default`, `surface.subtle`, `surface.muted`), mapped to `{primitive.color.red.scale800}` in Light mode and `{primitive.color.red.scale200}` in Dark mode (`480/480` contrast pairs PASS at ≥4.5:1).
  - **Role Separation:** `semantic.color.error.foreground` remains dedicated exclusively to error text rendered on `semantic.color.error.background`.
  - Legacy conceptual `text-link` is not implemented in v1 JSON.
- **`semantic.color.surface` (`5` tokens):** `canvas`, `default`, `subtle`, `muted`, `inverse` (with dark `surface.muted` mapped to `neutral800`).
- **`semantic.color.border` (`4` tokens):** `default`, `subtle`, `strong`, `disabled`.
  - Legacy conceptual `border-focus` and `border-error` were replaced by dedicated `semantic.color.focus.*` and `semantic.color.error.border` roles.
- **`semantic.color.focus` (`2` tokens):** `ring` (`blue.scale600` Light / `blue.scale400` Dark) and `offset` (`white` Light / `neutral950` Dark).
- **`semantic.color.action` (`37` tokens):** `primary` (`10`), `secondary` (`10`), `tertiary` (`7`), `destructive` (`10`), composed with mode mappings and active brand palette binding in [scripts/build_theme.py](../../scripts/build_theme.py).
- **Status groups (`16` tokens):** `success`, `error`, `warning`, `info` (`4` roles each).

For complete Light and Dark mode token mappings, see [docs/TOKEN-REFERENCE.md](../../docs/TOKEN-REFERENCE.md) §6 and `tokens/themes/modes/{light,dark}.json`.

---

## 8. Color Usage Rules

Hierarchy: `Neutral → Primary → Secondary → Accent → Semantic`.

- The 60–30–10 rule is a flexible heuristic, not a mandatory formula.
- Maintain WCAG 2.2 AA contrast in both Light and Dark modes.
- Use accent colors selectively and keep semantic meanings consistent.
- Never communicate essential state or status through color alone.

---

## 9. Theme Management (`120` Combinations)

- **Implemented static modes (`2`):** `light` ([tokens/themes/modes/light.json](../../tokens/themes/modes/light.json)) and `dark` ([tokens/themes/modes/dark.json](../../tokens/themes/modes/dark.json)).
- **Composable dimensions:** `2` modes × `20` brand palettes × `3` neutral profiles = **`120` theme combinations**, registered in [tokens/themes/themes.json](../../tokens/themes/themes.json) (`theme.registry.default`: `light` / `technologyCorporate.corporateBlue` / `pureNeutral`).
- **Consumer runtime `System` mode:** Detecting OS `prefers-color-scheme` and switching between generated `light` and `dark` JSON theme outputs is the responsibility of consuming applications.
- Dark mode is explicitly designed per surface and contrast requirement, never derived by naive inversion.

---

## 10. Accessibility & Validation Status

WCAG 2.2 Level AA baseline:
- Normal text: minimum **`4.5:1`**.
- Large text: minimum **`3:1`**.
- Meaningful UI components, boundaries, status indicators, and focus indicators: minimum **`3:1`**.

| Validation Area | Status | Evidence |
|---|---|---|
| Primitive Color tokens (`116`) | **Implemented & Automated Validated** | `scripts/validate_primitives.py` |
| Semantic Color tokens (`70`) & Light/Dark mappings | **Implemented & Automated Validated** | `scripts/build_theme.py --all` (`120/120` PASS) |
| 120-Theme WCAG 2.2 AA Contrast Audit | **Automated Validated (PASS)** | `scripts/audit_theme_accessibility.py --strict`: `120/120` themes PASS, `14,880` total pairs, `10,920/10,920` required pairs PASS, `0` FAIL |
| `semantic.color.text.error` on neutral surfaces | **Automated Validated (PASS)** | `480/480` pairs PASS at ≥4.5:1 across all 120 themes |
| Non-color alternatives, browser rendering, assistive-tech checks | **Consumer UI Responsibility (Manual Pending)** | Must be verified in consuming applications |

---

## 11. Document Status

- **Document Version:** 0.1.0
- **Status:** Active MVP Foundation (Tokenized & Automated Contrast Validated)
- **Authoritative Token Sources:** [tokens/primitives/color.json](../../tokens/primitives/color.json), [tokens/semantic/color.json](../../tokens/semantic/color.json), [tokens/themes/themes.json](../../tokens/themes/themes.json)
- **Operational Guide:** [docs/USAGE-AND-THEME-GUIDE.md](../../docs/USAGE-AND-THEME-GUIDE.md)
