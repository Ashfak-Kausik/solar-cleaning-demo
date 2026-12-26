# 02: Static stability on the inclined surface

*We work out when the robot stays on the slope, and what that asks of the tracks, the mass layout and the brush.*

Status: checked. Date: 2026-12-24. Check script: `checks/check_02_static_stability_on_inclined_surface.py`. Figures: `figures/make_entry_02_figures.py`.

## Revision note, 2026-12-27

**The prototype is smaller now (Q30): 12.85 kg before wiring, hose and water.** The friction needed without a hose does not depend on the mass, so the table below still holds. The hose matters more: the same 9.4 N now raise 0.70 to about **0.82** (0.80 before), further above our best wet value of 0.76. This 0.82 is for a full 3/4 in hose at 0.5 kg/m and stays as history.

**Smaller hose (later the same day, Q30).** The hose of the parts list is 14 mm outside. We assume 9 mm inside and a wall density of 1300 kg/m³ (typical for soft PVC, assumed). Full of water it weighs about 0.18 kg/m, so 0.82 kg for 4.556 m. At 25 deg it pulls with **3.4 N** and raises 0.70 to about **0.74**. That is just below our best wet value of 0.76, but it leaves only about 0.09 m/s² for braking. Rubbing of the hose on the glass and brush drag are still not included. Test 8 measures the pull. *The note of 2026-12-25 below is for the old 15.27 kg model and stays as history.*

## Revision note, 2026-12-25

**Friction is our main hold again.** The prototype (Q23) has no fans and no suction. It is rated for 25 deg (Q26).

<!-- rated start -->
| At 25 deg | Friction needed |
|---|---|
| to hold still ($n$ = 1) | 0.466 |
| with our safety factor ($n$ = 1.5) | 0.70 |
| the same, with 0.48 m/s² left for braking | 0.78 |
<!-- rated end -->

With our best wet value of 0.76, about 0.36 m/s² is left for braking. **Hose pull and brush drag are not included yet.** As a first estimate, 4.556 m of full hose at 0.5 kg/m (estimate) pulls with 9.4 N down the slope. For 15.27 kg (from the 3D model) this alone raises 0.70 to about 0.80. Entry 08 works this out. The downforce analysis below stays valid, but is deferred (Q20).

---

## Why we are asking this now

A robot that slides off the roof ends the project. Our brief says that the robot never slides or drops off the panels. So before we choose tracks, a brush or a fan, we ask: **under what conditions does our robot stay on the slope, without sliding and without tipping?**

There is also a tempting shortcut that we want to test: "if it slips, make it heavier". We will see that this does not work.

## Modelling assumptions made in this entry

1. **The robot is rigid and moves in a straight line.** Turning drags the tracks sideways. Entry 05 treats that, and by decision Q14 (proposed) the tracks never turn on the glass.
2. **Coulomb friction, the same in every direction.** The largest friction force is the static friction coefficient times the normal force. The tracks grip the glass without slipping, so static friction applies even while driving.
3. **The tracks carry the whole normal force.** The brush touches the glass but carries no weight. Step 3 shows how to correct this.
4. **The brush force acts at the glass surface, along the driving direction.**
5. **The downforce acts through the centre of mass, at right angles to the glass.**
6. **Both tracks lie fully on flat glass.** Gaps, frame lips and steps come in entry 07.
7. **No wind, no vibration and no water film that lifts the track.**
8. **The friction data come from other glass and other rubber.** They guide us, but only our own slide test (Step 6) can decide.

We use the frames of entry 01: x along the row, y up the slope, z out of the glass. The symbol for robot weight is $G$, because entry 01 already uses $W$ for module width.

## Step 1: The free-body diagram

A *free-body diagram* shows one body alone with every force that acts on it.

![Free-body diagram of the robot on the panel](figures/entry_02_free_body_diagram.png)

- **Weight** $G$ acts at the *centre of mass*, the point where we can imagine all the mass to sit.
- **Normal force** $N$ is the push of the glass on the tracks, at right angles to the glass. Each track has its own share, $N_1$ and $N_2$.
- **Tractive force** $T$ is the friction force of the glass on the tracks. It holds the robot, drives it and brakes it.
- **Brush reaction** $F_b$ is the push of the glass on the robot through the brush. We count it **positive when it pushes the robot down the slope**.
- **Downforce** $F_d$ is an optional push onto the glass, from a fan or suction.

