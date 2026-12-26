# Status review, 25 December 2026

*Update of 27 December 2026: the prototype is smaller now. Decision Q30 has the new sizes, masses, track pressures and four more open issues. The text below describes the older 15.27 kg model.*

One page, after our design review. "E03" is notebook entry 03, "Q15" is a decision in [decisions.md](../notebook/decisions.md). The [review of 24 December](status_review_2026-12-24.md) covers the earlier concepts. **Nothing has been built or tested yet.**

## What changed, and why

Our main concept is now a **small tracked prototype in the style of the Teinnova SR1**, with a brush unit at the front and one at the back (Q23). Tracks move smoothly and need no fans. We dropped a suction-cup walker because it moves in steps, and in our estimate one cup alone could peel off at 30 deg. Old concepts A and B stay in E06 as history.

## What is decided

| No. | Decision |
|---|---|
| Q23 | SR1-style tracked prototype, two brush units, no fans, no suction |
| Q24 | It changes lanes by itself on crossed tracks and never turns on the glass. The UAV does not move it between lanes |
| Q25 | Mass up to 15 kg. **Not met:** 15.27 kg before wiring, fittings and screws (from the 3D model) |
| Q26 | Rated for 25 deg. 30 deg is a later goal, and downforce (Q20) is deferred |
| Q27 | Water by hose, no tank. Dry cleaning at every tilt, water only on droppings (Q22) |

Proposed: Q28 (brush units, with a roller of about 1185 mm for two lanes) and Q29 (the back brush stays lifted, and works only on the top strip and on wet droppings).

## What is open

1. **Tracks too small.** At 25 deg the main tracks need about 630 cm², and the model has 360. The crossed tracks need about 420 and have 308 (E03). We propose main tracks of 2 x 65 x 450 mm, which carry about 16.4 kg, but then the layout must change (Q15).
2. **Pressure at the row gap.** Under the crossed tracks it peaks at about 15 kPa, if the tracks are stiff (E07). The main tracks cross only the slope gap, which is still NULL.
3. **Thin grip.** At 25 deg we need 0.70 as a minimum and 0.78 with room for braking. Our best wet value is 0.76, so wet runs need a lower speed or tilt until test 1 is done (Q26). A full hose could raise the minimum to about 0.80 (estimate, E02).
4. **The back brush** is needed: without it the top 658 mm, about 14% of the glass, stay dirty (E05). But it sweeps dust towards our own tracks (Q29, test 7).
5. **Straight driving.** Two lanes allow only about 0.9 deg of heading error, if each lane is centred on its module (E05).
6. **Water:** hose drag, hose length and tap pressure are not known. One valve per bar is proposed (Q27).
7. **Brush force:** about 4 to 6 N per brush (estimate) may be too light for droppings (Q28).
8. **For our supervisors:** who connects the hose in Phase 2, and what the UAV then still supplies (Q27).

## Safety findings from the 3D model review (all still open)

| No. | Finding |
|---|---|
| 1 | The tub is not fastened to the deck. |
| 2 | The track axles and motors are not connected. |
| 3 | The handle has no proper bolting, and too little space for a hand. |
| 4 | The lugs for the safety line have no fixing. |
| 5 | There is no brake, so the robot may roll down when it stops or loses power. *Update 2026-12-27: the model now has a spring-applied holding brake in each track motor. **Still open:** it cannot hold the robot until the sprocket locks to the shaft (Q30).* |
| 6 | A fixed safety line goes slack. We need a self-retracting one. |
| 7 | There are 12 V parts on a 24 V battery, and thin wires without their own fuses. |

Also, the raised hoods make it **easier to reach the spinning roller**. **No run on a slope before findings 1 to 6 are closed, and no power before finding 7 is closed.** This is our rule.

## Next steps

1. Roof visit: frame lip, both gaps, and the distance and pressure of the water tap first ([measurement plan](measurement_plan.md)).
2. Track size and mass list, then E08 and E09.
3. Test 1 with the real track rubber at 25 deg, then tests 6 to 10 ([test plan](test_plan.md)).

Our scripts recompute the numbers of the notebook (512 claims, all pass), and all 29 planted errors are caught.
