# 00: Reference designs, narrowing down

*We compare the first 30 examples in our catalogue, subsystem by subsystem, and keep a short list to study in the theory entries.*

Status: checked. Date: 2026-12-24. Check script: `checks/check_00_reference_designs.py`.

**Note, 2026-12-25:** we updated #1 (IFBOT X3) and #6 (Teinnova SR1) in the catalogue. The X3 holds on three movable suction cups, so "mechanism not published" in the tables below is out of date. Its maker states 0 to 45 deg on one page and up to 50 deg on another. The SR1 crosses a 10 cm gap in its maker's video. We keep the scores as they were given.

---

## Why we are asking this first

No robot in our catalogue does our whole job. One has a good brush but hides how it drives. Another has measured track friction but says nothing about coverage. If we asked "which robot do we copy?", we would inherit its weak parts together with its strong ones.

So we ask a smaller question: **for each part of our robot, which examples teach us the most, and how far can we trust them?** The answer is a shortlist for the theory entries. It is not a design choice.

## Modelling assumptions made in this entry

1. **The robot can be studied as five subsystems.** We score each one separately. In reality they affect each other (water changes track friction, for example), and later entries must bring them back together.
2. **A score is our judgement on a 1 to 5 scale, not a measurement.** The check script proves that the arithmetic is right. It cannot prove that the judgement is right.
3. **An unknown is not a zero.** If an example does not inform a subsystem, we leave the score blank. If it does but a detail is unpublished, we say so in the reason.
4. **The site values are for Site A.** The tilt is 22.5 deg (stated by the site technician, to be measured) and the gap between modules in a row is about 50.8 mm (2 in, our approximate measurement, to be measured again with calipers).
5. **Friction is dry-contact (Coulomb) friction.** The friction force has a maximum equal to a coefficient times the force pressing the surfaces together. A wet rubber track only follows this roughly.

## Step 1: The five subsystems

**(a) Body and drive, including gap crossing.** This is the frame, the motors and the tracks or wheels that move the robot on the glass. It must carry the robot over the gap of about 50.8 mm between modules in a row, and over the gap between the upper and lower module, which we have not measured yet. It also decides how the weight is spread over the 2.0 mm glass.

**(b) Cleaning head.** This is the part that removes dirt: a brush, with or without water, suction or a blower. It faces two kinds of dirt: loose dust, and bird droppings that stick to the glass. It must remove both without scratching.

**(c) Adhesion and fall prevention on the incline.** Adhesion here means what keeps the robot from sliding down the slope: track friction, or an added force that presses it onto the glass. Fall prevention means sensing an edge and stopping in time. We need both, because good friction does not stop a robot from driving off the edge.

**(d) Perception, localisation and coverage planning.** This is the "brain", mostly software. Perception means sensing the surroundings, localisation means knowing where the robot is on the panels, and coverage planning means choosing a path that passes over every spot.

**(e) Servicing interface for the future UAV.** A UAV (uncrewed aerial vehicle, a drone) should later place, collect and refill the cleaner. This subsystem is the handle or platform it uses, and any battery or water connection. We do not design it in Phase 1, but we want to keep space for it.

## Step 2: What the site demands, in numbers

We need a few numbers before we can judge "fit to our case".

**Friction.** Gravity pulls the robot down the slope, and friction holds it. The robot stays in place without help only if

$$\mu_s \ge n \tan\theta$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_s$ | coefficient of static friction: the largest friction force before sliding, divided by the force pressing the surfaces together | none | NULL for our glass, slide test needed |
| $n$ | safety factor | none | 1 at the sliding limit; 1.5 as a target (our site sheet, row 65, a choice we can revise) |
| $\theta$ | tilt of the panel | deg | 22.5 (stated by the site technician, to be measured, site sheet row 42) |

This gives $\mu_s \ge 0.414$ at the limit and $\mu_s \ge 0.621$ with the safety factor.

**Contact pressure.** Paper #16 reports friction against "area density", the mass resting on each unit of rubber area. We convert it to pressure so that we can compare it with our glass:

$$p = \rho_A g$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $p$ | mean contact pressure under the rubber on a level surface | Pa | calculated |
| $\rho_A$ | area density | kg/m² | 440 and 1780, from 0.44 and 1.78 g/mm² (g/mm² times 1000) [R2] |
| $g$ | gravitational acceleration | m/s² | 9.81 (standard value, rounded) |

