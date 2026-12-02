# /// script
# requires-python = ">=3.11"
# dependencies = ["rich-click", "polars", "pillow", "numpy", "shapely"]
# ///
"""Turnkey budget for the steel building at site A: site work, a concrete slab and a tube-frame building.

Tube frame only: the owner ruled out red-iron (Oct 18 2026; see site/notes.md, "Tube frame or red-iron").

The building is a common 30 x 30 kit (owner, Oct 24 2026): 30 ft wide, the most common shop span, across the strip,
30 ft along it, on 11 ft legs. Its doors are all in the south wall, a gable end (owner, Oct 28 2026): two 10 x 9
roll-ups and the walk door between them. The boat plan (14 ft legs, a 12 x 12 door, Oct 25 - Dec 2 2026) is dropped:
too expensive and too risky (owner, Dec 2 2026), and the building is back square to the line at site A, placed for the
least cost (`--place` searches it; envelope_plan.A_X0 and A_INSET hold the answer). The slab is 5 in (owner, Dec 2).

It stands on a concrete slab dug into its high side (owner, Oct 24 2026: back to concrete, the costs down; it was
on pier and beam that morning, at ~$85k). The ground under it rises ~2.9 ft to the NE corner, but its door (south)
side is nearly level, so the slab's top sits SLAB_OVER_LOW over the SW corner's ground (`--level`) and the doors are
at grade: short concrete aprons, no ramp. The high side is cut and graded back at 2:1 from a swale, with a block
wall only where the slope would come within 10 ft of the septic pipe (drive_layout.py has the levels and shapes).

The other way, building the low side up, is priced alongside: the slab level with the high corner, the fill under it
held by stem walls, and ramps from the doors down to the lawn at 10%. And the balanced slab of Oct 18, between.

The soil is Brackett (USDA soil survey, map unit BlD: Brackett-Rock outcrop complex): 10-20 in of soil over soft,
weathered limestone, with rock at the surface in places. Cut below `--soil` ft is priced as rock.

Power and insulation are in the total (owner, Oct 24 2026):
- power: the meter and the house's disconnect are on a pole at the NW fence corner, ~40 ft from the building, so it
  gets its own 100 A breaker there and a short feeder, in the same trench as the house's buried line where that has
  to be rerouted round the building (priced too, since a straight run passes under it: a detour of new cable in
  conduit spliced into the old line with listed direct-burial splices, not a new line all the way to the house); a
  100 A panel inside, and a woodshop's wiring;
- insulation, the high-grade kind for a steel shop: closed-cell spray foam on the walls and under the roof, with a
  thermal barrier over it. Dealer-installed fiberglass blanket is the cheaper way, printed for comparison.

Turnkey means hired out, all of it (owner, Dec 2 2026: "if this project waits on me to do things, it could take a very
very long time. we need it now"): a general contractor over the whole job at 10-20% of the work, and the small jobs the
plan had left to the owner priced as hired (TURNKEY: the attorney, the surveyor, the septic locate, the arborist, the
sprinklers, gutters, rock behind the north wall, the lawn put back, the kit's tax and delivery). The trade-by-trade
figure, with the owner hiring and scheduling each trade and doing the small jobs, is printed too; `--place` ranks on it
(the turnkey lines are the same everywhere).

The building comes first and the drive much later (owner, Oct 24 2026), so nothing here is the drive's: the aprons
come down to the lawn, and with no shop lane to drive on, the concrete is pumped in from the old drive and the lawn
and the twin oak's root zone are matted for the crews.

Prices are low/high planning ranges for the Austin area, Oct 2026: published Texas cost guides and county bid
tabulations (sources in site/notes.md, "What the building at site A costs", "Back to a slab" and "Power and
insulation in the budget"). None is a quote.
Get three itemized local bids; the building and the slab are most of the money.

The outer range adds every low and every high, which no real job does. The "likely" figure is the sum of the
midpoints, and its band is where 80% of outcomes land if each line's price falls anywhere in its range
independently (uniform; sd = range / sqrt(12) per line). Prices that move together, like a hot concrete market,
would widen it.

Run: uv run tools/shed_cost.py [--level 0.8] [--soil 1.5]
"""

