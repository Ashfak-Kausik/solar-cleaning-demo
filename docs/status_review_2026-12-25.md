# Status review, 25 December 2026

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
| Q27 | Water by hose, no tank. Dry cleaning, water only on droppings (Q22) |

Q28 (brush units) is proposed. Q29 (job of the back brush) is open.

## What is open

1. **Tracks too small.** At 25 deg the main tracks need about 729 cm², and the model has 360. The crossed tracks need about 494 and have 308 (E03, with an assumed centre of mass and track spacing). Over a gap the peak reaches about 18 kPa (E07).
2. **Thin grip.** At 25 deg we need 0.70 before braking, and our best wet value is 0.76. A full hose could raise the need to about 0.80 (estimate, E02).
3. **The back brush** may throw dust at our own tracks (Q29), and the model has no brush lift, which Q12 asks for.
4. **Water:** one valve for both bars cannot wet a single dropping (Q22 against Q27). Hose length and tap pressure are not known.
5. **Coverage** must be computed again. The roller of 1090 mm is narrower than a module, so we need at least three lanes (E05).
6. **Brush force:** about 4 to 6 N per brush (estimate) may be too light for droppings (Q28).

## Safety findings from the 3D model review (all still open)

| No. | Finding |
|---|---|
| 1 | The tub is not fastened to the deck. |
| 2 | The track axles and motors are not connected. |
| 3 | The handle has no proper bolting, and too little space for a hand. |
| 4 | The lugs for the safety line have no fixing. |
| 5 | There is no brake, so the robot may roll down when it stops or loses power. |
| 6 | A fixed safety line goes slack. We need a self-retracting one. |
| 7 | There are 12 V parts on a 24 V battery, and thin wires without their own fuses. |

Also, the raised hoods make it **easier to reach the spinning roller**. **No run on a slope before findings 1 to 6 are closed, and no power before finding 7 is closed** (our proposal).

## Next steps

1. Roof visit: frame lip, both gaps, and the distance and pressure of the water tap first ([measurement plan](measurement_plan.md)).
2. Track size and mass list, then E08 and E09.
3. Test 1 with the real track rubber at 25 deg, then tests 6 to 10 ([test plan](test_plan.md)).

Our scripts recompute the numbers of the notebook (503 claims, all pass), and all 20 planted errors are caught.
