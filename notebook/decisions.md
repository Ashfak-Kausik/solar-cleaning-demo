# Decision log

We record here every choice that shapes the design. We do not rewrite an old decision. If we change our mind, we add a new dated entry that names the one it replaces.

---

## 2026-12-24

### Q1. Where does our design reasoning live?

**Decision.** This notebook is the single source of truth. Every design value used in simulation, CAD or firmware must trace back to an entry here. Measured site and panel facts are entered in our Google Sheet and exported to `data/raw/mist_site_panel.csv`, which the entries read.

**Alternatives rejected.** Keeping the reasoning in slides, chat or separate documents. Keeping it only in code comments.

**Why.** Scattered notes drift apart, and nobody can tell which number is current. One place with check scripts lets us notice when a value and its reasoning no longer agree.

**Affects.** All entries, and everything in `sim/`, `cad/` and `firmware/`.

### Q2. What is the Phase 1 target?

**Decision.** One 2 x 2 block of MIST Site A modules: two along the row and two up the slope, 10.33 m² of module area. A person places the robot and takes it away.

**Alternatives rejected.** A single module, which has no gap to cross. A full row or the whole roof, which adds distance and logistics before the basics work. Starting with UAV deployment.

**Why.** The 2 x 2 block is the smallest area that contains every basic difficulty: the gap along the row, the gap between upper and lower modules, all four outer edges, and the full slope length.

**Affects.** Coverage planning, battery and water sizing, the lab test rig, and our definition of "done" in `docs/00_project_brief.md`.

### Q3. Do we design for one panel or for many?

**Decision.** We design a parametric, adaptable system. Panel size, gap, tilt, frame height and brush width are inputs to our calculations, not fixed numbers inside them. The MIST panels are the first case, not the only case.

**Alternatives rejected.** A robot shaped only around the ASTRO N5 module. A universal robot meant to fit every site from the start.

**Why.** Several of our own site values are still NULL, so the design must be able to absorb a new number without starting again. It also lets us apply the work to other arrays. Trying to fit every site now would leave us without a clear target to test.

**Affects.** How every entry writes its equations, the CAD parameters, and the configuration of the firmware and simulation.

### Q4. How do we weigh the criteria for reference designs?

**Decision.** Fit to our case 0.30, evidence 0.25, buildability 0.20, scratch and fall safety 0.15, open material 0.10. **We can revise these weights** with a new dated entry.

**Alternatives rejected.** Equal weights, which would let open code count as much as working on our slope. Ranking by impression, without scores.

**Why.** An example that cannot work at 22.5 deg helps us little, so fit comes first. Evidence is next because much of the catalogue is marketing. Safety has a lower weight here only because few sources publish data on it. In the design itself, no scratches and no falls are requirements, not something we trade against other points.

**Affects.** Entry 00, `data/processed/reference_scores.csv` and the shortlists. In entry 00, moving 0.05 of weight between any two criteria never lets an outside example overtake a shortlisted one. In the servicing interface, two examples draw level in 2 of the 20 cases.

### Q5. Where are the master copies of our data?

**Decision.** `data/raw/mist_site_panel.csv` and `data/raw/catalogue.csv` in this repo are now the master copies. We edit them here, not in the Google Sheet. **This replaces the part of Q1** that said we enter facts in the Google Sheet and export them. The rest of Q1 stands.

**Alternatives rejected.** Keeping the Google Sheet as the master and exporting after each change. Keeping both and merging by hand.

**Why.** Two copies drift apart. In the repo, every change to a value has a date and a reason, and the check scripts run on the same file that we edit.

**Affects.** Every entry, both files, and `docs/00_project_brief.md`. With this decision we applied the corrections found in entry 00 to `catalogue.csv`:

- #2 IFBOT M20: rated 0 to 15 deg, wet cleaning only. The size was also filled in from the same page.
- #13 MULTIFIT: the 15 deg limit and the 60 mm gap belong to MR-T1, not MR-XY.
- #16: the paper gives 0.85 as the dry hexagon friction in its results but as the wet value in its conclusion. We use 0.76 for wet.

