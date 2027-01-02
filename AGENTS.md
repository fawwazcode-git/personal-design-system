# AGENTS.md — Personal Design System (PDS)

Concise repository instructions for AI coding agents working **inside** the `personal-design-system` repository.

> **Role Boundary:** This file governs **Repository Maintainer Agents** working on PDS source files, scripts, and documentation. AI agents building **external applications** that install `@fawwazcode-git/personal-design-system` from npm must follow **Part A (External Consumer / Vibe-Coding Agent)** in [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md) and must never assume `tokens/`, `scripts/`, `docs/`, or `build/themes/` exist inside a consumer project.

---

## 1. Project Identity & Scope

- **Package:** `@fawwazcode-git/personal-design-system` (`v0.3.0`, MIT License, zero runtime dependencies).
- **Purpose:** Token-first, platform-agnostic design foundation distributing contrast-preserving layered CSS Custom Properties (`build/css/`) and a consolidated DTCG Design Tokens JSON bundle (`build/tokens/tokens.json`), plus repo-built per-theme resolved JSON (`build/themes/*.json`).
- **Product Boundary:** PDS ships **pure design tokens** (declarative visual contracts), **not** UI framework components (React/Vue/HTML/Flutter widgets) or CSS utility classes.

## 2. Authoritative Documentation

Read only the documents needed for your task:

- **AI Agent Workflows (Consumer & Maintainer):** [docs/AI-AGENT-USAGE.md](docs/AI-AGENT-USAGE.md)
- **Consumer Agent Skill (Google Antigravity):** [skills/personal-design-system/SKILL.md](skills/personal-design-system/SKILL.md) (via [.agents/skills.json](.agents/skills.json))
- **PDS Compliance Validator Guide:** [docs/COMPLIANCE-VALIDATOR.md](docs/COMPLIANCE-VALIDATOR.md)
- **Token Architecture Specification (`TOK-ARCH-001`):** [tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md](tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md)
- **Decision Register (`DEC-001`–`DEC-101`):** [docs/DECISION-REGISTER.md](docs/DECISION-REGISTER.md)
- **Operational CLI, Exports & State Contracts:** [docs/USAGE-AND-THEME-GUIDE.md](docs/USAGE-AND-THEME-GUIDE.md)
- **Public CSS Variable Catalog (`254` vars, generated):** [docs/CSS-VARIABLE-REFERENCE.md](docs/CSS-VARIABLE-REFERENCE.md)
- **Source Token Reference (`414` tokens):** [docs/TOKEN-REFERENCE.md](docs/TOKEN-REFERENCE.md)
- **Verified Ecosystem Recipes:** [docs/INTEGRATION-RECIPES.md](docs/INTEGRATION-RECIPES.md)

## 3. Architecture & Standards Boundaries

- **Authoritative Sources (`tokens/`):** `11` modular DTCG JSON files (`414` tokens: `160` primitive, `118` semantic, `136` component) plus `tokens/themes/`.
- **Generated Outputs (`build/` — gitignored):** `build/tokens/tokens.json`, `build/themes/*.json` (`120` files), `build/css/` (`38` files), `build/reports/`. Never edit files in `build/` or generated [docs/CSS-VARIABLE-REFERENCE.md](docs/CSS-VARIABLE-REFERENCE.md) manually.
- **Strict Reference Hierarchy:** `Primitive → Semantic → Component`.
  - Primitives contain raw values only (no cross-layer references).
  - Component tokens (`button` `41`, `checkbox` `20`, `input` `24`, `select` `27`, `textarea` `24`) MUST reference `{semantic.*}` only — never `{primitive.*}`, `{component.*}`, `{theme.*}`, or raw literals.
- **DTCG Standards Boundary (`DEC-096`):**
  - **DTCG Format Module 2025.10 (Partially Implemented Baseline):** Basic types (`color`, `dimension`, `fontFamily`, `fontWeight`, `number`), group `$type` inheritance, and curly-brace `{...}` aliases.
  - **DTCG Resolver Module 2025.10 & JSON Pointer `$ref`:** **Planned / Not Implemented.** Do not claim Resolver Module compliance.

## 4. Naming & Theme Architecture

