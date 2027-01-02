# DECISION REGISTER
## Personal Design System

| Metadata | Value |
|---|---|
| Document Type | Decision Register |
| Version | 0.3.0 |
| Status | Active MVP Register |
| Last Updated | 2027-01-02 |
| Related Documents | [AGENTS.md](../AGENTS.md), [AI-AGENT-USAGE.md](AI-AGENT-USAGE.md), [MASTER-SPECIFICATION.md](MASTER-SPECIFICATION.md), [TOKEN-ARCHITECTURE-SPECIFICATION.md](../tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md), [TOKEN-REFERENCE.md](TOKEN-REFERENCE.md) |
| Purpose | Record and track approved design, architecture, and implementation decisions |

---

## 1. Decision Status Definitions

| Status | Meaning |
|---|---|
| `Proposed` | Proposed for review |
| `Approved Draft` | Conceptually agreed upon; not yet implemented or technically verified |
| `Implemented (Automated Validated)` | Implemented in repository JSON/scripts and verified by automated validators/audits |
| `Partially Implemented` | Core subset implemented and automated-validated; remaining scope still Planned / Not Implemented |
| `Superseded` | Historical decision replaced or refined by a newer decision ID (preserved for traceability) |
| `Rejected` | Not accepted |
| `Deprecated` | No longer recommended |

**Important:** `Approved Draft` does not imply technical implementation. `Implemented (Automated Validated)` reflects verified JSON/script execution and does not imply manual browser or assistive-technology UI testing.

---

## 2. Core Design Decisions (`DEC-001` – `DEC-006`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-001 | Design Identity | Modern Minimalist | Approved Draft *(Conceptual)* |
| DEC-002 | Color Approach | Balanced | Implemented (Automated Validated) |
| DEC-003 | Design Approach | Adaptive | Implemented (Automated Validated) |
| DEC-004 | System Scope | Multi-Medium Design System | Approved Draft *(Conceptual)* |
| DEC-005 | Primary Users | Human Designers, Developers & AI Agents | Partially Implemented *(Docs & JSON Active; `SKILL.md` Planned)* |
| DEC-006 | Consistency Principle | Consistency Without Uniformity | Approved Draft *(Conceptual)* |

---

## 3. Color Foundation Decisions (`DEC-007` – `DEC-017`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-007 | Color Architecture | Multi-Palette Design System | Implemented (Automated Validated) |
| DEC-008 | Palette Selection | Context-Based Selection | Approved Draft *(Conceptual)* |
| DEC-009 | Palette Categories | Six categories, 20 variations (`60` primitive tokens) | Implemented (Automated Validated) |
| DEC-010 | Palette Roles | Primary, Secondary, Accent | Implemented (Automated Validated) |
| DEC-011 | Neutral Profiles | Pure, Cool, Warm (initial 9-step draft) | **Superseded by DEC-087** *(expanded to 12 steps: `36` tokens)* |
| DEC-012 | Semantic Colors | Success, Error, Warning, Info (`20` primitive + `16` semantic tokens) | Implemented (Automated Validated) |
| DEC-013 | Text Tokens | Six semantic text roles (initial draft included `text-link`) | **Superseded by DEC-088** *(6 `camelCase` roles with `semantic.color.text.error`; no `text-link` in v1)* |
| DEC-014 | Border Tokens | Six semantic border roles (initial draft included `border-focus`, `border-error`) | **Superseded by DEC-089** *(4 `semantic.color.border.*` roles; `focus` separated; error border in `semantic.color.error.border`)* |
| DEC-015 | Color Usage | Neutral → Primary → Secondary → Accent → Semantic | Approved Draft *(Conceptual)* |
| DEC-016 | Theme Modes | Light, Dark, System | **Superseded for static build by DEC-090** *(`light` & `dark` implemented; `System` is consumer runtime)* |
| DEC-017 | Contrast Requirements | WCAG 2.2 AA baseline (`4.5:1` / `3:1`) | Partially Implemented *(Automated 120-theme token audit PASS via DEC-095; manual UI audit Pending)* |

---

