# 07: Gap and step crossing

*We work out whether our two concepts can drive over the gaps between modules, and over the steps at the frames, without dropping in, tipping, scratching or losing grip.*

Status: checked. Date: 2026-12-25. Check script: `checks/check_07_gap_and_step_crossing.py`. Calculation and figures: `figures/make_entry_07_figures.py`. Results: `data/processed/entry_07_concepts.csv` and `entry_07_plot_data.csv`.

## Revision note, 2026-12-27

**The smaller prototype (Q30) has longer main tracks (350 mm) and shorter crossed tracks (190 mm).** Values at 25 deg, stiff tracks, with the centre of mass of entry 03, 15 mm uphill:

<!-- small start -->
| Question | Main tracks, 350 mm | Crossed tracks, 190 mm |
|---|---|---|
| Shortest length for a gap of 60 mm (mm) | 184 | 134 |
| Highest pressure over the gap (kPa) | 4 for 20 mm, 7 for 60 mm | 13 for 50.8 mm |
<!-- small end -->

Both still bridge the gap. The peaks are lower than before, but **all stay above limit L4**, and the crossed tracks stay above the 7.2 kPa of test 3, part D. The friction on a frame lip is not recomputed, because the ramp of the new tracks is not known.

**Road wheels 75 mm apart (later the same day, Q30).** The 3D model has five on each side of the main tracks, so 300 mm from the first to the last. With the wheels on a stiff body:

- **Dropping in:** for every gap up to 75 mm at most one wheel hangs, so 75 mm have no support. The shortest track is then 214 mm, and we have 350. The safety factor against dropping in is 4.7, and 2.7 if the centre of mass sits in the middle. So 75 mm is **safe against dropping in**, although 60 mm would leave less without support.
- **Pressure:** with 75 mm without support the peak is about **9 kPa**, at every gap up to 75 mm. That is more than the 4 and 7 kPa of the table, which leave out the wheels, and above the 7.2 kPa of test 3, part D.
- **Open problem on flat glass:** the wheels span only 300 mm, but the belt is drawn flat over 350 mm. If only the 300 mm between the outer wheels carry load, the highest pressure at 25 deg is about **3880 Pa** and not 3190. Limit L4 (3600 Pa) then fails, even with the centre of mass 15 mm uphill. Test 5 checks this with an ink print.

The wheel spacing of the crossed tracks is not known, so we could not recheck them. *The note of 2026-12-25 below is for the old 15.27 kg model and stays as history.*

## Revision note, 2026-12-25

**The tracks of the prototype (Q23) are shorter:** 300 mm on the glass with ramped ends of about 9 deg, and crossed tracks of 220 mm, 590 mm apart (from the 3D model). The two sets cross **different gaps**:

- **Crossed tracks** cross the **row gap** of 50.8 mm, on every sideways move.
- **Main tracks** cross only the **slope gap**, which is still NULL. We show 20 mm (assumed) and 60 mm (the top of our range).

With the method below, at the rated 25 deg and with the centre of mass about 72 mm high (from the 3D model, estimate):

<!-- short start -->
| Question | Main tracks, 300 mm | Crossed tracks, 220 mm |
|---|---|---|
| Shortest length for a gap of 60 mm (mm) | 221 | 132 |
| Highest pressure over the gap (kPa) | 8 for 20 mm, 17 for 60 mm | 15 for 50.8 mm |
| Friction to climb a lip of 5.9 mm up the slope | 0.82 | not worked out |
<!-- short end -->

*Updated later the same day:* the first version gave 18 kPa for both, with an assumed centre of mass at 100 mm and crossed tracks 300 mm apart. It also put the main tracks over the row gap, which they do not cross.

