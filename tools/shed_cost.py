# /// script
# requires-python = ">=3.11"
# dependencies = ["rich-click", "polars", "pillow", "numpy", "shapely"]
# ///
"""Turnkey budget for the steel building at site A: site work, a concrete slab and a tube-frame building.

Tube frame only: the owner ruled out red-iron (Oct 18 2026; see site/notes.md, "Tube frame or red-iron").

The building is a common 30 x 30 kit (owner, Oct 24 2026) on 14 ft legs, with a 12 x 12 roll-up for a boat, a 10 x 9 and
the walk door between them, all in one gable end: boat storage again (owner, Dec 26 2026), now that the doors face
Candelaria and a boat backs straight in (boat_tow.py). From Dec 2 to Dec 26 it was on 11 ft legs with two 10 x 9s; the
kit's, the porch roof's and the foam's lines carry the difference. Since Dec 2 2026 (owner) it stands parallel to the
house's north wall, its doors in the east gable end facing the house (envelope_plan.A_DOORS; owner, Dec 2 2026: west
was a slip), and the roof and the slab run on PORCH (10) ft past them as an open porch on its own legs. `--place`
prices every middle (envelope_plan.A_CENTER holds the answer) and slab level, keeping the slab and porch 10 ft from the
surveyed line, the septic pipe, the well and the back line (deed restrictions, sec. 3) and 15 ft from the back-lawn
oaks, and measures the open ground past the porch's edge (`open_ground`: clear of oak trunks by OAK_RING, the septic
pipe by 10 ft, the line and the house); it prints the cheapest with at least each of APPROACHES ft of it, and picks
from those with envelope_plan.A_APPROACH (15). The slab is 5 in (owner, Dec 2).

It stands on a concrete slab dug into its high side (owner, Oct 24 2026: back to concrete, the costs down; it was
on pier and beam that morning, at ~$85k). Where it stands the ground is nearly flat (~0.8 ft up from the SE corner
to the NE, ~0.8 ft down to the SW), so the slab's top sits SLAB_OVER_LOW over the SE corner's ground, the door wall's
south end (`--level`): the porch falls 1.5% to its edge, which meets the lawn, with short concrete ramps down at the
roll-ups where it stands over it, and where the ground rises past it the approach is dug down to it at 10% at most,
with a shallow dip across it (a trench drain if the cut passes DIP_MAX). The high side is cut and
graded back at 2:1 from a swale, with a block wall only where the slope would come within 10 ft of the septic pipe or
the well (drive_layout.py has the levels and shapes).

The other way, building the low side up, is priced alongside: the slab level with the high corner, the fill under it
held by stem walls, and longer ramps down to the lawn at 10%. And the balanced slab of Oct 18, between.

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

The building comes first and the drive much later (owner, Oct 24 2026), so nothing here is the drive's: the ramps
come down to the lawn, and with no lane to drive on yet (the drive's shop lane will reach the porch, drive_layout),
the concrete is pumped in from the old drive and the lawn and the twin oak's root zone are matted for the crews.

Prices are low/high planning ranges for the Austin area, Oct 2026: published Texas cost guides and county bid
tabulations (sources in site/notes.md, "What the building at site A costs", "Back to a slab" and "Power and
insulation in the budget"). None is a quote.
Get three itemized local bids; the building and the slab are most of the money.

The outer range adds every low and every high, which no real job does. The "likely" figure is the sum of the
midpoints, and its band is where 80% of outcomes land if each line's price falls anywhere in its range
independently (uniform; sd = range / sqrt(12) per line). Prices that move together, like a hot concrete market,
would widen it.

Run: uv run tools/shed_cost.py [--level -0.1] [--soil 1.5] [--place]
"""

import math

import polars as pl
import rich_click as click
import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from drive_layout import (APRON_EAST, APRON_WEST, CUT_SLOPE, PORCH, PORCH_FALL, RAMPS, SHED_SITE, SLAB_OVER_LOW, SLAB_SECTION, SWALE,
                          SWALE_DROP, ramp_runs)