import math

import polars as pl
import rich_click as click
import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from drive_layout import CUT_SLOPE, SLAB_OVER_LOW, SLAB_SECTION, SWALE, SWALE_DROP, aprons_a
from envelope_plan import A_INSET, A_X0, FN, RN, SITE_A, line_rect
from plan3d import CANOPY, FT, KEEP_OUT, TERRAIN, Canopy, Frame, Terrain, field_features

LENGTH = DEPTH = 30.0   # ft: the 30 x 30 kit
EAVE = 11.0
SOIL = 1.5              # ft of soil over soft rock (Brackett: 10-20 in)
APPROACH = 0.10         # the steepest fall from a door down to the lawn, for the mower
STEM_FROM = 1.0         # ft of fill at a slab edge past which it takes a stem wall, not a thickened edge
PITCH = 3 / 12          # the kit's roof
DOORS = 2 * 10 * 9 + 3 * 7   # sq ft of wall the two roll-ups and the walk door take
SILL_MIN = 0.15         # ft: each roll-up's sill at least this far over the ground at the wall, so rain runs away
CROWN_MIN = 2.5         # m: canopy at least this tall counts as a tree to take out
CLEAR_PAD = 3.0         # ft round the slab and the aprons that's cleared for the forms, the swale and the crews
TIE = 250               # dollars: placements within this of the cheapest count as tied
POLE_M = (22.6, -1.0)   # plan m: the meter pole at the NW fence corner (electric_meter_pole in property_total_plan.jsonc)

