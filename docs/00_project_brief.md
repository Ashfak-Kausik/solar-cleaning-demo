# 00. Project brief (Phase 1: autonomous cleaner)

Revision 0.1, 23 December 2026.

## Goal

We build a cleaner robot that cleans a 2 x 2 block of MIST rooftop panels (Astronergy ASTRO N5 590 W, CHSM72N(DG)/F-BH) on its own, after a person places it on the panels.

## What "done" means

1. Full coverage: no spot on the four modules is left uncleaned.
2. No damage: no scratch on the glass or coating, no excessive load on the 2.0 mm glass.
3. No falling: the robot never slides or drops off the panels, on the lower or upper modules.
4. One run: it finishes the whole block on one battery charge (and one water fill, if we use water).

## Out of scope for now

UAV carrying and docking, weight optimisation, and other refinements. We keep them in mind but do not design for them yet.

## Open decisions

1. Which aligned example we follow (IFBOT-like bar robot, Helios-like tracked crawler, or another).
2. Dry brush or wet cleaning.
3. How the robot stays on the slope (track friction alone, or added downforce or suction).

## Source of facts

All panel and site numbers come from `data/raw/mist_site_panel.csv` in this repo. If we need a number that is not there, we add a row first.
