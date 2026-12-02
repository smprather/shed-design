# The plan: 8400 Candelaria Dr

This is the whole plan in one place. `notes.md` keeps the evidence behind it: measurements,
sources, corrections and dates. This file says what we're doing, in what order, and what's
still undecided. Update it when a decision changes; record the facts behind the change in
`notes.md`.

Last updated: Dec 2 2026 (building A parallel to the house's north wall, all its doors in the west gable end under a 10 ft open porch on the same slab, the porch's edge 25 ft from the back line so a pickup can swing in: ~$115k turnkey ($108–122k), ~$89k trade by trade; no drive lane can reach the west doors, so the shop lane is dropped. Earlier the same day: turnkey, everything hired out under a general contractor, so nothing waits on the owner: ~$108k ($101–115k), ~10–14 weeks if started now; trade by trade it's ~$83k. The retreat: the boat plan and site A2 dropped; building A back at site A, square to the line and 17 ft inside it where it costs least, on 11 ft legs with two 10 × 9 roll-ups, on a 5 in slab: ~$83k all in, $49k of it the building on its slab). Nov 29 2026 (site A2 studied: doors to Candelaria, behind the house's NW corner, if the septic moves; building B removed from the 3D pages; two electric services: the add-on on the NW pole's meter through the buried line, the original house on a meter on its south wall; the house's roof and south face from the SE yard walk). Nov 15 2026 (the north-line wall dropped: ~$30k for ~2 dB; the window upgrades are the noise plan. Nov 13–14: the rebuilt US-290 in the 3D page, and the fence and window study, `fence_noise.py`). Nov 12 2026 (the 1971 deed restrictions found: no fence past the 45 ft line, and a detached building A isn't allowed on its face; an attorney's read comes before the kit. Nov 2: building A's groundwork: the house's power line moved to a new 207 ft run in conduit round the building, and the slab's crushed-rock base, for the owner to do themselves; `site/building-a-groundwork.md`. $85k all in. Oct 31: building A drawn turned 22.5° counter-clockwise and 4.75 ft off the fence, so a boat can drive out in one move; $82k all in; not settled. Oct 30: towing a boat in and out. Oct 28: the doors in the south gable end, a 12 × 12 for a boat and a 10 × 8, burgundy with black trim; on 14 ft legs and a slab dug into its high side, with power and closed-cell foam insulation: ~$83k all in, $51k of it the building on its slab; it comes first, and the drive much later).

## The four projects

| Project | What it is now | Status | Blocked on |
|---|---|---|---|
| **1. The building, at site A** (first: owner, Oct 24 2026) | A common 30 × 30 tube-frame kit on 11 ft legs, on a 5 in concrete slab dug into its high side (owner, Oct 24 and Dec 2 2026), on the north strip between the well and the septic pipe: parallel to the house's north wall, two 10 × 9 roll-ups and a walk door in its west gable end under a 10 ft open porch on the same slab (a gable-end extension), the porch's edge 25 ft from the back line, where it costs least with room to drive in (owner, Dec 2). The boat plan (14 ft legs, a 12 × 12 door, turned 22.5°) is dropped: too expensive and too risky (owner, Dec 2). Site B is dropped (owner, Oct 18 2026): it had no slack between the septic pipe and the twin oak, cut into the oak's roots, wasn't a standard kit size, crowded the house and the septic truck's lane, and blocked little noise (notes, "Site B dropped"). A 30 × 30 there with east doors (Nov 1) can't be dug in, since its doors would be on the high side, and a towed boat couldn't get past the oak: too close to the oaks, in too narrow a gap, on too sloped a part of the yard, with no cheap or easy way out of the slope (owner; `tools/site_b_east.py`) | Modeled, placed and priced turnkey, everything hired out under a general contractor (owner, Dec 2 2026: "we need it now"): ~$115k likely all in ($108–122k), with power and closed-cell foam insulation; trade by trade, the owner running it, ~$89k; the doors at grade, with short concrete ramps from the porch's edge at the roll-ups. No drive lane reaches the west doors: the way in is across the back lawn (a loop there is an open question). The groundwork, step by step: `site/building-a-groundwork.md` (Nov 2, updated Dec 2) | **The deed restrictions** (sec. 2 allows no detached building on its face; an attorney's read first); the buried service line; the septic layout (the drainfield may be under it); the US-290 and back lines pinned |
| **1b. Site A2** (a study, Nov 29 2026; dropped Dec 2) | The same kit behind the house's NW corner, doors to Candelaria, with a boat lane from the old curb cut, if the septic moved to the front yard. Dropped with the boat plan (owner, Dec 2 2026): ~$94k plus the septic move. `tools/site_a2.py` and its 3D page stay as the record | Dropped | |
| **2. Screening** (noise and views) | US-290 side: window upgrades (today thin-gap double-pane: ~8–11.5 dB indoors with laminated units or acoustic inserts); the 8 ft fence stays as it is; no new wall (dropped Nov 15 2026: ~$30k for ~2 dB). Back line: 21 new trees in the gaps | Back-line planting ready to buy; US-290 side modeled (`fence_noise.py`) | Septic layout |
| **3. Garage → kitchen** | Join the 21 × 21 ft attached garage, the hall beside it and the old kitchen into one ~680 sq ft kitchen. Its own repo: `smprather/kitchen-garage-renovation` | Idea stage (~90% likely); layout mocked up | Parking must move first; septic capacity question; structure (see its repo) |
| **4. The drive + porte-cochère** | Redesigned from scratch: loop D, a forecourt with a porte-cochère (2 cars nose to tail) and a passing lane, the service drive and north court (the shop lane to building A dropped Dec 2 2026: no lane reaches its west doors). Estate gravel, concrete-curbed | Designed, drawn in the renders; not priced: it comes much later (owner, Oct 24 2026) | Trunk tapes; buried lines; the septic layout; county permits |

## Order of work

**The building at site A comes first** (owner, Oct 24 2026): the shed, with a way to drive the
mower in. Its slab is dug in so the doors are at grade. The drive comes much later and is out of every budget for now. The building sits
between the well, the septic pipe and the buried service line, so a few cheap checks come
before its first dig.

**All of it is hired out, under one general contractor** (owner, Dec 2 2026: "if this project
waits on me to do things, it could take a very very long time. we need it now"). The contractor
runs steps 0 and 1, the small jobs included. Only these wait on the owner: hiring the attorney
and the go on their answer, choosing the contractor and signing, the roof's color, and a few
hours with the add-on's power off at the cutover. Started this week, it's ~10–14 weeks: done
around March 2027 if the attorney's answer is clean and the kit comes on time (notes, "Turnkey").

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
     strip and the back lawn's south half, clear of trunks and the well's 100 ft.
     Enough if the soil takes ~0.1–0.115 gal/sq ft a day. A new field can't go back in the north
     strip (within 100 ft of the well), so building A needn't hold room for it (notes, "The
     replacement septic system, drawn").
   - The slab is 19.9 ft from the septic access pipe, and the cut stays outside its 10 ft
     keep-out. Nothing gets dug, poured or driven over the tank.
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
   - **Straight, it would run ~12 ft under building A** (26 ft through the dig, the porch and
     the ramps).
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
3. **Stake the US-290 line and the back line.** A surveyor sets pins on both. The building
   sits 18.7 ft inside the US-290 line at its nearest corner, and the fence wanders off it. It's
   set square to the back line, its porch's edge 25 ft in from it; the planting needs the back
   line too, and its fence is partly on the retail lot.
4. **Arborist visit**, one trip:
   - the twin oak: root-zone protection along the crews' route to the building (mats, the
     pump line), and the compacted ground under the parked cars;
   - the big leaning oak propped by the house's west wall;
   - the Ashe junipers at the NW corner: which are male (pollen). That check is best in
     December–January.
5. **Paperwork:**
   - **the deed restrictions** (found Nov 12 2026: Granada Hills Amended, 1971; notes, "The
     deed restrictions"). Sec. 2 allows only one dwelling with an attached garage or carport,
     so a detached building A isn't allowed on its face. Sec. 3 sets 10 ft from side and rear
     lines (building A is 18.7 ft from the US-290 line, and the porch 25 ft from the back
     line) and 25 ft from a side street (if US-290 counts, it's ~6 ft too close).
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
   house's power line: a new 205 ft run in conduit past the porch and round the building's
   south side (the sprinklers' zones 7, 6 and 5 cross it, and zone 7's last rotor moves out of
   the dig: notes, "The sprinklers"), the building's feeder and a data conduit in its first leg. The contractor's crew digs and
   lays the conduit; an electrician pulls the wire and cuts over. Step by step in
   `site/building-a-groundwork.md`.
2. Clear the site and lay it out from the pins.
3. Dig the high side: the pad for the slab and the porch, and the swale and graded slope
   round the north, east and south sides. Lay the crushed-rock base (44 tons with the ramps';
   same guide), with the feeder's conduit run under the porch and stubbed up where the panel
   goes. The French drain to daylight past the porch's SW corner, after the slab.
4. Form and pour the slab and the porch's in one pour, from a line pump on the old drive, with
   the kit's anchors set in its thickened edges (the porch's legs too) and the feeder's conduit
   coming up through it.
5. The dealer sets the kit and the porch's roof on the slab and bolts them down.
6. Pour the ramps at the roll-ups (pumped again). The mower drives in about a week after.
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
3. **No shop lane** (dropped Dec 2 2026): building A's doors face west, and no lane reaches
   them past the septic pipe's ring and the back-lawn oaks. A loop across the back lawn, south
   of the oaks, is the only way a lane could; an open question (project 1).
4. **The kitchen.**
5. **Arborist and paperwork for it:** the lone oak in the front lawn (trunk size and root
   zone), and Travis County's driveway permit for the second curb cut.

## Project 1: The building (site A; site B dropped Oct 18 2026)

**At site A, on a concrete slab dug into its high side** (owner, Oct 24 2026): a common
30 × 30 ft tube-frame kit on 11 ft legs, the ridge ~14.75 ft up. Its ridge runs back from the
doors, which are in its front (south) gable end (owner, Oct 28 2026). That morning (Oct 24) it
was on pier and beam, at ~$85k; the owner sent it back to concrete to cut the cost.

**The retreat** (owner, Dec 2 2026: "the boat plan is just too expensive and too risky"). The
boat plan is dropped: the 14 ft legs, the 12 × 12 door, the 22.5° turn and the tow paths
(Oct 25 – Dec 2), and site A2 with it (Nov 29). The boat study stays as the record (notes, "Boat
storage", "Towing the boat in and out", "Building A turned 22.5°, drawn"; `tools/tow_plan.py`).

**Parallel to the house, doors west under a porch** (owner, Dec 2 2026: "if we move away from the
fence a little, can we put all the doors on the west side. let's extend the slab 10ft beyond the
doors and include a covered roof for the extension", then "let's align parallel to the north wall
of the house. i think that would be more visually pleasing"; notes, "Parallel to the house"). It
was square to the line, its doors south, earlier that day (notes, "The retreat").
- **Parallel to the house's north wall,** which is square to the back line: ~9° off square to
  the US-290 line.
- **All the doors in the west gable end,** facing the back line:
  - two 10 × 9 ft roll-ups, 2 ft in from each corner (2–12 and 18–28 ft from the NW corner).
    That's about the largest an 11 ft leg takes, with ~2 ft over the door for its coil. They take
    a pickup, the mower or a utility trailer;
  - a commercial walk door between them, ~1.5 ft from each roll-up: hollow metal in a welded
    frame, a continuous hinge, Grade 1 hardware and a closer, so it won't sag or stick (notes,
    "The walk door"). Ask the dealer for a framed opening or their commercial door.
- **The porch** (dealers call it a gable-end extension, or an extended roof; on a side wall it
  would be a lean-to): the slab and the roof carried 10 ft past the doors, the roof on its own
  legs on the two eave lines and none across the front, so it's open in front of the doors.
  Gutters and two lights. Its slab falls 1.5% to its edge. ~$2.7–4.5k for the roof, ~$2–3k for
  the extra slab.
- **The roof sheds north and south,** not onto the doors. Gutters on both eaves: the north
  one's downspouts away from the septic pipe and the well, the south one's onto the lawn.
- **The paint:** burgundy walls, black trim and a black wainscot ~2.5 ft high, light doors
  (the roof's color isn't chosen). The 3D plan and the close-up draw it.

**Placed for the least cost, with room to drive in** (`tools/shed_cost.py --place`):
- Every middle on a grid over the strip, parallel to the house, at every slab level, priced
  turnkey under the keep-outs: the slab, porch and ramps 10 ft from the surveyed line, the
  septic pipe, the well and the back line (deed sec. 3's rear setback); 15 ft from the
  back-lawn oaks' trunks.
- **The doors face the back line,** so the porch's edge has to stand off it to drive in. The
  cheapest at each depth, trade by trade: 10 ft $87.8k, 15 ft $88.4k, 20 ft $88.8k, **25 ft
  $89.1k**, 30 ft $89.5k (~32 ft is the most any placement gets).
- **Chosen: 25 ft,** ~$1.5k turnkey over the deed's minimum: the back-line hollies take the
  first 10 ft, which leaves ~15 ft of open lawn to swing a pickup or a trailer in square to a
  door. The back-line planting's second row in front of the doors is dropped.
- **Where it stands:** 18.7 ft from the surveyed line at the NE corner (23.4 at the NW); 35.2 ft
  in from the back line at the door wall; 19.9 ft from the septic access pipe; 14.7 ft from the
  well (12.8 to the porch's north ramp); 17.4 ft from the back-lawn oaks' trunks; 41 ft from the
  meter pole. `A_CENTER` in `tools/envelope_plan.py`.
- **No drive lane reaches the doors.** From the house's side it would have to squeeze past the
  NE corner, ~5 ft from the septic pipe's ring, or through the back-lawn oaks' rings. Until
  there's a drive, the way in is across the back lawn, round south of the oaks; a gravel loop
  there is the only lane that could reach them (decisions, below).

**Dig in, don't build up.** The ground under it rises ~2 ft from the porch's SW corner to the
NE, away from the doors (2017 lidar at 1 m, ±0.5 ft).
- So the slab's top sits 0.1 ft under the NW corner's ground, and the doors are at grade. The
  porch's edge meets the lawn at its north end; at the roll-ups it stands ~0.4 and ~0.7 ft over
  the lawn, so short concrete ramps run down to it: 11% over 4 ft (north) and 10% over 8.5 ft
  (south).
- The NE corner is cut ~1.3 ft (2.1 ft to the bottom of the base): ~37 cu yd of soil, no fill.

The same building at three slab levels, turnkey (with power, insulation and the contractor):

| Slab | Dig | Fill | Stem walls | Ramps at the roll-ups | Likely (80% band) |
|---|---|---|---|---|---|
| **Dug into the high side** (the plan) | 37 cu yd | 0 | none | 4 and 8.5 ft | **$115k** ($108–122k) |
| Balanced cut and fill | 8 cu yd | 11 cu yd | 14 ft | 11.5 and 16 ft | $119k ($112–127k) |
| Built up, level with the high corner | 0 | 55 cu yd | 117 ft | 20.5 and 26.5 ft | $141k ($133–149k) |

- **The slab: 5 in** (owner, Dec 2 2026; the code's minimum is 3.5 in, the trade's habit 4):
  4,000 psi, #3 rebar at 18 in each way on chairs, thickened edges at the kit's anchors and the
  porch's legs, a vapor barrier, on 4 in of compacted crushed-limestone base. Saw cuts on a
  10 ft grid within ~12 hours; 7 days of wet cure or a curing compound.
  - The extra inch is ~$0.5–0.7k, under 1% of the job, for ~1.5× the bending strength and ~2×
    the stiffness: margin for jacks and loaded tires, and for the mixed ground under it (cut
    toward rock at the NE, soil at the SW).
  - The base, the rebar's height, the mix and the joints matter more than the inch. 6 in is for
    heavy trucks or a lift.
- **The cut** is graded back at 2:1 from a 2 ft swale round the north, east and south sides.
  - The cost model counts ~5 ft of low block wall (~0.5 ft) where the slope comes within 10 ft
    of the well; the 3D page grades it out a little steeper instead. A few hundred dollars
    either way. It stays clear of the septic pipe's ring.
  - A French drain carries water round to daylight past the porch's SW corner. Gutters are
    piped away.
  - **2:1 is too steep to mow.** It's for rock or groundcover. The S130 is rated to 13°, so
    feather the cut to the lawn at 5:1 where it mows.
  - **Behind the north wall** the strip is 18.7–23.4 ft wide, so a gentler slope may fit. Check
    it on the 1 m ground before choosing rock or grass (notes, "The strip behind the
    building").
- **The soil** is Brackett (USDA soil survey): 10–20 in of soil over soft, weathered
  limestone, with rock showing in places. Little of the cut reaches rock.
- **Trees:** ~527 sq ft of crown come out where the cut, the slab, the porch and the ramps go
  (2017 lidar canopy). They're in the budget.

The 3D plan draws the slab, the porch, the graded cut, the ramps and the S130 inside.
**A close-up page** (Oct 27 2026) has just the building and the ground round it, on the
1 m lidar: https://claude.ai/artifact/8JBtwHwc9gbG8wbeGaT5kJ

Tube frame, dealer-installed (owner, Oct 18 2026: red-iron is out).

**Power** (owner, Oct 24 2026):
- **It comes from the meter pole,** not from the house's line.
  - The meter and the add-on's disconnect are on the pole at the NW fence corner, 41 ft from
    the building. (The original house has its own meter, on its south wall: Nov 29.)
  - The building gets its own 100 A breaker there. If the disconnect has no spare spaces, it
    becomes a meter-main with spaces, and Pedernales Electric pulls and resets the meter for
    the swap.
  - The line to the house is the house's feeder, sized and protected for the house. Tapping
    the building off it in the yard isn't allowed.
- **The trench is shared.** The house's line has to be rerouted round the building anyway.
  - It's replaced, not patched (Nov 2): a new 205 ft run in 2½ in conduit from the pole, past
    the porch and round the building's south side to the house's NW corner, with a pull box and
    no splices (rerouted Dec 2 for the porch layout). ~$3.5–6k turnkey, less with the owner digging (`site/building-a-groundwork.md`,
    `tools/a_groundwork.py`). It was a ~60 ft spliced detour at $1–2.5k.
  - The building's 100 A feeder and a data conduit share its first 24 ft of trench, branch
    20 ft to the porch's NW corner and run 15 ft under the porch's slab to the panel, just
    inside the north wall by the doors: 59 ft.
- **Inside:**
  - a 100 A main-breaker panel, with two ground rods;
  - EMT on the frame;
  - LED shop lights;
  - GFCI outlets every ~6 ft at bench height;
  - three 240 V circuits: a table saw, a dust collector, and a compressor or a mini-split;
  - two lights under the porch.

**Insulation, the high-grade kind** (owner, Oct 24 2026):
- **Closed-cell spray foam:** 2 in (~R-13) on the walls and gable ends, 3 in (~R-20) under
  the roof.
  - It seals the air and stops condensation on the steel, and nothing nests in it.
- **A thermal barrier over the foam:** an intumescent coating.
  - The code wants foam covered (IRC R316.4), and a woodshop has sparks and finishes.
- **The cheaper way:** the dealer's fiberglass blanket (R-13 walls, R-19 roof), ~$11k less.
  It's less airtight, and a tear lets condensation in.
- **The roll-up doors stay uninsulated.** Insulated sectional doors are an option (~$3–6k).

**Where the $115k goes** (turnkey, likely, with the 10% contingency; Dec 2 2026):

| Part | Likely (80% band) |
|---|---|
| The building on its slab: the kit on 11 ft legs, the porch's roof, the walk door, the 5 in slab and the porch's, the dig, the ramps, the trees, prep, permits, access | $56k ($51–61k) |
| Power: the breaker at the pole, the feeder, the panel, the wiring | $14k ($11–16k) |
| Insulation: closed-cell foam and its thermal barrier | $15k ($13–17k) |
| The house's line in a new run round the building | $5k ($4–6k) |
| The small jobs, hired out: the attorney, the surveyor's pins and plot plan, the septic probe, the arborist, the sprinklers, gutters, rock behind the north wall, the lawn put back, the kit's tax and delivery | $11k ($9–12k) |
| The general contractor, 10–20% of the work | $15k ($11–18k) |
| **All of it, turnkey** | **$115k** ($108–122k), $128 a sq ft of the enclosed 900 |

- **Trade by trade,** with the owner hiring and scheduling each trade and doing the small jobs: $89k ($83–95k).
- **Wanting it fast** means the first good contractor free, not the cheapest of three: expect the upper half of
  the band, ~$115–122k.
- **A middle way:** a metal-building company that does the site work, the slab and the kit as one contract, with
  the electrician and the foam crew hired directly. It saves part of the fee, maybe $5–8k, but the owner
  schedules between three contracts.

- Square to the line with south doors and aprons (earlier on Dec 2) it was $108k turnkey,
  $83k trade by trade. The porch's roof, its slab, the ramps and a little more tree work add
  ~$6k, ~$7k with the contractor's fee.
- Options, not in it: insulated sectional doors (~$3–6k) and a ductless mini-split
  (~$4–7.5k), ~$11k together.

- **Cheaper still:**
  - fiberglass blanket instead of the foam and its barrier, ~$12–13k less with the fee;
  - the porch's slab without its roof, ~$3–5k less with the fee (the roof can come later);
  - owner work (clearing, the conduit, the rock base: `site/building-a-groundwork.md`) is off the
    table while it's wanted now;
  - the kit's own walk door instead of the commercial one, ~$2k less. But sticky doors are
    the owner's pet peeve.
- For comparison, ~800 sq ft of portable wood sheds on blocks is ~$25–41k (notes, "For
  comparison: ~800 sq ft of portable sheds").
- Planning ranges from `tools/shed_cost.py`, not quotes. Notes, "The retreat", "Back to a slab" and "What the
  building at site A costs", have the breakdown, the sources and the owner work that cuts the
  cost.
- **Impervious cover: confirm the limit applies before anything else.**
  - Against 15%, the lot is already at ~17% (5,610 sq ft of 5,065 allowed; the deck is an L, Nov 13). The building,
    its porch and ramps make it ~21% (6,960 sq ft). With the new drive (old drive out), ~19% if gravel isn't
    counted, ~25% if it is.
  - But 15% is the City's SOS number, and the 1992 ordinance exempted single-family
    development on lots that existed by Nov 1, 1991. This one did (recorded plat Vol. 55
    Pg. 69; the April 1991 survey shows the house).
  - Ask Travis County TNR whether any limit applies to an accessory building here.
  - See notes, "Does the 15% even apply?".
- **Before anything:** trace the buried service line (straight, it would run 12 ft under the
  building) and find the drainfield and the tank's outline. The slab is 19.9 ft from the septic
  access pipe and the cut stays outside its 10 ft ring: nothing gets dug, poured or driven over
  the tank.
- **Decisions for you** (defaults in brackets, so nothing waits: notes, "Turnkey"):
  - the general contractor, or a metal-building company that does it all; the kit's dealer, from quotes against the spec sheet (notes, "Boat storage", now with 11 ft
    legs and two 10 × 9 roll-ups); Wolf Steel Buildings is the one the front face was drawn in;
  - the roof's color;
  - foam and its barrier, or fiberglass blanket (~$12–13k) [foam];
  - a way to drive to the west doors: across the lawn as needed, or a gravel loop across the
    back lawn, south of the oaks [across the lawn, for now];
  - concrete or gravel ramps at the roll-ups [concrete];
  - the strip behind the north wall: rock, a gentler slope in grass if it fits, or a low limestone
    boulder terrace (~$3–5k more) [rock, in the price];
  - insulated doors and a mini-split, now or later [later; a 240 V circuit is there for it];
  - the porch's roof now or later [now, as asked; leaving it off saves ~$3–5k].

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
  - **No shop lane** (dropped Dec 2 2026). It ran west past the house and the twin oak along
    the strip to a court at building A's south doors. With the doors west, no lane reaches them
    past the septic pipe's ring and the back-lawn oaks; `SHOP_LANE` stays in
    `tools/drive_layout.py` as the record. A loop across the back lawn, south of the oaks, is
    the only lane that could (project 1).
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
- **Impervious cover with building A, its porch and ramps:** 18.9% if gravel doesn't count, 25.1% if it does (Dec 2 2026). That
  waits on the county's answer, as for the building.
- **Before staking:**
  - **Tape the trunks** near the lanes: the bulge oak and its leaning crown over the north
    leg, the lone oak, and the two back-lawn oaks by building A.
  - **Find the crape myrtle and the AC unit.**
  - **Locate the 1991 electric line and the buried service line.**
  - **Find the street ditch** (a culvert for each entrance?).
- **Permits:** Travis County driveway permits for both entrances. The porte-cochère needs a
  building permit and must stay behind the 45 ft line, roof included. Check the deed
  restrictions too.

**Decisions for you:**
- the gravel's color;
- pavers or concrete under the cover;
- whether to add a gravel loop across the back lawn, south of the oaks, to building A's west
  doors (no other lane reaches them), and whether now or with the drive.

## Measurements still needed

The kitchen's measurements are listed in its own repo.

| What | Why | How |
|---|---|---|
| Cross fence: both ends, from the house's NW corner (A) | Building B's east end | Tape |
| Chain-link gate's clear opening | Truck access to B and the septic | Tape |
| The rusty casing by the burn barrel: is it the well? Its distance to both fences | Keep-outs for the trees and any wall | Look and tape |
| Lone front-lawn oak: trunk position and girth. Two tapes from house corners pin it: from the south rooms' front corners (south and north ends) | Loop D's north leg | Tape |
| Bulge oak, between the drive and the porch's north end (and the stump beside it): trunk position and girth, the same way from the porch's front corners; the height of its lowest limbs over the north leg (~s 32, t 86) | Loop D's north leg, the forecourt, the service drive | Tape; laser or pole |
| The back-lawn oaks near s 160, t 92 and s 173, t 83 (lidar treetops): trunks from the house's NW corner (A), and their lowest limbs | Building A's 15 ft keep-out (17.4 ft now) and any loop to its doors | Tape; laser or pole |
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
