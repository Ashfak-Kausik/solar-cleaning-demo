# 00. Objective and requirements

Revision 0.1, 21 December 2026. Author: MD Ashfakul Karim Kausik (Ashfak), with Dr. Ahsan Kabir (MIST EECE).

This file fixes what the robot is for before any part is bought. Every part in `hardware/bom.csv` and every test in the plan traces back to a numbered requirement here. A value marked **TBV** (to be verified) is taken from a datasheet or estimate and must be measured on the real part before it is relied on.

## 1. Objective

The project runs in two stages. Stage A comes first and is the only stage whose parts are inside the confirmed budget.

### 1.1 Stage A: lab research platform (confirmed)

Build a bench-scale version of the full handoff loop at MIST: a fixed arm stand next to one real PV table, a cleaning crawler, a camera head and a dock. The arm must pick the crawler from the dock, place it on the tilted glass, let it clean the table, retrieve it and return it to the dock, with measured contact forces. Stage A answers the research questions of the proposal (safe placement on tilted glass, perception of the panel edge, crawler coverage) under controlled conditions.

### 1.2 Stage B: rooftop field prototype (candidate)

Put the same arm, gripper and crawler on a mobile carrier and run the loop on two or more tables of a real rooftop array in Dhaka. Stage B adds outdoor perception, navigation between rows and weather. Its carrier and computer are listed in the BOM as candidates and are not in the confirmed budget.

## 2. Reference site

### 2.1 Reference module

All geometry is built around one real, widely installed module, so the robot is designed for panels that exist in Bangladesh rather than for an invented size.

| Item | Value | Source |
|---|---|---|
| Module | LONGi Hi-MO 5, LR5-72HPH-550M | LONGi datasheet |
| Why this one | LONGi Hi-MO 5 modules are supplied to large BD plants (for example the 280 MW Teesta/Beximco plant) and are the most common 540 to 550 W module sold by BD retailers | news reports, bdstall, bdtronics |
| Cells | 144 half-cut mono PERC cells, M10 wafer | datasheet |
| Size (L × W × H) | 2278 × 1134 × 35 mm (older batches 2256 × 1133 × 35 mm) | datasheet, TBV on the bought panel |
| Mass | 27.5 kg (older batches 27.2 kg) | datasheet, TBV |
| Front glass | 3.2 mm coated, tempered | datasheet |
| Frame | anodised aluminium, 35 mm | datasheet |
| Rated front static load | 5400 Pa | series datasheet, TBV for this model |
| BD price (Dec 2026) | about ৳10,600 to ৳16,500 per module | bdstall, bdtronics |

The glass load rating is used only as an upper bound. The robot's own force limit (REQ-F-03) is set far below it, because the real risk is a point load and micro-cracks in cells, not a uniform pressure.

### 2.2 Reference table (Stage A)

| Item | Value |
|---|---|
| Layout | 2 modules in landscape, side by side |
| Slope length (up the tilt) | 1.134 m |
| Row length | about 4.56 m plus a 20 mm gap |
| Tilt | 23° (Dhaka latitude, 23.8° N); test also at 10° and 35° |
| Lower edge height | 0.45 m above floor (adjustable 0.30 to 0.90 m in tests) |
| Cleaning pattern | 5 lanes along the row at 0.24 m pitch, about 22.9 m path |

### 2.3 Reference rooftop (Stage B)

Fixed-tilt rows of the same module, tilt 10° to 25°, lower edge 0.3 to 0.9 m, row aisle at least 0.9 m. The site will be chosen with Dr. Ahsan Kabir; its survey becomes revision 0.2 of this file.

## 3. Requirements

Verification: **T** test, **A** analysis or simulation, **I** inspection, **D** demonstration.

### 3.1 Function

| ID | Requirement | Verify |
|---|---|---|
| REQ-F-01 | The arm shall place the crawler on the reference module at tilts of 10°, 23° and 35° with the crawler flat on the glass (all four wheels or both tracks in contact). | T |
| REQ-F-02 | Placement position error shall be at most 10 mm along and across the slope. | T |
| REQ-F-03 | Normal force on the glass during placement and release shall stay below 25 N peak at 1 kHz sampling and below 15 N held for more than 0.1 s. | T, A |
| REQ-F-04 | No part of the robot except the crawler's wheels or tracks shall touch the glass. | T, I |
| REQ-F-05 | The crawler shall clean one Stage A table in at most 6 minutes and shall cover at least 95% of the glass area. | T |
| REQ-F-06 | The crawler shall not leave the glass: it shall stop within 30 mm of any edge it detects. | T |
| REQ-F-07 | The arm shall retrieve the crawler from any point of the lower edge within ±0.35 m of the nominal pick point. | T |
| REQ-F-08 | The full Stage A loop (dock, place, clean, retrieve, dock) shall run 20 times in a row without human help. | D |
| REQ-F-09 | A misplaced or slipping crawler shall be detected within 0.5 s and the loop shall stop safely. | T |

### 3.2 Arm and gripper

| ID | Requirement | Verify |
|---|---|---|
| REQ-A-01 | Payload at the flange (gripper, force sensor, crawler) shall be at most 60% of the arm's rated payload. | A |
| REQ-A-02 | The arm shall reach every placement pose of REQ-F-01 and REQ-F-07 from one base position with full tool-axis control (tool normal to the glass). | A, T |
| REQ-A-03 | The gripper shall hold the crawler at the handle with a force at least 2 times the slip threshold found in simulation (5.5 N), and shall open over at least 0.5 s on release. | A, T |
| REQ-A-04 | A 6-axis force/torque sensor shall measure wrist force at 200 Hz or faster for guarded touch and release. | I |

### 3.3 Perception

| ID | Requirement | Verify |
|---|---|---|
| REQ-P-01 | The camera head shall find the lower edge and tilt of the module to within 10 mm and 1° at 0.5 to 2 m range. | T |
| REQ-P-02 | A wrist camera shall see the crawler handle and the panel edge during the final 0.15 m of approach. | T |
| REQ-P-03 | Perception shall work under indoor light in Stage A and under direct sun in Stage B. | T |

### 3.4 Crawler

| ID | Requirement | Verify |
|---|---|---|
| REQ-C-01 | Crawler mass shall be at most 1.2 kg, including battery. | I |
| REQ-C-02 | The crawler shall hold its position without slipping on dry, dusty glass at 35° tilt with motors braked. | T |
| REQ-C-03 | Battery shall last for at least 3 tables (about 70 m of travel) per charge. | A, T |
| REQ-C-04 | The crawler shall use no water in Stage A (dry brush and microfibre). | I |
| REQ-C-05 | The crawler shall have a handle that the gripper grasps with a tolerance of at least ±20 mm in every direction. | T |

### 3.5 Safety and power

| ID | Requirement | Verify |
|---|---|---|
| REQ-S-01 | A hardware emergency stop shall cut arm power within 0.1 s. | T |
| REQ-S-02 | The arm shall run in collaborative mode with a speed limit of 0.25 m/s near the glass. | I |
| REQ-S-03 | Stage A shall run from mains through a 48 V DC supply; Stage B shall run from the carrier battery for at least 2 hours. | A |
| REQ-S-04 | The Stage B carrier shall be rated at least IP54 for dust and rain spray. | I |

### 3.6 Budget

| ID | Requirement | Verify |
|---|---|---|
| REQ-B-01 | The confirmed budget covers Stage A parts only. Stage B parts stay candidates until Stage A passes REQ-F-08. | I |

## 4. Trace to the parts list

Each row of `hardware/bom.csv` names the requirements it serves in its `req` column. The arm choice is argued in `docs/01_arm_selection.md`.
