# 04: Soiling and removal

*We work out what dirt lies on our panels, what holds it to the glass, and what it takes to remove it without wearing the glass or its coating.*

Status: checked. Date: 2026-12-24. Check script: `checks/check_04_soiling_and_removal.py`. Figures: `figures/make_entry_04_figures.py`. Quoted values with their source text: `data/processed/entry_04_quoted_values.csv`. Test procedures: [docs/test_plan.md](../docs/test_plan.md).

## Revision note, 2026-12-27

The rollers are now 600 mm long and 90 mm in diameter (Q30). The brush force of the new units is not known yet. If they still press with 4 to 6 N (estimate for the old model), that is 6.7 to 10.0 N/m, because the rollers are shorter. Test 6 measures it.

**Open: how do we find droppings (Q30, point 18)?** Either a camera on the robot, or photos from the UAV before cleaning. Step 6 below has the background. **Sun glare is the main risk for both.** *The note of 2026-12-25 below is for the old 15.27 kg model and stays as history.*

## Revision note, 2026-12-25

The prototype (Q23) has its **sprinkler bars inside the hoods**, above the rollers (Q28), and gets water by hose (Q27). So the water budget of Step 4 no longer sets a tank mass.

- **Dust exit:** the downhill side of the front hood is open so that dust can leave. Nobody has shown yet that it does (test 7).
- **Brush force is still open.** The 3D model gives about 4 to 6 N per brush (estimate), so 3.7 to 5.5 N/m on 1090 mm. That may be too light for droppings (test 6). Our order stays: soak first, do not press harder.
- **To solve:** a bar above the roller wets the roller first, and a wet roller may turn dust into mud on the next dry stretch. A bar wets the full width of the brush, not a single spot as Step 3 asks. We accept this for the prototype (Q27).
- **Dry at every tilt:** we clean dry over our whole range of 0 to 30 deg, and use water only on droppings (Q22, Q27). This answers the choice that Step 4 left open. Tests 1, 3 and 4 must still confirm it.

---

## Why we are asking this now

Entry 03 showed that every pass of the brush can wear the coating. So we want to brush as little and as gently as possible, and still get the glass clean. That depends on the dirt. On our site we see three kinds: a dust film with streaks, a heavier dust band at the lower edge, and bird droppings (site file row 56). So we ask: **what dirt is on our panels, what holds it to the glass, and what does it take to remove it without wearing the glass or coating?**

The short answer: dust is held by forces far larger than its own weight, and humid air makes them stronger. A soft brush can remove fresh dust. Droppings are a different problem. They dry into a crust that contains hard grains, and water softens them but hardly dissolves them. So they need time and a little water, not force.

## Modelling assumptions made in this entry

1. **A dust particle is a smooth, round quartz grain on smooth glass.** Real grains are rough, so real forces scatter widely. The formulas give orders of magnitude only.
2. **The gap between grain and glass is 0.4 nanometres,** the usual value in the source [R1].
3. **Humid air means a full water bridge that wets both surfaces.** This gives the largest capillary force.
4. **Clean, pure water.** Water in Dhaka may leave its own marks when it dries. We have not studied that yet.
5. **The brush is the example brush of entry 03:** contact width 43.6 mm, travel speed 0.2 m/s. Both are **assumed, to be measured**.
6. **Water on the glass has a density of 1000 kg/m³,** so 1 L weighs 1 kg.

## Terms and how we measure dirt

*Soiling* is dirt that settles on the glass. *Soiling loss* is the share of the output that it costs. *Removal efficiency* is the share of that dirt which cleaning takes away. With the short-circuit current of a module, all under the same light:

$$S_L = 1 - \frac{I_d}{I_c}$$

$$\eta_r = \frac{I_a - I_d}{I_c - I_d}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $S_L$ | soiling loss | none | NULL for our arrays (site file row 58) |
| $\eta_r$ | removal efficiency | none | to be measured, 1 means fully clean |
| $I_d$ | short-circuit current of the dirty module | A | to be measured |
| $I_a$ | the same after our cleaning | A | to be measured |
| $I_c$ | the same after careful cleaning by hand | A | to be measured |

