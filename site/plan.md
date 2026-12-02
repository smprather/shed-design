# The plan: 8400 Candelaria Dr

This is the whole plan in one place. `notes.md` keeps the evidence behind it: measurements,
sources, corrections and dates. This file says what we're doing, in what order, and what's
still undecided. Update it when a decision changes; record the facts behind the change in
`notes.md`.

Last updated: Nov 29 2026 (site A2 studied: doors to Candelaria, behind the house's NW corner, if the septic moves; building B removed from the 3D pages; two electric services: the add-on on the NW pole's meter through the buried line, the original house on a meter on its south wall; the house's roof and south face from the SE yard walk). Nov 15 2026 (the north-line wall dropped: ~$30k for ~2 dB; the window upgrades are the noise plan. Nov 13–14: the rebuilt US-290 in the 3D page, and the fence and window study, `fence_noise.py`). Nov 12 2026 (the 1971 deed restrictions found: no fence past the 45 ft line, and a detached building A isn't allowed on its face; an attorney's read comes before the kit. Nov 2: building A's groundwork: the house's power line moved to a new 207 ft run in conduit round the building, and the slab's crushed-rock base, for the owner to do themselves; `site/building-a-groundwork.md`. $85k all in. Oct 31: building A drawn turned 22.5° counter-clockwise and 4.75 ft off the fence, so a boat can drive out in one move; $82k all in; not settled. Oct 30: towing a boat in and out. Oct 28: the doors in the south gable end, a 12 × 12 for a boat and a 10 × 8, burgundy with black trim; on 14 ft legs and a slab dug into its high side, with power and closed-cell foam insulation: ~$83k all in, $51k of it the building on its slab; it comes first, and the drive much later).

## The four projects

| Project | What it is now | Status | Blocked on |
|---|---|---|---|
| **1. The building, at site A** (first: owner, Oct 24 2026) | A common 30 × 30 tube-frame kit on 14 ft legs, with a 12 × 12 door for a boat (owner, Oct 25 2026), on a concrete slab dug into its high side (owner, Oct 24), on the north strip between the well and the septic pipe. Site B is dropped (owner, Oct 18 2026): it had no slack between the septic pipe and the twin oak, cut into the oak's roots, wasn't a standard kit size, crowded the house and the septic truck's lane, and blocked little noise (notes, "Site B dropped"). A 30 × 30 there with east doors (Nov 1) can't be dug in, since its doors would be on the high side, and a towed boat can't get past the oak: too close to the oaks, in too narrow a gap, on too sloped a part of the yard, with no cheap or easy way out of the slope (owner; `tools/site_b_east.py`) | Modeled and priced: ~$85k likely all in, with power and closed-cell foam insulation ($49k of it the building on its slab); the doors in its front gable end at grade, with short concrete aprons. The groundwork, step by step: `site/building-a-groundwork.md` (Nov 2) | **The deed restrictions** (sec. 2 allows no detached building on its face; an attorney's read first); the buried service line; the septic layout (the drainfield may be under it) |
| **1b. Or site A2** (a study, Nov 29 2026) | The same kit square to the north line, doors facing Candelaria, behind the house's NW corner, with a 30 × 24 ft truck apron and a ~125 ft boat lane from the old curb cut along the existing drive: back in, drive out forward. Only if the septic system moves to the front yard first (`septic_layout.py`). `tools/site_a2.py`, `site/site-a2.png`, its own 3D page | ~$94k turnkey (site A ~$85k), plus the septic move (~$15–25k); a trench drain at the doors (they face uphill); at resale it likely returns ~$45–65k (notes, Dec 2) | The septic replacement; the attorney (7.5 ft from the house: could a covered link make it attached?); the add-on's line rerouted (~170 ft) |
| **2. Screening** (noise and views) | US-290 side: window upgrades (today thin-gap double-pane: ~8–11.5 dB indoors with laminated units or acoustic inserts); the 8 ft fence stays as it is; no new wall (dropped Nov 15 2026: ~$30k for ~2 dB). Back line: 21 new trees in the gaps | Back-line planting ready to buy; US-290 side modeled (`fence_noise.py`) | Septic layout |
| **3. Garage → kitchen** | Join the 21 × 21 ft attached garage, the hall beside it and the old kitchen into one ~680 sq ft kitchen. Its own repo: `smprather/kitchen-garage-renovation` | Idea stage (~90% likely); layout mocked up | Parking must move first; septic capacity question; structure (see its repo) |
| **4. The drive + porte-cochère** | Redesigned from scratch: loop D, a forecourt with a porte-cochère (2 cars nose to tail) and a passing lane, the service drive and north court, the shop lane to building A. Estate gravel, concrete-curbed | Designed, drawn in the renders; not priced: it comes much later (owner, Oct 24 2026) | Trunk tapes; buried lines; the septic layout; county permits |

## Order of work

**The building at site A comes first** (owner, Oct 24 2026): the shed, with a way to drive the
mower in. Its slab is dug in so the doors are at grade. The drive comes much later and is out of every budget for now. The building sits
between the well, the septic pipe and the buried service line, so a few cheap checks come
before its first dig.

### Step 0: before the building's first dig (now)