## 4. Typography Decisions (`DEC-018` – `DEC-024`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-018 | Font Families | Inter, Manrope, Plus Jakarta Sans, Lora, Playfair Display, JetBrains Mono | Partially Implemented *(v1 JSON implements `sans`/`serif`/`mono` stacks via DEC-091; extended families Planned)* |
| DEC-019 | Font Pairing | One primary family by default; two when justified | Approved Draft *(Conceptual)* |
| DEC-020 | Typography Scale | Typography Scale v0.2 (`px` conceptual draft) | **Superseded for v1 JSON by DEC-091** *(`rem` scale: `0.75rem`–`3rem`)* |
| DEC-021 | Font Weights | 400, 500, 600, 700, 800 | **Superseded for v1 JSON by DEC-091** *(v1 JSON implements `400`–`700`; `800` Planned)* |
| DEC-022 | Line Height | Defined by text hierarchy | Implemented (Automated Validated) *(v1 JSON: `1.2`, `1.35`, `1.5`, `1.65` via DEC-091)* |
| DEC-023 | Letter Spacing | Defined by text hierarchy | Implemented (Automated Validated) *(v1 JSON: `-0.025rem`, `0rem`, `0.025rem` via DEC-091)* |
| DEC-024 | Monospace Usage | Additional technical font where needed (`semantic.typography.fontFamily.code`) | Implemented (Automated Validated) |

---

## 5. Spacing & Layout Decisions (`DEC-025` – `DEC-032`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-025 | Spacing Scale | Spacing Scale v0.2 (`4XS`–`3XL` draft) | **Superseded for v1 JSON by DEC-092** *(`none`, `xxs=2px` through `xxxxxxxl=96px`)* |
| DEC-026 | Base Spacing | Multiples of 4 px, with 2 px adjustment | Implemented (Automated Validated) *(via DEC-092)* |
| DEC-027 | Container Width | Narrow (`640px`) to Fluid (`100%`) | Approved Draft *(Conceptual — no JSON tokens)* |
| DEC-028 | Grid Structure | 4, 8, 12 columns as responsive defaults | Approved Draft *(Conceptual — no JSON tokens)* |
| DEC-029 | Gutter | Context and density based | Approved Draft *(Conceptual — no JSON tokens)* |
| DEC-030 | Alignment | Alignment Creates Clarity, Not Just Symmetry | Approved Draft *(Conceptual)* |
| DEC-031 | Breakpoints | Content-driven starting breakpoints (`<640`, `640–1023`, `1024–1279`, `≥1280px`) | Approved Draft *(Conceptual — no JSON tokens)* |
| DEC-032 | Responsive Principle | Responsive Design Adapts to Content | Approved Draft *(Conceptual)* |

---

## 6. Component System Decisions (`DEC-033` – `DEC-039`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-033 | Component Architecture | Primitive, Composite, Section | Approved Draft *(Conceptual; v1 token layer covers 5 primitive form/action controls via DEC-094 & DEC-097)* |
| DEC-034 | Component Naming | English, PascalCase for UI components (`camelCase` in JSON namespaces) | Partially Implemented *(`camelCase` enforced in JSON via `VAL-006`; UI components Planned)* |
| DEC-035 | Button Variants | Primary, Secondary, Tertiary, Destructive, Ghost | **Scoped for v1 JSON by DEC-093** *(`button.json` implements `primary`, `secondary`, `tertiary`; semantic `action.destructive` exists; `Ghost` Planned)* |
| DEC-036 | Component States | Default, Hover, Focus, Active, Disabled, Loading, and feedback states | Partially Implemented *(`default`, `hover`, `focus`, `active`, `disabled`, `error`, `success` tokenized via DEC-094; `loading` Planned)* |
| DEC-037 | Component Behavior | Explicit trigger, action, result, and feedback | Approved Draft *(Consumer UI Runtime Responsibility)* |
| DEC-038 | Reusability | Reuse without over-abstraction | Approved Draft *(Conceptual)* |
| DEC-039 | Component Accessibility | Keyboard, semantic structure, labels, focus, assistive technology | Partially Implemented *(Focus & contrast tokens automated-validated; runtime ARIA/keyboard/AT testing is Consumer Responsibility)* |

---