On small glass samples we use the mass of dust in place of the current.

**How bad can it get in Dhaka?** One study left a module to collect dust from June to November 2015 in Dhaka, and reports an efficiency loss above 27% at the end [R20]. We take only this one number from it. Its dust density is printed in g/cm³, which cannot be right for a layer on glass. The recommended cleaning cycle is 4 to 6 days (site file row 57).

## Step 1: What holds dust to the glass

The *adhesion force* is the force needed to pull a particle straight off the surface. Three forces add to it.

- **Van der Waals force:** a weak attraction between all molecules that nearly touch. It is always there.
- **Capillary force:** a tiny water bridge between grain and glass pulls them together. It needs humid air.
- **Electrostatic force:** electric charges attract. They can sit on the grain, or come from the voltage of the module.

For a smooth sphere on a flat surface, the first two are [R1]

$$F_{vdw} = \frac{A_H d_p}{12 z_0^2}$$

$$F_{cap} = 2 \pi \gamma d_p$$

and we compare them with the weight of the grain:

$$F_g = \frac{\pi}{6} \rho_p g d_p^3$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $F_{vdw}$ | van der Waals force | N | calculated |
| $F_{cap}$ | capillary force of a full water bridge | N | calculated |
| $F_g$ | weight of the grain | N | calculated |
| $A_H$ | Hamaker constant, the strength of the attraction between two materials | J | 6.5 x 10⁻²⁰ for fused quartz in vacuum [R1], used for grain, air and glass |
| $z_0$ | closest distance between grain and glass | m | 4 x 10⁻¹⁰ [R1] |
| $\gamma$ | surface tension of water | N/m | 0.072 at 25 deg C [R4] |
| $\rho_p$ | density of quartz | kg/m³ | 2650 [R5] |
| $d_p$ | particle diameter | m | 2 to 100 micrometres in the table; our dust is NULL |
| $g$ | gravitational acceleration | m/s² | 9.81 |

<!-- forces start -->
| Diameter (micrometres) | Weight (nN) | Van der Waals (nN) | Capillary (nN) | Van der Waals / weight |
|---|---|---|---|---|
| 2 | 0.00011 | 68 | 905 | 620000 |
| 10 | 0.0136 | 339 | 4524 | 25000 |
| 20 | 0.109 | 677 | 9048 | 6200 |
| 50 | 1.70 | 1693 | 22619 | 990 |
| 100 | 13.6 | 3385 | 45239 | 250 |
<!-- forces end -->

![Adhesion forces against particle size](figures/entry_04_adhesion_forces_vs_particle_size.png)

**How far can we trust this?** Measurements on a silica sphere of 20 micrometres give about 1500 nN for van der Waals, and quote about 2000 nN for capillary [R3]. Our formulas give 677 and 9048 nN. So they are right within a factor of 5, which is enough for our conclusions and for nothing finer.

**Which force dominates?**

- **By size:** both forces grow with the diameter, but the weight grows with its cube. So the ratio of capillary to van der Waals is 13.4 at every size, while gravity loses badly for small grains. In the formulas the weight wins only above about 1.6 mm. Dust does not fall off a panel at 22.5 deg by itself.
- **By humidity:** a review states that the capillary force has no effect below 50% relative humidity, begins between 50 and 65%, and dominates above 65% [R2].
- **By voltage:** in dry air (about 20% relative humidity), the voltage of the module matters. The electrostatic force passes the other two above about 150 V, and reaches about 11000 nN at 350 V [R3]. The same review says that charges leak away through the water film in humid air [R2].

**The natural charge of a grain is not the reason.** We estimate it with Coulomb's law between the grain and its mirror image in the glass:

$$F_q = k_e \frac{(n_e e)^2}{d_p^2}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $F_q$ | force from the grain's own charge | N | 6.4 x 10⁻¹⁷ at 20 micrometres |
| $k_e$ | Coulomb constant | N m²/C² | 9 x 10⁹ |
| $n_e$ | mean number of elementary charges in equilibrium | none | 2.36 x square root of the diameter in micrometres [R1], so 10.6 |
| $e$ | elementary charge | C | 1.6 x 10⁻¹⁹ |

