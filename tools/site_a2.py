# /// script
# requires-python = ">=3.11"
# dependencies = ["rich-click", "polars", "pillow", "numpy", "shapely", "contourpy"]
# ///
"""Site A2 (owner, Nov 29 2026, "a big swing"): building A moved east with its doors facing Candelaria, once the septic
system moves to the front yard (septic_layout.py).

With the old system gone, the north strip loses its keep-outs: the septic pipe's 10 ft ring and the drainfield that may
run under site A. A2 is the same 30 x 30 x 14 kit:
- square to the surveyed north line again, its north wall 10 ft inside it, like site A, so the cut on the high side
  can be graded back rather than walled;
- its doors (the 12 x 12 boat door, the walk door and the 10 x 8) in the east gable end, facing Candelaria;
- a concrete apron across the whole door wall, A2_APRON ft deep, for a pickup to park on while it hitches or unhitches
  the boat's trailer;
- slid east until the apron comes to 12 ft from the twin oak's trunks (their no-dig rings) and the building to 5 ft
  from the two-story's eave: envelope_plan.A2_X0;
- a boat lane from the old curb cut along the existing drive, north of the bulge oak, past the garage and between the
  house's eave and the twin oak's no-dig ring to the apron (drive_layout.BOAT_LANE). A trailer backs in along it, the
  rig drives out forward.

The slab keeps site A's rule, its top SLAB_OVER_LOW over the door wall's low (SE) corner, which puts the boat door at
grade. The ground falls ~3.5 ft from the NE corner to the SW, so the NE is dug in ~1.7 ft and the SW built up ~2.4 ft.
The apron rises ~5% away from the doors (the strip falls west), so a trench drain across it at the doors takes its
water, piped west to daylight.

Everything that takes building A's corners takes A2's with SHED_SITE=a2 in the environment (envelope_plan): the cost
model, the drive layout and the 3D page (`SHED_SITE=a2 uv run tools/plan3d.py` writes site/plan3d-a2.html).

Writes site/site-a2.png and prints the placement, clearances, levels, cost, the lane's clearances and the add-on's
power line (2017 lidar +/-0.5 ft; field shots +/-2 ft).

Run: uv run tools/site_a2.py
"""

import os

os.environ["SHED_SITE"] = "a2"   # before the shared modules load: this tool always reports A2

import json  # noqa: E402
import math  # noqa: E402

import polars as pl  # noqa: E402
import rich_click as click  # noqa: E402

from envelope_plan import A2_APRON, A2_X0, ALONG, SITE_A2_ACTUAL, line_rect  # noqa: E402
from site_plan import HOUSE_ST, PARCEL, REPO  # noqa: E402

OUT = REPO / "site" / "site-a2.png"
VIEW = (95, 85, 320, 245)            # site ft
NO_DIG = 12.0                        # ft from each twin oak trunk
DRIP = 25.1                          # ft: the twin oak's drip line from its near trunk
EAVE_CLEAR = 5.0                     # ft from the house's eaves (1.5 ft overhang)
RIG_HALF = 4.25 + 1.5                # ft: half a boat's 8.5 ft beam, plus a margin, either side of the lane's line
# The add-on's buried line rerouted round A2's north side (survey s, t ft): from the NW meter pole, ~5 ft north of A2's
# north wall, round its NE corner, across under the apron (sleeved before the pour) to the house's NW corner. Index of
# the pull box (at the turn south). Building A2's own feeder leaves it at the second point, for a panel inside its NW
# corner.
A2_ROUTE = [(247.1, 151.7), (160.0, 136.0), (121.0, 129.5), (121.0, 94.0), (126.2, 90.1)]
A2_PULL_BOX = 2


def st_of(sf, pts):
    return [tuple(round(v, 1) for v in sf.from_site(p)) for p in pts]