- **They do not drop in, but the crossed tracks are an open problem.** Their peak is about four times limit L4, and above the 7200 Pa of test 3, part D. The value assumes **stiff tracks**. A soft track would spread the load more.
- **Main tracks:** we cannot judge them before we have measured the slope gap. The longer tracks proposed in Q15 (450 mm) would see about 4 kPa at 20 mm and 6 kPa at 60 mm.
- **Climbing a lip at 25 deg needs more grip than our best wet value** (0.76). It would then climb with a safety factor below 1.5.
- **Frame lip:** the brush float covers a lip of up to about 5.9 mm, and the lane change needs a lip under about 6 mm (both estimates from the 3D model). Our range is 0 to 5 mm of lip **plus** 0 to 10 mm of height mismatch (Q7), so up to 15 mm. **The prototype covers only part of it.** The lip is still NULL, so we measure it first.

---

## Why we are asking this now

Entries 02 to 06 drove over a flat block. Our real block has a row gap of about 50.8 mm, a slope gap that nobody has measured, and aluminium frames that may stand above the glass. Q21 (proposed) carries on with concepts B and A, and both must cross the row gap sideways on their short crossed tracks. So we ask: **can B and A cross the gaps and steps in our design range (gaps 0 to 60 mm, lip 0 to 5 mm, height mismatch 0 to 10 mm)?**

**The short answer, on paper:**

- **Dropping in is not the problem.** Main tracks of 400 mm are long enough for every gap in the range. So are the crossed tracks of B and of a light A.
- **Pressure is.** While a track hangs over a gap, less of it carries the robot. The peak rises from 3600 Pa to about 6300 Pa under the main tracks, and to about 10,000 Pa under the crossed tracks of the lightest A. **B can meet limit L4 with wider tracks. A cannot with its example gauge, at any mass in its range.**
- **Steps cost grip.** An ordinary round end wheel on a 5 mm lip fails at MIST. A long, flat ramp at the track ends (9 deg) works with a friction of 0.76, but not with 0.70. At 30 deg every step up the slope needs extra downforce.

Nothing here is tested. The lip, the mismatch and the slope gap are still NULL.

## Modelling assumptions made in this entry

1. **The robot body is rigid** and drives straight and slowly, at 0.2 m/s. It does not start, stop or change its drive set over a gap, unless we say so.
2. **The pressure along a track changes in a straight line** (as in entry 02), and glass cannot pull the track down. A real belt on road wheels has local peaks under the wheels, which we leave out. So the real peaks may be higher.
3. **The track is 400 mm long and the centre of mass 100 mm high** (assumed, entry 02). Masses, areas and downforce are those of entry 06.
4. **Both tracks of a pair reach the gap together,** because the robot drives at right angles to it.
5. **The brush is lifted,** and the safety factor $n$ is 1.5.
6. **The frame grips like the glass.** This is not known: the friction of rubber on anodised aluminium is NULL.

## Step 1: Bridge or dip?

There are two crossings, and they are different:

- **Along the track, over the slope gap.** The main tracks cross it on every lane: 9 times for A and 3 times for B on our block. Gravity pulls along the track, so the load sits towards the downhill end.
- **Sideways, over the row gap.** The crossed tracks carry the robot along the row. They cross the gap once on the way over and once on the lower-edge pass. Gravity pulls across them. They must fit between the main tracks, so they can be short.

How much of a track hangs over the gap at the worst moment:

<!-- share start -->
| Track | Contact length (mm) | Over a gap of 50.8 mm | Over a gap of 60 mm |
|---|---|---|---|
| Main tracks, A and B | 400 | 13% | 15% |
| Crossed tracks, A, 8.6 kg | 244 | 21% | 25% |
| Crossed tracks, A, 29.4 kg | 109 | 47% | 55% |
| Crossed tracks, B, 7.7 kg | 750 | 7% | 8% |
| Crossed tracks, B, 22.0 kg | 657 | 8% | 9% |
<!-- share end -->

The heavy A already fails in entry 06. We keep it here only to show why.

**When does a robot drop in?** The load acts at a point that lies

