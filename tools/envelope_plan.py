# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""Where a large building could go, as of the current measurements.

Draws the limits we know (surveyed line minus a 5 ft setback, the back-line easement, the
well, the twin oak's drip line, a 10 ft keep-out around the septic access pipe in case it
marks the tank) plus the edges of the other trees as seen on the aerial (not measured),
and tests sample footprints against them. Same lot-aligned foot grid as site_plan.py.

Run: uv run tools/envelope_plan.py
"""

import json
import math
import os

from drive_layout import PORCH as A_PORCH
from site_plan import (
    CYAN, GREEN, HOUSE, MAGENTA, PARCEL, RED, REPO, SITE_B, WELL, WHITE, YELLOW,
    Plan, draw_field, draw_survey, en_to_site,
)

OUT = REPO / "site" / "envelope.png"
VIEW = (55, 95, 262, 262)
SETBACK = 5.0  # ft inside the surveyed US-290 line
KEEP_OUT = 10.0  # ft around the well and the septic access pipe

RN, FN = PARCEL[2], PARCEL[1]
THETA = math.atan2(FN[1] - RN[1], FN[0] - RN[0])
ALONG = (math.cos(THETA), math.sin(THETA))
INWARD = (-math.sin(THETA), math.cos(THETA))  # into the lot (site y grows southward)

# Edges of the other trees, read off the aerial (not measured, +/-5 ft).
STRIP_TREE_EDGE_Y = 148.0
BACK_LAWN_OPEN = [(80, 195), (165, 195), (165, 232), (80, 232)]


def setback_point(x: float) -> tuple[float, float]:
    """Point on the line SETBACK ft inside the surveyed line, at site x."""
    t = (x - RN[0]) / ALONG[0]
    return (RN[0] + t * ALONG[0] + SETBACK * INWARD[0], RN[1] + t * ALONG[1] + SETBACK * INWARD[1])


def line_rect(x0: float, length: float, depth: float, inset: float = 0.0):
    """Footprint along the setback line: NW corner at x0, `inset` ft inside the setback line, length along it, depth
    inward."""
    nw = setback_point(x0)
    nw = (nw[0] + inset * INWARD[0], nw[1] + inset * INWARD[1])
    ne = (nw[0] + length * ALONG[0], nw[1] + length * ALONG[1])
    return [nw, ne, (ne[0] + depth * INWARD[0], ne[1] + depth * INWARD[1]),
            (nw[0] + depth * INWARD[0], nw[1] + depth * INWARD[1])]


# Site A (Oct 11 2026): the strip west of the septic pipe, between the well and the pipe, square to the line.
# 30 ft deep since Oct 18 (owner: past 1,000 sq ft; was 27). 30 ft along the line since Oct 24, for a common
# 30 x 30 x 11 kit (owner). It keeps the east end, 10.3 ft from the septic pipe, and gives up 5 ft at the west end:
# the well is now 15 ft off. The 35 ft site it was cut from starts at x 98.6.
# Back on a slab dug into the high side (owner, Oct 24 2026), it moved 3 ft west and 5 ft south: 10 ft off the
# surveyed line, so the cut on the north can be a graded slope rather than a wall, and 13.4 ft from the septic pipe
# (was 10.3); the well is 12.3 ft off.
SITE_A_BOAT_SQUARE = line_rect(98.6 + 2 * ALONG[0], 30, 30, inset=5.0)
# For the boat (Oct 31 2026): turned 22.5 degrees counter-clockwise about its middle, the doors toward the SSE, and moved
# straight off the line until 10 ft clear of it, the well and the septic pipe (tow_plan.py found a boat can then drive
# out in one move). The boat plan is dropped (owner, Dec 2 2026): these stay for tow_plan.py, as the record.
A_TURN_BOAT = 22.5      # degrees, counter-clockwise seen from above
A_SHIFT_BOAT = 4.75     # ft off the line, into the lot (tow_plan.place_a finds it)
# The retreat (owner, Dec 2 2026): no boat; the 30 x 30 x 11 kit back square to the line, at the station along the
# strip (A_X0, the NW corner's foot on the setback line, site x) and the inset (ft inside the setback line: 5 is 10 ft
# off the surveyed line) where it costs least, on its 5 in slab (shed_cost.py --place finds them).
A_X0 = 100.0      # 7 ft south and ~0.5 ft west of the boat plan's square site (Dec 2 2026): within $250 of the cheapest
A_INSET = 12.0    # placement, with no block wall by the septic pipe and the most room to the well (12.8 ft) and pipe
SITE_A_SQUARE = line_rect(A_X0, 30, 30, inset=A_INSET)
A_TURN = 0.0
A_SHIFT = 0.0


def turned(corners, turn: float, shift: float):
    """Corners turned `turn` degrees counter-clockwise (seen from above) about their middle, then moved `shift` ft
    straight off the line into the lot. Site frame: x ESE, y SSW (y down), so counter-clockwise is the -turn rotation."""
    cx, cy = sum(p[0] for p in corners) / 4, sum(p[1] for p in corners) / 4
    a = math.radians(turn)
    out = []
    for x, y in corners:
        dx, dy = x - cx, y - cy
        out.append((cx + dx * math.cos(a) + dy * math.sin(a) + shift * INWARD[0],
                    cy - dx * math.sin(a) + dy * math.cos(a) + shift * INWARD[1]))
    return out


SITE_A_LINE = turned(SITE_A_SQUARE, A_TURN, A_SHIFT)   # the retreat's site (Dec 2 2026), square to the line: the record

# Parallel to the house (owner, Dec 2 2026: "let's align parallel to the north wall of the house. i think that would be
# more visually pleasing"), ~9 degrees off square to the line, with all its doors in one gable end and the roof carried
# A_PORCH ft on past them over the slab, an open porch ("extend the slab 10ft beyond the doors and include a covered
# roof for the extension"). The doors went in the west end first; the owner meant east, facing the house and the old
# drive ("i meant put the doors on the East side. i just got my east/west confused", Dec 2 2026): A_DOORS. A_CENTER is
# the enclosed 30 x 30's middle, site ft, where it costs least with room to drive in (shed_cost.py --place). Like site
# A2, SITE_A lists its corners in building A's own frame, whose doors are in its "SE-SW" wall and whose x runs along it
# from its "SW" corner (the door wall's left end, seen from outside), so every tool that takes SITE_A can take it;
# A_AS_BUILT names each of those corners as built.
HOUSE_DIR = ((HOUSE[5][0] - HOUSE[4][0]) / math.dist(HOUSE[4], HOUSE[5]),
             (HOUSE[5][1] - HOUSE[4][1]) / math.dist(HOUSE[4], HOUSE[5]))   # along the house's north wall, west to east
HOUSE_IN = (-HOUSE_DIR[1], HOUSE_DIR[0])   # square to it, south
A_DOORS = "east"
A_CENTER = (85.5, 150.0)   # shed_cost.py --place: within $250 of the cheapest with A_APPROACH ft open past the porch (Dec 2 2026)
A_APPROACH = 15.0          # ft of open ground past the porch's edge, kept clear of trunks and the septic pipe: with the
                           # porch's 10 ft, the ~25 ft a pickup needs to pull straight in at a 10 ft door
AS_BUILT = {"west": {"NW": "NE", "NE": "SE", "SE": "SW", "SW": "NW"},
            "east": {"NW": "SW", "NE": "NW", "SE": "NE", "SW": "SE"}}
A_AS_BUILT = AS_BUILT[A_DOORS]


def house_rect(cx: float, cy: float, size: float = 30.0, doors: str = A_DOORS):
    """Building A square to the house, its middle at (cx, cy) site ft, its doors in its `doors` (west or east) gable
    end: its corners in its own frame (the doors in its "SE-SW" wall), NW, NE, SE, SW."""
    (ex, ey), (nx, ny), h = HOUSE_DIR, HOUSE_IN, size / 2
    nw, ne = (cx - h * ex - h * nx, cy - h * ey - h * ny), (cx + h * ex - h * nx, cy + h * ey - h * ny)
    se, sw = (cx + h * ex + h * nx, cy + h * ey + h * ny), (cx - h * ex + h * nx, cy - h * ey + h * ny)
    return [ne, se, sw, nw] if doors == "west" else [sw, nw, ne, se]


def porch(corners, depth: float = A_PORCH):
    """The porch's slab and roof in front of the door wall (site ft), for corners in building A's own frame: its corners
    at the door wall's left and right ends, then out at its edge, right and left."""
    _, _, se, sw = corners
    nw = corners[0]
    w = math.dist(sw, nw)
    oy = ((sw[0] - nw[0]) / w, (sw[1] - nw[1]) / w)   # out of the door wall
    return [sw, se, (se[0] + depth * oy[0], se[1] + depth * oy[1]), (sw[0] + depth * oy[0], sw[1] + depth * oy[1])]