# (low, high) dollars, and the unit.
PRICES = {
    "prep": ((1500, 3500), "lot", "Site prep: clear, strip the topsoil, lay out"),
    "trees": ((2, 5), "sq ft of crown", "Trees taken out where the cut, slab and aprons go, and 3 ft round them (2017 lidar canopy)"),
    "locate": ((300, 600), "lot", "Locate the buried service line (private locator)"),
    "permits": ((1500, 4000), "lot", "Permits and plans: county permit, septic (OSSF) review, the slab's engineer"),
    "access": ((1500, 4000), "lot", "Access, no drive yet: a line pump on the old drive for each pour, mats over lawn and oak roots"),
    "soil": ((20, 40), "cu yd", "Dig: soil, spread on the lot (not on the drainfield or the oak roots)"),
    "rock": ((40, 90), "cu yd", "Dig: soft limestone under the soil, ripped with the excavator, hauled off"),
    "fill": ((70, 125), "cu yd", "Fill: crushed limestone, compacted in lifts (under the slab's low side and the aprons)"),
    "slope": ((3, 6), "ft", "Grade the cut back 2:1, erosion blanket and seed"),
    "wall": ((20, 40), "sq ft of face", "Segmental-block wall where the slope can't go (by the septic pipe), base course and cap"),
    "stem": ((70, 140), "ft", "Stem walls where the fill is deep: the slab's edges, the ramps' sides"),
    "drain": ((1500, 3000), "lot", "Swale round the cut sides, a French drain to daylight on the low side, gutters piped away"),
    "slab": ((6.6, 10.8), "sq ft", "Slab: 5 in, 4,000 psi, #3 rebar at 18 in each way on chairs, thickened edges at the kit's anchors, "
                                  "vapor barrier, saw cuts at ~10 ft"),
    "apron": ((8, 13), "sq ft", "Concrete aprons and ramps at the doors, on base, falling to the lawn"),
    "tube": ((15, 26), "sq ft", "Building, installed: tube frame, 11 ft legs, two 10 x 9 roll-ups in the south gable end, the kit's walk door"),
    "walk_door": ((1500, 3000), "lot", "Walk door upgrade, net of the kit door: 3070 hollow metal, welded frame, continuous hinge, "
                                      "Grade 1 lever and deadbolt, closer, stop, seals"),
    # insulation, the high-grade kind
    "foam_walls": ((2.75, 5.0), "sq ft of wall", "Insulation: closed-cell spray foam, 2 in (~R-13), on the walls and gable ends"),
    "foam_roof": ((4.0, 7.0), "sq ft of roof", "Insulation: closed-cell spray foam, 3 in (~R-20), under the roof"),
    "barrier": ((1.25, 2.25), "sq ft", "Thermal barrier over the foam: intumescent coating (IRC R316.4; it's a woodshop)"),
    # power
    "reroute": ((3500, 6000), "lot", "A new run for the house's buried line round the building: ~210 ft of trench, conduit, a pull box, new wire, no splices (a_groundwork.py)"),
    "pole": ((500, 3000), "lot", "At the meter pole: a 100 A breaker for the building (or a meter-main with spaces; PEC pulls the meter)"),
    "feeder": ((20, 40), "ft", "100 A feeder in PVC, and a spare conduit for data, in the trench shared with the house's line"),
    "panel": ((1200, 2500), "lot", "100 A main-breaker panel in the building, two ground rods"),
    "wiring": ((5000, 9000), "lot", "Wiring in EMT on the frame: LED shop lights, GFCI outlets every ~6 ft, three 240 V circuits, outside lights"),
    # turnkey (owner, Dec 2 2026: "if this project waits on me to do things, it could take a very very long time. we need
    # it now"): the jobs the plan left to the owner, hired out, and a general contractor over all of it
    "attorney": ((500, 1500), "lot", "Attorney's read of the 1971 deed restrictions against a detached building (first; the owner hires them)"),
    "survey": ((800, 2000), "lot", "Surveyor: pins on the US-290 line, and a plot plan for the permit"),
    "septic_locate": ((300, 800), "lot", "Septic company: find and probe the tank and the field (from the county's OSSF file)"),
    "arborist": ((150, 400), "lot", "Arborist: the twin oak's root protection along the crews' route"),
    "sprinklers": ((300, 800), "lot", "Irrigation tech: cap and reroute the pipes in the dig and the trench, move zone 7's rotor"),
    "gutters": ((800, 1800), "lot", "Gutters and downspouts on both eaves (most kits leave them out)"),
    "strip_rock": ((1000, 2000), "lot", "Rock over fabric in the strip behind the north wall, not seed"),
    "restore": ((1000, 3000), "lot", "Lawn put back where the crews, the mats and the trench went: topsoil, seed or sod"),
    "tax": ((500, 1800), "lot", "Sales tax and delivery on the kit, if the dealer's price leaves them out"),
    "gc": ((0.10, 0.20), "of the work", "General contractor: one contract; the trades hired, scheduled and supervised; permits pulled, "
                                       "inspections met, cleanup and a dumpster"),
    # options, and the cheaper insulation
    "doors_insulated": ((3000, 6000), "lot", "Option: insulated sectional doors, two 10 x 9, in place of the roll-ups"),
    "minisplit": ((4000, 7500), "lot", "Option: a ductless mini-split, 1.5-2 tons, on one of the 240 V circuits"),
    "fiberglass": ((1.25, 2.5), "sq ft of wall and roof", "Instead of the foam and its barrier: dealer-installed fiberglass blanket, R-13 walls, R-19 roof"),
}
SITE = ("prep", "trees", "locate", "permits", "access")
FOUNDATION = ("soil", "rock", "fill", "slope", "wall", "stem", "drain", "slab", "apron")
BUILDING = ("tube", "walk_door")
INSULATION = ("foam_walls", "foam_roof", "barrier")
POWER = ("pole", "feeder", "panel", "wiring")
REROUTE = ("reroute",)
OPTIONS = ("doors_insulated", "minisplit")
TURNKEY = ("attorney", "survey", "septic_locate", "arborist", "sprinklers", "gutters", "strip_rock", "restore", "tax")
CONTINGENCY = 0.10
Z80 = 1.2816  # half-width of an 80% band, in standard deviations


_CANOPY = []


def crown_area(to_m: Frame, zone: Polygon) -> float:
    """Sq ft of standing canopy at least CROWN_MIN tall inside a zone (site ft), from the 1 m lidar canopy grid."""
    if not _CANOPY:
        _CANOPY.append(Canopy() if CANOPY.exists() else None)
    c = _CANOPY[0]
    if c is None:
        return 0.0
    import shapely
    pm = Polygon([to_m(p) for p in zone.exterior.coords])
    x0, y0, x1, y1 = pm.bounds
    c = c.crop(x0 - 1, y0 - 1, x1 + 1, y1 + 1)
    xx, yy = np.meshgrid(c.x0 + 0.5 + np.arange(c.nx), c.y0 + 0.5 + np.arange(c.ny))
    hit = shapely.contains_xy(pm, xx, yy) & (c.h >= CROWN_MIN)
    return float(hit.sum()) / FT ** 2


