# Test plan: slide, brush force, and scratch and wear

These are our lab tests, for the team to print and follow. The reasons are in the notebook: [entry 02](../notebook/entry_02_static_stability_on_inclined_surface.md) for the slide test and [entry 03](../notebook/entry_03_contact_mechanics_and_abrasion.md) for the two brush tests. What we measure on the roof is in [measurement_plan.md](measurement_plan.md).

Numbers marked "our choice" are test settings that we picked. We name no test standard as the basis of these tests, because we have not read one at its source.

**Order:** test 1 and test 2 can run side by side. Test 3 comes after test 2, because it uses the brush forces found there.

## Stay safe

- A module makes voltage whenever light falls on it. We leave its connectors closed. Only a qualified electrician connects a meter (the current reading in test 3).
- Water and electricity: during wet tests all mains devices stand away from the wet area, on a protected socket.
- Glass can break. We wear safety glasses, and closed shoes and gloves when we carry a module, and we carry it with two people.
- Dust contains quartz. We wear a dust mask when we collect, sieve or spread it.
- We keep hair, sleeves and fingers away from the turning brush, and switch it off before we adjust it.

## Test 1: slide test

**Question:** how much static friction does each track rubber have on our glass?

**Formula:** the static friction coefficient is the tangent of the tilt at which the sample starts to slide, $\mu_s = \tan\theta_{slip}$ (entry 02, Step 6).

**What we vary**

- Rubber: Shore A35 or softer, with flat, hexagon and zigzag tread.
- Surface: dry and clean, dusty, and wet.
- Pressure on level glass: 1800, 3600 and 7200 Pa (our choice). For three pads of 900 mm² this needs 0.50, 0.99 and 1.98 kg, holder included.

**What we need:** a spare ASTRO N5 590 W module on a tilting frame that reaches at least 45 deg, an inclinometer, a flat holder with three pads, weights, a spray bottle, a scale, roof dust, clean cloths and a camera.

**Procedure**

1. Fix the module to the frame, with a stop at the lower edge to catch the sample. Check that the glass is level along the row.
2. Zero the inclinometer: read it, turn it by 180 deg and read again. The average of the two sizes removes the zero error.
3. Measure the hardness and the real contact area of each rubber. For the area, press the inked sample on squared paper.
4. Clean the rubber and the glass and let them dry. Always use the same method.
5. Place the holder with its longer side along the slope and the weights low. A tall holder tips instead of sliding, and then the reading is wrong. The height of its centre of mass must stay below the distance to its lower edge divided by the friction coefficient.
6. Wait 30 s, the same time for every run (our choice), because rubber can grip more after resting.
7. Raise the frame slowly and evenly, without jerks. Stop when the sample starts to slide and keeps sliding. Read the angle.
8. Do 5 runs per combination. Move to a fresh strip of glass each time, and mix the order of the rubbers.
9. Do all dry runs first, then dusty, then wet. For dust, weigh what we spread on a marked area and record it in g/m². For wet, spray the same amount before every run and record it.
10. Look at the glass for marks after each rubber, with photos.

**What we record:** date, rubber, tread, hardness, contact area, mass, surface, amount of dust or water, glass temperature, and every single angle.

**How exact is it?** An angle error of 0.5 deg changes the result by about 0.012 near 0.62. That is small compared with the differences between rubbers.

**Pass (proposed):** the **lowest** of the 5 readings, on the worst surface, at 3600 Pa, is at least **0.621**. This is the need at steady speed with no help from the brush. Faster starts and stops need more (entry 02, Step 2).

| Run | Rubber and tread | Surface | Pressure (Pa) | Dust (g/m²) or water (ml) | Angle (deg) | $\tan\theta_{slip}$ | Marks on the glass |
|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |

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
9. Measure the contact width: with the brush stopped, press it at each depth onto inked paper.
10. Read the motor power once with the brush turning in the air. The difference is the power used at the glass.

**What we work out:** the brush friction coefficient $\mu_b = F_b / N_b$, the normal force per metre of brush, the mean contact pressure, and the torque.

**Pass (proposed), fixed before the test**

- Q9 is confirmed if the pull changes sign with the turning direction in every setting, and always acts against the sweep of the bristles.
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

**Samples:** a spare ASTRO N5 590 W module is best, because it has the real coating. We never cut a module, because tempered glass shatters. If we use separate glass, it must be solar glass with an anti-reflective coating, and we note the maker. Each brush gets 3 marked areas for dry and 3 for wet. One area is never brushed. One more area is cleaned by hand, with water and a soft cloth, to show what the cleaning before each inspection does by itself.

**Dust:** we collect it from the panels and the roof next to them, dry it, remove leaves and stones with a sieve, mix it into one batch and keep it closed. We use only this batch, and look at it under the microscope. If we can, we ask a laboratory for its quartz content.

**Passes:** we inspect at 0, 100, 500, 1000 and 2300 passes. One pass means the brush crosses the area once. 2300 passes are about 25 years of cleaning every 4 days. Many coatings in published tests were damaged much earlier, within 10 to 100 cycles, so the early inspections matter most.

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
| **Whole brush setting** | all 3 areas pass every check at 2300 passes | any area fails any check |

A setting that fails late is not useless: we record the passes it survived. The highest force per metre of brush that passes becomes our limit L2 in entry 03.

| Area | Brush | Force per metre (N/m) | Dry or wet | Dust (g/m²) | Passes | New lines by eye | Scratches in photos | Coating gone? | Photo No. |
|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |

## After the tests

1. We save every single reading in `data/raw/`, not only the averages, with the date and the instrument. We do not write people's names.
2. The summary goes into `data/raw/mist_site_panel.csv`: row 68 for the slide test and row 69 for the scratch test.
3. We update entry 02 and entry 03, and add a dated decision that confirms or replaces Q9.
4. We run `python notebook/checks/run_all.py`.