def viewer_meta(a_id: str, foot_id: str) -> dict:
    """The 3D page's notes for site A2 (replacing site A's)."""
    return {
        a_id: {"label": "Building A at site A2, 30 × 30 ft, doors to Candelaria",
               "status": "a study (owner, Nov 29 2026): only if the septic system moves to the front yard",
               "source": "envelope_plan.A2_X0 / SITE_A2 and tools/site_a2.py; the kit, colors and doors as at site A.",
               "notes": "Square to the surveyed north line, 10 ft inside it, its doors (the 12 × 12 boat door, the walk door, the 10 × 8) in the east gable end facing Candelaria. Slid east until its truck apron is 12 ft from the twin oak's trunks and the building 5 ft from the two-story's eave: its SE corner is ~7.5 ft from the house's NW corner. A trailer backs in along the boat lane from the old curb cut and the rig drives out forward. The slab's top is 0.8 ft over the door wall's low (SE) corner, so the boat door is at grade; the NE corner is dug in ~1.7 ft and graded back 2:1, the SW built up ~2.4 ft. The old septic system is abandoned first (it's ~11 ft off the NW corner). The add-on's buried line goes round its north side. The deed restrictions allow an attached garage: this close to the house, a short covered link might make it one (an attorney's question)."},
        foot_id: {"label": "Site A2 footprint, 30 × 30 ft"},
        "building_A_aprons": {"label": "Building A2's apron, 30 × 24 ft",
                              "notes": "Concrete across the whole door wall, 24 ft deep, so a pickup can park on it to hitch or unhitch the boat's trailer. The strip falls west, so the apron rises ~5% away from the doors: a trench drain across it at the doors takes its water, piped west to daylight, and a shallow swale round its east edge turns the uphill runoff. Its east edge is 12.9 ft from the twin oak's nearer trunk (no-dig 12 ft), ~5 ft inside the drip line: a thin base there, no deep digging, July–January."},
        "proposed_drive_gravel": {"label": "Drive: gravel (loop D, forecourt, and A2's boat lane)",
                                  "notes": "At site A2 the service drive, north court, shop lane and shop court give way to one 12 ft boat lane from the old curb cut along the existing drive, north of the bulge oak, past the garage and between the house's eave and the twin oak's no-dig ring to the apron. Inside the oaks' root zones it's built up on grade (geogrid and gravel, no digging)."},
        "power_new_run_house": {"label": "The add-on's power line round A2 (planned)",
                                "notes": "From the NW meter pole along A2's north side, round its NE corner and under the apron (sleeved before the pour) to the house's NW corner, ~170 ft; building A2's feeder shares the first leg to a panel inside its NW corner. The straight line it replaces runs ~25 ft under A2."},
    }


