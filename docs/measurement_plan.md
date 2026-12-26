# Measurement plan: next roof and lab visit

For the team to print (landscape, A4). It covers every value in `data/raw/mist_site_panel.csv` that is NULL or not confirmed. "Row" is the row number in that file. The reasoning is in `notebook/entry_01_site_and_panel_parameters.md`, and the tables here must match it. The lab tests (No. 26 and 27) are described step by step in [test_plan.md](test_plan.md).

For a short visit, print the [roof visit sheet](roof_visit_sheet.md). It has the most urgent readings in a short form.

## Before we start

- **Permission:** we get permission for the roof and tell the person responsible for the PV system.
- **Pack:** digital inclinometer or phone app, calipers, tape, IR thermometer, feeler gauge (thin metal strips of known thickness), straightedge, camera, plastic pads, soft cloth, tape for labels, this sheet and a pen.
- **Zero the inclinometer:** read it, turn it by 180 deg on the same spot and read again. The average of the two sizes removes the zero error of the tool.
- **Sketch the roof:** number the tables from T1, and the modules from the lower left. We use these numbers in every reading.

## Stay safe, and keep the panels safe

- We work in pairs, stay away from the roof edge, and do not go up in rain, strong wind or lightning.
- We never stand, kneel or lean on a module.
- The panels are live whenever there is light. We do not open a connector. Only a qualified electrician does the electrical test (row 58).
- Metal tools rest on the frame, not on the glass. Where one must touch the glass, we put a plastic pad under it.
- At midday the glass and frame can be hot, so we do not touch them with bare hands.

## What to measure

*Order changed 2026-12-25:* frame lip height, both gaps and the distance from the water tap now come first. They decide whether the prototype (Q23) can cross the frames and how long its hose must be (Q27).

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

## How we enter the results

1. We write down every single reading, not only the average.
2. Back at the desk, we update the row in `data/raw/mist_site_panel.csv`: the mean goes in "Value", the status becomes "Site inspection" (roof) or "Lab test" (lab), and the source becomes "our measurement" with the date, the instrument, the number of readings and the smallest and largest value. We do not write people's names.
3. If we could not measure something, it stays NULL and we note why.
4. We run `python notebook/checks/run_all.py`. Some checks will fail after a value changes. That is intended: they show which entries to update.

## Record sheet

Date: ____________   Site: ____________   Weather: ____________   Start and end time: ____________

| Item No. | Table and module | Spot | Reading | Unit | Instrument | Photo No. |
|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |
