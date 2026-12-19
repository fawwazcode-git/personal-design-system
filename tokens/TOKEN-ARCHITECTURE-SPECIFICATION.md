
# TOKEN ARCHITECTURE SPECIFICATION

| Property | Value |
|---|---|
| Document ID | TOK-ARCH-001 |
| Version | 0.1.0 |
| Status | Draft |
| Decision Status | Approved Draft |
| Last Updated | 2026-12-18 |
| Format | JSON |
| Architecture | Platform-Agnostic |

---

## 1. Purpose

This document defines the architecture, organization, naming conventions, reference system, metadata, validation rules, versioning, and governance of the Personal Design System token system.

The token architecture serves as the machine-readable foundation for design decisions.

It must support:
- AI-assisted design generation.
- Consistent design implementation.
- Multi-platform compatibility.
- Reusable design values.
- Automated validation.
- Future expansion.

## 2. Core Principles

The token system follows these principles:

1. JSON is the primary source of truth.
2. Token architecture must remain platform-agnostic.
3. Token definitions must be reusable and consistent.
4. Semantic meaning must be separated from raw values.
5. References must be explicit and traceable.
6. Invalid or circular references are prohibited.
7. Accessibility and quality take priority over visual preference.
8. All changes must follow governance rules.

## 3. Token Architecture

The architecture consists of four logical layers.

### 3.1 Primitive Tokens

Primitive tokens contain raw design values without semantic meaning.

Examples:
- Raw colors.
- Base spacing values.
- Font families.
- Font weights.
- Radius values.
- Shadow values.

Example:

```json
{
  "primitive": {
    "color": {
      "blue500": {
        "$value": {
          "colorSpace": "srgb",
          "components": [0.231373, 0.509804, 0.964706],
          "hex": "#3B82F6"
        },
        "$type": "color"
      },
      "gray900": {
        "$value": {
          "colorSpace": "srgb",
          "components": [0.066667, 0.094118, 0.152941],
          "hex": "#111827"
        },
        "$type": "color"
      }
    }
  }
}
```

### 3.2 Semantic Tokens

Semantic tokens describe the purpose of a design value.

Examples:
- Primary text.
- Secondary text.
- Background surface.
- Primary action.
- Border default.

Example:

```json
{
  "semantic": {
    "color": {
      "textPrimary": {
        "$value": "{primitive.color.gray900}",
        "$type": "color"
      },
      "actionPrimary": {
        "$value": "{primitive.color.blue500}",
        "$type": "color"
      }
    }
  }
}
```

> **Note:** The examples in Sections 3.1 and 3.2 are illustrative architecture examples. They do not represent the exact token paths currently implemented in the JSON files. Refer to Section 3.2.1 for the current implementation structure and actual token paths.

### 3.2.1 Current Color Token Implementation

The current JSON implementation uses the Primitive → Semantic architecture defined in this specification.

Physical file organization:

- `tokens/primitives/color.json`
- `tokens/semantic/color.json`

Logical Primitive namespace:

`primitive.color`

The current Primitive Color implementation contains 107 tokens:

| Group | Structure | Token Count |
|---|---|---:|
| Brand palettes | `brandPalettes` | 60 |
| Neutral profiles | `neutralProfiles` | 27 |
| Status color families | `green`, `red`, `amber`, `blue` | 20 |
| **Total** | | **107** |

Status color families use five scales:

- `50`
- `200`
- `400`
- `600`
- `800`

Example logical paths:

- `primitive.color.brandPalettes`
- `primitive.color.neutralProfiles`
- `primitive.color.green.600`
- `primitive.color.red.600`
- `primitive.color.amber.600`
- `primitive.color.blue.600`

Logical Semantic namespace:

`semantic.color`

The current Semantic Color implementation contains 16 tokens:

- Four categories: Success, Error, Warning, and Info.
- Four roles per category: Default, Background, Foreground, and Border.

Example logical paths:

