# 01: Site and panel parameters

*We fix the coordinate frames, list what we know about the surface, and mark what we still have to measure.*

Status: checked. Date: 2026-12-24. Check script: `checks/check_01_site_and_panel_parameters.py`.

---

## Why we are asking this now

Every later entry will ask something of the same surface. How steep is it? How wide is the gap? How high is the step at the frame? If each entry kept its own numbers, they would soon disagree.

So we ask: **what exactly is the surface our robot works on, described so that every later entry can use it as parameters?** A parameter is a quantity with a name that we can change without rewriting the equations. That matters twice: many of our MIST values are still unknown, and we want the design to suit other panels too.

## Modelling assumptions made in this entry

1. **The block is one flat plane.** All four glass surfaces lie in the plane z = 0. Real modules can sit slightly higher or lower than their neighbours. We carry that as a separate parameter, the height mismatch.
2. **The rows are level.** The x axis is horizontal, so the whole tilt is about x. We have not checked this. The measurement plan includes it (item for row 42).
3. **Modules are perfect rectangles, all aligned.** The gaps have constant width.
4. **Gravity is constant and points straight down.**
5. **The panels do not bend** under the robot in this entry.
6. **We describe Site A.** Site B is almost entirely unmeasured. It appears only in the measurement plan.

## The frame convention, fixed once

We fix the frames before any equation, because a wrong sign here would not look wrong. The robot would simply slide the wrong way in our calculations. Every later entry uses these frames without defining them again. A *frame* is an origin plus three perpendicular axes. *Right-handed* means that if the fingers of the right hand curl from x to y, the thumb points along z.

**Panel frame P (fixed to the 2 x 2 block), right-handed:**

- origin: the lower-left corner of the block, seen by a person who stands below the table and looks up the slope at the glass. It is the outer frame corner of the lower-left module, projected onto the glass plane.
- panel x: along the row, to the right. It is horizontal.
- panel y: **up the slope**.
- panel z: normal to the glass (perpendicular to it), pointing **out of the glass**, toward the sky.

So the glass is at z = 0, the robot is at positive z, and the frame lip rises to a positive z.

**World frame W (fixed to the building), right-handed, z up:**

- origin: the same point as the panel frame.
- world x: the same direction as panel x.
- world y: horizontal, pointing from the lower edge toward the higher edge.
- world z: **straight up**.

Gravity therefore points along **negative** world z. Our world axes have no compass meaning.

**Rotation sense.** Panel frame P is world frame W rotated by the tilt $\theta$ about the shared x axis. Positive $\theta$ lifts the y axis, by the right-hand rule. A vector written in panel axes is converted to world axes by

$$\mathbf{a}^{W} = R(\theta) \mathbf{a}^{P}$$

```math
R(\theta) =
\begin{bmatrix}
1 & 0 & 0 \\
0 & \cos\theta & -\sin\theta \\
0 & \sin\theta & \cos\theta
\end{bmatrix}
```

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mathbf{a}^{P}$, $\mathbf{a}^{W}$ | the same vector, written in panel axes and in world axes | any | general |
| $R(\theta)$ | rotation matrix from panel axes to world axes | none | from the frame definitions above |
| $\theta$ | tilt of the panel | deg | 22.5 (site sheet row 42, stated by the site technician, to be measured) |

To go from world to panel axes we use the transpose of $R$ (rows and columns swapped), which undoes the rotation.

Two quick checks by eye. The panel y axis becomes $(0, \cos\theta, \sin\theta)$ in world axes, which points forward and up, as it should. The panel z axis becomes $(0, -\sin\theta, \cos\theta)$, which points up and leans back toward the lower edge, as the glass does.

## Step 1: What we know, and how well