from envelope_plan import A_APPROACH, A_AS_BUILT, A_CENTER, A_DOORS, FN, PARCEL, RN, SITE_A, front_ground, house_rect, porch as porch_poly
from plan3d import CANOPY, FT, KEEP_OUT, TERRAIN, Canopy, Frame, Terrain, field_features

LENGTH = DEPTH = 30.0   # ft: the 30 x 30 kit
EAVE = 14.0
SOIL = 1.5              # ft of soil over soft rock (Brackett: 10-20 in)
APPROACH = 0.10         # the steepest fall from a door down to the lawn, for the mower
STEM_FROM = 1.0         # ft of fill at a slab edge past which it takes a stem wall, not a thickened edge
PITCH = 3 / 12          # the kit's roof
DOORS = 12 * 12 + 10 * 9 + 3 * 7   # sq ft of wall the two roll-ups and the walk door take
SILL_MIN = 0.15         # ft: each roll-up's sill at least this far over the ground at the wall, so rain runs away
CROWN_MIN = 2.5         # m: canopy at least this tall counts as a tree to take out
CLEAR_PAD = 3.0         # ft round the slab and the aprons that's cleared for the forms, the swale and the crews
TIE = 250               # dollars: placements within this of the cheapest count as tied
LINE_CLEAR = 10.0       # ft from the surveyed line to the slab and the porch (deed restrictions, sec. 3: 10 ft from a side line)
OAKS = [(148.0, 166.0), (134.0, 176.0)]   # site ft: the back-lawn oaks, ~28 ft (lidar treetops, a few ft off the trunks)
OAK_CLEAR = 15.0        # ft from them to the slab: their 12 ft no-dig ring and the 2 ft swale
OAK_RING = 12.0         # ft from any oak trunk to the open ground in front of the porch (its no-dig ring: a lane there is
                        # built up on grade)