@click.command()
def main() -> None:
    """Report site A2: placement, clearances, levels, cost, the boat lane and the power line; draw the map."""
    from shapely.geometry import LineString, Point, Polygon

    from drive_layout import BOAT_LANE, SLAB_OVER_LOW
    from drive_plan import SurveyFrame, trees
    from plan3d import FT, TERRAIN, Frame, Terrain
    from shed_cost import estimate, site_quantities
    from site_plan import FENCE_TRACE, WHITE, YELLOW, Plan, draw_field, draw_survey, site, st

    sf, to_m, ground = SurveyFrame(), Frame(), Terrain(TERRAIN)
    gft = lambda p: ground.natural(*to_m(p)) / FT + ground.z0  # noqa: E731
    fp = json.loads((REPO / "site" / "field-points.json").read_text())
    oaks = [sf.from_site(tuple(fp[k]["solutions"][0]["site"])) for k in ("big_oak", "big_oak_2")]
    house = Polygon(HOUSE_ST)
    eaves = house.buffer(1.5, join_style=2)
    nw, ne, se, sw = SITE_A2_ACTUAL

    def apron_of(c):
        _, n_, s_, _ = c
        return [n_, (n_[0] + A2_APRON * ALONG[0], n_[1] + A2_APRON * ALONG[1]), (s_[0] + A2_APRON * ALONG[0], s_[1] + A2_APRON * ALONG[1]), s_]

    def fit(c):
        b, a = Polygon([sf.from_site(p) for p in c]), Polygon([sf.from_site(p) for p in apron_of(c)])
        return min(a.distance(Point(o)) for o in oaks), b.distance(Point(oaks[0])), b.distance(eaves), b, a

    # 1. Where it stops: A2_X0, and half a foot further east.
    rows = []
    for x0 in (A2_X0, A2_X0 + 0.5, A2_X0 + 1.0):
        c = line_rect(x0, 30, 30, inset=5.0)
        nd, dr, ev, b, _ = fit(c)
        rows.append({"NW corner's x0": f"{x0:g}", "east wall (s)": f"{min(p[0] for p in st_of(sf, c)):.1f}",
                     "apron to the oak's trunks (12 ft no-dig)": f"{nd:.1f}", "building to the drip line (25.1)": f"{dr - DRIP:+.1f}",
                     "building to the eave (5)": f"{ev:.1f}", "fits": "yes" if nd >= NO_DIG and ev >= EAVE_CLEAR and dr >= DRIP else "no"})
    _, _, _, B, A = fit(SITE_A2_ACTUAL)
    show = dict(tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, fmt_str_lengths=110, tbl_width_chars=220, tbl_rows=-1)
    with pl.Config(**show):
        click.echo(f"Site A2: corners (s, t) NW, NE, SE, SW {st_of(sf, SITE_A2_ACTUAL)}; apron {A2_APRON:g} ft deep.")
        click.echo(pl.DataFrame(rows))

        # 2. Clearances.
        from plan3d import field_features
        pipe, _, well = field_features()
        pipe, well = sf.from_site(pipe), sf.from_site(well)
        nl = LineString([sf.from_site(PARCEL[1]), sf.from_site(PARCEL[2])])
        tr = [t for t in trees(sf, to_m) if 60 < t["st"][0] < 260 and 80 < t["st"][1] < nl.interpolate(nl.project(Point(t["st"]))).y]
        near = sorted(((B.distance(Point(t["st"])), t["name"], t["st"]) for t in tr if "twin" not in t["name"]))[:3]
        crows = [{"to": "twin oak, nearer trunk", "building": f"{B.distance(Point(oaks[0])):.1f}", "apron": f"{A.distance(Point(oaks[0])):.1f}", "rule": "12 no-dig; 25.1 drip line"},
                 {"to": "twin oak, second trunk", "building": f"{B.distance(Point(oaks[1])):.1f}", "apron": f"{A.distance(Point(oaks[1])):.1f}", "rule": "12 no-dig"},
                 {"to": "the house (walls / eaves)", "building": f"{B.distance(house):.1f} / {B.distance(eaves):.1f}", "apron": f"{A.distance(house):.1f}", "rule": "5 from the eave (chosen)"},
                 {"to": "the house's NW corner", "building": f"{B.distance(Point(126.2, 90.1)):.1f}", "apron": "-", "rule": "-"},
                 {"to": "surveyed north line", "building": f"{B.distance(nl):.1f}", "apron": f"{A.distance(nl):.1f}", "rule": "5 setback, +5 for the cut"},
                 {"to": "the well", "building": f"{B.distance(Point(well)):.1f}", "apron": "-", "rule": "10 keep-out"},
                 {"to": "old septic access pipe", "building": f"{B.distance(Point(pipe)):.1f}", "apron": "-", "rule": "abandoned first (septic moved)"}]
        crows += [{"to": f"{n} at {tuple(round(v) for v in p)}", "building": f"{d:.1f}", "apron": f"{A.distance(Point(p)):.1f}", "rule": "its crown and roots"} for d, n, p in near]
        click.echo("\nClearances (ft)")
        click.echo(pl.DataFrame(crows))

        # 3. Levels and cost (shed_cost's model at A2: its aprons are A2's, 30 x 24 ft).
        names = ("NW", "NE", "SE", "SW")
        g = {n: gft(p) for n, p in zip(names, SITE_A2_ACTUAL)}
        top = g["SE"] + SLAB_OVER_LOW
        click.echo("\nGround (ft NAVD88): " + ", ".join(f"{n} {v:.2f}" for n, v in g.items())
                   + f". Slab top {top:.2f} ({SLAB_OVER_LOW:g} over the SE corner): " + ", ".join(f"{n} {top - v:+.1f}" for n, v in g.items())
                   + " over the ground (+ built up, - dug in).")
        at = lambda f, d: (se[0] + (ne[0] - se[0]) * f + d * ALONG[0], se[1] + (ne[1] - se[1]) * f + d * ALONG[1])  # noqa: E731
        click.echo("Door sills over the ground: boat door {:+.1f}, walk door {:+.1f}, 10 x 8 {:+.1f}; the apron's outer edge stands "
                   "{:+.1f} / {:+.1f} ft over the slab (south / north): it rises toward the street, so a trench drain at the doors."
                   .format(top - gft(at(7.5 / 30, 0)), top - gft(at(16.1 / 30, 0)), top - gft(at(23.75 / 30, 0)),
                           gft(at(0.25, A2_APRON)) - top, gft(at(0.75, A2_APRON)) - top))
        from envelope_plan import SITE_A2
        q = site_quantities(ground, to_m, SLAB_OVER_LOW, corners=SITE_A2)
        _, t = estimate(q)
        k = lambda v: f"${v / 1000:,.0f}k"  # noqa: E731
        fmt = lambda x: f"{k(x[0])} ({k(x[1])}-{k(x[2])})"  # noqa: E731
        click.echo(f"Quantities: dig {q['soil'] + q['rock']:.0f} cu yd, fill {q['fill']:.0f} cu yd, wall {q['wall_len']:.0f} ft, "
                   f"stem {q['stem']:.0f} ft. Cost (shed_cost.py at A2): the building on its slab {fmt(t['shell'])}, turnkey "
                   f"{fmt(t['likely'])}. Site A today: $49k and $85k. Not in it: the septic system's move (~$15-25k, "
                   f"septic_layout.py), the boat lane's gravel, and the trench drain (~$1-2k).")

        # 4. The boat lane: the rig's corridor (half a beam plus margin) against the house, the oaks and the porch.
        lane = LineString(BOAT_LANE)
        bend = max(abs(math.degrees(math.atan2(c_[1] - b_[1], c_[0] - b_[0]) - math.atan2(b_[1] - a_[1], b_[0] - a_[0])))
                   for a_, b_, c_ in zip(BOAT_LANE, BOAT_LANE[1:], BOAT_LANE[2:]))
        bulge, lone = (45.0, 91.0), (8.0, 69.0)
        lrows = [{"to": "house walls", "lane's line": f"{lane.distance(house):.1f}", "rig's edge": f"{lane.distance(house) - RIG_HALF:+.1f}"},
                 {"to": "house eaves", "lane's line": f"{lane.distance(eaves):.1f}", "rig's edge": f"{lane.distance(eaves) - RIG_HALF:+.1f}"},
                 {"to": "twin oak, nearer trunk", "lane's line": f"{lane.distance(Point(oaks[0])):.1f}", "rig's edge": f"{lane.distance(Point(oaks[0])) - RIG_HALF:+.1f}"},
                 {"to": "twin oak, second trunk", "lane's line": f"{lane.distance(Point(oaks[1])):.1f}", "rig's edge": f"{lane.distance(Point(oaks[1])) - RIG_HALF:+.1f}"},
                 {"to": "bulge oak (photos)", "lane's line": f"{lane.distance(Point(bulge)):.1f}", "rig's edge": f"{lane.distance(Point(bulge)) - RIG_HALF:+.1f}"},
                 {"to": "lone lawn oak (photo)", "lane's line": f"{lane.distance(Point(lone)):.1f}", "rig's edge": f"{lane.distance(Point(lone)) - RIG_HALF:+.1f}"}]
        click.echo(f"\nThe boat lane: {lane.length:.0f} ft from the asphalt to the apron, its sharpest bend {bend:.0f} deg; "
                   f"a 22 ft boat's beam is 8.5 ft (the rig's edge: {RIG_HALF:g} ft off the line, a 1.5 ft margin)")
        click.echo(pl.DataFrame(lrows))

        # 5. The add-on's buried line.
        straight = LineString([(247.1, 151.7), (126.2, 90.1)])
        under = straight.intersection(B).length
        route = LineString(A2_ROUTE)
        click.echo(f"\nThe add-on's buried line, drawn straight, runs {under:.0f} ft under A2 (site A: ~24). Rerouted round its "
                   f"north side: {route.length:.0f} ft (site A's reroute: ~207), {route.distance(B):.1f} ft off the building at "
                   f"its nearest, {min(route.distance(Point(o)) for o in oaks):.1f} ft from the twin oak's trunks.")

    # 6. The map.
    plan = Plan(view=VIEW)
    plan.grid()
    draw_survey(plan)
    draw_field(plan)
    sv = lambda pts: site([st(*q) for q in pts])  # noqa: E731
    from envelope_plan import SITE_A as _a  # noqa: F401  (A2 under SHED_SITE=a2)
    from envelope_plan import A_SHIFT, A_TURN, SITE_A_SQUARE, turned
    plan.poly(turned(SITE_A_SQUARE, A_TURN, A_SHIFT), YELLOW, width=2, dash=True)
    plan.line(FENCE_TRACE, (150, 140, 130), width=2)
    from drive_layout import layout
    L = layout([sf.from_site(p) for p in _a])
    for part in ("boat lane", "north leg", "south leg", "forecourt"):
        g_ = L["parts"][part]
        for piece in getattr(g_, "geoms", [g_]):
            plan.poly(sv(list(piece.exterior.coords)[:-1]), (205, 180, 130), fill=(205, 180, 130, 110), width=2)
    plan.poly(apron_of(SITE_A2_ACTUAL), (220, 220, 220), fill=(220, 220, 220, 150), width=3)
    plan.poly(SITE_A2_ACTUAL, (255, 120, 40), fill=(255, 120, 40, 90), width=4)
    plan.line(sv(A2_ROUTE), (255, 140, 60), width=3, dash=True)
    plan.label(sv([(150, 118)])[0][0], sv([(150, 118)])[0][1], "A2: 30 x 30,\ndoors east", fill=(255, 150, 70), size=18)
    plan.label(sv([(112, 112)])[0][0], sv([(112, 112)])[0][1], "apron\n30 x 24", fill=WHITE, size=14)
    plan.label(sv([(30, 112)])[0][0], sv([(30, 112)])[0][1], "boat lane: back in,\ndrive out", fill=(230, 210, 160), size=14)
    plan.label(sv([(205, 100)])[0][0], sv([(205, 100)])[0][1], "site A today\n(dashed)", fill=YELLOW, size=14)
    plan.label(sv([(200, 145)])[0][0], sv([(200, 145)])[0][1], "the add-on's line, rerouted", fill=(255, 160, 90), size=13)
    plan.label(VIEW[0] + 2, VIEW[3] - 8, "Site A2 (study, Nov 29 2026): the septic moved to the front. Grid = 10 ft. Up = NNE.", size=16)
    plan.scale_bar()
    plan.img.save(OUT)
    click.echo(f"\nwrote {OUT.relative_to(REPO)} {plan.img.size}")


if __name__ == "__main__":
    main()
