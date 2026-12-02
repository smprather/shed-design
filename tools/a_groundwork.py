# /// script
# requires-python = ">=3.11"
# dependencies = ["rich-click", "polars", "pillow", "numpy", "shapely"]
# ///
"""Groundwork for building A (owner, Nov 2 2026): the house's buried power line moved round it, then the crushed-rock
base for its slab, laid out from the surveyed line. All of it is hired out under a general contractor (Dec 2 2026);
site/building-a-groundwork.md is the step-by-step and the parts list, and this script makes its numbers. Since Dec 2 2026
the building stands parallel to the house with its doors in the east gable end, facing the house, under a 10 ft open
porch: the slab runs on under the porch, and the approach is graded down to its edge where the ground rises past it.

- **Layout:** each corner's distance along the surveyed US-290 line from the lot's NW corner and square in from it,
  and from the back line, the diagonals, and the well and the septic pipe as checks.
- **The power line:** the owner's buried line runs from the meter pole at the NW fence corner to the house's NW corner;
  drawn straight it passes over the well and under the building. ROUTE is a new run in conduit down the back strip,
  behind the building (west of it) and round its south side, 3 ft or more off the dig, the slab and the porch, 10 ft
  off the septic pipe, 12 ft off the twin oak and the back-lawn oaks, 2 ft inside the lot lines, clear of the well's
  ring and the planned back-line trees, in trenchable legs. The building's own feeder and a data conduit share its
  first leg, then branch east, square to it, to the panel just inside the back (west) wall by the north corner
  (feeder_path, PANEL_AT). The real route waits on the locate and the sprinkler plan.
- **The base:** STRIP of topsoil off the pad, the high side dug down to the base's bottom, and crushed limestone
  base built up to BASE under the slab's bottom (thicker where the ground is low), PAD_OVER past the slab's and the
  porch's edges; the same under any ramps. Plus the swale's French drain to daylight.

All from the 2017 lidar (+/-0.5 ft) and the survey and field shots (+/-2 ft). Writes site/a-groundwork.png.

Run: uv run tools/a_groundwork.py
"""

import json
import math
from itertools import pairwise

import numpy as np
import polars as pl
import rich_click as click
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from drive_layout import CUT_SLOPE, PORCH, PORCH_FALL, SLAB_OVER_LOW, SWALE, SWALE_DROP
from drive_plan import trees
from envelope_plan import A_AS_BUILT, A_DOORS, FN, PARCEL, RN, SITE_A, SITE_A_FRONT
from front_plan import SurveyFrame
from plan3d import CANOPY, FT, KEEP_OUT, TERRAIN, Canopy, Frame, Terrain, field_features, planting
from shed_cost import OAK_CLEAR, OAKS, POLE_M, SOIL, site_quantities
from site_plan import (CYAN, GREEN, MAGENTA, ORANGE, RED, REPO, WHITE, YELLOW, Plan, draw_field, draw_survey,
                       site, st)

OUT = REPO / "site" / "a-groundwork.png"
IRRIGATION = REPO / "site" / "irrigation-2017.json"   # the sprinklers, from the 2017 plan (irrigation_plan.py)
BLUE = (90, 170, 255)
VIEW = (40, 88, 200, 212)
SIZE = 30.0          # ft: the 30 x 30 kit
SLAB = 5 / 12        # ft: the slab (5 in, owner, Dec 2 2026)
BASE = 4 / 12        # ft: crushed base under the slab at its thinnest (drive_layout.SLAB_SECTION = SLAB + BASE)
STRIP = 4 / 12       # ft of topsoil and roots stripped off everything the base goes on
PAD_OVER = 1.0       # ft: the base runs this far past the slab's edges, for the forms' stakes
RAMP_SLAB = 5 / 12   # ft: the ramps' concrete, like the slab's
TONS_PER_YD = 1.9    # tons of crushed limestone base per compacted cu yd, at its working moisture
WASTE = 1.10         # order this much more
DRAIN_DEEP = 1.0     # ft: the French drain's trench under the swale's floor, 1 ft wide
STONE_TONS = 1.4     # tons of washed 3/4 in stone per cu yd
CELL = 0.5           # ft

