# The plan: 8400 Candelaria Dr

This is the whole plan in one place. `notes.md` keeps the evidence behind it: measurements,
sources, corrections and dates. This file says what we're doing, in what order, and what's
still undecided. Update it when a decision changes; record the facts behind the change in
`notes.md`.

Last updated: Dec 26 2026 (building A back to boat storage, now that its doors face Candelaria: 14 ft legs, a 12 × 12 door in the south bay, a boat backed straight in from the street and driven out forward: ~$117k turnkey ($110–124k), ~$91k trade by trade, ~$6k more than without the boat; `tools/boat_tow.py`). Dec 2 2026 (building A's doors in the east gable end, facing the house, not the west: west was a slip (owner). Parallel to the house's north wall, under a 10 ft open porch on the same slab, with 15 ft of open lawn past the porch, placed where it costs least: ~$111k turnkey ($104–118k), ~$86k trade by trade, on flatter ground than the west layout ($115k); in the afternoon the building shades its own porch; the shop lane reaches it again, with the drive. The porch's roof is ~$3.5k all in ($2.5–4.8k). Earlier the same day: the doors west, ~$115k, no lane to them; turnkey, everything hired out under a general contractor, so nothing waits on the owner: ~$108k ($101–115k), ~10–14 weeks if started now; trade by trade it's ~$83k. The retreat: the boat plan and site A2 dropped; building A back at site A, square to the line and 17 ft inside it where it costs least, on 11 ft legs with two 10 × 9 roll-ups, on a 5 in slab: ~$83k all in, $49k of it the building on its slab). Nov 29 2026 (site A2 studied: doors to Candelaria, behind the house's NW corner, if the septic moves; building B removed from the 3D pages; two electric services: the add-on on the NW pole's meter through the buried line, the original house on a meter on its south wall; the house's roof and south face from the SE yard walk). Nov 15 2026 (the north-line wall dropped: ~$30k for ~2 dB; the window upgrades are the noise plan. Nov 13–14: the rebuilt US-290 in the 3D page, and the fence and window study, `fence_noise.py`). Nov 12 2026 (the 1971 deed restrictions found: no fence past the 45 ft line, and a detached building A isn't allowed on its face; an attorney's read comes before the kit. Nov 2: building A's groundwork: the house's power line moved to a new 207 ft run in conduit round the building, and the slab's crushed-rock base, for the owner to do themselves; `site/building-a-groundwork.md`. $85k all in. Oct 31: building A drawn turned 22.5° counter-clockwise and 4.75 ft off the fence, so a boat can drive out in one move; $82k all in; not settled. Oct 30: towing a boat in and out. Oct 28: the doors in the south gable end, a 12 × 12 for a boat and a 10 × 8, burgundy with black trim; on 14 ft legs and a slab dug into its high side, with power and closed-cell foam insulation: ~$83k all in, $51k of it the building on its slab; it comes first, and the drive much later).

## The four projects

