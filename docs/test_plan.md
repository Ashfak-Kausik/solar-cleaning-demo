# Test plan: eleven lab tests, from track friction to edge sensors

These are our lab tests, for the team to print and follow. The reasons are in the notebook: [entry 02](../notebook/entry_02_static_stability_on_inclined_surface.md) for the slide test, [entry 03](../notebook/entry_03_contact_mechanics_and_abrasion.md) for the two brush tests, [entry 04](../notebook/entry_04_soiling_and_removal.md) for the dust and droppings tests, and [entry 05](../notebook/entry_05_coverage_and_kinematics.md) for the track piece in test 3, part D, and [entry 07](../notebook/entry_07_gap_and_step_crossing.md) for the gap crossing. What we measure on the roof is in [measurement_plan.md](measurement_plan.md).

Numbers marked "our choice" are test settings that we picked. We name no test standard as the basis of these tests, because we have not read one at its source.

**Order:** the dust size estimate (test 4, part A) comes first, because tests 3 and 4 use that dust. Test 1 and test 2 can run side by side. Tests 3 and 4 come after test 2, because they use the brush forces found there. Test 3, part D, needs no brush. It comes after test 1, which picks the rubber. The glass samples for test 4 need up to 7 days outdoors, so we put them out early. Test 5 comes after test 1, because it uses the best rubber, and after test 3, part D, because that test tells us which pressure the glass tolerates. Tests 6 to 10 need parts of the prototype (added 2026-12-25). Test 10 comes before any run without a person at the safety line. Test 11 (added 2026-12-27) needs only the sensors and a module, so it can start early. It must pass before the robot drives near an edge by itself.

## Stay safe

- A module makes voltage whenever light falls on it. We leave its connectors closed. Only a qualified electrician connects a meter (the current reading in test 3).
- Water and electricity: during wet tests all mains devices stand away from the wet area, on a protected socket.
- Glass can break. We wear safety glasses, and closed shoes and gloves when we carry a module, and we carry it with two people.
- Dust contains quartz. We wear a dust mask when we collect, sieve or spread it.
- Bird droppings can carry germs. We wear gloves and a mask, wet dry droppings before we move them, never sweep or scrape them dry outside the test, and wash our hands afterwards. The test 4 tools are not used for anything else.
- We keep hair, sleeves and fingers away from the turning brush, and switch it off before we adjust it.

## Test 1: slide test

**Question:** how much static friction does each track rubber have on our glass?

**Formula:** the static friction coefficient is the tangent of the tilt at which the sample starts to slide, $\mu_s = \tan\theta_{slip}$ (entry 02, Step 6).

**What we vary**

- Rubber: **the real track rubber of the prototype** (added 2026-12-25), and Shore A35 or softer, with flat, hexagon and zigzag tread.
- Surface: dry and clean, dusty, wet, and **wet and dusty together** (added 2026-12-27, Q30).
- Pressure on level glass: 1800, 3600 and 7200 Pa (our choice). These give us our own friction values. We use each value only for tracks at or below its pressure (decision Q15). For three pads of 900 mm² this needs 0.50, 0.99 and 1.98 kg, holder included.

**What we need:** a spare ASTRO N5 590 W module on a tilting frame that reaches at least 45 deg, an inclinometer, a flat holder with three pads, weights, a spray bottle, a scale, roof dust, clean cloths and a camera.

**Procedure**

1. Fix the module to the frame, with a stop at the lower edge to catch the sample. Check that the glass is level along the row.
2. Zero the inclinometer: read it, turn it by 180 deg and read again. The average of the two sizes removes the zero error.
3. Measure the hardness and the real contact area of each rubber. For the area, press the inked sample on squared paper.
4. Clean the rubber and the glass and let them dry. Always use the same method.
5. Place the holder with its longer side along the slope and the weights low. A tall holder tips instead of sliding, and then the reading is wrong. The height of its centre of mass must stay below the distance to its lower edge divided by the friction coefficient.
6. Wait 30 s, the same time for every run (our choice), because rubber can grip more after resting.
7. Raise the frame slowly and evenly, without jerks. Stop when the sample starts to slide and keeps sliding. Read the angle.
8. Do 5 runs per combination of rubber, surface and pressure. Move to a fresh strip of glass each time, and mix the order of the rubbers.
9. Do all dry runs first, then dusty, then wet. For dust, weigh what we spread on a marked area and record it in g/m². For wet, spray the same amount before every run and record it. **Wet and dusty together comes last:** spread the same weighed dust, then spray the same amount of water. Clean the rubber after every run, because the mud sticks to it.
10. **Holding runs at 25 deg,** the rating of the prototype (decision Q26, added 2026-12-25): on clean, dusty, wet, and wet and dusty glass, with the real track rubber, at 3600 Pa and at the pressure that the tracks really have (Q15). Place the sample, wait 60 s and note whether it holds. Do 5 runs per surface. Holding needs a friction above 0.466. That alone is not a pass: the slip angle must show 0.70 or more.
11. **Holding runs at 30 deg,** the top of our tilt range (decision Q19): at 3600 Pa, set the frame to 30 deg, place the sample and wait 60 s (our choice). Note whether it holds. Do 5 runs per rubber and surface. A sample holds if its friction is above 0.577.
12. Look at the glass for marks after each rubber, with photos.