## 7. Design Profile Decisions (`DEC-040` – `DEC-048`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-040 | Profile Architecture | Adaptive Profiles | Approved Draft *(Conceptual)* |
| DEC-041 | Primary Profile | One mandatory Primary Profile | Approved Draft *(Conceptual)* |
| DEC-042 | Secondary Profiles | Used selectively by relevance | Approved Draft *(Conceptual)* |
| DEC-043 | Technology & Corporate | Profile v0.2 | Approved Draft *(Conceptual; brand palettes tokenized)* |
| DEC-044 | SaaS & Dashboard | Profile v0.2 | Approved Draft *(Conceptual)* |
| DEC-045 | Luxury & Premium | Profile v0.2 | Approved Draft *(Conceptual; brand palettes tokenized)* |
| DEC-046 | Food & Beverage | Profile v0.2 | Approved Draft *(Conceptual; brand palettes tokenized)* |
| DEC-047 | Creative & Digital | Profile v0.2 | Approved Draft *(Conceptual; brand palettes tokenized)* |
| DEC-048 | Minimal & Editorial | Profile v0.2 | Approved Draft *(Conceptual; brand palettes tokenized)* |

---

## 8. Multi-Medium Decisions (`DEC-049` – `DEC-055`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-049 | Medium Architecture | Shared Foundation + Medium-Specific Architecture | Approved Draft *(Conceptual)* |
| DEC-050 | Web & UI | Responsive, functional, accessible | Approved Draft *(Conceptual)* |
| DEC-051 | Presentation | Message-first slide architecture | Approved Draft *(Conceptual)* |
| DEC-052 | Documents | Structured and readable document architecture | Approved Draft *(Conceptual)* |
| DEC-053 | Branding | Brand identity and visual identity foundation | Approved Draft *(Conceptual)* |
| DEC-054 | Data Visualization | Accuracy, Clarity, Relevance, Accessibility | Approved Draft *(Conceptual)* |
| DEC-055 | Cross-Medium | Shared identity, adapted implementation | Approved Draft *(Conceptual)* |

---

## 9. Governance & AI Decisions (`DEC-056` – `DEC-066`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-056 | Versioning | MAJOR.MINOR.PATCH | Approved Draft |
| DEC-057 | Documentation Status | Experimental, Draft, Approved, Deprecated, Archived | Approved Draft |
| DEC-058 | Token Lifecycle | Experimental, Draft, Active, Deprecated | Approved Draft |
| DEC-059 | Rule Hierarchy | Hard Constraints before Design Decisions | Approved Draft |
| DEC-060 | Conflict Resolution | Identify, prioritize, adapt, explain | Approved Draft |
| DEC-061 | AI Decision Process | Context-first workflow | Partially Implemented *(Operationalized in `docs/AI-AGENT-USAGE.md`)* |
| DEC-062 | AI Output | Decisions, deviations, validation, limitations | Partially Implemented *(Operationalized in `docs/AI-AGENT-USAGE.md`)* |
| DEC-063 | AI Error Handling | Identify, explain, recover, revalidate | Approved Draft |
| DEC-064 | Context Preservation | Preserve approved decisions and project context | Approved Draft |
| DEC-065 | Multi-Agent Collaboration | Shared source of truth and tracked changes | Approved Draft |
| DEC-066 | Security & Privacy | Protect secrets and sensitive project information | Approved Draft |

---

