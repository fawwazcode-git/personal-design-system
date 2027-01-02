# PDS v0.3.0 — Component Contracts, Semantic Composition & Tailwind v4

Compact reference for the `personal-design-system` skill.

---

## 1. Authoritative Public CSS Variable Discovery (`254` Variables)

- **External npm consumer (installed package):** Inspect `node_modules/@fawwazcode-git/personal-design-system/build/css/base.css` (`118` `--pds-semantic-*` vars) and `build/css/components/*.css` (`136` `--pds-component-*` vars). Do **not** assume `docs/CSS-VARIABLE-REFERENCE.md` exists inside `node_modules/` (`docs/` is excluded from the `44`-file npm tarball).
- **PDS repository / online GitHub reference:** `docs/CSS-VARIABLE-REFERENCE.md` alongside generated `build/css/`.
- **Prohibited:** Never consume `--pds-internal-primitive-*` (`primitives.css`) in UI styles.

---

## 2. Implemented Component Token Contracts (`5` Components, `136` Vars)

Only five component namespaces exist. Component tokens define sparse overrides (`default` holds baseline values; interaction/validation states override only changed properties).

| Component | Prefix | Vars | State Precedence (Highest → Lowest) | Contract Notes |
|---|---|---:|---|---|
| **Button v1** | `--pds-component-button-*` | 41 | `disabled > active > hover > default` | `base` + `variant-{primary,secondary,tertiary}`; `tertiary` is borderless (`border-width` only on `primary` & `secondary`). |
| **Checkbox v1** | `--pds-component-checkbox-*` | 20 | Within `unchecked` or `checked`: `disabled > error (border only) > hover > default` | Single binary control only (no `indeterminate`/sizes in v1). Always render `base-border-width` (`2px`) with `state-checked-*-border` for dark brand visibility. |
| **Input v1** | `--pds-component-input-*` | 24 | `disabled > error > success > hover > default` | `hover`/`error`/`success` override `border` only; `disabled` overrides `placeholder` too. |
| **Select v1** | `--pds-component-select-*` | 27 | `disabled > error > success > hover > default` | Trigger-focused; adds `base-indicator-gap` and `state-{default,disabled}-indicator`. |
| **Textarea v1** | `--pds-component-textarea-*` | 24 | `disabled > error > success > hover > default` | Uses `inset.comfortable` vertical padding and `line-height.body`. |

### Additive Focus Ring Contract (All 5 Components)

- Apply focus tokens (`focus-ring`, `focus-ring-width`, `focus-ring-offset`) **additively** on `:focus-visible` (e.g., `outline` + `outline-offset`) across `default`, `hover`, `error`, and `success` states.
- Suppress the focus ring **only** when `disabled`.
- Consumer code owns all runtime DOM structure, keyboard navigation, event handling, and ARIA semantics.

---

## 3. Composing Custom UI from `--pds-semantic-*`

Do **not** invent component namespaces (`--pds-component-card-*`, `--pds-component-modal-*`, `--pds-component-badge-*`, `--pds-component-alert-*`). Compose custom UI using verified semantic groups:

- **Page / Card / Panel / Modal:**
  - Backgrounds: `--pds-semantic-color-surface-{canvas,default,subtle,muted,inverse}`
  - Borders: `--pds-semantic-color-border-{default,subtle,strong,disabled}`, `--pds-semantic-dimension-border-width-{none,default}`
  - Radii & padding: `--pds-semantic-dimension-radius-{none,subtle,small,medium,large,extra-large,full}`, `--pds-semantic-dimension-inset-{compact,default,comfortable,spacious}`
  - Layout gaps: `--pds-semantic-dimension-spacing-{inline,block,section,layout}-*`
- **Text & Headings:**
  - Colors: `--pds-semantic-color-text-{primary,secondary,tertiary,inverse,disabled,error}`
  - Typography: `--pds-semantic-typography-{font-family,font-size,font-weight,line-height,letter-spacing}-*`
- **Status & Validation Feedback (Critical Contrast Rule):**
  - Error message on neutral surfaces (`canvas`, `default`, `subtle`, `muted`) → `--pds-semantic-color-text-error`.
  - Text inside a tinted status banner/badge → `--pds-semantic-color-{success,error,warning,info}-foreground` on `--pds-semantic-color-{success,error,warning,info}-background` with `--pds-semantic-color-{success,error,warning,info}-border`.
- **Non-existent names to avoid:** `--pds-semantic-color-text-link`, `--pds-semantic-color-border-error`, `--pds-semantic-color-border-focus` (focus colors live under `--pds-semantic-color-focus-{ring,offset}`).

---

## 4. Tailwind CSS v4 Integration

Verified with Tailwind CSS `4.3.5` + `@tailwindcss/vite` `4.3.5` + Vite `8.4.6`:

- **Import order:** Both `@import "tailwindcss";` before or after `@import "@fawwazcode-git/personal-design-system/css/all";` are valid because PDS layers emit only `--pds-*` custom properties and `color-scheme`.
- **Layer rule (critical):** Place reusable custom classes using PDS variables inside `@layer components`. Unlayered CSS overrides Tailwind's `@layer utilities` under CSS Cascade Layers.

```css
@import "tailwindcss";
@import "@fawwazcode-git/personal-design-system/css/all";

@layer components {
  .pds-card {
    background: var(--pds-semantic-color-surface-default);
    color: var(--pds-semantic-color-text-primary);
    border: var(--pds-semantic-dimension-border-width-default) solid
      var(--pds-semantic-color-border-subtle);
    border-radius: var(--pds-semantic-dimension-radius-large);
    padding: var(--pds-semantic-dimension-inset-spacious);
  }
}
```