def site_quantities(ground: Terrain, to_m: Frame, level: float, soil: float = SOIL,
                    corners: list[tuple[float, float]] | None = None) -> dict:
    """Quantities for the slab at site A with its top `level` ft over the SW corner's ground, from the lidar.

    `corners` (site ft, NW, NE, SE, SW of the building's own frame: its doors in the SE-SW wall) puts it elsewhere."""
    gft = lambda p: ground.natural(*to_m(p)) / FT  # noqa: E731
    corners = corners or SITE_A
    nw, ne, se, sw = corners
    ux = ((se[0] - sw[0]) / LENGTH, (se[1] - sw[1]) / LENGTH)
    uy = ((nw[0] - sw[0]) / DEPTH, (nw[1] - sw[1]) / DEPTH)
    at = lambda x, y: (sw[0] + ux[0] * x + uy[0] * y, sw[1] + ux[1] * x + uy[1] * y)  # noqa: E731   # A's frame -> site
    base = gft(sw)
    g = lambda x, y: gft(at(x, y)) - base  # noqa: E731   # ground over the SW corner's
    pipe, _, well = field_features()
    line = LineString([RN, FN])
    top, sub = level, level - SLAB_SECTION
    q = {k: 0.0 for k in FOUNDATION}
    q["corners"] = {k: g(*c) for k, c in (("NW", (0, DEPTH)), ("NE", (LENGTH, DEPTH)), ("SE", (LENGTH, 0)), ("SW", (0, 0)))}

    # Under the slab, 0.5 ft cells: dig to the base's bottom, or fill up to it.
    for i in range(int(LENGTH * 2)):
        for j in range(int(DEPTH * 2)):
            d = g((i + .5) / 2, (j + .5) / 2) - sub
            if d > 0:
                q["soil"] += min(d, soil) * 0.25 / 27
                q["rock"] += max(d - soil, 0) * 0.25 / 27
            else:
                q["fill"] -= d * 0.25 / 27
    q["slab"] = LENGTH * DEPTH

    # The cut sides (north, east, west): the swale SWALE_DROP under the slab, then a 2:1 slope up to the ground, or a
    # wall where the slope would come within 10 ft of the septic pipe or the well, or 1 ft of the surveyed line.
    q["wall_len"] = q["wall_max"] = q["h_max"] = 0.0
    edges = ([((x + .5, DEPTH), (0, 1)) for x in range(int(LENGTH))] + [((LENGTH, y + .5), (1, 0)) for y in range(int(DEPTH))]
             + [((0, y + .5), (-1, 0)) for y in range(int(DEPTH))])
    for (x, y), (nx, ny) in edges:
        h = g(x + nx * SWALE, y + ny * SWALE) - (top - SWALE_DROP)
        if h <= 0.25:
            continue
        q["soil"] += SWALE * h / 27
        q["h_max"] = max(q["h_max"], h)
        far = at(x + nx * (SWALE + CUT_SLOPE * h), y + ny * (SWALE + CUT_SLOPE * h))
        if Point(far).distance(line) >= 1.0 and math.dist(far, pipe) >= KEEP_OUT and math.dist(far, well) >= KEEP_OUT:
            q["soil"] += CUT_SLOPE * h * h / 2 / 27
            q["slope"] += 1
        else:
            q["wall"] += h + 0.75   # its face, with a buried course and the cap
            q["wall_len"] += 1
            q["wall_max"] = max(q["wall_max"], h)
    q["drain"] = 1 if q["h_max"] > 0.25 else 0

    # The low sides: where the fill at the slab's edge is deeper than STEM_FROM, a stem wall.
    for (x, y) in ([(k + .5, 0) for k in range(int(LENGTH))] + [(0, k + .5) for k in range(int(DEPTH))]
                   + [(LENGTH, k + .5) for k in range(int(DEPTH))]):
        if sub - g(x, y) > STEM_FROM:
            q["stem"] += 1

    # The aprons (drive_layout.aprons_a), lengthened into ramps where the doors stand high: each falls from the sill to
    # the lawn at APPROACH at most; the base under them is filled up from the ground, and a ramp's sides take stem walls
    # where it stands more than STEM_FROM over the ground.
    q["sills"], q["runs"], q["falls"], q["falls_raw"] = [], [], [], []
    for (x0, _), (x1, _), (_, y1), _ in aprons_a(LENGTH):
        xc = (x0 + x1) / 2
        run = -y1
        while run < 60 and top - APPROACH * run > g(xc, -run) + 0.05:
            run += 0.5
        q["falls_raw"].append((top - g(xc, -run)) / run)
        fall = max((top - g(xc, -run)) / run, 0.01)
        q["sills"].append(top - g(xc, 0))
        q["runs"].append(run)
        q["falls"].append(fall)
        q["apron"] += (x1 - x0) * run
        for k in range(int(run * 2)):
            r = (k + .5) / 2
            dz = (top - fall * r - SLAB_SECTION) - g(xc, -r)
            q["fill"] += max(dz, 0) * 0.5 * (x1 - x0) / 27
            if dz + SLAB_SECTION > STEM_FROM:
                q["stem"] += 2 * 0.5
    # The trees: standing canopy over the slab, the cut's slopes and the aprons, and CLEAR_PAD round them, comes out.
    reach = max(CLEAR_PAD, SWALE + CUT_SLOPE * q["h_max"]) if q["h_max"] > 0.25 else CLEAR_PAD
    zone = Polygon(corners).buffer(reach, join_style=2).union(
        unary_union([Polygon([at(x, y) for x, y in a]) for a in aprons_a(LENGTH)]).buffer(CLEAR_PAD, join_style=2))
    q["trees"] = crown_area(to_m, zone)
    q["pipe"] = Polygon(corners).distance(Point(pipe))
    q["well"] = Polygon(corners).distance(Point(well))
    # The feeder: from the meter pole to the panel inside the building's west wall, a fifth longer than straight for the
    # trench's bends (round the well), plus the rise at each end.
    q["pole"] = Polygon(corners).distance(Point(to_m.to_site(POLE_M)))
    q["feeder"] = round(1.2 * q["pole"] + 6)
    return q


