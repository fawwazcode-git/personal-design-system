# CHANGELOG
## Personal Design System

All notable changes to this project are documented in this file.

The format follows a simplified Keep a Changelog structure and Semantic Versioning (`MAJOR.MINOR.PATCH`). Commit hashes and dates below are verified against repository Git history.

---

## [Unreleased]

### Added
- **AI Agent Integration — M6 Documentation & Repository Rules ([AGENTS.md](AGENTS.md), [docs/DECISION-REGISTER.md](docs/DECISION-REGISTER.md)):** Recorded `DEC-101` defining dual-persona AI agent integration (Repository Maintainer vs. External Consumer / Vibe-Coding Agent), in-place maintenance of `docs/AI-AGENT-USAGE.md`, and repository-only M6–M8 skill distribution preserving the `v0.3.0` `44`-file npm tarball contract; added concise root [AGENTS.md](AGENTS.md) for agents operating inside the repository.
- **AI Agent Integration — M7 Google Antigravity Agent Skill ([.agents/skills.json](.agents/skills.json), [skills/personal-design-system/SKILL.md](skills/personal-design-system/SKILL.md)):** Added repository-only External Consumer / Vibe-Coding Agent skill (`personal-design-system`) with progressive-disclosure references (`theme-and-exports.md`, `component-contracts.md`, `discovery-and-installation.md`) and minimal workspace registration via `.agents/skills.json`, empirically verified in Google Antigravity CLI (`agy`) for automatic discovery and `/personal-design-system` slash-command loading.
- **AI Agent Integration — M8.1 PDS Compliance Validator ([scripts/validate_pds_compliance.py](scripts/validate_pds_compliance.py), [validation/compliance/test_validate_pds_compliance.py](validation/compliance/test_validate_pds_compliance.py), [docs/COMPLIANCE-VALIDATOR.md](docs/COMPLIANCE-VALIDATOR.md)):** Added a zero-dependency Python 3.10+ static compliance validator supporting Repository Mode and Consumer Project Mode across Rules A–F (unknown `--pds-*` vars, internal primitive leaks, conservative hardcoded colors, invalid theme IDs/attributes, CSS import & `layers.css` ordering, and component token contracts) with deterministic text/JSON output, exit codes (`0`/`1`/`2`), automated consumer fixture tests, and `validate:compliance` / `test:compliance` npm scripts (preserving the `44`-file npm tarball contract).
- **AI Agent Integration — M8.2 Empirical Validation & M6–M8 Closure ([docs/M8.2-EMPIRICAL-VALIDATION-REPORT.md](docs/M8.2-EMPIRICAL-VALIDATION-REPORT.md), [docs/DECISION-REGISTER.md](docs/DECISION-REGISTER.md)):** Completed empirical vibe-coding validation (**PASS**) in an isolated consumer SaaS dashboard consuming published `@fawwazcode-git/personal-design-system@0.3.0` (verified Antigravity `/personal-design-system` skill activation, `tsc --noEmit` `0` errors, Vite `8.4.6` build, M8.1 Consumer Mode compliance validator `0` findings in normal and `--strict` modes, and Chrome `158` functional/theme/responsive verification across `320`/`375`/`768`/`1440` CSS px), marking the overall repository-only **M6–M8 AI Agent Integration** initiative **COMPLETE** (`DEC-101` Implemented) while keeping the `44`-file `v0.3.0` npm tarball contract unchanged and explicitly preserving outstanding limitations (no full manual WCAG 2.2 AA certification, assistive technology testing outstanding, and negative-control empirical compliance testing not yet established).

### Changed
- **AI Agent Guide Upgrade ([docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md)):** Upgraded in place to `v0.3.0`, separating External Consumer / Vibe-Coding (npm & CSS-first, `manifest.json`, `254` public CSS variables, Tailwind CSS v4 `@layer components`, and `5` component state contracts) from Repository Maintainer workflows (`8` Python stdlib scripts, `npm run validate`, `npm run validate:css-reference`, and packaging/release constraints).
- **Documentation Drift Sync ([docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md), [docs/TOKEN-REFERENCE.md](docs/TOKEN-REFERENCE.md), [docs/MASTER-SPECIFICATION.md](docs/MASTER-SPECIFICATION.md)):** Corrected the CLI script count (`7` → `8`) and added `scripts/build_css_reference.py --check` to Quick Start, synchronized `v0.3.0` document version metadata, and updated Supporting Documents references.

