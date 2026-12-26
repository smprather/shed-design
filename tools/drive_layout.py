"""The drive system, redesigned from scratch (owner, Oct 18 2026): the shapes the drive study and the 3D plan share.

The owner's brief: no tree removal; keep loop D (the circle through the open path between the lawn oaks); a
covered porte-cochere on the house front, out to the 45 ft building line, with a lane outside it so a car can
pass a parked one; building A's doors facing the house (east, since Dec 2 2026); and an estate-style drive: gravel
held in a stabilizer grid, bounded by concrete curbs so it never ruts, sinks or spreads into the lawn or the
house. The old drive and the front walk come out.

How it's laid out:
- Two entrances. The south one is new, in the open south lawn (loop D's). The north one stays where the old drive
  meets the street, so the street end doesn't move under the oaks there.
- The forecourt in front of the house: the porte-cochere's covered lane (two cars nose to tail, pavers on a
  concrete base) and the gravel lane outside it. Loop D's legs join it at each end.
- The service drive leaves the north entrance along the old drive's curl around the bulge oak (rebuilt in place,
  no deeper than the old one: those roots have lived beside it for 35 years) to the north court, the old garage
  apron. The court is the septic truck's stop, a turnaround and two guest spaces.
- The shop lane runs west from the court, between the house and the twin oak (outside its 12 ft no-dig), along
  the strip between the septic pipe and the back-lawn oaks to a gravel court in front of building A's porch, at
  grade (Dec 2 2026).

Survey-local (s, t) feet: s back from the front line, t from the south line toward US-290 (site_plan.st).
No heavy imports, so drive_plan.py and plan3d.py can both use it.
"""

import math
import os

from front_layout import catmull_rom, offset

# Candelaria Dr: the plat's 50 ft right-of-way runs from our front line out to s = -50. The asphalt, measured off the
# aerial (its white edge lines at s ~ -20 and -38, +/-1.5 ft), is ~19 ft wide and sits off-center in it. So the
# county's strip between our line and the pavement is ~19.5 ft deep, and every drive crosses it (the old one did).
ROAD = (-38.5, -19.5)          # s range of the pavement
ROAD_LINES = (-20.0, -38.0)    # its white edge lines
ROAD_T = (-640.0, 175.0)       # t range drawn: past the Candelaria lots to the south, as far as the aerial shows it north
STREET_S = ROAD[1]             # the asphalt's near edge: the drive aprons run out to it
LANE = 12.0        # ft: loop D's legs
SERVICE = 10.0     # ft: the service drive and the shop lane, which carry a pickup, a trailer and a septic truck now and then
CURB = 0.67        # ft: concrete ribbon curb, 8 in wide (and ~12 in deep, with rebar)
APRON_TO = 10.0    # ft: the street aprons are concrete from the asphalt to this far inside the front line
# Building A on a concrete slab (owner, Oct 24 2026; it was on pier and beam that morning). Since Dec 2 2026 it stands
# parallel to the house with its doors in the east gable end, facing the house, under a PORCH ft open porch
# (envelope_plan A_CENTER, A_DOORS). Where it stands the ground is nearly flat: ~0.8 ft up to the NE corner and ~0.8 ft
# down to the SW, from the SE corner. So the slab's top sits SLAB_OVER_LOW over the ground at the door wall's south (SE)
# corner, its "SW" corner in building A's own frame: about level with the ground at the doors, filled a little at the
# SW and cut a little at the NE. Past the porch's edge the ground rises a few inches at the north door: the approach is
# graded down to it with a shallow dip across it (shed_cost.py). Where it's cut, a SWALE ft strip runs SWALE_DROP under
# the slab round the north side; past it the cut is graded back at CUT_SLOPE:1 to the natural ground, except where that
# would come within 10 ft of the septic pipe or the well, where a short block wall holds it.
SLAB_OVER_LOW = 0.75   # ft: the slab's top over the ground at the door wall's south (SE) corner, 2017 lidar (shed_cost.py --place, Dec 2 2026)
SLAB_SECTION = 0.75    # ft: a 5 in slab (owner, Dec 2 2026) on 4 in of crushed base
SWALE = 2.0            # ft: the strip round the cut sides
SWALE_DROP = 0.5       # ft below the slab's top
CUT_SLOPE = 2.0        # run per rise of the graded cut
# Its aprons, concrete, falling away from the doors to the lawn (owner, Oct 24 2026): a short one at the west
# roll-up, which the mower drives straight up; and a 10 ft work apron in front of the walk door and the east roll-up,
# where the deck landing was to be, at floor level all the same. The doors since the boat plan was dropped (owner,
# Dec 2 2026): two 10 x 9 roll-ups at 2-12 and 18-28 ft along the south wall, the walk door at 13.5-16.5.
APRON_WEST = (1.0, 13.0, 8.0)    # ft: x from, x to along the south wall; out from it
APRON_EAST = (13.0, None, 10.0)  # to the SE corner
# Site A2 (SHED_SITE=a2, owner, Nov 29 2026): one apron across the whole door wall, deep enough for a pickup to park on
# while it hitches or unhitches the boat's trailer; and in place of the service drive, north court, shop lane and shop
# court, one boat lane from the old curb cut along the existing drive and past the twin oak to the apron. A trailer
# backs in along it and a rig drives out forward (site_a2.py checks it).
SHED_SITE = os.environ.get("SHED_SITE", "a").lower()
A2_APRON = 24.0
BOAT_LANE = [(-19.5, 96.0), (0.0, 99.0), (20.0, 102.0), (40.0, 106.0), (56.0, 106.5), (72.0, 103.5), (88.0, 100.5),
             (104.0, 99.0)]
