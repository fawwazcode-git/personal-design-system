# PDS v0.3.0 — Package Exports, Cascade Layers & Theme Catalog

Compact reference for the `personal-design-system` skill. Verify locally in an installed consumer project via `node_modules/@fawwazcode-git/personal-design-system/build/css/manifest.json`.

---

## 1. Supported npm Package Exports (`12` Subpaths)

Importing the bare package name (`@fawwazcode-git/personal-design-system`) or unexported internal paths throws `ERR_PACKAGE_PATH_NOT_EXPORTED`.

| Export Subpath | Target | Purpose |
|---|---|---|
| `@fawwazcode-git/personal-design-system/css` | `./build/css/index.css` | Default theme (`light`/`corporateBlue`/`pureNeutral`) + all `5` components *(silent fallback if non-default `data-pds-*` attributes are set)* |
| `@fawwazcode-git/personal-design-system/css/all` | `./build/css/all-themes.css` | All `120` themes + all `5` components *(recommended with CSS bundlers)* |
| `@fawwazcode-git/personal-design-system/css/layers.css` | `./build/css/layers.css` | **Mandatory first import** for selective loading |
| `@fawwazcode-git/personal-design-system/css/base.css` | `./build/css/base.css` | Default `118` semantic variables + `color-scheme: light` |
| `@fawwazcode-git/personal-design-system/css/modes/*.css` | `./build/css/modes/*.css` | `6` mode × neutral files (`{light,dark}-{pureNeutral,coolNeutral,warmNeutral}.css`) |
| `@fawwazcode-git/personal-design-system/css/brands/*.css` | `./build/css/brands/*.css` | `20` brand palette files (`<brandId>.css`, including 3-way WCAG contrast rules) |
| `@fawwazcode-git/personal-design-system/css/components` | `./build/css/components/index.css` | All `5` component alias sheets |
| `@fawwazcode-git/personal-design-system/css/components/*.css` | `./build/css/components/*.css` | Individual sheets: `button`, `checkbox`, `input`, `select`, `textarea` |
| `@fawwazcode-git/personal-design-system/css/primitives.css` | `./build/css/primitives.css` | `160` opt-in internal `--pds-internal-primitive-*` vars *(do not use in UI)* |
| `@fawwazcode-git/personal-design-system/css/manifest.json` | `./build/css/manifest.json` | Machine-readable schema, layer order, attributes, default theme, and file index |
| `@fawwazcode-git/personal-design-system/tokens` | `./build/tokens/tokens.json` | Consolidated DTCG JSON (`414` tokens, **`254` raw `{...}` aliases preserved**; not resolved HEX/px for inline styles) |
| `@fawwazcode-git/personal-design-system/package.json` | `./package.json` | Package metadata |

### TypeScript Notes (`v0.3.0`)

- Extensionless CSS subpaths (`./css`, `./css/all`, `./css/components`) include `types/css-side-effect.d.mts` (`export {};`) for side-effect imports under `noUncheckedSideEffectImports: true` (default/named JS imports from CSS are intentionally rejected).
- `.css`-suffixed subpaths require bundler ambient types (e.g., `"types": ["vite/client"]`).
- JSON exports (`./tokens`, `./css/manifest.json`) infer types with `"resolveJsonModule": true` (ESM in Node.js requires `with { type: "json" }`).

---

## 2. Cascade Layer Order & Selective Import Rule

```css
@layer pds.primitives, pds.base, pds.mode, pds.brand, pds.components;
```

Always load `layers.css` **first** when using selective imports:

```css
@import "@fawwazcode-git/personal-design-system/css/layers.css";
@import "@fawwazcode-git/personal-design-system/css/base.css";
@import "@fawwazcode-git/personal-design-system/css/modes/dark-coolNeutral.css";
@import "@fawwazcode-git/personal-design-system/css/brands/digitalViolet.css";
@import "@fawwazcode-git/personal-design-system/css/components/button.css";
```

In plain HTML without a bundler, avoid `all-themes.css` (chains `35` relative `@import` files); use selective `<link rel="stylesheet">` tags starting with `layers.css` and `base.css`.

---

## 3. Theme Matrix (`120` Combinations = `2 × 20 × 3`)

Co-locate all active attributes on the **same theme root element** (`<html>`, `<body>`, or a nested container). Values are **case-sensitive `camelCase`**; omitted or mistyped attributes silently fall back to `light` / `corporateBlue` / `pureNeutral`.

- **`data-pds-mode` (`2`):** `light` *(default)*, `dark`
- **`data-pds-neutral` (`3`):** `pureNeutral` *(default)*, `coolNeutral`, `warmNeutral`
- **`data-pds-brand` (`20` across `6` categories):**

| Category | Valid `data-pds-brand` IDs (`camelCase`) |
|---|---|
| `technologyCorporate` | `corporateBlue` *(default)*, `cyberTech`, `modernSaas` |
| `natureSustainability` | `forestGreen`, `freshOrganic`, `earthyNatural` |
| `luxuryPremium` | `classicLuxury`, `modernLuxury`, `softLuxury` |
| `foodBeverage` | `coffeeWarm`, `freshNatural`, `modernPlayful`, `artisanRustic` |
| `creativeDigital` | `digitalViolet`, `vibrantCreative`, `modernGradient` |
| `minimalEditorial` | `pureMinimal`, `editorialClassic`, `warmMinimal`, `monochrome` |

### Programmatic Discovery via `manifest.json`

```js
import manifest from "@fawwazcode-git/personal-design-system/css/manifest.json" with { type: "json" };
const brandIds = manifest.files.brands.map((brand) => brand.id);
```
