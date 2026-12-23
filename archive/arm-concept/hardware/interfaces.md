# Interface control (ICD) v0.1

Revision 0.1, 21 December 2026. This file lists every mechanical, electrical and data link between the units, so that each unit can be designed and bench-tested on its own. Values marked TBV must be measured on the real part.

## 1. Units

| Unit | Stage A form | Stage B form |
|---|---|---|
| U1 Base | fixed steel pedestal next to the test table | AgileX Ranger Mini 3.0 carrier (candidate) |
| U2 Arm | xArm 6 with Gripper G2, F/T sensor and D405 wrist camera | same |
| U3 Crawler | tracked dry-cleaning crawler, about 1.0 kg | same |
| U4 Camera head | D435i on a two-servo pan-tilt | same, on a 1.2 m mast (TBV) |
| U5 Dock | crawler cradle with charge contacts | same, on the carrier deck |
| U6 Compute | lab workstation | Jetson Orin Nano Super on the carrier |

## 2. Mechanical interfaces

| ID | From / to | Interface | Value |
|---|---|---|---|
| M1 | U1 / U2 | arm base bolt pattern | xArm base, Ø126 mm footprint, bolt pattern from UFACTORY drawing (TBV) |
| M2 | U2 flange / F/T sensor | flange | DIN ISO 9409-1-A50 |
| M3 | F/T sensor / G2 | tool flange | UFACTORY standard; stack height TBV (about 40 mm assumed) |
| M4 | G2 fingers / U3 handle | grasp | custom fingers close on a 30 mm handle (TBV); handle accepts ±20 mm misalignment (REQ-C-05) |
| M5 | U3 / glass | contact | two silicone-faced belts only (REQ-F-04) |
| M6 | U3 / U5 | dock | V-cradle, self-centring to ±20 mm; two pogo pins on the crawler underside |
| M7 | U4 / U1 | camera head mount | 1/4-20 on the pan-tilt bracket |

## 3. Electrical interfaces

| ID | Link | Voltage | Current / power | Connector |
|---|---|---|---|---|
| E1 | mains / 48 V PSU (Stage A) | 230 V AC to 48 V DC | 1000 W max | screw terminal |
| E2 | 48 V bus / xArm DC control box | 24 to 72 V DC in | 672 W max box output | UFACTORY DC input |
| E3 | box / arm | 24 V DC | 200 W typical, 400 to 500 W max | UFACTORY arm cable |
| E4 | arm tool I/O / G2 and F/T | 24 V | G2 1.5 A | arm tool connector |
| E5 | 48 V bus / pan-tilt | 12 V via DC/DC | under 1 A (TBV) | U2D2 power hub |
| E6 | U5 dock / U3 battery | 8.4 V charge | 1 A (TBV) | pogo pins |
| E7 | U3 pack / motors | 7.2 V nominal, PWM limited to 6 V mean | 2 A stall per motor | JST |
| E8 | Ranger Mini user power / E2 (Stage B) | 46 to 50 V | 15 A max | XT60 (TBV) |
| E9 | emergency stop | arm box E-stop | cuts arm power | UFACTORY E-stop |

## 4. Data interfaces

| ID | Link | Medium | Rate | Content |
|---|---|---|---|---|
| D1 | U6 / arm box | Ethernet | 250 Hz servo stream (TBV) | joint states, commands (xarm_ros2) |
| D2 | U6 / F/T sensor | via arm box | 200 Hz | wrist wrench |
| D3 | U6 / D435i | USB 3 | 30 fps | RGB, depth, IMU |
| D4 | U6 / D405 | USB 3 | 30 fps | wrist RGB, depth |
| D5 | U6 / pan-tilt | USB (U2D2) | 50 Hz | servo angles |
| D6 | U6 / U3 crawler | Wi-Fi, micro-ROS | 50 Hz | track speed, encoder, IMU, edge ranges, battery |
| D7 | force plate / U6 | USB serial | 1 kHz | glass normal force (test only) |
| D8 | U6 / carrier (Stage B) | CAN | 50 Hz | base velocity, odometry, battery |

## 5. Frames

All software uses one tree: `site` (table lower-left corner, x along the row, z up), `base` (arm J1 axis at floor), `link_base`, `link_eef`, `tcp` (grasp centre), `cam_head`, `cam_wrist`, `crawler`. The tool z axis points into the glass during placement.
