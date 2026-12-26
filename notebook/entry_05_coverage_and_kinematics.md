# 05: Coverage and kinematics

*We work out how a tracked robot can brush every spot of the 2 x 2 block, move from lane to lane without skidding, and reach all four edges.*

Status: checked. Date: 2026-12-24. Check script: `checks/check_05_coverage_and_kinematics.py`. Simulation and figures: `figures/make_entry_05_figures.py`. Results: `data/processed/entry_05_coverage.csv`.

## Revision note, 2026-12-27

**The smaller prototype (Q30) needs 4 lanes, two per module.** Its rollers are 600 mm long, with their centres 385 mm in front of and behind the middle (from the drawn model). The main tracks are 350 mm long.

- **Sides:** in the demo the outer end of each roller passes the module edge by 8 mm. Two lanes then overlap by 50 mm on each module, and four lanes cover 100% of the glass in our calculation, if the back brush does the top strip.
- **Top strip:** with the front brush only, 589 mm stay dirty at the upper edge, and coverage is 87.2%. So Q29 still holds. (History: this used an interference of 5 mm.)
- **Top strip with 3 mm of bristle bend (later the same day, Q30):** the roller is 96 mm across when free and 90 mm when it runs, so the bristles bend by 3 mm and not 5. The contact is then 33.4 mm wide, **593 mm** stay dirty, and coverage is 87.1%. Q29 still holds.
- **Back brush at the upper edge:** the tracks are then still 210 mm away from it.

Still to compute: heading limits, time and path. *The note of 2026-12-25 below is for the old 15.27 kg model and stays as history.*

## Revision note, 2026-12-25

**The coverage results below do not carry over to the prototype (Q23).** Its roller is **1090 mm** long (from the 3D model). That is 44 mm narrower than the 1134 mm module. Old concept B used about 1185 mm.

- **Lane sides:** a centred roller leaves 22 mm of the module at each side. With the example frame face of 10 mm (assumed), 12 mm of glass stay dirty along both sides.
- **Number of lanes:** two rollers side by side reach 2180 mm, and the block has 2228 mm of glass across. So **two lanes cannot cover the block.** We need at least three.

**The top strip.** The robot is 1150 mm long, with the roller centres 480 mm in front of and behind the middle (from the 3D model). With the margin of 50 mm and the brush contact of this entry:

<!-- strip start -->
| Front brush only, robot as in the model | Value |
|---|---|
| dirty strip at the upper edge (mm) | 658 |
| the same with tracks of 450 mm (mm) | 733 |
| coverage of the glass, full width brushed | 85.6% |
<!-- strip end -->

So we need the back brush for this strip (Q29, proposed). Its roller reaches the upper edge while the tracks are still 330 mm away from it. Coverage is then 100% in this calculation.

**A roller of 1185 mm** (Q28, proposed) brings back two lanes. We checked how straight the robot must drive:

<!-- heading start -->
| Two lanes of 1185 mm | Heading allowed (deg) |
|---|---|
| lanes flush with the block edges, difference between lanes (method of entry 06) | 0.8 |
| the same, but both lanes off to the same side | 0.1 |
| lanes centred on their modules, each lane by itself | 0.9 |
<!-- heading end -->

- **The second row is a gap in entry 06.** It looked only at the seam between the lanes. At the outer sides the brush passes the glass by just one frame face (10 mm, assumed).
- **So each lane should sit centred on its module.** The roller then passes the glass by 35.5 mm on both sides, and the lanes are 1184.8 mm apart. This assumes that the robot is placed exactly.
- **Three lanes of 1090 mm** overlap by 476 mm and forgive much more, but need one more sideways move.

Still to compute: time, path and sideways moves, and the dust that the back brush sweeps towards the tracks.


---

## Why we are asking this now

"Full coverage" is one of our Phase 1 requirements. Entries 02 to 04 gave us rules that make it harder: the tracks must not skid (limit L1), the bristles sweep down the slope (Q9), and the brush sits at the downhill end while the robot reverses instead of turning (Q10). So we ask: **how does a tracked robot cover every spot of the block, change lanes without skidding on the glass, and reach all four edges, under Q9 and Q10?**

The short answer: two tracks and one brush cannot do it. With our example sizes, Q10 leaves a strip of about 0.53 m unbrushed along the upper edge, so coverage stops at 88.5% of the glass. Two tracks also cannot change lanes without sliding. We need one extra way to move sideways and one extra way to reach the upper edge. We compare the options here and do not choose.

## Modelling assumptions made in this entry

1. **The block is one flat rectangle.** The robot crosses both gaps without trouble. Entry 07 checks this: B can cross them with wider tracks, and A only with limits.
2. **A spot counts as brushed when the brush has touched it once.** Whether one pass is enough is a question for tests 3 and 4.
3. **The robot follows its path exactly.** Real position errors need more overlap.
4. **Lane changes are pure sideways moves.** Step 3 asks which mechanisms can do that.
5. **The brush is lifted off the glass whenever it is not cleaning** (Q12, proposed). This includes the drive back to the top, lane changes at the top, and waiting.
6. **Contact pressure is even under both tracks,** except where we say otherwise. The track area follows the robot mass, so that the highest pressure is 3600 Pa (limit L4 and Q15).
7. **Times include driving only,** with the last pass along the lower edge. Lane change mechanisms, starts and stops add to them. Step 1 gives droppings their own time term.
8. **Coverage counts glass, not frame** (Q17, proposed). The frame face width is NULL, so we keep it as a symbol and use 10 mm as an example.