This is far below every other force. The mirror image is our simplification, and it is exact only for a metal. Dust that was charged by rubbing can carry much more. But when electrostatic force matters on a module, the likely cause is the module voltage.

### What this means in Dhaka

Modelled monthly means of relative humidity in Dhaka are 59, 50, 47, 60, 73, 85, 88, 88, 87, 82, 74 and 68% from January to December [R8]. They come from a satellite and weather model, not from a station. **Eight of the twelve months, May to December, are above 65%, where the capillary force dominates.** Nights are more humid than the mean.

*Dew* makes it worse. At night a module cools below the air temperature and water condenses on it [R6]. Each night wets the dust, and each morning dries it. This leads to *cementation*: material that dissolves in the dew is left behind as solid bridges between grains and glass. A study in Qatar found a clear effect of dew on particle adhesion, removal and soiling rate for every dust type it tested [R7, abstract only]. Dhaka road dust contains calcite and is alkaline (entry 03, [R5] there), and a review describes calcium carbonate hardening on surfaces and becoming very hard to remove [R2].

So dust that has seen several dew nights is harder to remove than fresh dust. **This supports cleaning often and gently, instead of rarely and hard.** We do not know how fast the bond grows on our roof.

## Step 2: What removes dust

**Air flow.** Particles smaller than 10 to 20 micrometres are essentially irremovable by wind, because they sit inside the thin slow layer of air at the surface [R6]. Our source also gives the drag on a grain of 20 micrometres in air at 10 m/s as about 10 nN [R1]. The van der Waals force on it is 677 nN, 68 times more. A fan can help with coarse sand, but not with the fine film.

**Brush.** Bristles touch the grain directly and push it sideways, so they do not depend on air speed. The maker of a microfibre brush claims that 9.8 Pa is enough for dust and sand (entry 03, Step 3). That is a claim, not an independent test, and it says nothing about cemented dust.

**Water.** Water helps in three ways. It dissolves part of the bridges. It removes the water bridge, because a grain that is fully under water has no water surface left to pull on it. And it weakens the van der Waals attraction: the Hamaker constant of fused quartz falls from 6.5 to 0.83 x 10⁻²⁰ J [R1], which is 7.8 times less. A review of the field states that wet cleaning is generally preferred for its higher cleaning efficiency and lower damage potential [R6].

A **little** water can do the opposite. A damp film that dries again makes water bridges and then cement. If we wet the glass, we must also carry the dirt away before it dries.

## Step 3: Bird droppings

### What they are made of

Our task named uric acid as the main component. **The sources disagree on this,** so we write down what each one found.

- Small spheres in bird urine were found to hold 65% uric acid and 5% protein [R9]. Fresh chicken waste holds 5 to 12% uric acid, and the share drops quickly within days [R13].
- A newer X-ray study of six bird species found **no uric acid** in the white part. It found ammonium urate (a salt of uric acid), struvite (a magnesium ammonium phosphate) and two unknown compounds [R10, abstract only].
- Dried droppings from modules in Cairo had a pH of 3 to 4.5, and X-ray analysis gave **40% quartz**, with the rest listed as silicates and aluminium phosphate [R11, a preprint]. The authors do not say how much of this was dust from the panel.

For us the exact name of the salt matters less than two facts. The white part dissolves poorly, and a dropping on a module can be full of quartz, which is harder than glass (entry 03).

### Why they stick, and why dry brushing is the wrong tool

A dropping lands wet, spreads and fits itself to the glass. In the Cairo study one dropping covered about 50 cm². When the sun dries it, it becomes hard and sticks strongly to the glass, which the authors call cementation [R11]. One dry crust is then held over its whole area, not grain by grain.

A dry brush has two ways to deal with this, and both are bad. It can press harder, which entry 03 forbids. Or it can stay longer. The number of passes that a stay on one spot is worth is