1. **Find the septic tank and drainfield.** Get the septic permit file from Travis County's
   on-site sewage facility (OSSF) office for this address. It usually has a drawing of the
   tank and drainfield.
   - **Also note what it was sized for** (gal/day, bedrooms, area), and whether the two-story
     add-on was reviewed. The kitchen and a future ~400 sq ft master addition (owner, Nov 29) take
     the house to ~4,500 sq ft, the edge of the next size bracket. Find where a larger field could
     go, and keep that area clear of building A (notes, "A future master addition").
   - **The system is far past its life** (owner, Nov 29). Its replacement could move to the
     front yard: ~200 ft from the well, pumped from the street, sized for ~4,500 sq ft. Then
     building A needn't hold the north strip for a bigger field. It has to fit round the front
     oaks and the deferred drive (notes, "A replacement septic system in the front yard?").
   - **Drawn as a proposal** (`tools/septic_layout.py`, the 3D page under Proposed): tanks in the front
     lawn, pumped from the drive; ~3,700 sq ft of subsurface drip in three zones, the front's south
     strip and the back lawn's south half, clear of trunks, the tow paths and the well's 100 ft.
     Enough if the soil takes ~0.1–0.115 gal/sq ft a day. A new field can't go back in the north
     strip (within 100 ft of the well), so building A needn't hold room for it (notes, "The
     replacement septic system, drawn").
   - The slab comes within 13.4 ft of the septic access pipe, and the short block wall by
     it stands on the 10 ft keep-out's edge. Nothing gets dug, poured or driven over the tank.
   - The county's building permit wants a site plan showing the septic system anyway.
   - The north end of the back-line trees and the septic truck's route wait on it too.
   - If there's no drawing, have the septic company locate and probe the tank lids and
     trenches next time it pumps.
2. **Locate the buried electric line.** It runs underground from the meter pole at the NW
   fence corner to the house's NW corner (owner, Oct 18 2026). The route between isn't known.
   - **Two services** (owner, Nov 29 2026): the original house is on the meter on its south
     wall, fed overhead from the street; **the add-on is on the NW pole's meter,** through this
     buried line. So the line is live and the reroute stands. Its cutover takes the add-on's
     power off for a few hours, not the whole house's (notes, "Two electric services").
   - **Decide first: keep both services, or move the add-on onto an upgraded front service?**
     The second (~$5–11k) retires the buried line and drops the reroute (~$3.5–6k), leaving the
     NW pole for building A alone. It's nearly a wash if the kitchen needs a bigger front service
     anyway. One electrician's visit to both panels (sizes, makes, circuits, a load calculation
     with the kitchen, the future master addition, an EV charger and building A) settles it.
     The house is all-electric (owner, Nov 29), so at ~4,500 sq ft one service needs ~320 A,
     ~$8–15k with the feeder. That leans to keeping both services, unless a panel must be
     replaced anyway (notes, "Two electric services", "A future master addition").
   - **Look in the pole's disconnect too:** its breaker size and whether it has spare spaces.
     Building A's power comes from there (project 1).
   - **Straight, it would pass over the well,** so it probably bends around it, and maybe
     around the septic tank.
   - **Straight, it would run ~32 ft under site A.**
   - **How to find it:**
     - It's private past the meter, so 811 won't mark it. Hire a private utility locator, or
       rent a cable locator (a transmitter on the line and a hand receiver; tool-rental
       shops have them).
     - A metal detector wouldn't do it: they rarely reach a cable 18–24 in down, and they
       don't follow a line.
     - Clues: which way the conduit sweeps into the ground at the pole and at the house, and
       a settled or off-color stripe in the grass.
   - Have the locator give the depth too.
   - **No slab or cut over the line as it is** (see notes, "A slab over the buried
     line"). Reroute it in new conduit around the building, in the same trench as the
     building's own feeder.
   - Call 811 (Texas811) as well before any digging, for the utility-owned lines.
3. **Stake the US-290 line.** A surveyor sets pins on it. The building sits 5 ft inside the
   surveyed line, and the fence wanders off it. Pin the back line on the same visit, for the
   planting; its fence is partly on the retail lot.
4. **Arborist visit**, one trip:
   - the twin oak: root-zone protection along the crews' route to the building (mats, the
     pump line), and the compacted ground under the parked cars;
   - the big leaning oak propped by the house's west wall;
   - the Ashe junipers at the NW corner: which are male (pollen). That check is best in
     December–January.
5. **Paperwork:**
   - **the deed restrictions** (found Nov 12 2026: Granada Hills Amended, 1971; notes, "The
     deed restrictions"). Sec. 2 allows only one dwelling with an attached garage or carport,
     so a detached building A isn't allowed on its face. Sec. 3 sets 10 ft from side lines
     (building A is at 10.2 ft) and 25 ft from a side street (if US-290 counts, it's ~15 ft
     too close).
     - **Have a real-estate attorney read them against this lot before ordering a kit or
       doing groundwork.**
     - Confirm them on the title commitment's Schedule B.
     - Fences: none past the 45 ft line; wood, rock or chain link; no height limit;
   - Travis County's accessory-building permit, and whether OSSF reviews a new building (or,
     later, a garage conversion) on a septic lot;
   - the kit dealer's drawings stamped for the county's wind load, and the slab's design for
     its anchors.

### Step 1: the building at site A (first)

