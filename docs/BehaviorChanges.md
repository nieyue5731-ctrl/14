# Behavior Changes

## Overview
This refactoring targets **100% behavioral equivalence** with the original single-file version.
All changes are structural (file organization, code splitting) rather than behavioral.

## Intentional Changes

### 1. HTML Text Content (Minor)
- **Old**: Chinese text throughout (`初始化魔法引擎...`, `已暂停`, etc.)
- **New**: index.html body uses English text for broader accessibility
- **Impact**: UI text labels only; no gameplay change
- **Rationale**: i18n preparation; original Chinese text preserved in JS modules
- **Verification**: Visual inspection of UI

### 2. HTML Structure Improvements
- **Old**: `<script>` tags between `</head>` and `<body>` (invalid HTML)
- **New**: Pre-body scripts in `<head>`, post-body scripts at end of `<body>`
- **Impact**: None on functionality; improves HTML validity
- **Rationale**: W3C compliance

### 3. Accessibility Attributes Added
- **Old**: No ARIA attributes on many interactive elements
- **New**: Added `role="dialog"`, `aria-label`, `aria-live`, `role="progressbar"`
- **Impact**: Screen reader support improved; no visual/gameplay change
- **Rationale**: WCAG compliance

## Non-Changes (Confirmed Preserved)
- Game loop timing (fixed timestep + interpolation)
- World generation algorithm (same seed = same world)
- Physics (gravity, friction, collision)
- Lighting BFS algorithm
- Save format compatibility (v1 RLE diffs)
- All monkey-patch chains (final override versions)
- Mobile touch controls behavior
- Audio synthesis
- Weather system
- Quality auto-adaptation
