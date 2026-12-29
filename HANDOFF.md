# Handoff — Dec 29, 2026

## Branch state
- Fast-forward merged `origin/claude/loving-davinci-3nrart` into `main` (`05fe6d1..a48a92f`) and pushed.
- All 3D viewer templates, scripts, and generated pages are now on `main`.

## Latest work (Dec 29, 2026)

### 1. Backyard laser corroboration shots logged
All shots taken to outer faces of round objects (tree diameters measured ~3 ft up), recorded in `site/field-data.json` and summarized in `site/notes.md` (`## Dec 29, 2026 — Backyard laser corroboration shots`):

| Feature | Measurements | Check / solved position |
|---|---|---|
| **House `C → D` (SW corner)** | `52 ft 4 in` | Survey `52.46 ft` (`−1.5 in`) |
| **Septic access pipe (`white_pipe`, 18 in diam)** | `A = 59 ft 6¾ in`, `C = 76 ft 9 in`, `F1 = 41.1 ft` (Oct) | Shifted **0.93 ft** to `local (−41.46, 43.90)` / `site (140.92, 124.79)`; residuals `A +0.07`, `C −0.06`, `F1 −0.02 ft` |
| **Well (18 in diam)** | From pipe `54 ft 4½ in` (`55.88 ft` c/c); north fence `13 ft 3 in`; west fence `25 ft 6½ in`; NW fence corner `30 ft 2 in` | vs 1991 plat model: pipe→well `+0.99 ft`, north `14.0` vs `12.0 ft`, west `26.3` vs `28.0 ft`, NW corner `30.9` vs `32.6 ft` |
| **Deck tree (50.5 in diam)** | `C = 17 ft 8 in`, `D = 34 ft 3 in` | `local (−0.1, −41.3)` / survey `(s = 126.3, t = 49.0)` (residuals `0.0, 0.0 ft`) |
| **Backyard double oak — Oak 1 (48 in diam)** | `A = 55 ft 2 in`, `C = 54 ft 10 in`, pipe `56 ft 4¾ in`, well `68 ft 11¾ in`, west fence `64 ft 7 in`, north fence `64 ft 8 in` | 4-shot LSQ: `local (−56.33, −12.44)`; residuals `A +0.52`, `C +0.22`, `pipe −0.87`, `well +0.91 ft` |
| **Backyard double oak — Oak 2 (41 in diam)** | `2 ft 1 in` face-to-face gap from Oak 1 toward NW fence corner | `local (−60.1, −8.1)` (`5.79 ft` c/c from Oak 1) |
| **NW cross-fence & double gate** | `1 ft` east of `A`, length `48 ft 10¼ in`; gate `11 ft 4½ in` from house to `25 ft 7½ in` from north fence | `F1–F2` line gives `49.38 ft` (`−0.52 ft`); septic-truck double gate opening `11 ft 10¼ in` (~`5 ft 11 in` per leaf) |

### 2. Solver and 3D render updates
- `tools/solve_field.py`:
  - Added `diam_in` radius offset support (`r = diam_in / 24`) for `white_pipe` (`18 in` → `r = 0.75 ft`).
  - Added `from_site()` inverse helper to tie survey points (`D = HOUSE[1]`, `WELL`, `PARCEL[2]`) into the local frame.
  - Solves and writes `deck_tree`, `backyard_oak_1`, and `backyard_oak_2` into `site/field-points.json`.
- `tools/plan3d.py`:
  - Passes all **5 surveyed trunks** (`big_oak`, `big_oak_2`, `deck_tree`, `backyard_oak_1`, `backyard_oak_2`) with measured diameters (`trunk_radius * 2 * FT`, falling back to `0.61 m` for `big_oak_2`) into `canopy.for_viewer(..., trunks=oak_trunks)`.
- Re-ran:
  - `uv run tools/solve_field.py`
  - `uv run tools/plan3d.py` → `site/plan3d.obj`, `site/plan3d.html`
  - `uv run tools/plan3d.py --focus` → `site/shed3d.obj`, `site/shed3d.html`
- **Three.js `0.128.0` + `OrbitControls.js` are currently inlined** into `site/plan3d.html`, `site/shed3d.html`, and `site/plan3d-a2.html` (no `cdn.jsdelivr.net` dependency) so they work offline and inside sandboxed preview panes.

## Open items / next steps for CLI session
- **True mouse capture (Pointer Lock):** Open `site/plan3d.html` directly in Chrome/Firefox/Edge (`file://.../site/plan3d.html`). The code already calls `canvas.requestPointerLock()` in Fly/Walk modes; only sandboxed iframes block it.
- **Keep Three.js offline permanently (optional):** `tools/plan3d_viewer.html` still has the two `cdn.jsdelivr.net` `<script>` tags, so the next `uv run tools/plan3d.py` will revert to CDN tags unless `three.min.js` and `OrbitControls.js` are vendored into `tools/vendor/` and inlined by `plan3d.py`.
- **Not yet drawn in 3D:** The NW cross-fence and `11 ft 10¼ in` septic-truck double gate (measurements are in `site/field-data.json` under `s_cross_fence` and in `site/notes.md`).
- **Site A2 page:** `site/plan3d-a2.html` has Three.js inlined, but was not regenerated with the new `deck_tree` / `backyard_oak_*` solves.
- **Published Claude.ai artifacts** (if you still use them) are separate copies and must be republished manually after changes.
