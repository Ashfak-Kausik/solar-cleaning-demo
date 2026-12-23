# Status review, 24 December 2026

For our team and our supervisors, built only from this repository. "E02" is notebook entry 02, "row 18" is a row of `data/raw/mist_site_panel.csv`, "#16" is an example in our catalogue. NULL means not known yet.

**In short:** six of eleven planned entries are written, and nothing has been tested yet. Our current brush layout covers only 88.5% of the glass, so it does not meet "full coverage". The coating of our glass is unknown. The roof visit, a letter to the maker and the slide test come next.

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
| Site and panel file, 69 rows | `data/raw/mist_site_panel.csv` |
| Glossary | `docs/glossary.md` |
| Notebook, E00 to E05, and decisions Q1 to Q11 | `notebook/` |
| Measurement plan, 28 items | `docs/measurement_plan.md` |
| Test plan, 4 lab tests | `docs/test_plan.md` |

## 3. How we work

- **Rules:** every entry states its assumptions, gives a source for each number or marks it "assumed", and lists what is open. Unknown values stay NULL.
- **Checks:** scripts recompute the numbers (356 claims, all pass). For E01 to E05 we also planted errors in copies by hand, and the scripts found them; the repo holds no record of that. Checks prove arithmetic, not judgement. No entry is "audited" by a second person yet.
- **Sources:** each states how much we read. "Abstract only" means we know the claim but not the method, so it may guide us but not settle a design value.
- **Master data:** the two files in `data/raw/`, edited only there (Q5).

## 4. What we found