The table shows the parameters that the robot needs, read from `data/raw/mist_site_panel.csv`. "Row" is the number (#) in that file, and "Purpose" is its section there: A robot design, B checking the result, C deployment and operations, D lab test rig, E panel identity and reference. The rows stand in file order. We leave out the electrical data, the cables and the junction box because the robot does not touch them.

The status tells us how far to trust a value:

| Status | Meaning |
|---|---|
| datasheet | from the manufacturer, not checked on our own modules |
| derived | calculated from other rows, only as good as those rows |
| our measurement (approx) | we measured or saw it on site, but not with a precise tool |
| stated by the site technician, to be measured | someone told us, and no tool has confirmed it |
| photo, to be confirmed | we saw it in photos only |
| NULL | we do not know it yet |

<!-- parameters start -->
| Symbol | Meaning | Value | Unit | Status | Source | Row | Purpose |
|---|---|---|---|---|---|---|---|
| $L$ | module length | 2278 | mm | datasheet | Both datasheet versions | 7 | A |
| $W$ | module width | 1134 | mm | datasheet | Both datasheet versions | 8 | A |
| $t_f$ | module thickness (frame height) | 30 | mm | datasheet | Both datasheet versions | 9 | A |
| $\theta$ | tilt | 22.5 | deg | stated by the site technician, to be measured | Site technician, 23 Dec 2026 | 42 | A |
| none | table layout | 2 modules high, portrait (to confirm) | none | photo, to be confirmed | Site photos | 43 | A |
| $g_x$ | row gap, between modules in a row | ~50.8 (2 in) | mm | our measurement (approx) | our measurement | 45 | A |
| $g_y$ | slope gap, between upper and lower module | NULL | mm | NULL | none yet | 46 | A |
| $\delta_m$ | height mismatch between neighbouring modules | NULL | mm | NULL | none yet | 51 | A |
| none | clamps on the glass side | None visible; modules appear bolted to rails underneath (to confirm) | none | photo, to be confirmed | Site photos | 49 | A |
| $t_g$ | front glass thickness | 2 | mm | datasheet | Both datasheet versions | 13 | A |
| none | glass type and anti-reflective (AR) coating, a thin layer that lets in more light | NULL | none | NULL | none yet | 15 | A |
| none | frame material | Aluminium, silver anodized | none | datasheet | Both datasheet versions | 16 | A |
| none | frame profile (shape of its cross-section) | NULL | mm | NULL | none yet | 17 | A |
| $h_l$ | frame lip height, how far the frame stands above the glass | NULL | mm | NULL | none yet | 18 | A |
| $b_f$ | frame face width, the part of the frame seen from the front | NULL | mm | NULL | none yet | 19 | A |
| $p_t$ | front load in the test, even pressure | 5400 | Pa | datasheet | Both datasheet versions | 21 | A |
| $p_d$ | front design load | 3600 | Pa | derived | 5400 / 1.5 | 23 | A |
| $T_{op}$ | operating temperature range of the module | -40 to +85 | deg C | datasheet | 585 to 605 W sheet | 28 | A |
| NMOT | nominal module operating temperature, typical in normal outdoor use | 41 +/- 2 | deg C | datasheet | 580 to 600 W sheet | 29 | A |
| $T_g$ | glass surface temperature at midday | NULL | deg C | NULL | none yet | 30 | A |
| $N_x$ | modules per table along the row | NULL | modules | NULL | none yet | 44 | C |
| $h_1$ | height of the lower edge above the roof | NULL | mm | NULL | none yet | 47 | C |
| $h_2$ | height of the upper edge above the roof | NULL | mm | NULL | none yet | 48 | C |
| $a$ | aisle width between tables | NULL | mm | NULL | none yet | 50 | C |
| $m_m$ | module mass | 32.1 (580 to 600 W sheet) / 31.1 (585 to 605 W sheet) | kg | datasheet, two versions differ | Two datasheet versions | 10 | D |
| $t_b$ | back glass thickness | 2 | mm | datasheet | Both datasheet versions | 14 | E |
| $p_{t,b}$ | back load in the test, even pressure | 2400 | Pa | datasheet | Both datasheet versions | 22 | E |
| $p_{d,b}$ | back design load | 1600 | Pa | derived | 2400 / 1.5 | 24 | E |
<!-- parameters end -->

Three things stand out:

- **The tilt is not a measurement yet.** Almost every force in later entries depends on it.
- **The two values that decide how the robot crosses an edge are both NULL:** the frame lip height and the height mismatch.
- **The design load is not a limit for a track or a wheel.** It is an even pressure over the whole module, and it was derived by dividing the test load by 1.5. A small loaded patch can stress the glass more. Entry 03 treats that.

## Step 2: Where the four modules lie

We number the modules by column $i$ (1 left, 2 right) and by row $j$ (1 lower, 2 upper). The lower-left corner of module $(i, j)$ is at

$$x_i = (i - 1)(W + g_x)$$

$$y_j = (j - 1)(L + g_y)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $x_i$, $y_j$ | position of the lower-left corner of module $(i, j)$ in the panel frame | mm | calculated |
| $i$, $j$ | column and row number of the module | none | 1 or 2 |
| $W$ | module width, along x | mm | 1134 (row 8, datasheet) |
| $L$ | module length, along y | mm | 2278 (row 7, datasheet) |
| $g_x$ | row gap, between left and right modules | mm | 50.8 (row 45, our measurement, approx) |
| $g_y$ | slope gap, between lower and upper modules | mm | NULL (row 46) |

The right column therefore starts at x = 1184.8 mm. This is also the module pitch, the distance from one module to the same point on the next. The upper row starts at y = 2278 mm plus $g_y$.

## Step 3: Derived quantities

The slope gap is NULL, so we keep it as a symbol. We do not put a guess in its place.

**Block width.** Two modules and one row gap:

$$B = 2W + g_x$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $B$ | block width, along x | mm | **2318.8**, calculated |
| $W$ | module width | mm | 1134 (row 8) |
| $g_x$ | row gap | mm | 50.8 (row 45, approx) |

**Block slope length.** Two modules and one slope gap:

$$S = 2L + g_y$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $S$ | block length up the slope, along y | mm | **4556 + $g_y$**, calculated (agrees with row 59) |
| $L$ | module length | mm | 2278 (row 7) |
| $g_y$ | slope gap | mm | NULL (row 46) |

**Rise.** The height gained from the lower to the upper edge:

$$H_r = S \sin\theta$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $H_r$ | vertical rise of the block | mm | **1743.5 + 0.383 $g_y$**, calculated (agrees with row 60) |
| $S$ | block slope length | mm | 4556 + $g_y$ (above) |
| $\theta$ | tilt | deg | 22.5 (row 42, to be measured) |

**Horizontal run.** The floor distance under the block:

$$D = S \cos\theta$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $D$ | horizontal run of the block | mm | **4209.2 + 0.924 $g_y$**, calculated (agrees with row 61) |
| $S$ | block slope length | mm | 4556 + $g_y$ (above) |
| $\theta$ | tilt | deg | 22.5 (row 42, to be measured) |

**Module area.** The area of one module, and of the four in the block:

$$A_m = L W$$

$$A_b = 4 A_m$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $A_m$ | area of one module, including its frame | m² | **2.583**, calculated |
| $A_b$ | area of the four modules, without the gaps | m² | **10.33**, calculated (agrees with row 63) |
| $L$ | module length | m | 2.278 (row 7) |
| $W$ | module width | m | 1.134 (row 8) |

Row 63 calls this "glass area". Strictly it is the module area. The visible glass is smaller by the frame face, whose width is NULL (row 19). When we measure coverage, we must say which of the two we mean. We now count it over the **glass** (decision Q17, proposed; entry 05).

**Gravity on the slope.** In world axes gravity is $(0, 0, -G)$. We convert it with the transpose of $R$:

$$\mathbf{G}^{P} = R(\theta)^{T} \mathbf{G}^{W} = (0, -G \sin\theta, -G \cos\theta)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mathbf{G}^{W}$, $\mathbf{G}^{P}$ | weight of the robot as a vector, in world axes and in panel axes | N | calculated |
| $G$ | size of the robot weight | N | not decided yet, so we give results per unit weight |
| $R(\theta)^{T}$ | transpose of the rotation matrix | none | defined above |
| $\theta$ | tilt | deg | 22.5 (row 42, to be measured) |

Both signs are negative, which is what we expect. The first part pulls the robot **down the slope** (negative y). The second presses it **onto the glass** (negative z). Per unit weight:

$$\frac{G_s}{G} = \sin\theta$$

$$\frac{G_n}{G} = \cos\theta$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $G_s / G$ | share of the weight that pulls down the slope | none | **0.383**, calculated (agrees with row 66) |
| $G_n / G$ | share of the weight that presses on the glass | none | **0.924**, calculated |
| $\theta$ | tilt | deg | 22.5 (row 42, to be measured) |

**How much does the uncertain tilt matter?** If the real tilt were 23.5 deg, 1 deg more than we were told, the pull down the slope would grow by about 4.2 percent, while the force on the glass would fall by about 0.7 percent. So an error of 1 deg is worth measuring away. Whether the robot slides is the question of entry 02.

## Step 4: Parametric envelope

We design for any panel, with MIST as the first case (`decisions.md`, Q3). A *design range* is the span of values that the robot should handle, by adjustment or by a change of parts.

**The tilt range is decided: 0 to 30 deg** (`decisions.md`, Q19). All other ranges below are proposed, to be decided. They are an open decision (Q7), not requirements.

<!-- envelope start -->
| Variable | Meaning | MIST value | Design range | Unit | Why this range | Status |
|---|---|---|---|---|---|---|
| $\theta$ | tilt | 22.5 (to be measured) | 0 to 30 | deg | fixed rooftop mounts; the best year-round tilts that we found for Dhaka lie between 20.83 and 30 deg (Q19) | decided (Q19) |
| $L$ | module length | 2278 | 1700 to 2400 | mm | assumed, to be checked against datasheets of other common modules | proposed, to be decided |
| $W$ | module width | 1134 | 1000 to 1310 | mm | assumed, to be checked against datasheets of other common modules | proposed, to be decided |
| $g_x$ | row gap | 50.8 (approx) | 0 to 60 | mm | 60 mm is the limit stated for MR-T1 (#13), and leaves 9.2 mm above our value | proposed, to be decided |
| $g_y$ | slope gap | NULL | 0 to 60 | mm | assumed equal to the row gap range until we measure it | proposed, to be decided |
| $h_l$ | frame lip height | NULL | 0 to 5 | mm | assumed, to be measured | proposed, to be decided |
| $\delta_m$ | height mismatch | NULL | 0 to 10 | mm | assumed, to be measured | proposed, to be decided |
<!-- envelope end -->

A wide range has a price. A larger gap asks for longer tracks, and a higher lip asks for more ground clearance. Entry 02 now shows what the steeper tilts cost: 30 deg needs a wet friction coefficient of 0.866, and the best wet value we have is 0.76. So the robot needs added downforce on steep panels (Q20, proposed). We decide the other ranges after the roof visit.

## Step 5: Measurement plan

There is one item for every value that is NULL or unconfirmed. The number of readings is our own choice: enough to see whether a value varies from place to place. The printable version, with safety notes and a record sheet, is [docs/measurement_plan.md](../docs/measurement_plan.md).

<!-- plan start -->
**Site A roof, most urgent first**

| No. | Row | What to measure | Where | Instrument | Readings | How to record it |
|---|---|---|---|---|---|---|
| 1 | 18 | Frame lip height above the glass | 3 modules; middle of all 4 sides and near 1 corner | depth rod of the calipers, plastic pad on the glass | 15 | mm, to 0.1; note where dirt collects |
| 2 | 45 | Gap between modules in a row | 3 tables, 3 gaps each; bottom, middle and top of the gap | calipers | 27 | mm, to 0.1; mean, smallest and largest |
| 3 | 46 | Gap between upper and lower module | 3 tables, 3 modules each; left, middle and right | calipers; feeler gauge if it is very narrow | 27 | mm, to 0.1; mean, smallest and largest |
| 4 | 70 | Distance from the water tap to the array, and the tap itself | from the tap along the way the hose would lie, to the nearest and the farthest table | tape; pressure gauge that fits the tap | 2 distances, 3 pressure readings | m, to 0.1; height difference; tap thread; pressure in bar, with the tap closed behind the gauge |
| 5 | 42 | Tilt up the slope, and level along the row | 3 tables; lower, middle and upper part of each, on the frame | digital inclinometer, or phone app | 9 up the slope and 9 along the row; at each spot turn the tool by 180 deg and average | deg, to 0.1; both directions separately |
| 6 | 51 | Height difference between neighbouring modules | at 3 row gaps and 3 slope gaps; both ends and middle | straightedge laid across the frames, feeler gauge under it | 18 | mm, to 0.1; note which module is higher |
| 7 | 19 | Frame face width seen from the front | 3 modules; one long and one short side | calipers | 6 | mm, to 0.1; long and short side separately |
| 8 | 47 | Height of the lower edge above the roof | 3 tables; left and right end | tape | 6 | mm, to 5; to the bottom of the frame |
| 9 | 48 | Height of the upper edge above the roof | 3 tables; left and right end | tape | 6 | mm, to 5; compare with the lower edge plus the rise |
| 10 | 50 | Aisle width between tables | every aisle at Site A; both ends | tape | 2 per aisle | mm, to 10; horizontal, at the narrowest point |
| 11 | 30 | Glass surface temperature at midday | 3 modules; clean and dusty spots | IR (infrared) thermometer, set for glass | every 30 min from 11:00 to 15:00 | deg C, with time, air temperature and sky condition |
| 12 | 43 | Table layout: 2 modules high, portrait | every table at Site A | by eye, photo | 1 per table | yes or no, with a photo |
| 13 | 44 | Modules per table along the row | every table at Site A | count, photo | 1 per table, counted twice | whole number per table, on a sketch of the roof |
| 14 | 49 | Clamps or bolts above the glass | 3 tables; all edges, also from below | by eye, photo; calipers if something stands out | 1 per table | yes or no, photo, and height in mm if there is one |
| 15 | 10 | Module mass | sticker on the back of 1 module | camera | 1 | kg, with a photo of the sticker |
| 16 | 31 | Rated values for the 590 W module | the same sticker | camera | 1 | W, V and A as printed; note the datasheet version that matches |
| 17 | 58 | Power lost to dirt | 1 dusty module, before and after a manual clean | I-V tester (measures current against voltage) and irradiance sensor, used by a qualified electrician | 3 before and 3 after | percent, corrected for sunlight and temperature |

**Site B roof**

| No. | Row | What to measure | Where | Instrument | Readings | How to record it |
|---|---|---|---|---|---|---|
| 18 | 52 | Tilt | 3 tables; lower, middle and upper part of each | digital inclinometer, or phone app | 9, each averaged with a 180 deg turn | deg, to 0.1 |
| 19 | 53 | Table layout | every table | by eye, photo | 1 per table | modules up the slope, portrait or landscape, with a photo |
| 20 | 54 | Structure height above the roof | 3 places; lower and upper edge | tape | 6 | mm, to 10; lower and upper edge separately |
| 21 | 6 | Number of modules on Site A and Site B | both roofs | count, photo | 1 per roof, counted twice by different people | whole number per site |

**Lab, on spare modules**

| No. | Row | What to measure | Where | Instrument | Readings | How to record it |
|---|---|---|---|---|---|---|
| 22 | 67 | Spare modules: number, model, size and glass | lab store | count; tape for size; photo of each sticker | 1 per module | number per model; mm; glass thickness from the datasheet of that model |
| 23 | 17 | Frame profile cross-section | 1 long and 1 short side, at the open end or from an offcut | calipers, and a drawing on squared paper | 3 per dimension | sketch with dimensions in mm, to 0.1 |
| 24 | 20 | Mounting hole positions | back of 1 module | tape; calipers for hole size | 2 per hole | mm from the nearest frame corner, on a sketch |
| 25 | 12 | Cell size | 1 module, through the glass | tape or ruler | 3 cells, both directions | mm, to 1 |
| 26 | 68 | Friction of track rubbers on this glass | spare 590 W module on a tilting frame | inclinometer and rubber samples (slide test) | 5 per rubber, surface (dry, dusty, wet, wet and dusty together) and pressure (1800, 3600, 7200 Pa), and 5 holding runs each at 25 and 30 deg per rubber and surface | deg at which it starts to slide; holds at 25 and 30 deg, yes or no; rubber type, hardness and pressure |
| 27 | 69 | Scratches from candidate brushes | spare 590 W module, marked test areas | brush samples, our own dust, microscope or macro photos (scratch test) | per brush, 3 areas for dry and 3 for wet at each of the 2 brush forces (12 areas), plus 1 area not brushed and 1 cleaned by hand | photos before and after; brush, force, number of passes |

**Questions to the manufacturer or installer**

| No. | Row | What to measure | Where | Instrument | Readings | How to record it |
|---|---|---|---|---|---|---|
| 28 | 15 | Glass type (tempered or heat-strengthened) and AR coating | written request | email or letter | 1 answer in writing | glass type, coating type and hardness, with the document name |
| 29 | 41 | Bifaciality factor (strength of the back side against the front) | written request | email or letter | 1 answer in writing | percent, with the document name |
<!-- plan end -->

## What this entry commits us to, and what is still open

**Commits us to:**

- The panel frame P and the world frame W, as defined here, in every later entry, in simulation and in firmware.
- The symbols in this entry. Later entries use $L$, $W$, $g_x$, $g_y$, $\theta$ and the others with the same meaning.
- A tilt range of 0 to 30 deg (Q19, decided). MIST, at 22.5 deg, is one case in it.
- Reading values from `data/raw/mist_site_panel.csv`, and keeping NULL values as symbols until we measure them.

**Still open:**

- Every NULL and unconfirmed value in the measurement plan. The most urgent are the tilt, both gaps, the frame lip height and the height mismatch.
- The design ranges except the tilt (`decisions.md`, Q7).
- Whether the rows are really level (assumption 2) and the block really flat (assumption 1).
- What small moving loads the 2.0 mm glass can take. The datasheet gives only even pressure.
- Friction on our own glass (entry 02 and test 1).

## References

- Panel and site values: `data/raw/mist_site_panel.csv`. Its "Source" column names the datasheet version, photo or visit behind each value.
- Limits of MR-T1 (#13), tilt of the panels in #17, and the best tilt in the MIST thesis (#29): `data/raw/catalogue.csv`, with sources in entry 00. The other tilt studies are listed with Q19 in `decisions.md`.