### Q6. Which coordinate frames do we use?

**Decision.** The panel frame has its origin at the lower-left corner of the 2 x 2 block, x along the row to the right, y up the slope, and z out of the glass. The world frame shares the origin and the x axis, and has z straight up. The tilt is a positive rotation about x. Entry 01 gives the full definition.

**Alternatives rejected.** z pointing into the glass, which gives the robot a negative height. An origin at the centre of the block, which makes lane and edge positions harder to read. y pointing down the slope.

**Why.** Positions on the block are never negative, gravity has clear signs, and a person standing below the table sees the axes as drawn.

**Affects.** Every later entry, simulation, CAD and firmware.

### Q7. What range of panels must the robot handle? (OPEN)

**Open decision.** Nothing is fixed yet. Entry 01 proposes these design ranges as a starting point, all "proposed, to be decided":

| Parameter | Proposed range | Unit |
|---|---|---|
| tilt | 0 to 30 | deg |
| module length | 1700 to 2400 | mm |
| module width | 1000 to 1310 | mm |
| row gap | 0 to 60 | mm |
| slope gap | 0 to 60 | mm |
| frame lip height | 0 to 5 | mm |
| height mismatch | 0 to 10 | mm |

**Why it is open.** The slope gap, frame lip height and height mismatch are still NULL at MIST, and the ranges for module size are assumed. Wide ranges also cost size and weight.

**What will settle it.** The next roof visit (`docs/measurement_plan.md`), datasheets of other common modules, and the friction limits from entry 02. We then add a new dated decision that replaces this one.

**Affects.** Track length, ground clearance, brush width and the holding force on the slope.

### Q8. How do we count stability, and how do we answer slip?

**Decision.** We check every design against sliding and tipping with a safety factor of 1.5 as the target. The brush reaction is positive when it pushes the robot down the slope, and we design for that sign until the brush direction is chosen. If a track slips, we first change contact area, rubber or tread. Downforce is the backup. We do not add weight to gain grip.

**Alternatives rejected.** A safety factor of 1, which leaves nothing for dust, water or braking. Adding weight: it leaves the needed friction unchanged and raises the contact pressure, and the measured data in paper #16 show friction falling with pressure.

**Why.** Entry 02 derives the conditions. The factor 1.5 was already our target in the site file (row 65). We can revise it when we have slide test results.

**Affects.** Tracks, brush, mass layout, control of starts and stops, and the slide test.

**Input to Q7, which stays open.** With this safety factor, the best wet tread in our catalogue holds up to about 26.9 deg without any brush force. A range up to 30 deg would need better friction, downforce or a smaller factor.

### Q9. Which way does the brush turn?

Status: **proposed**, to be confirmed by the brush force test (`docs/test_plan.md`, test 2).

**Decision.** Where the brush touches the glass, the bristles sweep **down** the slope. The glass then pushes the robot up the slope ($F_b$ negative), which helps it to hold, and dirt and water go downhill. **This replaces the brush-sign part of Q8**, which said that we design for the bad sign until the direction is chosen. The rest of Q8 stands.

**Alternatives rejected.** Sweeping up the slope: the reaction pushes the robot down, and dirt is moved against gravity. Keeping one motor direction: the sign of $F_b$ would then flip each time the robot turns around.

**Why.** Entry 02 shows the effect with a safety factor of 1.5: the friction we need falls from 0.621 to 0.540 with $F_b$ = -0.05 $G$, and to 0.459 with -0.1 $G$. In the wrong direction, +0.1 $G$ raises it to 0.784.

**Consequences.**

- The brush motor reverses when the robot turns around, and must be able to run both ways.
- Dirt gathers at the lower edge, so the coverage plan (a later entry) ends with a pass along the lower frame.
- When the robot drives **up** with the brush in front, the bristles sweep dirt towards its own tracks. That is bad for grip and for scratches. We must solve this, for example by cleaning on the way down, or with a guard or wiper in front of the tracks. It is open.
- When the robot drives **across** the slope, the bristles sweep along the row, so this rule does not apply there.
- The help is not a safety feature. The tracks must hold without it, because the brush can stop or be lifted.