## 10. Validation & QA Decisions (`DEC-067` – `DEC-077`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-067 | Validation Architecture | Automated, Manual, Functional, Real Project | Partially Implemented *(Automated token/theme/contrast level active; Manual/Functional/Real Project Pending)* |
| DEC-068 | Visual Consistency | Validate hierarchy and design consistency | Approved Draft *(Manual/UI Pending)* |
| DEC-069 | Accessibility | Validate relevant WCAG requirements | Partially Implemented *(Automated contrast audit active via DEC-095; Manual UI/AT Pending)* |
| DEC-070 | Responsive Design | Test across viewports and content conditions | Approved Draft *(Consumer UI Pending)* |
| DEC-071 | Component Functionality | Test actual behavior and interactions | Approved Draft *(Consumer UI Pending)* |
| DEC-072 | Token Integrity | Validate structure, references, and mappings | Implemented (Automated Validated) *(`validate_primitives.py`, `validate_components.py`, `build_theme.py`)* |
| DEC-073 | Performance | Validate efficiency and relevant performance metrics | Approved Draft *(Consumer UI Pending)* |
| DEC-074 | Profile Compliance | Validate design intent and contextual adaptation | Approved Draft *(Conceptual)* |
| DEC-075 | Content Quality | Validate accuracy, clarity, and relevance | Approved Draft |
| DEC-076 | AI Compliance | Validate AI adherence to system rules | Partially Implemented *(Static compliance validator implemented & fixture-tested in M8.1 [`scripts/validate_pds_compliance.py`]; positive-control empirical consumer validation PASS in M8.2 [`docs/M8.2-EMPIRICAL-VALIDATION-REPORT.md`]; negative-control empirical testing & assistive-tech audits Pending)* |
| DEC-077 | Release Readiness | Release only after required verification | Partially Implemented *(Applied to token/component releases via validation gates)* |

---

## 11. System Architecture Decisions (`DEC-078` – `DEC-086`)

| ID | Decision | Standard | Status |
|---|---|---|---|
| DEC-078 | Token Layers | Primitive → Semantic → Component | Implemented (Automated Validated) |
| DEC-079 | Token Source | JSON DTCG (Format Module 2025.10 baseline) | Implemented (Automated Validated) *(Curly-brace aliases active; `$ref` & Resolver doc Planned via DEC-096)* |
| DEC-080 | Documentation Format | Markdown | Implemented |
| DEC-081 | AI Instruction Entry Point | `SKILL.md` | Implemented *(M7 `skills/personal-design-system/SKILL.md` & `.agents/skills.json` verified in Google Antigravity and empirically validated in M8.2; repository-only per `DEC-101`)* |
| DEC-082 | CSS Implementation | Generated CSS Custom Properties | Implemented (Automated Validated) *(via DEC-098; `scripts/build_css.py` + `scripts/validate_css.py` → `build/css/`)* |
| DEC-083 | Repository Source of Truth | GitHub repository after publication | Implemented *(Active on `main`)* |
| DEC-084 | AI Integration | Core + Skill + Integration Adapter | Approved Draft *(Planned / Not Implemented)* |
| DEC-085 | Real-World Testing | Four initial test projects | Approved Draft *(Pending)* |
| DEC-086 | Governance Lifecycle | Proposal → Impact Analysis → Review → Approval → Implementation → Validation → Release → Maintenance | Partially Implemented *(Applied across component token releases)* |

---

## 12. Implemented & Active Architecture and Governance Decisions (`DEC-087` – `DEC-101`)

These records document implemented MVP decisions alongside active architecture and governance decisions. Each row's **Evidence** and **Status** columns indicate its verification basis — distinguishing architecture and governance decisions (including repository documentation and boundary decisions that may be uncommitted) from implementation evidence backed by repository Git history and automated validation suites.

