# 03: Contact mechanics and abrasion

*We work out what our tracks and brush do to the 2.0 mm glass, and what scratches it or wears its coating.*

Status: checked. Date: 2026-12-24. Check script: `checks/check_03_contact_mechanics_and_abrasion.py`. Figures: `figures/make_entry_03_figures.py`. Test procedures: [docs/test_plan.md](../docs/test_plan.md).

## Revision note, 2026-12-27

**The smaller prototype (Q30) meets limit L4 only if its centre of mass sits 15 mm uphill of the middle.** Values: 12.85 kg, main tracks of 2 x 70 x 350 mm = 490 cm², crossed tracks of 2 x 102 x 190 mm, one 240 mm uphill of the other (from the drawn model). The centre of mass is about 78 mm above the glass (inferred, to be confirmed in CAD).

<!-- small start -->
| Tilt (deg) | Mean pressure (Pa) | Highest, centre in the middle (Pa) | Highest, centre 15 mm uphill (Pa) |
|---|---|---|---|
| 0 | 2573 | 2573 | 3234 |
| 22.5 | 2377 | 3693 | 3082 |
| 25 | 2332 | 3785 | 3186 |
| 30 | 2228 | 3948 | 3375 |
<!-- small end -->

- **Main tracks at 25 deg:** 3190 Pa with the centre 15 mm uphill, 3780 Pa without (rounded in Q30).
- **Lower crossed track at 25 deg:** about 3570 Pa mean, with the centre 15 mm uphill and 8.5 mm higher, because the robot is lifted (inferred). In the middle it would be about 3940 Pa.
- **Mass margin:** the crossed tracks reach 3600 Pa at 12.96 kg, about 0.11 kg more. The main tracks reach it at 14.5 kg. Wiring, hose and water are still missing from the 12.85 kg.

*The note of 2026-12-25 below is for the old 15.27 kg model and stays as history.*

## Revision note, 2026-12-25

**The tracks of our 3D model are too small for limit L4.** We put the model (Q23) into the method of Step 1: 15.27 kg, main tracks of 2 x 60 x 300 mm = 360 cm² (all from the 3D model), and a centre of mass about 72 mm above the glass (estimate, +/- 10 mm). *Updated later the same day:* the first version assumed 100 mm.

<!-- proto start -->
| Tilt (deg) | Mean pressure (Pa) | Highest pressure (Pa) | Area for 3600 Pa, track of 300 mm (cm²) | Width of each track (mm) | Area, track of 400 mm (cm²) |
|---|---|---|---|---|---|
| 0 | 4161 | 4161 | 416 | 69 | 416 |
| 22.5 | 3844 | 6137 | 614 | 102 | 556 |
| 25 | 3771 | 6304 | 630 | 105 | 567 |
| 30 | 3604 | 6600 | 660 | 110 | 585 |
<!-- proto end -->

- **At the rated 25 deg we need 630 cm², 1.75 times what the model has.** The uncertainty of the centre of mass gives 595 to 666 cm². A mass of about 8.7 kg would fit on today's tracks.
- **Proposed for the next model:** 2 x 65 x 450 mm = 585 cm². Longer tracks have a lower peak, 3360 Pa at 25 deg, so they carry up to about 16.4 kg. They conflict with the present position of the crossed tracks, so the layout must change (Q15).
- **Crossed tracks,** 2 x 70 x 220 mm = 308 cm² (from the 3D model): the mean on level glass is 4864 Pa. They stand 590 mm apart up the slope. At 25 deg the lower one carries 4910 Pa, and both together need about 420 cm².
- This is an open problem in Q15 and Q25. Weight carried by the brushes would lower the values a little.

---

## Why we are asking this now

Our brief says "no scratches". A robot can harm the glass in two different ways. It can **break** it, by pressing too hard on one spot. Or it can **scratch** it, by sliding something hard over it. The two need different answers, so we ask: **what loads do our tracks and brush put on the 2.0 mm glass, and when do they scratch it or wear its coating?**

The short answer: the weight of a small robot is a minor load for the module. Grit that slides under load is the real danger, and only our own test can say how much is too much.

## Modelling assumptions made in this entry