The example sizes below are parameters, not choices. All are **assumed, to be decided or measured**.

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $l_b$ | brush length, across the lane | mm | 600 (entry 03) |
| $w_b$ | contact width of the brush, along the lane | mm | 43.6 (entry 03) |
| $l_t$ | track contact length | mm | 400 (entry 02) |
| $w_t$ | track width | mm | 31.6, 64.8 and 102.0 for 6.2, 12.7 and 20 kg (entry 03) |
| $b_t$ | track gauge, between the middles of the tracks | mm | 300 (entry 02) |
| $e_b$ | brush offset, from the track end to the middle of the brush contact | mm | 100, assumed |
| $m_e$ | margin that the tracks keep from every edge | mm | 50, assumed |
| $o_{min}$ | smallest lane overlap that we accept | mm | 50, assumed |
| $v_r$ | travel speed | m/s | 0.2 (entry 03) |
| $B$ | block width | mm | 2318.8 (entry 01) |
| $S$ | block slope length | mm | 4556 + $g_y$ (entry 01); 4576 here |
| $g_x$ | row gap | mm | 50.8 (site file row 45, approximate) |
| $g_y$ | slope gap | mm | NULL (site file row 46); 20 assumed here, and 0 and 60 compared in Step 1 |
| $b_f$ | frame face width, seen from the front | mm | NULL (site file row 19); 10 assumed here |

One warning on names: in this notebook $w_b$ is the narrow contact width of the brush. The width that a lane cleans is the brush length $l_b$.

## Step 1: Coverage geometry

*Coverage path planning* means finding a path that brings a tool over every point of an area. The usual answer for a rectangle is the *boustrophedon path*, "the way of the ox": simple back and forth lanes [R1, R2]. Three more terms:

- The *tool footprint* is the area that the tool touches at one moment. Ours is $l_b$ by $w_b$.
- *Lane overlap* is the width that two neighbouring lanes share.
- The *coverage ratio* is the brushed glass area divided by the whole glass area. Glass means the part that we see between the frames.

The number of lanes, the overlap that results when we spread them evenly, and the path are:

$$N_l = \left\lceil \frac{B - o_{min}}{l_b - o_{min}} \right\rceil$$

$$o = \frac{N_l l_b - B}{N_l - 1}$$

$$l_s = S - m_e - l_t - e_b$$

$$P_{snake} = N_l l_s + 2 (B - l_b)$$

$$P_{top} = (2 N_l - 1) l_s + 2 (B - l_b)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $N_l$ | number of lanes, rounded up; 1 if $l_b \ge B$ | none | calculated |
| $o$ | lane overlap, for 2 lanes or more | mm | calculated |
| $l_s$ | length of one stroke | mm | 4026 |
| $P_{snake}$ | path when every stroke brushes, up and down in turn, and the last one ends at the bottom | mm | calculated |
| $P_{top}$ | path when every lane is brushed from the top down | mm | calculated |
| others | as above | | |

The time is the path divided by $v_r$. The stroke is shorter than the block because the tracks stop $m_e$ below the upper edge, and the brush hangs $e_b$ below the tracks. The term $B - l_b$ appears twice: once for all lane changes together, and once for the pass along the lower edge, which Q9 asks for at the end (1.7 m, 9 s).

<!-- lanes start -->
| Brush length (mm) | Lanes | Overlap (mm) | Path, snake (m) | Time, snake (s) | Path, from the top (m) | Time, from the top (s) |
|---|---|---|---|---|---|---|
| 400 | 7 | 80.2 | 32.0 | 160 | 56.2 | 281 |
| 600 | 5 | 170.3 | 23.6 | 118 | 39.7 | 198 |
| 800 | 4 | 293.7 | 19.1 | 96 | 31.2 | 156 |
| 1185 | 2 | 51.2 | 10.3 | 52 | 14.3 | 72 |
<!-- lanes end -->

A lane count can only be a whole number, so a small change of the brush can save a whole lane. With no required overlap, 600 mm needs 4 lanes with 27 mm of real overlap. That leaves little room for steering errors.

**Coverage comes from a simulation, not from these formulas.** We lay a grid of 5 mm cells over the block, move the robot in 5 mm steps, and mark every cell under the brush. Cells in the gaps and on the frame faces do not count. The check script works out the same area again, exactly, from rectangles.

**Grid or exact?** The two differ by less than 0.1 percentage points, because a grid cell can lie across an edge (88.6% on the grid, 88.5% exactly, for the first plan below). The tables give the **exact** values. The covered and the missed share then add up to 100%.

![Coverage maps of the main options](figures/entry_05_coverage_maps.png)

<!-- coverage start -->
| Plan (brush 600 mm) | Lanes | Path (m) | Time (s) | Coverage of the glass |
|---|---|---|---|---|
| Lanes up and down, snake | 5 | 23.6 | 118 | 88.5% |
| Lanes up and down, each from the top | 5 | 39.7 | 198 | 88.5% |
| Lanes along the row, snake (no lower-edge pass) | 9 | 19.9 | 99 | 76.7% |
| Up and down, plus a top pass in one heading | 5 | 45.6 | 228 | 97.3% |
| Up and down, plus a top pass in two headings | 5 | 47.3 | 236 | 100.0% |
| Up and down, plus side brushes | 5 | 39.7 | 198 | 100.0% |
| Up and down, plus a full-length second brush at the uphill end (rejected, Q13) | 5 | 39.7 | 198 | 100.0% |
<!-- coverage end -->

An earlier version of our demo reached 100% because it turned the cleaner around at the edges. That skids, and Q14 now rules it out.

