# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow", "numpy", "polars", "rich-click", "shapely"]
# ///
"""The boat's way into building A with its doors facing Candelaria (owner, Dec 26 2026): backed straight in from the street.

Building A stands parallel to the house, so its south door bay (the 12 x 12) looks straight down the gap between the
house's north wall and the twin oak. The boat's line (drive_layout.BOAT_LINE) runs dead straight from the door past the
house, then follows the old drive's curl round the bulge oak to the old curb cut. The rig backs in along it from
Candelaria Dr and drives out forward: no turning in the yard, which is what sank the old boat plan (tow_plan.py).

How it's checked: the rig (tow_plan.py's: a half-ton crew cab and a 22 ft wake boat, or `--truck hd`) is driven out of the
bay and down the line to the street the way a person steers (tow_plan.drive). A truck and trailer can retrace a forward
path backward, wheel angle for wheel angle, so the same swept ground is the back-in's; a person backing wanders more, so
the back-in carries BACK_MARGIN each side, the way out FORWARD_MARGIN. It doesn't show that a given driver can hold it: the
printed lengths and bends say how hard it is. Trunks: tape and photos for the known ones; the lidar's treetops (crowns' high
points, 2017) can stand several feet off theirs.

Writes site/boat-tow.png and prints the moves, the clearances, the crowns overhead, the ground and what's off the drive.

Run: uv run tools/boat_tow.py [--truck half|hd] [--leave north|south]
"""

import math

import polars as pl
import rich_click as click
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

from drive_layout import BOAT_LINE, ROAD, layout
from drive_plan import trees
from envelope_plan import SITE_A
from front_layout import EXISTING_DRIVE, FRONT_WALK
from front_plan import SurveyFrame, canopy_in_st
from plan3d import A_DOORS, CANOPY, FT, TERRAIN, Canopy, Frame, Terrain, field_features
from site_plan import PARCEL, REPO, site, st
from tow_plan import (BOAT, BOAT_HEIGHT, LIMB_CLEAR, R_PLAN, TRUCKS, Phase, Pose, densify, draw_panel, drive, hitch_deg,
                      jackknife_angle, min_radius, to_st, to_xy)

OUT = REPO / "site" / "boat-tow.png"
BACK_MARGIN = 2.5      # ft each side, backing 200 ft by mirrors with a spotter
FORWARD_MARGIN = 1.5   # ft each side, driving out
COUPLER_IN = 2.0       # ft: the coupler this far inside the door when parked (the 3D plan's boat)
EAVE = 1.5             # ft: the house's eaves past its walls
STREET = {"north": [(-29.0, 101.0), (-33.8, 114.0), (-33.8, 178.0)], "south": [(-19.0, 95.0), (-24.8, 82.0), (-24.8, 20.0)]}
HOUSE_RUN = (62.0, 128.0)   # s: beside the house


@click.command()
@click.option("--truck", type=click.Choice(sorted(TRUCKS)), default="half", show_default=True, help="The tow vehicle.")
@click.option("--radius", type=float, default=R_PLAN, show_default=True, help="The rear axle's radius on the tightest planned turn (ft).")
@click.option("--leave", type=click.Choice(sorted(STREET)), default="north", show_default=True,
              help="Which way the rig leaves on Candelaria: north toward US-290, or south. The back-in starts from there, reversed.")
