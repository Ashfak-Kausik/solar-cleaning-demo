# Solar Cleaning Robot (MIST)

An autonomous cleaning robot for the rooftop PV arrays at MIST, Dhaka.

## Where we are

Phase 1 (now): we build an autonomous cleaner that cleans a 2 x 2 block of MIST panels (two modules along the row, two up the slope) completely, without scratching the glass and without falling, in one run. A person places it and takes it away.

Phase 2 (later): a UAV places the cleaner on the panels, and picks it up after cleaning or on a fault. It does not move it between lanes.

Our main concept since 25 December 2026 is a small tracked prototype with two brush units, rated for 25 deg, with water from a hose (decisions Q23 to Q29). On 27 December we made it smaller to cut cost and weight: 12.85 kg before wiring, hose and water, 937 x 651 x 238 mm, and 4 lanes on the block (Q30). Nothing has been built yet.

Our [status review of 25 December 2026](docs/status_review_2026-12-25.md) says what changed, what is open, and which safety points we must fix. The [longer review of 24 December](docs/status_review_2026-12-24.md) sums up entries 00 to 07 for the earlier concepts.

## Our panel

Astronergy ASTRO N5, 590 W, model CHSM72N(DG)/F-BH: 2278 x 1134 x 30 mm, 2.0 mm front and back glass, aluminium frame. Site A tilt 22.5 deg, about 50 mm gap between modules in a row. Full specifications, sources and open (NULL) values are in `data/raw/mist_site_panel.csv`. Our [glossary](docs/glossary.md) explains its columns and words.

Our [parts and materials list](docs/parts_list.md) for the prototype is a **draft and will change**. We order nothing from it yet.

## Demo

Live demo: https://ashfak-kausik.github.io/solar-cleaning-robot/ (source: `index.html`). It shows the smaller prototype of decision Q30. **It is an animation, not a physics simulation.** It has two modes:

- **Full system (main mode):** the UAV places the robot on the panels, the robot cleans 4 lanes, the UAV refills its battery and water, and then takes it back.
- **First prototype:** the cleaner alone, fed with water through a hose. A person places it.

Our old arm demo is in `archive/arm-concept/demo/`.

From an **earlier version** of the demo, not updated yet: [video of our Phase 2 mission at 4x speed](docs/demo_phase2.mp4), a [15 s GIF of the cleaning](docs/demo_cleaning.gif) at 2x speed, and the screenshots in `docs/demo_screenshots/`.

## 3D model

Open the 3D model: https://ashfak-kausik.github.io/solar-cleaning-robot/robot3d.html

Turn it, take it apart, and tap a part to see its name. It is a **draft** that we update when the design changes. The STEP file for SOLIDWORKS is [cad/robot.step](cad/robot.step). **Nothing should be built from it yet.**

[Parts selection (not finalized)](docs/parts_list.md)

## Folders

| Folder | What we keep there |
|---|---|
| docs/ | project brief, requirements, measurement and test plans, status review, meeting notes. Our decisions are in [notebook/decisions.md](notebook/decisions.md) |
| [notebook/](notebook/) | our theory notebook: reasoning, decision log and check scripts, the single source of truth for the design |
| theory/ | pen-and-paper formulations, derivations, hand calculations (scans or LaTeX) |
| analysis/ | Python scripts and notebooks that check the theory with numbers |
| sim/ | simulation models and results |
| cad/ | SOLIDWORKS files and exported STEP/STL |
| firmware/ | robot control code |
| tests/ | lab and roof test protocols; the eleven lab tests are in [docs/test_plan.md](docs/test_plan.md) |
| data/ | raw and processed measurements |
| archive/arm-concept/ | our earlier arm + crawler concept, demo console and contact study (not active) |

## Workflow

1. Aligned examples catalogue and site/panel facts (`data/raw/`).
2. Theory and parts selection side by side.
3. 2 x 2 test rig in the lab, early slide and scratch tests.
4. Simulation to fix size, payload and parts.
5. CAD, build, lab tests, roof deployment.
