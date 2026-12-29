# Ecosystem Integration Recipes
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Verified Consumer Integration Recipes |
| Package | `@fawwazcode-git/personal-design-system` |
| Scope | Vite 8, TypeScript, Tailwind CSS v4, Vanilla JavaScript |
| Verified Toolchain | Vite `8.4.6`, TypeScript `7.1.2`, Tailwind CSS `4.3.5`, `@tailwindcss/vite` `4.3.5`, Node.js `v24.24.0`, npm `11.21.3`, Chrome `158.0.8127.88` |
| Related Documents | [README.md](../README.md), [USAGE-AND-THEME-GUIDE.md](USAGE-AND-THEME-GUIDE.md), [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md), [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) |

---

## Scope & Prerequisites

This guide provides empirically tested integration recipes for consuming `@fawwazcode-git/personal-design-system` from npm in four environments: **Vite 8**, **TypeScript**, **Tailwind CSS v4**, and **Vanilla JavaScript**.

- **No Python required for npm consumers.** Install `@fawwazcode-git/personal-design-system` via npm.
- **Pure design tokens only.** Recipes demonstrate CSS Custom Properties (`--pds-semantic-*`, `--pds-component-*`) and DTCG JSON imports (`/tokens`, `/css/manifest.json`); UI framework components (such as React, Next.js, or Vue) are outside the scope of this package.
- **Reference docs (not duplicated here):**
  - Complete export table & consumer troubleshooting: [USAGE-AND-THEME-GUIDE.md §5.6](USAGE-AND-THEME-GUIDE.md#56-npm-package-installation--exports-fawwazcode-gitpersonal-design-system) and [§12.1](USAGE-AND-THEME-GUIDE.md#121-consumer-troubleshooting-npm-package)
  - All `20` valid `data-pds-brand` IDs, `2` modes, and `3` neutral profiles: [USAGE-AND-THEME-GUIDE.md §7](USAGE-AND-THEME-GUIDE.md#7-theme-configuration)
  - Complete catalog of all `254` public CSS variables: [CSS-VARIABLE-REFERENCE.md](CSS-VARIABLE-REFERENCE.md)

---

## 1. Vite 8

Verified with **Vite `8.4.6`** (`vite build` + Chrome `158.0.8127.88` computed styles).

### 1.1 Install

```bash
npm install @fawwazcode-git/personal-design-system
npm install -D vite@^8
```

### 1.2 Choosing the Right CSS Entry Point

| CSS Import | Use When | Notes |
|---|---|---|
| `@fawwazcode-git/personal-design-system/css` | Your app uses **only** the default theme (`light` / `corporateBlue` / `pureNeutral`) | Bundles `layers.css`, `base.css`, and `components/index.css`. Setting `data-pds-mode="dark"`, `data-pds-brand`, or `data-pds-neutral` silently falls back to default. |
| `@fawwazcode-git/personal-design-system/css/all` | Your app switches modes, brands, or neutral profiles dynamically across all `120` combinations | Vite inlines all internal relative `@import` rules into a single production CSS bundle. |
| Selective subpaths (`layers.css`, `base.css`, specific `modes/*.css`, `brands/*.css`, `components/*.css`) | You want the smallest CSS bundle for a known subset of themes and components | **Always import `layers.css` first** so cascade layer priority (`pds.primitives`, `pds.base`, `pds.mode`, `pds.brand`, `pds.components`) remains deterministic. |

### 1.3 Minimal Working Vite 8 Project

`package.json`:

```json
{
  "name": "pds-vite-example",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build"
  }
}
```

`index.html`:

```html
<!doctype html>
<html lang="en" data-pds-mode="dark" data-pds-brand="digitalViolet" data-pds-neutral="coolNeutral">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Personal Design System + Vite 8</title>
  </head>
  <body>
    <button id="btn" class="pds-btn">Primary Action</button>
    <pre id="out"></pre>
    <script type="module" src="/src/main.js"></script>
  </body>
</html>
```

`src/styles.css` (Option A — all `120` themes):

```css
@import "@fawwazcode-git/personal-design-system/css/all";

body {
  background: var(--pds-semantic-color-surface-canvas);
  color: var(--pds-semantic-color-text-primary);
}

.pds-btn {
  background: var(--pds-component-button-variant-primary-default-background);
  color: var(--pds-component-button-variant-primary-default-text);
  border-radius: var(--pds-component-button-base-radius);
}
```

`src/styles.css` (Option B — selective bundle for `dark` / `coolNeutral` + `digitalViolet` + `button` only):

```css
@import "@fawwazcode-git/personal-design-system/css/layers.css";
@import "@fawwazcode-git/personal-design-system/css/base.css";
@import "@fawwazcode-git/personal-design-system/css/modes/dark-coolNeutral.css";
@import "@fawwazcode-git/personal-design-system/css/brands/digitalViolet.css";
@import "@fawwazcode-git/personal-design-system/css/components/button.css";

body {
  background: var(--pds-semantic-color-surface-canvas);
  color: var(--pds-semantic-color-text-primary);
}

.pds-btn {
  background: var(--pds-component-button-variant-primary-default-background);
  color: var(--pds-component-button-variant-primary-default-text);
  border-radius: var(--pds-component-button-base-radius);
}
```

`src/main.js` (importing CSS, `/tokens`, and `/css/manifest.json`):

```js
import "./styles.css";
import tokens from "@fawwazcode-git/personal-design-system/tokens";
import manifest from "@fawwazcode-git/personal-design-system/css/manifest.json";

const out = document.getElementById("out");
out.textContent = JSON.stringify(
  {
    tokenRadiusAlias: tokens.component.button.base.radius.$value, // "{semantic.dimension.radius.medium}"
    themeCount: manifest.themeCount,                               // 120
    brandCount: manifest.files.brands.length,                      // 20
  },
  null,
  2
);
```

Build and verify:

```bash
npm run build
```

Both Option A (`/css/all`) and Option B (selective imports) resolve identically in the browser for `dark` / `digitalViolet` / `coolNeutral`: `body` background `#0B1120` (`rgb(11, 17, 32)`), `body` text `#F8FAFC` (`rgb(248, 250, 252)`), primary button background `#312E81` (`rgb(49, 46, 129)`), button text `#FFFFFF` (`rgb(255, 255, 255)`), and border radius `8px`.

---

## 2. TypeScript

Verified with **TypeScript `7.1.2`** under `strict: true`, `noUncheckedSideEffectImports: true`, `isolatedModules: true`, and `verbatimModuleSyntax: true`. Compatibility is verified only on this tested toolchain and configuration; do not assume identical diagnostics on untested TypeScript major versions.

### 2.1 Role of `types/css-side-effect.d.mts` & `resolveJsonModule`

- **Extensionless CSS exports (`./css`, `./css/all`, `./css/components`):** `package.json` maps these three subpaths with a conditional `"types"` entry pointing to `./types/css-side-effect.d.mts` (`export {};`). This satisfies `noUncheckedSideEffectImports: true` in both `NodeNext` and `Bundler` modes while explicitly rejecting invalid default or named JS imports from stylesheets.
- **`.css`-suffixed subpaths (`./css/layers.css`, `./css/base.css`, `./css/modes/*.css`, `./css/brands/*.css`, `./css/components/*.css`):** These end in `.css` and rely on your bundler's ambient CSS module declarations (for example `"types": ["vite/client"]` in Vite projects) when imported from TypeScript.
- **JSON exports (`./tokens`, `./css/manifest.json`):** Enable `"resolveJsonModule": true` so TypeScript infers concrete types directly from the JSON files without requiring generated `.d.ts` wrappers.

### 2.2 `NodeNext` (ESM — `"type": "module"`)

`tsconfig.json`:

```json
{
  "compilerOptions": {
    "module": "nodenext",
    "moduleResolution": "nodenext",
    "target": "es2022",
    "strict": true,
    "resolveJsonModule": true,
    "noUncheckedSideEffectImports": true,
    "isolatedModules": true,
    "verbatimModuleSyntax": true
  },
  "include": ["src"]
}
```

`src/index.ts`:

```ts
import "@fawwazcode-git/personal-design-system/css";
import "@fawwazcode-git/personal-design-system/css/all";
import "@fawwazcode-git/personal-design-system/css/components";
import tokens from "@fawwazcode-git/personal-design-system/tokens" with { type: "json" };
import manifest from "@fawwazcode-git/personal-design-system/css/manifest.json" with { type: "json" };

export const radiusAlias: string = tokens.component.button.base.radius.$value;
export const themeCount: number = manifest.themeCount;
export const brandIds: string[] = manifest.files.brands.map((b) => b.id);
```

### 2.3 `NodeNext` (CommonJS — `.cts` or CommonJS package)

Using the same `NodeNext` `tsconfig.json` above in a `.cts` file:

`src/index.cts`:

```ts
import "@fawwazcode-git/personal-design-system/css";
import "@fawwazcode-git/personal-design-system/css/all";
import "@fawwazcode-git/personal-design-system/css/components";
import tokens = require("@fawwazcode-git/personal-design-system/tokens");
import manifest = require("@fawwazcode-git/personal-design-system/css/manifest.json");

const info: { radius: string; themes: number } = {
  radius: tokens.component.button.base.radius.$value,
  themes: manifest.themeCount,
};

export = info;
```

### 2.4 `Bundler` (Vite / Bundler Projects)

`tsconfig.json` (include `"types": ["vite/client"]` if importing `.css`-suffixed subpaths from `.ts`; omit `"vite/client"` if importing only extensionless CSS subpaths and JSON):

```json
{
  "compilerOptions": {
    "module": "esnext",
    "moduleResolution": "bundler",
    "target": "es2022",
    "strict": true,
    "resolveJsonModule": true,
    "noUncheckedSideEffectImports": true,
    "isolatedModules": true,
    "verbatimModuleSyntax": true,
    "types": ["vite/client"]
  },
  "include": ["src"]
}
```

`src/index.ts`:

```ts
import "@fawwazcode-git/personal-design-system/css/all";
import "@fawwazcode-git/personal-design-system/css/layers.css";
import "@fawwazcode-git/personal-design-system/css/base.css";
import "@fawwazcode-git/personal-design-system/css/modes/dark-coolNeutral.css";
import "@fawwazcode-git/personal-design-system/css/brands/digitalViolet.css";
import "@fawwazcode-git/personal-design-system/css/components/button.css";
import tokens from "@fawwazcode-git/personal-design-system/tokens";
import manifest from "@fawwazcode-git/personal-design-system/css/manifest.json";

export const primaryTextAlias: string = tokens.semantic.color.text.primary.$value;
export const prefix: string = manifest.prefix;
```

### 2.5 Valid vs. Invalid Import Patterns

| Pattern | Result | Observed Diagnostic (TypeScript `7.1.2`) |
|---|---|---|
| `import "@fawwazcode-git/personal-design-system/css";` (and `/css/all`, `/css/components`) | **Valid** | Pass across `NodeNext` ESM, `NodeNext` CJS (`.cts`), and `Bundler` (with or without `vite/client`) |
| `import "@fawwazcode-git/personal-design-system/css/base.css";` (and other `.css` subpaths) | **Valid** (with `vite/client`) | Pass in `Bundler` with `"types": ["vite/client"]` |
| `import tokens from ".../tokens" with { type: "json" };` (`NodeNext` ESM) | **Valid** | Concrete inferred DTCG JSON types (`resolveJsonModule: true`) |
| `import css from "@fawwazcode-git/personal-design-system/css";` | **Invalid** | `TS1192` in `NodeNext` ESM and `Bundler` (`TS1286` in `.cts` with `verbatimModuleSyntax: true`) |
| `import { foo } from "@fawwazcode-git/personal-design-system/css/all";` | **Invalid** | `TS2305` (module has no exported member `foo`) across all modes |
| `import "@fawwazcode-git/personal-design-system";` (bare package root) | **Invalid** | `TS2882` (no `"."` export is defined by the package) |

> **CJS `esModuleInterop` note:** In `.cts` files compiled under `NodeNext` *without* `verbatimModuleSyntax: true`, TypeScript's default `esModuleInterop` can allow a default import of an `.d.mts` module to synthesize a namespace object. Keep `verbatimModuleSyntax: true` enabled in CJS TypeScript projects so invalid default imports from CSS subpaths are rejected at compile time.

---

## 3. Tailwind CSS v4

Verified with **Tailwind CSS `4.3.5`**, **`@tailwindcss/vite` `4.3.5`**, and **Vite `8.4.6`** (both import orders built and verified in Chrome `158.0.8127.88`).

### 3.1 Install & Configure Vite

```bash
npm install @fawwazcode-git/personal-design-system
npm install -D vite@^8 tailwindcss@^4 @tailwindcss/vite@^4
```

`vite.config.js`:

```js
import { defineConfig } from "vite";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  plugins: [tailwindcss()],
});
```

### 3.2 Cascade Layers & Supported Import Orders

Personal Design System declares five CSS cascade layers for custom property resolution only (it never styles HTML elements directly):

```css
@layer pds.primitives, pds.base, pds.mode, pds.brand, pds.components;
```

Tailwind CSS v4 organizes its generated styles in:

```css
@layer theme, base, components, utilities;
```

Because PDS layers emit only `--pds-*` custom properties (and `color-scheme`) while Tailwind layers emit utility/base/component rules, **both** CSS import orders are supported and produce identical computed styles:

**Order A — Tailwind first, PDS second:**

```css
@import "tailwindcss";
@import "@fawwazcode-git/personal-design-system/css/all";
```

**Order B — PDS first, Tailwind second:**

```css
@import "@fawwazcode-git/personal-design-system/css/all";
@import "tailwindcss";
```

### 3.3 Consumer Overrides: Use `@layer components`, Avoid Unlayered Rules

When building reusable component classes that consume PDS variables alongside Tailwind utilities, place them inside `@layer components`:

```css
@import "tailwindcss";
@import "@fawwazcode-git/personal-design-system/css/all";

@layer components {
  .pds-btn {
    background: var(--pds-component-button-variant-primary-default-background);
    color: var(--pds-component-button-variant-primary-default-text);
    border-radius: var(--pds-component-button-base-radius);
    padding: var(--pds-component-button-base-padding-vertical)
      var(--pds-component-button-base-padding-horizontal);
  }
}
```

Example markup (`index.html`):

```html
<html lang="en" data-pds-mode="dark" data-pds-brand="forestGreen" data-pds-neutral="warmNeutral">
  <body class="bg-[var(--pds-semantic-color-surface-canvas)] text-[var(--pds-semantic-color-text-primary)]">
    <!-- Uses PDS 8px radius from @layer components -->
    <button class="pds-btn">Default Radius</button>

    <!-- Tailwind's @layer utilities (`rounded-full`) cleanly overrides @layer components -->
    <button class="pds-btn rounded-full">Pill Override</button>
  </body>
</html>
```

**Why unlayered CSS breaks Tailwind utility overrides:** Under the CSS Cascade Layers specification, **unlayered author CSS always has higher priority than any `@layer` rule**, including Tailwind's `@layer utilities`. If `.pds-btn { border-radius: var(--pds-component-button-base-radius); }` is written *outside* `@layer components`, adding `rounded-full` in HTML will be silently beaten by the unlayered rule (computed `border-radius` stays `8px` instead of pill radius). Keeping consumer component classes in `@layer components` ensures Tailwind utilities can override them predictably in both Import Order A and Import Order B.

---

## 4. Vanilla JavaScript (Zero-Bundler)

Verified over a local static HTTP server against the installed npm package in **Chrome `158.0.8127.88`**.

### 4.1 Theme Switching Rules

- Supported HTML attributes (all **case-sensitive `camelCase`**, co-located on the same theme root element such as `document.documentElement` / `<html>`):
  - `data-pds-mode` (`root.dataset.pdsMode`): `light` | `dark`
  - `data-pds-brand` (`root.dataset.pdsBrand`): any of the `20` registered brand palette IDs (see [USAGE-AND-THEME-GUIDE.md §7.2](USAGE-AND-THEME-GUIDE.md#72-brand-palettes-20-across-6-categories) or `build/css/manifest.json`)
  - `data-pds-neutral` (`root.dataset.pdsNeutral`): `pureNeutral` | `coolNeutral` | `warmNeutral`
- Removing an attribute (`delete root.dataset.pdsMode`) safely falls back to the registry default (`light` / `corporateBlue` / `pureNeutral`).
- **No-bundler stylesheet loading:** Prefer selective `<link rel="stylesheet">` tags (always `layers.css` first) rather than `all-themes.css` (which chains `35` relative `@import` files in plain browsers without a bundler).

### 4.2 Minimal Working Example

Install the package (`npm install @fawwazcode-git/personal-design-system`) and serve `index.html` over any static HTTP server (for example `python3 -m http.server`):

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Personal Design System — Vanilla JS Theme Switcher</title>

    <!-- Always load layers.css first for selective zero-bundler imports -->
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/layers.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/base.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/modes/light-pureNeutral.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/modes/dark-coolNeutral.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/modes/dark-warmNeutral.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/brands/corporateBlue.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/brands/digitalViolet.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/brands/forestGreen.css" />
    <link rel="stylesheet" href="./node_modules/@fawwazcode-git/personal-design-system/build/css/components/button.css" />

    <style>
      body {
        margin: 0;
        padding: var(--pds-semantic-dimension-spacing-layout-page-gutter);
        background: var(--pds-semantic-color-surface-canvas);
        color: var(--pds-semantic-color-text-primary);
        font-family: var(--pds-semantic-typography-font-family-body);
      }

      .pds-btn {
        background: var(--pds-component-button-variant-primary-default-background);
        color: var(--pds-component-button-variant-primary-default-text);
        border: var(--pds-component-button-variant-primary-border-width) solid
          var(--pds-component-button-variant-primary-default-border);
        border-radius: var(--pds-component-button-base-radius);
        padding: var(--pds-component-button-base-padding-vertical)
          var(--pds-component-button-base-padding-horizontal);
      }
    </style>
  </head>
  <body>
    <label>
      Mode
      <select id="mode-select">
        <option value="light">light</option>
        <option value="dark">dark</option>
      </select>
    </label>

    <label>
      Brand
      <select id="brand-select">
        <option value="corporateBlue">corporateBlue</option>
        <option value="digitalViolet">digitalViolet</option>
        <option value="forestGreen">forestGreen</option>
      </select>
    </label>

    <label>
      Neutral
      <select id="neutral-select">
        <option value="pureNeutral">pureNeutral</option>
        <option value="coolNeutral">coolNeutral</option>
        <option value="warmNeutral">warmNeutral</option>
      </select>
    </label>

    <button id="demo-btn" type="button" class="pds-btn">Primary Action</button>

    <script type="module">
      const root = document.documentElement;
      const modeSelect = document.getElementById("mode-select");
      const brandSelect = document.getElementById("brand-select");
      const neutralSelect = document.getElementById("neutral-select");

      function applyTheme({ mode, brand, neutral }) {
        if (mode) root.dataset.pdsMode = mode;
        else delete root.dataset.pdsMode;

        if (brand) root.dataset.pdsBrand = brand;
        else delete root.dataset.pdsBrand;

        if (neutral) root.dataset.pdsNeutral = neutral;
        else delete root.dataset.pdsNeutral;
      }

      function syncFromControls() {
        applyTheme({
          mode: modeSelect.value,
          brand: brandSelect.value,
          neutral: neutralSelect.value,
        });
      }

      modeSelect.addEventListener("change", syncFromControls);
      brandSelect.addEventListener("change", syncFromControls);
      neutralSelect.addEventListener("change", syncFromControls);
    </script>
  </body>
</html>
```

> **Note on matching CSS files:** In selective loading, ensure the corresponding `modes/<mode>-<neutral>.css` and `brands/<brand>.css` files are linked for every combination exposed in your UI controls; otherwise unselected combinations fall back to `base.css` defaults (`light` / `corporateBlue` / `pureNeutral`). To expose all `120` combinations dynamically, link all `6` mode stylesheets and `20` brand stylesheets (or bundle `@fawwazcode-git/personal-design-system/css/all` with Vite).