---

## [0.3.0] - 2026-12-29

**Release Scope:** TypeScript Extensionless CSS Export Compatibility, Complete Public CSS Variable Reference & Verified Ecosystem Integration Recipes (`@fawwazcode-git/personal-design-system@0.3.0`, `MIT` License, `cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`). No changes to source tokens (`414`), aliases (`254`), theme combinations (`120`), CSS distribution files (`38`), or package export count (`12`); published npm tarball inventory increases from `43` to `44` files (`+1` `types/css-side-effect.d.mts`).

### Added
- **TypeScript Extensionless CSS Export Compatibility (`types/css-side-effect.d.mts`, `package.json`):** Added a side-effect-only ES module declaration (`export {};`) at [types/css-side-effect.d.mts](types/css-side-effect.d.mts), included it in `package.json` `"files"`, and converted the three extensionless CSS subpaths (`./css`, `./css/all`, `./css/components`) to conditional exports (`"types"` first, preserving `"style"` and `"default"` runtime targets). Resolves `TS2882` under `noUncheckedSideEffectImports: true` while rejecting invalid default/named JS imports from CSS stylesheets (verified with TypeScript `7.1.2` across `NodeNext` ESM, `NodeNext` CJS `.cts`, and `Bundler` modes, with and without `vite/client`).
- **Complete Public CSS Variable Reference ([scripts/build_css_reference.py](scripts/build_css_reference.py), [docs/CSS-VARIABLE-REFERENCE.md](docs/CSS-VARIABLE-REFERENCE.md)):** Added a deterministic Python 3 standard-library generator and read-only `--check` validator cataloging all `254` public CSS Custom Properties (`118` semantic `--pds-semantic-*` + `136` component `--pds-component-*`) with source token paths, cascade layer/theme axes, semantic `var()` aliases, and authoritative `$description` metadata while excluding all `160` internal `--pds-internal-primitive-*` variables (`primitives.css`) and avoiding raw HEX/`px`/`rem` duplication. Enforces strict scanning of non-`primitives.css` declarations (rejecting non-`--pds-` prefixes, uppercase/malformed names, and leaked internal primitives) and explicit semantic category validation. Added `build:css-reference` and `validate:css-reference` npm scripts and integrated `validate:css-reference` into `npm run validate`.
- **Verified Ecosystem Integration Recipes ([docs/INTEGRATION-RECIPES.md](docs/INTEGRATION-RECIPES.md)):** Added empirically verified consumer recipes (tested against a packed npm tarball) for **Vite `8.4.6`** (`/css/all`, selective `layers.css`-first imports, `/tokens`, `/css/manifest.json`), **TypeScript `7.1.2`** (`NodeNext` ESM, `NodeNext` CJS `.cts`, `Bundler`, `resolveJsonModule: true`, valid/invalid import patterns), **Tailwind CSS `4.3.5`** + **`@tailwindcss/vite` `4.3.5`** (both supported CSS import orders, cascade layer interaction, `@layer components` overrides vs. unlayered rules), and **Vanilla JavaScript** (dynamic co-located `data-pds-mode`, `data-pds-brand`, and `data-pds-neutral` switching verified in Chrome `158.0.8127.88`).

### Changed
- **CI & Release Workflow Validation ([.github/workflows/ci.yml](.github/workflows/ci.yml), [.github/workflows/release.yml](.github/workflows/release.yml)):** Updated npm tarball inventory verification from `43` to `44` files (including `types/css-side-effect.d.mts`), added recursive conditional `"exports"` validation (`types` condition precedence, `default` fallback, and target file existence), and added `python3 scripts/build_css_reference.py --check` immediately after `scripts/validate_css.py` in both CI and release pipelines.
- **Documentation & Developer Experience Sync ([README.md](README.md), [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md), [docs/TOKEN-REFERENCE.md](docs/TOKEN-REFERENCE.md), [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md)):** Linked [docs/CSS-VARIABLE-REFERENCE.md](docs/CSS-VARIABLE-REFERENCE.md) and [docs/INTEGRATION-RECIPES.md](docs/INTEGRATION-RECIPES.md) across repository documentation (using absolute GitHub URLs in `README.md` for non-tarball files), synchronized current tarball inventory (`44` files) and TypeScript compatibility notes, and documented the standalone `build/css/` prerequisite for `--check` (`npm run build:css`, `npm run build:css-reference`, `npm run validate:css-reference`).