The unit conversion deserves care: 0.44 g/mm² is 0.00044 kg per 0.000001 m², which is 440 kg/m². The two pressures are about 4316 Pa and 17462 Pa.

**Wheel drop into a gap.** A small wheel sinks into a gap until it touches both edges. For a gap narrower than the wheel diameter, the depth is

$$h = r - \sqrt{r^2 - (w/2)^2}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $h$ | depth the wheel sinks below the glass surface | mm | calculated |
| $r$ | wheel radius | mm | 30, from the 60 mm wheels of #18 (catalogue) |
| $w$ | gap width | mm | 50.8 (our approximate measurement, site sheet row 45) |

This gives about 14.0 mm. It assumes that the two edges are level and that no other wheel holds the robot up. A long track that spans the gap avoids this drop, which is why tracks appear in many of the examples.

## Step 3: How we score

| Criterion | Weight | What we ask | 1 means | 5 means |
|---|---|---|---|---|
| Fit to our case (F) | 0.30 | does it suit 22.5 deg, gaps of about 50 mm, 2.0 mm dual glass and tables two portrait modules high? | outside our conditions | shown in conditions like ours |
| Evidence (E) | 0.25 | is it tested and published, or only claimed? | a claim with no details | full published measurements |
| Buildability (B) | 0.20 | can our team and lab build or run it? | beyond our means | standard parts, quick to try |
| Scratch and fall safety (S) | 0.15 | does it protect the glass and the robot? | adds a clear risk | clearly lowers the risk |
| Open material (O) | 0.10 | can we reuse code, CAD or papers? | nothing published | open code with a licence |

The weighted total is

$$T_w = \sum_{k=1}^{5} w_k s_k$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $T_w$ | weighted total, from 1 to 5 | none | calculated |
| $k$ | number of the criterion, in the order F, E, B, S, O | none | 1 to 5 |
| $w_k$ | weight of criterion $k$ | none | 0.30, 0.25, 0.20, 0.15, 0.10 (`decisions.md`, Q4) |
| $s_k$ | score of criterion $k$ | none | whole number from 1 to 5, `data/processed/reference_scores.csv` |

**What we score.** An example gets scores only where it tells us something about a method. A product that says "autonomous" without saying how does not inform subsystem (d).

## Step 4: What we confirmed at the source

We opened the source pages where a detail could change the ranking. The table shows what we found. On 2026-12-24 we corrected rows 2, 13 and 16 in `data/raw/catalogue.csv` to match (`decisions.md`, Q5).

| # | Catalogue said | Source says | Effect |
|---|---|---|---|
| 2 | tilt and size not published | 0 to 15 deg, wet cleaning only, 1440 x 650 x 150 mm [R7] | below our tilt |
| 13 | MR-XY: 15 deg, 60 mm gap, hard to read | the specification table gives both values for **MR-T1**: 15 deg or less, 60 mm joint, and at most 20 mm between upper and lower panels [R8] | gap confirmed, tilt too low |
| 4 | crosses to adjacent panels, edge detection | the article says it crosses between adjacent panels but gives no gap width, and does not describe edge sensors [R9] | gap ability is only a statement |
| 16 | hexagon tread 0.85 dry, 0.76 wet (from our notes) | the results text and Figure 11 agree; the conclusion gives 0.85 as the **wet** value, which we treat as a slip [R2] | we use 0.76 for wet |
| 17 | year about 2016, venue to confirm | IEEE INTELLECT conference, 2017 [R3] | reference completed |
| 19 | drive and cleaning: see paper | a tracked ground vehicle with a robot arm and water nozzles [R10] | informs software, not driving on glass |
| 24 | journal paper to find | a related wear study is in Solar Energy 146, 2017 [R4]; the 2018 paper is still not found | stronger evidence |
| 28 | fork of the original repository | the original states Apache 2.0, and that its company no longer uses it [R6] | usable, but not actively used by its makers |

We could not open the source pages for #6, #7, #8, #11, #12 and #17, the product page for #1, or the brochure for #5. Their values come from the catalogue (for #6, a search summary of its catalogue page agreed on 25 deg and ultrasonic sensors). For #14, #20 and #24 we have read only the abstract or a summary of it. For #22 and #23 we rely on the catalogue row.

## Step 5: Scores

Each row shows the five scores, the total and the main reason. The one-line reason for every single score is in `data/processed/reference_scores.csv`.

### Overview: weighted totals