if SHED_SITE == "a2":
    APRON_WEST = (0.0, 14.5, A2_APRON)
    APRON_EAST = (14.5, None, A2_APRON)
COURT_OUT = 15.0   # ft out past the porch's edge: the gravel court in front of it, with the drive (envelope_plan.A_APPROACH)
COURT_SIDE = 2.0   # ft past the porch's width each way


# Since Dec 2 2026 (owner): building A stands parallel to the house with all its doors in the east gable end, under an
# open porch: the roof carried PORCH ft on past the door wall, over the slab run out the same PORCH ft, falling
# PORCH_FALL away from the doors. Where the porch's edge stands more than RAMP_FROM ft over the lawn, a concrete ramp at
# each roll-up (RAMPS, ft along the door wall) comes down to it at APPROACH at most (shed_cost.py and plan3d.py size them).
PORCH = 10.0
PORCH_FALL = 0.015
RAMP_FROM = 0.25
RAMPS = ((1.0, 14.0), (17.75, 29.75))   # the roll-ups are at 1.5-13.5 (the boat's) and 18.75-28.75 ft
APPROACH = 0.10


def aprons_a(L: float) -> list[list[tuple[float, float]]]:
    """Building A's concrete outside its walls, in its own frame (x along the door wall from its "SW" corner, y in from
    it, ft), for a building L ft long: the porch's slab (site A2: its two aprons)."""
    if SHED_SITE == "a2":
        (w0, w1, wd), (e0, _, ed) = APRON_WEST, APRON_EAST
        return [[(w0, 0.0), (w1, 0.0), (w1, -wd), (w0, -wd)], [(e0, 0.0), (L, 0.0), (L, -ed), (e0, -ed)]]
    return [[(0.0, 0.0), (L, 0.0), (L, -PORCH), (0.0, -PORCH)]]


def ramp_runs(top_edge: float, ground_out) -> list[float]:
    """Each roll-up's ramp past the porch: its length (ft, 0 for none), given the porch edge's top and ground_out(x, r),
    the ground r ft out past the edge at x along the door wall (both in ft on one datum)."""
    runs = []
    for x0, x1 in RAMPS:
        xc = (x0 + x1) / 2
        if top_edge - ground_out(xc, 0.5) <= RAMP_FROM:
            runs.append(0.0)
            continue
        run = 1.0
        while run < 40 and top_edge - APPROACH * run > ground_out(xc, run) + 0.05:
            run += 0.5
        runs.append(run)
    return runs


def approach_a(L: float) -> list[tuple[float, float]]:
    """The whole area in front of building A's doors, in its own frame (ft), for a building L ft long: the porch's slab
    and, with the drive, the gravel court past its edge, where the shop lane comes in."""
    return [(-COURT_SIDE, 0.0), (L + COURT_SIDE, 0.0), (L + COURT_SIDE, -PORCH - COURT_OUT), (-COURT_SIDE, -PORCH - COURT_OUT)]


def approach_a_south_doors(L: float) -> list[tuple[float, float]]:
    """The court in front of the square layout's and the boat plan's south doors (the record, for tow_plan.py): its SE
    corner cut back on a diagonal for an oak, and a stub on its east side for SHOP_LANE_SOUTH_DOORS."""
    return [(-1.0, 0.0), (L + 1.0, 0.0), (L + 5.0, -14.0), (L + 5.0, -16.0), (L - 4.0, -25.0), (-1.0, -25.0)]