# Corner names as built, for SITE_A's corners in building A's own frame ([NW, NE, SE, SW] there).
NAMES = tuple(A_AS_BUILT[n] for n in ("NW", "NE", "SE", "SW"))
# The power line, site ft. The meter pole (shed_cost.POLE_M) to the house's NW corner (field point A), down the back
# strip behind the building, then across the back lawn south of it and of the back-lawn oaks (Dec 2 2026). PULL_BOX
# splits it so neither pull has more than 360 degrees of bends (NEC 352.26).
ROUTE = [(61.8, 105.5), (62.0, 182.0), (79.0, 191.0), (116.0, 197.0), (172.0, 199.0), (178.0, 191.0),
         (178.0, 172.0), (181.5, 169.5)]
PULL_BOX = 3          # index in ROUTE
PANEL_AT = (26.0, 29.5)   # the panel's stub-up in building A's frame (ft): x along the door wall from its south end, y in
                          # from it: just inside the back (west) wall, 4 ft from the north wall, nearest the meter pole


def a_frame():
    """Building A's frame: x along the door wall from its left end seen from outside (its "SW" corner), y in from it
    (ft) -> site ft."""
    nw, _, se, sw = SITE_A
    ux = ((se[0] - sw[0]) / SIZE, (se[1] - sw[1]) / SIZE)
    uy = ((nw[0] - sw[0]) / SIZE, (nw[1] - sw[1]) / SIZE)
    return lambda x, y: (sw[0] + ux[0] * x + uy[0] * y, sw[1] + ux[1] * x + uy[1] * y)


def feeder_path() -> list:
    """The building's feeder and data conduits (site ft): the shared trench from the pole down the back strip, then
    square off it to 1 ft outside the back wall, and up through the slab at the panel's stub-up."""
    at = a_frame()
    out = at(PANEL_AT[0], SIZE + 1.0)
    first = LineString(ROUTE[:2])
    b = first.interpolate(first.project(Point(out)))
    return [ROUTE[0], (b.x, b.y), out, at(*PANEL_AT)]


def cut_edges() -> list:
    """The cut sides' 1 ft edges in building A's frame, each (start, outward normal, along): the back (east), then the
    south and north sides, the porch's too."""
    sides = range(int(-PORCH), int(SIZE))
    return ([((k, SIZE), (0, 1), (1, 0)) for k in range(int(SIZE))] + [((SIZE, k), (1, 0), (0, 1)) for k in sides]
            + [((0, k), (-1, 0), (0, 1)) for k in sides])


def work_zone(gft, top_at, qs: dict):
    """What's dug and built (site ft): the slab and the porch's, the swale and the cut's 2:1 slopes round the sides and
    the back, the ramps and the dug approach (shed_cost.site_quantities's q["ramps"], q["approach_strips"]). Returns it,
    the ramps and the cut edges."""
    at = a_frame()
    P = PORCH
    quads = []
    edges = cut_edges()
    for (x, y), (nx, ny), (tx, ty) in edges:
        h = gft(at(x + tx / 2 + nx * SWALE, y + ty / 2 + ny * SWALE)) - (top_at(y + ty / 2) - SWALE_DROP)
        r = SWALE + CUT_SLOPE * max(h, 0.0)
        quads.append(Polygon([at(x, y), at(x + tx, y + ty), at(x + tx + nx * r, y + ty + ny * r), at(x + nx * r, y + ny * r)]))
    ramps = [Polygon([at(*q) for q in a]) for a in qs["ramps"]]
    dug = [Polygon([at(*q) for q in a]) for a in qs.get("approach_strips", [])]
    slab = Polygon([at(0, -P), at(SIZE, -P), at(SIZE, SIZE), at(0, SIZE)])
    return unary_union([slab, *quads, *ramps, *dug]).buffer(0.3).buffer(-0.3), ramps, edges


def bends(pts: list[tuple[float, float]]) -> float:
    """Degrees of bend along a polyline."""
    out = 0.0
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        h1, h2 = math.atan2(b[1] - a[1], b[0] - a[0]), math.atan2(c[1] - b[1], c[0] - b[0])
        out += abs(math.degrees((h2 - h1 + math.pi) % (2 * math.pi) - math.pi))
    return out


