# Glossary

We explain here the words, columns and status labels in `data/raw/mist_site_panel.csv`, the master copy of our site and panel facts. We also use these words in the [theory notebook](../notebook/README.md), where each entry defines any further terms it needs.

## The file in one line

| Term | What it means | Example |
|---|---|---|
| What the site file is | The one place where we keep every fact about the MIST panels and roofs that our cleaning robot depends on. Each row is one fact. We take all numbers for theory, parts selection, simulation and CAD from this file, so all of us work from the same values. | Row 8: panel width = 1134 mm |

## Columns

| Term | What it means | Example |
|---|---|---|
| # | Row number. Lets us point to a fact quickly in chat or meetings. It stays with its fact for good, so the numbers in the file do not run in order. | "Let's check row 18" |
| Purpose | What we use the fact for. The file is sorted by it, in five sections, A to E. See "Purpose" below. | A Robot design |
| Group | Which part of our problem the fact belongs to (panel, mechanical, site, and so on). See "Groups" below. | Mechanical |
| Parameter | The name of the quantity or fact. | Frame lip height above glass |
| Value | The number or description. NULL means we need the value but have not found or measured it yet. | 2278 / NULL |
| Unit | What the number is measured in: mm (millimetre), kg (kilogram), Pa (pascal, pressure), W (watt), V (volt), A (ampere), deg (degree of angle), deg C (degree Celsius), % (percent). | mm |
| Why we need this? | Why our robot design depends on this exact value, in plain words. | "The robot must cross this gap between panels in a row." |
| Status | How far we can trust the value: who or what gave it to us. See "Status" below. | Datasheet |
| Source | Exactly where we got the value, so any of us can go back and check it. | 580 to 600 W datasheet |
| Why it matters / notes | How this value affects our robot design, or what we still have to do about it. | "Step our tracks must cross at every module edge" |

## Purpose (the five sections of the file)

Every row belongs to one section, the one where we need it most. The section tells us who should care about the row, not how far to trust it (that is "Status").

| Term | What it means | Example |
|---|---|---|
| A Robot design | Facts that shape the robot itself: panel size, tilt, gaps, frame, glass, loads, friction and temperatures. | Row 42: tilt |
| B Checking the result | Facts that we need to show that cleaning worked and did no harm: power, voltage, current, temperature corrections, soiling loss and the scratch test. | Row 32 and the other electrical rows |
| C Deployment and operations | Facts about using the robot on the roof: table heights and length, aisles, the second site and how often we clean. | Row 57: cleaning cycle |
| D Lab test rig | Facts that we need to build our test rig from a spare module: its weight, its mounting holes and how many spares we have. | Row 20: mounting holes |
| E Panel identity and reference | Which panel it is, and facts that we keep for reference. | Row 2: model |

## Groups

| Term | What it means | Example |
|---|---|---|
| Panel identity | Which panel we are working on: maker, model, series, rated power, cell type, how many are installed. | Astronergy, CHSM72N(DG)/F-BH, ASTRO N5, 590 W |
| Mechanical | Physical facts of the panel: size, weight, glass, frame, how much load it can take, cables. These shape our robot's body size, tracks, brush and weight limit. | Glass 2.0 mm front + 2.0 mm back |
| Thermal | Temperatures the panel works at. These tell us which materials and electronics will survive on the glass, and what time of day we should clean. | Operating temperature -40 to +85 deg C |
| Electrical (STC) | The panel's power values under standard test conditions (see "Words we use" below). We need these to prove our cleaning worked, by measuring output before and after cleaning. | Isc = 14.45 A |
| Site A / Site B | Facts about the two MIST roofs we are working on. Site A: brick-tile roof, tables at 22.5 deg. Site B: raised steel truss on concrete plinths. | Site A tilt 22.5 deg |
| Soiling | What the dirt on our panels looks like and how often panels in Dhaka need cleaning. | Cleaning cycle 4 to 6 days |
| Derived geometry | Sizes we calculated from other rows (not measured). Example: table height from panel length and tilt. | Vertical rise of a table = 1743.5 mm + gap |
| Derived physics | Physics numbers we calculated from other rows, mainly about whether our robot slides. | Minimum friction 0.414 at 22.5 deg |
| Lab | Things we must test on the spare panels in the lab. | Friction of track rubbers on this glass |

