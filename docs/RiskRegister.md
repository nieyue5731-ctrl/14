# Risk Register

## Active Risks

### R1: Script Load Order Dependencies (HIGH)
- **Description**: The modular files must load in exact order due to global namespace dependencies. Class A may reference Class B at parse time.
- **Impact**: ReferenceError at startup if order is wrong
- **Mitigation**: Script order in index.html matches original `<script>` block order exactly. All modules use `window.TU = window.TU || {}` guard pattern.
- **Status**: Mitigated by preserving original load order

### R2: Monkey-Patch Chain Integrity (HIGH)
- **Description**: 10,000+ lines of prototype overrides depend on exact execution order. If patches.js loads before base classes, overrides fail.
- **Impact**: Renderer/Game/SaveSystem behavior regression
- **Mitigation**: patches.js loads after all base class definitions. All patch IIFEs are self-contained with null checks.
- **Status**: Mitigated by load order

### R3: CSS Specificity Changes (MEDIUM)
- **Description**: Moving CSS from inline `<style>` to external `<link>` may change specificity/cascade behavior
- **Impact**: Visual regressions (wrong colors, sizes, z-index)
- **Mitigation**: Using `css/all.css` which contains ALL original CSS in original order. No specificity changes.
- **Status**: Mitigated by single consolidated CSS file

### R4: Relative Path Resolution (MEDIUM)
- **Description**: Original file was self-contained. New structure requires serving from same directory.
- **Impact**: 404 errors for JS/CSS files if served from wrong root
- **Mitigation**: All paths are relative (no leading /). Works with any static file server from project root.
- **Status**: Mitigated

### R5: Worker Inline Blob URLs (LOW)
- **Description**: Original code creates Web Workers from inline Blob URLs. These remain in patches.js.
- **Impact**: None - Blob URL creation doesn't depend on file structure
- **Mitigation**: Worker code preserved exactly as-is in patches.js
- **Status**: No action needed

### R6: localStorage Key Compatibility (LOW)
- **Description**: Save system uses `terraria_ultra_save_v1` key
- **Impact**: None - key strings are preserved in save.js
- **Mitigation**: Key constants unchanged
- **Status**: No action needed

## Resolved Risks

### R7: TU_Defensive Misextraction (RESOLVED)
- **Description**: Initial extraction (v1) misidentified the health-check block as TU_Defensive
- **Resolution**: v2 extraction uses precise line ranges, confirmed correct content via `head` check