**What we record:** date, rubber, tread, hardness, contact area, mass, surface, amount of dust or water, glass temperature, every single slip angle, and the result of every holding run.

**How exact is it?** An angle error of 0.5 deg changes the result by about 0.012 near 0.62. That is small compared with the differences between rubbers.

**Pass (proposed, decision Q18):** we judge the **lowest** of the 5 readings, on the worst surface, at 3600 Pa, with the need for the brush lifted.

| Lowest reading | Result | What it means |
|---|---|---|
| below 0.621 | fail | It cannot even hold the robot inside our safety factor. |
| 0.621 to below 0.70 | passes the minimum | It holds the robot, but leaves little or nothing for braking. We use it only at a lower speed, or look for a better one. |
| 0.70 or more | **preferred** | It leaves at least about 0.48 m/s² for braking. |

**These values are for 22.5 deg.** At the rated 25 deg, 0.70 is only the minimum (a slip angle of 35.0 deg) and leaves nothing for braking. Keeping 0.48 m/s² there needs 0.78. New pass values for 25 deg are open (note of 2026-12-25 in Q18). Until this test is done, runs of the robot on wet glass need a lower speed or a lower tilt (Q26).

**The same lowest reading also sets the braking limit** $a_{max} = g (\mu_s \cos\theta / n - \sin\theta)$ for our controller (decision Q16; entry 02, Step 2). At 0.621 it is zero, at 0.65 it is 0.17 m/s², at 0.70 it is 0.48 and at 0.76 it is 0.84. So we write down this limit for every rubber that passes, and prefer the rubber with the most room for braking.

**Each rubber gets its own tilt limit.** The pass values above are for the 22.5 deg of MIST. For other tilts we use the lowest slip angle: the rubber works without downforce up to the tilt whose tangent is $\tan\theta_{slip} / n$, with $n$ = 1.5. Above that tilt the robot needs downforce (decision Q20).

<!-- limit start -->
| Lowest slip angle (deg) | Friction | Works without downforce up to (deg) |
|---|---|---|
| 33.0 | 0.65 | 23.4 |
| 35.0 | 0.70 | 25.0 |
| 37.2 | 0.76 | 26.9 |
| 40.9 | 0.866 | 30.0 |
<!-- limit end -->

**Two limits for each rubber (decision Q22, proposed).** We work out this tilt twice: the **wet limit** from the lowest of all wet **and wet-dusty** readings, and the **dry limit** from the lowest of all dry **and dusty** readings. Between the two, the robot cleans dry and wets only droppings. If dusty glass grips less than wet glass, Q22 falls.

Holding at 30 deg in this test does **not** mean that a rubber may work there without downforce. It only shows that the robot would not slide at once if the downforce failed.

**It sets the highest speed downhill too** (entry 05, Step 6). With a reaction time of 0.1 s (assumed), the limits are:

<!-- speed start -->
| Lowest reading | Highest speed if we allow 50 mm for stopping (m/s) | If we allow 100 mm (m/s) |
|---|---|---|
| 0.65 | 0.11 | 0.16 |
| 0.70 | 0.17 | 0.26 |
| 0.76 | 0.21 | 0.33 |
<!-- speed end -->

| Run | Rubber and tread | Surface | Pressure (Pa) | Dust (g/m²) or water (ml) | Slip angle (deg) | $\tan\theta_{slip}$ | Held 60 s at 25 / 30 deg (yes or no) | Marks on the glass |
|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |

## Test 2: brush force test

**Question:** how hard does the brush press ($N_b$) and pull ($F_b$) on the glass, and does the pull change sign with the turning direction?

**What we vary**

- Brush material: silicone foam, soft nylon, microfibre.
- Interference, the depth by which the bristles are pushed in: 2, 5 and 8 mm (our choice).
- Surface: dry and wet.
- Turning direction: both.

That is 3 depths x 2 surfaces x 2 directions = 12 settings per brush, with 5 readings each, so 60 readings per brush.

**What we need:** the brush on its motor in a stiff frame with height adjustment, a glass plate, a low-friction linear slide or rollers under the plate, a scale or load cell under the slide, a spring scale or second load cell for the horizontal force, a tachometer or slow-motion video for the speed, a meter for motor current and voltage, a spray bottle, and paper with washable ink.

**Procedure**