**What will settle it.** The brush force test measures $N_b$ and $F_b$ in both directions. Entry 03 shows that the help is real only if the brush friction coefficient is above 0.414 at our tilt.

**Affects.** Brush drive, track protection, coverage plan, entry 02 and entry 03.

### Q10. How do we keep one brush direction on every lane?

Status: **proposed**, to be confirmed by the brush force test (`docs/test_plan.md`, test 2) and by the coverage and kinematics entry.

**Decision.** The brush is fixed at the **downhill end** of the robot, and always sweeps down the slope where it touches the glass. The robot does not turn around between up and down lanes. It **reverses**. **This replaces the motor-reversal consequence of Q9**, which said that the brush motor reverses when the robot turns around. The rest of Q9 stands.

- **Going up,** the brush trails. It sweeps grit downhill, away from the tracks. This is what limit L8 of entry 03 asks for.
- **Going down,** the brush leads. It pushes grit ahead of the robot, downhill.

**Alternatives rejected.** Turning the robot around at each end: the motor must then reverse, the brush throws grit at the tracks on every uphill lane, and turning tracks on glass skid. A second brush at the uphill end: more mass, power and parts. A wiper in front of the tracks: one more part that slides on the glass with grit under it.

**Why.** One heading and one motor direction give the same sign of $F_b$ on every lane (entry 02), and grit moves away from the tracks both ways.

**Consequences.**

- The brush motor keeps one direction. A brush that stops, or turns the wrong way, is now a pure fault case.
- **Open:** changing lanes needs a sideways move, and turning tracks on glass skid (limit L1). This goes to the coverage and kinematics entry.
- **Open:** at the upper edge, the brush is at the far end of the robot. The strip of glass under the body, about one robot length, is not brushed unless we find a way to reach it. This matters for "full coverage", and goes to the same entry.
- **Open:** if a lane starts with the uphill drive, the tracks roll over dust that is not brushed yet. Starting each lane from the top avoids this. The same entry decides the order.

**What will settle it.** Test 2 shows on which side of the brush the grit lands. The coverage and kinematics entry must solve the three open points.

**Affects.** Brush mounting and motor, mass layout, lane order, entry 02 and entry 03.

### Q11. In which order do we clean the lanes, and where does the robot start?

Status: **proposed**, to be confirmed by the upper edge height (site file row 48) and by the loaded track piece test ([test 3, part D](../docs/test_plan.md#part-d-a-loaded-track-piece)).

**Decision.** For lanes up and down the slope, each lane is brushed **from the top down**. The robot then drives back up in the lane that it has just cleaned, with the brush lifted or stopped, and moves over at the top. It starts at an **upper corner**, with the brush pointing down the slope. If a person cannot reach the upper edge safely in Phase 1, it starts at a lower corner and first climbs one lane. This answers the third open point of Q10.

**Alternatives rejected.** Brushing up and down in turn: it is faster (109 s against 190 s for the example robot), but the tracks roll over dust on 12.7% to 16.3% of the glass, against 8.2%. We come back to it if test 3, part D, shows that rolling over dust does no harm.

**Why.** Going down, the brush leads, so the tracks follow on brushed glass (entry 05, Step 5).

**Consequences.**

- 74% more driving than up and down in turn.
- The brush can be lifted or stopped while driving.
- In Phase 2 the UAV must set the robot down with the right heading, because correcting it on the glass would skid.

**Still open, and not decided here.** Lane direction, the mechanism for the sideways move, and the way to reach the upper edge. Q10 alone covers only 88.5% of the glass, so "full coverage" needs one more part or move. Entry 05 compares the options.

**What will settle it.** The height of the upper edge, and a loaded track piece rolled over dusty glass ([test 3, part D](../docs/test_plan.md#part-d-a-loaded-track-piece)).

**Affects.** Coverage plan, brush lift, placement in both phases, entry 07 and entry 10.