---

## [0.2.1] - 2026-12-29

**Release Scope:** Consumer Documentation & Developer Experience Patch (`@fawwazcode-git/personal-design-system@0.2.1`, `MIT` License, `cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`). No changes to source tokens (`414`), aliases (`254`), theme combinations (`120`), CSS outputs (`38`), package exports (`12`), or tarball file count (`43`).

### Changed
- **Consumer-First npm Onboarding ([README.md](README.md)):** Restructured `README.md` (including the `4b41e8a` documentation alignment and Phase A DX remediation) so npm installation, first-use HTML/CSS examples (`--pds-semantic-*` and `--pds-component-*`), and ESM/CommonJS `/tokens` usage appear first for external consumers, with Maintainer Quick Start and Repository Structure placed afterward; converted non-tarball links (`docs/`, `tokens/`, `foundations/`, `examples/`) to absolute GitHub URLs so they remain accessible from npm and `node_modules/`.
- **Theme Configuration & Export Guidance ([README.md](README.md), [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md)):** Added explicit guidance comparing `/css`, `/css/all`, and `/tokens`, documented the silent fallback behavior when using `/css` (default-only) with `data-pds-mode`/`data-pds-brand`/`data-pds-neutral`, added the complete reference of `2` modes, `3` neutral profiles, and `20` case-sensitive `camelCase` brand palette IDs, documented `@fawwazcode-git/personal-design-system/css/manifest.json` as the local machine-readable theme index, clarified that `/tokens` preserves `254` raw DTCG curly-brace aliases (unresolved), added bundler vs. no-bundler CSS loading guidance, and listed all `12` package exports alongside browser/Node.js/Python/TypeScript compatibility notes.
- **Consumer Troubleshooting ([docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md), [README.md](README.md)):** Added §12.1 *Consumer Troubleshooting (npm Package)* covering `ERR_PACKAGE_PATH_NOT_EXPORTED` on bare/internal imports, silent theme fallback, selective import `layers.css` ordering, raw DTCG aliases in `/tokens`, ESM JSON import attribute requirements, and the absence of bundled `.d.ts` declarations, while preserving §12.2 *Maintainer Troubleshooting (Repository CLI)*.

---

## [0.2.0] - 2026-12-28

**Release Scope:** Consolidated Design Tokens JSON Bundle (`@fawwazcode-git/personal-design-system@0.2.0`, `MIT` License, `cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`).

### Added
- **Consolidated Design Tokens JSON Bundle (`build/tokens/tokens.json`):** Added deterministic generator [scripts/build_tokens.py](scripts/build_tokens.py) (Python 3 standard library only) that recursively merges all `11` modular DTCG source files into `build/tokens/tokens.json` under the `primitive`, `semantic`, and `component` root groups (`414` tokens: `160` primitive, `118` semantic, `136` component).
  - Preserves all `$value`, `$type`, `$description`, and `254` DTCG curly-brace token aliases unchanged without resolving references, and explicitly excludes the `120` theme combinations (`tokens/themes/`) from the consolidated bundle.
  - Enforces strict duplicate-key, duplicate-token, metadata-key, and token-vs-group conflict detection, dynamic token count verification against sources, atomic file writes, and post-write JSON verification.
- **npm Package Export & Build/Validation Pipeline Integration (`package.json`):** Added `build/tokens/` to `"files"`, exposed the `"./tokens": "./build/tokens/tokens.json"` export, added the `"build:tokens"` npm script, and integrated `build:tokens` into both the `build` and `validate` scripts.

### Changed
- **CI & Release Workflow Integration (`.github/workflows/ci.yml`, `.github/workflows/release.yml`):** Integrated `scripts/build_tokens.py` execution and determinism verification into CI and release pipelines, updated the verified npm tarball inventory from `42` to `43` files (including `build/tokens/tokens.json`), and added automated validation for the `./tokens` export and its `primitive`/`semantic`/`component` root groups.
- **Documentation Sync:** Updated [README.md](README.md), [CHANGELOG.md](CHANGELOG.md), [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md), [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md), [docs/TOKEN-REFERENCE.md](docs/TOKEN-REFERENCE.md), [docs/MASTER-SPECIFICATION.md](docs/MASTER-SPECIFICATION.md), [docs/DECISION-REGISTER.md](docs/DECISION-REGISTER.md) (`DEC-096`, `DEC-099`, `DEC-100`), and [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) to reflect the consolidated Design Tokens JSON bundle and `./tokens` package export.

