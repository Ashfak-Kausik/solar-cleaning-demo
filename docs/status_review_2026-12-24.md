# Status review, 24 December 2026

> **Superseded in part on 25 December 2026.** A design review changed our main concept (Q23). See the [status review of 25 December](status_review_2026-12-25.md). What this page says about concepts A and B, tilt rating, water and downforce is history. The rest still holds.

For our team and our supervisors, built only from this repository. "E02" is notebook entry 02, "row 18" is a row of `data/raw/mist_site_panel.csv`, "#16" is an example in our catalogue. NULL means not known yet. Updated the same day, after we fixed the findings of section 9, and on 25 December with E07, Q22 and the downforce comparison.

**In short:** eight of eleven planned entries are written, and nothing has been tested yet. Our main brush alone covers only 88.5% of the glass, so every concept needs an extra brush or pass for the upper edge. We propose a module-width robot first and a narrow one second (Q21). On 30 deg panels, holding on by fans would take kilowatts, so we propose to clean steep panels dry (Q22). The coating of our glass is unknown. The roof visit, a letter to the maker and the slide test come next.

## 1. The project

- **Goal:** a robot that cleans the rooftop solar panels at MIST, Dhaka, on its own.
- **Phase 1 (now):** a person places the cleaner and takes it away. **Phase 2 (later):** a UAV (drone) does this.
- **Target:** one block of 2 x 2 modules (ASTRO N5 590 W), 10.33 m², tilt 22.5 deg, about 50.8 mm between columns.
- **Done means:** full coverage, no damage to glass or coating, no falling, in one run on one battery charge and one water fill.

## 2. What we have built, in order

| What | File |
|---|---|
| 3D demo of both phases (illustration, not a simulation) | `index.html` |
| Catalogue, 31 examples | `data/raw/catalogue.csv` |
| Site and panel file, 69 rows in five purpose sections | `data/raw/mist_site_panel.csv` |
| Glossary | `docs/glossary.md` |
| Notebook, E00 to E07, and decisions Q1 to Q22 | `notebook/` |
| Measurement plan, 28 items | `docs/measurement_plan.md` |
| Test plan, 5 lab tests | `docs/test_plan.md` |

## 3. How we work

- **Rules:** every entry states its assumptions, gives a source for each number or marks it "assumed", and lists what is open. Unknown values stay NULL.
- **Checks:** scripts recompute the numbers (491 claims, all pass). `notebook/checks/mutation_test.py` plants one error per entry in a copy of the repo, and all eight are caught. Checks prove arithmetic, not judgement. No entry is "audited" by a second person yet.
- **Sources:** each states how much we read. "Abstract only" means we know the claim but not the method, so it may guide us but not settle a design value.
- **Master data:** the two files in `data/raw/`, edited only there (Q5).

## 4. What we found

