#!/usr/bin/env python3
"""
Terraria Ultra - Precise line-based extraction.
Uses known line ranges from the original file analysis.
"""

import os
import re

SRC = 'index (92).html'

def read_lines():
    with open(SRC, 'r', encoding='utf-8') as f:
        return f.readlines()

def write_file(path, content):
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'  Written: {path} ({len(content)} bytes)')

def extract_range(lines, start, end):
    """Extract lines[start-1:end] (1-indexed)"""
    return ''.join(lines[start-1:end])

def strip_script_tags(text):
    """Remove wrapping <script> tags"""
    text = re.sub(r'^\s*<script[^>]*>\s*\n?', '', text)
    text = re.sub(r'\s*</script>\s*$', '', text)
    return text

def main():
    lines = read_lines()
    print(f'Source: {len(lines)} lines')
    
    # ========== CSS FILES ==========
    # All CSS from lines 1-2098
    css_content = extract_range(lines, 17, 2098)
    # Remove <style> tags
    css_content = re.sub(r'</?style[^>]*>', '', css_content)
    write_file('css/all.css', '@charset "utf-8";\n/* Terraria Ultra - Consolidated CSS */\n\n' + css_content)
    
    # ========== JS MODULE FILES ==========
    
    # TU_Defensive (lines 2101-2518)
    content = extract_range(lines, 2101, 2518)
    content = strip_script_tags(content)
    write_file('js/core/defensive.js', content)
    
    # EventManager + safe utils + RingBuffer (lines 2526-2613) 
    content = extract_range(lines, 2526, 2613)
    content = strip_script_tags(content)
    write_file('js/core/event-manager.js', content)
    
    # ParticlePool (lines 2615-2671)
    content = extract_range(lines, 2615, 2671)
    content = strip_script_tags(content)
    write_file('js/performance/particle-pool.js', content)
    
    # PERF_MONITOR bridge (lines 2673-2681)
    content = extract_range(lines, 2673, 2681)
    content = strip_script_tags(content)
    write_file('js/performance/perf-monitor-bridge.js', content)
    
    # ObjectPool, VecPool, ArrayPool, MemoryManager, EventUtils, PerfMonitor, TextureCache, BatchRenderer, LazyLoader (lines 3135-3808)
    content = extract_range(lines, 3135, 3808)
    content = strip_script_tags(content)
    write_file('js/performance/object-pool.js', content)
    
    # Naming aliases (lines 3810-3831)
    content = extract_range(lines, 3810, 3831)
    content = strip_script_tags(content)
    write_file('js/core/aliases.js', content)
    
    # Loading particles + boot utilities (lines 3836-3878)
    content = extract_range(lines, 3836, 3878)
    content = strip_script_tags(content)
    write_file('js/boot/loading-particles.js', content)
    
    # Utils, DOM, PatchManager (lines 3882-4135)
    content = extract_range(lines, 3882, 4135)
    content = strip_script_tags(content)
    write_file('js/core/utils.js', content)
    
    # GameSettings (lines 4140-4308)
    content = extract_range(lines, 4140, 4308)
    content = strip_script_tags(content)
    write_file('js/systems/settings.js', content)
    
    # Toast (lines 4314-4336)
    content = extract_range(lines, 4314, 4336)
    content = strip_script_tags(content)
    write_file('js/ui/toast.js', content)
    
    # FullscreenManager (lines 4341-4406)
    content = extract_range(lines, 4341, 4406)
    content = strip_script_tags(content)
    write_file('js/systems/fullscreen.js', content)
    
    # AudioManager (lines 4409-4528)
    content = extract_range(lines, 4409, 4528)
    content = strip_script_tags(content)
    write_file('js/systems/audio.js', content)
    
    # SaveSystem (lines 4532-4839)
    content = extract_range(lines, 4532, 4839)
    content = strip_script_tags(content)
    write_file('js/systems/save.js', content)
    
    # UX Wiring (lines 4845-5312)
    content = extract_range(lines, 4845, 5312)
    content = strip_script_tags(content)
    write_file('js/ui/ux-wiring.js', content)
    
    # Constants: CONFIG, BLOCK, BLOCK_DATA (lines 5318-5658)
    content = extract_range(lines, 5318, 5658)
    content = strip_script_tags(content)
    write_file('js/core/constants.js', content)
    
    # NoiseGenerator (lines 5660-5725)
    content = extract_range(lines, 5660, 5725)
    content = strip_script_tags(content)
    write_file('js/engine/noise.js', content)
    
    # TextureGenerator (lines 5727-6350)
    content = extract_range(lines, 5727, 6350)
    content = strip_script_tags(content)
    write_file('js/engine/texture-generator.js', content)
    
    # Structure Library (lines 6444-6674)
    content = extract_range(lines, 6444, 6674)
    content = strip_script_tags(content)
    write_file('js/engine/structures.js', content)
    
    # WorldGenerator (lines 6676-8663)
    content = extract_range(lines, 6676, 8663)
    content = strip_script_tags(content)
    write_file('js/engine/world-generator.js', content)
    
    # ParticleSystem (lines 8673-8782)
    content = extract_range(lines, 8673, 8782)
    content = strip_script_tags(content)
    write_file('js/entities/particle-system.js', content)
    
    # DroppedItem + DroppedItemManager (lines 8790-9178)
    content = extract_range(lines, 8790, 9178)
    content = strip_script_tags(content)
    write_file('js/entities/dropped-items.js', content)
    
    # AmbientParticles (lines 9180-9341)
    content = extract_range(lines, 9180, 9341)
    content = strip_script_tags(content)
    write_file('js/entities/ambient-particles.js', content)
    
    # Player (lines 9348-9801)
    content = extract_range(lines, 9348, 9801)
    content = strip_script_tags(content)
    write_file('js/entities/player.js', content)
    
    # TouchController (lines 9809-9990)
    content = extract_range(lines, 9809, 9990)
    content = strip_script_tags(content)
    write_file('js/input/touch-controller.js', content)
    
    # Renderer (lines 10410-11073)
    content = extract_range(lines, 10410, 11073)
    content = strip_script_tags(content)
    write_file('js/engine/renderer.js', content)
    
    # CraftingSystem (lines 11080-11254)
    content = extract_range(lines, 11080, 11254)
    content = strip_script_tags(content)
    write_file('js/ui/crafting-ui.js', content)
    
    # UIFlushScheduler + QualityManager (lines 11258-11355)
    content = extract_range(lines, 11258, 11355)
    content = strip_script_tags(content)
    # Also get QualityManager
    content2 = extract_range(lines, 11356, 12140)
    content2 = strip_script_tags(content2)
    write_file('js/systems/quality.js', content + '\n\n' + content2)
    
    # UIManager (lines 12143-12256)
    # Actually UIManager is bigger, let me check...
    content = extract_range(lines, 9995, 11076)
    content = strip_script_tags(content)
    # This range likely covers WeatherCanvasFX and Renderer - let me use original block
    
    # UIManager (extract the actual class)
    # Search for UIManager class in original
    uim_start = None
    uim_end = None
    for i, line in enumerate(lines, 1):
        if 'class UIManager' in line:
            # Find script block start
            j = i - 1
            while j > 0 and '<script' not in lines[j-1]:
                j -= 1
            uim_start = j
        if uim_start and 'Object.assign(window.TU, { UIManager' in line:
            uim_end = i + 2
            break
    
    if uim_start and uim_end:
        content = extract_range(lines, uim_start, uim_end)
        content = strip_script_tags(content)
        write_file('js/ui/ui-manager.js', content)
    
    # Minimap
    mm_start = None
    mm_end = None
    for i, line in enumerate(lines, 1):
        if 'class Minimap' in line:
            j = i - 1
            while j > 0 and '<script' not in lines[j-1]:
                j -= 1
            mm_start = j
        if mm_start and 'Object.assign(window.TU, { Minimap' in line:
            mm_end = i + 2
            break
    
    if mm_start and mm_end:
        content = extract_range(lines, mm_start, mm_end)
        content = strip_script_tags(content)
        write_file('js/ui/minimap.js', content)
    
    # InventoryUI
    inv_start = None
    inv_end = None
    for i, line in enumerate(lines, 1):
        if 'class InventoryUI' in line:
            j = i - 1
            while j > 0 and '<script' not in lines[j-1]:
                j -= 1
            inv_start = j
        if inv_start and 'Object.assign(window.TU, { InventoryUI' in line:
            inv_end = i + 2
            break
    
    if inv_start and inv_end:
        content = extract_range(lines, inv_start, inv_end)
        content = strip_script_tags(content)
        write_file('js/ui/inventory-ui.js', content)
    
    # InputManager
    im_start = None
    im_end = None
    for i, line in enumerate(lines, 1):
        if 'class InputManager' in line:
            j = i - 1
            while j > 0 and '<script' not in lines[j-1]:
                j -= 1
            im_start = j
        if im_start and 'Object.assign(window.TU, { InputManager' in line:
            im_end = i + 2
            break
    
    if im_start and im_end:
        content = extract_range(lines, im_start, im_end)
        content = strip_script_tags(content)
        write_file('js/input/input-manager.js', content)
    
    # InventorySystem
    isys_start = None
    isys_end = None
    for i, line in enumerate(lines, 1):
        if 'class InventorySystem' in line:
            j = i - 1
            while j > 0 and '<script' not in lines[j-1]:
                j -= 1
            isys_start = j
        if isys_start and 'Object.assign(window.TU, { InventorySystem' in line:
            isys_end = i + 2
            break
    
    if isys_start and isys_end:
        content = extract_range(lines, isys_start, isys_end)
        content = strip_script_tags(content)
        write_file('js/systems/inventory.js', content)
    
    # Game class (lines 13512-14498)
    content = extract_range(lines, 13511, 14500)
    content = strip_script_tags(content)
    write_file('js/engine/game.js', content)
    
    # All patch layers (lines 14500-24438) - keep as consolidated patches
    content = extract_range(lines, 14500, 24438)
    content = strip_script_tags(content)
    write_file('js/engine/patches.js', '// Consolidated patch layers (monkey-patches, weather, biomes, structures, workers, etc.)\n// These patches override/extend the base classes defined above.\n// In a future refactoring pass, these should be merged into their respective class definitions.\n\n' + content)
    
    # Bootstrap (lines 24440-24473)
    content = extract_range(lines, 24443, 24473)
    content = strip_script_tags(content)
    write_file('js/boot/boot.js', content)
    
    # Runtime optimization patch (lines 24475-24498)
    content = extract_range(lines, 24475, 24498)
    content = strip_script_tags(content)
    write_file('js/boot/runtime-patches.js', content)
    
    # Final SpreadLight patch (lines 24499-24601)
    content = extract_range(lines, 24499, 24601)
    content = strip_script_tags(content)
    write_file('js/engine/lighting-final.js', content)
    
    # Health check (lines 24603-24669)
    content = extract_range(lines, 24604, 24669)
    content = strip_script_tags(content)
    write_file('js/boot/health-check.js', content)
    
    # ========== BUILD NEW INDEX.HTML ==========
    # Extract body HTML (lines 2685-3130 approximately)
    body_html = extract_range(lines, 2685, 3130)
    # Clean up script tags within body
    body_html = re.sub(r'\s*<script[^>]*>.*?</script>\s*', '\n', body_html, flags=re.DOTALL)
    
    script_order = [
        'js/core/defensive.js',
        'js/core/event-manager.js',
        'js/performance/particle-pool.js',
        'js/performance/perf-monitor-bridge.js',
        'js/performance/object-pool.js',
        'js/core/aliases.js',
        'js/boot/loading-particles.js',
        'js/core/utils.js',
        'js/systems/settings.js',
        'js/ui/toast.js',
        'js/systems/fullscreen.js',
        'js/systems/audio.js',
        'js/systems/save.js',
        'js/ui/ux-wiring.js',
        'js/core/constants.js',
        'js/engine/noise.js',
        'js/engine/texture-generator.js',
        'js/engine/structures.js',
        'js/engine/world-generator.js',
        'js/entities/particle-system.js',
        'js/entities/dropped-items.js',
        'js/entities/ambient-particles.js',
        'js/entities/player.js',
        'js/input/touch-controller.js',
        'js/engine/renderer.js',
        'js/ui/crafting-ui.js',
        'js/systems/quality.js',
        'js/ui/ui-manager.js',
        'js/ui/minimap.js',
        'js/ui/inventory-ui.js',
        'js/input/input-manager.js',
        'js/systems/inventory.js',
        'js/engine/game.js',
        'js/engine/patches.js',
        'js/engine/lighting-final.js',
        'js/boot/boot.js',
        'js/boot/runtime-patches.js',
        'js/boot/health-check.js',
    ]
    
    script_tags = '\n'.join(f'    <script src="{s}"></script>' for s in script_order)
    
    new_index = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="utf-8" />
    <meta name="description" content="Terraria Ultra - Aesthetic Edition - A beautiful 2D sandbox game" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
    <meta name="apple-mobile-web-app-capable" content="yes" />
    <meta name="mobile-web-app-capable" content="yes" />
    <meta name="theme-color" content="#1a1a2e" />
    <meta name="color-scheme" content="dark" />
    <title>Terraria Ultra - Aesthetic Edition</title>

    <!-- Modular CSS -->
    <link rel="stylesheet" href="css/all.css" />

    <!-- Pre-body: Defensive infrastructure (must load before body scripts) -->
    <script src="js/core/defensive.js"></script>
    <script src="js/core/event-manager.js"></script>
    <script src="js/performance/particle-pool.js"></script>
    <script src="js/performance/perf-monitor-bridge.js"></script>
