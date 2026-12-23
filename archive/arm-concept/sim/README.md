# Simulation

| File | What it holds |
|---|---|
| `results/handoff_scenarios.csv` | MuJoCo contact runs of the crawler handoff (xArm 5 model): forces, errors, pass or fail per scenario |
| `results/arm_reach_sweep.csv` | IK reach of xArm 6 and xArm 5 over tilt, edge height, shoulder height and standoff (495 cases) |
| `results/arm_offplane_misalignment.csv` | tool tilt error when the pick point is off to the side |

The contact study is explained on `../physics.html`. Next: rebuild it with xArm 6 inertials and the CAD crawler as a digital twin.