A blank cell means that the example does not inform that subsystem. It does not mean zero.

| # | Example | (a) | (b) | (c) | (d) | (e) |
|---|---|---|---|---|---|---|
| 1 | IFBOT X3 | 2.20 | 2.85 | 1.75 |  |  |
| 2 | IFBOT M20 | 1.60 | 2.10 | 2.25 |  |  |
| 3 | IFBOT UAV system |  |  |  |  | 2.65 |
| 4 | Helios | 2.45 | 2.15 | 2.30 |  | 2.60 |
| 5 | Pleco Solar |  | 1.95 |  |  | 2.50 |
| 6 | Teinnova SR1 | 2.35 | 2.85 | 3.05 |  |  |
| 7 | SolarCleano M1 | 2.75 | 2.60 | 2.95 |  |  |
| 8 | SolarCleano F1 | 1.70 | 1.90 | 2.85 |  |  |
| 9 | TEMPUSX crawler | 1.85 | 2.15 |  |  | 2.30 |
| 10 | Unidentified robot from our image 4 |  |  |  |  |  |
| 11 | Rony | 2.20 | 2.50 |  | 1.65 |  |
| 12 | GEKKO Solar |  | 2.50 | 2.50 |  |  |
| 13 | MULTIFIT MR-XY / MR-T1 | 2.35 | 2.40 | 2.45 |  |  |
| 14 | Rail-free robot for desert zones | 3.45 | 3.75 | 3.20 | 3.75 |  |
| 15 | Rubber belt crawler on wet panels | 3.85 |  | 4.30 |  |  |
| 16 | Track grooves and hardness |  |  | 4.20 |  |  |
| 17 | Robotic cleaner with ducted fan | 2.75 | 3.20 | 3.45 |  |  |
| 18 | Rubber wheels and air suction robot | 1.80 | 2.70 |  |  |  |
| 19 | Robot with lightweight YOLO v8 |  | 2.75 |  | 2.90 |  |
| 20 | Mobility algorithm in Webots |  |  | 2.95 | 3.50 |  |
| 21 | Innovative robot design (simulation) | 2.25 |  |  | 2.60 |  |
| 22 | Robot design and application | 2.75 | 2.75 | 3.10 | 2.75 |  |
| 23 | Comparison of robot structures | 3.20 |  |  |  |  |
| 24 | Silicone rubber foam brush |  | 3.75 |  |  |  |
| 25 | Close-proximity panel coating |  |  |  |  | 3.35 |
| 26 | UAV deployment student project |  |  |  |  | 2.30 |
| 27 | RBG repository |  |  |  | 2.25 |  |
| 28 | full_coverage_path_planner |  |  |  | 3.30 |  |
| 29 | Soiling and tilt in Dhaka (thesis) |  |  |  |  |  |
| 30 | Non-uniform soiling (I-V scanner) |  |  |  |  |  |
| 31 | UAV cleaning of bird excrement |  |  |  |  |  |

**Not scored:** #10 is unidentified and almost every cell is "?", so there is nothing to judge. #31 was added after we scored the others, and we have read only its abstract. #29 and #30 are studies of soiling at MIST, not robots. They inform how often we should clean and how we measure the benefit, so we keep them for later: #29 supports the tilt range in entry 01, and #30, with its I-V scanner, is the method for the power reading before and after cleaning (site file row 58). The catalogue link for #29 answered with an error and the DOI of #30 did not open for us, so both still need checking.

### (a) Body and drive

Terms used here: a *half-track* is a vehicle that moves on short tracks combined with other supports. A *Mecanum wheel* has angled rollers on its rim so that the robot can also move sideways. *Electroluminescence testing* passes current through a module in the dark so that cracked cells show up as dark areas. It shows cell cracks, not glass scratches.