## Status (how far we trust a value)

| Term | What it means | Example |
|---|---|---|
| Label (photo) | We read it directly from the sticker on the real MIST panel. Highest trust. | Model CHSM72N(DG)/F-BH |
| Site inspection | We measured or saw it on the roof. High trust if we measured with a tool; 'approx' means we estimated by eye. | Row gap about 50.8 mm (approx) |
| Lab test | We measured it in the lab on a spare panel. High trust, for the conditions we tested. | None yet |
| Stated by the site technician (to be measured) | Someone who knows the site told us, but we have not measured it. We confirm it with a tool. | Tilt 22.5 deg |
| Datasheet | From the manufacturer's PDF. Reliable, but we have not measured it on our actual panel. | Length 2278 mm |
| Derived | We calculated it from other rows. Only as correct as the rows it uses. | Design load 3600 Pa = 5400 / 1.5 |
| Literature | From a published study or thesis we found. | MIST soiling thesis |
| Datasheet (conflict) | Two datasheet versions give different values. We settle it by checking the sticker on the back of a module. | Weight 32.1 or 31.1 kg |
| Photo (to confirm) | We saw it in photos but are not certain. We confirm it on the roof. | No clamps on the glass side |
| NULL: to measure / to count / not on datasheet | Missing. We need it for the design but have not found it anywhere yet, so one of us has to measure, count or test it. These rows are our to-do list. | Frame lip height above glass |

## Words we use