$$N_p = \frac{v_r t_b}{w_b}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $N_p$ | passes of wear that the spot receives | none | calculated |
| $v_r$ | travel speed that defines one normal pass | m/s | 0.2, assumed (entry 03) |
| $t_b$ | time the brush turns on the spot | s | parameter, at most $t_{lim}$ (limit L7) |
| $w_b$ | contact width of the brush | m | 0.0436, assumed (entry 03) |

<!-- dwell start -->
| Brush time on one spot (s) | Passes of wear | Share of 1520 passes (25 years, every 6 days) |
|---|---|---|
| 1 | 4.6 | 0.3% |
| 2 | 9.2 | 0.6% |
| 5 | 22.9 | 1.5% |
| 10 | 45.9 | 3.0% |
| 60 | 275.3 | 18.1% |
<!-- dwell end -->

One minute of dry scrubbing uses up as many passes as 4.5 years of cleaning every 6 days. It also grinds the quartz in the dropping against the coating. **So the time should go into soaking, which wears nothing, and not into brushing.**

### What water does

*Solubility* is the most of a substance that a given amount of water can dissolve. The water needed to dissolve the uric acid in a dropping is

$$V_u = \frac{m_u}{c_s}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $V_u$ | water needed to dissolve it | L | 16 for 1 g |
| $m_u$ | mass of uric acid | g | 1, an example |
| $c_s$ | solubility of uric acid in distilled water | g/L | 0.0623 [R12, abstract only, temperature not given there] |

**One gram would need about 16 L of water, more than we would use on the whole block in a light wash.** So we cannot dissolve a dropping. Water works in another way: it soaks in, softens the protein and the other soluble parts, and breaks the grip on the glass. Then a soft brush can lift it off in pieces. This softening is our reasoning, and test 4 must show it. For ammonium urate, the salt found in the newer study, we have no checked solubility value.

**How long must it soak?** We found no controlled study. Advice on the web ranges over minutes, without data. We leave it as NULL.

**Does rain do the job?** A field study in Split, Croatia, measured for one year in a city where droppings dominate the soiling. On average, rain gave back only 20 to 30% of the lost output [R14, abstract only]. A press report on the study adds that the average soiling ratio was 0.941, so about 6% was lost, and that only cleaning by hand restored the module fully [R15]. This fits our picture. Rain gives water, but it comes at random and nothing wipes the glass.

### The removal sequence that we propose

Every value is NULL until test 4. The last column gives where our test starts, not what the robot will use.

<!-- sequence start -->
| Step | What the robot does | Parameter | Value | Where the test starts |
|---|---|---|---|---|
| 1. Find | It marks the dropping and keeps the brush lifted over it. | smallest dropping it must find | NULL | to be decided |
| 2. Wet | It sprays the spot, not the whole module. | water $V_s$ per area of dropping | NULL | 0.5 ml/cm² |
| 3. Soak | It cleans other lanes meanwhile. It wets the spot again if it dries. | soak time $t_s$ | NULL | 1, 5 and 15 min |
| 4. Brush briefly | It brushes down the slope at normal force, never harder. | brush time $t_b$, at most $t_{lim}$ (L7) | NULL | steps of 1 s, stop at 10 s |
| 5. Rinse | It flushes the loose pieces down the slope, away from the tracks (Q10). | water $V_r$ per dropping | NULL | measured in the test |
| 6. Check | It looks again. If something is left, it repeats steps 2 to 5. | number of tries $N_r$ | NULL | 2, our choice |
| 7. Give up safely | It reports the spot for cleaning by hand. It does not press harder. | none | | |
<!-- sequence end -->

Step 3 is the key to a short mission. If the robot waited beside each dropping, ten droppings with 5 minutes each would cost 50 minutes. If it wets them all first and comes back, it pays the soak time about once. Entry 05 (Step 1) adds the drive back to the lane plan. The brush stays lifted during the soak (Q12).

Spot wetting is also cheap. A dropping of 50 cm² at 0.5 ml/cm² needs 25 ml, so ten of them need 0.25 L.

## Step 4: Dry or wet?

We do not decide here. The table says what we know, and which result would settle each line.