| # | Example | F | E | B | S | O | Total | Main reason |
|---|---|---|---|---|---|---|---|---|
| 15 | Rubber belt crawler on wet panels | 4 | 4 | 4 | 3 | 4 | 3.85 | Belt track construction tested wet at 25 deg |
| 14 | Rail-free robot for desert zones | 3 | 4 | 4 | 3 | 3 | 3.45 | Half-track prototype that needs no rails |
| 23 | Comparison of robot structures | 3 | 3 | 4 | 3 | 3 | 3.20 | Method: compares body designs by stress simulation |
| 7 | SolarCleano M1 | 3 | 3 | 2 | 4 | 1 | 2.75 | Tracks with a stated 3500 Pa pressure on the panel |
| 17 | Robotic cleaner with ducted fan | 2 | 3 | 4 | 2 | 3 | 2.75 | Four rubber wheels on 25 deg panels |
| 22 | Robot design and application | 2 | 3 | 4 | 2 | 3 | 2.75 | Dual-motor crawler that moves horizontally |
| 4 | Helios | 4 | 1 | 3 | 2 | 1 | 2.45 | Rubber tracks, crosses to the next panel by itself |
| 6 | Teinnova SR1 | 3 | 2 | 2 | 3 | 1 | 2.35 | Tracks, up to 25 deg, gap not published |
| 13 | MULTIFIT MR-XY / MR-T1 | 3 | 2 | 2 | 3 | 1 | 2.35 | MR-T1: 60 mm joint, 20 mm upper to lower gap, but 15 deg |
| 21 | Innovative robot design (simulation) | 2 | 2 | 2 | 3 | 3 | 2.25 | Frame that rides on the panel edges |
| 1 | IFBOT X3 | 3 | 2 | 2 | 2 | 1 | 2.20 | Bar-shaped body, but the drive is not published |
| 11 | Rony | 2 | 1 | 4 | 3 | 1 | 2.20 | Our size class, but only about 17 to 19 deg |
| 9 | TEMPUSX crawler | 2 | 1 | 3 | 2 | 1 | 1.85 | Tracks, 30 cm gaps, but only 20 deg |
| 18 | Rubber wheels and air suction robot | 1 | 1 | 4 | 1 | 3 | 1.80 | 60 mm Mecanum wheels, too small for our gap |
| 8 | SolarCleano F1 | 2 | 2 | 1 | 2 | 1 | 1.70 | Crosses 70 cm gaps, but weighs 80 kg |
| 2 | IFBOT M20 | 1 | 2 | 2 | 2 | 1 | 1.60 | Rated 0 to 15 deg on its product page |

### (b) Cleaning head

Terms used here: a *helical brush* has bristles set in a spiral, which pushes dirt to one side as it turns. A *nozzle* sprays water without touching the glass.

| # | Example | F | E | B | S | O | Total | Main reason |
|---|---|---|---|---|---|---|---|---|
| 14 | Rail-free robot for desert zones | 4 | 4 | 4 | 3 | 3 | 3.75 | Two independent helical brushes, dry |
| 24 | Silicone rubber foam brush | 4 | 4 | 3 | 5 | 2 | 3.75 | Silicone foam brush, wear tested on glass |
| 17 | Robotic cleaner with ducted fan | 3 | 3 | 4 | 3 | 3 | 3.20 | Dry roller brush plus blower |
| 1 | IFBOT X3 | 4 | 2 | 3 | 3 | 1 | 2.85 | Dry rolling brush plus vacuum |
| 6 | Teinnova SR1 | 4 | 2 | 3 | 3 | 1 | 2.85 | Two nanofiber brushes plus water spray |
| 19 | Robot with lightweight YOLO v8 | 2 | 3 | 2 | 4 | 4 | 2.75 | Water nozzle on a robot arm, no brush |
| 22 | Robot design and application | 2 | 3 | 4 | 2 | 3 | 2.75 | Brush on a vertical axis |
| 18 | Rubber wheels and air suction robot | 3 | 1 | 4 | 3 | 3 | 2.70 | Brush plus suction into a dust box |
| 7 | SolarCleano M1 | 3 | 3 | 2 | 3 | 1 | 2.60 | Wet or dry 80 cm brushes |
| 11 | Rony | 3 | 1 | 4 | 3 | 1 | 2.50 | Dry dual brush with manual pressure control |
| 12 | GEKKO Solar | 3 | 2 | 2 | 4 | 1 | 2.50 | Brushes held at constant pressure, demineralised water |
| 13 | MULTIFIT MR-XY / MR-T1 | 3 | 2 | 3 | 2 | 1 | 2.40 | Roller brush, dry or wet |
| 4 | Helios | 3 | 1 | 3 | 2 | 1 | 2.15 | Dry rotating brush plus vacuum |
| 9 | TEMPUSX crawler | 3 | 1 | 3 | 2 | 1 | 2.15 | Two rolling brushes, dry or wet |
| 2 | IFBOT M20 | 2 | 2 | 3 | 2 | 1 | 2.10 | Wet, rubber and bristle elements in one brush |
| 5 | Pleco Solar | 3 | 1 | 2 | 2 | 1 | 1.95 | Dry high-speed brushes |
| 8 | SolarCleano F1 | 2 | 2 | 2 | 2 | 1 | 1.90 | Helical brushes, 1.1 to 2.2 m |

