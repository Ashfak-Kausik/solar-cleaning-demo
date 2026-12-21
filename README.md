# PV cleaning robot: mobile manipulator with a handoff crawler

A research robot for dry cleaning of ground and rooftop solar arrays in Bangladesh. An arm places a small cleaning crawler on each PV table, lets it clean, takes it back and moves on. Work with Dr. Ahsan Kabir (MIST EECE). Author: MD Ashfakul Karim Kausik (Ashfak).

## Live pages

- Mission console (kinematic demo): https://ashfak-kausik.github.io/solar-cleaning-demo/
- Contact dynamics study: https://ashfak-kausik.github.io/solar-cleaning-demo/physics.html

## Repository

| Path | Contents |
|---|---|
| `docs/00_objective_and_requirements.md` | objective (Stage A lab platform, then Stage B rooftop), reference panel, numbered requirements |
| `docs/01_arm_selection.md` | why xArm 6 and not xArm 5 (kinematics, payload, cost) |
| `docs/02_roadmap.md` | simulation to SOLIDWORKS to deployment, with exit checks |
| `docs/proposal_short.pdf` | 6-page research proposal |
| `hardware/bom.csv` | parts list v0.1: every part with size, mass, power, interface, price, source |
| `hardware/README.md` | unit specs and the cost, mass and power budgets |
| `hardware/interfaces.md` | mechanical, electrical and data interfaces between units |
| `sim/` | simulation results |
| `cad/`, `software/` | planned SOLIDWORKS models and ROS 2 packages |

## Reference panel

LONGi Hi-MO 5 LR5-72HPH-550M (2278 × 1134 × 35 mm, 27.5 kg, 3.2 mm tempered glass), one of the most widely installed modules in Bangladesh. All geometry is built around it.

## Status

December 2026: objective, requirements, arm choice and BOM v0.1 done; CAD next.