**The frame face hardly changes the result.** For lanes up and down the slope, the covered share of the glass is

$$C = 1 - \frac{u_{top} - b_f}{2 (L - 2 b_f)}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $C$ | coverage ratio over the glass | none | 0.884, 0.885 and 0.886 for $b_f$ = 0, 10 and 20 mm |
| $u_{top}$ | unbrushed strip at the upper edge, measured from the module edge | mm | 528.2 (Step 4) |
| $L$ | module length | mm | 2278 (site file row 7) |
| others | as above | | |

The module width and the slope gap have dropped out. So coverage does not depend on the slope gap, but path and time do, a little:

<!-- gap start -->
| Slope gap $g_y$ (mm) | Stroke (mm) | Path, snake (m) | Path, from the top (m) | Time, from the top (s) | Coverage |
|---|---|---|---|---|---|
| 0 | 4006 | 23.5 | 39.5 | 197 | 88.5% |
| 20, assumed | 4026 | 23.6 | 39.7 | 198 | 88.5% |
| 60 | 4066 | 23.8 | 40.0 | 200 | 88.5% |
<!-- gap end -->

### How often does each spot get brushed?

With 5 lanes, the four overlap strips of 170.3 mm together make up 29% of the block width. They get **two passes per cleaning**, the rest gets one. The pass along the lower edge adds one more on the last 43.6 mm. The wear budget of entry 03 and the end count of test 3 (4600 passes) use the two passes (Q17). The tracks also roll twice over their own strips in every cleaning, once down and once back up.

### The extra time for droppings

Entry 04 wets each dropping, lets it soak while the robot cleans other lanes, and then comes back. The return is not free:

$$t_{drop} = \frac{2 N_{ret} l_s + 2 (B - l_b)}{v_r} + N_d t_b + t_w$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $t_{drop}$ | extra time for droppings, upper bound for one try | s | calculated |
| $N_{ret}$ | number of lanes to which the robot returns | none | 0 to $N_l$ |
| $N_d$ | number of droppings | none | parameter |
| $t_b$ | time the brush turns on one dropping | s | NULL (test 4) |
| $t_w$ | time the robot still has to wait until the last dropping is soft | s | at most the soak time, NULL (test 4) |
| others | as above | | |

The bound assumes that the robot drives the whole stroke up and down in each of these lanes, and across the block and back. The return comes **before** the lower-edge pass, because it sends dirt down the slope again.

<!-- drop start -->
| Lanes with droppings | Extra path (m) | Extra driving time (s) | Whole plan, from the top (s) |
|---|---|---|---|
| 0 | 0 | 0 | 198 |
| 1 | 11.5 | 57 | 256 |
| 3 | 27.6 | 138 | 336 |
| 5 | 43.7 | 218 | 417 |
<!-- drop end -->

So droppings in every lane can double the driving time. The waiting time $t_w$ comes on top. All lanes together take about 3 minutes, so a soak of 5 minutes or more cannot be hidden completely behind the cleaning.

## Step 2: Lanes up and down, or along the row?

**Q9 fits only one of them.** A roller brush sweeps at right angles to its own axis. To sweep down the slope, its axis must lie along the row. Such a brush cleans a wide lane when the robot drives up or down. If the robot drives along the row, the same brush moves along its own axis and cleans a band only $w_b$ = 43.6 mm wide. The block would then need 105 lanes.

So lanes along the row need a robot that points along the row, with the brush at its left or right end. The bristles then sweep along the row. Q9 already says that its rule does not apply there, and "downhill end" (Q10) has no meaning. In the table we keep what we can of Q10: one heading, one motor direction, and the robot reverses.

The required static friction coefficient comes from entry 02, with $n$ = 1.5 at 22.5 deg. "Brush 0.1 $G$" means a brush reaction of a tenth of the robot weight, which pushes up the slope in the first column and along the row in the second.

<!-- friction start -->
| Friction coefficient needed | Lanes up and down | Lanes along the row |
|---|---|---|
| Steady, brush lifted | 0.621 | 0.621 |
| Steady, brush 0.1 $G$ | 0.459 | 0.642 |
<!-- friction end -->