| Term | What it means | Example |
|---|---|---|
| Wp (watt-peak) | The panel's rated power under standard test conditions. 590 Wp means 590 W at STC; on our real roof it gives less. | 590 Wp |
| STC (standard test conditions) | The lab conditions every panel is rated at: sunlight 1000 W per m2, cell temperature 25 deg C. Lets us compare panels fairly. | Electrical (STC) rows |
| Pmax | Maximum power the panel can give at STC. | 590 W |
| Vmp and Imp | Voltage and current at the maximum power point (the operating point where power is highest). | 43.45 V, 13.58 A |
| Voc (open-circuit voltage) | Voltage when nothing is connected (no current flows). The highest voltage the panel makes. | 51.70 V |
| Isc (short-circuit current) | Current when the output is shorted. It rises almost in direct proportion to the sunlight reaching the cells, so it is our simplest way to see how much our cleaning helped. | 14.45 A |
| Efficiency | Share of incoming sunlight the panel turns into electricity. | 22.80% |
| Temperature coefficient | How much a value changes per deg C of panel temperature. We use it to correct before/after measurements taken at different temperatures, so we do not mistake a hotter panel for a dirtier one. | Pmax -0.29% per deg C |
| NMOT (nominal module operating temperature) | Typical cell temperature in normal outdoor use (moderate sun, light wind). | 41 +/- 2 deg C |
| Bifacial / dual glass (DG) | Bifacial: the panel also makes power from light hitting its back. Dual glass: glass on both front and back instead of a plastic backsheet. Our robot cleans only the front. | Glass 2.0 + 2.0 mm |
| Bifaciality factor | How strong the back side is compared with the front (as a percent). Not given on our datasheet. | NULL |
| n-type monocrystalline / half-cut cells | The cell technology. Half-cut: each cell is cut in two, which is why we see a line running across the middle of the panel. | 144 cells (6 x 24) |
| Pa (pascal) and mechanical load | Pa is pressure (force per area: 1 Pa = 1 newton per m2). Front load = how hard the glass can be pushed evenly (wind, snow); back load = pull from behind. | 5400 Pa front, 2400 Pa back |
| Test load vs design load | Test load is what the panel survived in the lab. Design load is the safe working value = test load / 1.5. Our robot's highest track pressure must stay at or below the design load. That is a yardstick, not proof of safety. We must also avoid sharp point loads, which are more dangerous than even pressure. | Design load 3600 Pa |
| AR coating | Anti-reflective coating on the glass that lets more light in. It is softer than glass, so it is the first thing a bad brush would scratch. | NULL (type unknown) |
| Frame lip / frame face | Lip: how far the aluminium frame stands above the glass surface. Face: the visible width of the frame on the front. Our tracks and brushes must cross or reach these at every module edge. | NULL (to measure) |
| Junction box, connector (HCB40, MC4) | The box on the back where the cables leave the panel, and the plug type. We need these when we connect a meter to measure power. | IP68, 3 diodes |
| IP68 | Protection rating: dust-tight (6) and waterproof under continuous immersion (8). | Junction box |
| Tilt | Angle between the panel and the flat roof. | 22.5 deg |
| Portrait / landscape | Portrait: long side of the module runs up the slope. Landscape: long side runs along the row. | 2 modules high, portrait |
| Row gap / upper-lower gap | Row gap: space between modules side by side in a row. Upper-lower gap: space between the lower and upper module of the same table. | ~50.8 mm (2 in) / NULL |
| Slope length, vertical rise, horizontal run | Slope length: distance along the glass from bottom edge to top edge. Rise: height gained. Run: ground distance covered. | 4556 mm, 1743.5 mm, 4209 mm (+ gap) |
| Module pitch | Distance from one module to the same point on the next module in the row (module width + gap). | ~1184.8 mm |
| Friction coefficient (mu) | How strongly two surfaces resist sliding (higher = grippier). Our robot stays still on a slope only if mu is at least tan(tilt). Robot weight cancels out as long as no brush force or downforce acts, so making our robot heavier does not make it grip better (see entry 02). | We need at least 0.414 at 22.5 deg |
| Safety factor | Extra margin on a minimum value to cover uncertainty. Here we use 1.5 x the minimum friction. | 0.621 |
| Gravity component along slope | The part of our robot's weight that pulls it down the panel: weight x sin(tilt). | 0.383 x robot weight at 22.5 deg |
| Brush hood | A cover over the roller brush. It keeps dust and spray from flying around. On our prototype the sprinkler bar sits inside it, and its downhill side is open at the front brush so that dust can leave. | Edge about 30 mm above the glass (Q28) |
| Skirt / strip brush | A flexible strip or a row of bristles along the edge of a hood. It closes the gap to the glass and does not turn. If it touches the glass, it slides over grit. | Soft skirt on the car side of the front hood |
| Crossed tracks | A second set of tracks at right angles to the main ones. It lowers, lifts the robot off its main tracks and carries it sideways to the next lane. | 2 x 102 x 190 mm in the 3D model (Q24, Q30) |
| Solenoid valve | A water valve that an electric coil opens. "Normally closed" means that it shuts by itself when the power fails. | One valve for each sprinkler bar (Q27, proposed) |
| Strain relief | A clamp that holds a cable or hose near its connector, so that a pull goes into the frame and not into the connector. | Needed where the hose and the cables enter the robot |
| Soiling / soiling loss | Soiling: dust and dirt on the glass. Soiling loss: the percent of power lost because of it. | NULL (to measure) |
| Slide test / scratch test | Slide test: we tilt a panel with track samples on it and note the angle where each slips (gives mu). Scratch test: we run brush samples with our own roof dust on glass and check for marks. | Rows 68 and 69 |

## How we use and update the file

| Step | What it means | Example |
|---|---|---|
| When we are confused | We find the row number in the site file, then look up its Group, Status and any unknown word here. | none |
| When we measure a NULL | We write the value, change Status to 'Site inspection' (roof) or 'Lab test' (lab), and put "our measurement", the date and the instrument in Source. We do not write names. | Row 18: '2.5', 'Site inspection', 'our measurement, 28 Dec 2026' |
| When we confirm an unconfirmed value | We replace the value with the confirmed one and change Status to 'Label (photo)' or 'Site inspection'. | Row 10: weight from back sticker |
| Our golden rule | Every number we use in theory, parts selection, simulation or CAD comes from this file. If we need a number that is not here, we add a new row first. | none |