- `semantic.color.success.default`
- `semantic.color.error.default`
- `semantic.color.warning.default`
- `semantic.color.info.default`

Semantic tokens reference Primitive tokens through aliases. Status color families are independent Primitive values and must not depend on brand palette selections.

Implementation counts describe the current JSON files, not the completion of the entire token architecture.

### 3.3 Component Tokens

Component tokens define values associated with specific UI components.

Examples:
- Primary button background.
- Card background.
- Input border.
- Navigation item text.

Component tokens should reference semantic tokens rather than directly referencing primitive values.

Example:

```json
{
  "component": {
    "button": {
      "primary": {
        "background": {
          "$value": "{semantic.color.actionPrimary}",
          "$type": "color"
        }
      }
    }
  }
}
```

### 3.4 Theme Tokens

Themes provide alternative semantic value mappings.

Initial themes:
- Light.
- Dark.

Themes must preserve semantic token names wherever possible.

A theme changes the value assigned to a semantic role, not the meaning of that role.

Component tokens continue referencing semantic tokens. They do not need separate definitions for every theme unless a genuine component-specific exception exists.

## 4. Dependency Rules

The recommended dependency relationship is:

Primitive → Semantic → Component

Theme provides alternative mappings for Semantic tokens.


Rules:

1. Primitive tokens must not reference semantic, component, or theme tokens.
2. Semantic tokens may reference primitive tokens.
3. Component tokens may reference semantic tokens.
4. Theme configurations may override semantic token values using valid primitive values or references.
5. Theme configurations must preserve the semantic token names and types they override.
6. Theme configurations must not reference component tokens or other themes.
7. Circular references are prohibited.
8. Missing references must fail validation.
9. Cross-layer references must follow the defined dependency rules.


## 5. Naming Convention

Token names use nested JSON objects with camelCase properties.

Recommended naming structure:

`category.role.variant.state`

The naming structure represents a relative token path within its logical namespace. The logical namespace is defined separately and is not included in this naming pattern.

Example:

```json
{
  "color": {
    "text": {
      "primary": {}
    }
  }
}
```

Rules:

- Use camelCase for JSON property names.
- Use descriptive names.
- Avoid ambiguous abbreviations.
- Avoid unnecessary duplication.
- Maintain consistent terminology.
- Do not encode visual appearance into semantic names when a functional name is more appropriate.

## 6. Token Reference Strategy

Token aliases use curly-brace references.

### Reference Path Convention

References must include the logical layer as the root path.

Examples:

- `{primitive.color.gray900}`
- `{semantic.color.textPrimary}`
- `{component.button.primary.background}`

The layer prefix identifies the token namespace and prevents ambiguity across modular files.

Reference resolution must map logical paths to the corresponding token definitions, regardless of their physical file locations.

Example:

```json
{
  "primitive": {
    "color": {
      "gray900": {
        "$value": {
          "colorSpace": "srgb",
          "components": [0.066667, 0.094118, 0.152941],
          "hex": "#111827"
        },
        "$type": "color"
      }
    }
  },
  "semantic": {
    "color": {
      "textPrimary": {
        "$value": "{primitive.color.gray900}",
        "$type": "color"
      }
    }
  }
}
```

Reference rules:

- Every reference must resolve to an existing token.
- References must preserve compatible token types.
- Circular references are prohibited.
- Reference resolution must be deterministic.
- Broken references must produce validation errors.

## 7. Token Metadata

Tokens use the following metadata conventions:

| Property | Purpose |
|---|---|
| `$value` | Token value |
| `$type` | Token type |
| `$description` | Token description |
| `$deprecated` | Deprecation indicator |
| `$extensions` | Custom metadata namespace |

Example:

```json
{
  "semantic": {
    "color": {
      "textPrimary": {
        "$value": "{primitive.color.gray900}",
        "$type": "color",
        "$description": "Primary text color",
        "$extensions": {
          "personalDesignSystem": {
            "status": "stable"
          }
        }
      }
    }
  }
}
```