**The sign of $F_b$ depends on how the brush turns.** The glass always pushes against the way the bristles sweep. By decision Q9 (proposed) the bristles sweep **down the slope** where they touch the glass. The glass then pushes the robot **up** the slope, so $F_b$ is **negative** and helps to hold the robot. By decision Q10 (proposed) the brush sits at the downhill end, and the robot reverses between up and down lanes instead of turning around. So the brush motor keeps one direction, and $F_b$ keeps its sign on every lane.

The figure draws $F_b$ in its positive direction, which is the bad case. That case stays in our calculations, because a brush that turns the wrong way pushes the robot down the slope. A brush that has stopped but still touches the glass does the same while the robot drives up, because it is dragged along. By decision Q12 (proposed) the brush is lifted whenever it does not clean, so both are fault cases.

Newton's second law along y and z gives

$$T = G \sin\theta + F_b + \frac{G}{g} a_y$$

$$N = G \cos\theta + F_d$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $T$ | tractive force on both tracks together, positive up the slope | N | calculated |
| $N$ | normal force on both tracks together, $N_1 + N_2$ | N | calculated |
| $G$ | weight of the robot | N | not decided |
| $\theta$ | tilt | deg | 22.5 (site file row 42, stated by the site technician, to be measured) |
| $F_b$ | brush reaction, positive down the slope | N | NULL, to be measured |
| $F_d$ | downforce | N | 0 unless we add a fan or suction |
| $a_y$ | acceleration, positive up the slope | m/s² | not decided |
| $g$ | gravitational acceleration | m/s² | 9.81 (standard value, rounded) |

## Step 2: Sliding

The robot does not slide as long as $\mu_s N$ is larger than the size of $T$. The *safety factor* $n$ asks for more than just enough: the available friction must be $n$ times what we need. For motion along the slope:

$$\mu_{req} = n \frac{|G \sin\theta + F_b + (G/g) a_y|}{G \cos\theta + F_d}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_{req}$ | static friction coefficient that the tracks need | none | calculated |
| $\mu_s$ | static friction coefficient that the tracks have | none | NULL for our glass (site file row 68) |
| $n$ | safety factor | none | 1 at the limit, 1.5 as our target (site file row 65) |
| others | as in Step 1 | | |

When the robot drives **across** the slope, gravity still pulls down the slope while the brush and the acceleration act along x. The two are at right angles, so we add them as such:

$$\mu_{req,x} = n \frac{\sqrt{(G \sin\theta)^2 + (|F_b| + (G/g) |a_x|)^2}}{G \cos\theta + F_d}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_{req,x}$ | friction coefficient needed when driving across the slope | none | calculated |
| $a_x$ | acceleration along the row | m/s² | not decided |
| others | as above; $F_b$ now acts along x, and we take the worst case where it adds to the acceleration | | |

### The cases side by side

To see the size of the brush effect we use example forces of 0.05 $G$ and 0.1 $G$. **Both are assumed, to be measured.** All rows are for steady speed ($a_y = a_x = 0$), 22.5 deg and $F_d = 0$. Rows without a brush force are for a lifted brush (Q12). Speeding up and braking follow after the table.

<!-- cases start -->
| Case | $F_b / G$ | $\mu_{req}$, n = 1 | $\mu_{req}$, n = 1.5 |
|---|---|---|---|
| Standing still | 0 | 0.414 | 0.621 |
| Driving up | 0 | 0.414 | 0.621 |
| Driving down | 0 | 0.414 | 0.621 |
| Driving up, brush pushes down (fault) | 0.1 | 0.522 | 0.784 |
| Driving up or down, brush pushes up (Q9) | -0.05 | 0.360 | 0.540 |
| Driving up or down, brush pushes up (Q9) | -0.1 | 0.306 | 0.459 |
| Driving across, no brush force | 0 | 0.414 | 0.621 |
| Driving across, brush along x | 0.1 | 0.428 | 0.642 |
<!-- cases end -->

What we learn:

- **Steady driving needs exactly as much friction as standing still**, in any direction. Even when the robot drives down, the tracks must push up the slope to hold it back.
- **Speeding up while driving up and braking while driving down are equally bad.** Both accelerate the robot up the slope. Braking while driving up is the easy case.
- **A brush that pushes the wrong way costs a lot.** A push of a tenth of the weight raises the 1.5 target from 0.621 to 0.784, above every wet value in our catalogue.
- **Sweeping down the slope turns the brush from a load into a help (Q9).** With $F_b$ = -0.05 $G$ the 1.5 target falls from 0.621 to 0.540, and with -0.1 $G$ to 0.459. The wrong direction costs just as much: 0.784 at +0.1 $G$. These rows leave out the load that the brush takes off the tracks. Entry 03 adds it and finds that the help is real only if the brush friction coefficient is above $\tan\theta$ = 0.414.
- **We do not count on this help.** The tracks must hold the robot with the brush **lifted** (Q12), so 0.621 stays our target. It does not cover a stopped brush that is dragged over the glass.
- **Driving across is kinder to the brush**, because its force is at right angles to gravity.

### How hard may the robot speed up and brake?

We do not fix an acceleration in advance. The friction that we measure sets it (decision Q16, proposed). Solving the no-slide condition for the acceleration, with the brush lifted and without downforce:

$$a_{max} = g \left(\frac{\mu_s \cos\theta}{n} - \sin\theta\right)$$

$$a_{max,x} = g \sqrt{\left(\frac{\mu_s \cos\theta}{n}\right)^2 - \sin^2\theta}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $a_{max}$ | highest acceleration while driving up, and highest braking while driving down | m/s² | calculated; the controller must stay below it |
| $a_{max,x}$ | the same for driving across the slope | m/s² | calculated |
| $\mu_s$ | static friction coefficient that the tracks have | none | the lowest value measured in test 1 |
| others | as above | | |

<!-- accel start -->
| Measured $\mu_s$ | $a_{max}$, up or down the slope (m/s²) | $a_{max,x}$, across (m/s²) |
|---|---|---|
| 0.621 | 0.00 | 0.00 |
| 0.65 | 0.17 | 1.15 |
| 0.70 | 0.48 | 1.95 |
| 0.76 | 0.84 | 2.64 |
<!-- accel end -->

- **A rubber that only just passes our target of 0.621 has nothing left for braking.** It can hold the robot and drive it steadily, but every stop on the way down uses up part of the safety factor. So test 1 has a second, **preferred** value of 0.70 (Q18, proposed), which leaves 0.48 m/s² for braking.
- Even a small gain in friction helps a lot: from 0.65 to 0.70 the limit nearly triples.
- **Across the slope there is far more room**, because the acceleration is at right angles to gravity.

### Does the mass matter?

Divide the top and bottom by $G$:

$$\mu_{req} = n \frac{|\sin\theta + F_b/G + a_y/g|}{\cos\theta + F_d/G}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| all symbols | as above | | |

With $F_b = 0$ and $F_d = 0$ the weight is gone. A light and a heavy robot need the same friction, and at rest this becomes the familiar $\mu_{req} = n \tan\theta$.

With $F_b$ or $F_d$ present the weight stays in. At rest, the rate of change shows which way it works:

$$\frac{\partial \mu_{req}}{\partial G} = n \frac{F_d \sin\theta - F_b \cos\theta}{(G \cos\theta + F_d)^2}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\partial \mu_{req} / \partial G$ | change of the needed friction for each newton of extra weight, at rest and with $G \sin\theta + F_b$ positive | 1/N | calculated |
| others | as above | | |

- If only the brush acts ($F_b$ positive, $F_d = 0$), the result is negative. A heavier robot is disturbed less by the same brush force.
- If only downforce acts, the result is positive. A heavier robot gets less benefit from the same fan.

### How hard may the brush push?

This is the bad direction: a brush that turns the wrong way, or one that has stopped on the glass while the robot drives up. Turning the condition around, at steady speed and without downforce:

$$\frac{F_{b,max}}{G} = \frac{\mu_s \cos\theta}{n} - \sin\theta$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $F_{b,max}$ | largest brush push down the slope that keeps the safety factor | N | calculated |
| others | as above | | |

