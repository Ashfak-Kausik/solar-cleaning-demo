# Decision log

We record here every choice that shapes the design. We do not rewrite an old decision. If we change our mind, we add a new dated entry that names the one it replaces.

---

## 2026-12-24

### Q1. Where does our design reasoning live?

Status: **decided**, except the part on the Google Sheet, which Q5 replaced. (Status line added on 2026-12-24, after the status review.)

**Decision.** This notebook is the single source of truth. Every design value used in simulation, CAD or firmware must trace back to an entry here. Measured site and panel facts are entered in our Google Sheet and exported to `data/raw/mist_site_panel.csv`, which the entries read.

**Alternatives rejected.** Keeping the reasoning in slides, chat or separate documents. Keeping it only in code comments.

**Why.** Scattered notes drift apart, and nobody can tell which number is current. One place with check scripts lets us notice when a value and its reasoning no longer agree.

**Affects.** All entries, and everything in `sim/`, `cad/` and `firmware/`.

### Q2. What is the Phase 1 target?

Status: **decided**. (Status line added on 2026-12-24, after the status review.)

**Decision.** One 2 x 2 block of MIST Site A modules: two along the row and two up the slope, 10.33 m² of module area. A person places the robot and takes it away.

**Alternatives rejected.** A single module, which has no gap to cross. A full row or the whole roof, which adds distance and logistics before the basics work. Starting with UAV deployment.

**Why.** The 2 x 2 block is the smallest area that contains every basic difficulty: the gap along the row, the gap between upper and lower modules, all four outer edges, and the full slope length.

**Affects.** Coverage planning, battery and water sizing, the lab test rig, and our definition of "done" in `docs/00_project_brief.md`.

### Q3. Do we design for one panel or for many?

Status: **decided**. (Status line added on 2026-12-24, after the status review.)

**Decision.** We design a parametric, adaptable system. Panel size, gap, tilt, frame height and brush width are inputs to our calculations, not fixed numbers inside them. The MIST panels are the first case, not the only case.

**Alternatives rejected.** A robot shaped only around the ASTRO N5 module. A universal robot meant to fit every site from the start.

**Why.** Several of our own site values are still NULL, so the design must be able to absorb a new number without starting again. It also lets us apply the work to other arrays. Trying to fit every site now would leave us without a clear target to test.

**Affects.** How every entry writes its equations, the CAD parameters, and the configuration of the firmware and simulation.

### Q4. How do we weigh the criteria for reference designs?

Status: **decided**, can be revised. (Status line added on 2026-12-24, after the status review.)

**Decision.** Fit to our case 0.30, evidence 0.25, buildability 0.20, scratch and fall safety 0.15, open material 0.10. **We can revise these weights** with a new dated entry.

**Alternatives rejected.** Equal weights, which would let open code count as much as working on our slope. Ranking by impression, without scores.

**Why.** An example that cannot work at 22.5 deg helps us little, so fit comes first. Evidence is next because much of the catalogue is marketing. Safety has a lower weight here only because few sources publish data on it. In the design itself, no scratches and no falls are requirements, not something we trade against other points.

**Affects.** Entry 00, `data/processed/reference_scores.csv` and the shortlists. In entry 00, moving 0.05 of weight between any two criteria never lets an outside example overtake a shortlisted one. In the servicing interface, two examples draw level in 2 of the 20 cases.

### Q5. Where are the master copies of our data?

Status: **decided**. (Status line added on 2026-12-24, after the status review.)

**Decision.** `data/raw/mist_site_panel.csv` and `data/raw/catalogue.csv` in this repo are now the master copies. We edit them here, not in the Google Sheet. **This replaces the part of Q1** that said we enter facts in the Google Sheet and export them. The rest of Q1 stands.

**Alternatives rejected.** Keeping the Google Sheet as the master and exporting after each change. Keeping both and merging by hand.

**Why.** Two copies drift apart. In the repo, every change to a value has a date and a reason, and the check scripts run on the same file that we edit.

**Affects.** Every entry, both files, and `docs/00_project_brief.md`. With this decision we applied the corrections found in entry 00 to `catalogue.csv`:

- #2 IFBOT M20: rated 0 to 15 deg, wet cleaning only. The size was also filled in from the same page.
- #13 MULTIFIT: the 15 deg limit and the 60 mm gap belong to MR-T1, not MR-XY.
- #16: the paper gives 0.85 as the dry hexagon friction in its results but as the wet value in its conclusion. We use 0.76 for wet.

### Q6. Which coordinate frames do we use?

Status: **decided**. (Status line added on 2026-12-24, after the status review.)

**Decision.** The panel frame has its origin at the lower-left corner of the 2 x 2 block, x along the row to the right, y up the slope, and z out of the glass. The world frame shares the origin and the x axis, and has z straight up. The tilt is a positive rotation about x. Entry 01 gives the full definition.

**Alternatives rejected.** z pointing into the glass, which gives the robot a negative height. An origin at the centre of the block, which makes lane and edge positions harder to read. y pointing down the slope.

**Why.** Positions on the block are never negative, gravity has clear signs, and a person standing below the table sees the axes as drawn.

**Affects.** Every later entry, simulation, CAD and firmware.

### Q7. What range of panels must the robot handle? (OPEN)

Status: **open**. (Status line added on 2026-12-24, after the status review.)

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

**Note added 2026-12-24 (status review, no. 14).** A tilt of 30 deg needs a friction coefficient of **0.866** with our safety factor. The best wet value we have is 0.76, so wet cleaning at 30 deg would need downforce. **Open option, not decided:** an upper tilt of 25 deg for wet cleaning without downforce. It needs 0.699 at steady speed, and at 0.76 it still leaves 0.36 m/s² for braking (entry 02). At 26.9 deg nothing would be left for braking. The slide test on our own glass decides.

**Note added 2026-12-24 (tilt).** The tilt part of this question is **closed by Q19**: 0 to 30 deg, decided. The option of 25 deg as an upper tilt for wet cleaning is dropped; above the tilt where friction runs out, Q20 proposes downforce instead. All other ranges stay open.

**What will settle it.** The next roof visit (`docs/measurement_plan.md`), datasheets of other common modules, and the friction limits from entry 02. We then add a new dated decision that replaces this one.

**Affects.** Track length, ground clearance, brush width and the holding force on the slope.

### Q8. How do we count stability, and how do we answer slip?

Status: **decided**, except the brush-sign part, which Q9 replaced. (Status line added on 2026-12-24, after the status review.)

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

**Notes added 2026-12-24 (status review, nos. 10, 15 and 16).**

- This decision applies to lanes **up and down the slope**. The lane direction itself is still open (entry 05).
- The rejected line "keeping one motor direction" holds only for a robot that turns around. Q10 lets the robot reverse instead, so one motor direction is now what we propose.
- The pass along the lower frame is now worked out in entry 05: 1.7 m and 9 s.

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

**Notes added 2026-12-24 (status review, nos. 5, 10, 15 and 16).**