# Loop D's legs, centerlines. The south leg comes in from the new curb cut and runs west into the forecourt's south
# end; the north leg leaves the forecourt's north end through the open path between the lone lawn oak and the bulge
# oak (owner's photos, Oct 18) and meets the street at the old drive's curb cut.
SOUTH_LEG = [(STREET_S, 33.0), (-1, 33.0), (12, 32.5), (24, 31.0), (38, 29.5)]
NORTH_LEG = [(39.25, 64.0), (36, 71.5), (30, 77.0), (23, 82.0), (15, 87.0), (7, 91.5), (-2, 95.0), (STREET_S, 95.5)]
# The forecourt: from 33.5 ft back (11.5 ft outside the 45 ft line) to the house, the porch and the front-door recess.
FORECOURT = [(33.5, 23.0), (56.7, 23.0), (56.7, 50.4), (54.5, 50.4), (54.5, 79.0), (33.5, 79.0)]   # stops 12 ft short of the bulge oak
# The porte-cochere: its roof from the 45 ft building line to the house, over the covered lane. Its back eave
# rides just above the porch's and the south rooms' eaves; stone columns like the porch's.
COVER = (45.0, 56.0, 29.5, 78.5)            # s0, s1, t0, t1 of the roof (ft)
COVER_EAVE = 9.6                            # ft above the forecourt: 9 ft clear under the beams
COVER_PITCH = 5 / 12                        # the house's pitch
COVER_COLUMNS = [(45.8, 30.5), (45.8, 54.0), (45.8, 77.5),           # front: centered on the front door
                 (55.3, 30.5), (55.3, 49.5), (55.3, 58.5), (55.3, 77.5)]   # back: framing the door's recess
COLUMN = 1.33                               # ft square, stone
# Pavers on a concrete base: under the cover, and the walk into the front door's recess.
PAVED = [(45.0, 23.0), (56.7, 23.0), (56.7, 50.4), (69.2, 50.4), (69.2, 57.6), (54.5, 57.6), (54.5, 79.0), (45.0, 79.0)]
PARK = [(t, t + 17.0) for t in (31.0, 59.0)]  # the two covered spaces (t ranges), either side of the front door

# The service drive: the north entrance to the north court, around the bulge oak on the old drive's curl.
SERVICE_DRIVE = [(9, 93.0), (20, 97.0), (31, 101.5), (39, 105.5), (47, 108.0), (54, 106.0), (60, 101.5), (66, 99.0)]
# The north court, on the old garage apron: it stops 12 ft from the twin oak's trunks, and 4 ft off the kitchen's
# north wall (the old garage door, which becomes a glass slider), leaving a planted strip under the glass.
NORTH_COURT = [(58.5, 94.5), (80.0, 94.5), (80.0, 106.0), (76.0, 110.0), (58.5, 110.0)]
# The shop lane: the north court to building A's court, past the house's north wall (4-7 ft off it) and the twin
# oak (~12 ft off its trunks), then dead straight along the boat's line to the court in front of the porch (Dec 26 2026:
# the boat backs in along it; Dec 2 - 26 it bowed ~12 ft north on the way). SHOP_LANE_SOUTH_DOORS is the old one,
# to the square layout's south doors and the boat plan's (tow_plan.py draws it).
SHOP_LANE = [(78, 100.0), (92, 99.0), (106, 99.9), (125, 100.2), (150, 100.2), (170, 100.2), (190, 100.2)]   # ends in the
             # shop court, in front of the boat door
SHOP_LANE_SOUTH_DOORS = [(78, 98.5), (91, 99.0), (101, 100.0), (113, 102.0), (126, 104.5), (140, 107.0), (153, 109.0),
                         (163, 108.0), (171, 104.0), (178, 98.0), (185, 93.0)]


# The boat's line (owner, Dec 26 2026: building A back to boat storage, its doors toward Candelaria): from the boat door
# (the south bay, its middle at t 100.2) dead straight past the house's north wall, then the old drive's curl round the
# bulge oak to the old curb cut. A trailer backs in along it from the street and drives out forward (boat_tow.py).
BOAT_LINE = [(190, 100.2), (150, 100.2), (125, 100.2), (106, 100.0), (92, 99.7), (78, 101.6), (64, 104.4), (50, 105.0),
             (36, 102.4), (22, 98.6), (8, 95.8), (-6, 94.8), (-17, 94.8)]


