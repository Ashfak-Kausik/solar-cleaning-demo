# 02. Roadmap: simulation to SOLIDWORKS to deployment

Revision 0.1, 21 December 2026. Each step ends with a check that must pass before the next step starts. Steps 1 to 7 are Stage A; steps 8 to 10 are Stage B.

| Step | Work | Output | Exit check |
|---|---|---|---|
| 0 | Objective, requirements, arm choice, BOM v0.1 | `docs/00`, `docs/01`, `hardware/` | reviewed with Dr. Ahsan Kabir and the MAVIROV team |
| 1 | Kinematic demo and first contact study | `index.html`, `physics.html` | done (xArm 5 model) |
| 2 | SOLIDWORKS: bought parts from datasheets, then test table, pedestal, crawler, handle, dock, gripper fingers | STEP files in `cad/` | crawler mass ≤ 1.2 kg in the model; handle tolerance ±20 mm checked |
| 3 | CAD to URDF/MJCF; digital twin in MuJoCo with xArm 6 | `software/pvc_description`, `sim/` | contact study repeated: REQ-F-02, REQ-F-03 pass in simulation |
| 4 | Buy Stage A parts; build test table and pedestal | lab rig | panel measured; table tilt within ±0.5° |
| 5 | Bench tests per unit: arm with F/T guarded touch on a force plate; crawler on tilted glass; camera edge detection | test logs | REQ-F-03, REQ-C-02, REQ-P-01 pass on hardware |
| 6 | Integration: full loop under ROS 2 | `software/` | REQ-F-08: 20 loops in a row |
| 7 | Sim-to-real check: compare measured forces with the twin; tune | report | force error between twin and rig below 20% (target) |
| 8 | Stage B carrier and Jetson; outdoor perception | carrier rig | REQ-P-03, REQ-S-04 |
| 9 | Rooftop trial on two tables | field logs | full loop outdoors |
| 10 | Fleet data loop (continual learning, offline) | dataset, report | as in the full proposal, section 14.6 |
