# shed-design

Planning for improvements at a house in southwest Austin, in Travis County outside the city
limits:
- a large metal building at "site A" on the north strip along the US-290 fence: a 30 × 30 kit on 14 ft
  legs, for boat storage again (owner, Dec 26 2026; 11 ft from Dec 2) on a 5 in concrete slab dug into its high side, so its doors are at grade; parallel to
  the house's north wall (~9° off square to the line, 23.6 ft inside it at the porch's NE corner), two
  roll-ups (a 12 × 12 for a boat in the south bay, a 10 × 9) and a walk door in its east gable end, facing the house, under a 10 ft open porch on the
  same slab (a gable-end extension), with 15 ft of open lawn past the porch, placed where it costs least
  (owner, Dec 2 2026: "west" that morning was a slip for east; `shed_cost.py --place`, `A_CENTER` and
  `A_DOORS` in `tools/envelope_plan.py`). A boat backs straight in from Candelaria and drives out forward (`tools/boat_tow.py`). The old
  boat plan (doors south, turned 22.5°, Oct 25 – Dec 2) and the
  site A2 study (Nov 29) are dropped: too expensive and too risky (owner, Dec 2 2026). Site B was dropped Oct 18.
  The 1971 deed restrictions (Granada Hills Amended; notes, "The deed restrictions") allow only one dwelling
  with an attached garage or carport, so a detached building needs an attorney's read first;
- traffic-noise and visual screening: window upgrades for noise; no new wall on the north line (dropped Nov 15 2026:
  ~$30k for ~2 dB; `tools/fence_noise.py`), and no fence past the 45 ft front building line (deed restrictions, sec. 3);
- a garage-to-kitchen conversion;
- the drive, redesigned from scratch (Oct 18 2026): loop D, a forecourt with a porte-cochère, the
  service drive and north court, and the shop lane to a court in front of building A's porch. It comes
  much later: the building
  and the way in for the mower come first, and the drive is out of every budget for now, though it stays
  in the renders (owner, Oct 24 2026).

## Start here

- **Read `site/plan.md` first.** It's the whole plan in one place: the four projects, the
  order of work, open decisions and measurements still needed. Update it when a decision
  changes.
- **`site/notes.md` is the running record** behind the plan: measured facts, dated
  decisions, constraints and open questions. Add new facts and decisions there as dated
  sections, and correct earlier text when it's superseded.
- `site/measurements.md` and `site/measurements.csv` hold the field shot list and the tape
  baseline.