- This decision applies to lanes **up and down the slope**. The lane direction itself is still open (entry 05).
- It adopts "one motor direction", which Q9 had rejected for a robot that turns around.
- The coverage and kinematics entry is entry 05. It compares the ways to change lanes and to reach the upper edge, and leaves both open for entry 06. Q11 answers the point on lane order.
- Q13 narrows the rejected "second brush at the uphill end".

**What will settle it.** Test 2 shows on which side of the brush the grit lands. The coverage and kinematics entry must solve the three open points.

**Affects.** Brush mounting and motor, mass layout, lane order, entry 02 and entry 03.

**Note added 2026-12-25 (design review).** The robot still reverses and never turns around. But "the brush is fixed at the downhill end" no longer describes the whole robot: Q23 adds a second brush unit at the uphill end. **Exception (Q29, proposed):** a back brush unit at the uphill end is allowed if it stays lifted, and works only on the top strip and on wet droppings.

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

**Notes added 2026-12-24 (status review, nos. 1, 8, 9 and 10).**

- This decision applies to lanes **up and down the slope**. The lane direction itself is still open (entry 05).
- Q12 replaces "lifted or stopped": the brush is lifted.
- After the last lane comes the pass along the **lower edge** that Q9 asks for (1.7 m, 9 s). If droppings were wetted, the robot first returns to them, brushes them briefly, and then does the lower-edge pass.
- The numbers above were worked out without the lower-edge pass and with tracks 50 mm wide. With the pass, and with tracks that fit the robot mass (Q15), entry 05 now gives: 118 s against 198 s, 68% more driving, and 8.1% to 8.9% of the glass rolled on before it is brushed, against 10.7% to 27.0%. Coverage over glass area stays at 88.5%.