def a_frame(sw, se, nw):
    """Building A's frame -> (s, t), given its SW, SE and NW corners in (s, t)."""
    L, W = math.dist(sw, se), math.dist(sw, nw)
    ux = ((se[0] - sw[0]) / L, (se[1] - sw[1]) / L)
    uy = ((nw[0] - sw[0]) / W, (nw[1] - sw[1]) / W)
    return lambda x, y: (sw[0] + ux[0] * x + uy[0] * y, sw[1] + ux[1] * x + uy[1] * y)


def lane(points, width: float) -> list[tuple[float, float]]:
    """A lane along a centerline, as a closed outline (s, t)."""
    center = catmull_rom(points)
    return offset(center, width / 2) + offset(center, -width / 2)[::-1]


def street_flares(points, width: float, flare: float = 3.0) -> list[tuple[float, float]]:
    """The curb-cut flares at the asphalt: a lane `flare` ft wider each side at the street, tapering in over 12 ft."""
    (s0, t0), (s1, t1) = points[0], points[1]
    n = math.hypot(s1 - s0, t1 - t0)
    u, v = ((s1 - s0) / n, (t1 - t0) / n), (-(t1 - t0) / n, (s1 - s0) / n)
    h, k = width / 2 + flare, 12.0
    return [(s0 + v[0] * h, t0 + v[1] * h), (s0 + u[0] * k + v[0] * width / 2, t0 + u[1] * k + v[1] * width / 2),
            (s0 + u[0] * k - v[0] * width / 2, t0 + u[1] * k - v[1] * width / 2), (s0 - v[0] * h, t0 - v[1] * h)]


def layout(a_corners, shop: bool = True, lane_pts=None) -> dict:
    """Every surface as a shapely shape in (s, t) ft. a_corners: building A's NW, NE, SE and SW corners in (s, t), in its
    own frame. `shop` keeps the shop lane and court; `lane_pts` is the lane's centerline (SHOP_LANE by default)."""
    from shapely.geometry import Polygon, box
    from shapely.ops import unary_union

    from site_plan import HOUSE_ST, PORCH_ST
    nw, ne, se, sw = a_corners
    A = a_frame(sw, se, nw)
    building = Polygon([sw, se, ne, nw])
    a_len = math.dist(sw, se)
    # building A's aprons, priced with it; welded where they meet, so the shapes built round them stay valid
    approach = unary_union([Polygon([A(x, y) for x, y in q]) for q in aprons_a(a_len)]).buffer(0.01, join_style=2).buffer(-0.01, join_style=2)
    court_a = approach_a_south_doors if lane_pts is SHOP_LANE_SOUTH_DOORS else approach_a
    court = Polygon([A(x, y) for x, y in court_a(a_len)]).difference(approach)
    house = Polygon(HOUSE_ST).union(Polygon(PORCH_ST))
    parts = {
        "south leg": Polygon(lane(SOUTH_LEG, LANE)).union(Polygon(street_flares(SOUTH_LEG, LANE))),
        "north leg": Polygon(lane(NORTH_LEG, LANE)).union(Polygon(street_flares(NORTH_LEG[::-1][:2], LANE))),
        "forecourt": Polygon(FORECOURT),
        "service drive": Polygon(lane(SERVICE_DRIVE, SERVICE)),
        "north court": Polygon(NORTH_COURT),
        "shop lane": Polygon(lane(lane_pts or SHOP_LANE, SERVICE)),
        "shop court": court,
    }
    if not shop or SHED_SITE == "a2":
        for k in ("shop lane", "shop court"):
            parts.pop(k)
    if SHED_SITE == "a2":
        for k in ("service drive", "north court"):
            parts.pop(k)
        parts["boat lane"] = Polygon(lane(BOAT_LANE, LANE)).union(Polygon(street_flares(BOAT_LANE[:2], LANE)))
    parts = {k: g.buffer(0).difference(house).difference(approach).difference(building) for k, g in parts.items()}
    drive = unary_union(list(parts.values())).buffer(0.01).buffer(-0.01)
    concrete = drive.intersection(box(STREET_S - 10, -100, APRON_TO, 400))
    paved = Polygon(PAVED).buffer(0).difference(house).intersection(drive.union(Polygon(PAVED))).difference(concrete)
    gravel = drive.difference(concrete).difference(paved)
    edge_free = unary_union([house.buffer(0.7), approach.buffer(0.7), building.buffer(0.7), concrete.buffer(0.3)])
    curbs = gravel.boundary.difference(edge_free)
    return {"parts": parts, "drive": drive.union(paved), "concrete": concrete, "paved": paved, "gravel": gravel,
            "curbs": curbs, "approach": approach, "building": building, "house": house,
            "A": A, "a_len": a_len,
            "cover": box(COVER[0], COVER[2], COVER[1], COVER[3])}