### (c) Adhesion and fall prevention

Terms used here: *Shore A hardness* is a scale for how hard rubber is, where a lower number is softer. An *ultrasonic sensor* measures distance with sound, so a missing echo or a sudden larger distance can mean an edge. A *ducted fan* is a propeller inside a ring, used here to push the robot onto the panel (*downforce*).

| # | Example | F | E | B | S | O | Total | Main reason |
|---|---|---|---|---|---|---|---|---|
| 15 | Rubber belt crawler on wet panels | 5 | 4 | 4 | 4 | 4 | 4.30 | Rubber hardness against tilt, on wet panels |
| 16 | Track grooves and hardness | 4 | 4 | 5 | 4 | 4 | 4.20 | Static friction of tread patterns, dry and wet |
| 17 | Robotic cleaner with ducted fan | 4 | 3 | 3 | 4 | 3 | 3.45 | Ducted fan presses the robot onto 25 deg panels |
| 14 | Rail-free robot for desert zones | 3 | 3 | 4 | 3 | 3 | 3.20 | Ultrasonic sensors correct position in real time |
| 22 | Robot design and application | 2 | 3 | 5 | 3 | 3 | 3.10 | Position switches keep it in the working area |
| 6 | Teinnova SR1 | 4 | 2 | 4 | 3 | 1 | 3.05 | Ultrasonic anti-fall sensors, up to 25 deg |
| 7 | SolarCleano M1 | 3 | 3 | 3 | 4 | 1 | 2.95 | States its track pressure on the panel |
| 20 | Mobility algorithm in Webots | 3 | 2 | 4 | 3 | 3 | 2.95 | Ultrasonic edge reading, simulated |
| 8 | SolarCleano F1 | 4 | 2 | 3 | 3 | 1 | 2.85 | Pads for 25 deg with water, ultrasonic edge sensors |
| 12 | GEKKO Solar | 3 | 2 | 2 | 4 | 1 | 2.50 | Vacuum suction feet |
| 13 | MULTIFIT MR-XY / MR-T1 | 2 | 2 | 4 | 3 | 1 | 2.45 | Laser edge sensors with a self-check |
| 4 | Helios | 3 | 1 | 3 | 3 | 1 | 2.30 | Edge detection, details not published |
| 2 | IFBOT M20 | 2 | 2 | 3 | 3 | 1 | 2.25 | Detects a hazard, stops, warns |
| 1 | IFBOT X3 | 3 | 1 | 1 | 2 | 1 | 1.75 | Claims 50 deg, mechanism not published |

### (d) Perception, localisation and coverage planning

Terms used here: an *IMU* (inertial measurement unit) senses rotation and acceleration. *LiDAR* measures distance with laser light. *ROS* (Robot Operating System) is open software that connects the programs of a robot. *Webots* is a free robot simulator. A *coverage path* is a path that passes the cleaning tool over the whole area.

| # | Example | F | E | B | S | O | Total | Main reason |
|---|---|---|---|---|---|---|---|---|
| 14 | Rail-free robot for desert zones | 4 | 4 | 4 | 3 | 3 | 3.75 | Ultrasonic sensing corrects path and speed on the panel |
| 20 | Mobility algorithm in Webots | 4 | 3 | 4 | 3 | 3 | 3.50 | Coverage path with IMU and ultrasonic sensors |
| 28 | full_coverage_path_planner | 3 | 4 | 3 | 2 | 5 | 3.30 | Coverage planner with separate robot and tool radius |
| 19 | Robot with lightweight YOLO v8 | 2 | 4 | 3 | 2 | 4 | 2.90 | Camera, LiDAR mapping and path planning on a ground vehicle |
| 22 | Robot design and application | 2 | 3 | 4 | 2 | 3 | 2.75 | Position switches and an Arduino |
| 21 | Innovative robot design (simulation) | 3 | 2 | 3 | 2 | 3 | 2.60 | Camera decides when cleaning is needed |
| 27 | RBG repository | 2 | 2 | 4 | 1 | 2 | 2.25 | MATLAB path following with a magnetometer |
| 11 | Rony | 2 | 1 | 2 | 2 | 1 | 1.65 | Satellite positioning to 5 cm |

