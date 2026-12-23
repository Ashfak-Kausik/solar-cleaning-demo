# 01. Arm selection: xArm 6 over xArm 5

Revision 0.1, 21 December 2026.

## 1. Question

The earlier contact study used the UFACTORY xArm 5 because it is cheaper. This note checks whether five joints are enough for the placement task in `docs/00_objective_and_requirements.md`, using the real link lengths of both arms and the real reference module (LONGi LR5-72HPH-550M).

## 2. Method

Forward kinematics of both arms were built from UFACTORY's own parameters (`xarm_ros2`, `xarm_description/config/kinematics/default`). Both arms share the same first three links (base to J2 267 mm, upper arm 289.5 mm with a 53.5 mm offset, forearm 342.5 mm with a 77.5 mm offset), so any difference comes from the wrist. A flange-to-grasp offset of 212 mm was added for the F/T sensor and Gripper G2 (about 40 mm plus 172 mm, both TBV).

The task is to put the grasp centre on a point 96 mm above the glass (crawler half-height plus handle), with the tool axis along the glass normal. Damped least-squares IK solved this for each case. Two sweeps were run:

1. In-plane reach: tilt 10°, 23° and 35°; lower edge 0.30 to 0.90 m; shoulder height 0.456 m (Tracer 2.0 deck), 0.55 m (Stage A stand) and 0.632 m (Ranger Mini 3.0 deck); standoff 0.25 to 0.75 m. 495 cases per arm. Results: `sim/results/arm_reach_sweep.csv`.
2. Off-plane placement: the pick point moved 0 to 350 mm along the row (REQ-F-07 asks for ±350 mm). Results: `sim/results/arm_offplane_misalignment.csv`.

## 3. Results

### 3.1 In-plane reach is the same

With the target straight in front of the arm, both arms reach exactly the same set of poses, because the problem is planar and five joints are enough in a plane. For the Stage A stand (shoulder 0.55 m) and the reference table (23°, lower edge 0.45 m), the reachable standoff is 0.25 to 0.65 m. A lower edge of 0.90 m is out of reach from any of the three shoulder heights, so rooftop sites with high rows need a taller carrier deck.

### 3.2 Off-plane placement separates the two arms

When the pick point is off to the side, the xArm 5 must turn its base towards it. Its wrist can then only pitch in the arm's vertical plane, so the tool cannot stay normal to a tilted panel. The tilt error is

α = asin(sin θ · sin ψ), with ψ = atan(d / r),

where θ is the panel tilt, d the sideways offset and r the forward distance. The IK solutions agree with this formula to within 0.03°. The xArm 6 holds the tool exactly normal (error below 0.001°) at every offset, because its extra wrist joint absorbs the base rotation.

| Tilt | xArm 5 error at d = 100 mm | at d = 350 mm | offset where error reaches 1° |
|---|---|---|---|
| 10° | 1.7° | 5.2° | 58 mm |
| 23° | 4.1° | 12.2° | 24 mm |
| 35° | 6.3° | 18.9° | 16 mm |

A 12.2° error over a 0.30 m crawler means one side lands about 65 mm before the other. In the earlier contact study, a 60 mm misplacement already gave a 25.7 N glass force, above REQ-F-03.

![Tool tilt error against sideways pick offset](figures/arm_choice_tilt_error.png)

### 3.3 Payload margin

The flange load is Gripper G2 0.82 kg, F/T sensor 0.60 kg, wrist camera and bracket 0.09 kg, and crawler 1.03 kg (estimate), 2.54 kg in total. That is 51% of the xArm 6 payload (5 kg) and 85% of the xArm 5 payload (3 kg). REQ-A-01 sets a 60% limit, which only the xArm 6 meets.

### 3.4 Cost

xArm 6 with DC box: US$ 9,028.88. xArm 5 with DC box: US$ 6,500.10 (RobotShop, December 2026). The difference is about US$ 2,530.

## 4. Decision

The xArm 6 is chosen. The xArm 5 could only place the crawler squarely if the base were driven to face each pick point exactly (within 24 mm at 23° tilt), which moves all the precision into the carrier and still breaks the payload limit. The price difference buys full tool orientation and a 49% payload margin.

## 5. Open items

1. Measure the real F/T plus G2 stack height and update the 212 mm offset.
2. Repeat the contact simulation of `physics.html` with xArm 6 inertials.
3. Check J5 limits near the 35° tilt poses on the real arm.
