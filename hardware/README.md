# Hardware v0.1

Revision 0.1, 21 December 2026. The full parts list is `bom.csv` (one row per part, with maker, model, size, mass, power, interface, price, supplier, requirement and source). The links between units are in `interfaces.md`. This page gives each unit's key numbers and the three budgets. Values marked TBV are from datasheets or estimates and must be measured.

## 1. Units at a glance

| Unit | Stage A (confirmed) | Stage B (candidate) |
|---|---|---|
| Base | steel pedestal, shoulder at 0.55 m | AgileX Ranger Mini 3.0 (IP54, 100 kg payload, 48 V) |
| Arm | UFACTORY xArm 6 + DC control box | same |
| End effector | xArm Gripper G2 + 400 N F/T sensor + RealSense D405 | same |
| Camera head | RealSense D435i on a Dynamixel pan-tilt | same, on a mast |
| Crawler | tracked dry-cleaning crawler, 1.05 kg | same |
| Compute | existing lab workstation | Jetson Orin Nano Super |
| Site | 2 × LONGi LR5-72HPH-550M on a tilt-adjustable frame | real rooftop array |

## 2. Arm and end effector

| Item | Value |
|---|---|
| Arm | xArm 6: 6 DoF, 5 kg payload, 700 mm reach, ±0.1 mm repeatability, 12.5 kg, IP54 |
| Link lengths | base to J2 267 mm; upper arm 289.5 mm (53.5 mm offset); forearm 342.5 mm (77.5 mm offset); wrist 76 mm and 97 mm |
| Joint limits | J1, J4, J6 ±360°; J2 −117° to 116°; J3 −219° to 10°; J5 −97° to 180°; 180°/s max |
| Power | 24 V arm, 200 W typical, 400 to 500 W max; DC box input 24 to 72 V |
| Flange | DIN ISO 9409-1-A50 |
| Gripper | G2: 10 to 50 N grip, 84 mm stroke, 0.82 kg, 24 V 1.5 A, RS-485 |
| F/T sensor | 400 N / 20 Nm range, 0.4 N / 0.01 Nm resolution, 200 Hz, 0.6 kg |
| Flange load | 2.54 kg (51% of payload, REQ-A-01 limit 60%) |
| Why xArm 6 | see `docs/01_arm_selection.md` |

## 3. Crawler

| Item | Value |
|---|---|
| Envelope | about 300 × 260 × 90 mm (TBV in CAD) |
| Mass | 1.05 kg estimate: motors 0.21, cells 0.20, tracks and pulleys 0.16, chassis and handle 0.35, brush 0.10, electronics 0.03 (REQ-C-01: ≤ 1.2 kg) |
| Drive | 2 × Pololu 25D 227:1 HP 6 V with 48 CPR encoder; HTD 5M 36T pulleys (pitch radius 28.6 mm); 25 mm belts with silicone facing |
| Speed | 27 rpm × 2π × 0.0286 m = 0.081 m/s |
| Climb check at 35° | gravity along slope 1.05 × 9.81 × sin 35° = 5.9 N; per motor 0.085 N·m against a 1.67 N·m stall torque (5%) |
| Grip check at 35° | needs belt-to-glass friction above tan 35° = 0.70; silicone on clean glass is usually higher, but dust lowers it (TBV, REQ-C-02 test) |
| Battery | 4 × Samsung INR18650-35E as 2S2P: 7.2 V, 6.7 Ah, 48 Wh |
| Runtime | about 7.1 W draw (TBV) gives 5.4 h with 80% usable energy, far above REQ-C-03; a 2S1P pack is an option if mass is tight |
| Control | ESP32-S3 (micro-ROS over Wi-Fi), 2 × DRV8874 drivers, BNO085 IMU, 4 × VL53L1X edge sensors |
| Cleaning | dry microfibre roller, width about 0.26 m (no water in Stage A) |
| Cleaning time per table | 5 lanes × 4.58 m ≈ 22.9 m at 0.08 m/s ≈ 4.8 min (REQ-F-05: ≤ 6 min) |

## 4. Sensors and compute

| Item | Value |
|---|---|
| Head camera | D435i: depth 87° × 58°, 1280 × 720 at up to 90 fps, best at 0.3 to 3 m, min range about 0.28 m, RGB 1920 × 1080, 90 × 25 × 25 mm, 72 g |
| Wrist camera | D405: 7 to 50 cm range, covers the last 0.15 m that the D435i cannot see (TBV) |
| Pan-tilt | 2 × Dynamixel XL430-W250-T (TBV) |
| Stage B computer | Jetson Orin Nano Super: 67 TOPS, 8 GB, 7 to 25 W, 103 × 90.5 × 34.8 mm, 176 g |

## 5. Base and carrier

| Option | Use | Key numbers | Verdict |
|---|---|---|---|
| Steel pedestal | Stage A | top plate at 0.283 m so the shoulder (J2) is at 0.55 m | confirmed |
| AgileX Scout Mini | none | payload 10 kg only, below the arm (12.5 kg) plus box (2.5 kg) | rejected |
| AgileX Tracer 2.0 | lab carrier tests | 100 to 150 kg payload, IP20/22, 24 V 30 Ah, about US$ 9,500 | candidate (indoor only) |
| AgileX Ranger Mini 3.0 | rooftop | 100 kg payload, IP54, 48 V 24 Ah, user power 46 to 50 V 15 A, about US$ 13,696 | preferred for Stage B |

## 6. Budgets

### 6.1 Cost (Stage A confirmed items only)

Computed from `bom.csv` in `budget_stageA.csv`. Exchange rate 1 US$ = ৳122 (TBV).

| Line | US$ | ৳ |
|---|---|---|
| Arm, gripper, F/T sensor | 14,162 | 17,27,800 |
| Sensing (cameras, pan-tilt, force plate) | 827 | 1,00,900 |
| Crawler | 364 | 44,400 |
| Power supply | 200 | 24,400 |
| Site (2 panels, frame, pedestal) | 336 | 41,000 |
| Subtotal | 15,888 | 19,38,400 |
| Import allowance, 30% of imported items (TBV) | 4,602 | 5,61,400 |
| Contingency, 10% | 2,049 | 2,50,000 |
| **Ceiling** | **22,539** | **27,49,800** |

Stage B candidates (Ranger Mini 3.0, Jetson, mast) add about US$ 14,100 before import costs and are not in the ceiling.

### 6.2 Mass

Flange load 2.54 kg of 5 kg. Crawler 1.05 kg of 1.2 kg. Stage B deck load: arm 12.5 + box 2.5 + head and mast about 5 + dock 1 = about 21 kg of the Ranger Mini's 100 kg.

### 6.3 Power

Stage A peak DC draw: arm 500 W + G2 36 W + pan-tilt about 12 W ≈ 550 W, within the 1000 W supply and the 672 W box output. Stage B: at 200 W typical arm draw plus about 60 W for compute and sensors, a 48 V 24 Ah pack (1152 Wh) gives roughly 4 h before driving losses, so REQ-S-03 (2 h) needs a drive test.