**What will settle it.** The height of the upper edge, and a loaded track piece rolled over dusty glass ([test 3, part D](../docs/test_plan.md#part-d-a-loaded-track-piece)).

**Affects.** Coverage plan, brush lift, placement in both phases, entry 07 and entry 10.

### Q12. Where is the brush when it is not cleaning?

Status: **proposed**, to be confirmed on the first test rig.

**Decision.** Whenever the robot is not cleaning, the brush is **lifted off the glass**: while it climbs, changes lanes, waits for a dropping to soak, or stops because of a fault. A stopped brush that touches the glass is a **fault case only**. **This replaces "lifted or stopped" in Q11**, in its decision and in its consequences. The rest of Q11 stands.

**Alternatives rejected.** Stopping the brush but leaving it down: it is dragged up the slope, pushes the robot down (entry 02), takes load off the tracks, and slides grit over the glass (entry 03). Letting it turn all the time: every extra pass wears the coating.

**Why.** Entries 02 and 03 already treat a stopped brush on the glass as a fault. Our friction target of 0.621 counts no brush force, so it is true only with the brush lifted.

**Consequences.**

- The robot needs a brush lift, with its own drive and a sensor that shows whether the brush is up.
- The lift must also work when power fails, for example with a spring that raises the brush. How is open (entry 06).
- The pass along the lower edge is cleaning, so the brush is down and turning there.
- Limit L1 of entry 03 now covers the brush too: a stopped brush that is dragged counts as sliding.

**What will settle it.** A lift on the test rig, checked for clearance with a feeler gauge, also with the power cut.

**Affects.** Brush mounting, mass, energy budget, entries 02, 03, 05 and 06.

**Note added 2026-12-25 (design review).** This rule stands for both brush units of Q23. **The 3D model has a lift:** servos on the arms raise each brush by about 28 mm. (*Corrected later the same day:* we first wrote that a lift was missing.) That clears the 15 mm of lip and mismatch in our range. Still open: a sensor that shows whether the brush is up, and whether a servo holds the brush up when the power fails (test 10).

### Q13. Is every second brush at the uphill end ruled out?

Status: **proposed**. Entry 06 chooses how we reach the upper edge.

**Decision.** What we reject is a **full-length second brush** at the uphill end that works as a main brush on every lane. A **short, liftable top-edge brush**, used only on the last strip at the upper edge, stays an option. **This replaces the rejected line "a second brush at the uphill end" in Q10.** The rest of Q10 stands.

**Alternatives rejected.** Rejecting every second brush: that would remove one of the few ways to reach the upper edge before we have compared them. Allowing the full-length one: it sweeps grit towards the tracks on every lane (limit L8) and adds the most mass.

**Why.** With one brush at the downhill end, the robot covers 88.5% of the glass (entry 05). Something must reach the last strip.

**Consequences.**

- A top-edge brush also sweeps downhill, so it throws grit towards the tracks while it works. It must be tested for L8.
- A brush of 430 mm that only follows the lanes reaches 99.2%, because it misses both upper corners. Full coverage needs it to reach 85 mm further out at each side, for example by moving sideways along the top edge. Entry 06 must show how.

**Note added 2026-12-24.** Q21 (proposed) extends this decision for concept B: its top-edge brush is as long as the main brush, but still runs only on the last strip.

**What will settle it.** Entry 06, together with the sideways move, and the grit check in test 2.

**Affects.** Entries 05 and 06, test 2.

**Note added 2026-12-25 (design review). Exception (Q29, proposed):** Q23 puts a full-length brush unit at the uphill end. We allow it, because it is not a main brush: it stays lifted, and works only on the top strip and on wet droppings. The rule against a second main brush on every lane stays.

### Q14. May the tracks ever turn on the glass?

Status: **proposed**.

**Decision.** No. The tracks **never turn on the glass**, at any friction, dry or wet, clean or dusty. **This replaces the part of limit L1 in entry 03** that allowed turning on the spot on clean or wet glass.

**Alternatives rejected.** Turning only on clean or wet glass: entry 05 shows that every turn of a two-track robot slides, whatever the friction. Wide curves: only the total angle counts, not the radius.

**Why.** With example tracks of 400 mm, a turn of 90 deg slides them sideways by 157 mm on average. On the glass that they touch, this wears like 15 to 35 gentle brush passes, and like 37 to 82 at the worst spot (entry 05).

**Consequences.**

- Lane changes need a mechanism that rolls sideways, or that lifts the robot. The choice is open (entry 06).
- The person or the UAV must set the robot down with the right heading.
- Even if test 3, part D, shows no marks from dragging, this rule stays. Changing it needs a new dated decision.

**What will settle it.** Test 3, part D, shows how much harm an accidental skid does. The rule itself follows from the geometry.

**Affects.** Entries 03, 05 and 06, test 3.

**Note added 2026-12-25 (design review).** This rule stays, and Q24 (decided) builds on it.

### Q15. How large are the tracks, and which friction value may we use?

Status: **proposed**.

**Decision.** Track area **follows the robot mass**: it must be large enough that the highest track pressure stays at or below 3600 Pa (limit L4). For our example masses of 6.2, 12.7 and 20 kg this gives **253, 518 and 816 cm²**. We use a friction value only at pressures **at or below the pressure at which it was measured**. **This replaces the fixed example tracks of 400 cm²** in entries 03 and 05.

**Alternatives rejected.** One track size for every mass: at 20 kg it gave 7347 Pa, twice our own limit. Using a friction value at any pressure: paper #16 shows that wet friction falls as pressure rises.

**Why.** Below its measured pressure a friction value is on the safe side, above it is not. The value 0.76 was measured at 4316 Pa, so it may be used for tracks that meet L4.

**Consequences.**

- Our examples keep the track length of 400 mm and change the width: 32, 65 and 102 mm. This is an example, not a choice.
- Longer, narrower tracks also lower the pressure, but they slide more per turn and leave a wider unbrushed strip at the upper edge (entry 05).
- The mass must include the water on board (entry 04).
- For 0.5275 (#15) the paper gives no pressure. We use it only as a warning, never to pass a design.

**Note added 2026-12-25 (entry 07).** Tracks sized for 3600 Pa on flat glass reach 4800 to 7200 Pa while they cross a gap, and about 10,000 Pa under the crossed tracks of a light concept A. So the area must be sized for the crossing: 76 to 100 percent more for the main tracks. Smaller tracks are possible only if test 3 part D shows that short peaks are harmless.

**What will settle it.** The slide test at 1800, 3600 and 7200 Pa gives our own values.

**Affects.** Entries 02, 03, 05 and 08, tests 1 and 3.

**Note added 2026-12-24.** These areas are for 22.5 deg. The robot must work up to 30 deg (Q19), and there the tracks need 293 to 1038 cm² with downforce (entry 02, Step 3). Entry 08 sizes them.

**Note added 2026-12-25 (3D model of the prototype, Q23). OPEN PROBLEM: the tracks of the model are too small.** The model has 2 x 60 x 300 mm of main track (360 cm²) and 2 x 70 x 220 mm of crossed track (308 cm²), 590 mm apart, at 15.27 kg. Its centre of mass is about 72 mm above the glass (estimate, +/- 10 mm). All are from the 3D model. On level glass the mean pressure is already 4161 and 4864 Pa, above our 3600 Pa. With the method of entry 03 at 25 deg, the highest pressure under the main tracks is 6304 Pa, and they need **630 cm²** instead of 360. The lower crossed track carries 4910 Pa, and both need about 420 cm² instead of 308.

*Corrected later the same day:* the first version of this note assumed a centre of mass at 100 mm and crossed tracks 300 mm apart. It gave 729 and 494 cm².

- A lighter robot does not solve it: 15.0 kg still needs 619 cm². An area of 360 cm² carries about 8.7 kg.
- The best wet friction of paper #16 (0.76) was measured at 4316 Pa. By our own rule above we may not use it for these tracks.
- With +/- 10 mm for the centre of mass, the main tracks need 595 to 666 cm².

**Note added 2026-12-27.** Q30 replaces this model and the proposal below. The numbers of this note stay as history.

**Proposed for the next model:** main tracks of **2 x 65 x 450 mm = 585 cm²**. The highest pressure at 25 deg is then 3360 Pa, and they carry up to about 16.4 kg. They conflict with the present position of the crossed tracks, so **the layout must change**. The crossed tracks still need more area. Entry 08 decides.

### Q16. How hard may the robot speed up and brake?

Status: **proposed**.

**Decision.** The controller limits speeding up while driving up, and braking while driving down, to $a_{max} = g (\mu_s \cos\theta / n - \sin\theta)$, with the static friction coefficient that we **measure**. The stopping distance at an edge follows from it. **This replaces the fixed example of 0.5 m/s²** in entries 02 and 05, and adds a number to the "control of starts and stops" in Q8.

**Alternatives rejected.** A fixed value: it could ask for more grip than the rubber has. Raising the pass value of test 1 to cover braking: the right value depends on how hard we need to brake, which we can choose by driving more slowly.

**Why.** At 22.5 deg and $n$ = 1.5 the limit is 0.84 m/s² for a friction coefficient of 0.76, 0.48 for 0.70 and 0.17 for 0.65. At 0.621 it is zero.

**Consequences.**

- A rubber that only just passes test 1 can hold the robot, but it cannot brake or start uphill inside the safety factor. We either take a better rubber, or accept a smaller safety factor for short stops in a new decision. **This is open.**
- Speed near an edge depends on the measured friction (entry 05, Step 6).

**Note added 2026-12-24.** Q18 answers part of the open point above: test 1 now has a preferred value of 0.70 beside the minimum of 0.621.

**What will settle it.** Test 1, then a braking test on the rig.

**Affects.** Entries 02, 05, 08 and 10, test 1, firmware.

### Q17. How do we count coverage and passes?

Status: **proposed**.

**Decision.** *Coverage* is counted over the **glass area** that we can see between the frames, not over the module area. The frame face width $b_f$ is a parameter, still NULL (site file row 19). *Passes* are counted **with overlap**: a strip where two lanes overlap gets two passes per cleaning, so tests that stand for 25 years run to about **4600 passes**. **This replaces the end count of 2300 passes** in entry 03 and test 3, and answers the question that entry 01 left open.

**Alternatives rejected.** Module area: the robot would get credit for brushing aluminium. One pass per cleaning: it is true only outside the overlap strips, which cover 29% of the block width in our example.

**Why.** Cleaning every 4 days gives about 2280 cleanings in 25 years, and twice that number of passes in an overlap strip.

**Consequences.**

- The module area of 10.33 m² stays correct for the size of our target (Q2), and is slightly too high for the water budget (entry 04).
- Less overlap, or fewer and wider lanes, also means less wear.

**What will settle it.** The frame face width from the roof visit.

**Affects.** Entries 01, 03, 04 and 05, test 3.

### Q18. When does a track rubber pass test 1, and how fast may the robot drive downhill?

Status: **proposed**.

**Decision.** Test 1 gets two values. Both are judged by the lowest reading, on the worst surface, at 3600 Pa:

- **Minimum: 0.621.** The rubber can hold the robot still, with the brush lifted and our safety factor of 1.5.
- **Preferred: 0.70.** This leaves about 0.48 m/s² for braking.

The measured friction also sets a **highest speed downhill**, $v_{max} = a_{max} (\sqrt{t_r^2 + 2 d_a / a_{max}} - t_r)$, where $d_a$ is the stopping distance that we allow at the lower edge and $t_r$ the reaction time (entry 05, Step 6). **This replaces the single pass value of 0.621** in test 1 and entry 02, and answers part of the open point in Q16.

**Alternatives rejected.** Only 0.621: a rubber that just passes cannot brake inside the safety factor. Making 0.70 the minimum: it would throw out rubbers that still work at a lower speed. Q16 already rejected a higher pass value for that reason, and we keep the minimum. One fixed speed limit: it would be too fast for a weak rubber and needlessly slow for a good one.

**Why.** With a reaction time of 0.1 s (assumed) and 50 mm for stopping, the highest speed is 0.11 m/s at a friction of 0.65, 0.17 at 0.70 and 0.21 at 0.76. With 100 mm it is 0.16, 0.26 and 0.33. At 0.621 it is zero.

**Consequences.**

- At the preferred value, our example speed of 0.2 m/s needs 62 mm to stop. The robot must slow down near the lower edge, or its sensor must look at least that far past the middle of the brush.
- The best wet value that we have read is 0.76 (paper #16), on other glass. So 0.70 looks reachable, but it is not certain.
- A rubber between the two values stays possible at a lower speed. Whether a smaller safety factor is allowed for short stops is **still open**.

**What will settle it.** Test 1 for the friction, a braking test on the rig for $t_r$, and entry 10 for $d_a$.

**Affects.** Entries 02, 05, 08 and 10, test 1, firmware.

**Note added 2026-12-24.** The values 0.621 and 0.70, and the speeds, are for the 22.5 deg of MIST. Q19 sets the range to 30 deg, where friction alone would need 0.866. Test 1 therefore also gives each rubber its own tilt limit, and Q20 covers steeper panels.

**Note added 2026-12-25 (rating of 25 deg, Q26). Conflict, not solved:** the values 0.621 and 0.70 are for 22.5 deg. At 25 deg, 0.70 is only the **minimum** to hold with $n$ = 1.5 and leaves nothing for braking. Keeping 0.48 m/s² there needs 0.78, more than our best wet value of 0.76. At 0.76 about 0.36 m/s² is left. We must set new pass values for 25 deg.

### Q19. Which panel tilts must the robot handle?

Status: **decided** (2026-12-24).

**Decision.** We design, test and evaluate the robot for panel tilts **from 0 to 30 deg**. **This replaces the tilt part of Q7.** The other ranges in Q7 (module size, gaps, lip and height mismatch) stay open.

**Alternatives rejected.** Only the tilt of MIST: the robot must be adaptable (Q3). Up to 25 deg: it avoids downforce with a good rubber, but leaves out rooftops at 30 deg. Up to about 40 deg: such tilts are a winter setting of adjustable mounts, and friction alone would need 1.26. This is out of scope.

**Why.** We expect fixed rooftop panels to stand near the best year-round tilt (our assumption). For Dhaka, the checked sources put it **between 20.8 and 30 deg** [T2, T3, #29]. MIST has 22.5 deg (stated by the site technician, to be measured). Seasonal best tilts apply only to mounts that can be adjusted: **about 10 deg in summer and about 40 deg in winter** [T1, abstract only]. Our sources:

| Source | Place | Best tilt | What we read |
|---|---|---|---|
| [T1] | Dhaka | 10 deg for March to September, 40 deg for October to February | abstract |
| [T2] | Dhaka | 20.83 deg, fixed all year | abstract and results on the publisher's page |
| [T3] | Dhaka | 30 deg (25 to 30 deg for eight places in Bangladesh) | abstract |
| [T4] | Sarishabari solar plant, north of Dhaka | 24 deg, recommended as a fixed tilt | abstract and tilt sections |
| #29 in our catalogue | Dhaka (MIST thesis) | 30 deg | abstract |

The value of 24 deg belongs to the Sarishabari study [T4], not to Dhaka. All year-round values fit into 0 to 30 deg. **Two Dhaka sources, [T3] and #29, put the best tilt at 30 deg, the top of our range,** so there is no spare room there. We list **35 deg as a possible later stretch goal, not decided**. Friction alone would need 1.05 there, against 0.866 at 30 deg.

We also tried PVGIS, the solar calculator of the European Commission, on 2026-12-24. It was out of service until 4 January, so we check again after that date.

**Consequences.**

- At 30 deg the tracks need a friction coefficient of 0.577 to hold and 0.866 with our safety factor. Our best published wet value is 0.76, so friction alone is not enough at the top of the range (Q20).
- Track area, centre of mass height and motors must be sized for 30 deg, not for 22.5 (entry 08).
- Test 1 gets holding runs at 30 deg.
- The numbers of entries 03 and 05 stay valid for MIST. They are one case, not the limit.

**What would reopen it.** A target roof above 30 deg, adjustable mounts, or a PVGIS result above 30 deg.

**Note added 2026-12-24 (basis).** The first version of this decision gave 24 deg for the whole year, and 9 and 39 deg for the seasons, as values stated by our team without a source. The checked sources above replace them. It also named 39 deg as a possible extension; 35 deg as a stretch goal, not decided, replaces that. The decided range of 0 to 30 deg does not change.

**Affects.** Entries 01, 02, 08, 09 and 10, test 1, simulation.

**Sources.**

- [T1] Determining seasonal optimum tilt angles, solar radiations on variously oriented, single and double axis tracking surfaces at Dhaka. Renewable Energy 35(6), 1292 to 1297, 2010. https://doi.org/10.1016/j.renene.2009.11.041
- [T2] Estimation of Solar Radiation on Horizontal and Tilted Surface over Bangladesh. Computational Water, Energy, and Environmental Engineering 5(2), 54 to 69, 2016. https://doi.org/10.4236/cweee.2016.52006
- [T3] Determining the optimum tilt angle and orientation for photovoltaic (PV) systems in Bangladesh. ICEEE 2017. https://doi.org/10.1109/ceee.2017.8412910
- [T4] Enhancing Solar PV System Performance in Bangladesh: A Comprehensive Analysis of the Sarishabari Solar Plant and Strategic Recommendations. International Journal of Energy Production and Management 10(1), 1 to 11, 2025. https://doi.org/10.18280/ijepm.100101

**Note added 2026-12-25.** The range of 0 to 30 deg stays as our full target. The first prototype is rated for 25 deg only (Q26).

### Q20. How does the robot hold on where friction alone is not enough?

Status: **proposed**, deferred for the first prototype on 2026-12-25 (Q26), not closed.

**Decision.** Downforce (a push onto the glass, from a fan or suction) becomes a **required module above the tilt where friction alone runs out**. That tilt follows from the lowest friction of test 1: $\tan\theta = \mu_s / n$, with $n$ = 1.5.

- The robot measures the tilt with an *IMU* (inertial measurement unit, a sensor that shows the direction of gravity). It switches the downforce on by itself, before it starts to drive.
- From the same tilt, the controller sets the highest speed, the braking limit (Q16 and Q18) and the amount of downforce.
- On flatter panels the module stays off, or is left out to save weight.

**This answers the point left open in Q7 and Q8** (better friction, downforce or a smaller safety factor for 30 deg).

**Alternatives rejected.** More weight: it does not add grip (Q8). A smaller safety factor on steep panels: the margin would shrink where a fall is most likely. Friction alone: it would need 0.866 at 30 deg, above every wet value that we have read.

**Why.** Without downforce, a friction of 0.65 works up to 23.4 deg, 0.70 up to 25.0 and 0.76 up to 26.9. At 30 deg the three friction values need 0.288, 0.205 and 0.121 of the robot weight as downforce. For 20 kg that is 56.5, 40.3 and 23.7 N (entry 02, Step 3).

**Consequences.**

- These are the least values, at steady speed. Keeping 0.48 m/s² for braking takes more: 78.6, 60.9 and 42.7 N for 20 kg. It also lowers the tilts at which the module must switch on to 20.9, 22.5 and 24.4 deg. **So MIST itself, at 22.5 deg, may need the module** if our rubber stays below 0.70.
- If the module fails at 30 deg, the robot still holds, but with a safety factor of only 1.13 to 1.32. It must then stop gently, lift the brush and report.
- The module adds mass, energy use and noise, and presses the tracks harder onto the glass. Air flow may also move dust.

**Note added 2026-12-24.** Entry 06 proposes fans (Q21). Suction stays a fallback, because a wall robot in one study fell off when it crossed an open gap of 3 mm.

**Note added 2026-12-25 (reality check).** With small fans, the steady downforce at 30 deg costs about **0.3 to 4.9 kW** (entry 06, Step 4). That is far beyond what a battery robot can feed for a long run: one hour would take 0.25 to 4.9 kWh. So downforce as it stands is a **top risk** (status review, section 8), and not a solved part. Three consequences:

- Q22 (proposed) reduces the need: above the wet limit the robot cleans dry.
- The source of downforce is open again. Entry 06 compares small fans, larger open propellers (about 0.07 to 3.6 kW) and suction with several chambers (power NULL for a gap like ours). We do not choose yet.
- A step up the slope needs more downforce than flat glass: 0.331 instead of 0.121 of the weight at friction 0.76 (entry 07, Step 3).

**What will settle it.** Test 1 for the friction. Entry 06 for fan or suction, entry 08 for its size, entry 09 for its energy use, and entry 10 for the switching tilt with the error of the IMU.

**Affects.** Entries 02, 06, 08, 09 and 10, firmware.

**Note added 2026-12-25.** **Deferred, not closed** (Q26). The first prototype has no downforce and is rated for 25 deg. The question returns when we go to 30 deg.

### Q21. Which robot concepts do we carry on?

Status: **proposed**, superseded on 2026-12-25 by Q23.

**Decision.** We carry two concepts through entries 07 to 10 (entry 06):

- **B first:** a module-width robot. Brush of about 1185 mm, one lane per module column, a second set of tracks at right angles that is lowered for sideways moves, and a liftable top-edge brush for the last strip.
- **A second:** a narrow robot. Brush of about 600 mm, the same kind of crossed tracks, and two side brushes for the last strip. It must stay below about 15 kg.

Downforce comes from **fans**, not suction. **This extends Q13 for B:** its top-edge brush is as long as the main brush. It stays allowed because it is lifted and runs only on the last strip, not on every lane.

**Alternatives rejected.** C, a narrow robot with a lifting turntable: at our example gauge the plate does not fit between the tracks at 3600 Pa, it needs 13 changes of mechanism against 2 for B, and its middle lane puts the plate on the row gap. Mecanum wheels (#18): too little contact area for limit L4. Suction for downforce: a wall robot fell off at an open gap of 3 mm, and ours is 50.8 mm. Only one concept: nothing is tested yet, and A and B fail for different reasons.

**Why.** All three reach 100% of the glass in the simulation without turning on it. B needs 72 s of driving, A 198 s and C 223 s. B is the only one whose sideways mechanism fits at every mass in its range. A fits every module size without changes, and allows 2.4 deg of heading difference between lanes, where B allows only 0.7 deg.

**Consequences.**

- Entries 07 to 10 treat brush length and track gauge as parameters, so that they serve both concepts.
- B must have a brush and frame that we can exchange, because wider modules or a wider row gap need a longer brush.
- The masses are estimates. Nothing here fixes a design.

**What could overturn it.**

- Test 2: grit from the top-edge brush (B) or the side brushes (A) reaches the tracks.
- Test 3, part D: the crossed tracks slide or mark the glass when they touch down.
- Test 1: friction below 0.65, which raises downforce and energy.
- The roof visit: a row gap wider than 52 mm.
- The first prototype: B cannot keep its heading within 0.7 deg between lanes, or A weighs more than about 15 kg.

- Downforce power: at 30 deg small fans draw about 0.3 to 4.9 kW (entry 06). If neither Q22 nor another source brings this down to what a battery can give (entry 09), both concepts lose the steep end of our range.
- Heading: whether B can sense and hold 0.7 deg goes to **entry 10**.

**Note added 2026-12-25 (confirmed as proposed).** We keep this decision as proposed: B first, A second. Three things changed:

- **Fans are now only our working assumption** for the downforce, not a choice. Entry 06 compares them with larger propellers and with suction that has several chambers.
- **Entry 07 widens the lead of B.** B can cross the 50.8 mm row gap at 3600 Pa with wider tracks. A with its example gauge cannot, at any mass in its range. If short peaks of 7200 Pa turn out to be harmless (test 3 part D, test 5), A works up to about 11 kg, not 15. With the widest gauge it is about 17 kg.
- On modules 1000 mm wide, B needs another gauge too, not only another brush.

**Affects.** Entries 07 to 10, Q13, Q20, tests 2 and 3, CAD.

**Note added 2026-12-25 (design review).** Concepts A and B of this decision are **no longer our main concepts**. Q23 replaces them with a small tracked prototype that has two brush units. We keep this decision, its analysis and its numbers as history. The crossed tracks stay (Q24).

## 2026-12-25

### Q22. How do we clean panels that are too steep for wet friction?

Status: **proposed**.

**Decision.** On panels steeper than the **wet-friction limit** of our rubber, the robot cleans **dry**, and wets **only the droppings** (spot wetting, entry 04, Step 3). Downforce is then needed only above the **dry limit**, or as a fallback. Both limits come from test 1: $\tan\theta = \mu_s / n$ with $n$ = 1.5.

| Tilt | How we clean | Downforce |
|---|---|---|
| up to the wet limit | dry or wet, still open (tests 1, 3 and 4) | none |
| between the wet and the dry limit | dry, water only on droppings | fallback |
| above the dry limit, up to 30 deg | dry, water only on droppings | needed (Q20) |

**This narrows Q20:** its switching tilt becomes the dry limit when the robot cleans dry. **It does not replace Q20.**

**Alternatives rejected.** Wet cleaning with downforce up to 30 deg: small fans would draw about 0.3 to 4.9 kW. Dry cleaning everywhere: droppings need water, and wet cleaning may be gentler on the coating where grip allows it. A lower top tilt than 30 deg: Q19 has decided the range.

**Why.** Paper #16 measured the same rubbers wet and dry. With $n$ = 1.5 they work without downforce up to these tilts (entry 02, Step 3):

| Rubber | Wet | Dry |
|---|---|---|
| A20, flat | 0.62: 22.5 deg | 0.72: 25.6 deg |
| zigzag | 0.73: 26.0 deg | 0.81: 28.4 deg |
| hexagon | 0.76: 26.9 deg | 0.85: 29.5 deg |

**Consequences.**

- **Dry is not the same as dusty.** The paper's values are for dry glass, and we have none for dusty glass. If dusty glass grips less than wet glass, this decision falls. The lowest of dry and dusty in test 1 counts as the dry limit.
- **More wear.** Dry dust did the fastest damage in the brush study (entry 03). So Q22 moves risk from grip to the coating, and test 3 must pass dry.
- **Water runs down the slope** from a wetted dropping. The tracks must not stand on that streak. The robot wets a dropping only when its tracks are clear of the path below, and waits until it is dry or has been brushed off.
- **No cleaning on dew or after rain** above the wet limit. The robot must be able to tell that the glass is wet, or we clean only at dry times of day.
- The top of the range still needs a little downforce or a smaller safety factor: 30 deg asks for 0.866, more than the 0.85 of the best dry value. Steps at the frames need much more (entry 07).
- MIST, at 22.5 deg, lies below the wet limit of the zigzag and hexagon treads, and right at that of the flat A20 (0.62 against the 0.621 we need). Wet cleaning stays possible there.

**What will settle it.** Test 1 (dry, dusty and wet), test 3 (dry wear) and test 4 (does a dry pass remove our dust, and can we wet only the spot?).

**Affects.** Entries 02, 04, 06, 08, 09 and 10, Q20, tests 1, 3 and 4, firmware.

**Note added 2026-12-25 (design review). We clean dry at every tilt in our range (0 to 30 deg), and use water only on droppings.** This replaces the first row of the table above, which left dry or wet open below the wet limit. Q27 says the same. Dry cleaning still has to pass tests 1, 3 and 4. For water on the tracks:

- Each sprinkler bar gets its own valve (Q27, proposed), so the back bar no longer sprays every time.
- The back bar still sits uphill of the tracks, and its water runs down to them. We suggest that the front brush does every dropping that it can reach, and the back brush only those in the top strip. After that the tracks wait, or drive slowly.

### Q23. What is our main robot concept?

Status: **decided** (design review, 2026-12-25). Q30 replaced the sizes on 2026-12-27. The concept stays.

**Decision.** We build a **small tracked prototype in the style of the Teinnova SR1** (#6). **This replaces concepts A and B of Q21 as our main concepts.**

- A compact tracked car in the middle, about 680 x 330 mm (from the 3D model).
- One roller brush unit at the **front (downhill)** and one at the **back (uphill)**, on arms.
- Each unit has a *hood* (a cover over the roller), with the sprinkler bar inside it, above the roller.
- No fans and no suction cups in this version.

**Alternatives rejected.**

- **A suction-cup walker in the style of the IFBOT X3** (#1). It moves in steps, not smoothly. In our estimate one cup alone could peel off at 30 deg. Suction may return later, only as extra hold.
- **Old concept B** (one brush of about 1185 mm on a wide body) and **old concept A** (narrow, brush of about 600 mm). We keep both in entry 06 as history.

**Why.** Tracks move smoothly, spread the load and hold by friction. The SR1 shows, by its maker's data, that a tracked robot with two brush units works up to 25 deg. That is a vendor claim, not an independent test.

**Consequences.**

- The coverage, time and gap results of the old concepts do not carry over (revision notes in entries 05 to 07).
- Friction is the main hold again (entry 02).
- The back brush unit needs an exception to Q10 and Q13 (Q29, proposed).
- The robot is **1150 mm** long over both brush units. The roller centres sit 480 mm in front of and behind the middle (from the 3D model).

**What would reopen it.** Friction below the need at 25 deg (test 1), or tracks that cannot meet limit L4 (Q15).

**Affects.** All entries from 02 on, CAD, tests 1 to 10, project brief.

### Q24. How does the robot change lanes, and who moves it?

Status: **decided** (design review, 2026-12-25).

**Decision.** The robot changes lanes **by itself**, on *crossed tracks*: a second set at right angles that lowers and carries it sideways. It **never turns on the glass** (Q14 stays). The UAV never moves the robot between lanes, and does not carry it back for each refill.

**Alternatives rejected.** Turning on the glass: every turn slides (Q14). The UAV as a lane changer: every lane would need a pick-up and a placement, and each one is a risk for the glass and the robot.

**Consequences.**

- The robot needs at least three lanes on the block with the roller of 1090 mm, so at least two sideways moves. A roller of 1185 mm needs two lanes and one move (Q28, proposed; entry 05, revision note).
- The crossed tracks of the 3D model are too small (Q15). The sideways move also needs a frame lip under about 6 mm (estimate).
- What the UAV still does: it places the robot, and picks it up at the end or after a fault (Phase 2). Refills are open in Q27.

**What will settle the details.** Test 9 in the test plan, and entry 08.

**Affects.** Entries 05, 07 and 08, project brief, test 9.

### Q25. How heavy may the robot be?

Status: **decided** (design review, 2026-12-25). **Target NOT met.** (Q30 replaced this model on 2026-12-27: 12.85 kg before wiring, hose and water. The target of 15 kg stays.)

**Decision.** The mass target is **up to 15 kg**. The 3D model is **15.27 kg before wiring, fittings and screws** (from the 3D model), so it is already 0.27 kg above the target.

**Consequences.**

- We must save mass before we add the missing parts: wiring, fittings, screws, a brake, and stronger fixings (status review of 2026-12-25). *Update 2026-12-27: the new model has a holding brake in each track motor (Q30, point 9).*
- **Open problem:** meeting 15 kg does not fix the track pressure. At 25 deg, 15.0 kg needs 619 cm² of main track and the model has 360 (Q15). Larger tracks add mass.
- Water in the hose and the pull of the hose come on top (Q27).

**Alternatives rejected.** No alternative was recorded in the design review.

**What will settle it.** A mass list in entry 09, then a scale.

**Affects.** Entries 08 and 09, CAD, Phase 2 payload.

### Q26. For which tilt do we rate the first prototype?

Status: **decided** (design review, 2026-12-25).

**Decision.** The prototype is rated for **25 deg**. 30 deg is a later goal. Q19 (0 to 30 deg) stays as our full target range. Q20 (downforce) is **deferred, not closed**.

**Alternatives rejected.** Rating it for 30 deg now: friction would have to reach 0.866, or we would need downforce, which costs too much power with fans (entry 06). Rating it only for the 22.5 deg of MIST: the real tilt is not measured yet, and 25 deg leaves a small margin.

**Why.** At 25 deg we need a friction of **0.466 to hold and 0.70 with $n$ = 1.5** (entry 02). The best published wet value is 0.76.

**Consequences.**

- **0.70 is the minimum, and 0.78 keeps our braking room** of 0.48 m/s². Our best wet value is 0.76. So **until test 1 is done, runs on wet glass need a lower speed or a lower tilt.** With a friction of 0.76 that means at most about 0.16 m/s at 25 deg (50 mm to stop), or a tilt up to 24.4 deg. If the rubber reaches only 0.70 wet, nothing is left for braking at 25 deg, and the tilt must stay at or below 22.5 deg.
- Climbing a frame lip needs more than 0.76 (entry 07, revision note).
- The notes in Q7 had dropped 25 deg as an upper tilt for wet cleaning. It returns here as the **rating of the first prototype**, not as the limit of our range.

**What will settle it.** Test 1 with 25 deg, and test 10.

**Affects.** Entries 02, 07, 08 and 10, tests 1, 5 and 10.

### Q27. How does water reach the robot?

Status: **decided for the prototype** (design review, 2026-12-25). The part with one valve per bar is **proposed**.

**Decision.** Water comes through a **hose**. There is **no tank on board**. **We clean dry at every tilt in our range, and use water only on droppings** (Q22).

**Proposed:** one *solenoid valve* (a valve opened by an electric coil) **for each sprinkler bar**. Both are **normally closed**, so they shut when the power fails. This replaces the first version of this decision, which had one valve for both bars.

**Alternatives rejected.** A tank on board: water for a full wash is 5.2 to 20.7 kg for the block (entry 04), and our target is 15 kg for the whole robot.

**Consequences.**

- The robot pulls the hose. A full 3/4 in hose is about **0.5 kg/m (estimate)**. One slope length of 4556 mm then weighs about 2.3 kg. At 25 deg it pulls down the slope with about 9.4 N, even without rubbing. With $n$ = 1.5 this alone raises the friction we need from 0.70 to about 0.80, **above our best wet value of 0.76**. So the hose must be lighter, be held from above, or stay empty while we clean dry.
- A bar wets the full width of the brush, not one spot. For a short time this is **acceptable for the prototype**. Wetting a single spot stays a later goal.
- Water from the back bar runs down to the tracks (Q22, note).
- "One water fill" in the definition of done no longer fits. The brief now says "one battery charge".

**Open.** Hose drag and weight, hose length, water pressure, who connects the hose in Phase 2, and what the UAV still supplies then. **The two Phase 2 points are for our supervisors.**

**What will settle it.** Test 8, the distance from the tap to the array (site file row 70), and entry 09.

**Affects.** Entries 02, 04, 08 and 09, test 8, project brief.

### Q28. How are the brush units built?

Status: **proposed**. Q30 replaced the roller length on 2026-12-27: 600 mm and 4 lanes.

**Decision.**

- The edge of the hood sits about **30 mm** above the glass.
- The **downhill side of the front hood is open**, so that dust can leave. A soft *skirt* (a flexible strip that closes a gap) sits on the side of the car.
- A spring float lets each unit move about **10 mm up and down**, and tilt about **1.5 deg from side to side**. All values are from the 3D model.
- **Roller length (added later the same day): about 1185 mm** instead of the 1090 mm of the model. This brings back **two lanes** instead of three.

**Why.** Dust must go downhill and not under our tracks (limit L8), and the roller must follow the frames.

**Consequences.**

- A skirt that touches the glass slides over grit. Limit L1 allows only the turning brush to slide. So the skirt must stay just clear of the glass, or test 3 must clear it.
- The hoods are raised, so a hand can reach the spinning roller more easily. We need a guard or a stop switch.
- **Roller of 1185 mm:** two lanes cover 100% of the glass in our calculation, if the back brush does the top strip. Each lane should sit centred on its module. It may then be off in heading by up to about **0.9 deg**. With the lanes flush to the block edges, as in entry 06, only about 0.1 deg would be allowed (frame face of 10 mm assumed). Three lanes of 1090 mm forgive much more, because they overlap by 476 mm. The longer rollers and hoods also add mass (Q25).
- The float covers a frame lip up to about 5.9 mm (estimate, entry 07). Our design range has up to 15 mm of lip and height mismatch together (Q7).

**Open: the brush force.** The model gives only about **4 to 6 N per brush (estimate)**. On a roller of 1090 mm that is 3.7 to 5.5 N/m. This is 9 to 13 times our microfibre example for dust (0.43 N/m, entry 03), but it may be too light for droppings. We do not press harder to fix this. We soak longer first (entry 04).

**What will settle it.** Tests 6 and 7.

**Affects.** Entries 03, 04 and 07, tests 3, 6 and 7.

### Q29. What does the back brush do?

Status: **proposed**. (Changed from open later on 2026-12-25. The distances below are for the old model, Q30 has the new ones.)

**Decision.** The back brush **stays lifted**. It works only on the **top strip** and on **wet droppings**. This needs an exception to Q10 and Q13, which both now carry.

**Why.** Without it, the front brush cannot reach the top strip, because the car is in the way. The front roller sits 480 mm below the middle of the robot. If the main tracks stop 50 mm from the upper edge (entry 05), the top **658 mm** of every lane stay dirty. That is about **14% of the glass**. The car would already hang 140 mm over the edge. With the longer tracks proposed in Q15 the strip grows to 733 mm.

**How the robot drives.** With the back brush it need not go that far up. It stops when the back roller is at the upper edge. Its tracks are then still 330 mm away from the edge. The back brush then does the top **938 mm**, dry, while the robot drives down, and is lifted again.

**The problem that stays.** The back brush sits uphill of the tracks. Dust that it sweeps downhill goes towards our own tracks (limit L8). On the top strip we accept this only if test 7 shows that it does no harm.

**Alternatives we compared.** Option (a) is the decision.

| Option | Q9 (sweep downhill) | Q10 (brush at the downhill end) | Q12 (lifted when not cleaning) | Q13 (no full second main brush) | What else |
|---|---|---|---|---|---|
| **(a)** lifted, used only on the top strip and on wet droppings (**proposed**) | fits | exception added | fits: servos lift it by about 28 mm | exception added | reaches the top strip; dust and water still go towards the tracks |
| **(b)** replaced by a soft fixed strip | does not apply, it does not turn | against its rejected "wiper in front of the tracks" | **conflict**: a fixed strip is never lifted | fits | slides on grit (limit L1) |
| **(c)** removed | fits | **fits fully** | fits | fits | saves mass (Q25) |

Options (b) and (c) leave the top strip dirty, so they fail our rule of full coverage.

**What will settle it.** Test 7 (does dust reach the tracks?), a full simulation of the new robot, and the mass list (Q25).

**Affects.** Entries 05 and 08, CAD, tests 6 and 7.

---

## 2026-12-27

### Q30. How big and how heavy is the prototype now?

Status: **decided** (2026-12-27).

**Decision.** We build a **smaller prototype, to cut cost and weight**. **This replaces the 17.45 kg model.** It also replaces the sizes in Q23, the model mass in Q25, the track sizes in Q15 and the roller length in Q28. The concept of Q23, the target of 15 kg (Q25) and the rating for 25 deg (Q26) stay.

| Quantity | Model of 2026-12-25 (Q23, history) | **New model** |
|---|---|---|
| Mass (kg) | 15.27 before wiring, fittings and screws | **12.85** before wiring, hose and water |
| Length x width x height (mm) | 1150 long over both brush units | **937 x 651 x 238** |
| Rollers (mm) | 1090 long | **600 long, 90 diameter** |
| Main tracks (mm) | 2 x 60 x 300 | **2 x 70 x 350** |
| Crossed tracks (mm) | 2 x 70 x 220 | **2 x 102 x 190** |
| Lanes on the block | 3 (2 with the proposed roller of 1185 mm) | **4**, two per module |

**History.** We never entered the 17.45 kg model in this log, so only its mass is recorded here. The notes on the 15.27 kg model stay in Q15, Q23 to Q29 and the revision notes of 2026-12-25, and our checks still verify them.

**Track pressure at 25 deg (calculated, entry 03).** Limit L4 is 3600 Pa.

| Tracks | Centre of mass 15 mm uphill | Centre of mass in the middle |
|---|---|---|
| Main tracks, highest pressure | **3190 Pa**, meets L4 | **3780 Pa**, fails |
| Lower crossed track, mean pressure | about **3570 Pa**, just meets L4 | about 3940 Pa, fails |

So **the centre of mass must sit 15 mm uphill of the middle.** This is a requirement for the layout, not a detail. The pressures fit a centre of mass about 78 mm above the glass, 8.5 mm more when the crossed tracks lift the robot, and crossed tracks 240 mm apart. The spacing is from the drawn model, and we inferred both heights from the pressures. **All three must be confirmed in CAD.**

**Alternatives rejected.** Keeping the 17.45 kg model: it costs and weighs more, and it is above our target of 15 kg.

**Consequences.**

- Four lanes instead of two or three mean three sideways moves. Two rollers side by side cover one module with an overlap of 50 mm (entry 05).
- Q29 still holds: with the front brush only, the top 589 mm stay dirty. (Later the same day: 593 mm, point 15.)
- A full hose raises the friction we need at 25 deg from 0.70 to about 0.82, more than before, because the robot is lighter (entry 02). (History: for the 3/4 in hose. The smaller hose gives 0.74, point 14.)
- The peaks while crossing a gap stay above L4 (entry 07).

**Open issues.**

| No. | Issue | What it means |
|---|---|---|
| 1 | **The drive sprocket does not lock to the motor shaft and has no teeth.** | The motor cannot drive the track, and cannot hold the robot on a slope. |
| 2 | **One line from above cannot stop a fall over the side edge.** | The robot could swing over the side. We need a second line or another side stop (entry 10). |
| 3 | **The drive motors need a water rating.** | They work next to the sprinklers. The rating is NULL until we choose the motors. |
| 4 | **About 1 kg more puts the crossed tracks over the limit.** | At 13.85 kg the lower one carries about 3850 Pa. The real margin is smaller: 3600 Pa is reached at 12.96 kg, only **about 0.11 kg more**. Wiring, hose and water are not in the 12.85 kg yet, so the crossed tracks need more area or the robot must lose mass. |

**What will settle it.** The mass list (entry 09), a scale, the position of the centre of mass in CAD, and test 9.

**Affects.** Entries 02 to 05 and 07 to 10, CAD, the test plan, the project brief and the demo.

**Note added later on 2026-12-27: parts list and four more open issues.** The parts of this model are in our [parts and materials list](../docs/parts_list.md). It is a **draft that will change**, and no part in it is final.

| No. | Issue | What it means |
|---|---|---|
| 5 | **There is no camera in the 3D model yet.** | The robot cannot find droppings by itself. The camera view in the demo is only planned. A camera and its computer also add mass, and the crossed tracks have almost no mass margin left (issue 4). |
| 6 | **The type of edge sensor is open: ultrasonic or time-of-flight (light).** | Clean glass can reflect light away from the sensor. We need a test on real glass, dry and wet, before we choose. Test 11 of the test plan does this (added later the same day). |
| 7 | **The friction on dusty and on wet-dusty glass is unknown.** | Our values are for clean glass, dry or wet. Test 1 covers dusty and wet glass, and since later the same day also both together. |
| 8 | **Slip detection needs a real speed measurement.** | Motor encoders show only how fast the tracks turn. To see slip we must compare that with the real speed over the glass, and no part measures it yet. |

**Note added later on 2026-12-27: open points from comparing the parts list with our notebook.**

| No. | Point | Status | What we know, and what is open |
|---|---|---|---|
| 9 | Holding brake | **open** | The 3D model now specifies a spring-applied holding brake in each track motor. This replaces "no brake" in the older notes. **It cannot hold the robot until the sprocket locks to the shaft** (issue 1). Test 10 checks it. |
| 10 | Brush lift without power | **open** | Q12 wants the brush to come up when the power fails, and a sensor that shows that it is up. The model has lift servos, but neither of these. |
| 11 | Number of edge sensors | **open** | The model has 6: one at each corner and one on each side. Entry 07 asks for more: two in line at every end that can meet an edge. |
| 12 | Skirt | drawn, test 3 still applies | It is on the car side only, drawn 1 mm clear of the glass. The brush units float, so it may still touch. Limit L1 allows no sliding there unless test 3 clears it. |
| 13 | Added mass of camera, computer and drivers | **open** | It is not in the 12.85 kg. The mass margin of the crossed tracks is almost zero (issue 4), so **we need larger crossed tracks**. |
| 14 | Hose | recomputed, test 8 confirms | 14 mm outside, 9 mm inside (assumed), wall of 1300 kg/m³ (assumed), full of water: about 0.18 kg/m. It pulls with **3.4 N** at 25 deg and raises the friction we need from 0.70 to about **0.74** (entry 02). This replaces 0.82. Our best wet value is 0.76, so almost nothing is left for braking. |
| 15 | Bristle bend | recomputed | 3 mm for this model, not 5. The top strip without the back brush becomes **593 mm** instead of 589 (entry 05). |
| 16 | Brush material | **open** | The parts list says nylon, entry 00 starts with silicone foam. We test **both** in tests 2 and 3. |
| 17 | Road wheels | rechecked, one problem **open** | They are 75 mm apart. The track does not drop into a gap of up to 75 mm. But the wheels span only 300 mm of the 350 mm of belt. If only those 300 mm carry load, the main tracks reach about **3880 Pa** at 25 deg, above limit L4 (entry 07). Test 5 checks it. |

**Open question 18: how do we find droppings?** Not decided.

| Option | For | Against |
|---|---|---|
| **Camera on the robot** with a small YOLO model (a neural network that finds objects in a picture) | sees the spot from close by, just before the brush, and works without the UAV | adds a camera and a computer (point 13), and water and dust get on the lens |
| **Photos from the UAV before cleaning** | adds no mass to the robot, and shows the whole block at once | needs the UAV, so not possible with the first prototype. Paper #31 places droppings with a mean error of 0.149 m (abstract only), which finds the module but cannot aim a brush (entry 04) |

**The main risk for both is sun glare:** a bright reflection on the glass can look like a dropping, or hide one. Both also need training pictures from our own roof, and we have none yet. We compare them on photos with and without glare before we decide.