def estimate(q: dict) -> tuple[list[dict], dict]:
    area = LENGTH * DEPTH
    walls = 2 * (LENGTH + DEPTH) * EAVE + DEPTH * DEPTH / 2 * PITCH - DOORS   # the gable ends' triangles; less the doors
    roof = area / math.cos(math.atan(PITCH))
    qty = {**{k: q[k] for k in FOUNDATION}, "prep": 1, "trees": q.get("trees", 0.0), "locate": 1, "permits": 1, "access": 1, "tube": area, "walk_door": 1,
           "foam_walls": walls, "foam_roof": roof, "barrier": walls + roof, "reroute": 1, "pole": 1, "feeder": q["feeder"],
           "panel": 1, "wiring": 1, "doors_insulated": 1, "minisplit": 1, "fiberglass": walls + roof, **{k: 1 for k in TURNKEY}}
    # the contractor's fee is on the work it runs: everything but the attorney, at its midpoints
    base = (*SITE, *FOUNDATION, *BUILDING, *REROUTE, *POWER, *INSULATION)
    qty["gc"] = sum((PRICES[k][0][0] + PRICES[k][0][1]) / 2 * qty[k] for k in (*base, *TURNKEY) if k != "attorney")
    rows, sums = [], {}
    for key in (*SITE, *FOUNDATION, *BUILDING, *REROUTE, *POWER, *INSULATION, *TURNKEY, "gc", *OPTIONS, "fiberglass"):
        (lo, hi), unit, label = PRICES[key]
        if round(hi * qty[key], -2) == 0:
            continue
        shown = f"${qty[key] / 1000:,.0f}k of work" if key == "gc" else f"{qty[key]:,.0f} {unit}"
        rows.append({"item": label, "qty": shown, "low": int(round(lo * qty[key], -2)), "high": int(round(hi * qty[key], -2))})
        sums[key] = (lo * qty[key], hi * qty[key])

    def likely(keys):
        its = [sums[k] for k in keys if k in sums]
        mid = sum((a + b) / 2 for a, b in its) * (1 + CONTINGENCY)
        sd = math.sqrt(sum((b - a) ** 2 / 12 for a, b in its)) * (1 + CONTINGENCY)
        return mid, mid - Z80 * sd, mid + Z80 * sd

    totals = {"turnkey": likely((*base, *TURNKEY, "gc")), "extras": likely(TURNKEY), "gc": likely(("gc",)),
              "turnkey_range": tuple(sum(sums[k][i] for k in (*base, *TURNKEY, "gc") if k in sums) * (1 + CONTINGENCY) for i in (0, 1)),
              "range": tuple(sum(sums[k][i] for k in base if k in sums) * (1 + CONTINGENCY) for i in (0, 1)),
              "likely": likely(base), "shell": likely((*SITE, *FOUNDATION, *BUILDING)), "foundation": likely(FOUNDATION),
              "insulation": likely(INSULATION), "power": likely(POWER), "reroute": likely(REROUTE), "options": likely(OPTIONS),
              "fiberglass": likely(("fiberglass",))}
    return rows, totals