See project 1. In order:
1. Locate everything buried (811, and a private locator for our own lines), then move the
   house's power line: a new 207 ft run in conduit round the building's back and door
   sides (the sprinklers' zones 7, 6 and 5 cross it, and zone 7's last rotor moves out of the
   boat door's apron: notes, "The sprinklers"), the building's feeder and a data conduit in its first leg. The owner digs and
   lays the conduit; an electrician pulls the wire and cuts over. Step by step in
   `site/building-a-groundwork.md`.
2. Clear the site and lay it out from the pins.
3. Dig the high side: the slab's pad, and the swale and graded slope round the north, east
   and west. Lay the crushed-rock base (38 tons; the owner may do it themselves, same
   guide), with the feeder's conduit stubbed up where the panel goes. The French drain to
   daylight on the low side, after the slab.
4. Form and pour the slab, from a line pump on the old drive, with the kit's anchors set in
   its thickened edges and the feeder's conduit coming up through it.
5. The dealer sets the kit on the slab and bolts it down.
6. Pour the aprons (pumped again). The mower drives in about a week after.
7. The electrician's rough-in: the panel, boxes and conduit on the frame.
8. The spray foam, then its thermal barrier.
9. The lights and devices; the breaker at the pole; inspection.

Mat the lawn and the twin oak's root zone for the whole job. No loaded trucks drive past the
oak.

### Step 2: this cool season (Oct–Feb), alongside

- **Plant the back-line trees.** October to February is the planting window; see project 2.
- **Mulch the twin oak**, 3–4 in deep out to the drip line where it isn't paved. Keep cars,
  bins and storage off its root zone.
- **Window upgrades** on the north and upstairs windows (project 2): acoustic inserts or laminated
  double-pane, with the frames sealed. They're the noise plan.
- **Pruning:** any oak pruning over the building or the crews' route goes July–January only
  (oak wilt). Finish it by the end of January, or wait until July.

### Step 3: later: the drive and the porte-cochère, then the kitchen

Not priced for now (owner, Oct 24 2026). Parking has to exist out front before the garage
stops being a garage.
1. **The forecourt, the porte-cochère and the south leg.** Cars can then park out front while
   the old drive still serves the north side.
2. **The north leg, the service drive and the north court,** in the old drive's footprint.
   The rest of the old drive and the walk come out.
3. **The shop lane and the court** in front of building A's aprons.
4. **The kitchen.**
5. **Arborist and paperwork for it:** the lone oak in the front lawn (trunk size and root
   zone), and Travis County's driveway permit for the second curb cut.

## Project 1: The building (site A; site B dropped Oct 18 2026)

**At site A, on a concrete slab dug into its high side** (owner, Oct 24 2026): a common
30 × 30 ft tube-frame kit. Its ridge runs back from the doors, which are in its front gable end
(owner, Oct 28 2026). That morning (Oct 24) it was on pier and beam, at ~$85k; the owner sent
it back to concrete to cut the cost.

**Turned 22.5° counter-clockwise** (Oct 31 2026; drawn for the owner and the family to see,
not settled):
- The doors face SSE, toward the open lawn and the shop court.
- It moved 4.75 ft further off the line, so its nearest corner is 10.2 ft from it.
- That's what lets a truck towing a boat drive out in one move (below).
- The maps, the 3D pages, the costs and the tow study all draw it turned.
- `A_TURN = 0` in `tools/envelope_plan.py` puts it back square to the line.

**Built to store a boat** (owner, Oct 25 2026): boat storage adds to a house near Lake Travis,
so the building is ready for one.
- **14 ft legs,** so a 12 ft roll-up fits with ~2 ft or more for its coil (the gable end
  rises toward its peak). The ridge is ~17.75 ft up.
- **A 12 × 12 ft door** clears most wake boats with the tower folded, pontoons with the
  bimini down and center consoles without a T-top.
  - A 10 ft door is tight for many of them.
  - Towers up and T-tops often stand over 12 ft. Check a boat's height on its trailer.
- **12 ft wide** leaves room to back in an 8.5 ft boat, the widest towed without a permit.
- **30 ft deep** takes a boat to ~24 ft on its trailer. The trailer adds ~4–5 ft past the
  bow; a swing-away tongue buys ~2 ft.
- The 3D plan has a 22 ft wake boat on its trailer in the west bay, for scale.
- **The boat needs a way in.** A pickup and trailer shouldn't cross the lawn: the way
  passes the twin oak's root zone, and the lawn ruts when it's wet. The shop lane
  (project 4) is the boat's road. Until it's built, the boat bay is a selling point more
  than a working one.
- **Towing it in and out** (Oct 30 2026; `tow-backyard.png`, `tools/tow_plan.py`). The model
  assumes a half-ton crew cab and the 22 ft boat, 47 ft bumper to stern, driven by a
  reasonably good driver, with margins for that:
  - **Square to the line** (as first planned):
    - The back-in works: the bumper ~94 ft out, then ~76 ft straight back.
    - One sweeping left out doesn't: the back-lawn oaks stand inside the circle it needs.
      Every way out the search finds runs the boat ~19 ft in under their crowns, except a
      three-point turn that passes ~1–2 ft off the building's SE corner.
  - **Turned 22.5° counter-clockwise** (as now drawn; the owner's guess), the way out is one
    forward move: 184 ft, 3.5 ft off the trunks and lot lines.
    - Pull out, hold the wheel right for one big loop round the open west lawn, then come
      straight east across the front of the building onto the shop lane.
    - The boat only brushes the crowns' edges (~40 sq ft, ≤5 ft in).
    - The back-in still fits: the bumper ~85 ft out, then 67 ft back.
    - The window is narrow, 20–24°. 10° either way doesn't fit, and neither does 45°.
    - (A 10° clockwise turn recommended earlier the same day doesn't hold: that search let
      the boat under the crowns' middles. Notes, "Towing the boat in and out".)
  - **Turned 90°** (Oct 31): the square footprint stays where it is, the doors on the east
    wall looking straight down the shop lane.
    - Out is easy: straight down the lane.
    - In is the trouble. The rig arrives nose-first and has to turn round, and the yard won't
      let it. The only way found backs and fills four times, over the septic strip (the
      drainfield is still unlocated) and along the house's west side under the oaks.
    - The ground also rises 0.5–2 ft in front of those doors, so their aprons would drain
      into the building.
    - Not worth it (notes, "Building A turned 22.5°, drawn").
  - **Either way the boat needs:**
    - the back-lawn oaks' limbs raised to ~11 ft over its path (July–January);
    - their trunks taped;
    - ~3,200 sq ft of lawn that takes the turns (turned 22.5°), worth grass pavers or
      gravel if it's used often.

**All the doors face south, in the gable end** (owner, Oct 18 and 28 2026), well away from
the septic pipe. As in the owner's front face (Wolf Steel's configurator, Oct 28):
- a 12 × 12 ft roll-up at the west end, for a boat, 1'6" from the corner;
- a 10 × 8 ft roll-up at the east end, 1'3" from the corner. The mower parks in that bay.
  It takes a pickup or a utility trailer, not a second boat. A 10 × 10 would take a ladder
  rack or a camper shell, for a little more;
- a commercial walk door between them, ~1'1" from each roll-up: hollow metal in a welded
  frame, a continuous hinge, Grade 1 hardware and a closer, so it won't sag or stick (notes,
  "The walk door"). The configurator's own door is the kit's; ask for a framed opening or
  their commercial door.
  - The configurator marks those 1'1" gaps in red. Ask the dealer whether the framing fits;
    if not, the walk door can move to the east wall.
- **The roof sheds east and west,** not onto the doors and aprons. Gutters on both eaves:
  the east one's downspouts away from the septic, the west one's away from the well.
- **The paint:** burgundy walls, black trim and a black wainscot ~2.5 ft high, light doors
  (the roof's color isn't in the screenshot). The 3D plan and the close-up draw it.

**Dig in, don't build up.** The ground under it rises ~2.9 ft to the NE corner, but the door
(south) side is within ~0.6 ft of level (2017 lidar at 1 m, ±0.5 ft).
- So the slab's top sits 0.8 ft over the SW corner's ground, and the doors are at grade.
- The NE corner is cut ~2.1 ft (2.7 ft to the bottom of the base).
- Building the low side up instead means ~90 cu yd of fill, stem walls and ~40 ft ramps:
  ~$89k against $51k, for the building alone.

The building on its slab, without power or insulation (they add the same to each):

| Slab | Dig | Fill | Ramps or aprons at the doors | Likely (80% band) |
|---|---|---|---|---|
| **Dug into the high side** (the plan) | 40 cu yd | 0 | aprons 8–10 ft | **$51k** ($45–56k) |
| Balanced cut and fill (the Oct 18 slab) | 15 cu yd | 8 cu yd | ramps 14–18 ft | $54k ($49–59k) |
| Built up, level with the high corner | 0 | 90 cu yd | ramps 38–42 ft | $89k ($81–97k) |
| Pier and beam, high side cut 2 ft (dropped) | | | a 25 ft ramp, a deck landing | $85k ($78–91k) |

- **The slab:** 4 in with rebar and thickened edges at the kit's anchors, on 4 in of base.
  It carries a pickup or a boat trailer.
- **The cut** is graded back at 2:1 from a 2 ft swale round the north, east and west.
  - Turned, the cut stays clear of the septic pipe's 10 ft ring, so the short block wall there
    is gone. (Square to the line, ~12 ft of wall up to ~2 ft high held the slope by the pipe.)
  - A French drain carries water round to daylight on the low SW side. Gutters are piped
    away.
  - **2:1 is too steep to mow.** It's for rock or groundcover. The S130 is rated to 13°, so
    feather the cut to the lawn at 5:1 where it mows: the east side's south ~20 ft and the
    west end.
  - **Behind the north wall, no slope the S130 can mow fits** in the 10 ft to the line. The
    strip is a dead end, too. Rock it or terrace it (below; notes, "The strip behind the
    building").
- **The soil** is Brackett (USDA soil survey): 10–20 in of soil over soft, weathered
  limestone, with rock showing in places. Little of the cut reaches rock. With only 4 in of
  soil, it would cost ~$0.5k more.
- **The aprons** are concrete at grade, falling away from the doors to the lawn.
  - The boat door's is 14 × 8 ft (~10%). A boat trailer backs straight in.
  - The walk door and the east roll-up open onto a 17 × 10 ft work apron (~7%), where the
    deck landing was to be, at floor level all the same. A roof over it for shade is to be
    discussed.
- **Placement:** first moved 3 ft west and 5 ft south of the old site A, so the north cut could
  be a slope rather than a wall. Then turned 22.5° and moved another 4.75 ft off the line. It's
  now 10.2 ft from the surveyed line at its nearest corner, 19.4 ft from the septic pipe and
  12.4 ft from the well.
  - Its NE corner is cut ~1.7 ft (was 2.1); the door sills sit 0.2–0.6 ft over the ground.

The 3D plan draws the slab, the graded cut, the wall, the aprons, the S130 and a boat inside.
**A close-up page** (Oct 27 2026) has just the building and the ground ~30 ft round it, on the
1 m lidar: https://claude.ai/artifact/8JBtwHwc9gbG8wbeGaT5kJ

Tube frame, dealer-installed (owner, Oct 18 2026: red-iron is out).

**Power** (owner, Oct 24 2026):
- **It comes from the meter pole,** not from the house's line.
  - The meter and the add-on's disconnect are on the pole at the NW fence corner, ~40 ft from
    the building. (The original house has its own meter, on its south wall: Nov 29.)
  - The building gets its own 100 A breaker there. If the disconnect has no spare spaces, it
    becomes a meter-main with spaces, and Pedernales Electric pulls and resets the meter for
    the swap.
  - The line to the house is the house's feeder, sized and protected for the house. Tapping
    the building off it in the yard isn't allowed.
- **The trench is shared.** The house's line has to be rerouted round the building anyway.
  - It's replaced, not patched (Nov 2): a new 207 ft run in 2½ in conduit from the pole round
    the building's back and door sides to the house's NW corner, with a pull box and no
    splices. ~$3.5–6k turnkey, less with the owner digging (`site/building-a-groundwork.md`,
    `tools/a_groundwork.py`). It was a ~60 ft spliced detour at $1–2.5k.
  - The building's 100 A feeder and a data conduit share its first 35 ft of trench, then
    branch 32 ft to the panel.
- **Inside:**
  - a 100 A main-breaker panel, with two ground rods;
  - EMT on the frame;
  - LED shop lights;
  - GFCI outlets every ~6 ft at bench height;
  - three 240 V circuits: a table saw, a dust collector, and a compressor or a mini-split;
  - lights outside the doors.

**Insulation, the high-grade kind** (owner, Oct 24 2026):
- **Closed-cell spray foam:** 2 in (~R-13) on the walls and gable ends, 3 in (~R-20) under
  the roof.
  - It seals the air and stops condensation on the steel, and nothing nests in it.
- **A thermal barrier over the foam:** an intumescent coating.
  - The code wants foam covered (IRC R316.4), and a woodshop has sparks and finishes.
- **The cheaper way:** the dealer's fiberglass blanket (R-13 walls, R-19 roof), ~$11k less.
  It's less airtight, and a tear lets condensation in.
- **The roll-up doors stay uninsulated.** Insulated sectional doors are an option (~$4–7.5k).

**Where the $85k goes** (likely, with the 10% contingency; turned 22.5°, Oct 31 2026; the line's new run, Nov 2):

| Part | Likely (80% band) |
|---|---|
| The building on its slab: the kit on 14 ft legs, the walk door, the slab, the dig, the aprons, prep, permits, access | $49k ($44–54k) |
| Power: the breaker at the pole, the feeder, the panel, the wiring | $13k ($11–15k) |
| Insulation: closed-cell foam and its thermal barrier | $17k ($15–19k) |
| The house's line in a new run round the building | $5k ($4–6k) |
| **All of it** | **$85k** ($79–91k) |

- Square to the line it was $83k ($77–89k) with the old detour: turned, the dig is a little
  shallower and the block wall goes. With the line's new run (Nov 2) it's $85k.

- Options, not in it: insulated doors and a ductless mini-split, ~$13k together.
- The 14 ft legs and the bigger doors cost ~$3k over the 11 ft kit, and the taller walls ~$1.5k
  more foam.

- **Cheaper still:**
  - fiberglass blanket instead of the foam and its barrier, ~$11k less;
  - gravel aprons instead of concrete, ~$1.5k less;
  - owner work: clearing the site, seeding the slope;
  - the kit's own walk door instead of the commercial one, ~$2k less. But sticky doors are
    the owner's pet peeve.
- For comparison, ~800 sq ft of portable wood sheds on blocks is ~$25–41k (notes, "For
  comparison: ~800 sq ft of portable sheds").
- Planning ranges from `tools/shed_cost.py`, not quotes. Notes, "Back to a slab" and "What the
  building at site A costs", have the breakdown, the sources and the owner work that cuts the
  cost.
- **Impervious cover: confirm the limit applies before anything else.**
  - Against 15%, the lot is already at ~17% (5,610 sq ft of 5,065 allowed; the deck is an L, Nov 13). The building and
    its aprons make it ~20%. With the new drive (old drive out), ~19% if gravel isn't counted,
    ~30% if it is.
  - But 15% is the City's SOS number, and the 1992 ordinance exempted single-family
    development on lots that existed by Nov 1, 1991. This one did (recorded plat Vol. 55
    Pg. 69; the April 1991 survey shows the house).
  - Ask Travis County TNR whether any limit applies to an accessory building here.
  - See notes, "Does the 15% even apply?".
- **Before anything:** trace the buried service line (it likely runs under the site) and
  find the drainfield and the tank's outline. The slab is 13.4 ft from the septic access
  pipe, and the short wall stands on the 10 ft keep-out's edge: nothing gets dug, poured or
  driven over the tank. If the tank is clear of it, the slope runs there too and the wall
  goes.
- **Decisions for you:**
  - the kit's dealer, from quotes against the spec sheet (notes, "Boat storage"); Wolf Steel
    Buildings is the one the front face was drawn in;
  - the east door: 10 × 8 (as drawn) or 10 × 10;
  - the roof's color;
  - foam and its barrier, or fiberglass blanket (~$11k);
  - concrete or gravel aprons;
  - the building's angle: turned 22.5° counter-clockwise, as drawn now, or back square to the line
    (`A_TURN = 0`). Turned, a boat can drive out in one move (above). The owner is checking with
    the family. The boat bay is for resale (owner, Oct 31: no boat or RV, and no 30 × 40), so
    square costs little;
  - the size, if 30 × 30 feels too big: a 24 × 30 keeps the boat bay (a 12 × 12 and an ~8 × 8
    door), ~$8k less (rough; notes, "Boat and RV storage is for resale");
  - the strip behind the north wall: rock it (recommended, ~$1–2k placed, vs. ~$0.2k of
    seed in the budget), or terrace it behind a low limestone boulder wall (~$3–5k more);
  - insulated doors and a mini-split, now or later;
  - a roof over the work apron, for shade (to be discussed).

The rest of this section is building B's study at site B, kept for the record.

**Footprint:** 23 × 43 ft (989 sq ft), square to the house, at the old carport spot
(`site-b.png`).

| Edge | Clearance | Limit |
|---|---|---|
| North wall (US-290) | 5.1 ft from the surveyed line at the NE corner | 5 ft setback |
| West end | 10.0 ft from the septic access pipe | 10 ft keep-out (until the county gives a number) |
| East end | 25.0 ft from the twin oak's near trunk | the oak's drip line (25.1 ft) |
| South side | ~15 ft to the house's north wall | ~12 ft septic truck lane |

**It fits with no slack on three sides.** Stake the line and pin down the septic pipe before
the slab is laid out.

**Issues to settle:**
- **The cross fence.** The ~4.5 ft fence and chain-link gate between the US-290 fence and the
  house sit about where B's east wall goes (from the photo, ±5 ft). Either the fence and gate
  move a few feet east, or B's east end stops short. Measure where the fence meets the house
  and the US-290 fence.
- **The gate** is the only way in for the septic truck and for B's construction. Pump and
  concrete trucks are ~8.5 ft wide, so a 12 ft opening is better than ~10.
- **The ground falls ~3.8 ft across the slab**, high at the NE corner by the oak. Level it
  with fill or a stem wall on the west side, never a cut toward the oak.
- **Overhead lines** run just outside the US-290 fence. Keep cranes, lifts and steel at least
  10 ft from them while erecting, and have the utility confirm the north eave's clearance.

**Construction access:**
- A concrete pump parks on the driveway, with a line or boom to the slab. No loaded trucks
  under the twin oak.
- The steel delivery's crane or forklift works from the paved drive. Lay plywood over mulch
  for anything wheeled beyond it.

**Look (Oct 18 2026):** dark grey on every surface, with two roll-up doors on the south long
wall. See `building-b-*.jpg` and the 3D page (`tools/building_b.html`), which has sliders
for the eave height and door size. Drawn with 12 × 12 ft doors at the quarter points and a
3:12 gable; both are placeholders.
- **The east door faces the house's NW corner, ~15 ft away.** That's tight for driving a
  vehicle in. The west door has the open yard in front of it.
- **If both doors take vehicles,** shift them west, or put the second door in the east end.

**For noise:** solid north wall with no doors, windows or vents; roll-up doors on the south or
east side; insulated wall panels. It's a yard shield: ~7 dB right behind it, ~3.5 dB at the
house's west end, ~1 dB or less elsewhere.

**Decisions for you:**
- **Eave height.** 12–14 ft shields more of the yard. Check the overhead-line clearance.
- **Use:** vehicles, trailer or RV/boat, shop. That sets the doors, slab thickness, power
  and water.
- **Doors:** sizes and which walls.
- **Power:** from the house side or the west. Never trench through the oak's root zone, and
  route around the buried service line once it's located.
- **Foundation:** build up the low (SW) side with compacted crushed-limestone base, not extra
  concrete.
  - About 66 cu yd at B, the cheapest way by ~$4k.
  - Slope the fill's edges where there's room. Put a block stem wall only where a slope
    can't go: the truck lane, root zones.
  - See notes, "Building up the low side".
- **For comparison, site A** (Oct 18 2026): 30 × 34 ft (1,020 sq ft) between the well and the
  septic pipe. It was 27 ft deep; the owner had the far (SSW) wall pushed out past 1,000 sq ft.
  - The 3D plan draws a shed there like B ("building A"). Its doors face east toward B: the
    only way in, along the strip past B.
  - **Better than B:** the ground falls 3.1 ft (B's falls 3.8), and it's ~90 ft from the oak.
  - **Worse than B:** the drainfield may be under it, the buried service line likely runs
    under it, and it's farther for trucks.
  - It also screens less of the house from US-290: it sits at the far west end.

## Project 2: Screening (noise and views)

### US-290 side (traffic noise and view)

- **No new wall or fence on the north line** (owner, Nov 15 2026: too expensive for what it
  does).
  - A 10 ft sealed wall (~$30k) would have bought only ~2 dB at the ground floor, ~0.5 dB
    upstairs and ~3 dB in the north yard (`fence_noise.py`; notes, "The north-line wall
    dropped").
  - It stays drawn in the 3D page under Proposed, for reference only.
- **The existing 8 ft fence stays as it is.** Sealing its gaps would gain ~0.2 dB, so that's
  dropped too. It stands partly beyond the surveyed line; who owns it matters only if it needs
  repair.
- **The noise plan is the windows** (owner: upgrading upstairs and down). Today's north and
  upstairs windows are double-pane with a thin air gap, no better than one pane for traffic
  noise. Indoor gains, from `fence_noise.py`:
  - a sealed acoustic insert inside each window (3–4 in gap): ~10.5–11.5 dB, the most, and
    it keeps the windows;
  - laminated double-pane with unequal panes (compare by OITC, ~30 or more): ~8–8.5 dB;
  - a new standard double-pane: only ~3–4 dB, mostly from its seals. Don't buy it for noise.
  - Both laminated and an insert: ~11–12 dB, only ~0.6 dB over the insert alone. The wall around
    the windows is the limit by then (~12–12.5 dB for windows that passed nothing), so pick one.
  - Seal the frames, doors and vents in the same job: leaks move every result by several dB.
  - **Indow Acoustic Grade on everything but the east side:** ~17 counted windows (~172 sq ft)
    plus the south bedrooms' 4 (~31 sq ft, Nov 29 photos): ~203 sq ft, ~$7.9k at Indow's $39/sq ft
    (10+ inserts), ~$8.4–8.6k with sales tax, plus shipping; DIY.
    About ~9–10 dB indoors on the north side.
  - **A replacement window for looks:** spec heavy laminated glass (OITC ~34 or more, ~$1,200–1,800
    a window installed, vs ~$400–470 for an insert). Its acoustic upgrade (~$150–600) is about an
    insert's price, so it's worth it in a window being replaced anyway; for noise alone, inserts.
- **The front 45.6 ft can't be fenced** (deed restrictions, sec. 3). Plantings can screen that
  stretch.

### Back line (the retail and apartments)

- **Planting** (21 new trees in the gaps of the existing tree line, `plan3d.py`):
  - 13 Nellie R. Stevens hollies, 10 ft in from the line (outside the utility easement),
    ~10 ft apart;
  - 4 yaupon (berried females) and 4 Texas mountain laurel, 22 ft in, between the hollies;
  - 6 planned spots are already under existing trees, and 2 are in the well's keep-out.
- **No cypress or juniper** (household allergies). The species list is in `notes.md`.
- **Buy:** 15-gal hollies (5–6 ft) reach ~15 ft in about 8 years with drip irrigation, and
  20–25 ft mature.
- **Install:** drip irrigation for 2–3 summers; deer cages on the yaupon and laurel; hand-dig
  under existing oaks.
- **What it screens:** the retail buildings, which sit behind our back line. The apartments
  are off to the south-west, beyond the line's reach, and the woods on the retail lot's south
  arm already hide them. Those woods are approved to stay as stormwater irrigation ground.
- **Behind the fence:** the retail's stormwater ponds run the length of our back line, a
  mowed grass basin with a pump. The developer plans no screening.

### Not drawn yet

- Trees along our south side line, if the arm's woods ever come down.
- A pergola or evergreens by the deck, which screen the most per foot of height where we
  sit.

## Project 3: Garage → kitchen

**Moved to its own private repo, `smprather/kitchen-garage-renovation` (Oct 16 2026).** It
holds the measurements, the layout mockup, the structure and the renovation's own list of
measurements. What ties it to the rest of this plan:

- **Parking first:** the circle drive and covered parking (project 4) must be in use before
  the garage stops holding cars.
- **Septic:** ask Travis County OSSF whether ~440 sq ft of added living area changes the
  required capacity. The same question goes for building B.
- **The deed restrictions (sec. 2)** want a garage or carport for 2–3 cars, attached to the
  house and "at least two car spaces wide". Converting the garage leaves the porte-cochère to
  be that carport, and as drawn it parks two cars nose to tail, one space wide. Make it two
  wide, or ask the attorney (notes, "The deed restrictions").
- **The apron stays a drive lane.** The old garage door becomes glass onto the apron. The
  apron is still the way to the north gate, for the septic truck and building B's
  construction.

## Project 4: The drive and the porte-cochère (redesigned from scratch, Oct 18 2026)

**Later, and not priced for now** (owner, Oct 24 2026): the building comes first, and the drive much
later in the planning. It stays in the renders, to show the future work.

**Leave room for a front-yard septic system** (Nov 29 2026): the old system is past its life, and
its replacement may move to the front. No paving or driving over its field or spray area; design
the two together (notes, "A replacement septic system in the front yard?").

See `drives.png` (the whole system), `front-yard.png` (the front) and the 3D viewer. Notes, "The
drive, redesigned from scratch", has the detail, the clearances and the sources.

- **The brief (owner):**
  - No tree removal.
  - Keep loop D.
  - Estate-style gravel, bounded by concrete so it never sinks or spreads.
  - A cover on the house front, out to the 45 ft line, for two cars nose to tail, with a lane
    outside it to pass a parked car.
  - The old drive and the front walk come out.
- **The layout:**
  - **Entrances:** a new one in the open south lawn, and the old curb cut on the north.
    Concrete aprons, flared, from the asphalt to 10 ft inside the line.
    - The asphalt is ~19.5 ft out from our front line. The strip between is the county's
      50 ft right-of-way, so each apron crosses it, as the old drive does.
  - **Loop D's legs** (12 ft) meet at the forecourt along the house front. The north leg runs
    through the open path between the lone oak and the bulge oak, ~13–14 ft from each.
  - **The porte-cochère:** 11 × 49 ft, its roof edge on the 45 ft line.
    - Two spaces, either side of the front door, 9 ft clear.
    - Stone columns like the porch's, a hipped roof at the house's pitch.
    - Pavers under it and into the door's recess.
  - **The forecourt's outer lane** (gravel) passes the parked cars.
  - **The service drive** (10 ft) follows the old drive's curl around the bulge oak to the
    **north court**, on the old garage apron.
    - The court is the septic truck's stop, a turnaround and two guest spaces.
    - It stops 12 ft from the twin oak, and 4 ft off the kitchen's new north glass.
  - **The shop lane** (10 ft) runs west past the house and the twin oak (12.2 ft) and along
    the strip to a gravel court in front of building A's aprons. Until then the aprons come
    down to the lawn (project 1).
- **The surfaces:**
  - 3/8 in angular gravel locked in a stabilizer grid, on compacted base;
  - concrete ribbon curbs along every gravel edge;
  - pavers mortar-set on a slab under the cover.
  - In the oaks' root zones, the base is built up on grade and the curbs are set on grade, not
    trenched.
- **The septic truck:** pumpers reach ~100–150 ft of hose and lift ~20–25 ft. From the street
  it's ~185 ft, too far. From the north court it's ~100 ft with ~18 ft of lift: that's its
  stop.
- **Cost:** out of every budget until the drive comes back into the planning. The last
  figures, and the unit prices, are in notes ("The drive, redesigned from scratch").
- **Impervious cover with building A and its aprons:** 18.6% if gravel doesn't count, 29.7% if it does. That
  waits on the county's answer, as for the building.
- **Before staking:**
  - **Tape the trunks** near the lanes: the bulge oak and its leaning crown over the north
    leg, the lone oak, the twin oak's crown by the shop lane, and the two back-lawn oaks by
    the shop lane and court.
  - **Find the crape myrtle and the AC unit.**
  - **Locate the 1991 electric line and the buried service line.**
  - **Find the street ditch** (a culvert for each entrance?).
- **Permits:** Travis County driveway permits for both entrances. The porte-cochère needs a
  building permit and must stay behind the 45 ft line, roof included. Check the deed
  restrictions too.

**Decisions for you:**
- the gravel's color;
- pavers or concrete under the cover;
- whether the shop lane is built now or after building A.

## Measurements still needed

The kitchen's measurements are listed in its own repo.

| What | Why | How |
|---|---|---|
| Cross fence: both ends, from the house's NW corner (A) | Building B's east end | Tape |
| Chain-link gate's clear opening | Truck access to B and the septic | Tape |
| The rusty casing by the burn barrel: is it the well? Its distance to both fences | Keep-outs for the trees and any wall | Look and tape |
| Lone front-lawn oak: trunk position and girth. Two tapes from house corners pin it: from the south rooms' front corners (south and north ends) | Loop D's north leg | Tape |
| Bulge oak, between the drive and the porch's north end (and the stump beside it): trunk position and girth, the same way from the porch's front corners; the height of its lowest limbs over the north leg (~s 32, t 86) | Loop D's north leg, the forecourt, the service drive | Tape; laser or pole |
| Trunks near the shop lane and building A's court: the back-lawn oaks near s 160, t 92 and s 173, t 83 (lidar treetops), from the house's NW corner (A); their lowest limbs over the lane | The shop lane and the court | Tape; laser or pole |
| The twin oak's limbs over the shop lane, along the house's north wall | Clearance for a pickup, trailer or septic truck | Laser or pole |
| The AC unit on the house's north wall: its ends and how far it stands out | The shop lane passes 3.4–7 ft off that wall | Tape |
| The crape myrtle in the south lawn: from the south rooms' front corners | The south leg | Tape |
| The street's edge at both entrances: a ditch? its depth | Culverts, driveway permits | Look and tape |
| Along the street: from the walk's center to the drive's south edge | Whether the drive was widened since 1991 (plat ~36 ft, aerial ~28 ft) | Tape |
| Twin oak's second trunk girth (worksheet 11) | Root-zone size | Tape around at 4.5 ft up |
| Branches over B's east end (17a) | Roof and erection clearance | Laser or pole |
| Eave height wanted for B | Noise, overhead lines | Decision |
| **House model:** photos taken square-on to each wall, with the 6 ft range pole (or a tape) standing against it: south wall, back walls, the two-story's south face, the front | Windows, doors, eave and gable heights on walls not yet seen | Photos |
| **House model:** ground to the gutter at the front porch, the garage's NE corner, the two-story's north eave and the back wall; the roof pitch on one gable (a phone level on the rake) | Heights and pitches (now guessed) | Laser or tape |
| **House model:** along the back wall from the SW corner: the deck's ends, the chimney, the back door; the deck's height above the lawn | Deck, chimney and door positions | Tape |
| **House model:** the step from the walk up to the porch, and from the deck down to the lawn | The floor level | Tape |
| **House model:** the pergola: its posts from the back wall and the two-story's south face, and the roof's height at both edges | Pergola (now guessed) | Tape |

## Sources

- `notes.md`: the running record behind every number here.
- Maps: `drives.png`, `front-yard.png`, `site-b.png`, `envelope.png`, `lot.png`, `north-yard.png`.
- 3D: `plan3d.html` (the viewer); the back-yard renders `backyard-bare.jpg` and
  `backyard-8yr.jpg`.
- **The private repo** (`smprather/shed-design-private`) holds:
  - the neighbors' plans, SP-2019-0411D (retail) and SP-2018-0138D (apartments);
  - the site photos;
  - our property papers (`property/`: the 1991 plat; closing, title and septic papers
    still to add);