def front_ground(corners, depth: float = A_PORCH, side: float = 4.0, out: float = A_APPROACH):
    """The open ground in front of the porch, where nothing is planted and a pickup pulls in (site ft): the porch's width
    and `side` ft past it each way, from its edge out `out` ft."""
    p = porch(corners, depth)
    w = math.dist(p[0], p[1])
    ex = ((p[1][0] - p[0][0]) / w, (p[1][1] - p[0][1]) / w)   # along the edge, left to right seen from outside
    oy = ((p[3][0] - p[0][0]) / depth, (p[3][1] - p[0][1]) / depth)   # out of the doors
    a, b = (p[3][0] - side * ex[0], p[3][1] - side * ex[1]), (p[2][0] + side * ex[0], p[2][1] + side * ex[1])
    return [a, b, (b[0] + out * oy[0], b[1] + out * oy[1]), (a[0] + out * oy[0], a[1] + out * oy[1])]


SITE_A = house_rect(*A_CENTER)
SITE_A_PORCH = porch(SITE_A)
SITE_A_FRONT = front_ground(SITE_A)

# Site A2 (owner, Nov 29 2026: "a big swing"): with the septic system moved to the front yard (septic_layout.py), the
# north strip is free of the old system's keep-outs. A2 is square to the line again, 10 ft inside it like site A, its
# doors in the east gable end facing Candelaria, slid east until its truck apron (A2_APRON ft deep) comes to 12 ft
# from the twin oak's trunks (their no-dig rings) and the building to 5 ft from the two-story's eave (site_a2.py finds
# it). SITE_A2_ACTUAL is NW, NE, SE, SW as built; SITE_A2 lists the same corners in building A's own frame, whose doors
# are in its "SE-SW" wall, so every tool that takes SITE_A can take it: [SW, NW, NE, SE].
A2_X0 = 154.0      # site x of the NW corner's foot on the setback line
A2_APRON = 24.0    # ft: the apron's depth out from the doors, for a pickup to park on and hitch or unhitch the trailer
SITE_A2_ACTUAL = line_rect(A2_X0, 30, 30, inset=5.0)
SITE_A2 = [SITE_A2_ACTUAL[3], SITE_A2_ACTUAL[0], SITE_A2_ACTUAL[1], SITE_A2_ACTUAL[2]]
# SHED_SITE=a2 in the environment makes A2 the building every tool draws and prices; site A stays the default.
SHED_SITE = os.environ.get("SHED_SITE", "a").lower()
if SHED_SITE == "a2":
    SITE_A = SITE_A2
    SITE_A_PORCH = SITE_A_FRONT = None


