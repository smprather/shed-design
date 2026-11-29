# /// script
# requires-python = ">=3.11"
# dependencies = ["rich-click", "polars", "pillow", "numpy", "shapely", "contourpy"]
# ///
"""A replacement septic system moved toward Candelaria (owner, Nov 29 2026): a proposal to draw and to test, not a design.

The old system is far past its life (owner). Today's rules (30 TAC 285.91, Table X) put a drainfield or spray area at
least 100 ft from a private well, and most of the north strip, site A included, is closer than that to ours. A
replacement can't simply go back where the old one is, and the front yard is ~200 ft from the well.

The layout:
- the tanks: an aerobic treatment unit (a trash tank, the aerobic chamber and a pump tank, ~1,500 gal in all, ~16 x
  7 ft), in the front lawn between loop D's south leg and the lone oak's root zone. They're pumped out from the drive
  next to them, and fed by a sewer from the house (where the house's drains run is still to be found; drawn from the
  south rooms' front);
- subsurface drip dispersal, which can run under the outer parts of the crowns (installed shallow, by hand near
  roots), clear of the trunks (12 ft; 20 ft for the two big lawn oaks), 5 ft in from the lot lines, 5 ft off the house
  in front and 10 ft in back, off the drive (2 ft), the deck (5 ft), the boat's tow paths (their swept areas with
  margin), the back-line tree rows and the well's 100 ft:
  - zone A, the front's south strip, south of loop D's south leg;
  - zones B1 and B2, the back lawn's south half;
- a pressure line from the pump tank to the zones, along the south side yard.

The area a drip field needs is the design flow over the soil's loading rate. Texas sizes the flow by bedrooms or living
area (Table III): ~360 gal/day at under 4,500 sq ft, 420 above. Drip loading runs ~0.06-0.2 gal/sq ft a day by soil
class; the site evaluation's soil test sets it. A licensed designer and Travis County's permit decide the real layout.

`uv run tools/septic_layout.py` recomputes the zones from those constraints and prints their areas against the need;
the constants below are its output, simplified to ~1.5 ft, for the 3D page (plan3d.py).
"""

import math

import polars as pl
import rich_click as click

# Survey frame (s, t) ft.
TANKS = (12.0, 28.0, 42.0, 49.0)          # s0, s1, t0, t1 of the aerobic unit
RISERS = [(14.5, 45.5), (20.0, 45.5), (25.5, 45.5)]   # its three lids, at grade
SEWER = [(56.7, 45.5), (28.0, 45.5)]      # from the house (schematic) to the tanks' inlet
PRESSURE = [(25.5, 42.0), (25.5, 18.0), (109.5, 18.0)]   # pump tank to zone A and on along the south side to zone B1
DRIP_A = [(5.0, 24.9), (33.4, 21.0), (51.9, 21.0), (56.9, 17.1), (53.2, 10.9), (52.8, 5.0), (5.0, 5.0)]
DRIP_B1 = [(99.6, 5.0), (103.0, 13.1), (108.5, 16.6), (111.6, 23.3), (116.2, 17.7), (122.6, 14.3), (131.4, 17.7),
           (136.5, 25.7), (134.4, 32.6), (129.6, 37.8), (136.4, 42.3), (139.1, 48.7), (137.7, 55.6), (132.5, 60.9),
           (136.2, 67.8), (136.2, 86.9), (145.1, 75.0), (158.9, 61.1), (181.6, 47.2), (175.6, 19.2), (167.0, 14.8),
           (164.8, 10.6), (164.4, 5.0), (131.7, 5.0), (128.1, 10.0), (121.7, 13.4), (113.8, 10.7), (109.2, 5.0)]
DRIP_B1_HOLES = [[(137.4, 24.9), (140.8, 16.0), (148.9, 11.7), (157.7, 14.3), (162.0, 22.4), (159.3, 31.2), (151.2, 35.6),
                  (142.4, 32.9)]]   # a back-lawn oak's trunk zone inside it
DRIP_B2 = [(186.9, 13.0), (190.9, 21.0), (194.8, 37.5), (207.2, 30.8), (222.0, 30.6), (222.0, 13.0), (215.7, 20.3),
           (209.1, 22.4), (203.4, 20.9), (199.1, 17.0), (197.1, 11.5), (198.1, 5.0), (188.1, 5.0)]
DRIP_ZONES = {"A, front": (DRIP_A, []), "B1, back": (DRIP_B1, DRIP_B1_HOLES), "B2, back": (DRIP_B2, [])}

TRUNK_CLEAR = 12.0       # ft from a lidar treetop (a trunk, roughly)
BIG_OAK_CLEAR = 20.0     # ft from the lone lawn oak and the bulge oak (their assumed root zones)
WELL_CLEAR = 100.0       # ft: a drip field from a private well (Table X)
FLOWS = (360.0, 420.0)   # gal/day: the house under and over 4,500 sq ft (Table III, with water-saving fixtures)
RATES = (0.064, 0.1, 0.15, 0.2)   # gal/sq ft/day: drip loading, poor to good soil


def area(poly) -> float:
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