| Entry | Key results |
|---|---|
| **E00** Reference designs | No example does our whole job. Best sources: #15 for drive (3.85 of 5) and grip (4.30), #14 and #24 for the brush (3.75 each). **Nine gaps**, for example droppings on 2.0 mm glass, and 50 mm gaps at 22.5 deg. |
| **E01** Site and panel | The block is 2318.8 mm wide and 4556 mm long, plus the unknown slope gap. 38.3% of the weight pulls down the slope. **The tilt is not measured:** 1 deg more raises that pull by about 4.2%. |
| **E02** Stability | The tracks need a friction coefficient of **0.621** (safety factor 1.5), or 0.704 when braking downhill at 0.5 m/s². Our best wet value is 0.76, on other glass. **Weight does not add grip:** at four times the pressure, wet friction fell from 0.58 to 0.40 (#16). |
| **E03** Contact and abrasion | A 20 kg robot presses with 1.9% of the module's safe load. **Sliding grit is the danger:** 1 mm of skid at 20 kg wears like one gentle brush pass. Some published coatings were damaged within 10 to 100 cycles; we need 1520 to 2280 passes in 25 years. |
| **E04** Soiling | A 20 micrometre grain is held by about 6200 times its weight. **Droppings need soaking, not force:** each second of brushing on one spot costs 4.6 passes of wear. Washing the block needs 5.2 to 20.7 kg of water; wetting ten droppings needs 0.25 L. |
| **E05** Coverage | With the brush at the downhill end (Q10), the top **528 mm** stay unbrushed: **88.5%** coverage. Three additions reach 100% in simulation. Tracks always slide in a turn, 157 mm on average per 90 deg. At 20 kg this wears the glass like 44 gentle brush passes. |

## 5. Decisions

| No. | Decision | Status | What would settle it |
|---|---|---|---|
| Q1 | The notebook is the single source of truth | decided, part replaced by Q5 | |
| Q2 | Phase 1 target is one 2 x 2 block | decided | |
| Q3 | Design with parameters; MIST is the first case | decided | |
| Q4 | Weights for scoring examples | decided, can be revised | |
| Q5 | Master data lives in this repo | decided | |
| Q6 | Coordinate frames | decided | |
| Q7 | Range of panels, such as tilt 0 to 30 deg | **open** | roof visit, other datasheets, test 1 |
| Q8 | Safety factor 1.5; no added weight for grip | decided, brush-sign part replaced by Q9 | |
| Q9 | Bristles sweep down the slope | **proposed**, motor-reversal part replaced by Q10 | test 2 |
| Q10 | Brush at the downhill end; robot reverses, never turns around | **proposed** | test 2; a way to change lanes and reach the upper edge |
| Q11 | Brush each lane from the top down; start at an upper corner | **proposed** | test 3 part D; upper edge height (row 48) |

**Open, without a number yet:** dry or wet cleaning (tests 1, 3, 4), downforce (test 1), lane direction, sideways mechanism and upper edge option (E06, E07).

## 6. Proposed design limits (E03)

| Limit | Meaning | Status |
|---|---|---|
| L1 | Tracks roll, never skid under load | proposed; mechanism open; test 1, test 3 part D |
| L2 | Brush force per metre below what passes the scratch test | proposed; value NULL, test 3 |
| L3 | Brush cannot make the robot slide | proposed; 4.0 to 23.7 N in our examples; tests 1, 2 |
| L4 | Highest track pressure at most 3600 Pa | proposed; only our 6.2 kg example meets it |
| L5 | Glass stress well below its strength | proposed; strength NULL, maker |
| L6 | No hard part can touch the glass | proposed; test rig |
| L7 | Limited brush time on one spot | proposed; value NULL, test 3 |
| L8 | No brushed grit reaches the tracks | addressed by Q10, to be confirmed in test 2 |

## 7. What we still do not know

| Settled by | Site file (row) | Entries: assumed or NULL |
|---|---|---|
| **Roof visit** | tilt (42, stated only), row gap (45, approximate), slope gap (46), frame lip and face (18, 19), height mismatch (51), edge heights (47, 48), aisle (50), glass temperature (30), layout and clamps (43, 49), soiling loss (58) | slope gap 20 mm; level rows |
| **Lab, measured** | frame profile (17), mounting holes (20), spare modules (67) | |
| **Test 1** | track friction (68) | 0.76 until then |
| **Test 2** | | brush force and friction (0.5), brush reaction (0.05 and 0.1 of the weight), interference 5 mm, contact width 43.6 mm |
| **Test 3** | scratch result (69) | L2 and L7 values, wear coefficient; part D: sideways friction (0.76), harm from rolling on dust |
| **Test 4** | | dust sizes and amount; soak time, water, brush time and tries per dropping |
| **Maker** | glass type and coating (15) | glass strength and its safety factor |
| **Our own design** (E06 to E10) | | robot mass; track 400 x 50 mm, gauge 300 mm, centre of mass 100 mm high; brush 600 mm long, radius 50 mm, offset 100 mm; margin and overlap 50 mm; speed 0.2 m/s |
| **First prototype** | | acceleration and braking 0.5 m/s², reaction time 0.1 s |

E03 also assumes a glass stiffness of 70 GPa and two comparison loads. No entry uses the other NULL rows yet (6, 12, 41, 44, and 52 to 54).

## 8. Biggest risks to Phase 1

The ranking is our judgement.

| Rank | Risk | Evidence | How we reduce it |
|---|---|---|---|
| 1 | **We wear or scratch the coating** | Coating unknown (row 15). Some published coatings were damaged within 10 to 100 cycles; we need 1520 to 2280 passes (E03). | Ask the maker. Test 3 before choosing a brush. Soft brush, low force, no skids. |
| 2 | **We miss full coverage** | 88.5% with Q10, and two tracks cannot change lanes without sliding (E05). | Choose the sideways move and the upper edge option together (E06). |
| 3 | **We slide on wet or dusty glass** | Need 0.621. Wet values are 0.76 (#16) and 0.5275 (#15); none for dusty glass (E02). | Test 1. More contact area, softer rubber, better tread; downforce as backup. |
| 4 | **We drive off an edge or stick at a gap** | 60 mm to stop at 0.2 m/s (E05). Lip and mismatch NULL. No reference shows our gap at our tilt (E00). | Roof visit, E07, E10. Slow down near edges. |
| 5 | **Droppings stay on the glass** | No controlled soaking study found. Droppings in one study held 40% quartz (E04). | Test 4. Soak, brush briefly, report what stays. |
| 6 | **One run needs too much water** | 5.2 to 20.7 kg, against robots of 6.2 to 20 kg (E04). | Test 4 part C. Wet only droppings. Budget in E09. |
| 7 | **The glass breaks** | The load is small, but another module type with 2.0 mm panes broke at 4020 Pa on average (E03). | Maker's answer, larger tracks, load test on a spare module. |

## 9. Consistency check

We compared E00 to E05, the decision log, the test plan and the measurement plan. **We only report here. Nothing is fixed yet.**

**A. Contradictions that affect the design**

| No. | What disagrees | Where |
|---|---|---|
| 1 | Q11 and E05 climb with the brush "lifted **or stopped**" and count no brush force. E02 and E03 treat a stopped brush on the glass as a fault, because it pushes a climbing robot down. E02 also uses "lifted or stopped" for its 0.621 target. | Q11, E05, E02, E03 |
| 2 | Our example tracks (400 cm²) break our own limit L4 of 3600 Pa: 4665 Pa at 12.7 kg, 7347 Pa at 20 kg. E05 uses them at 20 kg without saying so. Water on board adds more. | E03, E04, E05 |
| 3 | Test 1 passes a rubber at 0.621, for steady driving. E05 plans to brake at 0.5 m/s², which needs 0.704. | test 1, E02, E05 |
| 4 | The friction value 0.76 was measured at 4316 Pa. We also use it at 20 kg (4532 Pa mean, 7347 Pa highest), although #16 shows friction falling with pressure. | E00, E02, E03, E05 |
| 5 | Q10 rejects a second brush at the uphill end. E05 lists it as one of three ways to full coverage. | Q10, E05 |
| 6 | L1 allows turning on the spot on clean or wet glass. E05 commits to never turning on the tracks, and shows that every turn slides, whatever the friction. | E03, E05 |
| 7 | Test 3 varies two brush forces, but its 3 dry and 3 wet areas per brush are enough for one. | test 3, measurement plan no. 26, E01 |

**B. Consequences that were not carried through**

| No. | What is missing | Where |
|---|---|---|
| 8 | Q9 ends with a pass along the lower edge. E05 describes it (1.7 m, 9 s), but its tables and Q11 leave it out. | Q9, E05, Q11 |
| 9 | The droppings sequence cleans other lanes during the soak, then returns. The lane plan has no return and no time for it. | E04, E05 |
| 10 | Q9 to Q11 assume lanes up and down the slope. E05 keeps the lane direction open. | Q9 to Q11, E05 |
| 11 | Lanes overlap by 170 mm, so those strips get two passes per cleaning. Test 3 counts one (2300 passes as 25 years). | E05, E03, test 3 |
| 12 | E01 asks us to say if coverage means glass or module area. E05 says "glass" but uses the full module, frame included. | E01, E05 |
| 13 | E01 keeps NULL values as symbols. E05 calculates with a slope gap of 20 mm, marked as assumed. | E01, E05 |
| 14 | 30 deg needs 0.866, more than any wet value we have. Q7 still proposes up to 30 deg, and E01 still waits for this result. | E02, E01, Q7 |

**C. Stale statements and small differences**

| No. | What | Where |
|---|---|---|
| 15 | Lane changes, turning and coverage are still called open or left to "a later entry", although E05 now treats them. | E02, E03, Q9, Q10 |
| 16 | Q9 rejects "keeping one motor direction", which Q10 adopts without naming that line. | Q9, Q10 |
| 17 | Three files say we read only the record of #31. E04 uses its abstract. | E00, catalogue, paper list, E04 |
| 18 | 5 slide readings per rubber and surface, or 5 at each of three pressures. | measurement plan no. 25, test 1 |
| 19 | 88.5% covered (5 mm grid) and 11.6% missed (exact) do not add up to 100%. | E05 |
| 20 | Symbols with two meanings: $\delta$ (height mismatch, brush interference), $H$ (rise, hardness), $T$ (score, tractive force, stroke). | E00 to E03, E05 |
| 21 | E00 keeps #30 for the soiling entry, but E04 does not use it. | E00, E04 |
| 22 | Q1 to Q6 and Q8 have no status line. We count them as decided. | `decisions.md` |

**Also seen elsewhere:** the demo turns the cleaner around on the glass, starts at the lower-left corner and scrubs droppings longer, against Q10, Q11 and E04. The glossary says to stay "far below" 3600 Pa (L4 allows up to it) and describes a scratch test with sand, not roof dust. The main README places decisions in `docs/`, but they are in `notebook/`.

## 10. Sources we have only partly read

| Priority | Source | Why it matters | Read so far |
|---|---|---|---|
| 1 | #14, desert cleaning robot | on three shortlists | summary of the abstract |
| 2 | Wear study behind #24, silicone foam | first brush candidate, risk 1 | summary of the abstract |
| 3 | #16, track treads | source of 0.76; tread in its pressure test unclear | text and figures; rig details missing |
| 4 | #31, UAV cleaning of droppings | our largest gap (E00) | abstract |
| 5 | Roark's Formulas, chapter 11 | plate formula (E03) | not opened; confirmed by our own solution |

Less urgent: #17, #20, #22, #23, the rain and droppings study, dew, uric acid and bird urine (E04), Dhaka road dust (E03), and three sources of E05.

## 11. Next steps

| Order | Step | What it needs |
|---|---|---|
| 1 | Settle section 9, nos. 1 to 7 first | two people, one new to the entries |
| 2 | Ask the maker about glass type, strength and coating | one letter |
| 3 | Roof visit; also collect dust and droppings | permission, two people, tools in the measurement plan |
| 4 | Read priorities 1 to 4 of section 10 | access to two journals and IEEE |
| 5 | E06: candidate concepts, with sideways move and upper edge together | steps 1 and 3 |
| 6 | Dust estimate (test 4 part A), then test 1 | spare module, tilting frame, rubber samples |
| 7 | Test 2, then tests 3 and 4 | brush samples, motor, load cell or scale, microscope |
| 8 | E07 to E10 | roof values and test results |
| 9 | Second scoring of E00, audit of each entry | a member who did not write it |