- `site/building-a-groundwork.md` is building A's groundwork, step by step: the add-on's power line
  (the house has two services: the add-on on the NW pole's meter, the original house on a meter on its south wall) moved round it, and the slab's rock base (parts lists; all hired out under a general contractor since Dec 2 2026, so it's the scope to hand them).
- The maps in `site/*.png` are rendered by the scripts in `tools/`. Don't edit the maps by
  hand.
- **The garage-to-kitchen conversion lives in the private repo
  `smprather/kitchen-garage-renovation`**: its measurements, layout and notes. Here, keep only
  what ties it to the site: parking moves out front first, and the septic capacity question.

## Private files: `smprather/shed-design-private`

Everything that can't be public lives in the private repo (Git LFS): the survey plat, closing
and title papers, the neighbors' City plan sets, and the raw site photos and screenshots.
- **Attach it at the start of a session** (add_repo), next to this repo at
  `/home/user/shed-design-private`.
- Its README indexes the folders: `property/`, `photos/<date>/`, `screenshots/`,
  `granada-ridge/` and `reference/`.
- **Save new private material there as soon as it arrives:** photos and PDFs sent in chat,
  and data pulled that carries names. Use its `tools/push_private.sh SOURCE DEST`, which
  dedupes by content and cleans names.
  Floor plans and inside photos of the garage and kitchen go to
  `smprather/kitchen-garage-renovation` instead.
- Container files don't survive between sessions.

## Privacy: this repo is public

- Never commit the survey PDF, closing papers, or anything showing owners' or neighbors'
  names, signatures, lender details, tax values, exemptions or sale prices.
- Don't add screenshots that show neighbors' prices (e.g. Zillow).
- Keep model identifiers out of commits and files.

## Tools

Each script carries its dependencies inline (PEP 723). Run them from the repo root with
`uv run tools/<script>.py`.

| Script | Output |
|---|---|
| `site_plan.py` | `site/north-yard.png`; also the shared module (frames, survey, field features) |
| `measure_plan.py` | `site/measure-plan.png` (shot key for the worksheet) |
| `lot_plan.py` | `site/lot.png` (whole-lot overview) |
| `front_plan.py` | `site/front-yard.png` (the front of the drive: loop D's legs, the forecourt and the porte-cochère vs. the building line and the lidar trees, prints clearances); old-drive and tree shapes in `front_layout.py` |
| `drive_layout.py` | the drive system's shapes in survey (s, t) feet (lanes, forecourt, porte-cochère, courts, materials; the shop lane runs dead straight along the boat's line (`BOAT_LINE`) to a gravel court in front of building A's porch, `COURT_OUT` past it and `COURT_SIDE` wider each side; `layout(corners, shop=True, lane_pts=None)`, and `tow_plan.py` passes the boat plan's lane to the south doors, `SHOP_LANE_SOUTH_DOORS`); also building A's slab levels and porch (`SLAB_OVER_LOW`, over the SE corner's ground, `PORCH`, `PORCH_FALL`, `APPROACH`, the ramps at the roll-ups where the porch's edge stands over the lawn `RAMPS` and `ramp_runs`); shared by `drive_plan.py`, `front_plan.py`, `impervious_cover.py` and `plan3d.py` |
| `drive_plan.py` | `site/drives.png` (the whole drive over the aerial, with building A, its porch and the shop court), plus clearances to trunks and lines, grades, areas and impervious cover (printed tables; no budget while the drive is deferred) |
| `boat_tow.py` | `site/boat-tow.png`: the 22 ft boat backed into building A's south bay from Candelaria and driven out forward along `drive_layout.BOAT_LINE` (Dec 26 2026): swept areas with a person's margins, clearances to the door, porch legs, house, trees, septic pipe and well, hitch angles, grades, crowns overhead, what's off the drive and off today's concrete (printed tables; `--leave north` or `south`, `--truck hd`). Uses `tow_plan.py`'s rig and steering |
| `tow_plan.py` | the dropped boat plan's record (Oct 30 – Dec 2 2026): `site/tow-backyard.png` and `site/tow-paths.png`: a pickup towing the 22 ft boat in from the street, the left turn that lines it up on the boat door, the straight back-in, and the way out to the street, as swept areas with a person's margins (printed tables: lengths, hitch angles, clearances to the building, house, trees, well, septic pipe and lot lines, crowns over the boat, lawn crossed). The way out is found by an A* search over the rig's moves, keeping the boat out of the back-lawn oaks' crowns past their outer 6 ft (`--search`, a minute or a few), and kept in `EXITS` by building A's turn. It runs on the boat plan's site A (`envelope_plan.SITE_A_BOAT_SQUARE`, `A_TURN_BOAT`): square to the line (`--turn 0`) there's no way out; at 22.5° counter-clockwise (the default) one forward move fits; `--truck hd` for a 3/4-ton |
| `house_layout.py` | the house in 3D, a first pass (walls, roofs, porch, deck, chimney, known openings) in survey (s, t) feet; used by `plan3d.py` |
| `envelope_plan.py` | `site/envelope.png` (where a building fits); also building A's placement: `SITE_A`, parallel to the house (`house_rect(cx, cy, doors=)`, `HOUSE_DIR`) about `A_CENTER`, its doors in the `A_DOORS` ("east") gable end (Dec 2 2026), its corners listed as A's own frame's [NW, NE, SE, SW] (x along the door wall from its "SW" end, y into the building), which are the actual [SW, NW, NE, SE] (`A_AS_BUILT` maps them); its porch `SITE_A_PORCH` (`porch`) and the open lawn in front of it `SITE_A_FRONT` (`front_ground`, `A_APPROACH` ft out; no planting); the square layout of earlier that day (`A_X0`, `A_INSET`, `SITE_A_SQUARE`); the boat plan's `SITE_A_BOAT_SQUARE`, `A_TURN_BOAT` and `A_SHIFT_BOAT` for `tow_plan.py`; and site A2's `SITE_A2` (the dropped study) |
| `site_a2.py` | dropped with the boat plan (owner, Dec 2 2026), kept as the record: `site/site-a2.png` and printed tables for site A2 (Nov 29 2026, a study beside site A): building A square to the north line, doors facing Candelaria, behind the house's NW corner, slid east until its 30 × 24 ft truck apron meets the twin oak's no-dig rings and the building 5 ft from the eave (`envelope_plan.A2_X0`); clearances, levels, cost (shed_cost.py at A2), the boat lane's clearances (`drive_layout.BOAT_LANE`), the add-on's line rerouted round it (`A2_ROUTE`). Only if the septic moves to the front (`septic_layout.py`). `SHED_SITE=a2` in the environment makes every tool that takes building A's corners use A2 (`envelope_plan.SITE_A2`, its corners in A's frame); `SHED_SITE=a2 uv run tools/plan3d.py` writes `site/plan3d-a2.html`, published at https://claude.ai/artifact/6z5o974aqmwozyZeYNySnt |
| `site_b_plan.py` | `site/site-b.png` (site B, 23 × 43, dropped Oct 18) |
| `site_b_east.py` | `site/site-b-east.png`: a 30 × 30 at site B with its doors east (Nov 1 2026), placed on the oak's drip line and 10 ft west of it, each built up, at grade and dug in like site A (printed tables: clearances, sills, dig and fill, uphill approaches, cost via `shed_cost.site_quantities(corners=...)`). The answer: no |
| `solve_field.py` | `site/field-data.json` → `site/field-points.json` (trilateration, baselines) |
| `import_field.py EXPORT_DIR` | merges exported worksheet shots into `site/field-data.json` |
| `noise_model.py` | traffic-noise comparison of barrier options (printed table) |
| `fence_noise.py` | the north-line fence options on the rebuilt US-290 section: today's leaky 8 ft fence vs. sealed, 8 and 10 ft on the line, board-on-board vs. picket–MLV–picket; outdoor dB at the north wall and yard (ISO 9613-2 over the top in octave bands, each fence's transmission loss with its gaps; pinned to TxDOT's 64 dB(A)), indoor dB with window upgrades, and how much of each road shows from the ground floor, upstairs and the yard (printed tables; `--gaps`, `--main-db`, `--window-leak`, and `--sweep FROM:TO:STEP` for a wall's height; today's north and upstairs windows are thin-gap double-pane). It supersedes `noise_model.py`'s flat-road geometry |
| `us290_layout.py` | US-290's rebuilt cross-section in site ft (`HWY_*`: the eastbound frontage road off the aerial, the main lanes in a cut, the westbound frontage road up the bank), shared by `plan3d.py` and `fence_noise.py` |
| `cmu_cost.py` | DIY block-wall material takeoff (printed table) |
| `septic_layout.py` | a replacement septic system toward Candelaria, as a proposal (Nov 29 2026): the tanks (an aerobic unit) in the front lawn, subsurface drip zones in the front's south strip and the back lawn's south half, the sewer and pressure lines, as constants the 3D page draws; running it recomputes the open ground (clear of trunks, the drive, the deck, the back-line tree rows and the well's 100 ft, 5 ft in from the lot lines) and prints the areas against what the house needs at each soil loading rate (`--print-zones` for the outlines) |
| `a_groundwork.py` | `site/a-groundwork.png` and the numbers in `site/building-a-groundwork.md`: building A's and its porch's corners tied to the surveyed lines, the add-on's power line (from the NW pole's meter) in a new run behind it, if the locate finds the old one in the way (`ROUTE`, a pull box; clearances, bends; whether the old line, straight, clears the work), the building's feeder sharing its first leg and turning to the panel inside the back wall (`feeder_path`, `PANEL_AT`), the crushed-rock base under the slab and the porch, and the dug approach (strip, dig, base tons; `--base`, `--strip`, `--soil`), the swale's French drain along the north side and round the back wall to daylight, and the sprinklers from `site/irrigation-2017.json` against all of it (heads in the dig, crossings) |
| `irrigation_plan.py` | `site/irrigation-2017.json`: the sprinklers from the house's 2017 irrigation plan (the photo is private: `shed-design-private/property/irrigation-plan-2017.webp`), digitized by a projective fit on the lot's and house's corners: the back yard's rotor zones, the mainline, the valves, the controller and the rain sensor, in site ft (±5–10 ft; the plan is schematic) |
| `shed_cost.py` | turnkey budget for building A at site A, with a general contractor over everything and the small jobs once left to the owner hired out (Dec 26 2026: ~$117k; trade by trade ~$91k), the 30 × 30 × 14 kit and its 10 ft porch (its roof $8–14 a sq ft) on a 5 in slab dug into its high side, and the same slab balanced or built up for comparison (printed tables; the dig, rock, fill, graded slope, wall, stem walls, ramps and the dug approach (a dip across it, or a trench drain past `DIP_MAX`) from the lidar, the trees taken out (lidar canopy), construction access with no drive yet, power from the meter pole and the service line's reroute, closed-cell foam insulation; `--level`, `--soil`); `--place` prices every middle over the strip, parallel to the house, and slab level, under the keep-outs (10 ft from the line, the pipe, the well and the back line, `BACK_CLEAR`; 15 ft from the back-lawn oaks), measures the open ground past the porch's edge (`open_ground`: clear of oak trunks by `OAK_RING`, the pipe, the line and the house), and prints the cheapest at each depth of it (`APPROACHES`), then the pick with `envelope_plan.A_APPROACH` (15 ft) |
| `impervious_cover.py` | impervious cover now, and with the building (its porch and ramps too) and the new drive (gravel counted and not), vs. the limit (printed tables) |
| `fetch_terrain.py` | `site/terrain-lidar.json` (USGS 3DEP 1 m lidar resampled onto the 3D plan's 5 m grid); with `--out site/terrain-lidar-shed.json --spacing 1` (its docstring has the box), the 1 m patch round building A, which `plan3d.Terrain` blends in so every tool sees the finer ground there |
| `plan3d.py` | `site/plan3d.obj` and `site/plan3d.html` (a 3D viewer; template `tools/plan3d_viewer.html`) from `property_total_plan.jsonc` on the lidar terrain (`site/terrain-lidar.json`), plus septic conflict checks (printed table). The viewer draws building A on site A in detail (the plan: a 30 × 30 × 14 kit, parallel to the house, its ridge running back from a 12 × 12 roll-up (a 22 ft boat on its trailer in the bay), a 10 × 9 and a commercial walk door in its east gable end, facing the house, under a 10 ft open porch (its roof on legs along the eaves), painted burgundy with black trim and wainscot (`A_COLORS`), on a concrete slab dug into its high side (the terrain is cut, graded back 2:1 and drawn on 0.2 m squares there, `FOCUS_MESH`; the dug ground is its own caliche layer, `terrain_excavation`), with the porch's slab, the approach dug down to it at the north door (concrete ramps where its edge would stand over the lawn: none here), the open lawn in front left unplanted and the back-line planting dropped within `A_TREE_CLEAR` of it, the owner's S130 mower inside for scale), the house and the porte-cochère (`house_layout.py`), the drive's surfaces and curbs (`drive_layout.py`; the old drive and walk start hidden), Candelaria Dr's asphalt, US-290 rough (layer group "US-290 (rough)": the eastbound frontage road by our fence, its near edge off the aerial; the main lanes down in a cut; a grass bank rising to the westbound frontage road; barriers, lights and a wood pole line; levels from the owner and scaled from the upstairs photos, `HWY_*`; the ground beyond our north line lowered to its grade at the lidar grid's nodes), the septic access pipe (a white riser), a proposed replacement septic system (`septic_layout.py`: tanks, drip zones, lines; under Proposed), the back yard's sprinklers from `site/irrigation-2017.json` (pipes as bands on the ground, heads, valve boxes, the controller) and the house's new power run with building A's feeder, the pull box and the risers (from `a_groundwork.py`; layer group "Utilities"), the 45 ft front building line (a purple band, labeled), the US-290 fence as it stands (`FENCE_TRACE`, weathered grey, under Your lot) beside the proposed one on the line (under Proposed; dropped Nov 15 2026, kept for reference), with 1 ft contours over our lot and ~20 ft past its lines (`CONTOUR_PAD`), and "Building A", "The boat's line", "The garage" and two upstairs views (from the north face's windows 1 and 3, as in the owner's photos), and a Labels group in the layer list (building labels and the rest, each on its own box). The house's colors follow the owner's photo of the garage end (Nov 12 2026), and its details the yard photos (Nov 13: board-and-batten, the north face's stone line and band, gutters, the AC, the south overhang, the L deck and pergola; Nov 29: the main roof's north-south ridge with a gable end on the south and a cross gable on the front, the south face's windows, meter and second AC). The models are true to scale (no exaggeration slider) and there are no range poles. Trees on our lot are drawn in finer detail (lumpy crowns, trunks and limbs; the twin oak on its surveyed trunks). It has orbit, look-around, and Quake-style fly and walk modes (the mouse is captured to look, WASD moves; walking clamps to the surface under you and stops at walls), a slider for the north-line fence's height (6–10 ft; it's built at the spec's 8 ft and the viewer moves its top), and remembers the whole view panel (camera, mode, sliders, layers, selection) across reloads in the browser's storage. `--focus` writes `site/shed3d.obj` and `site/shed3d.html` instead: building A close up, cropped square to the back line from ~40 ft round its walls out past the lot's NW corner (`FOCUS_BOX`), its ground on 0.2 m squares round the cut and 0.5 m elsewhere, with a 2 ft grid (heavier every 10 ft), 1 ft contours of the cut ground (`ground_contours_1ft`, every 5 ft in `ground_contours_5ft`), and its own views and labels (orbit always turns round the building's middle; "The NW corner" looks along both fences), published at https://claude.ai/artifact/8JBtwHwc9gbG8wbeGaT5kJ (the whole site is at https://claude.ai/artifact/DnfinmkvF9EfmcC7nLYGRz). Trees standing where the building's cut, slab and aprons go, and 2 m round them, are taken out (cleared to build) |
| `render_view.py` | `site/backyard-bare.jpg` and `site/backyard-8yr.jpg` (static render of the back-yard view, with and without the planned trees; template `tools/render_view.html`; needs a Playwright Chromium: `uv run --with playwright playwright install chromium`, or `--chromium PATH`) |
| `sentinel_view.py` | `site/sentinel.png` (an older and the latest clear Sentinel-2 satellite scene, 10 m, with the lots and the back-yard sight lines; `--series` dates the retail lot's clearing) |
| `render_building_b.py` | `site/building-b-*.jpg` (stills of building B from `tools/building_b.html`, the 3D page with sliders for eave height and door size, also published at https://claude.ai/artifact/HkCoRoNiUNBYoisHaoPWPw; needs a Playwright Chromium) |
| `fetch_canopy.py` | `site/canopy-lidar.json` (tree heights from the 2017 USGS lidar point cloud, 1 m cells, masked to what's still green in the latest Sentinel-2 scene); used by `plan3d.py` and `render_view.py` |

**After new field measurements:**
1. Export the worksheet.
2. Run `import_field.py`.
3. Run `solve_field.py`.
4. Re-render `site_plan`, `envelope_plan` and `site_b_plan`. Re-render `measure_plan` and
   `lot_plan` too if the geometry moved.

## Field worksheet

The owner records measurements in a private Artifact:
https://claude.ai/artifact/H53VoemG3UgKtCruAP9Mz3 (database collection `shots`). To pull
the data:
1. Use the ArtifactData tool to list collection `shots` with an `out_dir`.
2. Run `uv run tools/import_field.py <that dir>`.

## Coordinate frames

- **Site frame** (`site_plan.py`): the aerial rotated 29° counter-clockwise, in feet.
  - +x is ESE toward Candelaria (the front).
  - +y is SSW, away from US-290.
  - Up on the maps is NNE.
- **Survey frame `st(s, t)`:** s runs back from the front line along the south line; t runs
  toward US-290. Bearings from the 1991 survey enter through `en_to_site`.
- **Measurement frame** (`solve_field.py`):
  - origin is A, the house's NW wall corner;
  - u runs along the north wall toward B (the NE corner);
  - v runs square off the wall toward the fence.

## Conventions

- Python with pathlib, rich-click for CLIs, polars for tables, uv for running scripts.
- Units are feet. Say whether a number was measured or read off the aerial, and give ±.
- Design to the surveyed line, not the fence. The US-290 fence wanders off the line.
- Twin oak north of the house:
  - no digging within 12 ft of either trunk;
  - stay outside the drip line where possible;
  - prune only July–January (oak wilt).
- Keep the septic tank, drainfield and pump-truck lane clear. The septic system is in the
  strip along US-290.
- **Keep the house model accurate (owner, Nov 12 2026):** whenever a photo, measurement or
  document shows something about the house (shape, openings, materials, colors), update
  `tools/house_layout.py` and the house's colors in `tools/plan3d_viewer.html` to match, without
  waiting to be asked, and republish the 3D page.