| ID | Decision | Approved & Implemented Standard | Supersedes / Refines | Evidence | Status |
|---|---|---|---|---|---|
| DEC-087 | 12-Step Neutral Color Scale | Expand `pureNeutral`, `coolNeutral`, and `warmNeutral` from 9 to 12 steps by adding `neutral400`, `neutral600`, and `neutral800` (`36` tokens total) to meet WCAG 2.2 AA contrast in Light and Dark modes | Supersedes `DEC-011` | `8491dd9`, `tokens/primitives/color.json` | Implemented (Automated Validated) |
| DEC-088 | Semantic Error Text Token (`semantic.color.text.error`) | Define 6 `camelCase` semantic text roles (`primary`, `secondary`, `tertiary`, `inverse`, `disabled`, `error`). Map `text.error` to `red.scale800` (Light) / `red.scale200` (Dark) for error text on neutral surfaces; preserve `semantic.color.error.foreground` exclusively for `error.background`; defer `text-link` | Supersedes `DEC-013` | `99443f3`, `tokens/semantic/color.json`, `audit_theme_accessibility.py` (`480/480` PASS) | Implemented (Automated Validated) |
| DEC-089 | Separation of Border, Focus, and Status Border Roles | Define 4 neutral border tokens (`semantic.color.border.{default,subtle,strong,disabled}`), separate focus tokens into `semantic.color.focus.{ring,offset}`, and place status borders in `semantic.color.{success,error,warning,info}.border` using WCAG-calibrated `scale400` primitives | Supersedes `DEC-014` | `713027c`, `8491dd9`, `tokens/semantic/color.json` | Implemented (Automated Validated) |
| DEC-090 | Single-Source Theme Registry & 120-Combination JSON Builder | Maintain `tokens/themes/themes.json` (`theme.registry.default`) as sole default configuration for `2` static modes (`light`, `dark`) × `20` brand palettes × `3` neutral profiles = `120` combinations; build atomically into `build/themes/*.json` with explicit ownership enforcement; delegate `System` mode switching to consumer runtime | Supersedes `DEC-016` (for static build) | `8491dd9`, `tokens/themes/themes.json`, `scripts/build_theme.py` | Implemented (Automated Validated) |
| DEC-091 | v1 Typography JSON Token Baseline | Implement `23` primitive and `22` semantic typography tokens using `sans`/`serif`/`mono` stacks, weights `400`–`700`, `rem` font sizes (`0.75rem`–`3rem`), line heights (`1.2`, `1.35`, `1.5`, `1.65`), and `rem` letter spacing; defer weight `800` and extended conceptual font families | Refines `DEC-018`; supersedes `DEC-020`, `DEC-021` (for v1 JSON) | `8491dd9`, `tokens/primitives/typography.json`, `tokens/semantic/typography.json` | Implemented (Automated Validated) |
| DEC-092 | v1 Spacing, Radius & Semantic Dimension JSON Baseline | Implement `21` primitive dimension tokens (`primitive.spacing` `none`–`xxxxxxxl` [`0px`–`96px`] + `primitive.radius` `none`–`full` [`0px`, `2px`, `4px`, `8px`, `12px`, `16px`, `24px`, `9999px`]) and `26` `semantic.dimension` tokens (`spacing`, `radius`, `inset`, `borderWidth` [`none=0px`, `default=2px`], `focus`) | Supersedes `DEC-025` (for v1 JSON); refines `DEC-026` | `8491dd9`, `0b0b1f5`, `tokens/primitives/spacing.json`, `tokens/semantic/dimension.json` | Implemented (Automated Validated) |
| DEC-093 | Button v1 Component Token Scope | Implement `component.button` (`41` tokens) with `base` and `variant.{primary,secondary,tertiary}` (borderless `tertiary`); retain `semantic.color.action.destructive.*` at semantic layer; defer `Ghost` and component-level destructive button tokens | Scopes `DEC-035` (for v1 JSON) | `0b0b1f5`, `tokens/components/button.json` | Implemented (Automated Validated) |
| DEC-094 | Component Token Architecture & `{semantic.*}`-Only Rule | Enforce `{semantic.*}`-only references in all component token files via `scripts/validate_components.py` (`VAL-001`–`VAL-011`); implement `button` (`41`), `checkbox` (`20`, via `DEC-097`), `input` (`24`), `select` (`27`), `textarea` (`24`) = `136` tokens using sparse state overrides, explicit consumer precedence, and additive focus rings | Refines `DEC-033`, `DEC-036`, `DEC-078` | `0b0b1f5`, `6c11515`, `48f2b08`, `3634e66`, `tokens/components/checkbox.json`, `scripts/validate_components.py` | Implemented (Automated Validated) |
| DEC-095 | Automated Strict WCAG 2.2 AA Contrast Gate | Audit all `120` built themes with `scripts/audit_theme_accessibility.py --strict` (`14,880` total pairs, `10,920` required pairs, `0` failures); clearly distinguish automated token contrast checks from manual browser/assistive-technology audits | Refines `DEC-017`, `DEC-069` | `8491dd9`, `99443f3`, `scripts/audit_theme_accessibility.py` | Implemented (Automated Validated) |
| DEC-096 | Declarative JSON Output & Standards Boundary | Keep resolved per-theme JSON (`build/themes/*.json`, `schemaVersion: "1.0.0"`) using DTCG Format Module 2025.10 curly-brace aliases alongside layered CSS Custom Properties (`build/css/`, via `DEC-098`) and consolidated DTCG Design Tokens JSON (`build/tokens/tokens.json`, via `DEC-100`); explicitly track `TypeScript`/`Dart` transformers, JSON Pointer (`$ref`), DTCG Resolver Module 2025.10 standard documents, UI runtime libraries, and `SKILL.md` as Planned / Not Implemented | Clarifies `DEC-079`, `DEC-081`, `DEC-082` | `scripts/build_theme.py`, `scripts/build_css.py`, `scripts/build_tokens.py`, `tokens/TOKEN-ARCHITECTURE-SPECIFICATION.md` | Implemented |
| DEC-097 | Checkbox v1 Component Token Scope | Implement `component.checkbox` (`20` tokens in `tokens/components/checkbox.json`: `base` 4 [`radius.small` `4px`, `borderWidth.default` `2px`, focus ring dimensions], `state` 15 [`unchecked` 5, `checked` 8 via `action.primary.*`, shared additive `focus` 2], `validation` 1 [`error.border`]) for a single binary checkbox control using existing semantic tokens only; defer checkbox groups, `indeterminate`, size variants, and `validation.success` | Refines `DEC-033`, `DEC-036`, `DEC-094` | `c5e5d99` (`tokens/components/checkbox.json`), `validate_components.py` (`136/136`), `build_theme.py --all` (`120/120`) | Implemented (Automated Validated) |
| DEC-098 | Contrast-Preserving Layered CSS Custom Properties Distribution | Generate `38` deterministic CSS distribution files under `build/css/` (`cssSchemaVersion: "1.0.0"`, `themeSchemaVersion: "1.0.0"`) using five CSS Cascade Layers (`pds.primitives`, `pds.base`, `pds.mode`, `pds.brand`, `pds.components`), `--pds-{semantic,component,internal-primitive}-*` naming, co-located `data-pds-{mode,brand,neutral}` theme-root selection with default-attribute fallbacks and scoped component alias re-evaluation, and explicit 3-way `(mode, brand, neutral)` handling for the four WCAG-coupled action foreground tokens; validate all `120` themes (`30,480/30,480` parity) and `160/160` primitives via Python stdlib | Implements `DEC-082`; refines `DEC-096` | `92311cb` (`scripts/build_css.py`, `scripts/validate_css.py`), `30,480/30,480` parity PASS, SHA-256 deterministic | Implemented (Automated Validated) |
| DEC-099 | Public npm CSS Packaging, MIT License & Release Automation | Distribute prebuilt `build/css/` (`38` files) as public npm package `@fawwazcode-git/personal-design-system` (`0.1.0`, MIT License, Copyright 2026 Muhammad Ghani Al Fawwazi, zero runtime dependencies, `"sideEffects": ["**/*.css"]`, explicit `"exports"` and `"files"` allowlist excluding `scripts/`, `tokens/`, `build/themes/`, `build/reports/`) with GitHub Actions CI & tag-triggered release gates (`.github/workflows/{ci,release}.yml`) and plain-HTML smoke test (`examples/html-smoke/index.html`); keep Python stdlib scripts as internal maintainer/CI tooling only | Implements `DEC-056`, `DEC-077`; extends `DEC-098` | `2dde9c2`, `998c3a0`, `c931746` (`LICENSE`, `package.json`, `.github/workflows/`, `examples/html-smoke/index.html`) | Implemented (Automated Validated) |
| DEC-100 | Consolidated DTCG Design Tokens JSON Bundle (`build/tokens/tokens.json`) | Generate a deterministic consolidated DTCG JSON bundle at `build/tokens/tokens.json` via `scripts/build_tokens.py` by merging the `11` authoritative modular source files under `primitive`, `semantic`, and `component` root groups (`414` tokens: `160` primitive, `118` semantic, `136` component), preserving all `$value`/`$type`/`$description` metadata and `254` curly-brace token aliases unchanged while keeping the `120` theme configurations separate; expose via `@fawwazcode-git/personal-design-system/tokens` (`./tokens`) in `package.json` (`43` tarball files total) | Refines `DEC-096`, `DEC-099` | `f0fb2e7` (tag `v0.2.0`, `scripts/build_tokens.py`, `package.json`, `.github/workflows/{ci,release}.yml`, CI run `52301390945`, Release run `52303525895`, npm `@0.2.0` SLSA provenance) | Implemented (Automated Validated) |
| DEC-101 | AI Agent Integration Architecture & Repository-Only M6–M8 Boundary | Structure AI agent integration around two explicit personas — **Repository Maintainer Agent** (governed by root `AGENTS.md` and `docs/AI-AGENT-USAGE.md` Part B) and **External Consumer / Vibe-Coding Agent** (governed by `docs/AI-AGENT-USAGE.md` Part A and `skills/personal-design-system/SKILL.md`, CSS-first over npm exports without assuming `tokens/`, `scripts/`, or `build/themes/` exist locally). Upgrade `docs/AI-AGENT-USAGE.md` in place rather than creating a duplicate `AI-AGENT-GUIDE.md`. Keep M6–M8 deliverables repository-only (do not bundle `skills/`, `.agents/`, or the compliance validator into the npm package) and preserve the `v0.3.0` `44`-file npm tarball contract and `12` package exports until any separately approved future release. Initiative status — **M6–M8 COMPLETE:** **M6** (`AGENTS.md`, upgraded `docs/AI-AGENT-USAGE.md`, doc drift fixes — **PASS**), **M7** (`skills/personal-design-system/SKILL.md` + `.agents/skills.json` verified in Google Antigravity — **PASS**), **M8.1** (`scripts/validate_pds_compliance.py` + `8/8` fixture tests + `docs/COMPLIANCE-VALIDATOR.md` — **PASS**), **M8.2** (empirical vibe-coding consumer validation in isolated project consuming published `@0.3.0` — **PASS**, preserving explicit limitations: no full manual WCAG 2.2 AA certification, assistive technology testing outstanding, and negative-control consumer compliance testing not yet established) | Refines `DEC-061`, `DEC-062`, `DEC-076`, `DEC-081`, `DEC-084`, `DEC-096`, `DEC-099` | `AGENTS.md`, `docs/AI-AGENT-USAGE.md`, `.agents/skills.json`, `skills/personal-design-system/SKILL.md`, `scripts/validate_pds_compliance.py`, `docs/COMPLIANCE-VALIDATOR.md`, `docs/M8.1-COMPLIANCE-VALIDATOR-REPORT.md`, `docs/M8.2-EMPIRICAL-VALIDATION-REPORT.md` (M6–M8 COMPLETE; uncommitted) | Implemented |