$$e_c = \frac{h_c \left(\sin\theta + a_y / g\right)}{\cos\theta + F_d / G}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $e_c$ | distance from the middle of the track to the point where the load acts, downhill | mm | 41 at 22.5 deg, 58 at 30 deg, both without downforce |
| $h_c$ | height of the centre of mass above the glass | mm | 100, assumed (entry 02) |
| $\theta$ | tilt | deg | 22.5 at MIST (to be measured), 30 at the top of the range |
| $a_y$ | acceleration up the slope | m/s² | 0 here |
| $g$ | gravitational acceleration | m/s² | 9.81 |
| $F_d$, $G$ | downforce, robot weight | N | entry 06 |

When the downhill end hangs over the gap, the supported part must still reach past this point, with our safety factor on the distance. So the shortest contact length is

$$l_{min} = 2 \left(g_s + n e_c\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $l_{min}$ | shortest contact length of a track | mm | **293** for a gap of 60 mm at 30 deg; 226 for 50.8 mm at 22.5 deg |
| $g_s$ | length at the end of the track without support | mm | at least the width of the gap, see below |
| $n$ | safety factor | none | 1.5 (Q8) |

![Four moments of a crossing](figures/entry_07_crossing_stages.png)

*The figure shows a gap of 60 mm at 30 deg. It draws the wheels 50 mm apart only as an example, and the green line is for a stiff belt. The wheel spacing comes next.*

This is the same rule that two patents give for other vehicles: the centre of mass must stay on supported ground until the far wheel lands [G1, G2]. **400 mm is enough everywhere in the range.** For a sideways move there is no pull along the track, except when the robot brakes. With 0.48 m/s² of braking the crossed tracks need at least 137 mm. B (657 to 750 mm) and the lightest A (244 mm) have that.

**The spacing of the road wheels matters more than one would think.** *Road wheels* are the small wheels that press the track onto the ground. If the spacing is a little smaller than the gap, two wheels can hang at the same time:

$$g_s = s_w \left\lceil \frac{g_c}{s_w} \right\rceil$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $g_s$ | length without support when the end wheels hang over the gap | mm | calculated |
| $s_w$ | spacing of the road wheels | mm | not decided for A and B; 75 in the model of Q30 (revision note) |
| $g_c$ | width of the gap that is crossed | mm | 0 to 60 |

<!-- spacing start -->
| Wheel spacing (mm) | No support at a gap of 50.8 mm (mm) | No support at 60 mm (mm) | Safety factor against dropping, gap of 60 mm |
|---|---|---|---|
| 100 | 100 | 100 | 1.73 |
| 80 | 80 | 80 | 2.08 |
| 60 | 60 | 60 | 2.42 |
| 50 | 100 | 100 | 1.73 |
| 40 | 80 | 80 | 2.08 |
| 30 | 60 | 60 | 2.42 |
| 20 | 60 | 60 | 2.42 |
<!-- spacing end -->

The safety factor counts the distance from the load to the edge, on a 400 mm track at 30 deg without downforce. **So the spacing should be 60 mm, or 30 or 20 mm.** 50 mm looks natural and is a poor choice: it loses 100 mm at a gap of 50.8 mm.

**Does the belt sag into the gap?** If the wheels are fixed to a stiff body, a wheel over the gap simply hangs, and its neighbours carry more. If the wheels are on springs, a wheel pushes the belt into the gap by

$$z_d = \frac{P_w g_c}{4 S_b}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $z_d$ | depth of the dip, for a small dip and a wheel in the middle of the gap | mm | 2 in the example |
| $P_w$ | load that one wheel puts on the belt | N | 11.1 in the example: 22.0 kg on 18 wheels at 22.5 deg |
| $S_b$ | tension force in the belt | N | 70 for this example |
| $g_c$ | width of the gap | mm | 50.8 |

This is the balance of a rope with a weight in its middle. A belt tension of about 70 N keeps the dip to 2 mm. That is a small force, so a dip is easy to avoid. Test 5 measures it.

## Step 2: Grip and pressure while crossing

**Grip.** With Coulomb friction, the grip depends on the load and not on the area. The robot weighs the same over the gap, and fans or propellers press as before. So **the friction needed does not change on a level crossing: 0.621 at 22.5 deg and 0.866 at 30 deg** (entry 02). Suction would lose its force here (entry 06).

**But the pressure changes, and rubber grips less when it is pressed harder.** On the shortened contact, the highest pressure compared with the mean pressure on the full track is

$$\frac{p_{peak}}{p_{mean}} = \frac{l_t}{l_s'} \left(1 + \frac{6 e_s}{l_s'}\right) \quad \text{for} \quad e_s \le \frac{l_s'}{6}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $p_{peak}$ | highest pressure under the track | Pa | calculated |
| $p_{mean}$ | load divided by the full track area | Pa | entry 02 |
| $l_t$ | full contact length | mm | 400 for the main tracks |
| $l_s'$ | length that still touches | mm | for example 349.2 with 50.8 mm hanging |
| $e_s$ | distance from the middle of that length to the load | mm | calculated |

This is the case with one end in the air. When the gap lies under the track, or part of the track lifts off, we solve the same balance of force and moment numerically, for every position of the gap.

![Pressure while crossing](figures/entry_07_pressure_while_crossing.png)

Tracks sized for exactly 3600 Pa on flat glass (Q15) reach these peaks:

<!-- pressure start -->
| Track | Tilt (deg) | Highest pressure, gap 50.8 mm (Pa) | Highest pressure, gap 60 mm (Pa) |
|---|---|---|---|
| Main tracks, A and B, no downforce | 22.5 | 6320 | 7163 |
| Main tracks, A and B, downforce for friction 0.65 | 30 | 6336 | 7199 |
| Crossed tracks, A, 8.6 kg | 30 | 9968 | 12363 |
| Crossed tracks, A, 29.4 kg | 30 | above 20,000 | drops in |
| Crossed tracks, B, 7.7 kg | 30 | 4824 | 5109 |
| Crossed tracks, B, 22.0 kg | 30 | 5045 | 5392 |
<!-- pressure end -->

- **Every track breaks L4 on these gaps.** Q15 sized the tracks for flat glass. With less downforce the peak under the main tracks is a little higher: up to 7600 Pa at 30 deg and 60 mm, for dry rubber with 0.85.
- **Friction data.** Our best friction values were measured at 4316 Pa, and Q15 lets us use them only up to that pressure. In the tests of paper #16, wet friction fell from 0.58 at 4316 Pa to 0.50 at 5788 Pa and 0.43 at 8731 Pa, which is 14% and 26% less. Our main tracks peak between these two pressures. If our rubber lost the same shares, a safety factor of 1.5 would shrink to between 1.29 and 1.11 for about two seconds. Test 1 measures at 7200 Pa and will tell us.
- **Where the peak acts.** It lies at the end of the supported part, so mostly on the frame and not on the glass. That is good for the glass, and leaves the friction on aluminium as an open point.

**How wide must the tracks be to stay at 3600 Pa while crossing?** We widen both sets, for 30 deg with friction 0.65. We also show 7200 Pa, the highest pressure in test 3 part D, in case that test allows short peaks. On flat glass 3600 Pa holds in both cases. As in entry 06, a crossed track may be at most 150 mm wide.

<!-- widths start -->
| Concept | Mass (kg) | Pressure allowed (Pa) | Both main tracks, gap 50.8 mm (cm²) | Width of each crossed track, gap 50.8 mm (mm) | The same, gap 60 mm (mm) | Fits (at most 150 mm)? |
|---|---|---|---|---|---|---|
| A | 8.6 | 3600 | 784 | 309 | 503 | **no** |
| A | 8.6 | 7200 | 445 | 99 | 122 | yes |
| A | 29.4 | 3600 | 2689 | no room | no room | **no** |
| A | 29.4 | 7200 | 1528 | no room | no room | **no** |
| B | 7.7 | 3600 | 701 | 30 | 32 | yes |
| B | 7.7 | 7200 | 398 | 21 | 21 | yes |
| B | 22.0 | 3600 | 2009 | 122 | 147 | yes |
| B | 22.0 | 7200 | 1141 | 68 | 68 | yes |
<!-- widths end -->

- **B fits, even at 3600 Pa.** Its main tracks must grow by 76 to 100 percent in area. The heavy B at a gap of 60 mm is right at the limit, with 147 of 150 mm.
- **A does not fit at 3600 Pa with the example gauge.** At 50.8 mm its mass would have to be 5.8 kg or less, below its lightest version of 8.6 kg. With the widest gauge that the 600 mm brush allows, the limit is 9.2 kg, and 7.9 kg for a gap of 60 mm.
- **If 7200 Pa turns out to be harmless,** A works up to 11.1 kg, or 17.1 kg with the widest gauge. For a gap of 60 mm these limits are 9.7 and 15.9 kg. So the 15 kg of entry 06 is too high for the example gauge.
- **A sets its tracks down right over the gap.** Its middle lane changes there. The gap then lies under the middle of the crossed track, where the pressure is lowest. So this is not the worst case, but the frame edges are touched at the same moment.

**Does a main track ever run along the row gap?** Not at MIST: the nearest track edge stays 49 mm (A) or 85 mm (B) away from it. But on modules 1000 mm wide, **B with a gauge of 800 mm would drive with one track in the gap**, and the heavy A would touch it at gaps of 50.8 and 60 mm. B then needs another gauge, not only another brush.

## Step 3: Steps at the frames

A frame lip makes a step of up to 5 mm. If the next module also sits 10 mm higher, the track must climb up to **15 mm**.

**How steep is a step for a track?** A round end wheel of radius $r_e$ meets an edge of height $h_s$ at the angle

$$\cos\varphi_s = 1 - \frac{h_s}{r_e}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\varphi_s$ | angle between the glass and the track where it touches the edge | deg | 29 for 5 mm, 41 for 10 mm and 51 for 15 mm, with $r_e$ = 40 mm |
| $h_s$ | height of the step | mm | 0 to 15 (5 of lip and 10 of mismatch) |
| $r_e$ | radius of the end wheel with its track | mm | 40, assumed as an example |

If the end of the track rises as a straight ramp instead, the angle is the ramp angle, as long as the ramp is higher than the step. **We add the pitch of the robot,** $\arctan(h_s / l_c)$ with the contact length $l_c$, because its front is lifted at the end of the climb. For 15 mm on 400 mm that is 2.1 deg.

**Grip on the step.** The front climbs a local slope that is steeper by $\varphi_s$, while the rest of the track pushes. When both parts use the same share of their friction, the balance of forces gives

$$\left(1 - \lambda_f\right) \frac{\mu_{req}}{n} + \lambda_f \tan\left(\arctan\frac{\mu_{req}}{n} - \varphi_s\right) = \frac{\sin\theta}{\cos\theta + F_d / G}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_{req}$ | friction needed, safety factor included | none | calculated |
| $\lambda_f$ | share of the load on the front of the track, $1/2 - e_c / l_t$ up the slope, 1/2 across it | none | 0.396 up the slope at 22.5 deg; $l_t$ is the contact length |
| others | as above | | |

For $\varphi_s = 0$ this is the condition of entry 02. Across the slope, gravity pulls sideways, and we add the two directions as in entry 02.

![Friction needed on a step](figures/entry_07_step_friction.png)

Friction needed, with $n$ = 1.5 and no downforce. The sideways columns are for the shortest crossed track that works, 244 mm (lightest A). Longer ones need slightly less.

<!-- step start -->
| Track end | Step (mm) | Edge angle up the slope (deg) | 22.5 deg, up | 30 deg, up | Edge angle sideways (deg) | 22.5 deg, sideways | 30 deg, sideways |
|---|---|---|---|---|---|---|---|
| any | none | 0.0 | 0.621 | 0.866 | 0.0 | 0.621 | 0.866 |
| ramp of 5 deg | 15 | 7.1 | 0.707 | 0.953 | 8.5 | 0.631 | 0.873 |
| ramp of 9 deg | 5 | 9.7 | 0.738 | 0.983 | 10.2 | 0.636 | 0.876 |
| ramp of 9 deg | 15 | 11.1 | 0.755 | 1.000 | 12.5 | 0.643 | 0.882 |
| ramp of 15 deg | 15 | 17.1 | 0.826 | 1.070 | 18.5 | 0.668 | 0.900 |
| round end wheel, 40 mm radius | 5 | 29.7 | 0.973 | 1.210 | 30.1 | 0.741 | 0.956 |
| round end wheel, 40 mm radius | 15 | 53.5 | 1.263 | 1.475 | 54.8 | 0.996 | 1.164 |
<!-- step end -->

- **A round end wheel of 40 mm does not work up the slope,** even on a 5 mm lip: 0.97 is above every value in paper #16, dry or wet.
- **At MIST, a friction of 0.76 allows an edge angle of up to 11.6 deg, 0.70 only 6.5 deg, and 0.65 only 2.4 deg.** So with 0.76 a ramp of 9 deg can climb 15 mm. It is 95 mm long at each end of the track, and makes the robot longer, but not its contact. With 0.70 the ramp must be about 4 deg, which is twice as long.
- **Sideways steps are easy.** At 22.5 deg even an edge angle of 14 deg needs only 0.65.
- **In the bad moments the robot does not slide at once.** On the 9 deg ramp with a 15 mm step at 22.5 deg, the safety factor is 1.51 with 0.76, 1.39 with 0.70 and 1.29 with 0.65. Whether 1.3 is enough for one second is a decision we have not made (Q18 left the same point open for short stops).

**At 30 deg a step needs more downforce than all the rest.** Steady, without braking, for a 9 deg ramp and a 15 mm step:

<!-- push start -->
| Friction | Flat glass, $F_d / G$ | Step up the slope, $F_d / G$ | Step sideways, $F_d / G$ | B at 7.7 kg: flat, up the slope (N) | B at 22.0 kg: flat, up the slope (N) |
|---|---|---|---|---|---|
| 0.65 | 0.288 | 0.587 | 0.327 | 22, 44 | 62, 127 |
| 0.70 | 0.205 | 0.458 | 0.236 | 15, 35 | 44, 99 |
| 0.76, hexagon, wet | 0.121 | 0.331 | 0.145 | 9, 25 | 26, 72 |
| 0.85, hexagon, dry and clean | 0.016 | 0.181 | 0.033 | 1, 14 | 4, 39 |
<!-- push end -->

So on steep panels the slope gap, not the flat glass, sets the size of the downforce module, if the frames have steps at all. If the downforce is only sized for flat glass, friction 0.76 leaves a safety factor of 1.28 on that ramp.

**Impact and edge loading**

- The front of the robot presses on the edge with about 0.35 N per mm of track width at 22.5 deg. This is the same for every mass, because the track width follows the mass.
- The track meets the edge at $v_r \sin\varphi_s$: 97 mm/s for the round wheel on a 5 mm lip and 31 mm/s for a 9 deg ramp, at 0.2 m/s. Driving slower over gaps lowers both.
- If the front falls freely by 15 mm, it lands at about 0.5 m/s. That is about 17 times faster than on the ramp, so the far end must land on its ramp and not drop. For 22.0 kg this drop is worth up to 1.5 J. We have no source that tells us what our frame or glass edge tolerates, so the value stays NULL.
- **Roll, never grind (L1).** The track must not slip on the edge. On the edge itself this needs $\varphi_s$ below $\arctan(\mu_s / n)$, which is 26.9 deg for 0.76. The round wheel is above that, the ramp is below. Slip on the edge would grind the thin anodised layer (site file row 16).
- **A stiff track rests on the lips.** With a lip of 5 mm, a stiff track stands on two frame faces near the gap and does not touch the glass there. The rubber must be soft and thick enough, or the wheels must move. Test 5 shows how much of the track still touches.

**Clearance.** Everything under the robot must clear 15 mm plus a margin: the belly, the lifted brush, the lifted crossed tracks, and the main tracks while the crossed set carries the robot. The turning brush must follow the step too. Our example interference of 5 mm (entry 03) would become up to 20 mm on a step of 15 mm. So the brush needs a floating mount, or it is lifted for the crossing and leaves a dirty strip.

## Step 4: Gap or edge?

A sensor that looks down in front of the robot sees "no glass" at a gap and at an edge. The only difference is what comes next: behind a gap there is glass again. So the sensor must see across the widest gap **before** the robot has to brake:

$$d_{gap} = d_{see} + g_{max}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $d_{gap}$ | how far past the track end the sensor must look | mm | table below |
| $d_{see}$ | the distance for an edge without gaps | mm | entry 05, Step 6 |
| $g_{max}$ | widest gap that counts as a gap | mm | 60 (Q7, proposed) |

<!-- sensor start -->
| Friction | Speed (m/s) | $d_{see}$, edge only (mm) | $d_{gap}$, gap or edge (mm) |
|---|---|---|---|
| 0.76 | 0.1 | 66 | 126 |
| 0.76 | 0.2 | 94 | 154 |
| 0.70 | 0.1 | 71 | 131 |
| 0.70 | 0.2 | 112 | 172 |
| 0.65 | 0.1 | 89 | 149 |
| 0.65 | 0.2 | 185 | 245 |
<!-- sensor end -->

The size of the sensor spot, its error and the frame faces come on top (entry 10). At the lower edge the robot stops with its brush at the edge (entry 05). There, at 0.2 m/s and friction 0.76, the sensor must look 204 mm past the tracks, which is 104 mm past the middle of the brush.

**The logic that entry 10 needs:**

1. Use **two sensors in line** at every end that can meet an edge. The inner one looks at $d_{see}$, the outer one more than 60 mm further. If only one loses the glass, it is a gap. If both lose it, it is an edge: stop.
2. **When in doubt, it is an edge.** A gap wider than 60 mm also counts as an edge.
3. Compare with the map. The robot knows from its wheel sensors where a gap should come. An unexpected gap, or a missing one, means that the position is wrong: stop.
4. A step changes the reading by up to 15 mm. Losing the glass changes it by the height above the roof, which is much more. The limit must lie between the two (site file rows 47 and 48 are NULL).
5. Never brake to a stop, or change the drive set, while an end hangs over a gap. The middle lane of A cannot follow this rule and needs its own test.
6. **B has a special problem.** The inner end of its brush, at x = 1185 mm, runs along the edge of the row gap (1134 to 1184.8 mm) for the whole lane. A corner sensor there sees the gap or the frame all the time. It cannot serve as an edge sensor.

## Step 5: What each concept needs over the whole range

<!-- envelope start -->
| Requirement over the range | A, 8.6 kg | A, 29.4 kg | B, 7.7 kg | B, 22.0 kg |
|---|---|---|---|---|
| Main track at least 293 mm long (400 in our example) | yes | yes | yes | yes |
| Crossed track at least 137 mm long | yes, 244 | **no**, 109 | yes, 750 | yes, 657 |
| Wheel spacing (mm) | 60, 30 or 20 | 60, 30 or 20 | 60, 30 or 20 | 60, 30 or 20 |
| L4 at 3600 Pa while crossing, gaps up to 60 mm | **no** | **no** | yes | yes |
| The same, if short peaks of 7200 Pa are allowed | yes | **no** | yes | yes |
| Steps up to 15 mm at 22.5 deg, 9 deg ramp | friction of at least 0.76 | friction of at least 0.76 | friction of at least 0.76 | friction of at least 0.76 |
| The same at 30 deg | extra downforce | extra downforce | extra downforce | extra downforce |
| No main track in the row gap, modules 1000 to 1310 mm wide | yes | **no** | **no** | **no** |
<!-- envelope end -->

**Combinations that fail:**

1. A with the example gauge at 3600 Pa and a row gap of 50.8 mm or more, at every mass in its range.
2. The heavy A (29.4 kg) sideways, at any gap in the table: its crossed tracks are too short.
3. Any lip or mismatch with a round 40 mm end wheel, up the slope.
4. A 9 deg ramp up a 15 mm step at MIST with friction 0.70 or less, inside our safety factor.
5. Any step up the slope at 30 deg without extra downforce, wet or dry.
6. B with a gauge of 800 mm on modules 1000 mm wide. The heavy A there too, if the gap is 50.8 mm or more.
7. Wheel spacing of 50 mm with gaps above 50 mm: it still holds, but wastes the length that a 60 mm spacing would keep.

**What this means for Q21 (proposed).** B stays first, and its lead grows. A stays second only if test 3 part D shows that short peaks of 7200 Pa are harmless, or if its gauge gets much wider. We add this as a dated note to Q21 and do not change its status.

## Step 6: Our lab test

**Test 5** is in [docs/test_plan.md](../docs/test_plan.md#test-5-gap-and-step-crossing): two spare modules on the tilting rig with a real gap of 50.8 mm, at 22.5 and 30 deg. A loaded track piece, or the first prototype chassis, crosses the gap along and across the slope, flat and with steps of 5, 10 and 15 mm. We measure slip, dip and marks.

## What this entry commits us to, and what is still open

**Commits us to (all proposed):**

- Contact length of the main tracks of at least 293 mm, and of the crossed tracks at least 137 mm.
- Road wheels 60 mm apart, or 30 or 20 mm, on a stiff body.
- Track ends that rise as a flat ramp, not as a small round wheel. For a step of 15 mm and 9 deg, that is 95 mm at each end.
- Sizing the track area for the crossing and not only for flat glass, unless test 3 part D allows short peaks.
- 15 mm of clearance plus a margin under everything, and a brush that can follow a step.
- Two sensors in line, more than 60 mm apart, at every end that can meet an edge.

**Still open:**

- The slope gap, lip height, frame face, frame profile and height mismatch (site file rows 46, 18, 19, 17 and 51). If the frames are flush and level, most of Step 3 falls away.
- Friction of rubber on the anodised frame, also wet and dusty.
- Whether peaks of 4800 to 7200 Pa for one or two seconds harm the coating or the frame (test 3 part D, test 5).
- Whether a smaller safety factor is allowed on a step for a second.
- Local peaks under the road wheels, and how well soft rubber fills a lip.
- Crossing while the robot is not exactly at right angles to the gap. Then one track arrives first and the body twists.
- Track width, gauge and end shape (entry 08), and the sensors (entry 10).

## References

- [G1] US patent 8,726,458 B1, solar collector washing device. https://patents.google.com/patent/US8726458B1/en (passage read: a gap cannot be crossed if it is wider than the distance from the centre of mass to the nearest end wheel)
- [G2] US patent 7,600,592 B2, variable configuration articulated tracked vehicle. https://patents.google.com/patent/US7600592B2/en (passage read: two conditions for the widest ditch, both from the position of the centre of gravity)
- [G3] A Reconfigurable Tracked Robot for Enhanced Obstacle Traversal Through Movable Articulation Point and Internal Mass Relocation, preprint. https://arxiv.org/abs/2608.07624 (sections on ditches read: a robot without moving parts is limited by the same condition on its centre of mass)
- [G4] Multi-suspension unit for a track-wheeled cleaning robot, Applied Sciences 13(22), 12104, 2023. https://doi.org/10.3390/app132212104 (passages read: the wheels next to a gap must stay above the surface of the next module. It gives no widest gap)
- #16 for friction and pressure: `data/raw/catalogue.csv`, with sources in entry 02.
- The equations for pressure, dip and steps follow from the balance of forces and moments. The check script works them out a second time in another way.
- Panel and site values: `data/raw/mist_site_panel.csv`. Masses, areas and downforce: entry 06. Stopping distances: entry 05.
