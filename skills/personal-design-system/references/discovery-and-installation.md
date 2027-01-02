# Google Antigravity Discovery & Installation

This reference documents how the `personal-design-system` skill is discovered in Google Antigravity while preserving the `DEC-101` canonical `skills/` layout and `v0.3.0` repository-only packaging boundary.

---

## 1. Repository Discovery Architecture (PDS Repository)

- **Canonical Skill Location (`DEC-101`):** `skills/personal-design-system/SKILL.md`
- **Minimal Workspace Registration:** `.agents/skills.json` at the repository root:

```json
{
  "entries": [
    {
      "path": "skills"
    }
  ]
}
```

Per official Google Antigravity customization rules:
- `.agents/skills.json` declares external workspace-relative `entries` directories scanned one level deep.
- `"path": "skills"` resolves relative to the repository root (the directory containing `.agents/`), automatically discovering `skills/personal-design-system/SKILL.md` without duplicating `SKILL.md` into `.agents/skills/`.
- Every discovered skill surfaces as a manual slash command matching its frontmatter `name`: **`/personal-design-system`**.
- Neither `.agents/` nor `skills/` is included in `package.json` `"files"`, keeping the published npm tarball strictly at `44` files (`DEC-101`).

---

## 2. Installing the Skill in External Consumer Projects

Because `skills/` is repository-only (not bundled inside the npm package), external consumer teams using Google Antigravity can install `skills/personal-design-system/` in one of three ways:

1. **Workspace Scope (Recommended for Teams — Version Controlled):**
   Copy the `skills/personal-design-system/` folder into your application repository at:
   ```text
   .agents/skills/personal-design-system/
   ├── SKILL.md
   └── references/
       ├── component-contracts.md
       ├── discovery-and-installation.md
       └── theme-and-exports.md
   ```
   Antigravity discovers `.agents/skills/<name>/SKILL.md` automatically with no additional config file.

2. **Personal / Global Scope (All Local Projects):**
   Copy `skills/personal-design-system/` to:
   ```text
   ~/.gemini/config/skills/personal-design-system/
   ```

3. **Shared Local Directory via `.agents/skills.json`:**
   Point your consumer project's `.agents/skills.json` (or `~/.gemini/config/skills.json`) `entries[].path` at the directory containing `personal-design-system/`.

---

## 3. Verifying Discovery in Google Antigravity

1. **Fresh Session Discovery:** Start a new Antigravity CLI (`agy`) or App/IDE session in the workspace containing `.agents/skills.json` (or `.agents/skills/personal-design-system/SKILL.md`).
2. **Automatic Activation Check:** Ask a UI styling question referencing `@fawwazcode-git/personal-design-system` and confirm the agent reads `SKILL.md`.
3. **Manual Slash-Command Check:** Invoke `/personal-design-system` directly in the prompt bar (or inspect `/help` in the TUI) to confirm manual invocation loads `skills/personal-design-system/SKILL.md`.