### (e) Servicing interface

Terms used here: *docking* means that the UAV meets the cleaner and connects to it. *Ground effect* is the change in propeller lift when a UAV flies close to a surface.

| # | Example | F | E | B | S | O | Total | Main reason |
|---|---|---|---|---|---|---|---|---|
| 25 | Close-proximity panel coating | 3 | 4 | 3 | 3 | 4 | 3.35 | UAV control close to a tilted panel |
| 3 | IFBOT UAV system | 4 | 2 | 2 | 3 | 1 | 2.65 | UAV that docks with, carries and collects a cleaner |
| 4 | Helios | 4 | 1 | 3 | 3 | 1 | 2.60 | Tilting platform under a hexacopter, robot rolls off |
| 5 | Pleco Solar | 4 | 2 | 2 | 2 | 1 | 2.50 | UAV drop-off and pick-up tested on roofs |
| 9 | TEMPUSX crawler | 3 | 1 | 3 | 3 | 1 | 2.30 | Returns to a wireless charger by itself |
| 26 | UAV deployment student project | 3 | 1 | 3 | 3 | 1 | 2.30 | Student project on UAV cleaning |

## Step 6: Shortlist

The shortlist is the top three totals in each subsystem. We also moved 0.05 of weight between every pair of criteria (20 cases). No example outside a shortlist overtook one inside it. The only close call is in (e), where #5 Pleco draws level with #4 Helios in 2 of the 20 cases, so we treat those two as equals. The result does not hang on small weight changes. It does not test changes in the scores themselves.

"Keep in view" names examples that did not reach the top three but cover something the shortlist misses.

### (a) Body and drive

<!-- shortlist a: 15, 14, 23 -->

| # | Example | Total | Why | What we would take |
|---|---|---|---|---|
| 15 | Rubber-coated belt crawler on a wet tilted panel [R1] | 3.85 | the only drive with published dimensions and wet tests at 25 deg | the track concept: T10 polyurethane belt with a soft rubber coating |
| 14 | Rail-free desert cleaning robot [R5] | 3.45 | a tested prototype close to our purpose | the half-track layout, after we read the full paper |
| 23 | Comparison of robot structures by stress simulation [R11] | 3.20 | gives a method to check a body before building it | the way of comparing designs, applied to 2.0 mm glass |

*Keep in view:* #13 MR-T1 is the only example with stated limits for both gap directions (60 mm along the row, 20 mm between upper and lower panels), and #4 Helios for a tracked robot that crosses between panels. Both are vendor or press statements.

### (b) Cleaning head

<!-- shortlist b: 24, 14, 17 -->

| # | Example | Total | Why | What we would take |
|---|---|---|---|---|
| 24 | Silicone rubber foam brush [R4] | 3.75 | the only brush material with wear tests on glass, and the abstract reports lasting effects from nylon and cloth but not from silicone foam | the brush material as our first candidate for the scratch test |
| 14 | Two independent helical brushes [R5] | 3.75 | dust removal tested on a prototype | the brush layout, with one brush active at a time depending on the direction |
| 17 | Roller brush plus blower [R3] | 3.20 | simple parts, used on 25 deg panels | the blower idea, to move loose grit away |

*Keep in view:* all three are **dry**, and none is shown to remove bird droppings. That does not decide dry or wet. If dry cleaning fails on droppings, #6 SR1 (spray plus two brushes) and #12 GEKKO (brushes at constant pressure) are our starting points.

### (c) Adhesion and fall prevention

<!-- shortlist c: 15, 16, 17 -->

| # | Example | Total | Why | What we would take |
|---|---|---|---|---|
| 15 | Rubber hardness against tilt on wet panels [R1] | 4.30 | Shore A35 synthetic rubber held 25 deg wet, while A40 is limited to 18 deg | an upper limit on rubber hardness, about A35 for our tilt |
| 16 | Tread patterns and hardness, dry and wet [R2] | 4.20 | hexagon 0.76 and zigzag 0.73 when wet, both above our 0.621 target | the tread patterns, and the test rig for our own slide test |
| 17 | Ducted fan downforce [R3] | 3.45 | a way to add holding force if friction is not enough | the backup option, with its energy cost to be calculated |

*Keep in view:* the shortlist covers sliding, not edges. For edge sensing we keep #14 and #6 (ultrasonic), #13 (laser with a self-check) and #22 (position switches).

Two warnings come with the friction numbers:

