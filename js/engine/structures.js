        (() => {
            const TU = window.TU = window.TU || {};
            const LS_KEY = 'TU_STRUCTURES_JSON';
            const LIMITS = Object.freeze({ MAX_W: 96, MAX_H: 96, MAX_CELLS: 4096, MAX_DESC: 256, MAX_CONN: 16 });

            const isObj = (v) => v && typeof v === 'object' && !Array.isArray(v);
            const clamp01 = (n) => (n < 0 ? 0 : (n > 1 ? 1 : n));
            const clampI = (n, lo, hi) => (n < lo ? lo : (n > hi ? hi : n)) | 0;
            const asNum = (v, d = 0) => (typeof v === 'number' && Number.isFinite(v) ? v : d);
            const asStr = (v, d = '') => (typeof v === 'string' ? v : d);

            function resolveBlockId(v) {
                if (typeof v === 'number' && Number.isFinite(v)) return clampI(v, 0, 255);
                if (typeof v === 'string') {
                    const k = v.trim();
                    if (!k || k === 'KEEP' || k === 'NULL' || k === 'null') return null;
                    if (typeof BLOCK === 'object' && k in BLOCK) return BLOCK[k];
                }
                return null;
            }
            function resolveWallId(v) {
                if (v === null || v === undefined) return null;
                if (typeof v === 'number' && Number.isFinite(v)) return clampI(v, 0, 255);
                if (typeof v === 'string') {
                    const s = v.trim();
                    if (!s) return null;
                    const n = Number(s);
                    if (Number.isFinite(n)) return clampI(n, 0, 255);
                }
                return null;
            }
            function dirVec(dir) {
                switch (dir) {
                    case 'left': return [-1, 0];
                    case 'right': return [1, 0];
                    case 'up': return [0, -1];
                    case 'down': return [0, 1];
                    default: return [0, 0];
                }
            }

            function normalizeDescriptor(raw, idx) {
                if (!isObj(raw)) return null;

                const id = asStr(raw.id, `desc_${idx}`).slice(0, 64);
                const tags = Array.isArray(raw.tags) ? raw.tags.map(t => asStr(t, '')).filter(Boolean).slice(0, 16) : [];
                const weight = Math.max(0.0001, asNum(raw.weight, 1));

                let depth = [0, 1];
                if (Array.isArray(raw.depth) && raw.depth.length >= 2) {
                    const a = clamp01(asNum(raw.depth[0], 0));
                    const b = clamp01(asNum(raw.depth[1], 1));
                    depth = a <= b ? [a, b] : [b, a];
                }

                const placement = isObj(raw.placement) ? raw.placement : {};
                const mode = placement.mode === 'surface' ? 'surface' : 'underground';
                const minSolidRatio = clamp01(asNum(placement.minSolidRatio, mode === 'underground' ? 0.5 : 0.0));
                const defaultWall = clampI(asNum(placement.defaultWall, 0), 0, 255);

                let anchor = [0.5, 0.5];
                if (Array.isArray(raw.anchor) && raw.anchor.length >= 2) {
                    anchor = [clamp01(asNum(raw.anchor[0], 0.5)), clamp01(asNum(raw.anchor[1], 0.5))];
                }

                const pat = Array.isArray(raw.pattern) ? raw.pattern.map(s => String(s).replace(/\r/g, '')) : [];
                if (!pat.length) return null;

                const h = pat.length;
                let w = 0;
                for (let i = 0; i < pat.length; i++) w = Math.max(w, pat[i].length);

                if (w <= 0 || h <= 0) return null;
                if (w > LIMITS.MAX_W || h > LIMITS.MAX_H) return null;
                if (w * h > LIMITS.MAX_CELLS) return null;

                const grid = pat.map(line => line.padEnd(w, ' '));

                const legendRaw = isObj(raw.legend) ? raw.legend : {};
                const legend = Object.create(null);
                for (const k in legendRaw) {
                    if (!k || k.length !== 1) continue;
                    const v = legendRaw[k];
                    if (!isObj(v)) continue;

                    const tile = resolveBlockId(v.tile);
                    const wall = resolveWallId(v.wall);
                    const replace = (v.replace === 'solid' || v.replace === 'air' || v.replace === 'any') ? v.replace : 'any';
                    const chance = clamp01(asNum(v.chance, 1));

                    // tile === null → KEEP（跳过写入 tile）
                    legend[k] = { tile, wall, replace, chance };
                }

                const connectors = [];
                if (Array.isArray(raw.connectors)) {
                    for (let i = 0; i < raw.connectors.length && connectors.length < LIMITS.MAX_CONN; i++) {
                        const c = raw.connectors[i];
                        if (!isObj(c)) continue;
                        const x = clampI(asNum(c.x, 0), 0, w - 1);
                        const y = clampI(asNum(c.y, 0), 0, h - 1);
                        const dir = asStr(c.dir, 'right');
                        const len = clampI(asNum(c.len, 10), 1, 64);
                        const carve = !!c.carve;
                        const wall = resolveWallId(c.wall);
                        connectors.push({ x, y, dir, len, carve, wall });
                    }
                }

                return { id, tags, weight, depth, placement: { mode, minSolidRatio, defaultWall }, anchor, w, h, grid, legend, connectors };
            }

            class StructureLibrary {
                constructor() {
                    this._descs = [];
                    this._loaded = false;
                    this._lastError = '';
                }
                count() { return this._descs.length; }
                lastError() { return this._lastError; }

                clear() {
                    this._descs.length = 0;
                    this._loaded = true;
                    this._lastError = '';
                }

                loadFromArray(arr, { replace = false } = {}) {
                    if (!Array.isArray(arr)) return { ok: false, added: 0, error: 'not_array' };
                    if (replace) this._descs.length = 0;

                    let added = 0;
                    for (let i = 0; i < arr.length && this._descs.length < LIMITS.MAX_DESC; i++) {
                        const desc = normalizeDescriptor(arr[i], i);
                        if (!desc) continue;
                        this._descs.push(desc);
                        added++;
                    }
                    this._loaded = true;
                    this._lastError = '';
                    return { ok: true, added };
                }

                loadFromJSON(json, { replace = false } = {}) {
                    try {
                        const arr = typeof json === 'string' ? JSON.parse(json) : json;
                        return this.loadFromArray(arr, { replace });
                    } catch (e) {
                        this._lastError = String(e && e.message ? e.message : e);
                        return { ok: false, added: 0, error: this._lastError };
                    }
                }

                ensureLoaded() {
                    if (this._loaded) return;

                    // 1) localStorage 覆盖
                    const ls = (() => { try { return localStorage.getItem(LS_KEY); } catch { return null; } })();
                    if (ls) {
                        const r = this.loadFromJSON(ls, { replace: true });
                        if (r.ok && this._descs.length) { this._loaded = true; return; }
                    }

                    // 2) 内嵌 JSON（默认库）
                    const el = document.getElementById('tu-structures-json');
                    if (el && el.textContent) {
                        const r = this.loadFromJSON(el.textContent, { replace: true });
                        if (r.ok) { this._loaded = true; return; }
                    }

                    // 3) 兜底：空库
                    this._loaded = true;
                }

                // tags: string | string[]
                pick(depthNorm, tags) {
                    this.ensureLoaded();
                    if (!this._descs.length) return null;

                    const dn = clamp01(asNum(depthNorm, 0.5));
                    const tagList = Array.isArray(tags) ? tags : (tags ? [tags] : []);
                    const filtered = [];

                    for (let i = 0; i < this._descs.length; i++) {
                        const d = this._descs[i];
                        if (dn < d.depth[0] || dn > d.depth[1]) continue;
                        if (tagList.length) {
                            let ok = false;
                            for (let t = 0; t < tagList.length; t++) {
                                if (d.tags.includes(tagList[t])) { ok = true; break; }
                            }
                            if (!ok) continue;
                        }
                        filtered.push(d);
                    }
                    if (!filtered.length) return null;

                    let total = 0;
                    for (let i = 0; i < filtered.length; i++) total += filtered[i].weight;

                    let r = Math.random() * total;
                    for (let i = 0; i < filtered.length; i++) {
                        r -= filtered[i].weight;
                        if (r <= 0) return filtered[i];
                    }
                    return filtered[filtered.length - 1];
                }

                exportJSON() {
                    // 仅导出可序列化的“原型信息”（pattern/grid 会被保留为数组）
                    this.ensureLoaded();
                    return JSON.stringify(this._descs.map(d => ({
                        id: d.id, tags: d.tags, weight: d.weight, depth: d.depth,
                        anchor: d.anchor, placement: d.placement,
                        pattern: d.grid, legend: d.legend, connectors: d.connectors
                    })), null, 2);
                }
            }

            TU.Structures = TU.Structures || new StructureLibrary();

            // 便捷 API：开发者可在控制台/自定义 UI 中调用
            TU.loadStructureJSON = (jsonString) => {
                try { localStorage.setItem(LS_KEY, jsonString); } catch { }
                const r = TU.Structures.loadFromJSON(jsonString, { replace: true });
                return r;
            };
            TU.clearStructureJSON = () => { try { localStorage.removeItem(LS_KEY); } catch { } TU.Structures.clear(); TU.Structures.ensureLoaded(); };

            // 提前加载一次（避免首次生成时 parse 卡顿）
            try { TU.Structures.ensureLoaded(); } catch { }
