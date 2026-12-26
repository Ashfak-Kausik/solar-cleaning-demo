# 00. Project brief (Phase 1: autonomous cleaner)

Revision 0.3, 27 December 2026: smaller prototype (Q30). Revision 0.2, 25 December 2026: the design review of that day changed the concept, the mass target, the water supply and the role of the UAV (decisions Q23 to Q29 in [notebook/decisions.md](../notebook/decisions.md)). Revision 0.1 is in the git history.

## Goal

We build a cleaner robot that cleans a 2 x 2 block of MIST rooftop panels (Astronergy ASTRO N5 590 W, CHSM72N(DG)/F-BH) on its own, after a person places it on the panels.

## Our concept

A **small tracked prototype** in the style of the Teinnova SR1 (Q23), not a final design:

- a tracked car, 937 x 651 x 238 mm over both brush units, with rollers of 600 mm, so 4 lanes on the block (Q30). It has one roller brush unit at the front (downhill) and one at the back (uphill). The back brush stays lifted and works only on the top strip and on wet droppings (Q29, proposed);
- it holds by friction only, without fans or suction cups, and is **rated for 25 deg**. Our full target range stays 0 to 30 deg (Q19, Q26);
- it changes lanes by itself on crossed tracks and never turns on the glass (Q24);
- **mass target: up to 15 kg** (Q25). The new model is **12.85 kg before wiring, hose and water** (Q30);
- **water comes through a hose,** with no tank on board. We clean dry at every tilt in our range and use water only on droppings (Q22, Q27).

## What "done" means

1. Full coverage: no spot on the four modules is left uncleaned.
2. No damage: no scratch on the glass or coating, no excessive load on the 2.0 mm glass.
3. No falling: the robot never slides or drops off the panels, on the lower or upper modules.
4. One run: it finishes the whole block on one battery charge. Water comes by hose, so there is no water fill to count (changed 2026-12-25).

## Role of the UAV (Phase 2)

The UAV places the robot on the block, and picks it up at the end or after a fault. It **never moves the robot between lanes** and does not carry it back for each refill (Q24). Open, for our supervisors: who connects the hose, and what the UAV still supplies if water comes by hose (Q27).

## Out of scope for now

UAV carrying and docking, and other refinements. We keep them in mind but do not design for them yet.

## Open decisions

The three open decisions of revision 0.1 now have answers: which example we follow (Q23), dry or wet (Q22, Q27), and how the robot holds on (friction, Q26). Open now:

1. The tracks meet our pressure limit only with the centre of mass 15 mm uphill, and the crossed tracks have almost no mass margin (Q30).
2. The roller length and the brush force (Q28), and whether the back brush harms our tracks (Q29).
3. The hose: drag, weight, length and water pressure (Q27).
4. Safety: no run on a slope until safety findings 1 to 6 of the [status review](status_review_2026-12-25.md) are closed, and no power until finding 7 is closed.
5. How the robot holds when it stops or loses power. The model now has a spring-applied holding brake in each track motor, but it cannot hold the robot until the drive sprocket locks to the motor shaft (Q30).
6. The drive sprocket does not lock to the motor shaft and has no teeth, one line from above cannot stop a fall over the side edge, and the drive motors need a water rating (Q30).
7. Camera, edge sensor type, friction on dusty and wet-dusty glass, and slip detection (Q30, issues 5 to 8).
8. The open points from the parts list, and how we find droppings (Q30, points 9 to 18).

## Source of facts

All panel and site numbers come from `data/raw/mist_site_panel.csv` in this repo. If we need a number that is not there, we add a row first.