- **JSON Naming:** Strict case-sensitive `camelCase` across all token keys and theme IDs (`VAL-006`, e.g., `modernSaas`, `pureNeutral`, `focusRingOffset`).
- **CSS Naming (`camelCase` → `kebab-case`):**
  - Public (`254` vars): `--pds-semantic-*` (`118`) and `--pds-component-*` (`136`).
  - Internal opt-in (`160` vars): `--pds-internal-primitive-*` (`build/css/primitives.css`) — never consume in UI styles.
- **Cascade Layers:** `@layer pds.primitives, pds.base, pds.mode, pds.brand, pds.components;`.
- **Theme Matrix (`120` combinations):** Registered in [tokens/themes/themes.json](tokens/themes/themes.json) (`2` modes × `20` brand palettes across `6` categories × `3` neutral profiles). Sole default (`theme.registry.default`): `light` / `technologyCorporate.corporateBlue` / `pureNeutral`.
- **Theme Ownership:** Modes own mode-dependent semantic mappings; brand palettes and neutral profiles supply primitive references only. Consumer HTML must co-locate `data-pds-mode`, `data-pds-brand`, and `data-pds-neutral` on the same theme root element.

## 5. Validation & Tooling Requirements

- **Zero-Dependency Tooling:** All `9` scripts in `scripts/` require **Python 3.10+ standard library only** (`8` core token/theme/CSS/audit scripts + `validate_pds_compliance.py`). Do not add external runtime or build dependencies without explicit approval.
- **Full Verification Gate:** Run `npm run validate` after any token, theme, script, or reference change. It executes:
  1. `validate:primitives` (`160` tokens) & `validate:components` (`136` tokens)
  2. `build:tokens` (`414` tokens, `254` aliases preserved) & `build:themes` (`120` themes)
  3. `audit:a11y` (strict WCAG 2.2 AA contrast: `120/120` themes, `10,920/10,920` required pairs)
  4. `build:css` (`38` files) & `validate:css` (`30,480/30,480` theme + `160/160` primitive parity)
  5. `validate:css-reference` (`254/254` public CSS variable reference parity)
- **Standalone CSS Reference Check:** `npm run validate:css-reference` requires `build/css/` to exist first (`npm run build:css`). Regenerate the doc only via `npm run build:css-reference`.
- **Honest Verification Boundary:** Automated token/contrast checks do **not** verify browser rendering, keyboard navigation, reflow, ARIA semantics, or screen-reader behavior. Always separate automated results from unexecuted manual checks.

## 6. Git, Packaging & Release Safeguards

- **44-File npm Tarball Contract (`DEC-099`, `DEC-100`, `DEC-101`):** Published tarball ships strictly `44` files (`38` under `build/css/`, `build/tokens/tokens.json`, `types/css-side-effect.d.mts`, `package.json`, `README.md`, `CHANGELOG.md`, `LICENSE`) and `12` explicit `"exports"` subpaths (no bare `"."` export). CI ([.github/workflows/ci.yml](.github/workflows/ci.yml)) and Release ([.github/workflows/release.yml](.github/workflows/release.yml)) enforce this exact inventory.
- **Repository-Only AI Assets (`DEC-101`):** Keep `AGENTS.md`, `docs/`, `skills/`, `.agents/`, `scripts/validate_pds_compliance.py`, and `validation/` out of the npm tarball unless explicitly approved for a future package release.
- **Governance & Release Safety:** Do not modify `package.json` `"exports"`/`"files"`, create Git tags, commit/push, publish to npm, or rewrite release history without explicit approval. Record meaningful architectural decisions as sequential `DEC-102+` entries in [docs/DECISION-REGISTER.md](docs/DECISION-REGISTER.md); never silently alter approved decisions.

## 7. Explicit Prohibitions

- **Never invent** token paths, CSS variables, component namespaces (only `button`, `checkbox`, `input`, `select`, `textarea` exist), theme IDs, package exports, or CLI flags.
- **Never claim Planned / Not Implemented capabilities or unexecuted validations are complete:** DTCG Resolver Module 2025.10, JSON Pointer `$ref`, `TypeScript`/`Dart` token transformers, shadow/elevation/opacity/blur/motion/layout/breakpoint JSON tokens, UI framework components, full manual WCAG 2.2 AA certification, unexecuted assistive-technology testing, or unestablished negative-control consumer compliance testing.
- **Never introduce** breaking changes to token paths, CSS variable names, cascade layer order, `data-pds-*` attributes, or `schemaVersion: "1.0.0"` contracts without explicit approval.