def place(ground: Terrain, to_m: Frame, soil: float, x0s, insets, levels) -> list[dict]:
    """Price building A square to the line at each NW-corner station `x0s` (site x on the setback line), `insets` (ft
    inside the setback line, so 5 is 10 ft off the surveyed line) and slab level (ft over the SW corner's ground), and
    return the placements that keep it 10 ft from the septic pipe and the well, with every door's sill over the ground
    and its apron falling away, cheapest first."""
    pipe, _, well = field_features()
    nat = ground.natural
    rows = []
    try:
        for x0 in x0s:
            for inset in insets:
                corners = line_rect(x0, LENGTH, DEPTH, inset=inset)
                fp = Polygon(corners)
                if fp.distance(Point(pipe)) < KEEP_OUT or fp.distance(Point(well)) < KEEP_OUT:
                    continue
                cache: dict = {}

                def cached(x, y, cache=cache):
                    k = (round(x, 4), round(y, 4))
                    if k not in cache:
                        cache[k] = nat(x, y)
                    return cache[k]
                ground.natural = cached   # the same ground points at every level: sample them once
                for lev in levels:
                    q = site_quantities(ground, to_m, lev, soil, corners)
                    if min(q["sills"]) < SILL_MIN or min(q["falls_raw"]) < 0.01:
                        continue
                    _, t = estimate(q)
                    rows.append({"x0": round(x0, 2), "inset": inset, "level": round(lev, 2), "likely": t["likely"][0],
                                 "foundation": t["foundation"][0], "feeder": q["feeder"], "trees": q["trees"],
                                 "dig": q["soil"] + q["rock"], "fill": q["fill"], "wall": q["wall_len"], "stem": q["stem"],
                                 "sills": min(q["sills"]), "pipe": q["pipe"], "well": q["well"]})
    finally:
        del ground.natural   # back to the class's method
    return sorted(rows, key=lambda r: r["likely"])