---

## [0.1.0] - 2026-12-26

**Release Status:** Initial Public npm Release (`@fawwazcode-git/personal-design-system@0.1.0`, `MIT` License, `cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`).

### Added — Token, Theme & Packaging Implementation

#### 2026-12-26 — Public npm Packaging & Release Automation (`2dde9c2`, `998c3a0`)
- **MIT License:** Added root [LICENSE](LICENSE) (`Copyright (c) 2026 Muhammad Ghani Al Fawwazi`).
- **Public npm Package Manifest:** Added root [package.json](package.json) for `@fawwazcode-git/personal-design-system` (`0.1.0`, `MIT`, zero runtime dependencies, `"sideEffects": ["**/*.css"]`, `"publishConfig": { "access": "public" }`) with explicit `"exports"` and `"files"` allowlist shipping only `build/css/` (`38` CSS + `manifest.json` files), `package.json`, `README.md`, `CHANGELOG.md`, and `LICENSE` (excluding `scripts/`, `tokens/`, `build/themes/`, and `build/reports/`). Package version `0.1.0` ships with `cssSchemaVersion: "1.0.0"` and `themeSchemaVersion: "1.0.0"`.
- **GitHub Actions CI & Release Workflows:** Added [.github/workflows/ci.yml](.github/workflows/ci.yml) (syntax, primitive/component validation, 120-theme build, strict WCAG audit, CSS build & validation, determinism check, HTML smoke variable check, and `npm pack` extraction/inventory/CSS validation) and [.github/workflows/release.yml](.github/workflows/release.yml) (tag-triggered `v*` workflow with strict SemVer `vX.Y.Z` validation, npm publish with provenance, and GitHub Release with CSS tarball, `themes-json` archive, accessibility audit reports, and `SHA256SUMS.txt`).
- **Plain-HTML Smoke Test:** Added [examples/html-smoke/index.html](examples/html-smoke/index.html) (zero bundler, zero framework, zero JS) demonstrating all five components (`button`, `checkbox`, `input`, `select`, `textarea`) across default, dark/non-default (`dark`/`digitalViolet`/`warmNeutral`), and nested partial theme roots (`forestGreen` and `mode="light"`).
- **Documentation Sync:** Updated `README.md`, `CHANGELOG.md`, `docs/USAGE-AND-THEME-GUIDE.md`, and `docs/DECISION-REGISTER.md` (`DEC-099`).

#### 2026-12-26 — CSS Custom Properties Distribution (`92311cb`)
- **CSS Distribution Builder (`scripts/build_css.py`):** Added [scripts/build_css.py](scripts/build_css.py) (Python 3 standard library only) generating a deterministic, contrast-preserving layered CSS Custom Properties distribution into `build/css/` (`38` files: `manifest.json`, `layers.css`, `base.css`, opt-in internal `primitives.css`, `index.css`, `all-themes.css`, `6` `modes/*.css`, `20` `brands/*.css`, `components/index.css`, and `5` `components/*.css`).
  - Uses five ordered CSS Cascade Layers (`@layer pds.primitives, pds.base, pds.mode, pds.brand, pds.components;`), deterministic `--pds-{semantic,component,internal-primitive}-*` naming, and HTML data-attribute theme selection (`data-pds-mode`, `data-pds-brand`, `data-pds-neutral` co-located on the theme root element, with graceful default-attribute fallbacks and scoped `:root` / `body` / nested container semantic reset and component alias re-evaluation).
  - Preserves all four three-way `(mode, brandPalette, neutralProfile)` contrast-adjusted semantic tokens (`action.secondary.foreground.default`, `action.tertiary.foreground.{default,hover,active}`) without splitting their dependencies.
  - Builds all `120` themes freshly from authoritative DTCG JSON sources, validates `themeSchemaVersion == "1.0.0"`, records `cssSchemaVersion == "1.0.0"` in `manifest.json`, and reuses Phase 9A's hardened `--output-dir` safety, atomic publication, and POSIX `0644`/`0755` permissions.
