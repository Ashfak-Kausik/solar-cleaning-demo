# Parts and materials list

Status: **draft, not final**. Date: 2026-12-27. Version: 0.2. Belongs to the small prototype of decision Q30.

This is a living file. Sizes and parts change when our calculations, tests, prices or stock change. We do not order anything from this list until its status is "final".

## How to read the status

| Status | Meaning |
|---|---|
| drawn | In our 3D model, with a size and a specification. No product chosen yet. |
| proposed | Not in the 3D model yet, or an open choice between options. |
| tested | Our own test has confirmed it. |
| final | Chosen, checked for stock and price, ready to order. |

Masses are for one piece. They come from the 3D model, and those for bought parts are guesses until we have a datasheet.

## 1. Driving

| Part | Specification | Qty | Mass (g) | Status | What can change it |
|---|---|---|---|---|---|
| Track drive motor | 24 V DC gearmotor, 37 mm, 2 Nm rated, encoder, spring-applied holding brake, 10 mm D-shaft | 2 | 400 | drawn | Final mass, tilt. Needs a water rating. |
| Main track belt | Rubber, 70 mm wide, 6 mm thick, loop about 1030 mm, drive teeth and centre guide teeth | 2 | | drawn | Grip test, pressure limit, local stock |
| Track rubber | Soft rubber. Hardness and tread open. | | | proposed | Grip test: clean, dusty and wet |
| Drive sprocket | 50 mm, PA12 or aluminium 6061 | 2 | | drawn | **Must be redesigned:** no teeth yet, and it does not lock to the shaft |
| Road wheels | PA12 or aluminium 6061, 5 on each side | 10 | | drawn | Belt choice (guide groove) |
| Idler wheels with tensioners | 50 mm, one on each side | 2 | | drawn | Belt choice |

## 2. Changing lanes

| Part | Specification | Qty | Mass (g) | Status | What can change it |
|---|---|---|---|---|---|
| Crossed track unit | Mini rubber track, 102 mm wide, 190 mm contact, 24 V hub motor with holding brake | 2 | 600 | drawn | **Must become larger:** almost at the pressure limit |
| Lift actuator | Linear actuator, 24 V, 20 mm stroke, 150 N, self-locking screw, two 8 mm guide rods | 2 | 200 | drawn | Final mass, measured frame lip |

## 3. Brushing

| Part | Specification | Qty | Mass (g) | Status | What can change it |
|---|---|---|---|---|---|
| Roller brush | Soft nylon, 600 mm long, 90 mm running diameter (96 mm free), 46 mm bore | 2 | 290 | drawn | Scratch test, dropping test |
| Brush motor | 24 V tubular gearmotor, 40 mm, about 0.4 Nm, 300 rpm, thermal cut-off | 2 | 260 | drawn | Measured brush drag |
| Brush lift servo | 20 kg-cm (about 2 Nm), metal gears, IP66, 6 V | 4 | 60 | drawn | Brush unit mass |
| Float spring | Torsion spring, 2 mm wire, 16 mm coil, 4 turns, about 0.7 Nm | 4 | | drawn | Brush force test |
| Hood | Polycarbonate or PETG | 2 | | drawn | |
| Soft skirt | Strip brush, 600 mm, 0.15 mm nylon | 2 | | drawn | |

## 4. Water

| Part | Specification | Qty | Mass (g) | Status | What can change it |
|---|---|---|---|---|---|
| Spray valve | 24 V solenoid, 1/4 in, normally closed, IP65 | 2 | 150 | drawn | Flow test |
| Sprinkler bar | PVC or 304 stainless | 2 | | drawn | Flow test |
| Hose swivel | Brass elbow, turns 360 deg | 1 | 120 | drawn | Hose size |
| Water hose | 20 m with a shut-off, 14 mm outside | 1 | | drawn | Distance to the tap, hose pull |

## 5. Control and sensing

| Part | Specification | Qty | Mass (g) | Status | What can change it |
|---|---|---|---|---|---|
| Low-level controller | The model has one sealed box, 180 g. Proposal: **ESP32-S3** for motors, encoders, brakes, valves and edge stop. | 1 | 180 | proposed | Number of pins, team experience |
| High-level computer | Proposal: **Raspberry Pi 5** for the camera, path planning, logging and later the learned policy | 1 | | proposed | Not needed for the first driving tests |
| Motor drivers | Rated for at least 36 V, with current sensing. The common BTS7960 module is **not suitable**: its limit is 27.5 V, and our full battery reaches 29.2 V. | 6 motors and 2 lift actuators | | proposed | Motor stall current, actuator current |
| Camera | Looks at the glass ahead of the front brush, to find droppings. **Not in the 3D model yet.** | 1 | | proposed | Detection test in sunlight, water on the lens |
| Edge sensor | Downward distance sensor, IP65. The model assumes time-of-flight (light). **Ultrasonic is the safer first choice to test**, because clean glass reflects light away. | 6 | 12 | proposed | Edge test on a real panel, dry and wet |
| IMU | 6 or 9 axis, for tilt and heading | 1 | | drawn | |
| Radio | Stops the robot when the signal is lost | 1 | | drawn | |

## 6. Power and safety

| Part | Specification | Qty | Mass (g) | Status | What can change it |
|---|---|---|---|---|---|
| Battery | 24 V class, 8-cell LiFePO4, 3 Ah, IP67, BMS with temperature cut-off, 10 A fuse | 1 | 800 | drawn | Energy budget |
| Power box | 10 A main fuse, one fuse for each branch, 24 V to 6 V converter | 1 | 200 | drawn | Add 5 V for the computer |
| Safety relay | 24 V DC, manual reset, force-guided contacts | 1 | 180 | drawn | Someone qualified should check the circuit |
| Emergency stop | 22 mm mushroom button, IP65, twist to release | 1 | 60 | drawn | |
| Wireless stop | 24 V receiver, stops when the signal is lost | 1 | | drawn | |
| Key switch | 22 mm, 24 V DC, 16 A, IP65 | 1 | 55 | drawn | |
| Charge port | 2-pin sealed socket, IP67, 10 A, 5 A fuse | 1 | 30 | drawn | |
| Charger | LiFePO4, 8 cells, 29.2 V, about 1 A | 1 | | drawn | |
| Fall protection | Side lines or a side barrier, and a line from above | | | proposed | **Open.** Someone qualified must choose it. |

## 7. Body

| Part | Material | Status |
|---|---|---|
| Tub, deck, carry frame | Aluminium 6061-T6 | drawn |
| Top shell | ABS, thermoformed, or printed in PETG | drawn |
| Screws | Stainless M4, M5 and M6 with locknuts, M8 shoulder bolts for the brush hinges | drawn |

## Still to add

1. A product name, supplier and price in BDT for each part.
2. Wiring, connectors and their mass.
3. The parts of the full system: small water tank, UAV lifting point, battery swap.

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-12-27 | First list, from the 3D model of Q30 |
| 0.2 | 2026-12-27 | Drivers added for the 2 lift actuators |