Custom metadata must use the `$extensions` namespace to avoid conflicts with standard token properties.

Deprecation metadata:

- `$deprecated` indicates that a token is deprecated.
- Deprecated tokens may remain available for backward compatibility.
- Deprecated tokens must not be used in new implementations.
- Removal of deprecated tokens must follow the versioning and migration policy.

## 8. Token File Organization

The token system uses modular JSON files.

```text
tokens/
├── TOKEN-ARCHITECTURE-SPECIFICATION.md
├── primitives/
│   ├── color.json
│   ├── typography.json
│   └── spacing.json
├── semantic/
│   ├── color.json
│   ├── typography.json
│   └── spacing.json
├── components/
├── themes/
│   ├── light.json
│   └── dark.json
└── tokens.json
```

Logical Namespace Mapping:

Logical token namespaces use singular names, while physical directories may use plural names.

| Logical Namespace | Physical Directory |
|---|---|
| `primitive` | `primitives/` |
| `semantic` | `semantic/` |
| `component` | `components/` |
| `theme` | `themes/` |

Physical directory names do not change logical token namespaces.

Token references must always use logical namespace paths, regardless of their physical file locations.

File responsibilities:

- `primitives/`: Raw design values.
- `semantic/`: Purpose-based design values.
- `components/`: Component-specific tokens.
- `themes/`: Theme-specific semantic mappings.
- `tokens.json`: Generated consolidated token file that serves as the distribution entry point. It must not be manually maintained as an independent source of truth.

Generated files must not become competing sources of truth.

## 9. Token Type System

The architecture supports the following DTCG 2025.10 token types:

| Type | Purpose | Classification |
|---|---|---|
| `color` | Color values | DTCG Basic |
| `dimension` | Sizes, spacing, radius | DTCG Basic |
| `fontFamily` | Font families | DTCG Basic |
| `fontWeight` | Font weights | DTCG Basic |
| `number` | Numeric values | DTCG Basic |
| `duration` | Animation duration | DTCG Basic |
| `cubicBezier` | Animation curves | DTCG Basic |
| `strokeStyle` | Line and border styles | DTCG Composite |
| `shadow` | Shadow definitions | DTCG Composite |
| `border` | Border definitions | DTCG Composite |
| `typography` | Typography combinations | DTCG Composite |
| `transition` | Transition definitions | DTCG Composite |
| `gradient` | Gradient definitions | DTCG Composite |


### Custom Token Types

Custom token types are system-defined extensions and are not part of the standard DTCG type list.

Rules:

1. Custom types must use clearly documented identifiers.
2. Custom types must define their value structure.
3. Custom types must define validation requirements.
4. Custom types must have explicit transformation rules for supported platforms.
5. Custom types must not be presented as DTCG standard types.

Type rules:

1. Values must match their declared type.
2. Composite types must follow their defined structure.
3. Custom types must be documented.
4. Standard DTCG types and custom extensions must be distinguishable.
5. Unsupported types must be rejected or explicitly handled by the build system.

## 10. Validation Rules

| ID | Rule | Severity |
|---|---|---|
| VAL-001 | All source files must contain valid JSON syntax | Critical |
| VAL-002 | Every token definition must contain `$value` | Critical |
| VAL-003 | Every token must have a valid and resolvable `$type`, either explicitly declared or inherited according to DTCG rules | High |
| VAL-004 | All token references must resolve to existing token definitions | Critical |
| VAL-005 | Circular token references are prohibited | Critical |
| VAL-006 | Token paths and names must follow the defined naming convention | High |
| VAL-007 | Token values must conform to the schema and constraints of their declared type | High |
| VAL-008 | Deprecated tokens must not be used in new implementations | High |
| VAL-009 | Duplicate token paths within the consolidated token namespace are prohibited | High |
| VAL-010 | Theme overrides must preserve the semantic token names and compatible types they override | High |