With $n = 1.5$ at 22.5 deg, the best wet tread in our catalogue (hexagon, 0.76, #16) allows **0.085 $G$**, and zigzag (0.73) allows **0.067 $G$**. The Shore A35 belt of paper #15 (0.5275) allows **nothing**: the result is negative, so it misses the 1.5 target even without a brush.

![Required friction against tilt](figures/entry_02_required_friction_vs_tilt.png)

**Over the tilt range of 0 to 30 deg (Q19).** With $n = 1.5$, steady and without a brush force, and rounded to 0.1 deg, the hexagon tread works up to **26.9 deg** and zigzag up to **26.0 deg**. At 30 deg the tracks need **0.577** just to hold ($n$ = 1) and **0.866** with our safety factor, more than any wet value we have. So wet friction alone does not reach the top of the range. At those limits nothing is left for braking either: at 25 deg the need is 0.699, and 0.76 leaves 0.36 m/s². Step 3 shows how much downforce closes the gap.

## Step 3: Downforce when friction is not enough

Solving the no-slide condition for $F_d$, at rest or at steady speed:

$$F_d \ge \frac{n (G \sin\theta + F_b)}{\mu_s} - G \cos\theta$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $F_d$ | downforce needed; if the result is negative, none is needed | N | calculated |
| others | as above | | |

![Required downforce against friction](figures/entry_02_required_downforce_vs_friction.png)

The three masses are those of robots in our catalogue (#1, #2 and #6). They are examples, not our choice. For 22.5 deg, $n = 1.5$ and $F_b = 0$:

<!-- downforce start -->
| Wet friction coefficient | Where it comes from | $F_d / G$ | 6.2 kg | 12.7 kg | 20 kg |
|---|---|---|---|---|---|
| 0.76 | hexagon tread, #16 | 0 | 0 N | 0 N | 0 N |
| 0.58 | lowest pressure tested, #16 | 0.066 | 4.0 N | 8.2 N | 12.9 N |
| 0.5275 | Shore A35 belt, #15 | 0.164 | 10.0 N | 20.5 N | 32.2 N |
| 0.40 | highest pressure tested, #16 | 0.511 | 31.1 N | 63.7 N | 100.3 N |
<!-- downforce end -->

Downforce helps because it presses the robot onto the glass without pulling it down the slope. Weight does both. But it also raises the contact pressure, and Step 5 shows that this lowers the friction coefficient. The table assumes a fixed $\mu_s$, so it is a lower estimate. Each value may be used only up to the pressure at which it was measured (Step 5); for 0.5275 the paper gives no pressure, so that row is only a warning.

**If the brush carries part of the load.** When the glass pushes the brush up with a force $N_b$, that load is missing from the tracks. Assumption 3 is then too kind, and we need

$$F_d \ge \frac{n (G \sin\theta + F_b)}{\mu_s} - G \cos\theta + N_b$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $N_b$ | normal force of the glass on the brush | N | NULL, to be measured |
| others | as above | | |

So with a brush that pushes down the slope, pressing harder costs us twice: it raises $F_b$ and it unloads the tracks. With the direction of Q9 only the second cost remains. Entry 03 must limit $N_b$ for this reason as well as for scratches.

### Downforce at 30 deg, the top of our tilt range

The robot must work up to 30 deg (Q19, decided). For steady driving with the brush lifted and $n$ = 1.5:

<!-- steep start -->
| Friction $\mu_s$ | Works without downforce up to (deg) | $F_d / G$ at 30 deg | 6.2 kg (N) | 12.7 kg (N) | 20 kg (N) | Safety factor left at 30 deg if the downforce fails |
|---|---|---|---|---|---|---|
| 0.65 | 23.4 | 0.288 | 17.5 | 35.9 | 56.5 | 1.13 |
| 0.70 | 25.0 | 0.205 | 12.5 | 25.6 | 40.3 | 1.21 |
| 0.76 | 26.9 | 0.121 | 7.3 | 15.1 | 23.7 | 1.32 |
<!-- steep end -->

This is the least that we need, because it leaves nothing for braking. To keep the 0.48 m/s² that Q18 prefers, the tracks need more. With downforce, the braking limit of Step 2 becomes

$$a_{max} = g \left(\frac{\mu_s}{n} \left(\cos\theta + \frac{F_d}{G}\right) - \sin\theta\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $a_{max}$ | highest braking while driving down, now with downforce | m/s² | 0.48 in the next table |
| others | as above | | |

<!-- steepbrake start -->
| Friction $\mu_s$ | Keeps 0.48 m/s² without downforce up to (deg) | $F_d / G$ at 30 deg | 6.2 kg (N) | 12.7 kg (N) | 20 kg (N) | Track area at 30 deg for the three masses, steady (cm²) |
|---|---|---|---|---|---|---|
| 0.65 | 20.9 | 0.401 | 24.4 | 49.9 | 78.6 | 322, 659, 1038 |
| 0.70 | 22.5 | 0.310 | 18.9 | 38.7 | 60.9 | 308, 630, 993 |
| 0.76 | 24.4 | 0.217 | 13.2 | 27.1 | 42.7 | 293, 601, 947 |
<!-- steepbrake end -->

- **Downforce is needed on steep panels with every friction value here.** Even 0.76 runs out at 26.9 deg, or at 24.4 deg if we want room for braking. So we propose downforce as a required module above that tilt (Q20).
- **At MIST, 0.70 is just enough** without downforce: it keeps the braking room up to 22.5 deg. There is no margin, and that tilt is not measured yet.
- **If the downforce fails at 30 deg, the robot does not slide at once.** All three values are above 0.577. But the safety factor falls to between 1.13 and 1.32, so the robot must stop gently and call for help.
- **Steep panels need larger tracks.** The last column keeps the highest pressure at 3600 Pa with the downforce of the first table (equation in Step 5). They are 16 to 27 percent larger than at 22.5 deg.
- The masses do not include the downforce module or water. Both raise every force here.

### How far does a dry surface take us?

*Added 2026-12-25.* Entry 06 shows that downforce at 30 deg costs about 0.3 to 4.9 kW with small fans. That is far beyond what a battery robot can feed for a long run. So we ask how steep the robot can work **without** downforce if the glass stays dry. Paper #16 measured the same rubbers wet and dry:

<!-- dry start -->
| Rubber (#16) | Wet friction | Works wet up to (deg) | Dry friction | Works dry up to (deg) | Dry, with 0.48 m/s² for braking, up to (deg) | $F_d / G$ at 30 deg, dry | For 20 kg, steady (N) | For 20 kg, with 0.48 m/s² (N) |
|---|---|---|---|---|---|---|---|---|
| A20, flat | 0.62 | 22.5 | 0.72 | 25.6 | 23.1 | 0.176 | 34.5 | 54.5 |
| zigzag | 0.73 | 26.0 | 0.81 | 28.4 | 25.9 | 0.060 | 11.8 | 29.5 |
| hexagon | 0.76 | 26.9 | 0.85 | 29.5 | 27.0 | 0.016 | 3.2 | 20.1 |
<!-- dry end -->

All limits are $\arctan(\mu_s / n)$ with $n$ = 1.5.

- **Dry, the hexagon tread nearly reaches the top of our range:** 29.5 deg instead of 26.9. The downforce for 20 kg at 30 deg falls from 23.7 N to 3.2 N.
- **It does not quite reach 30 deg.** That needs 0.866. With room for braking the dry limits are 23.1, 25.9 and 27.0 deg, so a stop downhill still needs lower speed, some downforce or a smaller safety factor for short stops (open in Q18).
- **"Dry" in the paper does not mean dusty.** It gives no value for dusty glass, and neither does any other source that we have. Dust between rubber and glass can lower the friction, and dust is what we drive on. Test 1 measures dry, dusty and wet, and the lowest value counts.
- The values were measured on other glass, at about 4316 Pa (Q15).

**What follows (Q22, proposed):** on panels steeper than the wet limit, the robot cleans dry and wets only the droppings. Downforce is then needed only above the dry limit, or as a fallback. Entry 04, Step 4, compares [dry and wet cleaning](entry_04_soiling_and_removal.md#step-4-dry-or-wet) on all other points. The main price is wear: dry dust did the fastest damage there.

## Step 4: Tipping

*Overturning* (tipping) happens when the robot rotates about its downhill edge. Three moments about that edge matter, all taken at the glass:

- the part of the weight along the slope, and the inertia force when the robot accelerates up the slope, act at the height of the centre of mass and tip the robot downhill;
- the part of the weight onto the glass, and the downforce, hold it down;
- the brush force acts at the glass, so by assumption 4 it has no lever arm and does not tip the robot.

The robot does not tip if

$$(G \cos\theta + F_d) d \ge n \left( G \sin\theta + \frac{G}{g} a_y \right) h_c$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $d$ | lever arm: distance along the slope from the centre of mass to the downhill edge | mm | $l_t/2$ or $b_t/2$, see below |
| $h_c$ | height of the centre of mass above the glass | mm | not decided |
| $l_t$ | contact length of a track | mm | not decided |
| $b_t$ | track gauge, distance between the centre lines of the two tracks | mm | not decided |
| others | as above | | |

- **Robot heads up or down the slope:** it would tip over the downhill end of the tracks. With a central centre of mass, $d = l_t / 2$.
- **Robot drives across the slope:** it would tip over the lower track, its side edge. We use $d = b_t / 2$, to the centre line of the track. The outer edge of the track lies further out, so this is on the safe side.

At rest and without downforce, tipping starts at

$$\tan\theta_{tip} = \frac{d}{h_c}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\theta_{tip}$ | tilt at which the robot tips | deg | calculated |
| others | as above | | |

### Which comes first?

Sliding starts at $\tan\theta = \mu_s$ and tipping at $\tan\theta = d / h_c$. So **tipping comes first only if $h_c > d / \mu_s$**. A track with better grip therefore needs a lower robot.

![Tilt at tipping and at sliding](figures/entry_02_tipping_vs_sliding.png)

**A worked example.** We take $l_t$ = 400 mm, $b_t$ = 300 mm and $h_c$ = 100 mm. **All three are assumed, to be decided.**

<!-- tipping start -->
| Quantity | Heading up or down | Driving across |
|---|---|---|
| Lever arm $d$ (mm) | 200 | 150 |
| Tips at (deg) | 63.4 | 56.3 |
| Slides at, with 0.76 (deg) | 37.2 | 37.2 |
| Tipping would come first if $h_c$ exceeds (mm) | 263 | 197 |
| Largest $h_c$ at 22.5 deg, n = 1.5, steady (mm) | 322 | 241 |
| Largest $h_c$ at 30 deg, n = 1.5, steady (mm) | 231 | 173 |
<!-- tipping end -->

A low robot of this size slides long before it tips, so sliding is the condition that decides. Two things can change that. When the downhill end of a track hangs over a gap, $d$ gets shorter by up to the gap width. And a tall load, such as a water tank or a lifting handle, raises $h_c$.

### The tracks do not share the load evenly

Even without tipping, the slope moves load to the downhill side. When the robot drives across, the lower track carries

$$\frac{N_1}{N} = \frac{1}{2} + \frac{h_c}{b_t} \tan\theta$$

When it heads up or down, the pressure is highest at the downhill end of the tracks:

$$\frac{p_{max}}{p_{mean}} = 1 + \frac{6 h_c \tan\theta}{l_t}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $N_1 / N$ | share of the load on the lower track, for $F_d = 0$ at steady speed | none | 0.638 in the example |
| $p_{max} / p_{mean}$ | highest contact pressure compared with the mean | none | 1.62 in the example |
| others | as above | | |

The second equation assumes that the pressure changes in a straight line along a rigid track. It holds while $h_c \tan\theta \le l_t / 6$, which means the uphill end still touches. In the example 41 mm is below 67 mm, so it holds.

## Step 5: Rubber grips less when pressed harder

Coulomb friction treats $\mu_s$ as a constant. For rubber that is not quite true: the coefficient falls as contact pressure rises. We use only measured values here.

![Measured friction against contact pressure](figures/entry_02_friction_vs_pressure.png)

Paper #16 placed a mass of 1600 g on one to four rubber specimens of 900 mm² each, so the same load rested on different areas. We turn its "area density" into pressure as in entry 00:

$$p = \rho_A g$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $p$ | nominal contact pressure, as if the glass were level | Pa | calculated |
| $\rho_A$ | area density, mass on each unit of rubber area | kg/m² | 440, 590, 890 and 1780 (#16) |
| $g$ | gravitational acceleration | m/s² | 9.81 |

<!-- pressure start -->
| Area density (g/mm²) | Nominal pressure (Pa) | Wet | Dry | Wet value divided by $\tan$ 22.5 deg |
|---|---|---|---|---|
| 0.44 | 4316 | 0.58 | 0.80 | 1.40 |
| 0.59 | 5788 | 0.50 | 0.68 | 1.21 |
| 0.89 | 8731 | 0.43 | 0.64 | 1.04 |
| 1.78 | 17462 | 0.40 | 0.59 | 0.97 |
<!-- pressure end -->

The last column is the safety factor we would have at rest. With about four times the pressure, the wet friction coefficient falls by 31 percent, and a robot that held with a factor of 1.40 now slides.

**What this means: adding weight does not buy grip.** Extra weight on the same tracks leaves the needed friction unchanged (Step 2) but raises the pressure, which lowers the friction we have. The margin shrinks. The right answer to slipping is more contact area, softer rubber, a better tread or, as a last resort, downforce.

**What the data do not say.** We draw no curve through the points, for good reasons:

- **Paper #15 has no pressure series.** It gives one wet value for one robot, 0.5275 for Shore A35, and does not state the contact pressure. Because of that, we use it only as a warning and never to pass a design (Q15). It also comes from the paper's own model of a belt that acts like a spring. What was seen directly is that the robot held at 25 deg, which by itself shows only $\tan$ 25 deg = 0.466.
- **There are no data below 4316 Pa.** Our target of staying below the derived design load of 3600 Pa lies outside the measured range. Friction there may be better, but we may not assume it.
- **The tread pattern in the pressure test is unclear.** The text says zigzag, but at 0.44 g/mm² the values match those given for the *flat* pattern (0.58 wet, 0.80 dry), not zigzag (0.73 wet, 0.81 dry).
- **Area and pressure changed together**, because the mass stayed the same. The test cannot separate the two.
- **None of it is on our glass, and none of it is dusty.**

**Which value may we use where?** Friction falls as pressure rises, so a value is on the safe side below its measured pressure, and too kind above it. We therefore use a friction value only **at or below the pressure at which it was measured** (Q15, proposed). The 0.76 of the hexagon tread was measured at 4316 Pa. It holds for our example tracks only because their highest pressure is 3600 Pa.

**Track area.** To keep the highest pressure at or below a chosen value we need

$$A_c \ge \frac{1}{p} \left(G \cos\theta + F_d + \frac{6 h_c G \sin\theta}{l_t}\right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $A_c$ | contact area of both tracks together | m² | calculated |
| $p$ | chosen highest pressure | Pa | 3600 used here, the derived design load (site file row 23) |
| others | as above | | |

For 3600 Pa at 22.5 deg without downforce and with the example $h_c$ and $l_t$ of Step 4 this gives **253 cm²** for 6.2 kg, **518 cm²** for 12.7 kg and **816 cm²** for 20 kg. Only rubber that really touches counts, so a tread needs a larger track. The value 3600 Pa is an even load on a whole module. It is a yardstick here, not a proven limit for a track.

## Step 6: Our slide test

This is the test that decides, because it uses our glass, our dust and our rubber. It is an inclined-plane test: we raise the panel slowly until the sample slides. At that moment the pull along the slope equals the largest friction force, so

$$\mu_s = \tan\theta_{slip}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_s$ | static friction coefficient of the sample | none | result of the test |
| $\theta_{slip}$ | tilt at which the sample starts to slide | deg | read from the inclinometer |

The sample's mass cancels, just like the robot's. We still change the mass on purpose, to change the pressure.

**What we vary**

- Rubber: hardness Shore A35 or softer (entry 00), with flat, hexagon and zigzag tread.
- Surface: dry and clean, dusty (our own roof dust), and wet.
- Pressure: 1800, 3600 and 7200 Pa. This is half, equal to and twice the derived design load. The highest one overlaps the range of paper #16, so we can compare. These are our choice.

**Setting the pressure.** The mass on the sample, including the holder, is

$$m_s = \frac{p A_s}{g}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $m_s$ | mass of holder and weights | kg | calculated |
| $A_s$ | rubber area that touches the glass | m² | 0.0027 in our example: three pads of 900 mm², our choice |
| $p$ | nominal pressure on level glass | Pa | 1800, 3600 or 7200 |
| $g$ | gravitational acceleration | m/s² | 9.81 |

For three pads of 900 mm² this gives 0.50, 0.99 and 1.98 kg. On the tilted glass the real pressure is lower by the factor $\cos\theta_{slip}$, so we record both.

**The procedure** is in our test plan, [docs/test_plan.md](../docs/test_plan.md), under "Test 1: slide test", with the material list, the record sheet and the pass rule.

**When does a rubber pass?** The lowest of 5 readings, on the worst surface, at 3600 Pa, must reach at least **0.621** at the tilt of MIST. This **minimum** holds the robot still, and at steady speed, **with the brush lifted**, so without any help from it. We **prefer** a rubber that reaches **0.70** in the same test, because that leaves 0.48 m/s² for braking (Q18, proposed). We do not lower this target because of Q9. The same lowest reading also sets $a_{max}$ (Step 2) and the highest speed downhill: 0.11, 0.17 and 0.21 m/s for friction 0.65, 0.70 and 0.76, if we allow 50 mm for stopping (entry 05, Step 6).

We do not name a test standard, because we have not checked one at its source.

## What this entry commits us to, and what is still open

**Commits us to:**

- Checking every design against both conditions, sliding and tipping, with $n = 1.5$ as the target.
- Counting $F_b$ as positive down the slope. The brush sweeps down the slope on every lane (Q9 and Q10, proposed), so in normal cleaning $F_b$ is negative. We still design the tracks to hold without this help, and we check the wrong direction, and a stopped brush on the glass, as fault cases.
- Lifting the brush whenever it does not clean (Q12, proposed).
- Track area that follows the robot mass, so that friction values are used only at pressures where they hold (Q15, proposed).
- Answering slip with contact area, rubber and tread first. We do not add weight for grip.
- A tilt range of 0 to 30 deg (Q19, decided), and downforce above the tilt where friction alone runs out (Q20, proposed).
- Cleaning dry above the wet limit, with water only on droppings (Q22, proposed).
- Limiting uphill starts and downhill braking to $a_{max}$ in the control software, from the friction that we measure (Q16, proposed).
- Running the slide test before we choose a track.

**Still open:**

- $\mu_s$ on our glass, dry, dusty and wet (site file row 68). The dusty value decides whether Q22 works.
- $F_b$ and $N_b$ of a real brush, and whether Q9 and Q10 are confirmed. The 0.05 $G$ and 0.1 $G$ used here are only examples.
- What we do if the best rubber passes 0.621 but not the preferred 0.70 (Q16 and Q18).
- Robot mass, track length, track gauge and centre of mass height.
- The tilt itself, which is not measured yet (site file row 42).
- At which tilt the downforce must switch on. That follows from the slide test. How we make it (small fans, larger propellers or suction), its mass and its energy use are for entries 08 and 09. Entry 06, Step 4, compares them.
- Crossing gaps and steps (entry 07: a step up the slope needs more friction than flat glass), wind, and vibration from the brush, which may lower the grip.
- The track area for 30 deg, once we know the robot mass (entry 08).

**What entry 03 (contact mechanics and abrasion) needs from here:**

| Quantity | Value | Where it comes from |
|---|---|---|
| Normal force on both tracks | $0.924 G + F_d - N_b$ | Steps 1 and 3 |
| Share on the lower track when driving across | $1/2 + 0.414 h_c / b_t$, 0.638 in the example | Step 4 |
| Highest pressure compared with the mean | $1 + 2.485 h_c / l_t$, 1.62 in the example | Step 4 |
| Track area for a highest pressure of 3600 Pa | 253, 518 and 816 cm² for 6.2, 12.7 and 20 kg | Step 5 |
| Largest brush push down the slope, hexagon tread | 0.085 $G$ | Step 2 |
| Shear force of the tracks on the glass, steady | $0.383 G + F_b$ | Step 1 |
| Pressures at which we will have friction data | 1800, 3600 and 7200 Pa | Step 6 |

## References

- #15, Applied Sciences 12(13), 6605, 2022. https://doi.org/10.3390/app12136605 (full text; Equation 20 and Table 2)
- #16, Applied Sciences 14(1), 145, 2023. https://doi.org/10.3390/app14010145 (full text; sections 5.2 and 5.3, Figures 11 and 12; the two middle pressure points are read from Figure 12)
- Masses of #1, #2 and #6, and all friction values: `data/raw/catalogue.csv`.
- Panel and site values: `data/raw/mist_site_panel.csv`.
- The equations follow from Newton's laws and Coulomb friction. The check script derives them again from the force and moment balance.