| Entry | Key results |
|---|---|
| **E00** Reference designs | No example does our whole job. Best sources: #15 for drive (3.85 of 5) and grip (4.30), #14 and #24 for the brush (3.75 each). **Nine gaps**, for example droppings on 2.0 mm glass, and 50 mm gaps at 22.5 deg. |
| **E01** Site and panel | The block is 2318.8 mm wide and 4556 mm long, plus the unknown slope gap. 38.3% of the weight pulls down the slope. **The tilt is not measured:** 1 deg more raises that pull by about 4.2%. |
| **E02** Stability | The tracks need a friction coefficient of **0.621** (safety factor 1.5), with the brush lifted. Friction above that sets how hard we may brake: 0.84 m/s² at 0.76, nothing at 0.621. So test 1 prefers 0.70, which leaves 0.48 m/s² (Q18). Our best wet value is 0.76, on other glass. **At 30 deg, the top of our range (Q19), we need 0.866,** so downforce must help: 24 to 57 N for 20 kg at friction 0.76 to 0.65. Dry and clean, the hexagon tread (0.85) works up to 29.5 deg without it, but nobody has measured dusty glass. **Weight does not add grip:** at four times the pressure, wet friction fell from 0.58 to 0.40 (#16). |
| **E03** Contact and abrasion | A 20 kg robot presses with 1.9% of the module's safe load. **Sliding grit is the danger:** About 2 mm of skid wears like one gentle brush pass, at any of our example masses. Tracks of 253, 518 and 816 cm² keep 6.2, 12.7 and 20 kg at 3600 Pa. Some published coatings were damaged within 10 to 100 cycles; we need 1520 to 2280 cleanings in 25 years, and up to about 4600 passes where lanes overlap. |
| **E04** Soiling | A 20 micrometre grain is held by about 6200 times its weight. **Droppings need soaking, not force:** each second of brushing on one spot costs 4.6 passes of wear. Washing the block needs 5.2 to 20.7 kg of water; wetting ten droppings needs 0.25 L. |
| **E05** Coverage | With the brush at the downhill end (Q10), the top **528 mm** stay unbrushed: **88.5%** of the glass. Four additions reach 100% in our calculation, one of them a short top-edge brush that also reaches the corners. Tracks always slide in a turn, 157 mm on average per 90 deg. Each spot of glass feels 27, 46 and 63 mm of it at 6.2, 12.7 and 20 kg, which wears like 15, 26 and 35 gentle brush passes. It grows with mass because our heavier examples have wider tracks, which stay longer over the same spot; the pressure is the same. |
| **E06** Concepts | Three robots reach 100% in the simulation without turning on the glass: **B** (module width) in 72 s, **A** (narrow) in 198 s, **C** (turntable) in 223 s. The sideways mechanism fits under B at every mass, under A below about 15 kg, and not under C. B allows only 0.7 deg of heading difference between lanes, A 2.4. At 30 deg, small fans draw about 0.3 to 4.9 kW, and two larger propellers about 0.07 to 3.6 kW. Suction would lose two of four chambers at our row gap. Masses are estimates. |
| **E07** Gaps and steps | A 400 mm track bridges every gap up to 60 mm (293 mm is enough). **Pressure is the limit:** it rises from 3600 to about 6300 Pa while crossing, and to about 10,000 Pa under the short crossed tracks of a light A. B meets 3600 Pa with wider tracks, A with its example gauge does not. A step up the slope needs a flat ramp of 9 deg and a friction of 0.76 at MIST; at 30 deg it needs 0.331 instead of 0.121 of the weight as downforce. |

## 5. Decisions

| No. | Decision | Status | What would settle it |
|---|---|---|---|
| Q1 | The notebook is the single source of truth | decided, part replaced by Q5 | |
| Q2 | Phase 1 target is one 2 x 2 block | decided | |
| Q3 | Design with parameters; MIST is the first case | decided | |
| Q4 | Weights for scoring examples | decided, can be revised | |
| Q5 | Master data lives in this repo | decided | |
| Q6 | Coordinate frames | decided | |
| Q7 | Range of panels: module size, gaps, lip, height mismatch | **open**, tilt part replaced by Q19 | roof visit, other datasheets |
| Q8 | Safety factor 1.5; no added weight for grip | decided, brush-sign part replaced by Q9 | |
| Q9 | Bristles sweep down the slope | **proposed**, motor-reversal part replaced by Q10 | test 2 |
| Q10 | Brush at the downhill end; robot reverses, never turns around | **proposed** | test 2; a way to change lanes and reach the upper edge |
| Q11 | Brush each lane from the top down; start at an upper corner | **proposed**, "lifted or stopped" replaced by Q12 | test 3 part D; upper edge height (row 48) |
| Q12 | Brush lifted off the glass when not cleaning | **proposed** | a lifting mechanism on the test rig; test 2 |
| Q13 | Only a full-length second uphill brush is ruled out; a short top-edge brush stays an option | **proposed**, extended for concept B by Q21 | grit check in test 2 |
| Q14 | Tracks never turn on the glass, at any friction | **proposed** | crossed tracks (Q21) on a prototype; test 3 part D |
| Q15 | Track area follows the robot mass; friction values only at or below their measured pressure | **proposed** | robot mass (E06 gives estimates only); test 1 |
| Q16 | Speeding up and braking limited by measured friction | **proposed** | test 1 |
| Q17 | Coverage counted over the glass; passes counted with overlap | **proposed** | frame face width (row 19); test 3 |
| Q18 | Test 1: minimum friction 0.621, preferred 0.70; the measured friction sets the highest speed downhill | **proposed** | test 1; braking test; allowed stopping distance (E10) |
| Q19 | Panel tilts from 0 to 30 deg. Checked year-round optimum for Dhaka: 20.8 to 30 deg; 35 deg is a possible later stretch goal, not decided | decided | PVGIS check after 4 January |
| Q20 | Downforce is required above the tilt where friction alone runs out; the robot measures the tilt itself | **proposed**, narrowed by Q22 for dry cleaning | test 1; source, size and energy (E08, E09) |
| Q21 | Carry on with concept B (module width) first and A (narrow) second. E07 lowers the mass limit of A from about 15 to about 11 kg, and only if short pressure peaks are allowed. Fans are only a working assumption | **proposed** | tests 1, 2, 3 part D and 5; row gap (row 45); downforce power (E09); heading within 0.7 deg (E10, prototype) |
| Q22 | Above the wet-friction limit the robot cleans dry and wets only droppings; downforce only above the dry limit or as a fallback | **proposed** | test 1 with dusty glass; tests 3 and 4 |

**Open, without a number yet:** dry or wet cleaning (tests 1, 3, 4), lane direction. The sideways mechanism and the upper edge option are now proposed (Q21). The source of downforce is open: small fans, larger propellers or suction with several chambers (E06).

## 6. Proposed design limits (E03)

| Limit | Meaning | Status |
|---|---|---|
| L1 | Tracks roll, never skid, and never turn on the glass | proposed, tightened by Q14; crossed tracks proposed (Q21); test 1, test 3 part D |
| L2 | Brush force per metre below what passes the scratch test | proposed; value NULL, test 3 |
| L3 | Brush cannot make the robot slide | proposed; 4.0 to 23.7 N in our examples; tests 1, 2 |
| L4 | Highest track pressure at most 3600 Pa | proposed; our example tracks meet it on flat glass for every mass (Q15), but not while they cross a gap (E07); test 3 part D, test 5 |
| L5 | Glass stress well below its strength | proposed; strength NULL, maker |
| L6 | No hard part can touch the glass | proposed; test rig |
| L7 | Limited brush time on one spot | proposed; value NULL, test 3 |
| L8 | No brushed grit reaches the tracks | addressed by Q10, to be confirmed in test 2 |

## 7. What we still do not know

| Settled by | Site file (row) | Entries: assumed or NULL |
|---|---|---|
| **Roof visit** | tilt (42, stated only), row gap (45, approximate), slope gap (46), frame lip and face (18, 19), height mismatch (51), edge heights (47, 48), aisle (50), glass temperature (30), layout and clamps (43, 49), soiling loss (58) | slope gap 20 mm; frame face 10 mm; level rows |
| **Lab, measured** | frame profile (17), mounting holes (20), spare modules (67) | |
| **Test 1** | track friction (68) | 0.76 until then |
| **Test 2** | | brush force and friction (0.5), brush reaction (0.05 and 0.1 of the weight), interference 5 mm, contact width 43.6 mm |
| **Test 3** | scratch result (69) | L2 and L7 values, wear coefficient; part D: sideways friction (0.76), harm from rolling on dust |
| **Test 5** | | friction of rubber on the frame (NULL), slip and dip at the gap, what the frame edge tolerates; needs two spare modules (row 67) |
| **Test 4** | | dust sizes and amount; soak time, water, brush time and tries per dropping |
| **Maker** | glass type and coating (15) | glass strength and its safety factor |
| **Our own design** (E08 to E10) | | robot mass; track length 400 mm (width follows the mass), gauge 300 mm, centre of mass 100 mm high; brush 600 mm long, radius 50 mm, offset 100 mm; margin and overlap 50 mm; speed 0.2 m/s; for concept B, brush 1185 mm and gauge 800 mm |
| **First prototype** | | reaction time 0.1 s (braking now follows from test 1); time for a change of mechanism; how straight the robot drives |

E03 also assumes a glass stiffness of 70 GPa and two comparison loads. No entry uses the other NULL rows yet (6, 12, 41, 44, and 52 to 54).

## 8. Biggest risks to Phase 1

The ranking is our judgement.

| Rank | Risk | Evidence | How we reduce it |
|---|---|---|---|
| 1 | **We wear or scratch the coating** | Coating unknown (row 15). Some published coatings were damaged within 10 to 100 cycles; we need up to about 4600 passes where lanes overlap (E03). | Ask the maker. Test 3 before choosing a brush. Soft brush, low force, no skids. |
| 2 | **Downforce on steep panels takes too much power** | At 30 deg small fans draw about 0.3 to 4.9 kW. One hour of cleaning would take 0.25 to 4.9 kWh, far beyond a battery robot (E06). Steps need even more push (E07). MIST at 22.5 deg needs none to hold. | Clean dry above the wet limit (Q22). Better rubber, lighter robot, larger propellers or suction with several chambers. Test 1 on dusty glass, budget in E09. |
| 3 | **We miss full coverage** | 88.5% with Q10, and two tracks cannot change lanes without sliding (E05). | E06 plans reach 100% on paper with crossed tracks and an extra brush (Q21). Prototype, then test 2 for grit. |
| 4 | **We slide on wet or dusty glass** | At MIST we need 0.621 and prefer 0.70; at 30 deg we need 0.866. Wet values are 0.76 (#16) and 0.5275 (#15); none for dusty glass (E02). | Test 1. More contact area, softer rubber, better tread. Downforce above 23.4 to 26.9 deg, depending on the rubber (Q20). If it fails at 30 deg, the safety factor falls to 1.13 to 1.32. |
| 5 | **We drive off an edge or stick at a gap** | 44 mm to stop at 0.2 m/s with friction 0.76, but 135 mm at 0.65, and no safe braking at 0.621 (E05). If we allow 50 mm, the highest speed is 0.21, 0.17 and 0.11 m/s at 0.76, 0.70 and 0.65. Lip and mismatch NULL. No reference shows our gap at our tilt (E00). On paper the tracks bridge the gap, but pressure peaks and steps are critical (E07). | Roof visit, test 5, E10. Ramps at the track ends, wider tracks, two sensors in line. Slow down near edges. |
| 6 | **Droppings stay on the glass** | No controlled soaking study found. Droppings in one study held 40% quartz (E04). | Test 4. Soak, brush briefly, report what stays. |
| 7 | **One run needs too much water** | 5.2 to 20.7 kg, against robots of 6.2 to 20 kg (E04). | Test 4 part C. Wet only droppings. Budget in E09. |
| 8 | **The glass breaks** | The load is small, but another module type with 2.0 mm panes broke at 4020 Pa on average (E03). | Maker's answer, larger tracks, load test on a spare module. |

## 9. Consistency check: resolved

We compared all entries and plans and found 22 points. **All are resolved in the text by commit `3b7357f`.** The original list is in commit `420f376`. The new decisions are still proposed.

| No. | Finding | How we resolved it |
|---|---|---|
| 1 | Brush "lifted or stopped" while climbing | Lifted; a stopped brush on the glass is a fault (Q12) |
| 2 | 400 cm² tracks broke limit L4 | Area follows mass: 253, 518 and 816 cm² (Q15) |
| 3 | Fixed braking of 0.5 m/s² needed more friction than test 1 asks | Braking follows from the measured friction (Q16) |
| 4 | Friction 0.76 used above its measured pressure | Used only at or below it, other places flagged (Q15) |
| 5 | Q10 ruled out a brush that E05 lists | Only a full-length one is ruled out (Q13) |
| 6 | L1 allowed some turns on the glass | No turns, at any friction (Q14) |
| 7 | Too few areas in test 3 | 3 dry and 3 wet for each of the two forces |
| 8, 9 | Lower-edge pass and droppings return missing from the lane plan | Both added with their time |
| 10 | Lane direction assumed in Q9 to Q11 | Notes say they hold for lanes up and down; direction stays open |
| 11 | Overlap passes not counted | Test 3 runs to 4600 passes (Q17) |
| 12, 13 | Glass or module area; slope gap 20 mm | Glass area, frame face as a parameter; gaps of 0, 20 and 60 mm shown |
| 14 | 30 deg needs 0.866 | Recorded in Q7, then settled by Q19 (0 to 30 deg) and Q20 (downforce, proposed) |
| 15 to 22 | Stale text, cross-references, reading level of #31, reading counts, rounding, symbols, #30, status lines | Corrected; `run_all.py` now also looks for symbols with two meanings |

**Demo, glossary and main README** are corrected too. The demo reaches 100% only with a top-edge brush, which it labels as one option; its main brush alone covers about 89%.

**Still open after the fixes:**

- A rubber that only just passes test 1 (0.621) leaves no friction for braking inside our safety factor. Q18 therefore prefers 0.70, but we do not know yet if a rubber reaches it on our glass.
- The sideways move and the upper edge now have a proposed mechanism (Q21), but nobody has built or tested it.
- Droppings may need 5 minutes or more to soak, but cleaning the block takes only about 3 minutes, so the robot may have to wait (E04, E05).
- In Phase 1, a person may not reach the upper corner where cleaning starts. Its height is NULL (row 48). The demo therefore places the robot low and lets it climb one lane over dust.

## 10. Sources we have only partly read

| Priority | Source | Why it matters | Read so far |
|---|---|---|---|
| 1 | #14, desert cleaning robot | on three shortlists | summary of the abstract |
| 2 | Wear study behind #24, silicone foam | first brush candidate, risk 1 | summary of the abstract |
| 3 | #16, track treads | source of 0.76; tread in its pressure test unclear | text and figures; rig details missing |
| 4 | #31, UAV cleaning of droppings | our largest gap (E00) | abstract |
| 5 | Roark's Formulas, chapter 11 | plate formula (E03) | not opened; confirmed by our own solution |

Less urgent: the tilt studies of Q19, #17, #20, #22, #23, the rain and droppings study, dew, uric acid and bird urine (E04), Dhaka road dust (E03), and three sources of E05.

## 11. Next steps

| Order | Step | What it needs |
|---|---|---|
| 1 | Confirm or change the proposed decisions Q12 to Q18 and Q20 to Q22 | two people, one new to the entries |
| 2 | Ask the maker about glass type, strength and coating | one letter |
| 3 | Roof visit; also collect dust and droppings | permission, two people, tools in the measurement plan |
| 4 | Read priorities 1 to 4 of section 10 | access to two journals and IEEE |
| 5 | Confirm or change the shortlist of E06 (Q21) | steps 1 and 3 |
| 6 | Dust estimate (test 4 part A), then test 1, with dusty glass (it decides Q22) | spare module, tilting frame, rubber samples |
| 7 | Test 2, then tests 3 and 4, then test 5 | brush samples, motor, load cell or scale, microscope; two spare modules and a track piece for test 5 |
| 8 | E08 to E10 | roof values and test results |
| 9 | Check the best tilt for Dhaka with PVGIS (Q19) | after 4 January, when the service is back |
| 10 | Second scoring of E00, audit of each entry | a member who did not write it |