1. **The robot moves slowly and evenly.** No impact, and no drop from the UAV.
2. **The tracks lie flat, and the pressure changes in a straight line along and across them** (entry 02, Step 4). Real tracks press harder under each road wheel, so real peaks are higher.
3. **The module is a flat plate, held at its four edges and free to rotate there** (*simply supported*). It bends by less than about half its thickness. Step 2 shows where this fails.
4. **The brush is a cylinder that keeps its shape**, except that the bristles bend where they touch the glass.
5. **Brush friction follows Coulomb's law**, with one constant coefficient.
6. **Wear follows the Archard law.** This describes slow, even wear. It does not predict a single deep scratch.
7. **Example sizes from entry 02:** track length 400 mm, track gauge 300 mm, centre of mass height 100 mm. New here: the track width follows the robot mass, so that every example meets limit L4 (decision Q15, proposed): **32, 65 and 102 mm** for 6.2, 12.7 and 20 kg. All are **assumed, to be decided**.

The robot masses 6.2, 12.7 and 20 kg belong to #1, #2 and #6 in our catalogue. They are parameters, not a choice.

## Step 1: Pressure under the tracks

*Contact pressure* is the force on each unit of area that touches. The mean under both tracks is

$$p_{mean} = \frac{G \cos\theta}{2 l_t w_t}$$

The slope moves load to the downhill side (entry 02), so the *pressure distribution*, the way pressure is spread over the contact, is not even:

$$p_{along} = p_{mean} \left( 1 + \frac{6 h_c \tan\theta}{l_t} \right)$$