def crossings(a, b) -> int:
    """How many times two lines cross."""
    x = a.intersection(b)
    return 0 if x.is_empty else len(getattr(x, "geoms", [x]))


def table(rows: list[dict]) -> None:
    with pl.Config(tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, fmt_str_lengths=90,
                   tbl_width_chars=200, tbl_rows=-1, tbl_cols=-1):
        click.echo(pl.DataFrame(rows))


@click.command()
@click.option("--base", "base_in", default=BASE * 12, show_default=True, help="Crushed base under the slab at its thinnest (in).")
@click.option("--strip", "strip_in", default=STRIP * 12, show_default=True, help="Topsoil stripped off (in).")
@click.option("--soil", default=SOIL, show_default=True, help="Ft of soil over the soft limestone (Brackett: 10-20 in).")
def main(base_in: float, strip_in: float, soil: float) -> None:
    """Print the layout ties, the power route and the base's quantities, and draw the map."""
    global BASE, STRIP
    BASE, STRIP = base_in / 12, strip_in / 12
    ground, to_m, sf = Terrain(TERRAIN), Frame(), SurveyFrame()
    gft = lambda p: ground.natural(*to_m(p)) / FT  # noqa: E731   # lidar ground, ft over the datum
    at = a_frame()
    P = PORCH
    corner = dict(zip(NAMES, SITE_A))   # as built
    ref = A_AS_BUILT["SW"]              # the corner the slab's level is taken from: the door wall's left end
    pipe, oak, well = field_features()
    pole = to_m.to_site(POLE_M)
    bldg = Polygon(SITE_A)
    top = gft(corner[ref]) + SLAB_OVER_LOW   # the slab's top at the door wall
    top_at = lambda y: top - PORCH_FALL * max(-y, 0.0)  # noqa: E731   # the porch falls away from the doors
    qs = site_quantities(ground, to_m, SLAB_OVER_LOW, soil)
    pl_, pr_ = f"porch's {A_AS_BUILT['SW']}", f"porch's {A_AS_BUILT['SE']}"   # the porch's outer corners, left and right
    spots = {f"{A_AS_BUILT[k]} corner": xy for k, xy in (("SW", (0, 0)), ("NW", (0, SIZE)), ("NE", (SIZE, SIZE)), ("SE", (SIZE, 0)))}
    spots |= {f"{pl_} corner": (0, -P), f"{pr_} corner": (SIZE, -P)}   # building A's frame
    nearest = lambda x, y: min(spots, key=lambda k: math.dist(spots[k], (x, y)))  # noqa: E731
    ends = tuple("south" if A_AS_BUILT[k][0] == "S" else "north" for k in ("SW", "SE"))   # the door wall's left, right ends
    click.echo(f"Building A, 30 x 30 and a {P:g} ft open porch past its doors ({A_DOORS}), its slab's top {SLAB_OVER_LOW:g} ft over "
               f"the {ref} corner's ground ({top + ground.z0:.1f} ft NAVD88, 2017 lidar +/-0.5 ft); the porch falls "
               f"{100 * PORCH_FALL:g}% to its edge.")

    # --- Layout: from the lot's NW corner along the surveyed north line, square in from it, and in from the back line ---
    u = np.subtract(FN, RN) / np.linalg.norm(np.subtract(FN, RN))
    n = np.array([-u[1], u[0]])
    if np.dot(np.subtract(np.mean(SITE_A, axis=0), RN), n) < 0:
        n = -n
    back = LineString([RN, PARCEL[3]])
    ties = [*((k, corner[k]) for k in ("NW", "NE", "SE", "SW")), *sorted([(pl_, at(0, -P)), (pr_, at(SIZE, -P))], key=lambda t: t[0][-2:] != "NE")]
    rows = []
    for name, c in ties:
        d = np.subtract(c, RN)
        rows.append({"corner": name, "along the line from the NW lot corner": f"{d @ u:.1f}",
                     "square in from the line": f"{d @ n:.1f}", "in from the back line": f"{back.distance(Point(c)):.1f}",
                     "to the well": f"{math.dist(c, well):.1f}", "to the septic pipe": f"{math.dist(c, pipe):.1f}",
                     "to the meter pole": f"{math.dist(c, pole):.1f}", f"ground over the {ref} corner's": f"{gft(c) - gft(corner[ref]):+.1f}"})
    click.echo("\nLayout (ft; the lines and the NW lot corner from the 1991 survey, staked first; the well and pipe +/-2 ft). "
               f"Diagonals {math.dist(corner['NW'], corner['SE']):.2f} and {math.dist(corner['NE'], corner['SW']):.2f} ft; with the "
               f"porch, {math.dist(at(0, -P), at(SIZE, SIZE)):.2f} and {math.dist(at(SIZE, -P), at(0, SIZE)):.2f}:")
    table(rows)

    # --- What's dug: the cut and its 2:1 slopes round the north, east and south sides, the slab, the porch, the ramps ---
    work, ramps, edges = work_zone(gft, top_at, qs)

    # --- The power line ---
    straight = LineString([pole, ROUTE[-1]])
    route = LineString(ROUTE)
    feeder = feeder_path()
    sft = [sf.from_site(p) for p in ROUTE]
    tr = [{**t, "site": site([st(*t["st"])])[0]} for t in trees(sf, to_m)]
    near = min(tr, key=lambda t: route.distance(Point(t["site"])))
    can = Canopy(CANOPY)
    steps = np.arange(0.5, route.length, 1.0)
    under = sum(can.at(*to_m(route.interpolate(d).coords[0]), 0.5) > 4.0 for d in steps)
    back_trees = [t["site"] for t in planting()[0]]
    click.echo(f"\nThe house's power line. Drawn straight (the owner's endpoints) it's {straight.length:.0f} ft, passing "
               f"{straight.distance(Point(well)):.1f} ft from the well and {straight.intersection(bldg).length:.0f} ft under the "
               f"building ({straight.intersection(work).length:.0f} ft through the dig, the slab, the porch and the ramps).")
    click.echo(f"Straight, it would pass {straight.distance(work):.1f} ft from the dig and "
               f"{straight.distance(Polygon(SITE_A).union(Polygon([at(0, -P), at(SIZE, -P), at(SIZE, 0), at(0, 0)]))):.1f} ft from "
               "the slab and the porch: if the locate finds it there, 3 ft or more clear of the work, it can stay (hand-dug round) "
               "and the new run isn't needed.")
    legs = [{"leg": f"{k + 1}", "from (x, y)": f"{a[0]:.0f}, {a[1]:.0f}", "to": f"{b[0]:.0f}, {b[1]:.0f}",
             "ft": f"{math.dist(a, b):.1f}"} for k, (a, b) in enumerate(pairwise(ROUTE))]
    table(legs)
    first, second = ROUTE[:PULL_BOX + 1], ROUTE[PULL_BOX:]
    click.echo(f"New run: {route.length:.0f} ft of trench, ~{route.length + 12:.0f} ft of conduit with the risers. Bends: "
               f"{bends(first) + 90:.0f} degrees pole to the pull box, {bends(second) + 90:.0f} box to the house (with a 90 at "
               f"each riser; NEC limit 360 between pull points).")
    click.echo(f"Clear of: the dig, the slab, the porch and the ramps by {route.distance(work):.1f} ft; the well "
               f"{route.distance(Point(well)):.1f}; the septic pipe {route.distance(Point(pipe)):.1f}; the twin oak's main trunk "
               f"{route.distance(Point(oak)):.1f}; the back-lawn oaks {min(route.distance(Point(o)) for o in OAKS):.1f}; the back-line "
               f"tree spots {min(route.distance(Point(p)) for p in back_trees):.1f}; the nearest tree ({near['name']}) "
               f"{route.distance(Point(near['site'])):.1f}; the lot lines {min(route.distance(LineString([a, b])) for a, b in pairwise([*PARCEL[1:], PARCEL[0]])):.1f}. "
               f"Under standing canopy (lidar, > 4 m): {under} ft.")
    shared, branch, inside = (math.dist(feeder[0], feeder[1]), math.dist(feeder[1], feeder[2]), math.dist(feeder[2], feeder[3]))
    click.echo(f"The building's feeder and data conduits share the first {shared:.0f} ft, then branch {branch:.0f} ft east, square "
               f"to the trench, to the back wall ({LineString(feeder[1:3]).distance(Point(well)):.1f} ft from the well) and come up "
               f"through the slab {inside:.1f} ft in, at the panel's stub-up just inside the back wall, 4 ft from the north wall: "
               f"{shared + branch + inside:.0f} ft in all. (Survey (s, t) of the route's ends: {sft[0][0]:.0f}, "
               f"{sft[0][1]:.0f} and {sft[-1][0]:.0f}, {sft[-1][1]:.0f}.)")

    # --- The base: 0.5 ft cells over the slab, the porch and PAD_OVER past them ---
    dig = base = rock = 0.0
    thick, deep = [], []
    for x in np.arange(-PAD_OVER + CELL / 2, SIZE + PAD_OVER, CELL):
        for y in np.arange(-P - PAD_OVER + CELL / 2, SIZE + PAD_OVER, CELL):
            g = gft(at(x, y))
            sb = top_at(min(max(y, -P), SIZE)) - SLAB   # the slab's bottom
            e = max(g - (sb - BASE), STRIP)             # dig to the base's bottom, or at least strip the topsoil
            t = sb - (g - e)                            # base from the dug ground up to the slab's bottom
            dig += e * CELL * CELL
            base += t * CELL * CELL
            rock += max(e - soil, 0.0) * CELL * CELL
            deep.append((e, x, y))
            if 0 <= x <= SIZE and -P <= y <= SIZE:
                thick.append((t, x, y))
    r_dig = r_base = r_area = 0.0
    edge = top_at(-P)
    falls = [f for f, r in zip(qs["falls"], qs["runs"]) if r > 0]
    for a, fall in zip(qs["ramps"], falls):
        (x0, _), (x1, _), (_, y1), _ = a
        for x in np.arange(x0 + CELL / 2, x1, CELL):
            for r in np.arange(CELL / 2, -P - y1, CELL):
                g = gft(at(x, -P - r))
                rtop = edge - fall * r
                e = max(g - (rtop - RAMP_SLAB - BASE), STRIP)
                r_dig += e * CELL * CELL
                r_base += (rtop - RAMP_SLAB - (g - e)) * CELL * CELL
                r_area += CELL * CELL
    yd = lambda v: v / 27  # noqa: E731
    tons = lambda v: yd(v) * TONS_PER_YD * WASTE  # noqa: E731
    pad = (SIZE + 2 * PAD_OVER) * (SIZE + P + 2 * PAD_OVER)
    tmax, deepest = max(thick), max(deep)
    lanes = " and ".join(f"{100 * f:.0f}% over {r:g} ft" if r > 0 else "none" for f, r in zip(qs["falls"], qs["runs"]))
    dug = (f" Where the ground rises past the porch's edge, the approach is graded down to it at 10% at most: {qs['approach']:.0f} "
           f"sq ft, up to {qs['cut_max']:.1f} ft deep and {qs['cut_run']:g} ft out, "
           + (f"with a {qs['trench']:g} ft trench drain across the edge." if qs["trench"] else
              "with a shallow dip across it a foot or two out, falling round the building's side to the swale.")) if qs["approach"] else ""
    click.echo(f"\nThe base: {pad:,.0f} sq ft under the slab and the porch ({SIZE:g} x {SIZE + P:g} and {PAD_OVER:g} ft past "
               f"them), {r_area:,.0f} sq ft under the ramps. Topsoil stripped {STRIP * 12:.0f} in; base at least {BASE * 12:.0f} in, "
               f"compacted; under the slab it's {min(thick)[0] * 12:.0f}-{tmax[0] * 12:.0f} in thick (thickest at the "
               f"{nearest(tmax[1], tmax[2])}, where the ground is low). Ramps from the porch's edge down to the lawn: {lanes} "
               f"(the {ends[0]} door, the {ends[1]}).{dug}")
    q = [{"": "under the slab and the porch", "dig (cu yd, in place)": f"{yd(dig):.1f}", "base (cu yd, compacted)": f"{yd(base):.1f}",
          "base to order (tons)": f"{tons(base):.0f}"},
         {"": "under the ramps", "dig (cu yd, in place)": f"{yd(r_dig):.1f}", "base (cu yd, compacted)": f"{yd(r_base):.1f}",
          "base to order (tons)": f"{tons(r_base):.0f}"},
         {"": "in all", "dig (cu yd, in place)": f"{yd(dig + r_dig):.1f}", "base (cu yd, compacted)": f"{yd(base + r_base):.1f}",
          "base to order (tons)": f"{tons(base + r_base):.0f}"}]
    table(q)
    click.echo(f"The deepest dig is {deepest[0]:.1f} ft, at the {nearest(deepest[1], deepest[2])}; with {soil:g} ft of soil, "
               f"~{yd(rock):.1f} cu yd of it is the soft limestone under it (a loader's bucket rips weathered rock; a hard ledge "
               "wants a mini-excavator's rock bucket).")

    # --- The dig round the cut sides, and the swale's French drain ---
    swale = slope = 0.0
    cut = []
    for (x, y), (nx, ny), (tx, ty) in edges:
        xm, ym = x + tx / 2, y + ty / 2
        h = gft(at(xm + nx * SWALE, ym + ny * SWALE)) - (top_at(ym) - SWALE_DROP)
        if h > 0.25:
            swale += SWALE * h
            slope += CUT_SLOPE * h * h / 2
            cut.append((xm, ym, nx, ny))
    click.echo(f"Round the cut sides: the swale {yd(swale):.1f} cu yd and its 2:1 slope {yd(slope):.1f} cu yd more dig; with the "
               f"pad, the ramps and the approach, {yd(dig + r_dig + swale + slope) + qs['approach'] * qs['cut_max'] / 2 / 27:.0f} cu yd "
               "to spread on the lot (not on the drainfield or the oaks' roots).")
    # The drain: one pipe under the swale along the cut side (the north, where the ground rises), from the porch's edge
    # round the back corner and along the back wall to the low corner (perforated where there's cut, solid where there's
    # little), then out to daylight at 1% or more. The approach's dip drains into its start.
    s = SWALE / 2
    hi_side = SIZE if sum(1 for c in cut if c[2] == 1) >= sum(1 for c in cut if c[2] == -1) else 0.0   # x of the cut side
    sx = hi_side + (s if hi_side else -s)
    lo_x = -s if hi_side else SIZE + s
    path = [at(sx, -P), at(sx, SIZE + s), at(lo_x, SIZE + s)]
    perf = sum(1 for c in cut if c[2] == (1 if hi_side else -1) or c[3] == 1)
    run_in = LineString(path).length
    invert = top_at(-P) - SWALE_DROP - DRAIN_DEEP - 0.01 * run_in
    low_name = nearest(*((0, SIZE) if hi_side else (SIZE, SIZE)))
    found = []
    out_dir = -1 if hi_side else 1   # away from the building along its x, past the low corner
    for ang in range(0, 91, 5):      # from straight back (west of a door wall facing east) round to along the side
        for d in np.arange(1.0, 90.0, 1.0):
            a = math.radians(ang)
            q = at(lo_x + out_dir * d * math.sin(a), SIZE + s + d * math.cos(a))
            if gft(q) <= invert - 0.01 * d:
                found.append((d, ang, q))
                break
    # The shortest outlet inside the lot (2 ft in), off the planting. It may cross the power run's trench: the drain goes
    # over the conduit, which lies deeper.
    lot = Polygon(PARCEL).buffer(-2.0)
    clear = [f for f in found if lot.contains(Point(f[2]))
             and min(LineString([path[-1], f[2]]).distance(Point(b)) for b in back_trees) > 3.0]
    outlet, _, out_pt = min(clear or found) if found else (40.0, 0, at(lo_x + out_dir * 40, SIZE + s))
    over = crossings(LineString([path[-1], out_pt]), route)
    stone = perf * 1.0 * DRAIN_DEEP / 27
    side = nearest(*((SIZE, 0) if hi_side else (0, 0)))[:1]
    side = {"N": "north", "S": "south", "E": "east", "W": "west"}[side]
    click.echo(f"\nThe drain: 4 in perforated pipe in washed stone, {DRAIN_DEEP:g} ft under the swale's floor, falling 1% or more "
               f"along the {side} side from the porch's edge and round to the {low_name} along the back wall: {perf} ft perforated "
               f"(where the cut is), {run_in - perf:.0f} ft solid, and {outlet:.0f} ft solid out to daylight past the {low_name}"
               f"{' (crossing over the power run' + chr(39) + 's conduit)' if over else ''}: ~{run_in + outlet:.0f} ft of pipe, "
               f"~{stone:.1f} cu yd ({stone * STONE_TONS * WASTE:.1f} tons) of stone. Where the ground is this flat, a pop-up "
               "emitter nearer in is the cheaper outlet if the pipe can hold some water.")
    drain = [*path, out_pt]

    # --- The sprinklers: the 2017 plan's back-yard zones against the dig, the power run, the feeder and the drain ---
    irr = json.loads(IRRIGATION.read_text()) if IRRIGATION.exists() else None
    if irr:
        near = work.buffer(3.0)
        rows = []
        for z in irr["zones"]:
            lines = unary_union([LineString(q) for q in z["pipes"]])
            rows.append({"zone": z["zone"], "what": z["what"],
                         "heads within 3 ft of the dig, slab, porch or ramps": sum(near.contains(Point(h)) for h in z["heads"]),
                         "pipe there (ft)": f"{lines.intersection(near).length:.0f}",
                         "nearest head to the building (ft)": f"{min(bldg.distance(Point(h)) for h in z['heads']):.0f}",
                         "crosses the power run": crossings(lines, route), "the feeder": crossings(lines, LineString(feeder)),
                         "the drain": crossings(lines, LineString(drain))})
        main_line = LineString(irr["mainline"])
        click.echo("\nThe sprinklers (the 2017 plan, schematic, digitized +/-5-10 ft; irrigation_plan.py). The mainline runs up the "
                   f"lot's south side, {main_line.distance(work):.0f} ft from the dig and {main_line.distance(route):.0f} ft from the power "
                   "run; the back-yard valves sit along it. Cut lines get capped or rejoined with slip couplings.")
        table(rows)

    # --- Map ---
    plan = Plan(view=VIEW)
    plan.grid()
    draw_survey(plan)
    draw_field(plan)
    for c, r, col in ((well, KEEP_OUT, CYAN), (pipe, KEEP_OUT, MAGENTA)):
        x0, y0 = plan.p(c[0] - r, c[1] - r)
        x1, y1 = plan.p(c[0] + r, c[1] + r)
        plan.d.ellipse([x0, y0, x1, y1], outline=col, width=3)
    plan.poly(list(work.exterior.coords)[:-1], ORANGE, fill=(255, 160, 60, 55), width=2)
    pad_c = [at(-PAD_OVER, -P - PAD_OVER), at(SIZE + PAD_OVER, -P - PAD_OVER), at(SIZE + PAD_OVER, SIZE + PAD_OVER),
             at(-PAD_OVER, SIZE + PAD_OVER)]
    plan.poly(pad_c, (200, 200, 200), fill=(220, 220, 220, 70), width=2, dash=True)
    plan.poly([at(0, -P), at(SIZE, -P), at(SIZE, 0), at(0, 0)], YELLOW, fill=(255, 220, 60, 45), width=3, dash=True)
    for rp in ramps:
        plan.poly(list(rp.exterior.coords)[:-1], (255, 235, 200), width=2)
    plan.poly(SITE_A, YELLOW, fill=(255, 220, 60, 90), width=4)
    for p in back_trees:
        px, py = plan.p(*p)
        plan.d.ellipse([px - 5, py - 5, px + 5, py + 5], outline=GREEN, width=2)
    plan.line([pole, ROUTE[-1]], RED, width=3, dash=True)
    plan.line(feeder, (255, 120, 40), width=5)
    if irr:
        for z in irr["zones"]:
            for q in z["pipes"]:
                plan.line(q, BLUE, width=3)
            for hx, hy in z["heads"]:
                px, py = plan.p(hx, hy)
                plan.d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=BLUE, outline=(20, 40, 90), width=2)
            lines = unary_union([LineString(q) for q in z["pipes"]]).intersection(Polygon([(VIEW[0], VIEW[1]), (VIEW[2], VIEW[1]),
                                                                                       (VIEW[2], VIEW[3] - 12), (VIEW[0], VIEW[3] - 12)]))
            if not lines.is_empty:   # the label beside the zone's pipe, at its point nearest the building
                q = lines.interpolate(lines.project(bldg.centroid))
                plan.label(q.x + 1.5, q.y + 3.0, f"zone {z['zone']}", fill=BLUE, size=15)
        plan.line(irr["mainline"], BLUE, width=3, dash=True)
    plan.line(drain, CYAN, width=3, dash=True)
    plan.line(ROUTE, WHITE, width=6)
    bx, by = plan.p(*ROUTE[PULL_BOX])
    plan.d.rectangle([bx - 9, by - 9, bx + 9, by + 9], outline=(20, 20, 20), fill=WHITE, width=2)
    px, py = plan.p(*pole)
    plan.d.rectangle([px - 8, py - 8, px + 8, py + 8], fill=WHITE)
    ux, uy = u
    for name, c in corner.items():
        if name in ("NW", "NE"):   # tied to the north line
            d = np.subtract(c, RN)
            foot = (RN[0] + ux * (d @ u), RN[1] + uy * (d @ u))
            plan.line([foot, c], YELLOW, width=2, dash=True)
        plan.label(c[0] + (1 if name in ("NE", "SE") else -6), c[1] + (-3.5 if name in ("NW", "NE") else 1), name,
                   fill=YELLOW, size=16)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)  # noqa: E731
    plan.label(64, 96, "meter pole and the house's disconnect", fill=WHITE, size=16)
    plan.label(100, 108, "the line, if straight (owner's ends)", fill=(255, 140, 140), size=15)
    plan.label(ROUTE[0][0] + 2, ROUTE[0][1] + 5, "shared trench:\nhouse + building + data", fill=WHITE, size=15)
    fx, fy = feeder[1]
    plan.label(fx + 2, fy - 5.5, "building feeder\nto the panel", fill=(255, 150, 80), size=15)
    bx, by = ROUTE[PULL_BOX]
    plan.label(bx + 2.5, by + 1.5, "pull box", fill=WHITE, size=15)
    nx_, ny_ = mid(ROUTE[PULL_BOX], ROUTE[PULL_BOX + 1])
    plan.label(nx_ - 10, ny_ - 6, "new run in conduit to the house's NW corner", fill=WHITE, size=16)
    cx, cy = bldg.centroid.coords[0]
    plan.label(cx - 7, cy - 2, "A 30 x 30", fill=(255, 235, 140), size=20)
    px_, py_ = at(SIZE / 2 - 4, -P / 2 - 1)
    plan.label(px_ - 2, py_, f"porch,\ndoors\n{A_DOORS}", fill=(255, 235, 140), size=15)
    if ramps:
        rx, ry = ramps[0].centroid.coords[0]
        plan.label(rx - 11, ry - 1, "ramps", fill=(255, 235, 200), size=15)
    fr = Polygon(SITE_A_FRONT)
    plan.poly(SITE_A_FRONT, (140, 255, 140), width=2, dash=True)
    plan.label(fr.bounds[0] + 1, fr.bounds[3] - 3, "kept open: the way in", fill=(140, 255, 140), size=14)
    plan.label(out_pt[0] + 1.5, min(out_pt[1], VIEW[3] - 16), "drain to daylight" + (" (below)" if out_pt[1] > VIEW[3] - 16 else ""),
               fill=CYAN, size=15)
    plan.label(42, 201.5, f"Building A's groundwork (Nov 2 2026; parallel to the house, its doors {A_DOORS} under a porch, Dec 2). White: the "
                          "house's new power run (the box: a pull box). Orange line: the building's feeder. Red dashed: the old line if straight.",
               size=15)
    plan.label(42, 205.5, "Orange area: the dig, slab, porch and approach. Yellow dashed: the porch. Grey dashed: the base, 1 ft past the "
                          "slab. Cyan dashed: the drain. Blue: sprinklers (2017, +/-5-10 ft). Green: planting. Grid 10 ft.", size=15)
    plan.scale_bar()
    plan.img.save(OUT)
    click.echo(f"\nwrote {OUT.relative_to(REPO)} {plan.img.size}")


if __name__ == "__main__":
    main()
