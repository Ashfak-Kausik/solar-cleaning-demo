# CAD

SOLIDWORKS models go here, one folder per unit (`crawler/`, `end_effector/`, `pedestal/`, `test_table/`, `dock/`). Rules:

1. Model every bought part from its datasheet drawing first (xArm 6, G2, F/T sensor, D435i, D405, LONGi LR5-72HPH-550M, Pololu 25D motor), then design the custom parts around them.
2. Export each assembly as STEP for review and as URDF (SOLIDWORKS to URDF exporter) for `sim/`.
3. Keep masses in the model equal to the measured masses; update `hardware/bom.csv` when they change.

Status: empty. First models: reference panel and test table, then the crawler.