- The A35 value of 0.5275, which paper #15 derives from its 25 deg wet test, passes our 0.414 limit but **not** our 0.621 target. A plain belt may hold without enough margin.
- The good tread values were measured at 0.44 g/mm², which is about 4316 Pa. By decision Q15 (proposed) we use them only for tracks at or below that pressure. That is already above our derived design load of 3600 Pa (5400 Pa test load divided by 1.5). The two are not the same kind of load: one is local pressure under a pad, the other is spread over the whole module. Still, we cannot assume that the pressure is harmless. At 1.78 g/mm² the paper reports only 0.40 when wet, below our 0.414 limit, so pressing harder on less rubber makes grip worse.

### (d) Perception, localisation and coverage planning

<!-- shortlist d: 14, 20, 28 -->

| # | Example | Total | Why | What we would take |
|---|---|---|---|---|
| 14 | Ultrasonic guidance on the panel [R5] | 3.75 | corrects position, path and speed on a real prototype | low-cost sensing for staying in line |
| 20 | Coverage path with IMU and ultrasonic sensors [R12] | 3.50 | our problem in simulation, with stated errors (2.11 percent in orientation, 5.4 percent in the ultrasonic readings) | the sensor set, and Webots as a candidate simulator |
| 28 | `full_coverage_path_planner` [R6] | 3.30 | open code with tests and a licence | separate robot and tool sizes, and its way of tracking coverage |

*Keep in view:* #21 for a camera that decides when to clean, which could become our bird dropping detection. The planner in #28 follows a spiral and is written for ROS 1, so we would reuse its ideas and tests rather than run it as it is.

### (e) Servicing interface

<!-- shortlist e: 25, 3, 4 -->

| # | Example | Total | Why | What we would take |
|---|---|---|---|---|
| 25 | Quadcopter flying close to a panel [R13] | 3.35 | measured flight near a panel, with a position error of 4.4 cm (RMSE, root mean square error, a typical error size) | how to correct for ground effect, and an accuracy figure for sizing the handle |
| 3 | IFBOT UAV system [R14] | 2.65 | the closest product to our Phase 2 | the mission sequence, and a reason to plan for failed docking (90 percent success stated) |
| 4 | Helios tilting platform [R9] | 2.60 | the robot rolls off by itself, so no hook is needed | an alternative to a handle |

*Keep in view:* #5 Pleco, for UAV drop-off and pick-up stated as tested on roofs. Totals in this subsystem are low because most of the evidence is vendor or press material.

## Step 7: Gaps

These are the points that none of the 30 references we compared covers for our case. "Not covered" means not found in the catalogue or in the sources we could open.

1. **Bird droppings on 2.0 mm glass.** No reference shows how much water, soaking time or brush pressure removes a dropping without scratching. A recent field study reports that rain alone did not restore output lost to droppings, and that manual cleaning did [R15]. A paper on a UAV that detects and cleans bird droppings [R16] is now #31 in our catalogue. We have read only its abstract (entry 04 uses it), so it may narrow this gap.
2. **Crossing gaps of about 50 mm on a 22.5 deg incline.** The examples give one or the other. MR-T1 states 60 mm but only 15 deg [R8]. TEMPUSX is reported to cross 30 cm but only at up to 20 deg [R17]. SR1 states 25 deg, with no gap in our catalogue. SolarCleano F1 lists both 70 cm gaps and pads for 25 deg, but it weighs 80 kg, and the catalogue does not say that both hold together. No one publishes a test of friction while part of the track hangs over a gap.
3. **Brush force and track grip together.** Paper #15 says that it ignores the effect of the rotating brush on slipping. On our slope the brush pushes on the robot while water lowers the friction.
4. **Local track load on 2.0 mm glass.** SolarCleano M1 states 3500 Pa, but we found no published limit for a small moving load on dual glass, near an edge or a gap.
5. **Grip on dusty glass.** The friction papers test dry and wet panels. Ours carry dust and, after the first water, mud.
6. **Coverage right up to the frame.** The planner treats the tool as a circle, while our brush is a wide strip. No reference reports how much dirt stays beside the frame, and we have not measured our frame lip height.
7. **A fail-safe at the edge.** The products name their edge sensors but give no detection rate, stopping distance or behaviour when a sensor fails.
8. **Refilling water or swapping a battery by UAV.** The UAV examples carry, place or collect. None describes a refill connection.
9. **One full run without a person.** No reference publishes a complete record of coverage, scratches and falls for one autonomous run, which is how we define "done".