</head>
<body>
    <canvas id="game"></canvas>
    <div id="ambient-particles"></div>

    <!-- Loading screen -->
    <div id="loading">
        <div class="loading-particles"></div>
        <div class="loading-content">
            <h1>TERRARIA ULTRA</h1>
            <p class="subtitle">Aesthetic Edition</p>
            <div class="progress" role="progressbar" aria-valuenow="0" aria-valuemin="0" aria-valuemax="100">
                <div class="progress-fill" id="load-progress"></div>
            </div>
            <div class="status" id="load-status" aria-live="polite">Initializing...</div>
        </div>
    </div>

    <!-- Rotate hint -->
    <div id="rotate-hint">
        <div class="icon">📱</div>
        <p>Please rotate to landscape for best experience</p>
    </div>

    <!-- Crafting overlay -->
    <div id="crafting-overlay">
        <div id="crafting-panel">
            <div class="close-btn" id="craft-close">✕</div>
            <div class="craft-list-container">
                <div class="craft-header"><span>🔨 Craft</span></div>
                <div class="craft-grid" id="craft-grid"></div>
            </div>
            <div class="craft-details">
                <div class="preview-box" id="craft-preview"></div>
                <div class="item-title" id="craft-title">Select item</div>
                <div class="item-desc" id="craft-desc">Click an item from the list</div>
                <div class="ingredients-list" id="craft-ingredients"></div>
                <button class="craft-btn" disabled id="craft-action-btn">Craft</button>
            </div>
        </div>
    </div>

    <!-- Inventory overlay -->
    <div aria-hidden="true" id="inventory-overlay">
        <div aria-label="Inventory" id="inventory-panel" role="dialog">
            <div class="inv-close-btn" id="inv-close" title="Close (Esc)">✕</div>
            <div class="inv-left">
                <div class="inv-topbar">
                    <div class="inv-title">🎒 Inventory</div>
                    <div class="inv-capacity">
                        <span class="inv-capacity-text" id="inv-capacity-text">0/36</span>
                        <div class="inv-capacity-bar"><div class="fill" id="inv-capacity-fill"></div></div>
                    </div>
                </div>
                <div class="inv-section">
                    <div class="inv-section-label">Hotbar <span style="opacity:.6">(1-9)</span></div>
                    <div class="inv-grid" id="inv-hotbar-grid"></div>
                </div>
                <div class="inv-section">
                    <div class="inv-section-label">Backpack</div>
                    <div class="inv-grid" id="inv-backpack-grid"></div>
                </div>
            </div>
            <div class="inv-right">
                <div class="inv-preview-box" id="inv-preview"></div>
                <div class="inv-item-name" id="inv-item-name">None selected</div>
                <div class="inv-item-meta" id="inv-item-meta"></div>
                <div class="inv-item-desc" id="inv-item-desc">Click a slot to view, or drag to swap.</div>
                <div class="inv-action-row">
                    <button class="inv-btn primary" id="inv-sort">🧹 Sort</button>
                    <button class="inv-btn" id="inv-to-hotbar">↔ To Hotbar</button>
                    <button class="inv-btn" id="inv-put-back">↩ Put Back</button>
                    <button class="inv-btn danger" id="inv-drop">🗑 Drop</button>
                </div>
                <div class="inv-hints">
                    <div><kbd>LMB</kbd> Pick/Place <kbd>RMB</kbd> Split/Place 1</div>
                    <div><kbd>Shift</kbd>+<kbd>Click</kbd> Quick Move <kbd>B</kbd>/<kbd>I</kbd> Open <kbd>Esc</kbd> Close</div>
                </div>
            </div>
        </div>
        <div aria-hidden="true" id="inv-held"></div>
    </div>

    <!-- Pause overlay -->
    <div aria-hidden="true" class="ux-overlay" id="pause-overlay">
        <div class="ux-panel" role="dialog" aria-label="Paused">
            <div class="ux-title">
                <h2>⏸ Paused</h2>
                <button aria-label="Close" class="ux-close" id="pause-close">✕</button>
            </div>
            <div class="ux-grid">
                <div class="ux-row">
                    <label><b>Info</b><small>Game paused. You can still adjust settings.</small></label>
                    <span></span>
                </div>
            </div>
            <div class="ux-actions">
                <button class="ux-action" id="pause-newworld">🧹 New World</button>
                <button class="ux-action" id="pause-save">💾 Save</button>
                <button class="ux-action" id="pause-fullscreen">🖥 Fullscreen</button>
                <button class="ux-action primary" id="pause-resume">▶ Resume</button>
            </div>
        </div>
    </div>

    <!-- Settings overlay -->
    <div aria-hidden="true" class="ux-overlay" id="settings-overlay">
        <div class="ux-panel" role="dialog" aria-label="Settings">
            <div class="ux-title">
                <h2>⚙️ Settings</h2>
                <button aria-label="Close" class="ux-close" id="settings-close">✕</button>
            </div>
            <div class="ux-grid">
                <div class="ux-row"><label>Resolution<small>Lower = better FPS on low-end devices.</small></label>
                    <select id="opt-dpr"><option value="1">Low (1x)</option><option value="1.5">Balanced (1.5x)</option><option value="2">HD (2x)</option></select></div>
                <div class="ux-row"><label>Particles<small>Disable to reduce lag.</small></label>
                    <select id="opt-particles"><option value="1">On</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Ambient FX<small>Fireflies/background particles.</small></label>
                    <select id="opt-ambient"><option value="1">On</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Background Mountains</label>
                    <select id="opt-bgmountains"><option value="1">On</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Post-Processing<small>Bloom/color/vignette.</small></label>
                    <select id="opt-postfx"><option value="2">Ultra</option><option value="1">Light</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Minimap</label>
                    <select id="opt-minimap"><option value="1">On</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Aim Assist</label>
                    <select id="opt-aimassist"><option value="1">On</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Vibration</label>
                    <select id="opt-vibration"><option value="1">On</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Auto Quality</label>
                    <select id="opt-autoquality"><option value="1">On</option><option value="0">Off</option></select></div>
                <div class="ux-row"><label>Show FPS</label>
                    <select id="opt-showfps"><option value="0">Off</option><option value="1">On</option></select></div>
                <div class="ux-row"><label>Camera Smooth <span class="ux-val" id="val-camsmooth"></span></label>
                    <input id="opt-camsmooth" max="18" min="3" step="1" type="range" /></div>
                <div class="ux-row"><label>Look Ahead <span class="ux-val" id="val-lookahead"></span></label>
                    <input id="opt-lookahead" max="150" min="0" step="5" type="range" /></div>
                <div class="ux-row"><label>Place Speed <span class="ux-val" id="val-placeinterval"></span></label>
                    <input id="opt-placeinterval" max="160" min="40" step="5" type="range" /></div>
                <div class="ux-row"><label>Joystick Size <span class="ux-val" id="val-joy"></span></label>
                    <input id="opt-joy" max="190" min="110" step="5" type="range" /></div>
                <div class="ux-row"><label>Button Size <span class="ux-val" id="val-btn"></span></label>
                    <input id="opt-btn" max="92" min="58" step="2" type="range" /></div>
                <div class="ux-row"><label>SFX Volume <span class="ux-val" id="val-sfx"></span></label>
                    <input id="opt-sfx" max="100" min="0" step="1" type="range" /></div>
                <div class="ux-row"><label>Reduced Motion</label>
                    <select id="opt-reduce-motion"><option value="0">Off</option><option value="1">On</option></select></div>
            </div>
            <div class="ux-actions">
                <button class="ux-action" id="settings-reset">↩ Reset</button>
                <button class="ux-action" id="settings-clear-save">🗑 Delete Save</button>
                <button class="ux-action primary" id="settings-apply">✅ Apply</button>
            </div>
        </div>
    </div>

    <!-- Help overlay -->
    <div aria-hidden="true" class="ux-overlay" id="help-overlay">
        <div class="ux-panel" role="dialog" aria-label="Help">
            <div class="ux-title">
                <h2>❔ Controls</h2>
                <button aria-label="Close" class="ux-close" id="help-close">✕</button>
            </div>
            <div class="ux-grid">
                <div class="ux-row help-desktop"><label><b>Keyboard/Mouse</b>
                    <small><span class="highlight">A/D</span> Move, <span class="highlight">W/Space</span> Jump, <span class="highlight">Shift</span> Sprint<br/>
                    <span class="highlight">LMB</span> Mine, <span class="highlight">RMB</span> Place, <span class="highlight">1-9</span> Switch<br/>
                    <span class="highlight">E</span> Craft, <span class="highlight">Esc</span> Pause</small></label><span></span></div>
                <div class="ux-row help-mobile"><label><b>Touch</b>
                    <small>Left joystick to move; Right buttons: Jump/Mine/Place<br/>
                    Drag to aim; Push joystick fully for sprint</small></label><span></span></div>
                <div class="ux-row"><label><b>Minimap</b><small>Click to expand/collapse.</small></label><span></span></div>
                <div class="ux-row"><label><b>Save</b><small>Use 💾 button or auto-save on background.</small></label><span></span></div>
            </div>
            <div class="ux-actions">
                <button class="ux-action" id="help-dontshow">✅ Don't show again</button>
                <button class="ux-action primary" id="help-ok">Got it</button>
            </div>
        </div>
    </div>

    <!-- Save prompt overlay -->
    <div aria-hidden="true" class="ux-overlay" id="save-prompt-overlay">
        <div class="ux-panel" role="dialog" aria-label="Save detected">
            <div class="ux-title">
                <h2>🗂 Save Detected</h2>
                <button aria-label="Close" class="ux-close" id="save-prompt-close">✕</button>
            </div>
            <div class="ux-grid">
                <div class="ux-row"><label>Continue your progress?<small>Continue: load save. New World: regenerate.</small></label><span></span></div>
            </div>
            <div class="ux-actions">
                <button class="ux-action" id="save-prompt-new">🌱 New World</button>
                <button class="ux-action primary" id="save-prompt-continue">▶ Continue</button>
            </div>
        </div>
    </div>

    <!-- Mobile craft toggle -->
    <button id="btn-craft-toggle" aria-label="Open Crafting (E)">⚒️</button>
    <button id="btn-bag-toggle" style="position:absolute;top:60%;right:10px" aria-label="Open Inventory (B/I)">🎒</button>

    <!-- UI layer -->
    <div id="ui">
        <div id="top-buttons">
            <button class="top-btn" id="btn-pause" title="Pause" aria-label="Pause (Esc/P)">⏸</button>
            <button class="top-btn" id="btn-settings" title="Settings" aria-label="Settings (O)">⚙️</button>
            <button class="top-btn" id="btn-save" title="Save" aria-label="Save (Ctrl+S)">💾</button>
            <button class="top-btn" id="btn-inventory" title="Inventory (B/I)" aria-label="Inventory (B/I)">🎒</button>
            <button class="top-btn" id="btn-help" title="Help" aria-label="Help (H)">❔</button>
        </div>
        <div id="toast-container" aria-live="polite"></div>
        <div id="hotbar"></div>
        <div aria-hidden="true" class="item-hint" id="item-hint"></div>
        <div id="stats">
            <div class="stat-bar"><span class="icon">💖</span>
                <div class="bar"><div class="fill" id="health-fill" style="width:100%"></div><span class="value" id="health-value">100/100</span></div></div>
            <div class="stat-bar"><span class="icon">💫</span>
                <div class="bar"><div class="fill" id="mana-fill" style="width:100%"></div><span class="value" id="mana-value">50/50</span></div></div>
        </div>
        <div id="minimap"><canvas id="minimap-canvas"></canvas></div>
        <div id="fps">60 FPS</div>
        <button id="fullscreen-btn" aria-label="Fullscreen (F)">⛶</button>
        <div id="time-display"><span id="time-icon">☀️</span> <span id="time-text">12:00</span></div>
        <div id="info">
            <span class="highlight">AD</span> Move |
            <span class="highlight">W/Space</span> Jump |
            <span class="highlight">LMB</span> Mine |
            <span class="highlight">RMB</span> Place |
            <span class="highlight">E</span> Craft |
            <span class="highlight">B</span> Inventory |
            <span class="highlight">1-9</span> Switch
        </div>
        <div aria-hidden="true" id="mining-bar">
            <div class="mb-top">
                <canvas class="mb-icon" height="18" id="mining-icon" width="18"></canvas>
                <div class="mb-name" id="mining-name">Mining...</div>
                <div class="mb-percent" id="mining-percent">0%</div>
            </div>
            <div class="mb-track"><div class="fill"></div></div>
        </div>
    </div>

    <!-- Mobile controls -->
    <div id="mobile-controls">
        <div class="joystick-container" id="joystick">
            <div class="joystick-base"></div>
            <div class="joystick-thumb" id="joystick-thumb"></div>
        </div>
        <div class="jump-container"><div class="action-btn jump" id="btn-jump">⬆️</div></div>
        <div class="action-buttons">
            <div class="action-row">
                <div class="action-btn mine" id="btn-mine">⛏️</div>
                <div class="action-btn place" id="btn-place">🧱</div>
            </div>
        </div>
    </div>

    <!-- Crosshair -->
    <div id="crosshair"></div>

    <!-- Application scripts -->
{script_tags}
</body>
</html>
'''
    
    write_file('index.html', new_index)
    
    print('\n=== v2 Extraction Complete ===')

if __name__ == '__main__':
    main()