| Project | What it is now | Status | Blocked on |
|---|---|---|---|
| **1. The building, at site A** (first: owner, Oct 24 2026) | A common 30 × 30 tube-frame kit on 14 ft legs, for boat storage again (owner, Dec 26 2026), on a 5 in concrete slab dug into its high side (owner, Oct 24 and Dec 2 2026), on the north strip between the well and the septic pipe: parallel to the house's north wall, a 12 × 12 roll-up for a boat, a 10 × 9 and a walk door in its east gable end, facing the house and Candelaria, under a 10 ft open porch on the same slab (a gable-end extension), with 15 ft of open lawn past the porch, where it costs least (owner, Dec 2; "west" earlier that day was a slip). The old boat plan (doors south, turned 22.5°) is dropped: too expensive and too risky (owner, Dec 2); a boat now backs straight in from the street. Site B is dropped (owner, Oct 18 2026): it had no slack between the septic pipe and the twin oak, cut into the oak's roots, wasn't a standard kit size, crowded the house and the septic truck's lane, and blocked little noise (notes, "Site B dropped"). A 30 × 30 there with east doors (Nov 1) can't be dug in, since its doors would be on the high side, and a towed boat couldn't get past the oak: too close to the oaks, in too narrow a gap, on too sloped a part of the yard, with no cheap or easy way out of the slope (owner; `tools/site_b_east.py`) | Modeled, placed and priced turnkey, everything hired out under a general contractor (owner, Dec 2 2026: "we need it now"): ~$117k likely all in ($110–124k), with power and closed-cell foam insulation; trade by trade, the owner running it, ~$91k; the doors at grade, the porch's edge meeting the lawn (no ramps; the approach dug ~0.5 ft at the north door). The drive's shop lane reaches the porch, later; until then the way in is across the lawn. The groundwork, step by step: `site/building-a-groundwork.md` (Nov 2, updated Dec 2) | **The deed restrictions** (sec. 2 allows no detached building on its face; an attorney's read first); the buried service line; the septic layout (the drainfield may be under it); the US-290 and back lines pinned |
| **1b. Site A2** (a study, Nov 29 2026; dropped Dec 2) | The same kit behind the house's NW corner, doors to Candelaria, with a boat lane from the old curb cut, if the septic moved to the front yard. Dropped with the boat plan (owner, Dec 2 2026): ~$94k plus the septic move. `tools/site_a2.py` and its 3D page stay as the record | Dropped | |
| **2. Screening** (noise and views) | US-290 side: window upgrades (today thin-gap double-pane: ~8–11.5 dB indoors with laminated units or acoustic inserts); the 8 ft fence stays as it is; no new wall (dropped Nov 15 2026: ~$30k for ~2 dB). Back line: 21 new trees in the gaps | Back-line planting ready to buy; US-290 side modeled (`fence_noise.py`) | Septic layout |
| **3. Garage → kitchen** | Join the 21 × 21 ft attached garage, the hall beside it and the old kitchen into one ~680 sq ft kitchen. Its own repo: `smprather/kitchen-garage-renovation` | Idea stage (~90% likely); layout mocked up | Parking must move first; septic capacity question; structure (see its repo) |
| **4. The drive + porte-cochère** | Redesigned from scratch: loop D, a forecourt with a porte-cochère (2 cars nose to tail) and a passing lane, the service drive and north court, and the shop lane on to a court in front of building A's porch (its doors face the house since Dec 2 2026). Estate gravel, concrete-curbed | Designed, drawn in the renders; not priced: it comes much later (owner, Oct 24 2026) | Trunk tapes; buried lines; the septic layout; county permits |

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
   - The porch is 32.6 ft from the septic access pipe, and the cut stays outside its 10 ft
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
   - **Straight, it would pass ~3 ft from building A's slab and porch** (through the edge of the
     dug approach). If the locate finds it there, it can stay, hand-dug round, and the new run
     (~$5k) isn't needed.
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
     line"). If it runs under the work, reroute it in new conduit around the building, in the
     same trench as the building's own feeder.
   - Call 811 (Texas811) as well before any digging, for the utility-owned lines.