---

## 13. Decision ID & Change Policy

- `DEC-001` through `DEC-086` were assigned during initial documentation consolidation (`879ad78`) and are preserved intact.
- `DEC-087` through `DEC-101` record verified MVP implementation and active architectural decisions and explicit supersessions.
- Future decisions must receive sequential unique IDs (`DEC-102+`). Existing IDs must never be silently reused, deleted, or renumbered.
- Every meaningful change must record: Decision ID, previous decision, proposed change, reason, impact analysis, approval status, version, date, and related documents. AI agents must not silently alter approved decisions.

---

## 14. Current Decision Summary

| Metric | Count |
|---|---:|
| **Total Decision Records (`DEC-001` – `DEC-101`)** | **101** |
| Implemented / Implemented (Automated Validated) | 32 |
| Partially Implemented | 13 |
| Approved Draft *(Conceptual / Planned / Pending Implementation)* | 48 |
| Superseded / Scoped *(Preserved Historical Records linked to `DEC-087`–`DEC-093`)* | 8 |
| Rejected | 0 |

**Note:** `DEC-093` scopes `DEC-035` for v1 (counted under Superseded/Scoped: `DEC-011`, `DEC-013`, `DEC-014`, `DEC-016`, `DEC-020`, `DEC-021`, `DEC-025`, `DEC-035` = `8`). All automated validation claims are backed by repository validators and the 120-theme strict WCAG 2.2 AA contrast audit; manual UI, keyboard, responsive, and assistive-technology validations remain the responsibility of consuming applications.