def main(truck: str, radius: float, leave: str) -> None:
    """Back a 22 ft boat into building A from Candelaria Dr and drive it out again."""
    sf, to_m, ground = SurveyFrame(), Frame(), Terrain(TERRAIN)
    tr = TRUCKS[truck]
    pipe, _, well = (sf.from_site(p) for p in field_features())
    corners = [sf.from_site(p) for p in SITE_A]
    L = layout(corners)
    A, house, k_max = L["A"], L["house"], 1 / radius
    cx, width, height = A_DOORS[0]
    jambs = unary_union([Point(A(cx - width / 2, 0)), Point(A(cx + width / 2, 0))])
    posts = unary_union([Point(A(x, -y)) for x in (0.0, 30.0) for y in (5.0, 10.0)])   # the porch's legs, along its eaves
    lot = Polygon([sf.from_site(p) for p in PARCEL])

    # Parked, then out along the line to the street.
    (s0, t0), (s1, t1) = A(cx, 0), A(cx, -10)
    th = math.atan2(t1 - t0, -(s1 - s0))
    x, y = to_xy(A(cx, COUPLER_IN - tr.hitch))
    start = Pose(x, y, th, th)
    way = [to_st((start.x, start.y)), A(cx, -20)] + [p for p in BOAT_LINE if p[0] < A(cx, -20)[0] - 5] + STREET[leave]
    run = drive(start, tr, densify(way, 8), k_max)
    s_of = lambda p: to_st((p.x, p.y))[0]  # noqa: E731
    i = next(k for k, p in enumerate(run) if s_of(p) < 104.0)
    j = next(k for k, p in enumerate(run) if s_of(p) < 20.0)
    legs = [("the bay to the house's NE end, straight", run[:i + 1]), ("round the bulge oak on the old drive's curl", run[i:j + 1]),
            ("the curb cut and onto Candelaria", run[j:])]
    phases = [Phase(n, ps, "back", BACK_MARGIN) for n, ps in legs]
    for ph in phases:
        ph.swept(tr)

    old = unary_union([Polygon(EXISTING_DRIVE), Polygon(FRONT_WALK), box(ROAD[0] - 15, -100, ROAD[1], 400), house])
    tr_list = [t for t in trees(sf, to_m) if t["known"] or not old.union(L["building"]).contains(Point(t["st"]))]   # in it: cleared to build
    eaves = house.buffer(EAVE, join_style=2)
    can = Canopy(CANOPY)
    cells = [(Point(a, b), h) for a, b, h, r, c in canopy_in_st(can, to_m, sf) if -45 < a < 260 and 60 < b < 170]
    paved = unary_union([L["drive"], L["approach"], L["building"], box(ROAD[0], -100, 0.0, 400)])
    today = unary_union([Polygon(EXISTING_DRIVE), L["approach"], L["building"], box(ROAD[0], -100, 0.0, 400)])
    gz = lambda a, b: ground.natural(*to_m(site([st(a, b)])[0])) / FT  # noqa: E731
    cfg = dict(tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, tbl_rows=-1, tbl_cols=-1, fmt_str_lengths=70, tbl_width_chars=230)

    click.echo(f"The rig: {tr.name}; a 22 ft wake boat, {BOAT.beam} ft beam: "
               f"{tr.wheelbase + tr.front + tr.hitch + BOAT.tongue + BOAT.hull + BOAT.platform:.0f} ft bumper to stern. Full lock ~{min_radius(tr):.1f} ft at "
               f"the rear axle; planned at {radius:g}. The bow meets the tailgate at ~{jackknife_angle(tr):.0f} degrees of hitch. "
               f"The {width:g} x {height:g} ft door leaves {(width - BOAT.beam) / 2:.2f} ft each side of the boat.")
    rows, near = [], []
    for ph in phases:
        ks = max(abs(q.k) for q in ph.poses)
        pts = [to_st((q.x, q.y)) for q in ph.poses[::4]]
        z = [gz(*q) for q in pts]
        steep = max((abs(z[k] - z[k - 10]) / max(math.dist(pts[k], pts[k - 10]), 1e-6) for k in range(10, len(pts))), default=0)
        tops = [h for pt, h in cells if ph.boat.contains(pt)]
        rows.append({"leg (outbound; reversed to back in)": ph.name, "ft": round(ph.poses[-1].d - ph.poses[0].d),
                     "tightest R (ft)": f"{1 / ks:.0f}" if ks > 1 / 500 else "straight", "hitch max (deg)": round(max(hitch_deg(q) for q in ph.poses)),
                     "climb out (ft)": f"{z[-1] - z[0]:+.1f}", "steepest": f"{100 * steep:.0f}%",
                     "crowns over the boat (2017 tops)": f"{len(tops) * 10.76:.0f} sq ft, {min(tops):.0f}-{max(tops):.0f} ft" if tops else "none",
                     "off the drive as drawn (sq ft)": round(ph.rig.difference(paved).intersection(lot).area),
                     "off today's drive (sq ft)": round(ph.rig.difference(today).intersection(lot).area)})
        ts = sorted((ph.rig.distance(Point(t["st"])), t["name"], tuple(round(v) for v in t["st"])) for t in tr_list)[:2]
        near.append({"leg": ph.name, "door jambs": round(ph.rig.distance(jambs), 1), "porch legs": round(ph.rig.distance(posts), 1),
                     "house eaves": round(ph.rig.distance(eaves), 1), "twin oak": round(min(ph.rig.distance(Point(t["st"])) for t in tr_list if "twin" in t["name"]), 1),
                     "nearest trees": "; ".join(f"{d:.1f} {n} {q}" for d, n, q in ts), "septic pipe": round(ph.rig.distance(Point(pipe)), 1),
                     "well": round(ph.rig.distance(Point(well)), 1),
                     "north lot line": round(ph.rig.distance(LineString([sf.from_site(PARCEL[1]), sf.from_site(PARCEL[2])])), 1)})
    with pl.Config(**cfg):
        click.echo(f"\nOut forward, leaving {leave}; backing in runs the same track the other way:")
        click.echo(pl.DataFrame(rows))
        click.echo("\nClearances from the rig itself (ft); the back-in wants "
                   f"{BACK_MARGIN:g} or more, the way out {FORWARD_MARGIN:g}:")
        click.echo(pl.DataFrame(near))
    click.echo(f"\nThe boat stands ~{BOAT_HEIGHT} ft: limbs over the line want {LIMB_CLEAR:.0f} ft clear. All of it: "
               f"{run[-1].d - run[0].d:.0f} ft with the street; {next(p.d for p in run if s_of(p) < 0):.0f} ft from the bay to the front line.")
    whole = draw_panel((-45.0, 55.0, 258.0, 175.0), L, phases, tr, sf, to_m, tr_list, pipe, well,
                       "The boat: backed in from Candelaria, driven out forward (light blue: the rig; dashed: a person's margin)", [p.name for p in phases])
    whole.scale_bar()
    whole.img.save(OUT)
    click.echo(f"\nwrote {OUT.relative_to(REPO)} {whole.img.size}")


if __name__ == "__main__":
    main()