$$p_{across} = 2 p_{mean} \left( \frac{1}{2} + \frac{h_c}{b_t} \tan\theta \right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $p_{mean}$ | mean contact pressure of both tracks | Pa | calculated |
| $p_{along}$ | highest pressure when the robot heads up or down the slope, at the downhill end of the tracks | Pa | calculated |
| $p_{across}$ | mean pressure under the lower track when the robot heads across the slope | Pa | calculated |
| $G$ | weight of the robot, mass times 9.81 m/s² | N | parameter |
| $\theta$ | tilt | deg | 22.5 (site file row 42, stated by the site technician, to be measured) |
| $l_t$ | contact length of a track | mm | 400, assumed |
| $w_t$ | contact width of one track | mm | 31.6, 64.8 and 102.0 for our three masses, from L4 with $l_t$ = 400 mm |
| $b_t$ | track gauge | mm | 300, assumed |
| $h_c$ | height of the centre of mass above the glass | mm | 100, assumed |

At 22.5 deg the first bracket is $1 + 2.485 h_c / l_t$ = 1.62, and twice the second is 1.28. While the robot turns, both effects act together in part. Their product, 2.07, is a safe upper bound for any heading.

<!-- tracks start -->
| Mass (kg) | Normal force (N) | Contact area for highest = 3600 Pa, along (cm²) | Track width (mm) | Mean (Pa) | Lower track, across (Pa) | Highest, along (Pa) | Upper bound, any heading (Pa) |
|---|---|---|---|---|---|---|---|
| 6.2 | 56.2 | 253 | 31.6 | 2220 | 2834 | 3600 | 4594 |
| 12.7 | 115.1 | 518 | 64.8 | 2220 | 2834 | 3600 | 4594 |
| 20 | 181.3 | 816 | 102.0 | 2220 | 2834 | 3600 | 4594 |
<!-- tracks end -->

**The area follows the mass.** We first set the highest pressure along the slope to 3600 Pa, and then find the area. With the same track length, the pressures are then the same for every mass, and only the width changes. An earlier version of this entry used 400 cm² for every robot, which gave 7347 Pa at 20 kg and broke our own limit L4.

**There is a second way: longer tracks instead of wider ones.** With a width of 50 mm, our three masses need 290, 484 and 686 mm of length. That is less area at 12.7 and 20 kg, because a longer track also evens out the pressure. But longer tracks slide more in a turn and leave a wider unbrushed strip at the upper edge. Entry 05 shows the price. We do not choose here.

Two cautions. The masses are without water, and a full tank adds to them (entry 04), so the real area must be sized for the full robot. And the upper bound for any heading stays above 3600 Pa. It would matter in a turn, which Q14 rules out. Downforce adds to the normal force, and the brush takes $N_b$ away from it.

![Track pressure against contact area](figures/entry_03_pressure_vs_track_area.png)

**How to read the 3600 Pa line.** It is the safe working load of the module when spread evenly over its *whole* area (site file row 23). A track covers only a small part. So passing the line does not mean that the glass breaks, and staying below it does not prove that the glass is safe. We use it as a yardstick because it also keeps rubber friction high (entry 02, Step 5).

**A better feeling for the size of the load:** 3600 Pa on a whole module is 9300 N. A 20 kg robot presses with 181 N, which is 1.9 percent of that. The total load is small. What matters is where it acts.

## Step 2: Bending of the glass under a local load

A plate under a load bends. *Plate bending* stretches the lower face of the plate and squeezes the upper face. The stress that this causes is the *flexural stress*. Glass breaks when the stretching at some surface flaw gets too high.

We use a formula from **Roark's Formulas for Stress and Strain**: rectangular plate, all four edges simply supported, load spread evenly over a small circle at the centre (Table 11.4, case 1b in the 7th edition, as cited by secondary pages; **we have not opened the book itself, so the table and case number are to be confirmed**). To be safe we did not trust the coefficient. We solved the same plate with a Navier series, a sum of sine waves that satisfies the plate equation. It agrees with the formula within 0.2 percent, and the check script repeats this.

$$\sigma = \frac{3 P}{2 \pi t^2} \left( (1 + \nu) \ln \frac{2 b_m}{\pi r_0} + \beta \right)$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\sigma$ | highest flexural stress, at the centre | MPa | calculated |
| $P$ | load on the plate, at right angles to it | N | see the table below |
| $t$ | thickness of the plate | mm | 2.0 for the front glass (site file row 13) |
| $\nu$ | Poisson's ratio, how much a material narrows when stretched | none | 0.3, the value behind $\beta$. Glass is usually nearer 0.22, which gives a lower stress, so 0.3 is on the safe side |
| $b_m$ | short side of the module | mm | 1134 (row 8) |
| $r_0$ | radius of the loaded circle; the formula holds as written for $r_0 \ge t/2$ | mm | see the table below |
| $\beta$ | coefficient for long side / short side = 2.0 | none | 0.958 (Roark's table, confirmed by our series) |

**What counts as the plate?** The front glass is glued to the cells and to the back glass by a soft plastic layer. We do not know how well this layer passes on shear, so we calculate three cases:

- **A, front glass alone** carries everything. This is the worst case, and too pessimistic.
- **B, two panes that slide freely on each other**: each carries half the load, so the stress is half of A.
- **C, two panes that act as one plate of 4.0 mm**: the stress is a quarter of A.

The real module lies between B and C.

**The loads.** For the tracks we put the whole normal force on *one* circle with the area of *one* track (127, 259 and 408 cm², so a radius of 63.5, 90.8 and 114.0 mm). Two tracks spread the load more, so this is on the safe side: at 20 kg our series gives 1.4 times less for two real track strips. For comparison we add the full weight of the robot on one small spot of 10 mm radius, for example a corner or a stone under it, and a person of 70 kg who kneels with half the weight on one knee of 30 mm radius. The spot, the person and the knee are **assumed** values.

<!-- bending start -->
| Load case | $P$ (N) | $r_0$ (mm) | A, front glass alone (MPa) | B, two loose panes (MPa) | C, one 4 mm plate (MPa) |
|---|---|---|---|---|---|
| Tracks, 6.2 kg | 56.2 | 63.5 | 27.6 | 13.8 | 6.9 |
| Tracks, 12.7 kg | 115.1 | 90.8 | 50.2 | 25.1 | 12.5 |
| Tracks, 20 kg | 181.3 | 114.0 | 72.6 | 36.3 | 18.2 |
| 20 kg on one spot | 196.2 | 10.0 | 152.7 | 76.4 | 38.2 |
| One knee, 70 kg person | 343.4 | 30.0 | 208.7 | 104.4 | 52.2 |
<!-- bending end -->

**Two lessons.** Spreading the load matters: the same 20 kg gives 2.1 times more stress on one spot than on a track. And a knee is worse than any of our robots, which is one more reason why nobody kneels on a module.

### How far can we trust these numbers?

Not far. The formula assumes that the plate bends by less than about half its thickness. The deflection at the centre is

$$y_c = \alpha \frac{P b_m^2}{E t^3}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $y_c$ | deflection at the centre | mm | calculated |
| $\alpha$ | coefficient for long side / short side = 2.0 | none | 0.1805 (Roark's table, confirmed by our series for a point load) |
| $E$ | Young's modulus, the stiffness of the material | GPa | 70, assumed, a usual value for window glass, to be confirmed |
| others | as above | | |

For the 20 kg robot even case C gives 9.4 mm, more than twice the plate thickness. A plate that bends this far starts to carry load like a stretched skin (*membrane action*). This makes it stiffer, and the simple formula then normally gives too much stress. We can see how large this error gets: for the 5400 Pa test load the same theory gives 1059 MPa in case A and 265 MPa in case C, yet the datasheet says that the module passes this test.

So we treat the table as a **comparison between load cases, and a pessimistic one**. It is not a prediction of breakage. A trustworthy value needs a calculation for large deflections, or a load test on a spare module.

### How strong is the glass?

**We do not know.** The glass type is NULL (site file row 15). So we give the result as a ratio:

$$r_\sigma = \frac{\sigma}{\sigma_k}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $r_\sigma$ | stress ratio; it must stay well below 1 | none | calculated |
| $\sigma$ | flexural stress from the table above | MPa | calculated |
| $\sigma_k$ | characteristic bending strength of our glass, a value that nearly all panes exceed | MPa | NULL, to be obtained from the maker |

One study that we read in full measured the bending strength of small glass samples, 30 x 30 cm and 3 to 4 mm thick, without edge damage [R1]:

<!-- strength start -->
| Glass type | Mean strength (MPa) | Characteristic strength (MPa) | Ratio, tracks 20 kg, case A | Ratio, tracks 20 kg, case C | Ratio, 20 kg on one spot, case C |
|---|---|---|---|---|---|
| Annealed (float), not heat-treated | 206 ± 75 | 60 | 1.21 | 0.30 | 0.64 |
| Heat-strengthened | 203 ± 34 | 137 | 0.53 | 0.13 | 0.28 |
| Fully tempered | 335 ± 66 | 206 | 0.35 | 0.09 | 0.19 |
<!-- strength end -->

**These are not values for our glass.** Our panes are thinner, may be weaker at the edges and at drilled holes, and have been outside for years. The product standards also give characteristic values, but we could not open a source for them, so we leave them out.

**One warning from the same study.** Four module types were pressed until they broke. The type with two 2.0 mm panes, the same thickness as ours, was the weakest. It broke at 4020 ± 520 Pa on average, and the first one at 3440 Pa. It had a different size and frame, and was held at only four points, so this says nothing direct about our module. But it shows that a 2.0 mm double-glass module can break below the 5400 Pa test load of our datasheet, and even below our 3600 Pa yardstick. Mounting matters.

## Step 3: What the brush does

A rotating brush touches the glass because we set it a little too low. This depth is the *interference* $\delta_b$: how far the bristle tips would reach below the glass if it were not there. The bristles bend and press back. The width of the strip they touch follows from the circle:

$$w_b = 2 \sqrt{2 R_b \delta_b - \delta_b^2}$$

The *brush normal force* is the pressure of the bristles over this strip, and the *brush friction* is the drag that goes with it:

$$N_b = p_b w_b l_b$$

$$F_b = - \mu_b N_b$$

The minus sign is decision Q9 (proposed): the bristles sweep down the slope, so the glass pushes the robot up. The motor must supply the *brush torque* and the power

$$M_b = \mu_b N_b (R_b - \delta_b)$$

$$P_b = \mu_b N_b v_b$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $w_b$ | width of the contact strip | mm | calculated, to be compared with an ink print |
| $R_b$ | radius of the brush to the bristle tips | mm | 50, assumed |
| $\delta_b$ | interference | mm | 5, assumed |
| $N_b$ | brush normal force | N | NULL, brush force test |
| $p_b$ | mean contact pressure under the bristles | Pa | NULL, brush force test; examples below |
| $l_b$ | length of the brush | mm | 600, assumed |
| $F_b$ | force of the glass on the robot through the brush, positive down the slope | N | calculated |
| $\mu_b$ | brush friction coefficient | none | NULL, brush force test; 0.5 assumed in the example |
| $M_b$ | torque at the brush axis, without bearing losses | N m | calculated |
| $P_b$ | power used at the glass, without motor and gear losses | W | calculated |
| $v_b$ | speed of the bristle tips on the glass | m/s | 1.88, from 360 rpm, an example value in patent [R2] |

**What pressure is realistic?** We found one published range. A patent for a waterless robot with microfibre fins states that up to 0.1 g/cm² is enough for dust and sand, and 0.5 to 1.0 g/cm² for snow [R2]. This is a claim by the maker, not an independent test. The last row is the nominal pressure of a common laboratory brush test for paint, listed in [R3]. It is a harsh case.

<!-- brush start -->
| Example | $p_b$ (Pa) | $N_b$ (N) | Force per metre of brush (N/m) | Size of $F_b$ (N) | $M_b$ (N m) | $P_b$ (W) |
|---|---|---|---|---|---|---|
| Microfibre, dust, 0.1 g/cm² | 9.8 | 0.26 | 0.43 | 0.13 | 0.006 | 0.24 |
| Microfibre, snow, 0.5 g/cm² | 49 | 1.28 | 2.14 | 0.64 | 0.029 | 1.21 |
| Microfibre, snow, 1.0 g/cm² | 98 | 2.57 | 4.28 | 1.28 | 0.058 | 2.42 |
| Laboratory nylon brush, 1.5 kPa | 1500 | 39.2 | 65.4 | 19.6 | 0.88 | 37.0 |
<!-- brush end -->

A gentle brush needs very little force and power. If our test shows tens of newtons, the brush is set too deep.

### How the brush feeds back into entry 02

The brush does two things at once: it pushes along the slope, and it takes load off the tracks. With the direction of Q9, which Q10 (proposed) keeps on up and down lanes alike, the friction that the tracks need is

$$\mu_{req} = n \frac{G \sin\theta - \mu_b N_b}{G \cos\theta - N_b}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_{req}$ | static friction coefficient that the tracks need, at steady speed without downforce, as long as the top stays positive | none | calculated |
| $n$ | safety factor | none | 1.5 (Q8) |
| others | as above | | |

If we press harder, $\mu_{req}$ goes down only if

$$\mu_b > \tan\theta$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_b$ | brush friction coefficient | none | NULL, brush force test |
| $\tan\theta$ | tangent of the tilt | none | 0.414 at 22.5 deg |

This is an important result. **Q9 helps grip only if the brush friction coefficient is above 0.414 at our tilt.** Below that, the load taken off the tracks costs more than the push gives back. A slippery wet brush could well be below it. Q9 may still be right, because it moves dirt downhill, but we may not count on it for grip.

**The fault case.** If the brush turns the wrong way, or stands still **on the glass** while the robot drives up, it pushes the robot down. The limit is then

$$N_b \le G \frac{\mu_s \cos\theta - n \sin\theta}{\mu_s + n \mu_b}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $\mu_s$ | static friction coefficient of the tracks | none | 0.76, wet hexagon tread (#16), the best wet value we have. Measured at 4316 Pa, so it may be used for tracks at or below 3600 Pa (Q15) |
| others | as above | | |

![Brush force against brush normal force](figures/entry_03_brush_force_vs_normal_force.png)

The dots on the left are the margin of entry 02, 0.085 $G$. The dashed lines fall because the brush also unloads the tracks. Where a solid line crosses a dashed line, the safety factor is used up:

<!-- fault start -->
| Largest $N_b$ (N) for | $\mu_b$ = 0.2 | $\mu_b$ = 0.4 | $\mu_b$ = 0.6 | $\mu_b$ = 0.8 |
|---|---|---|---|---|
| 6.2 kg | 7.4 | 5.7 | 4.7 | 4.0 |
| 12.7 kg | 15.1 | 11.7 | 9.6 | 8.1 |
| 20 kg | 23.7 | 18.5 | 15.1 | 12.8 |
<!-- fault end -->

The microfibre examples above (0.26 to 2.57 N) stay inside even for the lightest robot. The range of $\mu_b$ is assumed.

## Step 4: Why glass gets scratched

**A scratch needs something harder than the surface.** *Hardness* is the resistance of a surface to being dented or scratched. The *Mohs scale* ranks minerals from 1 to 10 by which one scratches which. It is a ranking only, so 8 is not "twice" 4. Quartz has Mohs hardness 7 and window glass about 5.5 [R4]. So quartz grains scratch glass. Clean rubber, silicone, nylon and microfibre are all far softer than glass.

**Is there quartz in our dust?** Very likely. A study of road dust in Dhaka found quartz to be the dominant mineral [R5] (we read the abstract only). Dust on our roof can be different, so we look at our own dust under a microscope.

**Two ways to scratch.** Both are *abrasive wear*, the removal of material by something harder:

- *Two-body abrasion*: the hard point is fixed to one surface and is dragged over the other. Examples are a grain stuck in a bristle or pressed into the track rubber, or a bare metal edge.
- *Three-body abrasion*: loose grains roll and slide between two surfaces [R6]. This is grit trapped between the brush and the glass.

**Why sliding under load is the danger.** A grain that only rests on the glass does little. To make a line it must be pressed down *and* moved along. That is why:

- **A track that rolls is safer than one that skids.** A rolling track sets each rubber pad down and lifts it again, with almost no sliding. When a track skids, or when the robot turns on the spot by driving its tracks at different speeds (*skid-steer*), the pads drag the trapped grit under the full track pressure. Rolling is not harmless: it can still press a grain into the coating.
- **A soft brush with a low $N_b$ is safer**, because each grain is pressed less, and thin bristles let it escape.
- **Water helps, but it is no guarantee.**

**What published tests show.** In a study of solar glass coatings with nylon brushes [R3]:

- Most of the damage came from the test dust. Without dust, one coating lasted in the order of 100 to 1000 cycles instead of 50 to 200.
- Thin bristles (0.075 mm instead of 0.30 mm) delayed the damage by about a factor of ten.
- The damage came slowest with a wet brush and no dust, and fastest with dry dust.
- Even without dust, nylon brushes left fine scratches in that soft polymer coating.
- After only 10 cycles the mean scratch depth in a porous silica coating, 125 to 130 nm thick, was 42 to 136 nm. The scratches were about 1 to 2 micrometres wide, too fine to see by eye.

Another laboratory brushed a common anti-reflective coating with a 454 g nylon brush and dry test dust. The coating had lost its advantage after 100 cycles, while bare glass showed no change in reflection [R7].

**So the coating is the weak part, not the glass.** Whether our panels have a coating, and which one, is still NULL (site file row 15).

### Slow wear of the coating

For slow, even wear we use the *Archard wear law*. It was made for adhesive wear, and is also used for simple abrasive wear [R8]:

$$V = \frac{K F s}{H_v}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $V$ | volume of material removed | m³ | calculated |
| $K$ | wear coefficient, a number for how severe the wear is | none | **NULL** for our brush, dust and coating; it must come from our test |
| $F$ | normal force on the sliding contact | N | $N_b$ for the brush |
| $s$ | sliding distance | m | calculated |
| $H_v$ | indentation hardness of the softer surface, here the coating | Pa | NULL (row 15) |

For a brush we can go one step further. During one pass, each spot of glass is under the brush for the time $w_b / v_r$, and the bristles slide over it at about $v_b$. Dividing the volume by the area gives the depth of coating removed after $N_p$ passes:

$$h_w = \frac{K}{H_v} \frac{N_b}{l_b} \frac{v_b}{v_r} N_p$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $h_w$ | mean depth of coating removed | m | calculated |
| $N_b / l_b$ | brush normal force per metre of brush | N/m | brush force test |
| $v_b / v_r$ | bristle speed divided by driving speed, for $v_b$ much larger than $v_r$ | none | 9.4 for 1.88 m/s and an assumed driving speed of 0.2 m/s |
| $N_p$ | number of passes | none | see below |
| others | as above | | |

The contact width has dropped out. **Wear depends on the force per metre, the speed ratio and the number of passes.** So:

- Turning the brush faster or driving more slowly wears the coating more, even at the same force.
- **Standing still with the brush turning is the worst case.** With our example numbers, each second on one spot counts as 4.6 passes. That is why entry 04 soaks bird droppings instead of scrubbing them longer.
- Our test can find $K/H_v$ as one number. We do not need to know $K$ and $H_v$ separately.

**How many passes?** At one cleaning every 4 to 6 days (site file row 57) a module gets 1520 to 2280 **cleanings** in 25 years, the period used in [R3]. Most of the glass gets one pass each time. But neighbouring lanes overlap (entry 05: 170 mm in our example, so 29% of the block width), and an overlap strip gets **two** passes per cleaning. That makes 3040 to 4560 passes. We therefore test to **4600 passes** (decision Q17, proposed).

**Skidding compared with brushing.** The same law compares the two if we assume the same $K$. A robot on tracks that meet L4 (mean 2220 Pa, for any of our masses) that skids by 1 mm gives 2.2 Pa m of pressure times distance. One whole pass of the gentlest brush (9.8 Pa over 411 mm of sliding) gives 4.0 Pa m. **A skid of two millimetres costs about as much as a full brush pass.**

## Step 5: Design limits that we propose

All limits are **proposed**. Each one can be tested. L8 already has an answer in decision Q10, which test 2 must confirm.

<!-- limits start -->
| Limit | Statement | As an inequality | How we test it | Status |
|---|---|---|---|---|
| L1 | No part of the robot slides on the glass under load. Tracks only roll, and never turn on the glass, at any friction (Q14). A stopped brush that is dragged counts as sliding, so the brush is lifted when it does not clean (Q12). The turning brush is the only exception, inside L2 and L7. | slip distance of tracks = 0; needs $\mu_s \ge \mu_{req}$ with $n$ = 1.5 | slide test; test 3, part D; video of marks on the track; feeler gauge under the lifted brush | proposed |
| L2 | The brush force per metre stays below the value that passed the scratch test. | $N_b / l_b \le q_{lim}$, with $q_{lim}$ NULL | scratch and wear test | proposed |
| L3 | The brush cannot make the robot slide, even if it turns the wrong way. | $N_b \le G (\mu_s \cos\theta - n \sin\theta) / (\mu_s + n \mu_b)$ | brush force test and slide test | proposed |
| L4 | The highest track pressure stays at or below our yardstick. The track area follows the robot mass (Q15). | $p_{along} \le 3600$ Pa | contact print or pressure film under the tracks | proposed |
| L5 | The glass stress stays well below its strength. | $r_\sigma \le 1 / n_g$, with $n_g$ and $\sigma_k$ to be decided | answer from the maker; load test on a spare module | proposed |
| L6 | No hard part of the robot can touch the glass, also with a worn brush or a failed part. | clearance of every hard part > 0 | feeler gauge on the test rig | proposed |
| L7 | The brush never turns on one spot for longer than a set time. | dwell time $\le t_{lim}$, counted as passes at $v_r / w_b$ per second | scratch and wear test | proposed |
| L8 | No brushed grit reaches the tracks. | no new dust under the tracks after an uphill lane | grit check in the brush force test (test 2); photo of the track path on the test rig | addressed by Q10, to be confirmed in test 2 |
<!-- limits end -->

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $q_{lim}$ | highest brush force per metre that passed the scratch test | N/m | NULL, scratch and wear test |
| $n_g$ | safety factor for the glass | none | to be decided when we know the glass type |
| $t_{lim}$ | longest time the brush may turn on one spot | s | NULL, scratch and wear test |
| others | as above | | |

**How L8 and Q9 fit together.** A brush in front of a robot that drives up would throw the dirt towards its own tracks. Decision Q10 (proposed) avoids this. The brush is fixed at the downhill end, and the robot reverses instead of turning around. Going up, the brush trails and sweeps grit away from the tracks. Going down, it leads and pushes grit ahead, so the tracks follow on brushed glass. The brush motor keeps one direction. Two things remain: on an uphill drive the tracks still roll over any dust that was there before, and the lane change must not skid (L1). Entry 05 treats both. Q11 (proposed) brushes each lane from the top down. The mechanism for the lane change is still open (entry 06).

## Step 6: Our two lab tests

The full procedures, record sheets and pass rules are in [docs/test_plan.md](../docs/test_plan.md).

- **Brush force test (test 2)** measures $N_b$ and $F_b$ at 3 interference depths, dry and wet, in both turning directions. It gives $\mu_b$, tells us whether Q9 helps grip (is $\mu_b$ above 0.414?) and checks L3.
- **Scratch and wear test (test 3)** brushes marked areas up to 4600 passes with our own roof dust, dry and wet, with silicone foam (#24), soft nylon and microfibre. It gives $q_{lim}$ for L2. The pass and fail rule is written down before the first pass.

One point needs care: scratches of 1 to 2 micrometres cannot be seen by eye. So a check by eye is not enough, and we use a microscope or macro photos. The short-circuit current of a whole module hardly reacts to a small brushed area, because its cells are connected in series. The test plan says how we deal with that.

## What this entry commits us to, and what is still open

**Commits us to:**

- Treating sliding grit, not robot weight, as the main danger to the glass.
- Using 3600 Pa only as a yardstick, never as proof of safety.
- Writing every brush setting as force per metre of brush, with its speed ratio, so that test and robot can be compared.
- Checking the wrong brush direction and a stopped brush as fault cases (L3), and lifting the brush whenever it does not clean (Q12, proposed).
- Tracks that never turn on the glass (L1 and Q14, proposed), and a track area that follows the mass (Q15, proposed).
- Fixing the pass and fail rules before the scratch test starts.
- Not counting on the brush for grip until the test shows $\mu_b$ above 0.414.

**Still open:**

- Glass type, glass strength and coating (site file row 15). We ask the maker.
- $N_b$, $F_b$ and $\mu_b$ of real brushes, and $q_{lim}$ and $K/H_v$ for our dust and coating.
- How well the plastic layer couples the two panes, and the stress at large deflections. This needs a simulation or a load test.
- Which mechanism changes lanes without skidding. Entry 05 compares them, and entry 06 proposes crossed tracks (Q21).
- Whether Q10 really keeps grit away from the tracks (L8), which test 2 shows, and which way we take to reach the strip at the upper edge (entries 05 and 06).
- How long the brush may turn on a bird dropping (L7) after it has soaked (entry 04, test 4).
- Pressure peaks under road wheels, at frame lips and at gaps, and the impact when the UAV sets the robot down.
- The book page of the plate formula.

## References

- [R1] Mechanical Stability of PV Modules: Analyses of the Influence of the Glass Quality, PV-Symposium Proceedings 1, 2024. https://doi.org/10.52825/pv-symposium.v1i.1237 (full text; sections 2.2, 2.3 and 3, Table 2)
- [R2] US patent 11,201,583 B2, waterless cleaning robot for solar trackers. https://patents.google.com/patent/US11201583B2/en (full text; claims of the maker, not an independent test)
- [R3] Artificial linear brush abrasion of coatings for photovoltaic module first-surfaces, Solar Energy Materials and Solar Cells, 2020. https://doi.org/10.1016/j.solmat.2020.110757 (accepted manuscript read in full at https://www.osti.gov/biblio/1665884; Tables 1, 3 and 6, sections 4.4 and 5)
- [R4] OpenLearn, Minerals and the crystalline state, section 3.6 Hardness. https://www.open.edu/openlearn/science-maths-technology/minerals-and-the-crystalline-state/content-section-3.6 (Table 2)
- [R5] Coupling of redundancy analysis with geochemistry and mineralogy to assess the behavior of dust arsenic as a base of risk estimation in Dhaka, Bangladesh, Chemosphere 287, 132048, 2022. https://doi.org/10.1016/j.chemosphere.2021.132048 (abstract only, read through PubMed)
- [R6] DoITPoMS, University of Cambridge, Tribology: Wear, introduction. https://doitpoms.ac.uk/tlplib/tribology/wear.php
- [R7] Fraunhofer CSP, Test report V403/2018, Cleaning resistance of glass coatings, marked as a preliminary version. https://www.csp.fraunhofer.de/content/dam/imws/csp/de/documents/Diagnostik/Test%20report%20V403_2018%20-%20Cleaning%20resistance%20of%20glass%20coatings.pdf (sections 2.2 and 4)
- [R8] Archard's Law: Foundations, Extensions, and Critiques, Encyclopedia 5(3), 124, 2025. https://doi.org/10.3390/encyclopedia5030124 (for the law; the form with $K$, $H_v$ and the load is also in [R6])
- Roark's Formulas for Stress and Strain, 7th edition, chapter 11, Flat Plates (book not opened, see Step 2).
- #16 and the robot masses: `data/raw/catalogue.csv`. Panel and site values: `data/raw/mist_site_panel.csv`.