- **CSS Distribution Validator (`scripts/validate_css.py`):** Added independent [scripts/validate_css.py](scripts/validate_css.py) validating constrained CSS syntax, type-aware values, per-file `@layer` membership and order, duplicate declarations, unresolved `var()` / `{...}` references, manifest schema compatibility, `160/160` primitive parity, `30,480/30,480` full 120-theme parity (`14,160` semantic + `16,320` component), `68` omitted-default-attribute cases, and `7` scoped-container cases (including nested partial theme roots and WCAG contrast verification).
- **Documentation Sync:** Updated `README.md`, `CHANGELOG.md`, `docs/USAGE-AND-THEME-GUIDE.md`, `docs/AI-AGENT-USAGE.md`, `docs/TOKEN-REFERENCE.md`, `docs/MASTER-SPECIFICATION.md`, `docs/DECISION-REGISTER.md` (`DEC-082`, `DEC-096`, `DEC-098`), and `tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md`.

#### 2026-12-26 — Theme Output Contract & Output Directory Safety (`1168d1d`)
- **Theme output contract:** Generated `build/themes/*.json` files now carry a top-level `"schemaVersion": "1.0.0"` alongside `"theme"`, and mode overrides / brand binding update only the `"$value"` of existing token objects, so all `118` `theme.semantic` leaves keep the DTCG `{"$value", "$description"}` structure (previously, mode-overridden and brand-bound semantic color leaves were emitted as bare color objects). Source token JSON is unchanged.
- **`--output-dir`:** [scripts/build_theme.py](scripts/build_theme.py) accepts `--output-dir PATH` (default `build/themes/`). Inside the repository, output is restricted to `build/` (`--all` requires a strict subdirectory inside `build/` so `build/reports/` cannot be deleted); repository ancestors (`..`, `../..`, etc.) are rejected; non-ancestor external directories are supported; paths (including the default path and symlinks) are resolved before validation, so symlinks into prohibited paths are rejected. On POSIX, generated files are written with mode `0644` and the published `--all` directory with `0755`; `chmod` failures now abort the build.
- Documentation synchronized in [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md), [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md), and [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md).

#### 2026-12-26 — Checkbox Component v1 (`c5e5d99`)
- **Checkbox Component v1:** Added [tokens/components/checkbox.json](tokens/components/checkbox.json) (`component.checkbox`, `20` tokens: `base` 4, `state` 15 [`unchecked` 5, `checked` 8, `focus` 2], `validation` 1 [`error.border`]) for a single binary checkbox control using existing semantic tokens only (no Primitive, Semantic, or script changes). Component layer reached **`136` tokens** across **5 components** (`414` total source tokens); validated across all `120/120` themes (`2,400/2,400` resolutions, `0` regressions, `0` required contrast failures).
- **Checkbox v1 Release Documentation Sync:** Synchronized component counts (`5` components, `136` Component tokens, `414` total source tokens) and Checkbox v1 specifications across `tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md`, `README.md`, `docs/TOKEN-REFERENCE.md`, `docs/USAGE-AND-THEME-GUIDE.md`, `docs/AI-AGENT-USAGE.md`, `CHANGELOG.md`, `docs/MASTER-SPECIFICATION.md`, and `docs/DECISION-REGISTER.md`.