Validation behavior:

- Critical errors block the build.
- High errors block approval.
- Medium issues generate warnings.
- All validation results must be reportable.

## 11. Versioning Strategy

Token releases follow Semantic Versioning:

`MAJOR.MINOR.PATCH`

| Version | Meaning |
|---|---|
| MAJOR | Breaking changes |
| MINOR | Backward-compatible additions |
| PATCH | Non-breaking corrections |

Additional rules:

1. Deprecated tokens must be identified before removal.
2. Changes must be recorded in the changelog.
3. Breaking changes require migration guidance.
4. Token version and Design System version must be traceable.

## 12. Platform Compatibility

The core token architecture must remain platform-agnostic.

Target platforms:

| Platform | Potential Output |
|---|---|
| Web UI | JSON, CSS Variables |
| React | JSON, TypeScript |
| Flutter | JSON, Dart |
| Presentation | JSON |
| Branding | JSON |
| AI Integration | JSON |

Rules:

- JSON remains the source of truth.
- Platform outputs are generated from source tokens.
- Transformations must preserve token meaning.
- Platform-specific adaptations must not violate Foundation rules.

## 13. Build Pipeline

The token build process follows this sequence:

1. Source JSON loading.
2. JSON syntax validation.
3. Token validation.
4. Reference resolution.
5. Resolved token integrity validation.
6. Platform transformation.
7. Output generation.
8. Final validation.

The pipeline must be modular and tool-agnostic.

Specific build tools will be selected during implementation.

## 14. Token Governance

All token changes must follow governance rules.

### Ownership

Every token must have a clear purpose and category.

### Change Control

Changes must be reviewed before approval.

### Deprecation

Deprecated tokens must be identified before removal.

### Consistency

Token changes must be checked against:
- Design Foundations.
- Design Profiles.
- Medium Specifications.
- Accessibility requirements.
- Existing token dependencies.

### Conflict Resolution

Conflict resolution must follow the established priority hierarchy.

Priority order:

1. Quality and Accessibility.
2. Core Foundation defaults.
3. Primary Profile.
4. Secondary Profiles.
5. Creative Exploration.

Resolution rules:

1. Identify the conflicting rules or requirements.
2. Assess their impact on quality, accessibility, consistency, and project requirements.
3. Apply the rule with the highest priority.
4. Adapt lower-priority rules where possible without violating higher-priority requirements.
5. Allow contextual overrides when requirements are compatible with the project context and do not create a true conflict.
6. Explain unresolved conflicts and request clarification when necessary.

Conflict resolution must preserve accessibility, design consistency, and the intended purpose of the token architecture.

When token decisions conflict with established design rules, the approved Conflict Resolution hierarchy must be followed.

Quality and accessibility take priority over visual preference.

## 15. Design Token Standards

The architecture uses the Design Tokens Community Group (DTCG) specification as its interoperability reference.

Compatibility must be verified against the applicable specification version during implementation.

Custom metadata and extensions must be documented.

This document does not claim full DTCG conformance until technical validation has been completed.

## 16. Implementation Boundaries

This specification defines architecture and rules.

It does not yet establish:
- Final primitive values.
- Complete semantic token definitions.
- Complete component token definitions.
- Final light and dark theme mappings.
- Production build tooling.
- Automated validator implementation.
- Platform-specific generated outputs.

These will be developed in subsequent implementation stages.

## 17. Acceptance Criteria

The architecture is ready for implementation when:

- All four logical layers are documented.
- Dependency rules are defined.
- Naming conventions are consistent.
- Reference behavior is defined.
- Metadata structure is documented.
- Token types are identified.
- Validation requirements are documented.
- Versioning rules are established.
- Platform compatibility is defined.
- Governance rules are established.
- Token references can be successfully resolved.
- Validation results are reportable.

Technical conformance must still be verified through implementation and testing.

---

**Document Status:** Approved Draft

**Version:** 0.1.0
