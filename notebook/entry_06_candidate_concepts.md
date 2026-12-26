# 06: Candidate concepts

*We put the results of entries 01 to 05 together into three whole robots, test each one in the same simulation, and propose which two we carry on.*

Status: checked. Date: 2026-12-24, Step 4 extended on 2026-12-25. Check script: `checks/check_06_candidate_concepts.py`. Simulation and figures: `figures/make_entry_06_figures.py`, which imports the simulation of entry 05. Results: `data/processed/entry_06_concepts.csv` and `entry_06_adaptability.csv`.

## Revision note, 2026-12-25

Old concepts A and B are **no longer our main concepts**. A design review chose a small SR1-style tracked prototype (Q23). We add it and a suction-cup walker to the comparison in [Step 7](#added-2026-12-25-the-walker-and-the-sr1-style-prototype). The scoring below stays as history. Downforce is deferred, not closed (Q20, Q26). The heading limit of 0.7 deg for B counts only the seam between the lanes. Entry 05 (revision note) shows that the outer edges are stricter.

---

## Why we are asking this now

Entry 05 left two choices open: how the robot moves sideways, and how it reaches the upper edge. They depend on each other, and on the size of the robot. So we compare whole robots, not parts: **which concepts can meet full coverage, no scratches and no falling on the 2 x 2 block, for tilts from 0 to 30 deg, using only what we have established so far?**

The short answer: all three concepts reach 100% in the simulation without turning on the glass. They differ in what must fit under the robot. **We propose to carry on with B (module width) first and A (narrow, below about 15 kg) second** (Q21, proposed). Entry 07 later found that A must be lighter still, or wider, to cross the row gap. C falls behind, mainly because its turntable plate does not fit between its tracks. Nothing here is tested.

## Modelling assumptions made in this entry

1. **All assumptions of entry 05 hold:** flat block, exact path, 0.2 m/s, slope gap 20 mm, frame face 10 mm, margin 50 mm.
2. **Every concept follows Q9 to Q20.** The brush sits at the downhill end and sweeps down the slope, the robot reverses and never turns on the glass, and the brush is lifted when it does not clean.
3. **All concepts share** a track length of 400 mm, a brush offset of 100 mm and a centre of mass 100 mm above the glass. All are assumed.
4. **Downforce acts through the middle of the tracks.** Forces are for the brush lifted and a safety factor $n$ = 1.5.
5. **A mechanism that is lowered must carry the whole robot,** at no more than 3600 Pa (limit L4), with the downforce still on.
6. **Masses are estimates,** and water is not included unless we say so.

## Step 1: Three concepts as parameter sets

| Parameter | A: narrow, crossed drives | B: module width, crossed drives | C: narrow, turntable |
|---|---|---|---|
| Brush length $l_b$ (mm) | 600 | 1185 (one module, the row gap and little more) | 600 |
| Track gauge $b_t$ (mm), assumed | 300 | 800 | 300 |
| Lanes on the block | 5 | 2, one per module column | 5 |
| Lane overlap $o$ (mm) | 170.3 | 51.2 | 170.3 |
| Sideways move | second set of tracks at right angles, lowered in turn | same as A | a plate lifts the robot, which turns above it, drives across, and turns back |
| Upper edge | two side brushes, running during the lane changes at the top | liftable top-edge brush, 1185 mm, only on the last strip | top pass in both headings, before the lanes |
| Lower edge (Q9) | sideways along the edge, main brush running | same as A | robot turned along the row, both headings |
| Closest catalogue robots | #11 (tracks, 600 x 400 mm), #7 | #6 (tracks, 1134 mm wide); #1 is similar only in width | #11, #7 |

Four remarks:

- **#1 (IFBOT X3) is similar to B only in width** (1020 mm against 1185). *Corrected 2026-12-25:* we wrote before that it supports the size and mass of B. It does not: it holds and moves on three movable suction cups [C4], not on tracks, so its 6.2 kg tells us little about a tracked robot. We still use it as the lower end of the mass range below, so **that end is too optimistic**. #6 (Teinnova SR1) does have tracks, a 1300 mm cleaning width and a limit of 25 deg [C5].
- **The top-edge brush of B is not short.** Q13 rules out a full-length second brush *that works on every lane as a main brush*, and keeps a *short* one. This brush is long, but runs only on the last strip. B needs Q21 to allow that.
- **Side brushes for B also reach 100%**, but only by luck: the glass that they miss lies in the row gap. With modules 1000 mm wide and 1700 mm long and no gaps, they reach only 97.6%. So we do not use them for B.
- **We looked for a fourth concept.** The only other way to move sideways in our catalogue is #18, with four Mecanum wheels (wheels with angled rollers). It is a design without measured results, and small rollers cannot give the hundreds of cm² of contact that L4 asks for. We leave it out.

## Step 2: Simulation on the block

We drive each concept over the same 5 mm grid as in entry 05, with the same code. A "change of mechanism" means: one set lifts and the other takes the load, or the plate lifts the robot, turns it and sets it down. The sideways drive along the lower edge counts too.

<!-- simulation start -->
| Concept | Lanes | Changes of mechanism | Turned above the plate (deg) | Tracks turned on the glass (deg) | Coverage, lanes only | Coverage, whole plan | Path (m) | Driving time (s) | Rolled on before it was brushed |
|---|---|---|---|---|---|---|---|---|---|
| A | 5 | 5 | 0 | 0 | 88.5% | 100.0% | 39.7 | 198 | 1.9% |
| B | 2 | 2 | 0 | 0 | 88.5% | 100.0% | 14.3 | 72 | 4.5% |
| C | 5 | 13 | 1350 | 0 | 88.5% | 100.0% | 44.6 | 223 | 1.0% |
<!-- simulation end -->

![Coverage map of each concept](figures/entry_06_coverage_maps.png)

- **Every concept misses the same 11.5% with its lanes alone,** because the strip at the upper edge depends on robot length, not on width. The extra brush or pass closes it.
- **B drives 64% less than A**, because it has two lanes instead of five.
- **All three roll on little dusty glass.** The plan of entry 05 without an extra brush gave 8.5%. Here the extra brush or the top pass cleans most of the strip where the tracks stand. The values are for tracks of 518 cm² (12.7 kg).
- **"Zero" turning on the glass is a design demand.** The simulation only shows that the plan needs none. The crossed set must touch down without moving, and the plate must not slip.

The time for a whole run adds the changes of mechanism, which we do not know yet:

$$t_{run} = t_{drive} + N_c t_c$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $t_{run}$ | time for the block, without droppings | s | calculated when $t_c$ is known |
| $t_{drive}$ | driving time | s | 198, 72 and 223 |
| $N_c$ | changes of mechanism | none | 5, 2 and 13 |
| $t_c$ | time for one change | s | NULL, first prototype |

The order B, A, C stays the same for every $t_c$, because B has the fewest changes and C the most.

### How straight must the robot drive?

A robot that never turns on the glass cannot correct its heading by steering. If two neighbouring lanes differ in heading by $\alpha_h$, a wedge of glass can stay dirty. The limit is

$$\alpha_h = \arcsin\frac{o}{l_s}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\alpha_h$ | largest heading difference between two lanes without a gap between them | deg | 2.4 for A and C, **0.7** for B |
| $o$ | lane overlap | mm | 170.3 and 51.2 |
| $l_s$ | length of one stroke | mm | 4026 (entry 05) |

**This is the weak point of B.** A slightly longer brush helps: 1235 mm gives 151.2 mm of overlap and 2.2 deg. Only C can correct its heading, on its plate. A and B can correct only their position.

## Step 3: Mass, downforce, tracks and water

**Mass.** We take the lightest and the heaviest catalogue robot of each class, and add parts that we can buy, with masses from the sellers' pages: gearmotors [C1], linear actuators that push 50 N each [C2], and ducted fans [C3]. The number of actuators and fans follows from the load.

<!-- mass start -->
| Concept | Class robot (kg) | Added gearmotors (205 g) | Actuators for brush lifts (95 g) | Actuators that lift the robot (95 g) | Fans (240 g) | Sum (kg) |
|---|---|---|---|---|---|---|
| A, light | 7 | 4 | 1 | 2 | 2 | 8.6 |
| A, heavy | 27 | 4 | 1 | 6 | 4 | 29.4 |
| B, light | 6.2 | 3 | 2 | 2 | 2 | 7.7 |
| B, heavy | 20 | 3 | 2 | 5 | 3 | 22.0 |
| C, light | 7 | 1 | 1 | 2 | 2 | 8.0 |
| C, heavy | 27 | 1 | 1 | 6 | 4 | 28.8 |
<!-- mass end -->

These sums are **estimates**. The number of motors is our assumption. Not included, because we have no source: the extra tracks or the plate, bearings, brushes, housings, and the battery for the fans. The mass of #7 is "without brushes" on the seller's page [C6], and another shop gives about 37 kg for it. So the sums are more likely too low than too high. **The ranges overlap, so mass alone does not separate the concepts.**

**Downforce** in N, from entry 02, Step 3. Each cell gives the values for a friction of 0.65, 0.70 and 0.76:

<!-- downforce start -->
| Concept | Mass (kg) | 22.5 deg, steady | 22.5 deg, with 0.48 m/s² for braking | 30 deg, steady | 30 deg, with 0.48 m/s² for braking |
|---|---|---|---|---|---|
| A | 8.6 | 0, 0, 0 | 6.1, 0.1, 0.0 | 24.2, 17.3, 10.2 | 33.7, 26.1, 18.3 |
| A | 29.4 | 0, 0, 0 | 20.8, 0.3, 0.0 | 83.1, 59.3, 34.9 | 115.8, 89.6, 62.8 |
| B | 7.7 | 0, 0, 0 | 5.4, 0.1, 0.0 | 21.7, 15.5, 9.1 | 30.2, 23.4, 16.4 |
| B | 22.0 | 0, 0, 0 | 15.6, 0.2, 0.0 | 62.1, 44.3, 26.1 | 86.5, 67.0, 46.9 |
| C | 8.0 | 0, 0, 0 | 5.6, 0.1, 0.0 | 22.5, 16.1, 9.4 | 31.3, 24.3, 17.0 |
| C | 28.8 | 0, 0, 0 | 20.4, 0.3, 0.0 | 81.4, 58.1, 34.2 | 113.3, 87.7, 61.5 |
<!-- downforce end -->

**Track area** that keeps the highest pressure at 3600 Pa (Q15), with the steady downforce from above:

<!-- tracks start -->
| Concept | Mass (kg) | Both tracks, 22.5 deg (cm²) | Both tracks, 30 deg, friction 0.65, 0.70, 0.76 (cm²) | Mass with 5.2 kg of water: area at 22.5 deg (cm²) |
|---|---|---|---|---|
| A | 8.6 | 350 | 445, 426, 406 | 563 |
| A | 29.4 | 1202 | 1528, 1461, 1394 | 1414 |
| B | 7.7 | 313 | 398, 381, 363 | 526 |
| B | 22.0 | 898 | 1141, 1092, 1041 | 1110 |
| C | 8.0 | 325 | 413, 396, 377 | 538 |
| C | 28.8 | 1177 | 1496, 1431, 1364 | 1389 |
<!-- tracks end -->

**Water, if we clean wet** (entry 04): it depends on the glass, not on the concept. Ten droppings need 0.25 L, and a full wash 5.2 to 20.7 kg. Even the smallest wash adds 61 to 68 percent to the lightest version of each concept.

### Does the sideways mechanism fit under the robot?

This question decides more than all others. The lowered part must carry the whole robot at 3600 Pa, on a slope, where the lower side presses harder. For two crossed tracks, one above the other on the slope, each needs the area

$$A_x = \frac{G}{p_{lim}} \left(\frac{\cos\theta + F_d / G}{2} + \frac{h_c \sin\theta}{b_x}\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $A_x$ | contact area of each crossed track | m² | calculated |
| $G$ | robot weight | N | mass times 9.81 m/s² |
| $p_{lim}$ | highest pressure that we allow | Pa | 3600 (L4) |
| $\theta$ | tilt | deg | 30 |
| $F_d$ | downforce | N | 0.288 $G$, for friction 0.65 (entry 02) |
| $h_c$ | height of the centre of mass above the glass | mm | 100, assumed (entry 02) |
| $b_x$ | distance between the two crossed tracks, up the slope | mm | 300, assumed |

For a round plate, the pressure at the lower edge is

$$p_{edge} = \frac{4 G}{\pi d_{pl}^2} \left(\cos\theta + \frac{F_d}{G} + \frac{8 h_c \sin\theta}{d_{pl}}\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $p_{edge}$ | highest pressure under the plate | Pa | at most 3600 (L4) |
| $d_{pl}$ | plate diameter | mm | calculated |
| others | as above | | |

The plate must also stay flat on the glass. It lifts off on the upper side if the load acts more than $d_{pl}/8$ from its middle, so

$$d_{pl} \ge \frac{8 h_c \sin\theta}{\cos\theta + F_d / G}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| all | as above | | |

Entry 05 gave plates of 141 to 253 mm, but only for even pressure and without this condition. The crossed tracks may be as long as the free width between the main tracks. At 30 deg, with friction 0.65:

<!-- fit start -->
| Concept | Mass (kg) | Free width between the tracks (mm) | What must fit there (mm) | Fits? |
|---|---|---|---|---|
| A | 8.6 | 244 | two crossed tracks, each 244 long and 71 wide | yes |
| A | 29.4 | 109 | two crossed tracks, each 109 long and 547 wide | **no** |
| B | 7.7 | 750 | two crossed tracks, each 750 long and 21 wide | yes |
| B | 22.0 | 657 | two crossed tracks, each 657 long and 68 wide | yes |
| C | 8.0 | 248 | round plate, 347 across | **no** |
| C | 28.8 | 113 | round plate, 452 across | **no** |
<!-- fit end -->

- **B has room at every mass** in its range, because its tracks stand far apart.
- **A has room only when it is light.** At about 15 kg each crossed track would already be 150 mm wide. We take that as the limit for A.
- **C does not fit at all with a gauge of 300 mm.** A gauge of 448 mm, the widest that a 600 mm brush allows, makes room at 8.0 kg but not at 28.8 kg. A lower centre of mass would help too.
- **C has a second problem.** Its middle lane runs exactly over the row gap, so the plate would stand on two frames and the gap. The overlap lets us shift that lane by 120 mm at most, and the plate needs about 200 mm.

### Limits L1 to L8

"Meets" means on paper. "Test" means that we cannot say before the test that is named.

<!-- limits start -->
| Limit | A | B | C |
|---|---|---|---|
| L1 tracks only roll, never turn on the glass | meets, if the crossed set touches down without moving | same as A | meets, if the plate does not slip |
| L2 brush force per metre | test 3 | test 3 | test 3 |
| L3 brush cannot make the robot slide | meets at 22.5 deg with friction 0.76; at 30 deg only with downforce | same as A | same as A |
| L4 at most 3600 Pa | meets below about 15 kg, **fails** above | meets | **fails** with a gauge of 300 mm |
| L5 glass stress | maker's answer | maker's answer | maker's answer; the plate loads the middle of the glass |
| L6 no hard part touches the glass | test rig | test rig | test rig |
| L7 limited time on one spot | test 3 | test 3 | test 3 |
| L8 no brushed grit reaches the tracks | main brush: test 2. Side brushes throw along the row, beside the tracks: test 2 | main brush: test 2. **Top-edge brush sweeps towards the tracks**: test 2 | main brush: test 2 |
<!-- limits end -->

For L3 at 22.5 deg and friction 0.76, the brush may press with at most 11.9 N per metre on the lightest A, 5.4 on the lightest B and 11.1 on the lightest C. A long brush on a light robot leaves the least room, but a gentle microfibre brush needs only 0.43 N/m (entry 03).

## Step 4: Fan or suction?

**Fan.** A ducted fan sits on top and blows air upwards, so it pushes the robot down without touching the glass. #17 in our catalogue uses one on panels at 25 deg. One 70 mm fan of 240 g gives 2.52 kg of thrust (24.7 N) and draws 64 A at 25.0 V, so 1600 W [C3]. These are figures from the seller's page. For less thrust we scale the power with the *momentum theory* of propellers, in which thrust comes from speeding up air [C7]:

$$P_f = N_f P_1 \left(\frac{F_d}{N_f F_1}\right)^{3/2}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $P_f$ | electric power of all fans | W | calculated |
| $N_f$ | number of fans, at least 2 so that the handle fits between them | none | from the load |
| $P_1$ | electric power of one fan at full thrust | W | 1600 [C3] |
| $F_1$ | full thrust of one fan | N | 24.7 [C3] |
| $F_d$ | downforce, steady, at 30 deg | N | table above |

The exponent holds for a fan at rest with a constant efficiency, so these are orders of magnitude:

<!-- fans start -->
| Concept | Mass (kg) | Fans | Power at friction 0.65, 0.70, 0.76 (W) | Energy for one block (Wh) |
|---|---|---|---|---|
| A | 8.6 | 2 | 1098, 662, 299 | 61, 36, 16 |
| A | 29.4 | 4 | 4934, 2975, 1342 | 272, 164, 74 |
| B | 7.7 | 2 | 929, 560, 253 | 19, 11, 5 |
| B | 22.0 | 3 | 3679, 2218, 1001 | 73, 44, 20 |
| C | 8.0 | 2 | 983, 592, 267 | 61, 37, 17 |
| C | 28.8 | 4 | 4780, 2882, 1300 | 296, 179, 81 |
<!-- fans end -->

**So downforce by small fans costs hundreds to thousands of watts.** At 30 deg this will be far more than the brush needs (up to 2.4 W at the glass for microfibre on the 600 mm brush, entry 03). Three things reduce it: better rubber (0.76 instead of 0.65 takes away 73%), a lighter robot, and a short run, which favours B. Larger fans need less power for the same thrust. A second study confirms the size: its 90 mm fans draw up to 2400 W each for 42 N in its design figures [C8], although it also states 450 W for the whole robot, which does not fit with that.

**Suction.** A chamber under the robot is kept below the outside pressure, so the air above presses the robot down. Little pressure is enough: over 0.05 m² (the chamber of [C9]), the heaviest A needs 1.7 kPa, and that study reached 3.5 kPa. A wall robot of 1.98 kg measured 133.3 N of suction [C10]. The motor and fan of another one weigh about 45 g and give 150 W [C11]. We found no measured power for a chamber on glass with gaps like ours, so the **energy of suction stays NULL**. Two things speak against it:

- **Gaps.** A wall robot with suction and a pressure controller **fell off when it crossed an open gap of 3 mm**, with its blowers at full power [C12]. Our row gap is 50.8 mm, and every sideways move crosses it.
- **Seals.** A seal that slides over dusty glass breaks limit L1, and one that floats above it leaks.

| | A | B | C |
|---|---|---|---|
| Where fans sit | on both sides of the handle, above the middle of the tracks; little room beside it | same, with wide room between the tracks | one before and one behind the handle, above the plate |
| Where suction would sit | between the tracks, where the crossed set must go | beside the crossed set | no room, the plate is there |

**In this first comparison we worked with fans for all concepts.** The next section widens it. MIST at 22.5 deg needs no downforce to hold at these three friction values, and at most 20.8 N with room for braking.

### Three sources of downforce, side by side

*Added 2026-12-25.* The fan power above, about 0.3 to 4.9 kW, is too much for a battery robot over a long run. One block with B costs 5 to 73 Wh, but one hour of cleaning would cost 0.25 to 4.9 kWh. So we compare three sources. **We do not choose here.**

**Larger open propellers.** Momentum theory says that a large, slow rotor needs less power for the same thrust [C7, C13]:

$$P_o = \frac{N_o}{\eta_o} \frac{(F_d / N_o)^{3/2}}{\sqrt{2 \rho_a A_o}}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $P_o$ | electric power of all open propellers | W | calculated |
| $N_o$ | number of propellers | none | 2, on both sides of the handle, our choice |
| $\eta_o$ | ideal power divided by real electric power | none | 0.53, the lowest value that we work out from a motor maker's table for propellers of 0.38 to 0.43 m [C14]; the others reach up to 0.64. We assume the same for smaller ones |
| $F_d$ | downforce, steady, at 30 deg | N | Step 3 |
| $\rho_a$ | density of air | kg/m³ | 1.225, standard air at sea level. Hot air is thinner and needs more power |
| $A_o$ | disc area of one propeller, $\pi d_o^2 / 4$ | m² | $d_o$ = 0.2, 0.3 and 0.4 m |

Power in W at 30 deg, for friction 0.65, 0.70 and 0.76:

<!-- rotors start -->
| Concept | Mass (kg) | Small ducted fans, 70 mm (as above) | Two propellers, 0.2 m | Two propellers, 0.3 m | Two propellers, 0.4 m |
|---|---|---|---|---|---|
| A | 8.6 | 1098, 662, 299 | 574, 346, 156 | 383, 231, 104 | 287, 173, 78 |
| A | 29.4 | 4934, 2975, 1342 | 3645, 2198, 991 | 2430, 1465, 661 | 1823, 1099, 496 |
| B | 7.7 | 929, 560, 253 | 485, 292, 132 | 323, 195, 88 | 243, 146, 66 |
| B | 22.0 | 3679, 2218, 1001 | 2354, 1419, 640 | 1570, 946, 427 | 1177, 710, 320 |
<!-- rotors end -->

![Power for downforce](figures/entry_06_downforce_sources.png)

Two propellers of 0.4 m need about a quarter to two fifths of the power of the small fans. That is still 66 to 1823 W. The larger the rotor, the harder it is to place: two of 0.4 m are wider than A.

**Suction with several separate chambers.** If one chamber opens over a gap, the others must carry the load. A chamber row of length $l_k$ each along the drive can have

$$k_o = \left\lceil \frac{g_c}{l_k} \right\rceil + 1$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $k_o$ | largest number of chambers in a row that touch the gap at once | none | 2 for four chambers of 62.5 mm |
| $g_c$ | width of the gap | mm | 50.8 |
| $l_k$ | length of one chamber along the drive | mm | 62.5, an example: 250 mm [C9] divided by 4 |

So two of four chambers are lost at the row gap, and the other two need twice the pressure: 2.5 instead of 1.2 kPa for the heavy B at friction 0.65, over the 0.05 m² of [C9]. The open ones must be shut off by valves. If one stayed connected, air would rush in from below with

$$Q_o = C_o g_c l_o \sqrt{\frac{2 p_s}{\rho_a}}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $Q_o$ | air flow through the open gap | L/s | 388 |
| $C_o$ | discharge coefficient, the share of the ideal flow that gets through a sharp opening | none | 0.6, assumed |
| $g_c$, $l_o$ | width of the gap, and width of the chamber across the drive | mm | 50.8, and 200 [C9] |
| $p_s$ | suction pressure | Pa | 2485 |
| $\rho_a$ | density of air | kg/m³ | 1.225 |

That is twice what the three suction motors of a large wall robot move at most (180 L/s) [C15]. So sealing and valves decide, not motor size. Two robots show what is possible:

- A wall robot of 80 cm and about 50 kg has **seven chambers**. Its makers say that it balances the loss of single ones [C15]. But their paper on cracked surfaces is about warning in time before the robot drops off, so deep cracks can still defeat it [C16]. Its power comes through a cable.
- A glass-cleaning robot of 30 kg has **16 suction pads on moving feet**. It lifts the pads over frames up to 35 mm high and 80 mm wide, more than our gap [C17]. But it steps instead of rolling, at 3 m/min at most, and its vacuum comes from an air supply.

<!-- sources start -->
| Source | Mass | Power at 30 deg | At a gap of 50.8 mm | What decides |
|---|---|---|---|---|
| Small ducted fans | 240 g each, 2 to 4 needed [C3] | 253 to 4934 W | **no change**, the thrust does not depend on the ground | test 1 (friction), entry 09 (battery) |
| Larger open propellers, 0.2 to 0.4 m | 171 g for one motor that gives up to 33 N [C14]; propeller, controller and guard not included | 66 to 3645 W | **no change** by this theory; the effect of glass and gap close to the rotor is not known | thrust and power near the glass on a rig, room beside the handle (entry 08), battery (entry 09), safety of open blades near people and the UAV |
| Suction, several chambers | about 45 g for one motor and fan of 150 W [C11]; chambers, seals and valves not known | NULL for a gap like ours. A robot with one chamber set: 150 W [C11] | **loses part of its force**: two of four chambers in our example. A rolling robot with a pressure controller fell at 3 mm [C12] | a chamber on the rig of test 5: does it hold, and what does the seal do to dusty glass (L1, test 3)? |
<!-- sources end -->

**What helps all three is needing less downforce:** better rubber, a lighter robot, or dry glass (Q22, proposed). On dry, clean glass the hexagon tread needs only 0.016 of the weight at 30 deg, so 1 to 4 N for B. **Steps may take this away again:** climbing a 15 mm step up the slope needs far more than flat glass (entry 07, Step 3).

## Step 5: Other panels (Q3)

We ran the same code at the ends of the proposed ranges of Q7 (still open), with the same robots:

<!-- adapt start -->
| Module (mm) | Both gaps (mm) | A | B | C |
|---|---|---|---|---|
| 1700 x 1000 | 0 | 4 lanes, 114 s, 100% | 2 lanes, 51 s, 100% | 4 lanes, 135 s, 100% |
| 1700 x 1000 | 60 | 4 lanes, 116 s, 100% | 2 lanes, 52 s, 100% | 4 lanes, 139 s, 100% |
| 2400 x 1310 | 0 | 5 lanes, 211 s, 100% | 3 lanes, 121 s, 100% | 5 lanes, 239 s, 100% |
| 2400 x 1310 | 60 | 5 lanes, 215 s, 100% | 3 lanes, 123 s, 100% | 5 lanes, 243 s, 100% |
<!-- adapt end -->

- **All concepts stay at 100%.** Longer modules only add driving.
- **B fits MIST with almost nothing to spare.** With 1185 mm and 50 mm of overlap, two lanes cover at most 2320 mm. Our block is 2318.8 mm. If the row gap is only 1.2 mm wider than we think, B needs a third lane or a longer brush.
- **Wider modules cost B a third lane.** To keep two lanes at 1310 mm and a 60 mm gap, its brush must be 1365 mm long. So B should be built with a brush and frame that we can exchange.
- **A adapts best:** the same robot fits every size in the range.

## Step 6: Fit with Phase 2 (UAV)

| Question | A | B | C |
|---|---|---|---|
| Handle | above the centre of mass, between the fans | same; long body, so it can swing and turn in the wind | above the centre of mass, above the plate bearing |
| Mass to carry (kg) | 8.6 to about 15 | 7.7 to 22.0 | 8.0 to 28.8 |
| Share of a 30 kg payload (#3, seller's claim) | 29 to 50% | 26 to 73% | 27 to 96% |
| Heading on placement (Q11) | brush down the slope; an error stays for the whole run | same, and only 0.7 deg between lanes is allowed | brush down the slope; can be corrected on the plate |
| Sideways error on placement | can be corrected with the crossed set | same | can be corrected |

An error in heading is the hardest part for A and B. #25 reports a position error of 4.4 cm for a UAV near a panel, but we have no number for heading. A UAV may therefore have to set the robot down against a guide, or lift it and try again. This is open.

## Step 7: Comparison and proposed shortlist

![Time, coverage, mass and downforce of each concept](figures/entry_06_comparison.png)

<!-- comparison start -->
| Criterion | A: narrow, crossed drives | B: module width, crossed drives | C: narrow, turntable |
|---|---|---|---|
| Coverage of the glass | 100% | 100% | 100% |
| Tracks turned on the glass (deg) | 0 | 0 | 0 |
| Lanes / changes of mechanism | 5 / 5 | **2 / 2** | 5 / 13 |
| Driving time (s) | 198 | **72** | 223 |
| Rolled on before it was brushed | 1.9% | 4.5% | **1.0%** |
| Glass brushed twice, by lane overlap | 29% | **2%** | 29% |
| Mass, estimate (kg) | 8.6 to 29.4 | 7.7 to 22.0 | 8.0 to 28.8 |
| Downforce at 22.5 deg, steady (N) | 0 | 0 | 0 |
| Downforce at 30 deg, friction 0.65 (N) | 24 to 83 | 22 to 62 | 23 to 81 |
| Downforce at 30 deg, friction 0.70 (N) | 17 to 59 | 15 to 44 | 16 to 58 |
| Downforce at 30 deg, friction 0.76 (N) | 10 to 35 | 9 to 26 | 9 to 34 |
| Fan energy at 30 deg, friction 0.70 (Wh) | 36 to 164 | **11 to 44** | 37 to 179 |
| Track area at 22.5 deg (cm²) | 350 to 1202 | 313 to 898 | 325 to 1177 |
| Track area at 30 deg, friction 0.70 (cm²) | 426 to 1461 | 381 to 1092 | 396 to 1431 |
| Sideways mechanism fits (L4) | below about 15 kg | **yes** | no, needs a wider gauge |
| Heading difference allowed (deg) | 2.4 | 0.7 | 2.4, and can be corrected |
| Other module sizes | **same robot** | third lane or longer brush | same robot |
| Conflict with a decision | none | needs a longer top-edge brush than Q13 names | none |
| Main tests | 2 (side brushes), 3 | 2 (top-edge brush), 3, straight driving | 3, plate on the glass |
<!-- comparison end -->

"Glass brushed twice" counts the overlap strips as a share of the block width. For B that strip lies almost completely over the row gap and the two frame faces, so almost no glass gets two passes.

**We propose B first and A second** (Q21 in `decisions.md`).

- **B first:** it is the only concept whose sideways mechanism fits at every mass in its range. It also has the shortest run, the fewest changes of mechanism, the lowest fan energy and the least double brushing, which saves the coating.
- **A second:** it adapts to every module size, it is easier to carry, and it allows more than three times the heading error of B. It must stay below about 15 kg.
- **Both use crossed tracks and, in our numbers, fans,** so entries 07 to 10 can work on the same parts and treat brush length and gauge as parameters.
- **C is not on the shortlist.** Its plate does not fit, it needs 13 changes, and its brush sweeps along the row at the upper and lower edges. We keep the turntable in mind as the only way to correct the heading.

**What could overturn this:**

| Result | What we would do |
|---|---|
| B cannot drive straighter than 0.7 deg between lanes (entry 10 for the sensing, then the first prototype) | longer brush, or A first |
| Grit from the top-edge brush reaches the tracks (test 2) | side brushes, as in A. B then fits only modules near our width |
| Side brushes throw grit under the tracks or mark the glass (tests 2 and 3) | A changes to a short top-edge brush that also reaches the corners |
| Crossed tracks slide or mark the glass when they touch down (test 3, part D) | reopen the sideways move, including the turntable with a wider gauge |
| Friction stays below 0.65 on the worst surface (test 1) | more downforce and energy: the lightest robot wins, or we limit the tilt |
| The row gap is wider than 52 mm (roof visit) | B needs a longer brush |
| The real mass of A is above about 15 kg | drop A, or widen its gauge |
| Downforce at 30 deg takes more power than a battery can give for a full run (Step 4, entry 09) | clean dry above the wet limit (Q22), choose another source of downforce, or limit the tilt |
| Short pressure peaks of up to 7200 Pa harm the glass or the frame (test 3 part D, test 5) | A cannot cross the row gap with its example gauge (entry 07): drop A or widen it |

### Added 2026-12-25: the walker and the SR1-style prototype

A design review compared two more robots. We did not run them through the simulation, so the table has no coverage or time.

| Criterion | Suction-cup walker (IFBOT X3 style) | **SR1-style prototype (Q23)** | Old concept B, for comparison |
|---|---|---|---|
| How it moves | in steps, cup by cup | smoothly, on tracks | smoothly, on tracks |
| How it holds | suction cups | friction only | friction, with downforce when steep |
| Brushes | not defined | two units of 1090 mm (from the 3D model), 1185 mm proposed (Q28) | one of 1185 mm, and a top-edge brush |
| Lane change | not defined | crossed tracks (Q24) | crossed tracks |
| Mass (kg) | not worked out; #1 has 6.2 | 15.27 before wiring, fittings and screws (from the 3D model) | 7.7 to 22.0 (estimate) |
| Tilt | #1: its maker claims up to 45 or 50 deg | rated for 25 deg (Q26) | 0 to 30 deg, with downforce |
| Main worry | one cup alone could peel off at 30 deg (our estimate) | track pressure (Q15), grip with a hose (Q27) | downforce power (Q20) |
| Result | **dropped** | **main concept** | kept as history |

*Changed 2026-12-27:* the prototype is smaller now, with rollers of 600 mm and 12.85 kg before wiring, hose and water (Q30). The table shows the model of 2026-12-25.

**Why the prototype:** it moves smoothly, needs no fans or pumps, and a product of the same kind exists (#6, up to 25 deg by its maker's data). **Why not the walker:** it moves in steps, and a single cup may not hold. Suction may return later as extra hold only.

## What this entry commits us to, and what is still open

**Commits us to:**

- Carrying two concepts through entries 07 to 10: B first, A second (Q21, proposed).
- Treating the sideways mechanism, the upper edge and the mass as one problem. A mechanism counts only if it fits under the robot at 3600 Pa.
- Fans as the working assumption for downforce, not as a choice, and a brush length for B that can be changed.
- Reusing one simulation for every concept, so that the numbers can be compared.

**Still open:**

- Real masses. Our ranges are estimates and leave out several parts.
- The time $t_c$ for a change of mechanism, and whether the crossed set can touch down without sliding.
- How the crossed tracks get over the 50.8 mm row gap and the frame lips. Entry 07 works this out: B can, and A only if short pressure peaks are allowed or its gauge grows.
- Track length, gauge, centre of mass height, and the final brush length (entry 08).
- The source of downforce: small fans, larger propellers or suction with several chambers (Step 4). Then its size, noise and battery mass, and whether the air flow moves dust (entries 08 and 09).
- How to keep and measure the heading (entry 10), and how a UAV sets it (Phase 2).
- Dry or wet cleaning (tests 1, 3 and 4).

## References

- [C1] Pololu, 50:1 metal gearmotor 37D x 70L mm with encoder. https://www.pololu.com/product/4753 (maker's page, read: 205 g)
- [C2] Actuonix, linear actuator P16-50-22-12-P. https://www.actuonix.com/p16-50-22-12-p (maker's page, read: 95 g, highest load 50 N)
- [C3] FMS 70 mm ducted fan, 12 blades, 6S. https://racer.lt/item/fms-70mm-6s-12-blades-ducted-fan-edf-unit-with-2860-1850kv-brushless-inrunner-motor-2300.html (seller's page, read: 240 g, 25.0 V, 64 A, 2.52 kg; no independent test)
- [C4] #1, product page. https://circle-bird-kl6j.squarespace.com/ifbot-x3 (read: 6.2 kg with battery, 1020 x 188 x 180 mm, suction cups. It states 0 to 45 deg and "three movable suckers", and another page of the maker up to 50 deg. Read again on 2026-12-25)
- [C5] #6, catalogue page. https://pdf.directindustry.com/pdf/teinnova-tecai-innova-sl/sr1-solar-panel-cleaning-robot/190945-1165177.html (text of the page read: 20 kg, tracks, 1300 mm, 25 deg)
- [C6] #7, seller's page. https://www.directindustry.com/prod/solarcleano-sarl/product-4568613-2585215.html (archived copy read: 27 kg without brushes). The other mass is from a search summary of https://windowcleaner.com/products/solarcleano-m1 (not opened)
- [C7] NASA Glenn Research Center, Propeller Thrust. https://www.grc.nasa.gov/www/k-12/airplane/propth.html (read)
- [C8] Development and Performance Analysis of a Four-Wheeled Wall Climbing Robot Using Dual EDF-Based Adhesion System, Applied Sciences 16(12), 5931, 2026. https://doi.org/10.3390/app16125931 (passages read)
- [C9] Design and optimization of wall-climbing robot impeller by genetic algorithm based on computational fluid dynamics and Kriging model, Scientific Reports, 2022. https://doi.org/10.1038/s41598-022-13784-z (passages read: chamber 250 x 200 mm, 3543 Pa measured)
- [C10] Theoretical and Simulation Study of Suction Force in Wall-Climbing Cleaning Robots with Negative Pressure Adsorption, Applied Sciences 15(1), 80, 2025. https://www.mdpi.com/2076-3417/15/1/80 (passages read)
- [C11] Design of a Docking Wall-Climbing Robot, International Journal of Advanced Robotic Systems 10(2), 2013. https://doi.org/10.5772/53781 (passages read through a text copy of the page)
- [C12] Design and Control of a Wall Cleaning Robot with Adhesion-Awareness, Symmetry 12(1), 122, 2020. https://doi.org/10.3390/sym12010122 (passages read)
- [C13] Helicopter aerodynamics notes, momentum theory. https://kumar-sumeet.github.io/HeliAeroNotes/Lectures/1_MT/MT.html (read: the power formula for hover)
- [C14] T-MOTOR, MN4014 motor. https://store.tmotor.com/goods.php?id=348 (maker's page, read: 171 g with cables, table of thrust and electric power with propellers of 15, 16 and 17 inches, up to 3360 g. One row for 17 inches is a misprint and we leave it out)
- [C15] CROMSCI, technical data of the Robotics Research Lab. https://rrlab.cs.rptu.de/en/robots/more-robots/cromsci (page read: seven chambers, 80 cm, about 50 kg, 180 L/s for three motors, power from outside)
- [C16] Risk Prediction of a Behavior-based Adhesion Control Network for Online Safety Analysis of Wall-climbing Robots, ICINCO 2012. https://www.scitepress.org/papers/2012/39747/39747.pdf (passages read: 31 runs over deep cracks. We could not tell how many were simulated)
- [C17] A Climbing Robot for Cleaning Glass Surface with Motion Planning and Visual Sensing, book chapter. https://pdfs.semanticscholar.org/20a7/9cd5462d990e149ace76a7d375bbc0df8475.pdf (passages read)
- #11 (7 kg, 600 x 400 x 150 mm, interchangeable tracks): https://www.pv-magazine.com/2025/11/03/french-startup-launches-cleaning-robots-for-solar-pv-shade-structures/ (press article, read)
- #3 (30 kg payload): https://circle-bird-kl6j.squarespace.com/ifbot-uav (product page, read). #17, #18 and #25: `data/raw/catalogue.csv`, with sources in entry 00.
- Forces, limits, water and coverage: entries 02 to 05. Panel and site values: `data/raw/mist_site_panel.csv`.
