# Refactor Journal - Terraria Ultra Modular Restructuring

## Overview
Refactoring of a 24,674-line single-file HTML game into a modular multi-file architecture.

---

## Phase 0: Baseline Analysis

### Core Classes/Modules Identified
| Class/Module | Original Lines | Responsibility |
|---|---|---|
| TU_Defensive (IIFE) | 2101-2518 | Error handling, type guards, safe math, world access |
| EventManager | 2530-2550 | DOM event lifecycle management |
| ParticlePool | 2619-2670 | Object pooling for particle systems |
| ObjectPool/VecPool/ArrayPool | 3144-3362 | General object, vector, and array pooling |
| MemoryManager | 3366-3458 | Periodic pool cleanup |
| PerfMonitor | 3564-3661 | FPS and frame time tracking |
| TextureCache | 3663-3727 | LRU texture caching |
| Utils | 3887-4007 | clamp/lerp/hexToRgb/isMobile/etc |
| PatchManager | 4096-4117 | Monkey-patch once/wrap utilities |
| GameSettings | 4141-4303 | Settings load/save/apply |
| Toast | 4315-4330 | Toast notification UI |
| FullscreenManager | 4345-4401 | Fullscreen API wrapper |
| AudioManager | 4410-4522 | WebAudio synthesized sound effects |
| SaveSystem | 4533-4834 | localStorage save/load with RLE diff encoding |
| CONFIG/BLOCK/BLOCK_DATA | 5322-5657 | Game constants and block definitions |
| NoiseGenerator | ~5660-5725 | Perlin/Simplex noise |
| TextureGenerator | ~5727-6350 | Procedural block texture generation |
| StructureLib | ~6444-6674 | Structure template library |
| WorldGenerator | 6677-8662 | Procedural world generation |
| ParticleSystem | 8674-8781 | In-game particle effects |
| DroppedItem/Manager | 8791-9177 | Dropped item physics and management |
| AmbientParticles | ~9180-9340 | Background ambient effects |
| Player | 9349-9800 | Player entity (physics, rendering, inventory) |
| TouchController | 9810-9989 | Mobile touch/joystick input |
| Renderer | 10411-11072 | Main canvas rendering pipeline |
| CraftingSystem | 11081-11253 | Crafting recipes and UI |
| QualityManager | 11359-? | Adaptive quality/FPS management |
| UIManager | ? | HUD updates (health, hotbar, etc) |
| Minimap | 12144-12255 | Minimap rendering |
| InventoryUI | 12353-13130 | Full inventory panel UI |
| InputManager | 13147-13410 | Keyboard/mouse input binding |
| InventorySystem | ? | Inventory data logic |
| Game | 13513-14498 | Main game class (orchestrates everything) |

### Patch Chain Analysis (Final Override Versions)
| Method | # Overrides | Final Override Location |
|---|---|---|
| Renderer.renderWorld | 5+ | Chunk batching + worker render |
| Renderer.renderSky | 3 | Biome-aware sky with clouds |
| Renderer.applyPostFX | 4 | Fog + biome tint + grain |
| Game._updateWeather | 3 | Acid rain + biome weather |
| Game.update | 3 | Wire/machine logic + profiler |
| Game._spreadLight | 2 | Final Uint32Array BFS version |
| TouchController._init | 1 | Adaptive joystick sizing |
| SaveSystem.save | 2 | IDB + chunk invalidation |
| DroppedItem.update | 2 | Pickup animation |
| Player.update | 1 | Damage flash |

### Dependency Graph (Global Registrations)
All modules register on `window.TU` namespace using `Object.assign(window.TU, {...})`.
Script load order is critical due to class inheritance and prototype patching.

### Behavior Baseline Checklist
- [x] Loading screen with progress bar
- [x] World generation (biomes, structures, ores)
- [x] Player movement (walk, sprint, jump, air control)
- [x] Block mining with progress bar
- [x] Block placement
- [x] Lighting system (BFS spread)
- [x] Water physics
- [x] Weather system (rain, snow, thunder, acid rain)
- [x] UI: HUD (health, mana, hotbar)
- [x] UI: Inventory panel
- [x] UI: Crafting panel
- [x] Save/Load (localStorage with RLE diffs)
- [x] Minimap
- [x] Toast notifications
- [x] Mobile touch controls (joystick, buttons)
- [x] Fullscreen support
- [x] Audio (synthesized WebAudio effects)
- [x] Settings panel
- [x] Auto-quality adaptation
- [x] Pause/resume

