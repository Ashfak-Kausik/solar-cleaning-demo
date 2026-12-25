# Solar Cleaning Robot (MIST)

An autonomous cleaning robot for the rooftop PV arrays at MIST, Dhaka.

## Where we are

Phase 1 (now): we build an autonomous cleaner that cleans a 2 x 2 block of MIST panels (two modules along the row, two up the slope) completely, without scratching the glass and without falling, in one run. A person places it and takes it away.

Phase 2 (later): a UAV places the cleaner on the panels, and picks it up after cleaning or on a fault. It does not move it between lanes.

Our main concept since 25 December 2026 is a small tracked prototype with two brush units, rated for 25 deg, with water from a hose (decisions Q23 to Q29). Nothing has been built yet.

Our [status review of 25 December 2026](docs/status_review_2026-12-25.md) says what changed, what is open, and which safety points we must fix. The [longer review of 24 December](docs/status_review_2026-12-24.md) sums up entries 00 to 07 for the earlier concepts.

## Our panel

Astronergy ASTRO N5, 590 W, model CHSM72N(DG)/F-BH: 2278 x 1134 x 30 mm, 2.0 mm front and back glass, aluminium frame. Site A tilt 22.5 deg, about 50 mm gap between modules in a row. Full specifications, sources and open (NULL) values are in `data/raw/mist_site_panel.csv`. Our [glossary](docs/glossary.md) explains its columns and words.

## Demo

Live demo: https://ashfak-kausik.github.io/solar-cleaning-robot/ (source: `index.html`, screenshots in `docs/demo_screenshots/`). It shows an **earlier concept**, not the one of decision Q23. It is a kinematic illustration of our Phase 1 and Phase 2 plan, not a physics simulation. Our old arm demo is in `archive/arm-concept/demo/`.

For sharing: [video of our Phase 2 mission at 4x speed](docs/demo_phase2.mp4) and a [15 s GIF of the cleaning](docs/demo_cleaning.gif), shown at 2x speed.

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
| tests/ | lab and roof test protocols; the ten lab tests are in [docs/test_plan.md](docs/test_plan.md) |
| data/ | raw and processed measurements |
| archive/arm-concept/ | our earlier arm + crawler concept, demo console and contact study (not active) |

## Workflow

1. Aligned examples catalogue and site/panel facts (`data/raw/`).
2. Theory and parts selection side by side.
3. 2 x 2 test rig in the lab, early slide and scratch tests.
4. Simulation to fix size, payload and parts.
5. CAD, build, lab tests, roof deployment.