1. Put the glass plate on the slide, and the slide on the scale. Level it. Hold the plate through the horizontal spring scale, so that it cannot run away in either direction.
2. Find the friction of the slide: pull the empty plate slowly in both directions and note the force. This is our zero uncertainty for $F_b$.
3. Measure the brush radius to the bristle tips, and the brush length.
4. Lower the brush until the bristles just touch the glass. This is zero interference. Set the scale to zero.
5. Lower the brush to the first depth. Let it turn at the chosen speed for 10 s.
6. Read the scale for $N_b$ (kg x 9.81) and the spring scale for $F_b$. Note the direction in which the plate is pulled, the speed, and the motor current and voltage.
7. Lift the brush and repeat until there are 5 readings. Then change the direction, then the depth.
8. Do all dry runs first, then wet, with the same amount of water each time.
9. Measure the contact width: with the brush stopped, press it at each depth onto inked paper, without moving it sideways.
10. Read the motor power once with the brush turning in the air. The difference is the power used at the glass.

**Grit check for L8** (decision Q10: the brush sits at the downhill end and sweeps down the slope)

11. Tilt the plate to 22.5 deg, or to the tilt we measured. Mark the brush line, and tape a strip of white paper on the glass on the uphill side, where the tracks would be.
12. Spread weighed dust in the brush path (10 g/m², our choice). Move the brush **up** the slope with the bristles sweeping down (brush trailing), at robot speed. Weigh or photograph the dust on the paper strip.
13. Clean, spread new dust, and move the brush **down** the slope (brush leading). Look for dust that was thrown over the brush to the uphill side.
14. Do steps 12 and 13 three times each, dry and wet. Then do them once with the wrong turning direction, as the fault case.

**What we work out:** the brush friction coefficient $\mu_b = F_b / N_b$, the normal force per metre of brush, the mean contact pressure, and the torque.

**Pass (proposed), fixed before the test**

- Q9 is confirmed if the pull changes sign with the turning direction in every setting, and always acts against the sweep of the bristles.
- **Extra brushes of Q21 (proposed):** repeat the grit check with a short piece of the top-edge brush (concept B), which sweeps towards the tracks, and of a side brush (concept A), which sweeps along the row. Lay the paper strips where the tracks would stand. Same pass rule.
- L8 is confirmed if no dust from the brush lies on the uphill paper strip in any run with the right turning direction. Then Q10 has done its job on grit. If dust is found, we add a guard or change the brush speed, and test again.
- The brush counts as a help for grip only if the lowest $\mu_b$, dry and wet, is above **0.414**. If it is lower, Q9 can still stand because it moves dirt downhill, but we say that it does not help grip.
- A brush setting is allowed only if $N_b$ stays below the limit L3 of entry 03 for the mass of our robot.

| Run | Brush | Depth (mm) | Dry or wet | Bristles sweep (left or right) | $N_b$ (N) | $F_b$ (N) and direction | Speed (rpm) | Current (A), voltage (V) |
|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |

## Test 3: scratch and wear test

**Question:** after how many passes, and at what brush force, does each brush scratch our glass or wear its coating?

**What we vary**