def circle(plan: Plan, c, r, **kw):
    x0, y0 = plan.p(c[0] - r, c[1] - r)
    x1, y1 = plan.p(c[0] + r, c[1] + r)
    plan.d.ellipse([x0, y0, x1, y1], **kw)


def main() -> None:
    fp = json.loads((REPO / "site" / "field-points.json").read_text())
    pipe = tuple(fp["white_pipe"]["solutions"][0]["site"])
    well = en_to_site(WELL)

    plan = Plan(view=VIEW)
    plan.grid()
    draw_survey(plan)
    draw_field(plan)

    plan.line([setback_point(60), setback_point(258)], RED, width=3, dash=True)
    circle(plan, well, KEEP_OUT, outline=CYAN, width=3)
    circle(plan, pipe, KEEP_OUT, outline=MAGENTA, width=3)
    plan.line([(95, STRIP_TREE_EDGE_Y), (150, STRIP_TREE_EDGE_Y)], WHITE, width=2, dash=True)
    plan.poly(BACK_LAWN_OPEN, WHITE, width=2, dash=True)

    candidates = {
        "A  30 x 30": SITE_A,
        "B  23 x 43": SITE_B,
        "C  30 x 60": [(90, 197), (150, 197), (150, 227), (90, 227)],
    }
    for name, poly in candidates.items():
        plan.poly(poly, YELLOW, fill=(255, 220, 60, 90), width=4)
        cx = sum(p[0] for p in poly) / 4
        cy = sum(p[1] for p in poly) / 4
        plan.label(cx - 7, cy - 2, name, fill=(255, 235, 140), size=22)
    if SITE_A_PORCH:   # building A's open porch, the roof carried past its west doors
        plan.poly(SITE_A_PORCH, YELLOW, fill=(255, 220, 60, 45), width=2, dash=True)

    plan.label(64, 97, "Red dashed = 5 ft inside the surveyed line.  Rings: well and septic pipe keep-outs (10 ft), "
                       "oak drip line (green).  White dashed = edges of other trees from the aerial, not measured.", size=16)
    plan.label(96, 150, "strip west of B: ~25-40 ft deep\nbetween the setback and the trees", fill=WHITE, size=16)
    plan.label(150, 156.5, "SW corner: needs the tree edge (T11)", fill=(255, 235, 140), size=16)
    plan.label(147, 113, "septic pipe: tank here? keep 10 ft", fill=MAGENTA, size=16)
    plan.label(84, 236, "back lawn: open ~85 x 37 ft on the aerial (septic and trees here still unknown)", fill=WHITE, size=16)
    plan.scale_bar()

    OUT.parent.mkdir(parents=True, exist_ok=True)
    plan.img.save(OUT)
    print(f"wrote {OUT.relative_to(REPO)} {plan.img.size}")
    for name, poly in candidates.items():
        print(f"  {name}: corners {[tuple(round(v, 1) for v in p) for p in poly]}")


if __name__ == "__main__":
    main()