BACK_CLEAR = 10.0       # ft from the back (rear) lot line to the slab and the porch (deed restrictions, sec. 3)
APPROACH_SIDE = 2.0     # ft past the porch's width each way that the open ground in front of it takes
DIP_MAX = 0.6           # ft: an approach dug this deep or less drains by a graded dip; deeper takes a trench drain
APPROACHES = (10.0, 15.0, 20.0, 25.0)   # ft of open ground past the porch's edge: the cheapest at each is printed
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
    "wall": ((20, 40), "sq ft of face", "Segmental-block wall where the slope can't go (by the septic pipe or the well), base course and cap"),
    "stem": ((70, 140), "ft", "Stem walls where the fill is deep: the slab's edges, the ramps' sides"),
    "drain": ((1500, 3000), "lot", "Swale round the cut sides, a French drain to daylight on the low side, gutters piped away"),
    "slab": ((6.6, 10.8), "sq ft", "Slab, the porch's too: 5 in, 4,000 psi, #3 rebar at 18 in each way on chairs, thickened edges at the kit's anchors, "
                                  "vapor barrier, saw cuts at ~10 ft"),
    "apron": ((8, 13), "sq ft", "Concrete ramps from the porch's edge down to the lawn at the roll-ups, on base"),
    "approach": ((2.5, 4.5), "sq ft", "The approach dug down to the porch's edge where the ground rises past it: graded, fabric, 4 in of crushed rock"),
    "trench": ((60, 120), "ft", "Trench drain across the porch's edge, where the approach runs down to it, piped round to daylight"),
    "dip": ((400, 900), "lot", "A shallow dip graded across the approach just past the porch's edge, falling round the building to the swale"),
    "tube": ((17, 29), "sq ft", f"Building, installed: tube frame, 14 ft legs, a 12 x 12 and a 10 x 9 roll-up in the {A_DOORS} gable end, the kit's walk door"),
    # The porch's roof (Dec 2 2026): an open bay of the same kit, its roof carried on two more frame lines on their own
    # legs; the gutters are in "gutters" and its lights in "wiring". Open tube-frame carports, vertical roof, installed:
    # ~$6-8 a sq ft at standard leg heights (a 30 x 20 at ~$3.4-5k, dealer price lists); open-sided metal buildings
    # ~$8-12.50; a Texas steel-building dealer's blog puts a gable extension at $10-15. The 14 ft legs (Dec 26
    # 2026, the boat; $7-12 on 11 ft) and the wind rating push it up from the carport figure. Ask for it as its own line in the kit's quote.
    "porch_roof": ((8, 14), "sq ft", "Open porch: the kit's roof carried 10 ft past the door wall on its own legs, with its trim"),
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
    "doors_insulated": ((3500, 6500), "lot", "Option: insulated sectional doors, 12 x 12 and 10 x 9, in place of the roll-ups"),
    "minisplit": ((4000, 7500), "lot", "Option: a ductless mini-split, 1.5-2 tons, on one of the 240 V circuits"),
    "fiberglass": ((1.25, 2.5), "sq ft of wall and roof", "Instead of the foam and its barrier: dealer-installed fiberglass blanket, R-13 walls, R-19 roof"),
}
SITE = ("prep", "trees", "locate", "permits", "access")
FOUNDATION = ("soil", "rock", "fill", "slope", "wall", "stem", "drain", "slab", "apron", "approach", "trench", "dip")
BUILDING = ("tube", "porch_roof", "walk_door")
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
                    corners: list[tuple[float, float]] | None = None, porch: float | None = None) -> dict:
    """Quantities for the slab at site A with its top `level` ft over its "SW" corner's ground, from the lidar.

    `corners` (site ft, NW, NE, SE, SW of the building's own frame: its doors in the SE-SW wall) puts it elsewhere.
    `porch` (ft; site A's PORCH unless corners are given) runs the slab that far past the doors under an open porch, with
    ramps past its edge where it stands over the lawn; 0 gives the two aprons at the doors instead."""
    gft = lambda p: ground.natural(*to_m(p)) / FT  # noqa: E731
    if porch is None:
        porch = PORCH if corners is None and SHED_SITE != "a2" else 0.0
    corners = corners or SITE_A
    nw, ne, se, sw = corners
    ux = ((se[0] - sw[0]) / LENGTH, (se[1] - sw[1]) / LENGTH)
    uy = ((nw[0] - sw[0]) / DEPTH, (nw[1] - sw[1]) / DEPTH)
    at = lambda x, y: (sw[0] + ux[0] * x + uy[0] * y, sw[1] + ux[1] * x + uy[1] * y)  # noqa: E731   # A's frame -> site
    base = gft(sw)
    g = lambda x, y: gft(at(x, y)) - base  # noqa: E731   # ground over the SW corner's
    pipe, _, well = field_features()
    line = LineString([RN, FN])
    top, P = level, porch
    top_at = lambda y: top - PORCH_FALL * max(-y, 0.0)  # noqa: E731   # the slab's top: the porch falls away from the doors
    q = {k: 0.0 for k in FOUNDATION}
    q["corners"] = {k: g(*c) for k, c in (("NW", (0, DEPTH)), ("NE", (LENGTH, DEPTH)), ("SE", (LENGTH, 0)), ("SW", (0, 0)))}
    q["porch"], q["porch_area"] = P, LENGTH * P
    q["cut_run"] = q["cut_max"] = q["edge_min"] = 0.0
    q["approach_strips"] = []

    # Under the slab (and the porch's), 0.5 ft cells: dig to the base's bottom, or fill up to it.
    for i in range(int(LENGTH * 2)):
        for j in range(int(-P * 2), int(DEPTH * 2)):
            y = (j + .5) / 2
            d = g((i + .5) / 2, y) - (top_at(y) - SLAB_SECTION)
            if d > 0:
                q["soil"] += min(d, soil) * 0.25 / 27
                q["rock"] += max(d - soil, 0) * 0.25 / 27
            else:
                q["fill"] -= d * 0.25 / 27
    q["slab"] = LENGTH * (DEPTH + P)

    # The cut sides (the back and the two sides, the porch's too): the swale SWALE_DROP under the slab, then a 2:1 slope
    # up to the ground, or a wall where the slope would come within 10 ft of the septic pipe or the well, or 1 ft of the
    # surveyed line.
    q["wall_len"] = q["wall_max"] = q["h_max"] = 0.0
    sides = [y + .5 for y in range(int(-P), int(DEPTH))]
    edges = ([((x + .5, DEPTH), (0, 1)) for x in range(int(LENGTH))] + [((LENGTH, y), (1, 0)) for y in sides]
             + [((0, y), (-1, 0)) for y in sides])
    for (x, y), (nx, ny) in edges:
        h = g(x + nx * SWALE, y + ny * SWALE) - (top_at(y) - SWALE_DROP)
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
    for (x, y) in ([(k + .5, -P) for k in range(int(LENGTH))] + [(0, y) for y in sides] + [(LENGTH, y) for y in sides]):
        if top_at(y) - SLAB_SECTION - g(x, y) > STEM_FROM:
            q["stem"] += 1

    q["sills"], q["runs"], q["falls"], q["falls_raw"] = [], [], [], []
    if P > 0:
        # Past the porch's edge: the ground there must lie under it, so the rain off the porch runs onto the lawn; at
        # each roll-up, where the edge stands over the lawn, a ramp comes down to it (drive_layout.ramp_runs).
        edge = top_at(-P)
        out = lambda x, r: g(x, -P - r)  # noqa: E731
        q["edge_min"] = min(edge - out(x + .5, 1.0) for x in range(int(LENGTH)))
        runs = ramp_runs(edge, out)
        ramps = []
        for (x0, x1), run in zip(RAMPS, runs):
            xc = (x0 + x1) / 2
            q["sills"].append(edge - out(xc, 0.5))
            q["runs"].append(run)
            if run <= 0:
                q["falls"].append(0.0)
                continue
            fall = (edge - out(xc, run)) / run
            q["falls"].append(fall)
            q["apron"] += (x1 - x0) * run
            ramps.append([(x0, -P), (x1, -P), (x1, -P - run), (x0, -P - run)])
            for k in range(int(run * 2)):
                r = (k + .5) / 2
                dz = (edge - fall * r - SLAB_SECTION) - out(xc, r)
                q["fill"] += max(dz, 0) * 0.5 * (x1 - x0) / 27
                if dz + SLAB_SECTION > STEM_FROM:
                    q["stem"] += 2 * 0.5
        q["falls_raw"] = [q["edge_min"]]
        q["ramps"] = ramps
        # Where the ground rises past the edge (the doors face uphill), the approach is dug down to it at APPROACH at
        # most, across the porch's width, its two sides graded back at CUT_SLOPE:1 and its floor surfaced with rock. The
        # water that runs down it mustn't pond at the edge: up to DIP_MAX ft of cut, a shallow dip graded across it a
        # foot or two out carries it round the building's sides; deeper, a trench drain across the edge, piped round.
        q["cut_run"] = q["cut_max"] = 0.0
        q["approach_strips"] = []   # building A's frame (ft): the dug approach, 0.5 ft strips out from the edge
        for i in range(int(LENGTH * 2)):
            x, r = (i + .5) / 2, 0.25
            r0 = r
            while r < 60:
                d = out(x, r) - (edge + APPROACH * r)
                if d <= 0:
                    break
                q["soil"] += d * 0.25 / 27
                q["approach"] += 0.25
                q["cut_max"] = max(q["cut_max"], d)
                if i in (0, int(LENGTH * 2) - 1):
                    q["soil"] += CUT_SLOPE * d * d / 2 * 0.5 / 27
                r += 0.5
            q["cut_run"] = max(q["cut_run"], r - 0.25)
            if r > r0:
                q["approach_strips"].append([(i / 2, -P), ((i + 1) / 2, -P), ((i + 1) / 2, -P - (r - 0.25)), (i / 2, -P - (r - 0.25))])
        if q["cut_max"] > DIP_MAX:
            q["trench"] = LENGTH + 2.0
        elif q["approach"] > 0:
            q["dip"] = 1
    else:
        # The aprons (drive_layout's APRON_WEST and APRON_EAST), lengthened into ramps where the doors stand high: each
        # falls from the sill to the lawn at APPROACH at most; the base under them is filled up from the ground, and a
        # ramp's sides take stem walls where it stands more than STEM_FROM over the ground.
        (w0, w1, wd), (e0, _, ed) = APRON_WEST, APRON_EAST
        legacy = [[(w0, 0.0), (w1, 0.0), (w1, -wd), (w0, -wd)], [(e0, 0.0), (LENGTH, 0.0), (LENGTH, -ed), (e0, -ed)]]
        q["ramps"] = legacy
        for (x0, _), (x1, _), (_, y1), _ in legacy:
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
    # The trees: standing canopy over the slab, the cut's slopes and the ramps or aprons, and CLEAR_PAD round them, comes out.
    slab = Polygon([at(0, -P), at(LENGTH, -P), at(LENGTH, DEPTH), at(0, DEPTH)])
    reach = max(CLEAR_PAD, SWALE + CUT_SLOPE * q["h_max"]) if q["h_max"] > 0.25 else CLEAR_PAD
    zone = slab.buffer(reach, join_style=2)
    if q["ramps"]:
        zone = zone.union(unary_union([Polygon([at(x, y) for x, y in a]) for a in q["ramps"]]).buffer(CLEAR_PAD, join_style=2))
    q["trees"] = crown_area(to_m, zone)
    q["pipe"] = slab.distance(Point(pipe))
    q["well"] = slab.distance(Point(well))
    q["line"] = slab.distance(line)
    q["oaks"] = min(slab.distance(Point(o)) for o in OAKS)
    # The feeder: from the meter pole to the panel inside the building, a fifth longer than straight for the trench's
    # bends (round the well), plus the rise at each end.
    q["pole"] = Polygon(corners).distance(Point(to_m.to_site(POLE_M)))
    q["feeder"] = round(1.2 * q["pole"] + 6)
    return q