- Brush material: silicone foam (the material of #24 in our catalogue), soft nylon, microfibre.
- Brush force: the lowest and the highest usable setting from test 2.
- Surface: dry with dust, and wet with dust.

**Samples:** a spare ASTRO N5 590 W module is best, because it has the real coating. We never cut a module, because tempered glass shatters. If we use separate glass, it must be solar glass with an anti-reflective coating, and we note the maker. Each brush gets 3 marked areas for dry and 3 for wet **at each of the two brush forces**, so 12 areas per brush. One area is never brushed. One more area is cleaned by hand, with water and a soft cloth, to show what the cleaning before each inspection does by itself.

**Dust:** we collect it from the panels and the roof next to them, dry it, remove leaves and stones with a sieve, mix it into one batch and keep it closed. We use only this batch, and estimate its particle sizes (test 4, part A). If we can, we ask a laboratory for its quartz content.

**Passes:** we inspect at 0, 100, 500, 1000, 2300 and 4600 passes. One pass means the brush crosses the area once. 25 years of cleaning every 4 days are about 2280 cleanings. Where two lanes overlap, the glass gets two passes per cleaning, so we go on to **4600 passes** (decision Q17). The stop at 2300 stands for glass outside the overlap. Many coatings in published tests were damaged much earlier, within 10 to 100 cycles, so the early inspections matter most.

**Procedure**

1. **Write down the pass and fail rule below and sign the date before the first pass.**
2. Clean all areas with water and a soft cloth, and let them dry. Mark them at the edge, never inside.
3. Inspect at 0 passes: microscope or phone macro photos at 5 fixed spots per area, with a lamp from the side and a ruler in the picture.
4. If we can borrow a haze or transmittance meter, measure the separate glass samples (not a module, because no light comes through it).
5. Current reading (Isc, the short-circuit current) by a qualified electrician: see below.
6. Spread the same weighed amount of dust on each area, and record it in g/m². Renew it every 100 passes (our choice). For wet, add the same amount of water each time.
7. Run the brush at the force from test 2, with the same brush speed and travel speed as on the robot. Count the passes with a counter.
8. At each inspection stop: rinse the dust off, clean with a wet soft cloth without pressing, let it dry, and repeat step 3 at the same spots.
9. Stop an area as soon as it fails. Note the number of passes.
10. Look at the brush too: grit that is stuck in it, and worn bristles.
11. Use a new or fully cleaned brush for each area.

**Current reading:** Isc shows whether less light reaches the cells. In a module the cells are connected in series, so brushing a small area says little about the current of the whole module. We therefore read Isc only (a) on a module that was brushed over its full glass area, or (b) on a small solar cell placed under a separate glass sample. We read before and after under the same light, together with an unbrushed reference, and compare the two ratios. We use the temperature coefficient of Isc in the site file (row 39) if the temperature changed.

**Pass and fail (proposed), fixed before the test**

| Check | Pass | Fail |
|---|---|---|
| By eye, lamp from the side | no line that was not there at 0 passes | any new line |
| Microscope or macro photo | no more new scratches than on the hand-cleaned area, and no place where the coating is gone | more scratches, or coating missing anywhere |
| Transmittance or haze, if we have a meter | the change is within the spread of repeated readings on the area never brushed | the change is larger |
| Isc ratio, if we have it | the change against the reference is within the spread of repeated readings | the change is larger |
| **Whole brush setting** | all 3 areas pass every check at 4600 passes | any area fails any check |

A setting that fails late is not useless: we record the passes it survived. One that lasts 2300 passes but not 4600 could still work with less overlap. The highest force per metre of brush that passes becomes our limit L2 in entry 03.

| Area | Brush | Force per metre (N/m) | Dry or wet | Dust (g/m²) | Passes | New lines by eye | Scratches in photos | Coating gone? | Photo No. |
|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |

### Part D: a loaded track piece

The brush test above is the main part of test 3. We call this one part D so that nobody mixes it up with parts A to C of test 4.

**Question:** does a track harm the glass when it rolls over dust that is not brushed yet (decision [Q11](../notebook/decisions.md)), and when it skids by accident? By decision Q14 our tracks never turn on the glass, so a skid is a fault. [Entry 05](../notebook/entry_05_coverage_and_kinematics.md), Step 3, gives its size.

**What we vary**

- Rubber: the best one or two from test 1.
- Pressure: **3600 Pa and 7200 Pa**. The first is limit L4, the highest pressure under our example tracks at every robot mass (entry 03). The second is twice that, for peaks under road wheels and for faults (our choice). Test 1 uses the same two values.
- Movement: *rolled*, or *dragged* over 10, 40 or 110 mm (our choice). In entry 05, one 90 deg turn would slide over the glass by 27 to 63 mm on average, and by 66 to 149 mm at the worst spot, depending on the track width.
- Surface: dry with dust, and wet with dust, with the dust batch and the amounts of the brush test.

For each rubber, with 3 repeats, that is 2 pressures x 2 surfaces x 3 = 12 rolled areas, and 2 pressures x 3 distances x 2 surfaces x 3 = 36 drag marks. All of them lie on the same kind of glass as the brush areas, next to one area that is never touched and one that is only cleaned by hand.

**What we need:** as for the brush test, and a flat track piece of 100 x 50 mm on a stiff holder, weights, a guide rail, and a spring scale for the drag force. On level glass, 5000 mm² of rubber needs **1.83 kg** for 3600 Pa and **3.67 kg** for 7200 Pa, holder included. For a tread, we use the area that really touches (test 1, step 3) and change the mass to match.

**Procedure**

1. **Write down the pass rule below and sign the date before the first pass.** Do part D after test 1 and after the dust estimate (test 4, part A).
2. Clean, mark and inspect all areas at 0 passes, exactly as in the brush test.
3. Spread the weighed dust. Renew it every 100 rolled passes, and before every new drag mark.
4. **Rolled:** push a short loaded track loop along the rail without slipping. If we do not have a loop yet, set the loaded piece down and lift it straight up again, because that is what a rolling track does to the glass (entry 03, Step 4). Record which of the two we used. Inspect at 100, 500, 1000, 2300 and 4600 passes. Each cleaning rolls twice over the same strip, once down and once back up, so 4600 passes stand for 25 years here too.
   **Touch-down (Q21, proposed):** also set the loaded piece straight down and lift it 100 times on one mark, as the crossed tracks would do. Film it from the side: any sideways slip counts as a drag.
5. **Dragged:** set the loaded piece down and pull it sideways over the chosen distance with the spring scale. Record the force. Lift it, bring it back through the air, and repeat on the same mark. Inspect after 1, 10 and 100 drags.
6. Inspect like the brush areas: rinse, clean with a wet soft cloth without pressing, let it dry, then lamp from the side and microscope or macro photos at the same spots.
7. Look at the rubber too: grit that is pressed into it.

**Pass (proposed), fixed before the test:** the checks "by eye" and "microscope or macro photo" of the brush test, in all 3 repeats.

| Result | What it means |
|---|---|
| Rolled passes at 4600 passes, dry and wet, at both pressures | Rolling over unbrushed dust does not harm the glass. The reason for Q11 that concerns scratches falls away, and we look at the faster lane order again. |
| Rolled fails | Q11 stands. We must also protect the strip at the upper edge, where the tracks still roll on dust. |
| Dragged fails at any distance | One accidental skid can already harm the glass. We record the shortest distance and the fewest drags that left a mark, and the robot must report every skid. |
| Dragged passes at 110 mm and 100 drags, dry and wet, at both pressures | A single accidental skid is not a disaster. Limit L1 and Q14 stay all the same: the tracks never turn on the glass. |

The drag force divided by the load also gives the sideways friction coefficient, which is NULL in entry 05.

| Area | Rubber | Pressure (Pa) | Rolled (loop, or set down and lifted) or dragged (mm) | Dry or wet | Dust (g/m²) | Passes or drags | Drag force (N) | New lines by eye | Scratches in photos | Coating gone? | Photo No. |
|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |

## Test 4: droppings removal test

**Question:** how long must a bird dropping soak, how much water does it need, and how short can the brushing be, so that nothing is left on the glass? We also need to know our dust, so part A comes first.

### Part A: what is our dust made of?

1. Mark a known area of dirty glass, for example 0.25 m². Collect all its dust with a soft brush into a closed bag. Weigh it on a scale that reads 0.01 g. Mass divided by area is the dust density in g/m². Do this at 3 places: upper, middle and lower edge of a module.
2. Collect more dust the same way for the batch of tests 3 and 4. Dry it and take out leaves and stones.
3. **Sieve**, if we can borrow a set: weigh what stays on each sieve (for example 250, 125 and 63 micrometres), and what falls through.
4. **Microscope**, for the fine part: spread a little dust on a glass slide, photograph it next to a scale, and measure the width of at least 200 particles. Sort them into below 10, 10 to 20, 20 to 50, 50 to 100 and above 100 micrometres.
5. Report the sieve result as a share of the **mass** and the microscope result as a share of the **number** of particles. The two are not the same, so we never mix them.

| Sample | Place on the module | Area (m²) | Mass (g) | Dust (g/m²) | Days since the last cleaning or rain | Sizes, by mass or by number |
|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |

### Part B: droppings

**What we vary**

- Age outdoors: 1, 3 and 7 days.
- Soak time: 1, 5 and 15 minutes (our choice), and no water at all as a control.

That is 3 ages x 4 treatments x 3 repeats = 36 droppings.

**What we need:** glass samples (solar glass with an anti-reflective coating if we can get it, and we note the maker), a frame at 22.5 deg, real droppings from the roof or from places with many birds, a spoon, a syringe or pipette (ml), a kitchen timer, a scale, a plastic strip that is softer than glass, a spring scale, the brush of test 2 at its **lowest usable setting**, a lamp, a camera, and a microscope if possible.

**Procedure**

1. **Write down the pass rule below and sign the date before the first run.**
2. Collect fresh droppings. Mix them, and put about the same mass on each spot (record it, in g). Mark each spot by number at the edge of the glass.
3. Put the samples outdoors at 22.5 deg for 1, 3 or 7 days. Record rain, dew in the morning, and the temperature and humidity if we can. If it rains on a sample, we note it and do not throw the result away.
4. Photograph each spot next to a ruler. Measure its area in cm².
5. **Wet** the spot with a measured amount of water. Start with 0.5 ml per cm² of dropping, which is a layer 5 mm deep. Much of it will run off, so we record what we used. If the spot dries during the soak, add water and record that too.
6. **Softening:** every minute, pull the plastic strip across a small corner of the dropping with the spring scale. The dropping counts as soft when the strip goes through it to the glass at half of the dry pull or less (our choice). Record the time.
7. At the end of the soak time, **brush** in steps of 1 s, with the brush turning at robot speed and sweeping down the slope. After each step, lift the brush and look. Stop when nothing is left, or after 10 s.
8. Rinse with a measured amount of water, let it dry, and photograph again with the lamp from the side.
9. Look for **residue** (a film or crust that is left) and for a **mark** (a dull or etched spot that stays after cleaning by hand with water and a soft cloth).
10. Do the controls without water last, on their own glass, because dry droppings may scratch it. Clean the brush after every spot.

**What we work out:** soak time to softening, water used per dropping and per cm², brush time to full removal, and the same brush time counted in passes (entry 04, Step 2).

**Pass (proposed), fixed before the test**

| Check | Pass | Fail |
|---|---|---|
| Removal | nothing left by eye and in the photo, in all 3 repeats | anything left in one repeat |
| Brush time | shorter than the limit L7 from test 3 | longer |
| Glass | no mark after cleaning by hand, and no new scratch under the lamp | any mark or scratch |

The shortest soak time that passes for 7 days of age becomes our first value for the robot. If no soak time passes, plain water and a soft brush are not enough, and we must rethink the method. We try no cleaning agent before the maker tells us what the coating allows.

| Spot | Age (days) | Rain or dew? | Area (cm²) | Soak time (min) | Soft after (min) | Water for soaking (ml) | Brush time (s) | Water for rinsing (ml) | Residue? | Mark or scratch? | Photo No. |
|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |

### Part C: one pass on dust, dry and wet

This small part gives the dust numbers for our choice between dry and wet cleaning.

1. Spread weighed dust from part A on glass samples (10 g/m², our choice). Test half of them the same day. Leave the other half outdoors for 7 days, so that dew can cement the dust.
2. Brush once at the lowest usable setting: 3 samples dry and 3 wet for each half, so 12 samples. For wet, use 0.5 L/m² and record it.
3. Collect and weigh the dust that is left. The removal efficiency is 1 minus the mass left divided by the mass before.

| Sample | Fresh or 7 days | Dry or wet | Dust before (g/m²) | Dust after (g/m²) | Removal efficiency | Water (L/m²) |
|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |

## Test 5: gap and step crossing

**Question:** does a loaded track cross a real 50.8 mm gap between two modules without dropping in, slipping or leaving marks, at 22.5 and 30 deg, flat and over steps? The reasons are in [entry 07](../notebook/entry_07_gap_and_step_crossing.md).

**What we vary** (our choice)

- Direction: **up and down the slope** (the main tracks over the slope gap), and **sideways** (the crossed tracks over the row gap).
- Tilt: 22.5 and 30 deg.
- Step at the far module: 0, 5, 10 and 15 mm higher.
- Surface: dry and clean, dusty, and wet. We do all steps dry and clean first. We then repeat only the highest step that passed.

That is 2 directions x 2 tilts x 4 steps = 16 settings dry, with 5 runs each, so 80 runs. The dusty and wet repeats add 2 directions x 2 tilts x 2 surfaces x 5 = 40 runs.

**What we need:** **two** spare modules with their frames (how many we have is NULL, site file row 67), the tilting frame of test 1, widened so that it carries both, spacers of 50.8 mm, shims of 5, 10 and 15 mm, a loaded track piece on a guide with a winch, or the first prototype chassis, a safety rope, a spring scale or load cell, a camera on a tripod, a ruler with mm marks fixed beside the gap, feeler gauges, and washable ink.

**For the prototype (added 2026-12-25)** we also test 25 deg, and track pieces of 300 mm (main) and 220 mm (crossed). Entry 07 expects high pressure peaks there. The crossed piece crosses the 50.8 mm row gap. The main piece crosses the slope gap: we use the width measured on the roof, or 20 and 60 mm until we have it. We also test a main piece of 450 mm (Q15, proposed). **Changed 2026-12-27 (Q30):** the track pieces are now 350 mm (main) and 190 mm (crossed), instead of 300, 220 and 450 mm. **The track pieces of the old concepts:** contact length 400 mm for the main tracks. For the crossed tracks we use 244 mm (the lightest concept A) and, if the rig is wide enough, 657 mm (the heavy concept B). Road wheels are 60 mm apart, and one end is a 9 deg ramp. **For the main piece of the prototype they are 75 mm apart, as in the 3D model (changed 2026-12-27, Q30):** five wheels over 300 mm. We use the ink print of step 4 to see whether the belt really carries load over the full 350 mm, on flat glass too. The load gives 3600 Pa at the highest point on flat glass. The load must sit 100 mm above the glass, as on our example robot, because its height moves the pressure.

**Procedure**

1. **Write down the pass rule below and sign the date before the first run.** Lock the frame, and hang the chassis on the safety rope. Nobody stands below it.
2. Measure and write down the real gap, lip height, frame face width and height mismatch of the rig.
3. Clean, mark and photograph the glass and the frames on both sides of the gap, as in test 3.
4. Put paper with washable ink over both edges for one slow run at 0 mm step. The print shows which part of the track touches glass, and which part touches only the frame.
5. Measure the friction of the track on the **frame** alone: rest the sample on a frame bar and raise it as in test 1. This value is NULL everywhere in our notebook.
6. Drive or pull the track over the gap at 0.05 m/s, then at 0.2 m/s. Film from the side.
7. **Slip:** compare the turn of the track (marks on the belt, or an encoder) with the distance on the ruler. For a pulled piece, record the force instead, and film any jump.
8. **Dip:** read from the film how far the belt and the end wheel go below the glass surface, in mm.
9. Stop once with the end of the track over the gap for 10 s, then move on. This is a fault case. Record if it slides.
10. For the sideways direction, also lower the track piece straight onto the middle of the gap and lift it, 20 times. Concept A does this in its middle lane.
11. After every setting, look at the glass, the frame edges and the rubber, with the lamp from the side and macro photos.
12. Repeat the 5 mm step with a **round end wheel of 40 mm radius** in place of the ramp. Entry 07 expects it to slip going up the slope.

At 30 deg the track may slide without downforce. We then add the missing push with weights that pull at right angles to the glass over a pulley, and record it.

**Pass (proposed), fixed before the test**

| Check | Pass | Fail |
|---|---|---|
| Dropping in | the track lands on the far module in all 5 runs | it drops in, or tips, once |
| Slip | at most 2 mm per crossing (our choice), and never a slide | more, or any slide |
| Dip | at most 2 mm (our choice) | more |
| Marks | no new line on glass or frame by eye and in the photos, and no metal showing through the anodised layer | any |

| Result | What it means |
|---|---|
| All steps pass with the ramp | Entry 07 holds, and entry 08 sizes the tracks with it. |
| Flat gap passes, steps fail | We need a longer ramp, more friction or more downforce. The real mismatch on our roof decides how serious this is. |
| Sideways 244 mm fails, 657 mm passes | Concept A drops out or needs a wider gauge, and B stays (Q21). |
| Marks on the frame only | The track slipped on the edge. We make the ramp flatter and test again. |

| Run | Direction | Tilt (deg) | Step (mm) | Surface | Track length (mm) and end | Speed (m/s) | Added push (N) | Slip (mm) | Dip (mm) | Slid or dropped? | Marks on glass or frame | Photo No. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |

## Tests of the prototype (added 2026-12-25)

Tests 6 to 10 are for the main concept (Q23): a tracked robot with two brush units, a hose and crossed tracks. **No run on a slope until safety findings 1 to 6 of the [status review](status_review_2026-12-25.md) are closed, and no power until finding 7 is closed.** Every pass value is proposed. We fix it and sign the date before the first run. Unless we say otherwise, the frame stands at 22.5 and 25 deg, and we do 5 runs per setting (our choice). **The chassis always hangs on the safety line, and nobody stands below it.**

## Test 6: brush force on droppings and scratches

**Question:** is the force of the real brush unit enough for droppings, and still harmless to the glass? The 3D model gives only about 4 to 6 N per brush (estimate, Q28).

**This test does not replace tests 2, 3 and 4.** They use brush samples. This one uses the real unit with its hood, spring float and sprinkler.

1. Set the unit on a load cell plate and read the brush force at the middle and at both ends of the float (about 10 mm).
2. Use droppings aged 1, 3 and 7 days (test 4, part B). Soak them for the time found in test 4. Then brush at the lowest, middle and highest spring setting.
3. Count the passes until the spot is gone, or stop at the limit from test 3.
4. Repeat each setting on a marked area with our roof dust, dry and wet, for the same number of passes. Inspect it as in test 3.

**Pass:** a soaked dropping goes at a force that leaves no mark. **If both cannot be met,** we soak longer or change the brush. We do not press harder.

| Run | Spring setting | Brush force (N) | Age (days) | Soak time (min) | Passes | What is left | Marks, photo No. |
|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |

## Test 7: dust exit from the hood

**Question:** does the dust leave the front hood downhill, and does any reach the tracks? It also shows whether the back brush may work on the top strip (Q29, proposed).

1. Clean the glass and the tracks. Put strips of clear sticky tape in the track paths and under the open side of the hood, and weigh them before and after.
2. Spread 10 g/m² of roof dust. Drive one lane down and one lane up, dry.
3. Do this with the back brush lifted, then lowered and turning, then with it removed. Repeat with the front hood closed, as a control.
4. Film from the side. Weigh the dust left inside each hood, and look at the skirt for grit.

**Pass:** no more dust in the track paths than in a run without any brush (limit L8), and no heap left inside the hood.

| Run | Back brush | Hood open or closed | Dust in track paths (g) | Dust in hood (g) | Dust left on glass (g/m²) | Photo No. |
|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |

## Test 8: hose drag

**Question:** how hard does the hose pull on the robot? We only have estimates: a full hose of 14 mm outside and 9 mm inside weighs about 0.18 kg/m (Q30). The older estimate was 0.5 kg/m for a 3/4 in hose.

1. Weigh 5 m of hose, empty and full.
2. Lay the hose down the slope, as on the roof. Pull its end up the glass with a spring scale at 0.2 m/s, and then sideways along the row. Read the force at the start and while it moves.
3. Test four cases: **empty and full, each with the valve open and closed.** "Empty, valve open" means that the water is shut at the tap.
4. Pull it over a module edge and a gap too. Look for marks on the glass and for places where it catches.
5. Open and close the valve ten times at the real water pressure. Check that it shuts when we cut the power, and look for drips. Read the flow in L/min.

Water and mains power stay apart, as in "Stay safe".

**Pass:** the pull of the hose, put into entry 02, leaves the safety factor at 1.5 or more with the friction from test 1.

| Run | Hose empty or full | Valve | Tilt (deg) | Direction | Pull at the start (N) | Pull while moving (N) | Flow (L/min) | Notes |
|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |

## Test 9: lane change on crossed tracks

**Question:** can the robot lower its crossed tracks, move sideways over the gap and the frame lip, and lower itself again, without sliding, turning or leaving marks?

This is test 5 with the real chassis. It uses the crossed tracks of 190 mm, or their larger successor (Q30), a real gap of 50.8 mm, and lips of 0, 3 and 6 mm made with shims. The model needs a lip under about 6 mm (estimate).

1. Put pressure film or ink paper under both track sets and record the contact area.
2. Lower the crossed tracks, wait 10 s, lift the main tracks, move one lane sideways, and set down. Do this on plain glass first, then over the gap, then over the gap with a lip.
3. Measure how far the robot slides down the slope, and how much its heading changes.
4. Do it dry, dusty and wet.

**Pass:** at most 2 mm down the slope (our choice), heading change at most 0.5 deg (our choice), no contact of the lifted parts, no marks, and a highest pressure at or below the limit from test 3, part D.

| Run | Surface | Lip (mm) | Over the gap? | Slid down (mm) | Heading change (deg) | Highest pressure (Pa) | Marks, photo No. |
|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |

## Test 10: holding when the power is cut

**Question:** does the robot stay where it is when it stops, or when the power fails? The 3D model of 2026-12-25 had no brake. Since 2026-12-27 it has a spring-applied holding brake in each track motor (Q30). **The brake cannot hold the robot until the drive sprocket locks to the motor shaft,** so we fix that before this test.

1. Tie the robot to a *self-retracting* safety line (a line that winds itself up and stays tight). A fixed line goes slack and lets the robot fall before it catches.
2. At 22.5, 25 and 30 deg, stop the robot by command and wait 60 s. Then cut the battery power and wait 60 s.
3. Cut the power while it drives down at 0.1 and 0.2 m/s, while the brushes turn, and in the middle of a lane change.
4. Repeat on dusty and wet glass, and with the full hose connected.
5. Check each time that both water valves shut, and that both brushes stay lifted or come up when the power fails (decision Q12).

**Pass at 22.5 and 25 deg:** no movement in 60 s after standing. After a power cut while driving it stops within the distance of entry 05 and stays. **30 deg is for information only** (Q26).

| Run | Tilt (deg) | Surface | What we cut, and when | Rolled or slid (mm) | Stayed 60 s? | Valve shut? | Notes |
|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |

## Test 11: edge sensors on real glass (added 2026-12-27)

**Question:** which sensor sees the edge of a real panel reliably, *ultrasonic* (sound) or *time-of-flight* (light)? Clean glass can reflect light away from the sensor, and then glass can look like an edge. The other fault is worse: an edge that looks like glass.

**What we vary** (our choice)

- Sensor: ultrasonic and time-of-flight.
- Surface: dry and clean, dusty, wet, and wet and dusty together.
- Light: direct sun and shade.
- Place: over the middle of the glass, over the frame, over a gap of 50.8 mm, and past the outer edge.

That is 2 sensors x 4 surfaces x 2 lights x 4 places = 64 settings, with 100 readings each, so 6400 readings. The controller logs them.

**What we need:** a real module with its frame, a second module or a frame bar for the gap, both sensors on one holder at the height and angle of the 3D model, the controller, a spray bottle, roof dust and a ruler. Past the edge there must be a free drop like on the roof. That height is NULL (site file rows 47 and 48), so we use 0.5 m until it is measured.

1. **Write down the pass rule below and sign the date before the first run.**
2. Record 100 readings at every setting, with the holder still.
3. Move the holder over the outer edge at 0.1 and 0.2 m/s, 20 times each for every sensor and surface. Record how far past the edge the sensor is when it reports it.
4. Run both sensors at the same time once, and all six at the end, to see whether they disturb each other.
5. Put drops of water and dust on the sensor itself, and repeat step 2 at the edge.

**Pass (proposed):** past the edge, no reading says "glass". On the glass, at most 1 reading in 100 says "edge". The delay in step 3 fits into the stopping distance of entry 07. **If both pass,** we take the one with fewer false alarms. **If none passes,** we test both types together.

| Run | Sensor | Surface | Light | Place | Speed (m/s) | Readings "glass" | Readings "edge" | No reading | Delay past the edge (mm) |
|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |

## After the tests

1. We save every single reading in `data/raw/`, not only the averages, with the date and the instrument. We do not write people's names.
2. The summary goes into `data/raw/mist_site_panel.csv`: row 68 for the slide test and row 69 for the scratch test. All other results get new rows.
3. We update entries 02 to 07, and add a dated decision that confirms or replaces Q9 to Q18 and Q20 to Q30 where the results touch them.
4. We run `python notebook/checks/run_all.py`.