## What this entry commits us to, and what is still open

**Commits us to:**

- Studying the shortlisted examples first in the theory entries, one subsystem at a time.
- Requiring $\mu_s \ge 0.414$ as the hard limit and aiming for 0.621, on our own glass, before we trust any track.
- Starting the slide test with rubber of Shore A35 or softer, with flat, hexagon and zigzag treads.
- Starting the scratch test with silicone foam, with nylon as a comparison.

**Still open:**

- Dry or wet cleaning, friction alone or added downforce, and which sensors we use. This entry does not decide them.
- Site values that are NULL in `data/raw/mist_site_panel.csv` and affect these choices: glass type and coating, frame lip height, gap between upper and lower modules, height difference between neighbouring modules, midday glass temperature, and friction and scratch results on our glass.
- The gap along the row, which is approximate and needs a caliper measurement.
- Full papers still to read: #14, #20, #22, #23, #31 and the wear study behind #24 (listed in `data/raw/papers/README.md`). Their scores may change.
- A second person should score the examples independently before we mark this entry "audited".

## References

Pages opened on 2026-12-24 unless a note says otherwise.

- [R1] #15, Applied Sciences 12(13), 6605, 2022. https://doi.org/10.3390/app12136605 (full text)
- [R2] #16, Applied Sciences 14(1), 145, 2023. https://doi.org/10.3390/app14010145 (full text; sections 5.2, 5.3 and 6, and Figures 9, 11 and 12)
- [R3] #17, INTELLECT 2017, IEEE. https://doi.org/10.1109/INTELLECT.2017.8277631 (bibliographic record only; technical details from our catalogue)
- [R4] "Accelerated testbed for studying the wear, optical and electrical characteristics of dry cleaned PV solar panels", Solar Energy 146, 8 to 19, 2017. https://doi.org/10.1016/j.solener.2017.02.014 (bibliographic record, and a search summary of the abstract at https://sindex.sdl.edu.sa/esploro/outputs/journalArticle/Accelerated-testbed-for-studying-the-wear/9923836108331)
- [R5] #14, Mechatronics 68, 102372, 2020. https://doi.org/10.1016/j.mechatronics.2020.102372 (bibliographic record, and a search summary of the abstract)
- [R6] #28, original repository. https://github.com/nobleo/full_coverage_path_planner (README and licence)
- [R7] #2, product page. https://circle-bird-kl6j.squarespace.com/ifbot-m20
- [R8] #13, brochure, MR-T1 parameter table and "Product advantages". https://www.vmaxpowerpv.com/uploads/MULTIFIT-Automatic-Solar-Panel-Cleaning-Robot.pdf
- [R9] #4, press article, 2022. https://newatlas.com/drones/helios-solar-panel-cleaning-drones
- [R10] #19, Frontiers in Robotics and AI 12, 1606774, 2025. https://doi.org/10.3389/frobt.2025.1606774 (searched for the relevant passages)
- [R11] #23, Journal of Applied Research and Technology 22(4), 536 to 547, 2024. https://doi.org/10.22201/icat.24486736e.2024.22.4.2440 (bibliographic record only)
- [R12] #20, ICRAS 2022, 138 to 143. https://pure.kfupm.edu.sa/en/publications/design-and-implementation-of-an-autonomous-mobility-algorithm-for/ (search summary of the abstract; the page did not open for us)
- [R13] #25, arXiv 2509.10979, version 3. https://arxiv.org/abs/2509.10979 (preprint, searched for the relevant passages)
- [R14] #3, product page. https://circle-bird-kl6j.squarespace.com/ifbot-uav
- [R15] Solar Energy 321, 115344. https://doi.org/10.1016/j.solener.2026.115344 (abstract read; the statement on manual cleaning is from the press report https://www.pv-magazine.com/2026/11/24/rainfall-alone-cannot-eliminate-bird-dropping-soiling-on-solar-panels-study-finds/)
- [R16] #31, "UAV-Based Automatic Detection, Localization, and Cleaning of Bird Excrement on Solar Panels", IEEE Transactions on Systems, Man, and Cybernetics: Systems 55(3), 1657 to 1670, 2025. https://doi.org/10.1109/TSMC.2024.3506533 (abstract only)
- [R17] #9, press video page. https://interestingengineering.com/videos/this-little-tank-drives-over-solar-panels-to-scrub-them-clean