def estimate(q: dict) -> tuple[list[dict], dict]:
    area = LENGTH * DEPTH
    walls = 2 * (LENGTH + DEPTH) * EAVE + DEPTH * DEPTH / 2 * PITCH - DOORS   # the gable ends' triangles; less the doors
    roof = area / math.cos(math.atan(PITCH))
    qty = {**{k: q[k] for k in FOUNDATION}, "prep": 1, "trees": q.get("trees", 0.0), "locate": 1, "permits": 1, "access": 1, "tube": area, "porch_roof": q.get("porch_area", 0.0), "walk_door": 1,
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


def open_ground(corners, pipe, oak, line, house) -> float:
    """How far (ft, in 1 ft steps up to 40) the open ground in front of the porch reaches, its width the porch's and
    APPROACH_SIDE past it each way, before it comes within OAK_RING of an oak's trunk or KEEP_OUT of the septic pipe (a
    pickup stays off the tank), or crosses the surveyed line or the house."""
    for d in range(1, 41):
        z = Polygon(front_ground(corners, PORCH, APPROACH_SIDE, float(d)))
        if (min(z.distance(Point(o)) for o in (*OAKS, oak)) < OAK_RING or z.distance(Point(pipe)) < KEEP_OUT
                or z.intersects(line) or z.intersects(house)):
            return d - 1.0
    return 40.0


def place(ground: Terrain, to_m: Frame, soil: float, centers, levels) -> list[dict]:
    """Price building A square to the house, its doors under the porch, with its middle at each of `centers` (site ft)
    and its slab's top at each of `levels` (ft over its "SW" corner's ground: the door wall's left end, seen from
    outside), and return the placements that keep the slab and porch 10 ft from the septic pipe, the well, the surveyed
    line and the back line and OAK_CLEAR from the back-lawn oaks, cheapest first, each with how far the open ground in
    front of its porch reaches (open_ground)."""
    from envelope_plan import HOUSE
    pipe, oak, well = field_features()
    house = Polygon(HOUSE)
    line = LineString([RN, FN])
    back = LineString([RN, PARCEL[3]])   # the back line, north end to south
    nat = ground.natural
    rows = []
    try:
        for cx, cy in centers:
            corners = house_rect(cx, cy)
            fp = Polygon(corners).union(Polygon(porch_poly(corners, PORCH)))
            room = open_ground(corners, pipe, oak, line, house)
            if (fp.distance(Point(pipe)) < KEEP_OUT or fp.distance(Point(well)) < KEEP_OUT or fp.distance(line) < LINE_CLEAR
                    or fp.distance(back) < BACK_CLEAR or min(fp.distance(Point(o)) for o in OAKS) < OAK_CLEAR):
                continue
            cache: dict = {}

            def cached(x, y, cache=cache):
                k = (round(x, 4), round(y, 4))
                if k not in cache:
                    cache[k] = nat(x, y)
                return cache[k]
            ground.natural = cached   # the same ground points at every level: sample them once
            for lev in levels:
                q = site_quantities(ground, to_m, lev, soil, corners, PORCH)
                _, t = estimate(q)
                rows.append({"cx": round(cx, 2), "cy": round(cy, 2), "level": round(lev, 2), "likely": t["likely"][0],
                             "turnkey": t["turnkey"][0], "foundation": t["foundation"][0], "feeder": q["feeder"],
                             "trees": q["trees"], "dig": q["soil"] + q["rock"], "fill": q["fill"], "wall": q["wall_len"],
                             "stem": q["stem"], "ramps": sum(q["runs"]), "pipe": q["pipe"], "well": q["well"],
                             "line": q["line"], "oaks": q["oaks"], "back": fp.distance(back), "room": room,
                             "approach": q["approach"], "cut": q["cut_max"]})
    finally:
        ground.__dict__.pop("natural", None)   # back to the class's method
    return sorted(rows, key=lambda r: r["likely"])


def search(ground: Terrain, to_m: Frame, soil: float) -> None:
    """Coarse, then fine: the cheapest placements square to the house, and the plan's for comparison."""
    k = lambda v: f"${v / 1000:,.1f}k"  # noqa: E731
    levels = [0.1 * i for i in range(-10, 26)]
    coarse = place(ground, to_m, soil, [(76.0 + 3 * i, 124.0 + 3 * j) for i in range(24) for j in range(20)], levels)
    b = next(r for r in coarse if r["room"] >= A_APPROACH)
    fine = place(ground, to_m, soil, [(b["cx"] + 0.5 * i, b["cy"] + 0.5 * j) for i in range(-6, 7) for j in range(-6, 7)],
                 [b["level"] + 0.05 * i for i in range(-3, 4)])
    every = fine + coarse
    fine, coarse = [r for r in fine if r["room"] >= A_APPROACH], [r for r in coarse if r["room"] >= A_APPROACH]
    best = min(fine + coarse, key=lambda r: r["likely"])
    plan = place(ground, to_m, soil, [A_CENTER], levels)
    seen, out = set(), []
    for r in sorted(fine + coarse, key=lambda r: r["likely"]):
        key = (round(r["cx"] / 3), round(r["cy"] / 3))
        if key in seen:
            continue
        seen.add(key)
        out.append(r)
        if len(out) == 10:
            break
    rows = [{"middle (site x, y)": f"{r['cx']:g}, {r['cy']:g}", "slab over the door wall's south corner (ft)": r["level"],
             "dig / fill (cu yd)": f"{r['dig']:.0f} / {r['fill']:.0f}", "wall / stem (ft)": f"{r['wall']:.0f} / {r['stem']:.0f}",
             "ramps (ft)": f"{r['ramps']:g}", "trees (sq ft)": round(r["trees"]), "feeder (ft)": r["feeder"],
             "open / back / line / pipe / well / oaks (ft)": f"{r['room']:.0f} / {r['back']:.1f} / {r['line']:.1f} / {r['pipe']:.1f} / {r['well']:.1f} / {r['oaks']:.1f}",
             "approach dug (sq ft, deepest)": f"{r['approach']:.0f}, {r['cut']:.1f}",
             "foundation": k(r["foundation"]), "trade by trade": k(r["likely"]), "turnkey": k(r["turnkey"])} for r in out]
    cfg = dict(tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, fmt_str_lengths=40, tbl_width_chars=260, tbl_rows=-1,
               tbl_cols=-1)
    click.echo(f"{len(coarse) + len(fine)} placements priced (square to the house, the doors {A_DOORS} under a {PORCH:g} ft porch; the slab and "
               f"porch {LINE_CLEAR:g} ft from the line, {KEEP_OUT:g} ft from the pipe and the well, {BACK_CLEAR:g} ft from the back line, "
               f"{OAK_CLEAR:g} ft from the back-lawn oaks; {A_APPROACH:g} ft of open ground past the porch's edge, {OAK_RING:g} ft from the "
               f"oaks' trunks and {KEEP_OUT:g} ft from the pipe). The cheapest, ~3 ft apart:")
    with pl.Config(**cfg):
        click.echo(pl.DataFrame(rows))
    # Within TIE of the cheapest is a tie (the lidar's +/-0.5 ft moves more than that): of those, the one with the most
    # room to the well, the septic pipe and the oaks.
    pick = max((r for r in fine + coarse if r["likely"] <= best["likely"] + TIE),
               key=lambda r: min(r["pipe"], r["well"], r["oaks"] - (OAK_CLEAR - KEEP_OUT)))
    ref = A_AS_BUILT["SW"]
    click.echo("\nThe cheapest with this much open ground past the porch's edge (the most any placement gets is "
               f"{max(r['room'] for r in every):.0f} ft):")
    for a in APPROACHES:
        ok = [r for r in every if r["room"] >= a - 0.01]
        if ok:
            r = min(ok, key=lambda r: r["likely"])
            click.echo(f"  {a:>4g} ft: A_CENTER = ({r['cx']:g}, {r['cy']:g}), slab {r['level']:.2f} ft over the {ref} corner, {k(r['likely'])} "
                       f"(turnkey {k(r['turnkey'])}); open {r['room']:.0f}, back {r['back']:.1f}, line {r['line']:.1f}, pipe {r['pipe']:.1f}, "
                       f"well {r['well']:.1f}, oaks {r['oaks']:.1f} ft; approach dug {r['approach']:.0f} sq ft")
    if plan:
        p = plan[0]
        click.echo(f"\nThe plan (envelope_plan A_CENTER {A_CENTER}) at its best level, {p['level']:.2f} ft: {k(p['likely'])}; "
                   f"the cheapest, {k(best['likely'])}, saves {k(p['likely'] - best['likely'])}.")
    click.echo(f"Cheapest: A_CENTER = ({best['cx']}, {best['cy']}), SLAB_OVER_LOW = {best['level']:.2f} ({k(best['likely'])}). Within ${TIE} "
               f"of it, the most room to the well, the pipe and the oaks: A_CENTER = ({pick['cx']}, {pick['cy']}), SLAB_OVER_LOW = "
               f"{pick['level']:.2f} ({k(pick['likely'])}, turnkey {k(pick['turnkey'])}; open {pick['room']:.0f}, back {pick['back']:.1f}, line {pick['line']:.1f}, pipe {pick['pipe']:.1f}, "
               f"well {pick['well']:.1f}, oaks {pick['oaks']:.1f} ft).")


@click.command()
@click.option("--level", default=SLAB_OVER_LOW, show_default=True, help="The slab's top over the ground at the door wall's left end, seen from outside (ft).")
@click.option("--soil", default=SOIL, show_default=True, help="Ft of soil over the soft rock; deeper cut is priced as rock.")
@click.option("--detail/--no-detail", default=True, show_default=True, help="Print the line items.")
@click.option("--place", is_flag=True, help="Search the placement square to the house and the slab's level for the least cost.")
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
        names = A_AS_BUILT if q["porch"] else {n: n for n in c}   # as built
        hi = max(c, key=c.get)
        click.echo(f"{DEPTH:g} x {LENGTH:g} x {EAVE:g} ft = {LENGTH * DEPTH:,.0f} sq ft"
                   + (f", and a {LENGTH:g} x {q['porch']:g} ft open porch past its doors" if q["porch"] else "")
                   + f". The ground over the {names['SW']} corner's: " + ", ".join(f"{names[n]} {v:+.1f}" for n, v in c.items()) + " ft (2017 lidar).")
        click.echo(f"The slab's top {level:g} ft over the {names['SW']} corner: the {names[hi]} corner cut {c[hi] - level:.1f} ft "
                   f"({c[hi] - level + SLAB_SECTION:.1f} to the base's bottom).")
        if q["porch"]:
            ends = f"{names['SW'][0] if A_DOORS == 'east' else 'N'}, {names['SE'][0]}".replace("S", "south").replace("N", "north")
            click.echo(f"The porch falls {100 * PORCH_FALL:g}% to its edge, which stands " + ", ".join(f"{v:+.1f}" for v in q["sills"])
                       + f" ft over the ground just past it at the roll-ups ({ends}); ramps down " + ", ".join(f"{r:g}" for r in q["runs"])
                       + " ft out (0: none)."
                       + (f" Where the ground rises past it, the approach is dug down to it at {100 * APPROACH:g}% at most: "
                          f"{q['approach']:.0f} sq ft, up to {q['cut_max']:.1f} ft deep, {q['cut_run']:g} ft out, with "
                          + (f"a {q['trench']:g} ft trench drain across the edge." if q["trench"] else "a shallow dip across it.")
                          if q["approach"] else ""))
        else:
            click.echo("Door sills " + ", ".join(f"{v:.1f}" for v in q["sills"]) + " ft (west apron, east apron).")
        click.echo(f"Dig {q['soil']:.0f} cu yd of soil and {q['rock']:.0f} of rock (soil {soil:g} ft deep); fill {q['fill']:.0f} cu yd; "
                   f"slope {q['slope']:.0f} ft; wall {q['wall_len']:.0f} ft, up to {q['wall_max']:.1f} ft; stem walls {q['stem']:.0f} ft.")
        click.echo(f"{q['line']:.1f} ft from the surveyed line, {q['pipe']:.1f} from the septic pipe, {q['well']:.1f} from the well, "
                   f"{q['oaks']:.1f} from the back-lawn oaks, {q['pole']:.0f} from the meter pole (a {q['feeder']:.0f} ft feeder).")
        click.echo(f"\nOn a slab dug into the high side, {level:g} ft over the {names['SW']} corner (the plan)")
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

    def balance(lev):
        qq = site_quantities(ground, to_m, lev, soil)
        return abs(qq["soil"] + qq["rock"] - qq["fill"])
    flat = min((round(0.1 * i, 1) for i in range(-10, 31)), key=balance)
    cases = [("dig into the high side (the plan)", level), ("balanced cut and fill", flat),
             ("build the low side up: level with the high corner", round(max(corners.values()) + 0.33, 2))]
    out = []
    for name, lev in cases:
        qq = site_quantities(ground, to_m, lev, soil)
        _, t = estimate(qq)
        out.append({"slab": name, "top over the door wall's south corner (ft)": lev, "dig (cu yd)": f"{qq['soil'] + qq['rock']:.0f}", "fill (cu yd)": f"{qq['fill']:.0f}",
                    "wall / stem (ft)": f"{qq['wall_len']:.0f} / {qq['stem']:.0f}",
                    "door aprons or ramps (ft out)": ", ".join(f"{r:g}" for r in qq["runs"]),
                    "site work and slab": fmt(t["foundation"]), "turnkey, likely": fmt(t["turnkey"])})
    click.echo("\nDig in, or build up? The same building, its slab at three levels:")
    with pl.Config(**{**cfg, "fmt_str_lengths": 50}):
        click.echo(pl.DataFrame(out))


if __name__ == "__main__":
    main()