#### 2026-12-26 — Component Token Layer v1 & Semantic Error Text
- **Textarea Component v1 (`3634e66`):** Added [tokens/components/textarea.json](tokens/components/textarea.json) (`component.textarea`, `24` tokens: `base` 11, `state` 11, `validation` 2) with comfortable vertical inset (`inset.comfortable`), `lineHeight.body`, sparse overrides, additive focus ring, and `disabled.placeholder` mapped to `semantic.color.text.disabled`. Component layer reached **`116` tokens** across **4 components** (`394` total source tokens).
- **Select Component v1 (`48f2b08`):** Added [tokens/components/select.json](tokens/components/select.json) (`component.select`, `27` tokens: `base` 12, `state` 13, `validation` 2) as a trigger-focused single-select token contract with `base.indicatorGap`, `state.default.indicator`, and `state.disabled.indicator`.
- **Accessible Semantic Error Text (`99443f3`):** Added `semantic.color.text.error` (`{primitive.color.red.scale800}` in light mode, `{primitive.color.red.scale200}` in dark mode) for error messages on neutral surfaces without altering `semantic.color.error.foreground`, and added required WCAG 2.2 AA `4.5:1` contrast checks across `surface.{canvas,default,subtle,muted}` (`480/480` pairs PASS, bringing strict audit totals to `14,880` total / `10,920` required pairs PASS with `0` failures). Semantic layer reached **`118` tokens**.
- **Input Component v1 (`6c11515`):** Added [tokens/components/input.json](tokens/components/input.json) (`component.input`, `24` tokens: `base` 11, `state` 11, `validation` 2) for single-line text inputs.
- **Button Component v1 & Component Validation Pipeline (`0b0b1f5`):**
  - Added [tokens/components/button.json](tokens/components/button.json) (`component.button`, `41` tokens across `base` and `variant.{primary,secondary,tertiary}`).
  - Added [scripts/validate_components.py](scripts/validate_components.py) enforcing strict `{semantic.*}`-only component references, `camelCase`, duplicate-key detection, circular reference detection, and `$type` compatibility (`VAL-001`–`VAL-011`).
  - Integrated read-only component validation and resolution across all 120 themes in [scripts/build_theme.py](scripts/build_theme.py).
  - Expanded [tokens/semantic/dimension.json](tokens/semantic/dimension.json) to `26` tokens (`inset.*`, `borderWidth.*`, `focus.{ringWidth,ringOffset}`) and added dark-mode disabled action overrides in [tokens/themes/modes/dark.json](tokens/themes/modes/dark.json).

#### 2026-12-24 — Complete Token System, 120-Theme Builder & Strict WCAG Audit (`8491dd9`)
- **Primitive Token Layer (`160` tokens):**
  - Expanded [tokens/primitives/color.json](tokens/primitives/color.json) to `116` tokens (`60` brand palette tokens across 20 palettes in 6 categories, `36` neutral tokens with 12 steps per profile including `neutral400`, `neutral600`, and `neutral800`, and `20` status color tokens across `scale50`–`scale800`).
  - Added [tokens/primitives/spacing.json](tokens/primitives/spacing.json) (`21` tokens: `13` spacing + `8` radius) and [tokens/primitives/typography.json](tokens/primitives/typography.json) (`23` tokens).
- **Semantic Token Foundation:** Expanded [tokens/semantic/color.json](tokens/semantic/color.json) and added [tokens/semantic/dimension.json](tokens/semantic/dimension.json) and [tokens/semantic/typography.json](tokens/semantic/typography.json).
- **120-Combination Theme System:** Added [tokens/themes/themes.json](tokens/themes/themes.json) (sole authoritative registry and `theme.registry.default`), mode mappings (`light.json`, `dark.json`), and configurations (`brand-palettes.json`, `neutral-profiles.json`).
- **Automated Tooling (Python 3 standard library):**
  - Added [scripts/validate_primitives.py](scripts/validate_primitives.py) for DTCG 2025.10 / `TOK-ARCH-001` primitive validation.
  - Added [scripts/build_theme.py](scripts/build_theme.py) for deterministic, atomic theme generation into `build/themes/*.json` with explicit ownership enforcement.
  - Added [scripts/audit_theme_accessibility.py](scripts/audit_theme_accessibility.py) (`--strict`) for automated WCAG 2.2 AA contrast auditing across all `120` theme combinations (`0` failures).

#### 2026-12-18 to 2026-12-21 — Color Token Foundation Milestones
- **Python Cache Ignore (`4ef27ca`, 2026-12-21):** Updated [.gitignore](.gitignore) to ignore `__pycache__/` and `*.py[cod]`.
- **Color Token Architecture Finalization (`8566225`, 2026-12-20):** Aligned color token structures and [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md).
- **Semantic Border Contrast Fix (`713027c`, 2026-12-19):** Introduced WCAG 3:1 compliant `scale400` status border primitives (`#4B9467`, `#C56666`, `#B67938`, `#6180D0`).
- **Initial Primitive & Semantic Color Tokens (`678322f`, 2026-12-18):** Created initial DTCG JSON files for `tokens/primitives/color.json` and `tokens/semantic/color.json`.