3. **Stake the US-290 line and the back line.** A surveyor sets pins on both. The building
   sits 23.6 ft inside the US-290 line at its nearest corner (the porch's), and the fence wanders
   off it. Its back wall is 12.7 ft in from the back line, square to it; the planting needs the
   back line too, and its fence is partly on the retail lot.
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
     lines (building A is 23.6 ft from the US-290 line, and 12.7 ft from the back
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
   house's power line, if it runs under the work: a new 223 ft run in conduit down the back strip
   behind the building and through the back lawn (the sprinklers' zones 7, 6 and 5 cross it, and zone 7's last rotor moves out of
   the dig: notes, "The sprinklers"), the building's feeder and a data conduit in its first leg. The contractor's crew digs and
   lays the conduit; an electrician pulls the wire and cuts over. Step by step in
   `site/building-a-groundwork.md`.
2. Clear the site and lay it out from the pins.
3. Dig the high side: the pad for the slab and the porch, the swale and graded slope round
   the north, west and south sides, and the approach at the north door. Lay the crushed-rock
   base (65 tons; same guide), with the feeder's conduit stubbed up where the panel goes,
   inside the back wall. The French drain to daylight past the SW corner, after the slab.
4. Form and pour the slab and the porch's in one pour, from a line pump on the old drive, with
   the kit's anchors set in its thickened edges (the porch's legs too) and the feeder's conduit
   coming up through it.
5. The dealer sets the kit and the porch's roof on the slab and bolts them down.
6. Rock the dug approach and grade its dip. The mower drives in about a week after the pour.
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
3. **The shop lane** along the house's north side to a gravel court in front of building A's
   porch (back since Dec 2 2026, the doors facing the house).
4. **The kitchen.**
5. **Arborist and paperwork for it:** the lone oak in the front lawn (trunk size and root
   zone), and Travis County's driveway permit for the second curb cut.

## Project 1: The building (site A; site B dropped Oct 18 2026)

**At site A, on a concrete slab dug into its high side** (owner, Oct 24 2026): a common
30 × 30 ft tube-frame kit on 14 ft legs (since Dec 26; 11 ft from Dec 2), the ridge ~17.75 ft up. Its ridge runs back from the
doors, which are all in one gable end (owner, Oct 28 2026; the east one, facing the house, since
Dec 2). That morning (Oct 24) it
was on pier and beam, at ~$85k; the owner sent it back to concrete to cut the cost.

**Boat storage again** (owner, Dec 26 2026: "now that the shed is rotated with the doors facing
candelaria, let's put it back into boat storage mode"; notes, "Back to boat storage"; `boat-tow.png`):
- **A boat backs straight in from Candelaria and drives out forward,** with no turn in the yard. The boat
  door looks down the gap between the house's north wall and the twin oak: ~100 ft dead straight from the
  door, then a gentle S on the old drive to the old curb cut, 206 ft from the bay to the front line.
- **It clears** the house's eaves by ~4 ft, the twin oak's trunks by 11 ft, the door jambs by 1.7 ft and the
  nearest back-lawn treetop by 3.5 ft (tape that trunk). `tools/boat_tow.py`, a 22 ft wake boat.
- **The catches:** ~200 ft of backing, starting from the street (a practiced driver or a spotter); the cross
  fence needs a 12 ft opening on the line; limbs raised to 11 ft over it; no loaded rig until the
  drainfield is found; until the drive is built, lawn past the garage, in dry weather.
- **It costs ~$6k more turnkey** than without the boat.

**The retreat** (owner, Dec 2 2026: "the boat plan is just too expensive and too risky"). The
old boat plan was dropped: the 14 ft legs and the 12 × 12 door (back since Dec 26), the 22.5° turn and the tow paths
(Oct 25 – Dec 2), and site A2 with it (Nov 29). The boat study stays as the record (notes, "Boat
storage", "Towing the boat in and out", "Building A turned 22.5°, drawn"; `tools/tow_plan.py`).

**Parallel to the house, doors east under a porch** (owner, Dec 2 2026: "let's extend the slab
10ft beyond the doors and include a covered roof for the extension", "let's align parallel to the
north wall of the house. i think that would be more visually pleasing", and then "i meant put the
doors on the East side. i just got my east/west confused"; notes, "Doors east, facing the house").
It was drawn with the doors west for a few hours that day; it was square to the line, its doors
south, before that (notes, "The retreat").
- **Parallel to the house's north wall,** which is square to the back line: ~9° off square to
  the US-290 line.
- **All the doors in the east gable end,** facing the house:
  - a 12 × 12 ft roll-up for the boat in the south bay, 1'6"–13'6" from the SE corner, with ~2 ft over
    it for its coil on the 14 ft legs. It takes most boats to ~22 ft with the tower folded;
  - a 10 × 9 ft roll-up in the north bay, 18'9"–28'9": the mower, a pickup or a utility trailer;
  - a commercial walk door between them, ~1 ft from each roll-up, hinged on its north edge:
    hollow metal in a welded frame, a continuous hinge, Grade 1 hardware and a closer, so it
    won't sag or stick (notes, "The walk door"). Ask the dealer for a framed opening or their
    commercial door.
- **The porch** (dealers call it a gable-end extension, or an extended roof; on a side wall it
  would be a lean-to): the slab and the roof carried 10 ft past the doors, the roof on its own
  legs on the two eave lines and none across the front, so it's open in front of the doors.
  Gutters and two lights. Its slab falls 1.5% to its edge.
  - **The roof: ~$2.4–4.2k from the dealer** ($8–14 a sq ft on 14 ft legs; open tube-frame carports run ~$6–8,
    open-sided metal buildings ~$8–12.50, a dealer's gable extension $10–15). **~$4k all in**
    ($3–5.5k) with the contingency and the contractor's fee. ~$14 a shaded sq ft, against
    ~$130 for the enclosed building: the cheapest cover on the job.
  - **Its shade** (the porch faces ESE): in summer the morning sun comes in under it to the
    doors until ~10:30–11 am (the roof is 3 ft higher since Dec 26), less each hour after, and **from ~2–2:30 pm to sunset the porch
    and the court are in the building's own shadow**, the hottest hours. The work under it (a
    chop saw dragged out, say) is in shade all afternoon.
  - Ordered with the kit as its own line, the dealer's crew sets it the same day. Added later it's
    a second trip, and the slab's thickened edges and anchors for its legs go in now either way.
- **The roof sheds north and south,** not onto the doors. Gutters on both eaves: the north
  one's downspouts away from the septic pipe and the well, the south one's onto the lawn.
- **The paint:** burgundy walls, black trim and a black wainscot ~2.5 ft high, light doors
  (the roof's color isn't chosen). The 3D plan and the close-up draw it.

**Placed for the least cost, with open lawn in front** (`tools/shed_cost.py --place`):
- Every middle on a grid over the strip, parallel to the house, at every slab level, priced
  turnkey under the keep-outs: the slab and porch 10 ft from the surveyed line, the septic pipe,
  the well and the back line (deed sec. 3's rear setback); 15 ft from the back-lawn oaks' trunks.
- **The open ground past the porch:** clear of the oaks' trunks by 12 ft, the septic pipe by
  10 ft, the line and the house, across the porch's width plus 2 ft a side. The most any
  placement gets is 22 ft. The cheapest, trade by trade: 10 or 15 ft, $85.5k; 20 ft, $86.0k (priced on 11 ft legs; the taller kit adds the same everywhere).
- **Chosen: 15 ft of open lawn,** room to pull a pickup or a trailer up to a door; the drive's
  shop court goes there later. 20 ft would add ~$0.5k and bring the porch within ~12 ft of the
  well.
- **Where it stands:** 23.6 ft from the surveyed line at the porch's NE corner (25.2 at the
  building's NE, 29.9 at its NW); 12.7 ft from the back line at the back wall; 32.6 ft from
  the septic access pipe; 15.7 ft from the well; 26 ft from the back-lawn oaks' trunks; 31 ft
  from the meter pole. `A_CENTER` and `A_DOORS` in `tools/envelope_plan.py`.
- **The way in:** across the lawn until the drive comes; then the drive's shop lane, along the
  house's north side past the twin oak (12.2 ft from its trunk), to a gravel court in front of
  the porch.

**Dig in, don't build up.** The ground there is nearly flat (2017 lidar at 1 m, ±0.5 ft): from
the SE corner it rises ~0.8 ft to the NE corner and falls ~0.8 ft to the SW.
- So the slab's top sits 0.75 ft over the SE corner's ground, and the doors are at grade. The
  porch's edge meets the lawn at both roll-ups: no ramps. Past the north door the ground rises
  ~0.5 ft, so the approach is dug down to the edge at 10% at most, ~8 ft out, rock over fabric,
  with a shallow dip across it carrying the water round the north side.
- The NE corner is cut to the slab's top (0.8 ft to the bottom of the base); the SW corner stands
  1.5 ft over the ground, its base filled under it: ~11 cu yd dug, ~5 filled.

The same building at three slab levels, turnkey (with power, insulation and the contractor):

| Slab | Dig | Fill | Stem walls | Ramps at the roll-ups | Likely (80% band) |
|---|---|---|---|---|---|
| **Dug into the high side** (the plan) | 11 cu yd | 5 cu yd | none | none | **$117k** ($110–124k) |
| Balanced cut and fill | 7 cu yd | 8 cu yd | none | 3 ft (south) | $118k ($110–125k) |
| Built up, level with the high corner | 3 cu yd | 14 cu yd | 6 ft | 4.5 ft (south) | $119k ($112–126k) |

- **The slab: 5 in** (owner, Dec 2 2026; the code's minimum is 3.5 in, the trade's habit 4):
  4,000 psi, #3 rebar at 18 in each way on chairs, thickened edges at the kit's anchors and the
  porch's legs, a vapor barrier, on 4 in of compacted crushed-limestone base. Saw cuts on a
  10 ft grid within ~12 hours; 7 days of wet cure or a curing compound.
  - The extra inch is ~$0.5–0.7k, under 1% of the job, for ~1.5× the bending strength and ~2×
    the stiffness: margin for jacks and loaded tires, and for the mixed ground under it (cut at
    the NE, filled base at the SW).
  - The base, the rebar's height, the mix and the joints matter more than the inch. 6 in is for
    heavy trucks or a lift.
- **The cut** is graded back at 2:1 from a 2 ft swale round the north, west and south sides.
  - No block wall: the slope clears the septic pipe's and the well's 10 ft rings.
  - A French drain along the north side from the porch's edge, round the back wall to daylight
    past the low SW corner. Gutters are piped away.
  - **2:1 is too steep to mow.** It's for rock or groundcover. The S130 is rated to 13°, so
    feather the cut to the lawn at 5:1 where it mows.
  - **Behind the north wall** the strip is 25–30 ft wide to the line: room for a gentle slope
    in grass (notes, "The strip behind the building").
- **The soil** is Brackett (USDA soil survey): 10–20 in of soil over soft, weathered
  limestone, with rock showing in places. The cut barely reaches it.
- **Trees:** ~474 sq ft of crown come out where the cut, the slab and the porch go (2017 lidar
  canopy). They're in the budget. The back-line planting's spots behind the building are
  dropped: it stands 12.7 ft from the back line and screens that stretch itself.

The 3D plan draws the slab, the porch, the graded cut, the dug approach and the S130 inside.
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
- **The trench is shared.** The house's line is rerouted round the building unless the locate
  finds it clear of the work (straight, it passes ~3 ft from the slab and the porch).
  - It's replaced, not patched (Nov 2): a new 223 ft run in 2½ in conduit from the pole, south
    down the back strip behind the building and through the back lawn to the house's NW corner,
    with a pull box and no splices (rerouted Dec 2 for the doors east). ~$3.5–6k turnkey
    (`site/building-a-groundwork.md`, `tools/a_groundwork.py`). It was a ~60 ft spliced detour
    at $1–2.5k.
  - The building's 100 A feeder and a data conduit share its first 33 ft of trench, then run
    8 ft east to the back wall and up through the slab to the panel, just inside the back wall
    by the north corner: 43 ft.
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
- **The cheaper way:** the dealer's fiberglass blanket (R-13 walls, R-19 roof), ~$12k less.
  It's less airtight, and a tear lets condensation in.
- **The roll-up doors stay uninsulated.** Insulated sectional doors are an option (~$3–6k).

**Where the $117k goes** (turnkey, likely, with the 10% contingency; Dec 26 2026):

| Part | Likely (80% band) |
|---|---|
| The building on its slab: the kit on 14 ft legs, the porch's roof, the walk door, the 5 in slab and the porch's, the dig, the approach, the trees, prep, permits, access | $56k ($51–61k) |
| Power: the breaker at the pole, the feeder, the panel, the wiring | $13k ($11–15k) |
| Insulation: closed-cell foam and its thermal barrier | $17k ($15–19k) |
| The house's line in a new run round the building (unless the locate finds it clear) | $5k ($4–6k) |
| The small jobs, hired out: the attorney, the surveyor's pins and plot plan, the septic probe, the arborist, the sprinklers, gutters, rock behind the north wall, the lawn put back, the kit's tax and delivery | $11k ($9–12k) |
| The general contractor, 10–20% of the work | $15k ($11–19k) |
| **All of it, turnkey** | **$117k** ($110–124k), $130 a sq ft of the enclosed 900 |

- **Trade by trade,** with the owner hiring and scheduling each trade and doing the small jobs: $91k ($85–97k).
- **Wanting it fast** means the first good contractor free, not the cheapest of three: expect the upper half of
  the band, ~$117–124k.
- **A middle way:** a metal-building company that does the site work, the slab and the kit as one contract, with
  the electrician and the foam crew hired directly. It saves part of the fee, maybe $5–8k, but the owner
  schedules between three contracts.

- On 11 ft legs with two 10 × 9 doors (Dec 2 – 26) it was $111k turnkey, $86k trade by trade.
- Square to the line with south doors and aprons (earlier on Dec 2) it was $108k turnkey,
  $83k trade by trade. The porch's roof and its slab added ~$3k net, with the flatter ground
  taking back some of it. With the doors west it was $115k.
- Options, not in it: insulated sectional doors (~$3–6k) and a ductless mini-split
  (~$4–7.5k), ~$12k together.

- **Cheaper still:**
  - fiberglass blanket instead of the foam and its barrier, ~$13–14k less with the fee;
  - the porch's slab without its roof, ~$4k less with the fee ($3–5.5k; the roof can come
    later, at a second trip's cost; pour its legs' thickened edges and anchors now);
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
  - Against 15%, the lot is already at ~17% (5,610 sq ft of 5,065 allowed; the deck is an L, Nov 13). The building
    and its porch make it ~20% (6,810 sq ft). With the new drive (old drive out, the shop lane and court in),
    ~19% if gravel isn't counted, ~30% if it is.
  - But 15% is the City's SOS number, and the 1992 ordinance exempted single-family
    development on lots that existed by Nov 1, 1991. This one did (recorded plat Vol. 55
    Pg. 69; the April 1991 survey shows the house).
  - Ask Travis County TNR whether any limit applies to an accessory building here.
  - See notes, "Does the 15% even apply?".
- **Before anything:** trace the buried service line (straight, it would pass ~3 ft from the
  slab and the porch) and find the drainfield and the tank's outline. The porch is 32.6 ft from
  the septic access pipe and the cut stays outside its 10 ft ring: nothing gets dug, poured or
  driven over the tank.
- **Decisions for you** (defaults in brackets, so nothing waits: notes, "Turnkey"):
  - the general contractor, or a metal-building company that does it all; the kit's dealer, from quotes against the spec sheet (notes, "Boat storage", with a 12 × 12 and a
    10 × 9 roll-up and the porch); Wolf Steel Buildings is the one the front face was drawn in;
  - the roof's color;
  - foam and its barrier, or fiberglass blanket (~$13–14k) [foam];
  - the dug approach at the north door: rock over fabric, or concrete [rock];
  - the strip behind the north wall: rock, a gentler slope in grass if it fits, or a low limestone
    boulder terrace (~$3–5k more) [rock, in the price];
  - insulated doors and a mini-split, now or later [later; a 240 V circuit is there for it];
  - the porch's roof now or later [now, with the kit; leaving it off saves ~$4k, $3–5.5k].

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
  - **The shop lane** runs west past the house's north wall and the twin oak (12.2 ft from its
    trunk) to a gravel court in front of building A's porch, 15 ft out and 2 ft wider than it
    each side (since Dec 2 2026, the doors facing the house). It runs dead straight on the boat's line (Dec 26).
    For a boat, widen the service drive's curl and the north entrance 1–2 ft. It passes 3.9 ft from the house's
    north wall (the AC unit, the eave's drip) and along the old service line if that's
    straight. The old boat plan's lane to the south doors stays as `SHOP_LANE_SOUTH_DOORS`.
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
- **Impervious cover with building A and its porch:** 19.0% if gravel doesn't count, 29.8% if it does (Dec 26 2026). That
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
- whether the shop lane and its court in front of building A come with the rest of the drive,
  or earlier on their own.

## Measurements still needed

The kitchen's measurements are listed in its own repo.

| What | Why | How |
|---|---|---|
| Cross fence: both ends, from the house's NW corner (A) | Building B's east end | Tape |
| Chain-link gate's clear opening, and where the cross fence meets the boat's line | The boat (12 ft or more), truck access to the septic | Tape |
| The rusty casing by the burn barrel: is it the well? Its distance to both fences | Keep-outs for the trees and any wall | Look and tape |
| Lone front-lawn oak: trunk position and girth. Two tapes from house corners pin it: from the south rooms' front corners (south and north ends) | Loop D's north leg | Tape |
| Bulge oak, between the drive and the porch's north end (and the stump beside it): trunk position and girth, the same way from the porch's front corners; the height of its lowest limbs over the north leg (~s 32, t 86) | Loop D's north leg, the forecourt, the service drive | Tape; laser or pole |
| The back-lawn oaks near s 160, t 92 and s 173, t 83 (lidar treetops): trunks from the house's NW corner (A), and their lowest limbs | The boat's line passes 3.5 ft from the first one's treetop (Dec 26 2026); building A's 15 ft keep-out (26 ft now) | Tape; laser or pole |
| The twin oak's limbs over the shop lane, along the house's north wall | Clearance for a boat (11 ft), a trailer or a septic truck | Laser or pole |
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
- Maps: `drives.png`, `boat-tow.png`, `front-yard.png`, `site-b.png`, `envelope.png`, `lot.png`, `north-yard.png`.
- 3D: `plan3d.html` (the viewer); the back-yard renders `backyard-bare.jpg` and
  `backyard-8yr.jpg`.
- **The private repo** (`smprather/shed-design-private`) holds:
  - the neighbors' plans, SP-2019-0411D (retail) and SP-2018-0138D (apartments);
  - the site photos;
  - our property papers (`property/`: the 1991 plat; closing, title and septic papers
    still to add);