<!-- drywet start -->
| Question | Dry | Wet | What would decide it |
|---|---|---|---|
| Removal of dust | Works on loose dust, by the claim of a brush maker. Cemented dust is the doubt. | Weakens all three holding forces. Generally preferred for efficiency [R6]. | Test 4, part C: if one dry pass removes as much 7-day dust as one wet pass, dry is enough for dust. |
| Removal of droppings | Wrong tool: needs force or long scrubbing on quartz. | Softens the crust. Soak time unknown. | Test 4, part B: if the control without water fails and a soak passes, droppings need water. |
| Wear of the coating | Fastest damage in the brush study was with dry dust (entry 03). | Slowest damage was with a wet brush without dust (entry 03). | Test 3: compare the passes survived, dry and wet, at the same force. |
| Grip of the tracks | Higher: 0.85 for the hexagon tread (#16). | Lower: 0.76 for the same tread, and 0.5275 in #15. Our target is 0.621. | Test 1: if the lowest wet value is below 0.621, wet cleaning needs another rubber or downforce. |
| Water to carry | None. | 5.2 kg for the block at 0.5 L/m², and 20.7 kg at 2 L/m² (Step 5). | Test 4: the water that passes, compared with the tank our robot can carry. |
| Safety near live panels | No water near connectors. Dry rubbing may charge the glass, which we have not checked. | A damaged module or connector can give a shock when wet. Cold water on hot glass can crack it [R6]. | Inspection of glass, cables and connectors, advice from an electrician, and the glass temperature at the time of cleaning (site file row 30). |
<!-- drywet end -->

A third way lies between them: **brush dry for loose dust, and wet only the droppings.** It needs very little water and keeps most of the glass dry for the tracks. It works only if test 4 shows that dry brushing removes our dust, and if test 3 shows that dry dust does not wear the coating too fast. That second condition is the hard one. *Added 2026-12-25:* on steep panels grip speaks for this way too. Decision Q22 (proposed) makes it the rule above the tilt where wet friction runs out ([entry 02, Step 3](entry_02_static_stability_on_inclined_surface.md#how-far-does-a-dry-surface-take-us)).

## Step 5: The water budget

*Specific water consumption* is the water used per square metre of glass in one cleaning. The water for the block, and its mass in the tank, are

$$m_w = \frac{\rho_w q_w A_b}{n_f}$$

| Symbol | Meaning | Unit | Value or source |
|---|---|---|---|
| $m_w$ | mass of water in a full tank | kg | calculated |
| $\rho_w$ | density of water | kg/L | 1 |
| $q_w$ | specific water consumption | L/m² | parameter, see below |
| $A_b$ | area of the four modules in the 2 x 2 block, frames included | m² | 10.33 (site file row 63). The glass alone is slightly smaller (row 19 is NULL), so the water is slightly overestimated |
| $n_f$ | number of tank fills per cleaning | none | 1 for Phase 1 (one run on one fill, from our project brief) |

<!-- water start -->
| Published value | Water (L/m²) | For the block (kg) | As a share of a 6.2 kg robot | 12.7 kg | 20 kg |
|---|---|---|---|---|---|
| Low-water brush robot, claim of a seller [R18] | 0.50 | 5.2 | 83% | 41% | 26% |
| Large plants, tractor, lowest [R16] | 0.57 | 5.9 | 95% | 46% | 29% |
| UAV that only sprays, calculation sheet [R19] | 0.58 | 6.0 | 96% | 47% | 30% |
| Large plants, tractor, highest [R16] | 1.37 | 14.2 | 228% | 111% | 71% |
| Large plants, semi-automated [R17] | 2.00 | 20.7 | 333% | 163% | 103% |
<!-- water end -->

[R16] gives 2.50 to 6.00 m³ per MWp. We turned this into L/m² with our own module (590 W on 2.583 m², so 228 W/m²). Their modules differ, so these two rows are approximate. None of these values was measured for a small robot, and none tells us how clean the glass was.

![Water mass against water consumption](figures/entry_04_water_mass_vs_consumption.png)

What we learn:

- **A full wash needs a tank as heavy as the robot.** At 2 L/m² the water for our small block weighs 20.7 kg. Even the lowest value weighs 5.2 kg.
- This mass does not change the friction that we need (entry 02), but it raises the track pressure, and measured wet friction falls with pressure (#16). So the track area must be sized for the robot with a full tank (Q15). It also loads the UAV in Phase 2.
- **If the tank holds 1 L, we may use only 0.097 L/m².** That is about a fifth of the lowest published value here. We have no source that shows clean glass at this level.
- Wetting only the droppings changes the picture: 0.25 L for ten of them, about 20 times less than the lightest wash.

## Step 6: How could the robot find a dropping?

We only describe the options here. We do not choose.

1. **Camera with brightness and colour contrast.** Droppings are mostly white and the cells are dark blue. A simple threshold in the picture could find them, with little computing power. Known traps are the white busbars, the silver frame, sun glare and thick dust. The cell pattern (site file row 11) is known, so it could be subtracted.
2. **Learning-based detection.** A network is trained on labelled pictures. Paper #31 finds bird droppings from a UAV with an average precision of 93.91%, and places them with a mean error of 0.149 m [#31, abstract only]. A dropping of 50 cm² is about 7 cm wide, so this error is about twice its size. That is good enough to send a robot to the right module, but not to aim a brush. The robot would still need its own sensor. #19 in our catalogue also uses such a network on a cleaning robot. Both need training pictures, and we have none from our roof yet.
3. **Look twice.** The same camera compares the spot before and after cleaning. This gives us step 6 of the sequence, whichever method we take.

Our photos from test 4 can become the first training and test pictures.

## Step 7: Our lab test

**Test 4** is in [docs/test_plan.md](../docs/test_plan.md). It has three parts:

- **Part A** collects roof dust and estimates its *particle size distribution*, which is the share of the dust in each size range. The same dust is used in tests 3 and 4.
- **Part B** ages real droppings on glass outdoors for 1, 3 and 7 days, and measures soak time, water, brush time and anything left on the glass: 36 droppings.
- **Part C** compares one dry pass and one wet pass, on fresh dust and on dust after 7 days outdoors. We added this part, because without it nothing would settle the first line of the dry and wet table.

## What this entry commits us to, and what is still open

**Commits us to:**

- Treating dust and droppings as two different problems.
- Never pressing harder on a stubborn spot. We soak it, brush it briefly, and report it if that fails.
- Counting brush time on one spot as passes of wear, inside limit L7.
- Cleaning often and gently, before dew cements the dust.
- Carrying the dirt away before a wetted area dries.
- Leaving dry or wet cleaning open until tests 1, 3 and 4 are done.

**Still open:**

- Particle sizes, amount and quartz content of the dust on our roof.
- Soak time, water and brush time for droppings of different ages, and whether plain water is enough.
- Whether droppings etch the coating. A pH of 3 to 4.5 is acidic, and our coating is unknown (site file row 15).
- What droppings in Dhaka are made of. The sources disagree, and none is from here.
- Whether a small robot can clean well with about 0.1 L/m². We found no checked source.
- How fast dust cements on our roof, and measured humidity and dew there.
- Which water we use, and what it leaves behind when it dries.
- How the robot finds a dropping.
- Soiling loss on our arrays now (site file row 58). The MIST study with an I-V scanner (#30) offers a method for this reading. We keep it for that measurement and take no value from it here.

## References

How much we read is stated for each source. "Passage" means that we had the full text and read the parts that we use.

- [R1] Clarkson University, course notes ME 437, London-van der Waals Force. https://webspace.clarkson.edu/projects/crcd/public_html/me437/downloads/5_vanderWaals.pdf (full text; formulas, Tables 2 and 6). In Table 2 the printed values for surface tension are about 1000 times larger than its own formula gives, so we use the formula. The mean charge of a grain is from the slides Electrostatics of the same course: https://webspace.clarkson.edu/projects/crcd/public_html/me437/downloads/slides/11_Electrostatics.pdf
- [R2] Progress in Studies of Surface Nanotextures and Coatings with Nanomaterials on Glass for Anti-Dust Functionality, Nanomaterials, 2022. https://doi.org/10.3390/nano12203677 (passage)
- [R3] Long-Lasting Strong Electrostatic Attraction and Adhesion Forces of Dust Particles on Photovoltaic Modules, National Renewable Energy Laboratory. https://www.osti.gov/servlets/purl/1572273 (passage)
- [R4] HyperPhysics, Surface Tension of Water. http://hyperphysics.phy-astr.gsu.edu/hbase/surten.html (passage)
- [R5] Handbook of Mineralogy, Quartz. https://www.handbookofmineralogy.org/pdfs/quartz.pdf (passage)
- [R6] Techno-Economic Assessment of Soiling Losses and Mitigation Strategies for Solar Power Generation, Joule 3, 2019. https://doi.org/10.1016/j.joule.2019.08.019 (passage)
- [R7] Dew as a Detrimental Influencing Factor for Soiling of PV Modules, IEEE Journal of Photovoltaics, 2018. https://doi.org/10.1109/JPHOTOV.2018.2882649 (abstract only)
- [R8] Climate-Zone, Dhaka. https://www.climate-zone.com/climate/bd/dhaka (passage; humidity modelled from NASA POWER)
- [R9] Protein Location and Elemental Composition of Urine Spheres in Different Avian Species, Journal of Experimental Zoology 301A, 579 to 587, 2004. https://health-sciences.wcupa.edu/sciences-mathematics/biology/gCasotti/documents/papers/JEZ04.pdf (passage; the 65% is quoted there from earlier work)
- [R10] A re-evaluation of the chemical composition of avian urinary excreta, Journal of Ornithology 161, 17 to 24, 2020. https://doi.org/10.1007/s10336-019-01692-5 (abstract only, read at https://doi.org/10.5061/dryad.d39b44r)
- [R11] Performance evaluation of solar photovoltaic panels under bird droppings accumulation using thermography, 2024. https://doi.org/10.1557/s43581-024-00081-7 (passage, read in the preprint https://www.researchsquare.com/article/rs-3179348/latest.pdf)
- [R12] Determination of Solubility of Uric Acid and Purine in Water and Phosphate Buffer, 2014 (abstract only, read through the OpenAlex index; no DOI)
- [R13] US patent 4,045,582, uric acid from poultry waste. https://patents.google.com/patent/US4045582A/en (passage)
- [R14] Mind the birds: Assessing the uncertainty in modelling of urban photovoltaic soiling, Solar Energy 321, 115344. https://doi.org/10.1016/j.solener.2026.115344 (abstract only; this is [R15] of entry 00)
- [R15] pv magazine, report on [R14], 24 November 2026. https://www.pv-magazine.com/2026/11/24/rainfall-alone-cannot-eliminate-bird-dropping-soiling-on-solar-panels-study-finds/ (press report)
- [R16] Soiling Modelling in Large Grid-Connected PV Plants for Cleaning Optimization, Energies 16(2), 904, 2023. https://doi.org/10.3390/en16020904 (passage)
- [R17] Enhancement of Optical Efficiency of CSP Mirrors for Reducing O&M Cost via Near-Continuous Operation of Self-Cleaning Electrodynamic Screens, final report, 2020. https://www.osti.gov/servlets/purl/1644255 (passage)
- [R18] MTN Shop EU, hyCLEANER solarROBOT Pro. https://shopmtn.eu/blogs/news/hylceaner-solarrobot-pro (full page; claim of a seller)
- [R19] Calculation Instructions for Cleaning Operation of Single DJI T50 on 1MW Photovoltaic Power Station. https://f.foxtech.com/manual/S2-for-T50-Operating-Efficiency.pdf (full text; a calculation, not a test)
- [R20] Investigation of performance degradation by airborne dust particles accumulated on photovoltaic modules in Bangladesh, preprint. https://www.researchsquare.com/article/rs-3850574/latest.pdf (passage; the journal version is https://doi.org/10.1016/j.solener.2026.114331)
- #15, #16, #19, #31 and the robot masses: `data/raw/catalogue.csv`. Panel and site values: `data/raw/mist_site_panel.csv`. For #31 we read the abstract: https://doi.org/10.1109/TSMC.2024.3506533