def search(ground: Terrain, to_m: Frame, soil: float) -> None:
    """Coarse, then fine: the cheapest placements, and the plan's for comparison."""
    k = lambda v: f"${v / 1000:,.1f}k"  # noqa: E731
    levels = [0.1 * i for i in range(2, 21)]
    coarse = place(ground, to_m, soil, [80.0 + 2 * i for i in range(20)], [5.0 + i for i in range(0, 9)], levels)
    b = coarse[0]
    fine = place(ground, to_m, soil, [b["x0"] + 0.5 * i for i in range(-4, 5)],
                 [max(5.0, b["inset"] + 0.5 * i) for i in range(-2, 3)], [b["level"] + 0.05 * i for i in range(-3, 4)])
    best = fine[0]
    plan = place(ground, to_m, soil, [A_X0], [A_INSET], levels)
    seen, out = set(), []
    for r in fine + coarse:
        key = (r["x0"], r["inset"])
        if key in seen:
            continue
        seen.add(key)
        out.append(r)
        if len(out) == 8:
            break
    rows = [{"x0 (NW, site x)": r["x0"], "inset (ft)": r["inset"], "off the line (ft)": r["inset"] + 5, "slab over SW (ft)": r["level"],
             "dig / fill (cu yd)": f"{r['dig']:.0f} / {r['fill']:.0f}", "wall / stem (ft)": f"{r['wall']:.0f} / {r['stem']:.0f}",
             "trees (sq ft of crown)": round(r["trees"]), "feeder (ft)": r["feeder"], "pipe / well (ft)": f"{r['pipe']:.1f} / {r['well']:.1f}",
             "foundation": k(r["foundation"]), "turnkey, likely": k(r["likely"])} for r in out]
    cfg = dict(tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, fmt_str_lengths=40, tbl_width_chars=240, tbl_rows=-1,
               tbl_cols=-1)
    click.echo(f"{len(coarse) + len(fine)} placements priced (square to the line; 10 ft from the pipe and the well; sills {SILL_MIN} ft over the "
               "ground, aprons falling away). The cheapest distinct ones:")
    with pl.Config(**cfg):
        click.echo(pl.DataFrame(rows))
    # Within TIE of the cheapest is a tie (the lidar's +/-0.5 ft moves more than that): of those, the one with the most
    # room to the well and the septic pipe.
    pick = max((r for r in fine + coarse if r["likely"] <= best["likely"] + TIE), key=lambda r: min(r["pipe"], r["well"]))
    if plan:
        p = plan[0]
        click.echo(f"\nThe plan (envelope_plan A_X0 {A_X0:.2f}, A_INSET {A_INSET}) at its best level, {p['level']:.2f} ft: {k(p['likely'])}; "
                   f"the cheapest, {k(best['likely'])}, saves {k(p['likely'] - best['likely'])}.")
    click.echo(f"Cheapest: A_X0 = {best['x0']}, A_INSET = {best['inset']}, SLAB_OVER_LOW = {best['level']:.2f}. Within ${TIE} of it, the most "
               f"room to the well and the pipe: A_X0 = {pick['x0']}, A_INSET = {pick['inset']}, SLAB_OVER_LOW = {pick['level']:.2f} "
               f"({k(pick['likely'])}; pipe {pick['pipe']:.1f} ft, well {pick['well']:.1f} ft).")