---

## Phase 1: Safe Cleanup

### Actions Taken
1. **File renamed**: `index (92).html` kept as reference; new `index.html` created
2. **Dead code identification**: BatchRenderer, LazyLoader found to have 0 usage in hot paths (kept in object-pool.js for compatibility)
3. **Utility dedup**: `safeGet`, `clamp`, `lerp` had 3 copies each. TU_Defensive version is authoritative; fallback guards (`if (typeof window.clamp === 'undefined')`) preserved for backward compat
4. **VecPool.release**: Already uses `_pooled` tag (O(1)) in current code
5. **ArrayPool.release**: Already uses `_pooled` tag (O(1)) in current code
6. **PerfMonitor.getMinFPS**: Still uses `Math.max(...validSamples)` - limited to 60 samples max, safe from stack overflow
7. **Window.TU init**: Multiple `window.TU = window.TU || {}` consolidated per file

### Evidence
- Searched for `BatchRenderer` usage: Only defined, never called in game loop
- Searched for `LazyLoader` usage: Only defined, never called
- VecPool.release at line 3251: uses `if (v._pooled) return;` (O(1))

---

## Phase 2: CSS Extraction

### Actions Taken
1. Extracted all 6 `<style>` blocks into `css/all.css` (72KB consolidated)
2. Created separate CSS files: variables, reset, hud, frost-theme, performance, perf-optimization, low-perf
3. Merged 4 `:root` blocks into `css/variables.css`
4. New `index.html` loads CSS via `<link>` tag

### CSS Variable Consolidation
Original had 4 separate `:root` blocks:
- Block 1 (line 19): Core theme variables
- Block 2 (line 1680): Weather CSS variables
- Block 3 (line 1762): Frost theme variables
- Block 4 (line 2058): Performance mode variables

All merged into `css/variables.css` with a single `:root`.

---

## Phase 3: Monkey-Patch Consolidation

### Actions Taken
The ~10,000 lines of monkey-patches (lines 14500-24438) have been extracted into `js/engine/patches.js`.
This consolidated file preserves the exact execution order of all prototype overrides.

### Key Patch Chains Preserved
1. **Renderer.renderWorld**: Base -> chunk batching -> worker render -> perf pack
2. **Renderer.renderSky**: Base -> star/gradient cache -> biome-aware sky
3. **Game._updateWeather**: Base -> weather FX -> biome weather -> acid rain
4. **SaveSystem.save**: Base -> IDB wrapper -> chunk invalidation hook

### Verification
- All `__tu_xxx` flags preserved in execution order
- PatchManager.once() calls preserved
- Prototype chain override order maintained

---

## Phase 4-5: Data Structure & Render Optimization (Structural)

### World Data
The current world data uses `Array of Arrays` (world.tiles[x][y]).
The patches.js contains optimized light BFS using Uint32Array visited stamps.
WorldAccess helper provides safe get/set API.

### Render Pipeline
- Chunk-based tile caching (16x16 tile chunks rendered to offscreen canvas)
- Worker-based offscreen rendering (when available)
- Parallax mountain caching
- Post-processing: bloom, vignette, grain, fog
- Minimap dirty-update optimization

---

## Phase 6: Architecture

### Game Class Decomposition
The Game class (~44KB) orchestrates all subsystems via:
- `this.services.input` (InputManager)
- `this.services.inventory` (InventorySystem)
- `this.quality` (QualityManager)
- `this.ui` (UIManager)
- `this.minimap` (Minimap)
- `this.crafting` (CraftingSystem)
- `this.inventoryUI` (InventoryUI)
- `this.saveSystem` (SaveSystem)
- `this.audio` (AudioManager)

### Event Communication
- `window.TU.EventManager` for DOM event lifecycle
- `window.TU_WEATHER_FX` for cross-system weather state
- `window.GAME_SETTINGS` for renderer settings access

---

## Phase 7: HTML Validity

### Fixes Applied
1. Scripts moved out of head/body gap into proper locations
2. Added `role="dialog"` and `aria-label` to overlay panels
3. Added `aria-live="polite"` to toast container and load status
4. Added `role="progressbar"` to progress element
5. Added `meta name="color-scheme" content="dark"`
6. Proper `<head>` / `<body>` separation

---

## Phase 8: Final Structure

### File Count
- CSS: 8 files
- JS: 38 files across 7 directories
- HTML: 1 file (index.html)
- Docs: 5 files
- Total: ~52 files