@click.command()
@click.option("--print-zones", is_flag=True, help="Print the open pieces' outlines, cleaned and simplified, for the constants.")
def main(print_zones: bool) -> None:
    """Recompute the open ground for drip zones and print the areas against what the house needs."""
    from shapely.geometry import Point, Polygon, box
    from shapely.ops import unary_union

    import tow_plan as tp
    from drive_layout import layout
    from drive_plan import SurveyFrame, trees
    from envelope_plan import A_TURN
    from house_layout import DECK, DECK2
    from plan3d import Frame, field_features
    from site_plan import HOUSE_ST, PARCEL

    sf, to_m = SurveyFrame(), Frame()
    pipe, _, well = field_features()
    pipe, well = sf.from_site(pipe), sf.from_site(well)
    corners, _ = tp.place_a(sf, A_TURN, pipe, well)
    L = layout(corners)
    margin, program = tp.EXITS[A_TURN]
    phases = tp.moves(tp.TRUCKS["half"], 1 / tp.R_PLAN, L["A"], program)
    for ph in phases:
        ph.swept(tp.TRUCKS["half"])
    tow = unary_union([ph.rig.buffer(margin) for ph in phases])
    lot = Polygon([sf.from_site(p) for p in PARCEL])
    house = Polygon(HOUSE_ST)
    deck = unary_union([box(DECK[0], DECK[2], DECK[1], DECK[3]), box(DECK2[0], DECK2[2], DECK2[1], DECK2[3])])
    tr = trees(sf, to_m)
    trunks = unary_union([Point(t["st"]).buffer(BIG_OAK_CLEAR if ("lone" in t["name"] or "bulge" in t["name"]) else TRUNK_CLEAR)
                          for t in tr])
    tanks = box(TANKS[0], TANKS[2], TANKS[1], TANKS[3])
    common = unary_union([trunks, L["drive"].union(L["cover"]).buffer(2), L["approach"].buffer(2), deck.buffer(5),
                          Point(well).buffer(WELL_CLEAR), tanks.buffer(5), box(250 - 28, -10, 260, 200)])   # tree rows
    inset = lot.buffer(-5)
    front = box(-10, -10, 56.7, 400).intersection(inset).difference(common).difference(house.buffer(5))
    back = box(100.8, 0, 250, 110).intersection(inset).difference(common).difference(house.buffer(10)).difference(tow)
    rows = []
    for name, g in (("front, open", front), ("back-south, open", back)):
        pieces = sorted(getattr(g, "geoms", [g]), key=lambda p: -p.area)
        rows.append({"where": name, "sq ft": round(g.area),
                     "pieces over 100 sq ft": ", ".join(f"{p.area:.0f} at s {p.bounds[0]:.0f}-{p.bounds[2]:.0f}, t {p.bounds[1]:.0f}-{p.bounds[3]:.0f}"
                                                        for p in pieces if p.area > 100)})
    if print_zones:
        for name, g in (("A", front), ("B", back)):
            for piece in sorted(getattr(g, "geoms", [g]), key=lambda p: -p.area):
                q = piece.buffer(-2.0, join_style=2).buffer(2.0, join_style=2).simplify(1.0)   # drop necks under ~4 ft
                for part in sorted(getattr(q, "geoms", [q]), key=lambda p: -p.area):
                    if part.area > 300:
                        click.echo(f"{name}: {part.area:.0f} {[tuple(round(v, 1) for v in c) for c in part.exterior.coords][:-1]} holes {[[tuple(round(v, 1) for v in c) for c in h.coords][:-1] for h in part.interiors]}")
    for name, (poly, holes) in DRIP_ZONES.items():
        rows.append({"where": f"drawn zone {name}", "sq ft": round(area(poly) - sum(area(h) for h in holes)),
                     "pieces over 100 sq ft": f"{min(Point(p).distance(Point(well)) for p in poly):.0f} ft from the well at its nearest"})
    total = sum(area(p) - sum(area(h) for h in hs) for p, hs in DRIP_ZONES.values())
    with pl.Config(tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True, fmt_str_lengths=120, tbl_width_chars=200):
        click.echo("Open ground for a drip field (clear of trunks, the drive, the deck, the tow paths, the well's 100 ft, "
                   "the back-line tree rows; 5 ft in from the lot lines)")
        click.echo(pl.DataFrame(rows))
        need = [{"design flow (gal/day)": f"{q:g}", **{f"at {r:g} gal/sq ft/day": f"{q / r:,.0f}" for r in RATES}} for q in FLOWS]
        click.echo(f"\nDrip area needed (sq ft), against {total:,.0f} sq ft drawn; the soil test sets the rate")
        click.echo(pl.DataFrame(need))
    click.echo(f"\nTanks: {TANKS[1] - TANKS[0]:g} x {TANKS[3] - TANKS[2]:g} ft at s {TANKS[0]:g}-{TANKS[1]:g}, "
               f"t {TANKS[2]:g}-{TANKS[3]:g}; {Point((sum(TANKS[:2]) / 2, sum(TANKS[2:]) / 2)).distance(Point(well)):.0f} ft "
               f"from the well (50 required); pressure line {sum(math.dist(a, b) for a, b in zip(PRESSURE, PRESSURE[1:])):.0f} ft.")


if __name__ == "__main__":
    main()