@click.command()
@click.option("--level", default=SLAB_OVER_LOW, show_default=True, help="The slab's top over the SW corner's ground (ft).")
@click.option("--soil", default=SOIL, show_default=True, help="Ft of soil over the soft rock; deeper cut is priced as rock.")
@click.option("--detail/--no-detail", default=True, show_default=True, help="Print the line items.")
@click.option("--place", is_flag=True, help="Search the placement along the strip, off the line, and the slab's level for the least cost.")
def main(level: float, soil: float, detail: bool, place: bool) -> None:
    """Price the building at site A, turnkey, on a slab dug into its high side, and the other ways to set the slab."""
    ground, to_m = Terrain(TERRAIN), Frame()
    if place:
        search(ground, to_m, soil)
        return
    k = lambda v: f"${v / 1000:,.0f}k"  # noqa: E731
    fmt = lambda t: f"{k(t[0])} ({k(t[1])}-{k(t[2])})"  # noqa: E731
    cfg = dict(tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, fmt_str_lengths=95, tbl_width_chars=170,
               tbl_rows=-1, thousands_separator=",")
    q = site_quantities(ground, to_m, level, soil)
    rows, totals = estimate(q)
    if detail:
        c = q["corners"]
        click.echo(f"{DEPTH:g} x {LENGTH:g} x {EAVE:g} ft = {LENGTH * DEPTH:,.0f} sq ft. The ground over the SW corner's: "
                   + ", ".join(f"{n} {v:+.1f}" for n, v in c.items()) + " ft (2017 lidar).")
        click.echo(f"The slab's top {level:g} ft over the SW corner: the NE corner cut {c['NE'] - level:.1f} ft "
                   f"({c['NE'] - level + SLAB_SECTION:.1f} to the base's bottom); door sills "
                   + ", ".join(f"{s:.1f}" for s in q["sills"]) + " ft (west apron, east apron).")
        click.echo(f"Dig {q['soil']:.0f} cu yd of soil and {q['rock']:.0f} of rock (soil {soil:g} ft deep); fill {q['fill']:.0f} cu yd; "
                   f"slope {q['slope']:.0f} ft; wall {q['wall_len']:.0f} ft, up to {q['wall_max']:.1f} ft; stem walls {q['stem']:.0f} ft; "
                   f"aprons {', '.join(f'{r:g}' for r in q['runs'])} ft out, falling {', '.join(f'{100 * f:.0f}%' for f in q['falls'])}.")
        click.echo(f"{q['pipe']:.1f} ft from the septic pipe, {q['well']:.1f} ft from the well, {q['pole']:.0f} ft from the meter pole "
                   f"(a {q['feeder']:.0f} ft feeder).")
        click.echo(f"\nOn a slab dug into the high side, {level:g} ft over the SW corner (the plan)")
        with pl.Config(**cfg):
            click.echo(pl.DataFrame(rows))
    click.echo(f"\nTurnkey, with a general contractor and {CONTINGENCY:.0%} contingency: {fmt(totals['turnkey'])}, "
               f"${totals['turnkey'][0] / (LENGTH * DEPTH):,.0f}/sq ft; all lows to all highs "
               f"{k(totals['turnkey_range'][0])}-{k(totals['turnkey_range'][1])}.")
    click.echo(f"  the jobs once left to the owner, hired out (attorney, survey, septic locate, arborist, sprinklers, gutters, "
               f"rock behind the north wall, lawn, tax): {fmt(totals['extras'])}")
    click.echo(f"  the contractor's fee, 10-20% of the work: {fmt(totals['gc'])}")
    click.echo(f"\nTrade by trade, the owner hiring and scheduling each and doing those jobs (no contractor, none of the above): "
               f"{fmt(totals['likely'])}, ${totals['likely'][0] / (LENGTH * DEPTH):,.0f}/sq ft; "
               f"all lows to all highs {k(totals['range'][0])}-{k(totals['range'][1])}. Of it:")
    for label, key in (("the building on its slab: site work and access, the slab, cut, aprons, the kit, the walk door", "shell"),
                       ("the house's buried line rerouted round it, if it runs under it", "reroute"),
                       ("power: the breaker at the pole, the feeder, the panel, the wiring", "power"),
                       ("insulation: closed-cell foam and its thermal barrier", "insulation")):
        click.echo(f"  {label}: {fmt(totals[key])}")
    click.echo(f"Fiberglass blanket instead of the foam and barrier: {fmt(totals['fiberglass'])}, saving ~{k(totals['insulation'][0] - totals['fiberglass'][0])}. "
               f"Options, not in the total: insulated doors and a mini-split, {fmt(totals['options'])}.")

    # Dig in, or build up? The same building with its slab at other levels.
    corners = q["corners"]
    cases = [("dig into the high side (the plan)", level), ("balanced cut and fill (the Oct 18 slab)", 1.5),
             ("build the low side up: level with the high corner", round(max(corners.values()) + 0.33, 2))]
    out = []
    for name, lev in cases:
        qq = site_quantities(ground, to_m, lev, soil)
        _, t = estimate(qq)
        out.append({"slab": name, "top over SW (ft)": lev, "dig (cu yd)": f"{qq['soil'] + qq['rock']:.0f}", "fill (cu yd)": f"{qq['fill']:.0f}",
                    "wall / stem (ft)": f"{qq['wall_len']:.0f} / {qq['stem']:.0f}",
                    "door aprons or ramps (ft out)": ", ".join(f"{r:g}" for r in qq["runs"]),
                    "site work and slab": fmt(t["foundation"]), "turnkey, likely": fmt(t["turnkey"])})
    click.echo("\nDig in, or build up? The same building, its slab at three levels:")
    with pl.Config(**{**cfg, "fmt_str_lengths": 50}):
        click.echo(pl.DataFrame(out))


if __name__ == "__main__":
    main()