The other side of the same question is how hard the robot may start and stop. We do not assume a value. The measured friction sets the limit (Q16, proposed; entry 02, Step 2). For 0.76, the best wet value we have (#16, measured at 4316 Pa, so valid for tracks at or below 3600 Pa):

<!-- accel start -->
| Highest acceleration or braking at $\mu_s$ = 0.76 (m/s²) | Lanes up and down | Lanes along the row |
|---|---|---|
| Brush lifted | 0.84 | 2.64 |
| Brush running, 0.1 $G$ | 1.82 | 1.66 |
<!-- accel end -->

In the first column this is for speeding up while driving up, and braking while driving down.

<!-- direction start -->
| Question | Lanes up and down the slope | Lanes along the row |
|---|---|---|
| Highest friction needed at steady speed | 0.621, brush lifted | 0.642, brush running |
| Least room for starts and stops, at 0.76 | 0.84 m/s², brush lifted | 1.66 m/s², brush running |
| Does the brush help grip? | yes, it pushes up the slope | no, it pushes along the row |
| Lanes and lane changes | 5 lanes, 4 changes | 9 lanes, 8 changes |
| Crossings of the slope gap, driving | 5 (snake) or 9 (from the top) | 0 |
| Last pass along the lower edge (Q9) | yes, 1.7 m and 9 s | no, the dirt is swept along the row |
| Crossings of the row gap, driving | 0 | 9 (snake) or 17 (from one side) |
| Gap crossed during lane changes | row gap, once per track | slope gap, once per track |
| Where the dirt goes | down the slope, with gravity and water, to the lower edge | sideways to one end; water still runs down over glass that is already clean or not yet cleaned |
| Strip left unbrushed | 528 mm along the upper edge | 528 mm along one side edge |
| Coverage | 88.5% | 76.7% |
| Fits Q9 and Q10 | yes | no, both would need a new version |
<!-- direction end -->

**The trade-off:** lanes up and down use gravity and give the brush force a useful direction, but leave less room for starting uphill and braking downhill. They cross the narrow slope gap often, and the 50.8 mm row gap only while moving sideways. Lanes along the row leave more room for starts and stops, but cross the wide row gap on every lane, need more lane changes, and lose the good sweeping direction. On a long row, their unbrushed strip appears only once per row, so the balance could change for a longer target than our block. We keep both open.

## Step 3: Changing lanes

### Why two tracks always slide when they turn

A *non-holonomic* robot cannot move in every direction at once. A tracked robot can drive forwards and turn, but it cannot move sideways. A *holonomic* robot can also move sideways. *Skid-steer kinematics* describes how two tracks steer: one runs faster than the other, and nothing swivels.

At every moment, a turning robot rotates about one point on the ground, the *instantaneous centre of rotation* (ICR) [R3, R4]. A piece of track that touches the glass at a distance $\xi$ in front of or behind the ICR moves sideways. A track can roll along its length but not across it, so this sideways motion is sliding. It is called *lateral slip*:

$$v_{lat} = \omega |\xi|$$

$$d_{mean} = \frac{\phi}{l_t} \int_{-l_t/2}^{l_t/2} |\xi| d\xi = \frac{\phi l_t}{4}$$

$$d_{max} = \frac{\phi l_t}{2}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $v_{lat}$ | sideways sliding speed | m/s | calculated |
| $\omega$ | turning rate of the robot | rad/s | parameter |
| $\xi$ | distance along the track from the ICR | m | $-l_t/2$ to $l_t/2$ |
| $\phi$ | angle turned | rad | $\pi/2$ for 90 deg |
| $d_{mean}$ | sliding distance, mean over the track contact | mm | calculated |
| $d_{max}$ | sliding distance at the track ends | mm | calculated |

Only a track of zero length turns without sliding. **The result holds for any turning radius,** as long as the ICR stays level with the middle of the tracks. So a wide, gentle curve does not help by itself: only the total angle counts. For $l_t$ = 400 mm and 90 deg, the mean is **157 mm** and the ends slide **314 mm**.

**The gauge drops out while the tracks are driven correctly,** because the belt speed cancels the motion along each track. If the tracks are locked, or a person twists the robot by hand on the glass, it comes back:

$$d_{lock} = \frac{\phi}{l_t} \int_{-l_t/2}^{l_t/2} \sqrt{\xi^2 + \left(\frac{b_t}{2}\right)^2} d\xi$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $d_{lock}$ | mean sliding distance with locked tracks | mm | calculated |
| others | as above | | |

With a gauge of 300 mm this is **293 mm**, almost double. With zero gauge it falls back to $d_{mean}$. These formulas treat the tracks as narrow. Track widths of 32 to 102 mm add less than 6%.

![Sliding distance per 90 deg turn](figures/entry_05_sliding_per_turn.png)

**On our slope it is worse.** When the tracks lie across the slope, sideways friction must also hold the robot up. This moves the ICR away from the middle of the tracks. With even pressure, the balance of sideways forces gives

$$\xi_0 = \frac{l_t}{2} \frac{\tan\theta}{\mu_t}$$

$$d_{slope} = \frac{\phi l_t}{4} \left(1 + \frac{\tan^2\theta}{\mu_t^2}\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\xi_0$ | shift of the ICR along the track | mm | calculated |
| $d_{slope}$ | mean sliding distance over a small angle $\phi$ with the tracks across the slope | mm | calculated |
| $\theta$ | tilt | deg | 22.5 (site file row 42, to be measured) |
| $\mu_t$ | sideways friction coefficient while turning | none | NULL; 0.76 used here, the static value of #16 at 4316 Pa. Our tracks stay below that pressure |

This gives a shift of 109 mm and 30% more sliding at that moment. If $\mu_t$ falls to $\tan\theta$ = 0.414, the robot slides down.

### What one turn costs in wear

The *turning resistance moment* is the moment that the motors must overcome to drag the tracks sideways. For even pressure on level ground [R5]:

$$M_r = \frac{\mu_t N l_t}{4}$$

$$F_t = \frac{M_r}{b_t}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $M_r$ | turning resistance moment | N m | calculated |
| $N$ | normal force on both tracks, $G\cos\theta$ | N | entry 02 |
| $F_t$ | extra force on each track, forwards on one and backwards on the other | N | calculated |
| others | as above | | |

For wear we need the sliding that each spot of **glass** feels, not each piece of track. The tracks sweep over fresh glass as they turn, so the sliding is shared out over a larger area. We simulated this as well. We multiply by the mean pressure of entry 03, 2220 Pa for every mass, and compare with one gentle brush pass (4.0 Pa m, the same for every mass), assuming the same wear coefficient as entry 03 did.

<!-- turn start -->
| Robot mass (kg) | Track width (mm) | $M_r$ (N m) | $F_t$ (N) | Slide felt by the glass, mean and worst (mm) | Wear, mean (brush passes) | Wear, worst spot (brush passes) |
|---|---|---|---|---|---|---|
| 6.2 | 31.6 | 4.3 | 14 | 27 and 66 | 15 | 37 |
| 12.7 | 64.8 | 8.7 | 29 | 46 and 118 | 26 | 65 |
| 20 | 102.0 | 13.8 | 46 | 63 and 149 | 35 | 82 |
<!-- turn end -->

**Why does the wear grow with mass, when the pressure is the same?** By Archard's law, the wear at a spot follows the pressure times the sliding *at that spot*. All three robots press with 2220 Pa, and every piece of **rubber** slides about the same distance. But a spot of **glass** feels sliding only while a track is above it. In a turn, a wider track stays above the same spot for longer:

$$d_g = \frac{A_t d_r}{A_g}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $d_g$ | sliding felt by a spot of glass, mean over all glass that was touched | mm | calculated |
| $d_r$ | sliding of a piece of rubber, mean over both tracks | mm | about 160; 157 for a very narrow track |
| $A_t$ | area of both tracks | cm² | entry 03 |
| $A_g$ | glass that the tracks touch during the turn | cm² | simulated |

<!-- why start -->
| Robot mass (kg) | $A_t$ (cm²) | $d_r$ (mm) | $A_g$ (cm²) | $d_g$ (mm) | $d_g$ / 1.8 mm = brush passes |
|---|---|---|---|---|---|
| 6.2 | 253 | 158 | 1465 | 27 | 15 |
| 12.7 | 518 | 162 | 1807 | 46 | 26 |
| 20 | 816 | 167 | 2174 | 63 | 35 |
<!-- why end -->

From 6.2 to 20 kg the track area grows 3.2 times, but the touched glass only 1.5 times, because a wider track mostly sweeps over the same ring again. So each spot feels 2.3 times as much sliding. **The cause is the track width, not the pressure and not the brush:** with one track size at the same pressure, all masses would wear the glass alike. The brush pass we compare with is the gentlest brush of entry 03, not the largest force that limit L3 allows.

**This agrees with entry 03.** A skid of 1.8 mm (2 mm when rounded) at 2220 Pa wears like one gentle brush pass. A turn is not a skid of 2 mm: it drags 27 to 63 mm over each spot, which is 15 to 35 times as much.

**Longer or wider?** Entry 03 meets L4 in two ways. The table above keeps the length at 400 mm and makes the tracks wider. The other way keeps them 50 mm wide and makes them longer:

<!-- length start -->
| Robot mass (kg) | Track length x width (mm) | Area (cm²) | Mean pressure (Pa) | Mean slide of the track per 90 deg (mm) | Wear, mean (brush passes) | Strip missed at the upper edge (mm) | Coverage |
|---|---|---|---|---|---|---|---|
| 6.2 | 290 x 50 | 290 | 1938 | 114 | 16 | 418 | 91.0% |
| 12.7 | 484 x 50 | 484 | 2378 | 190 | 25 | 612 | 86.7% |
| 20 | 686 x 50 | 686 | 2643 | 269 | 33 | 814 | 82.2% |
<!-- length end -->

**The trade-off:** a longer track lowers the pressure and spreads it more evenly, so it needs less area for a heavy robot. But it slides further in every turn, and it leaves a wider strip at the upper edge. Wear per turn on the glass is about the same both ways, because the load is the same. As we never turn on the glass (Q14), the upper strip is the stronger argument: **short and wide tracks fit our block better.** They must still be long enough to cross the gaps: at least 293 mm (entry 07).

One lane change by turning needs two turns of 90 deg. So **turning at the end of every lane would wear the coating there like dozens of cleanings, each time we clean.** An S-shaped lane change is gentler but does not remove the problem. To move over by one lane (430 mm) on a drive of 4 m, the robot turns by 25 deg in total, and the mean sliding of the track is still 43 mm. A paper on flat omnidirectional crawlers names the same problem: friction in turns can damage the floor [R6].

### Ways to move sideways by rolling

"Slides on the glass" is our own judgement from how each mechanism works. None of these sources tested on module glass, and none gives us a mass that we could use, so extra mass stays open.

<!-- sideways start -->
| Option | How it works | What slides on the glass | Extra mass and parts | Fit with Q10 |
|---|---|---|---|---|
| Two crossed drive sets, lowered in turn | Tracks for the lanes. Wheels at right angles are lowered for the sideways move. Used in four-way warehouse shuttles [R7, R8] | nothing by design. The wheels must touch down without moving, and must cross the gaps | 4 or more wheels, a drive for them, a lifting drive | good: the heading never changes |
| Lifting turntable | A plate is pressed onto the ground, lifts the robot, and the robot turns above it. Shown for cars in an old patent [R9] | nothing if the plate stands still and the bearing turns. The plate alone must hold the robot on the slope | plate, bearing, lifting drive, turning drive | partly: the tracks point sideways for the move, then turn back; the brush must be lifted |
| Crawler with a round cross-section | The whole track unit also rolls about its long axis [R10, abstract only] | little on flat glass, but the contact is a thin line, so the pressure is high | a roll drive for each track, and special belts | good: the heading never changes |
| Tracks with angled rollers | Each side has two tracks with free rollers at opposite angles. Their speeds add up to any direction [R11] | small slips at the rollers. The contacts are small, and grit can jam a roller | 4 tracks with drives, many small rollers | good: the heading never changes |
| Walking on suction cups | One cup holds while the body swings around it, then the other cup takes over [R12, a panel cleaning robot] | nothing by design; the cup seal presses on grit | two cups, vacuum pumps, valves, swing drive | poor: the brushes move in circles, so the sweeping direction changes all the time |
| Brush as long as the block | One lane covers everything, so there is no lane change | nothing | a frame of about 2.3 m | good, but hard to carry, and it fits one block width only |
<!-- sideways end -->

Two numbers help to judge them:

- **Turntable plate:** to stay at our yardstick of 3600 Pa (site file row 23), a round plate needs a diameter of at least 141, 202 or 253 mm for 6.2, 12.7 or 20 kg. This is for even pressure. The slope makes the lower side press harder.
- **Crossed wheels:** wheels have much smaller contacts than tracks, so they may break limit L4. Entry 08 and a contact print must check this.

## Step 4: Reaching the edges

For a brush at the downhill end, the strips that it cannot reach are:

$$u_{top} = \max\left(0,\ m_e + l_t + e_b - \frac{w_b}{2}\right)$$

$$u_{side} = \max\left(0,\ m_e - e_s\right)$$

$$e_s = \frac{l_b - b_t - w_t}{2}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $u_{top}$ | unbrushed strip at the upper edge | mm | **528.2** |
| $u_{side}$ | unbrushed strip at each side edge | mm | **0** |
| $e_s$ | brush overhang beyond the outer side of each track | mm | 134, 118 and 99 for our three masses |
| others | as above | | |

<!-- edges start -->
| Edge | What is missed | Why |
|---|---|---|
| Upper edge | 528 mm from the module edge, 11.5% of the glass | the body stands on it while the brush is at the other end |
| Lower edge | 0 mm | the brush is ahead of the tracks and reaches the edge while the tracks stop 100 mm before it |
| Side edges | 0 mm if the overhang $e_s$ is at least the margin $m_e$ | the overhang reaches past the tracks |
| Frame lips, also in the middle of the block | NULL | lip height and width are not measured (site file rows 18 and 19). A stiff brush rides over the lip and misses a narrow strip beside it |
<!-- edges end -->

A longer overhang at the **downhill** end makes $u_{top}$ larger, not smaller. A shorter robot helps, but $u_{top}$ cannot become zero while a track must stand on the glass. So we need one of these:

<!-- reach start -->
| Way to reach the upper edge | Coverage | Full coverage? | Cost |
|---|---|---|---|
| Longer brush overhang at the sides only | 88.5% | **no** | weight; solves the side edges, not the upper edge |
| Top pass, robot turned across the slope, one heading | 97.3% | **no**: a corner of 528 x 528 mm stays | 5.9 m and 29 s more; needs a 90 deg turn |
| Top pass in both headings | 100.0% | **yes** | 7.6 m and 38 s more; needs a 90 and a 180 deg turn; bristles sweep along the row |
| Side brushes, running while the robot changes lanes at the top | 100.0% | **yes** | two more brushes with drives; they sweep along the row; they must reach 50 mm above the tracks and need a real sideways move |
| Second brush at the uphill end, as long as the main brush, on every lane | 100.0% | yes, but **rejected** (Q10 and Q13) | the most mass. Sweeping downhill, it throws grit towards the tracks on every lane (L8) |
| Short, liftable top-edge brush, 430 mm (one lane spacing), used only on the last strip | 99.2% | **no**: 85 mm by 528 mm stays at both upper corners | one small brush with drive and lift. Q13 keeps it as an option. Grit check for L8 needed |
| The same short brush, also moved 85 mm further out at both corners | 100.0% | **yes** | as above, and the sideways move must reach further, or the brush must slide out |
| Second robot position: a person or the UAV lifts the robot and sets it down turned around | 100.0% possible | **yes, but** not in one autonomous run | work for a person, or one more UAV flight |
<!-- reach end -->

So **three options that we keep satisfy "full coverage": the top pass in both headings, the side brushes, and a short top-edge brush that also reaches both corners.** The full-length second brush would do it too, but we reject it (Q13). All of them reach 100% only in this calculation, with perfect steering and without frame lips. Entry 06 proposes which to use (Q21).

The top pass and the turntable belong together: a robot that is lifted and turned without skidding can also do the top pass. Side brushes belong with crossed drive sets, because both need the sideways move.

**The lower edge** needs one more step. Q9 brings the dirt there. After the last lane, the robot moves sideways along the lower edge with the brush running. This adds 1.7 m and about 9 s, and cleans a band of 43.6 mm. All times for lanes up and down the slope in this entry include it.

## Step 5: In which order do we clean the lanes?

Tracks that roll over dust press grit onto the glass. Rolling is much safer than sliding (entry 03), but brushed glass is better still, for wear and for grip. So we also marked every cell where a track rolled **before** the brush came.

![Where tracks roll on glass that is not brushed yet](figures/entry_05_tracks_on_dirty_glass.png)

<!-- order start -->
| Lane order | Path (m) | Time (s) | Rolled on before it was brushed, 6.2 kg | 12.7 kg | 20 kg |
|---|---|---|---|---|---|
| Snake, starting at the bottom | 27.6 | 138 | 12.7% | 19.1% | 27.0% |
| Snake, starting at the top | 23.6 | 118 | 10.7% | 14.7% | 19.5% |
| Each lane from the top | 39.7 | 198 | 8.1% | 8.5% | 8.9% |
| Each lane from the top, robot placed at the bottom | 43.7 | 218 | 10.4% | 13.1% | 16.7% |
<!-- order end -->

Going down, the brush leads and the tracks follow on brushed glass. Going up in a new lane, the brush trails and the tracks roll on dust first. If each lane starts at the top and the robot drives back up in the lane that it has just cleaned, all that remains is the strip at the upper edge. The price is 68% more driving. Wider tracks roll on more dust, so the order matters most for a heavy robot.

**What this means for placing the robot:**

- **Best place: an upper corner, with the brush pointing down the slope.** The tracks then stand on dust only inside the upper strip.
- **Phase 1, by hand:** the upper edge is about 1.75 m higher than the lower edge, and its height above the roof is NULL (site file row 48). If a person cannot reach it safely, the robot starts at a lower corner and first climbs one lane on dust. This costs 20 s and raises the share from 8.5% to 13.1% for the 12.7 kg example. The first climb could also follow a lane that the person has wiped by hand.
- **Phase 2, by UAV:** the UAV comes from above, so an upper corner is as easy to reach as a lower one. It must set the robot down with the right heading, because correcting it on the glass would be a skid. How exactly a UAV can do that is not known to us yet.

## Step 6: How early must the robot see an edge?

Here we only need the distance for the plan. Sensors come in entry 10. From the moment a sensor could see the edge, the robot still moves by

$$d_{stop} = v_r t_r + \frac{v_r^2}{2 a_{max}}$$

$$d_{see} = d_{stop} + m_e$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $d_{stop}$ | distance until standstill | mm | 44 at 0.2 m/s and $\mu_s$ = 0.76 |
| $d_{see}$ | how far ahead of the track end the edge must be seen | mm | 94 at 0.2 m/s and $\mu_s$ = 0.76 |
| $t_r$ | reaction time of sensor, computer and motor | s | 0.1, assumed, to be measured |
| $a_{max}$ | highest braking that the measured friction allows | m/s² | next equation |
| others | as above | | |

We do not assume a braking value. The measured friction sets it (Q16, proposed). Entry 02 gives, with the safety factor $n$:

$$a_{max} = g \left(\frac{\mu_s \cos\theta}{n} - \sin\theta\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $a_{max}$ | highest deceleration while driving down, brush lifted | m/s² | calculated |
| $\mu_s$ | static friction coefficient | none | the lowest value of test 1; examples below |
| $n$ | safety factor | none | 1.5 (Q8) |
| $g$ | gravitational acceleration | m/s² | 9.81 |

**The distance depends strongly on friction:**

<!-- stop start -->
| Friction $\mu_s$ | $a_{max}$ (m/s²) | Speed (m/s) | Reaction part (mm) | Braking part (mm) | $d_{stop}$ (mm) | $d_{see}$ (mm) |
|---|---|---|---|---|---|---|
| 0.76 | 0.84 | 0.1 | 10 | 6 | 16 | 66 |
| 0.76 | 0.84 | 0.2 | 20 | 24 | 44 | 94 |
| 0.76 | 0.84 | 0.3 | 30 | 54 | 84 | 134 |
| 0.70 | 0.48 | 0.1 | 10 | 11 | 21 | 71 |
| 0.70 | 0.48 | 0.2 | 20 | 42 | 62 | 112 |
| 0.70 | 0.48 | 0.3 | 30 | 95 | 125 | 175 |
| 0.65 | 0.17 | 0.1 | 10 | 29 | 39 | 89 |
| 0.65 | 0.17 | 0.2 | 20 | 115 | 135 | 185 |
| 0.65 | 0.17 | 0.3 | 30 | 260 | 290 | 340 |
<!-- stop end -->

The rows for 0.70 and 0.65 have no tread behind them. They show what happens if our own rubber is weaker than 0.76. At 0.621, the minimum of test 1, nothing is left for braking inside the safety factor, so there is no stopping distance to give. **A rubber that only just passes the slide test is not enough for a robot that must stop at an edge.**

What follows for the plan, at 0.2 m/s and 0.76:

- **At the uphill end** the sensor must look at least 94 mm past the track end.
- **At the lower edge** the tracks stop $e_b$ = 100 mm before the edge, so the edge must be seen 144 mm ahead of the tracks. That is 44 mm beyond the middle of the brush, so the sensor must look past the brush.
- **At the sides** the same rule holds for the sideways move, at its own speed.
- A sensor that only looks for "no glass" also reacts to the 50.8 mm row gap. The robot must tell a gap from an edge (entries 07 and 10).
- Driving more slowly near an edge is the cheapest help: at 0.1 m/s, even a friction of 0.65 stops within 39 mm.

### How fast may the robot drive downhill?

We can turn the stopping distance around. We first say how much distance we allow for stopping at the lower edge, and then find the highest speed (Q18, proposed). Solving the equation for $d_{stop}$ for the speed gives

$$v_{max} = a_{max} \left(\sqrt{t_r^2 + \frac{2 d_a}{a_{max}}} - t_r\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $v_{max}$ | highest speed downhill while a lower edge may lie ahead | m/s | calculated, rounded down |
| $d_a$ | stopping distance that we allow at the lower edge | mm | 50 and 100 compared; assumed, to be decided in entry 10 |
| others | as above | | |

How large can $d_a$ be? The robot stops with the middle of the brush at the edge. A sensor just in front of our example brush (radius 50 mm, entry 03) sees the edge when 50 mm are left. For 100 mm it must look 50 mm further ahead.

<!-- speed start -->
| Friction $\mu_s$ | $a_{max}$ (m/s²) | $v_{max}$ for $d_a$ = 50 mm (m/s) | $v_{max}$ for $d_a$ = 100 mm (m/s) | $d_a$ needed for 0.2 m/s (mm) |
|---|---|---|---|---|
| 0.65 | 0.17 | 0.11 | 0.16 | 135 |
| 0.70 | 0.48 | 0.17 | 0.26 | 62 |
| 0.76 | 0.84 | 0.21 | 0.33 | 44 |
<!-- speed end -->

- **At 0.76** our example speed of 0.2 m/s is safe with a sensor just in front of the brush.
- **At 0.70,** the preferred value of test 1, it is not: the robot must slow to 0.17 m/s, or see the edge 62 mm ahead.
- **At 0.65** it must slow to 0.11 m/s.
- **At 0.621** the limit is zero. Such a rubber can hold the robot still, but it cannot stop it at an edge inside our safety factor.

The limit counts wherever an edge may lie ahead. Whether the robot may drive faster in the middle of a lane depends on how well it knows its position (entry 10).

## Open choices

We do not decide these here. The last column says what would settle each one.

<!-- choices start -->
| Choice | Options | What would settle it |
|---|---|---|
| Lane direction | up and down; along the row | gap crossing (entry 07), slide test (test 1), brush force (test 2) |
| Sideways move | crossed drive sets; turntable; round crawler; angled rollers; suction cups; brush as long as the block | gap crossing (entry 07), mass and contact pressure (entry 08) |
| Upper edge | top pass in both headings; side brushes; short top-edge brush that also reaches the corners | which sideways move we take; grit check (test 2) |
| Lane order | snake; each lane from the top | how much rolling over dust harms the glass ([test 3, part D](../docs/test_plan.md#part-d-a-loaded-track-piece)) |
| Placement in Phase 1 | upper corner; lower corner | height of the upper edge (site file row 48) |
| Brush length | 400 to 1185 mm in our table | mass, what a person can carry, what the UAV can lift |
<!-- choices end -->

## What this entry commits us to, and what is still open

**Commits us to:**

- Judging coverage by a grid simulation of the real footprint, never by lane count alone.
- No plan that turns the tracks on the glass, at any friction (Q14, proposed). A lane change must roll, or lift the robot.
- Adding one way to reach the upper edge, because Q10 alone gives 88.5%.
- Q11 in `decisions.md` (proposed): each lane is cleaned from the top down, and the robot starts at an upper corner if it can be placed there.
- Ending with a pass along the lower edge (Q9), after any return to droppings.
- Counting coverage over glass, and passes with overlap (Q17, proposed).
- Braking no harder than the measured friction allows (Q16, proposed), and driving downhill no faster than $v_{max}$ (Q18, proposed).
- A brush overhang of at least the track margin on both sides.

**Still open:**

- All choices in the table above.
- The slope gap, the frame lip, the frame face and the height mismatch (all NULL), and the strip beside each lip.
- Whether one pass is enough to clean (tests 3 and 4).
- How well the robot can hold its lane on a slope, which sets the overlap that we really need.
- The sideways friction while turning, and whether rubber and bristles wear the coating alike. [Test 3, part D](../docs/test_plan.md#part-d-a-loaded-track-piece) drags a loaded track piece over dusty glass to find out how much an accidental skid harms.
- What we do if our best rubber stays below the preferred 0.70 (Q18), and which stopping distance $d_a$ we allow (entry 10).
- Extra mass of every option in Steps 3 and 4.
- Crossing both gaps, also sideways (entry 07), and telling a gap from an edge (entry 10).

## References

How much we read is stated for each source. "Passage" means that we had the full text and read the parts that we use.

- [R1] Coverage Path Planning: The Boustrophedon Decomposition, Field and Service Robotics, 1997. https://www.ri.cmu.edu/publications/coverage-path-planning-the-boustrophedon-decomposition (abstract only)
- [R2] Coverage Path Planning Methods Focusing on Energy Efficient and Cooperative Strategies for Unmanned Aerial Vehicles, Sensors 22, 1235, 2022. https://doi.org/10.3390/s22031235 (passage)
- [R3] Pseudo-Kinematic Trajectory Control and Planning of Tracked Vehicles, preprint. https://arxiv.org/abs/2409.18641 (passage; definition of the ICR, lateral slip)
- [R4] A Friction-Based Kinematic Model for Skid-Steer Wheeled Mobile Robots, ICRA 2019. https://amrl.cs.umass.edu/papers/icra2019_skid_steer_kinematics.pdf (passage; slip is part of normal skid-steer driving)
- [R5] University of Maryland, ENAE 788X lecture notes, Tracked Vehicles, 2024. https://spacecraft.ssl.umd.edu/academics/788XF24/788XF24L10.tracks.pdf (passage; turning resistance moment, slides 17 to 19)
- [R6] Omnidirectional Crawler Mechanism with Surface of Contact, JSME Robotics and Mechatronics Conference, 2016, in Japanese. https://doi.org/10.1299/jsmermd.2016.1a2-08b5 (passage)
- [R7] CN211001618U, Lifting mechanism of four-way shuttle. https://patents.google.com/patent/CN211001618U/en (passage, machine translation)
- [R8] US12404102B2, Cable-stayed jacking reversing type sixteen-wheel four-way shuttle. https://patents.google.com/patent/US12404102B2/en (abstract only)
- [R9] US1482937A, Automobile turntable. https://patents.google.com/patent/US1482937 (passage)
- [R10] Tracked vehicle with circular cross-section to realize sideways motion, ICRA 2009. https://doi.org/10.1109/robot.2009.5152699 (abstract only)
- [R11] US6179073B1, Hybrid track for a vehicle. https://patents.google.com/patent/US6179073B1/en (passage)
- [R12] US12278595B2, Cleaning robot and cleaning method. https://patents.google.com/patent/US12278595B2/en (passage)
- #15, #16 and the robot masses: `data/raw/catalogue.csv`. Panel and site values: `data/raw/mist_site_panel.csv`.