### Changed — Documentation Suite Finalization (`0be2714`, 2026-12-26)
- **Phase 1 — Entry & Usage Documentation:** Rewrote [README.md](README.md) to reflect actual structure, inventory (`394` tokens), and Quick Start; created [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md).
- **Phase 2 — Reference & Architecture Synchronization:** Synchronized [docs/TOKEN-REFERENCE.md](docs/TOKEN-REFERENCE.md) and [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md) with actual JSON counts, HEX values, `camelCase` naming, curly-brace vs `$ref` boundaries, and DTCG Format vs Resolver boundaries.
- **Phase 3 — AI Agent Readiness:** Created [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md) with mandatory workflow, token selection rules, anti-patterns, validation matrix, and prompt-ready instructions.
- **Phase 4 — Historical & Foundation Synchronization:** Synchronized `CHANGELOG.md`, [docs/MASTER-SPECIFICATION.md](docs/MASTER-SPECIFICATION.md), [docs/DECISION-REGISTER.md](docs/DECISION-REGISTER.md), and all seven foundation documents under `foundations/`.

### Capability Status Summary

| Category | Status |
|---|---|
| Primitive (`160`), Semantic (`118`), Component (`136`: Button, Checkbox, Input, Select, Textarea) JSON tokens | **Implemented** |
| 120-combination deterministic JSON theme builder (`scripts/build_theme.py`) | **Implemented** |
| Automated primitive & component validators (`scripts/validate_primitives.py`, `scripts/validate_components.py`) | **Implemented** |
| Automated strict WCAG 2.2 AA contrast audit across `120` themes (`scripts/audit_theme_accessibility.py --strict`) | **Implemented** |
| Layered CSS Custom Properties distribution & 120-theme parity validator (`scripts/build_css.py`, `scripts/validate_css.py` → `build/css/`) | **Implemented** |
| Public npm CSS packaging, MIT License, CI/release workflows, and plain-HTML smoke test (`package.json`, `LICENSE`, `.github/workflows/`, `examples/html-smoke/`) | **Implemented** |
| Additional platform token generators (`TypeScript`, `Dart`) | **Planned / Not Implemented** |
| Consolidated distribution bundle (`tokens.json`) | **Planned / Not Implemented** |
| JSON Pointer (`$ref`) resolution & DTCG Resolver Module 2025.10 standard resolver document | **Planned / Not Implemented** |
| Shadow, elevation, opacity, overlay, blur, motion, layout, and breakpoint JSON token packages | **Planned / Not Implemented** |
| Production UI framework components & manual browser/screen-reader accessibility testing | **Planned / Not Implemented** |
| Dedicated AI skill package (`SKILL.md`) | **Planned / Not Implemented** |

### Historical Baseline — Initial Documentation Draft (2026-12-17 – 2026-12-18)

**Baseline Commits:** `b22db83`, `879ad78`, `a257b30`, `1f492b9`

- **Repository Initialization (`b22db83`, 2026-12-17):** Initial `README.md` and `.gitignore`.
- **Master Documentation (`879ad78`, 2026-12-17):** Initial `docs/MASTER-SPECIFICATION.md`, `docs/DECISION-REGISTER.md` (`DEC-001`–`DEC-086`), `docs/TOKEN-REFERENCE.md`, and `CHANGELOG.md`.
- **Core Foundation Documents (`a257b30`, 2026-12-18):** Initial foundation documents under `foundations/` (`accessibility`, `color`, `layout-grid`, `responsive`, `spacing`, `typography`, `visual-effects`).
- **Token Architecture Specification (`1f492b9`, 2026-12-18):** Initial `tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md` (`TOK-ARCH-001`).

---

## Versioning & Change Record Policy

This repository follows Semantic Versioning (`MAJOR.MINOR.PATCH`):

| Version Type | Purpose |
|---|---|
| `MAJOR` | Breaking changes to architecture, token paths, or compatibility |
| `MINOR` | Backward-compatible token, component, theme, or tooling additions |
| `PATCH` | Non-breaking corrections, contrast fixes, and documentation updates |

Every release entry must record the version (or `[Unreleased]`), verified date and commit identifiers, change category, scope, impact, and clear distinction between **Implemented** and **Planned / Not Implemented** capabilities. A documented decision is not automatically an implemented feature.
