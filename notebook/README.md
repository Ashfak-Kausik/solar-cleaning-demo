# Theory notebook

This is where we work out our solar panel cleaning robot on paper before we build it. Each entry asks one question, reasons through it, and ends with what we now commit to. The notebook is the single source of truth for our design reasoning: if a slide, a model or a drawing disagrees with it, we fix one of them on purpose and record why in `decisions.md`.

Measured facts about our site and panels are kept in `data/raw/mist_site_panel.csv`, and our reference examples in `data/raw/catalogue.csv`. These two files are the master copies, and we edit them here. The [glossary](../docs/glossary.md) explains the columns, the status labels and the technical words. Entries use those values and do not keep their own.

## Index

| No. | Title | File | Status |
|---|---|---|---|
| 00 | Reference designs, narrowing down | [entry_00_reference_designs.md](entry_00_reference_designs.md) | checked |
| 01 | Site and panel parameters | [entry_01_site_and_panel_parameters.md](entry_01_site_and_panel_parameters.md) | checked |
| 02 | Static stability on the inclined surface | [entry_02_static_stability_on_inclined_surface.md](entry_02_static_stability_on_inclined_surface.md) | checked |
| 03 | Contact mechanics and abrasion | [entry_03_contact_mechanics_and_abrasion.md](entry_03_contact_mechanics_and_abrasion.md) | checked |
| 04 | Soiling and removal | [entry_04_soiling_and_removal.md](entry_04_soiling_and_removal.md) | checked |
| 05 | Coverage and kinematics | [entry_05_coverage_and_kinematics.md](entry_05_coverage_and_kinematics.md) | checked |
| 06 | Candidate concepts | [entry_06_candidate_concepts.md](entry_06_candidate_concepts.md) | checked |
| 07 | Gap and step crossing | [entry_07_gap_and_step_crossing.md](entry_07_gap_and_step_crossing.md) | checked |

Planned entries, not started yet:

| No. | Title |
|---|---|
| 08 | Traction and drive sizing (tracks sized for the crossing of entry 07, and downforce, for 0 to 30 deg; the controller reads the tilt with an IMU, Q19 and Q20) |
| 09 | Energy and water budget (including the power for downforce, Q20 and Q22) |
| 10 | Edge sensing and fall prevention (speed, braking and downforce follow the measured tilt, Q16, Q18 and Q20; telling a gap from an edge, entry 07; the heading of concept B within 0.7 deg, Q21) |

What the status means:

- **draft**: we are still writing it, and its numbers may be wrong.
- **checked**: its check script passes. This covers the arithmetic and the claims that a script can test.
- **audited**: a team member who did not write it has also gone through the reasoning and the sources.

## Rules for every entry

1. We write in team voice ("we"), and reasoning comes first: why we ask the question, then the answer.
2. We use only established technical and engineering terms and never invent our own. We define each term in plain English the first time it appears.
3. We state the modelling assumptions at the top.
4. After every equation we give a table of symbols: symbol, meaning, unit, value or source.
5. We use SI units (mm for drawings and deg for angles are fine). We do not use em dashes or en dashes.
6. Every number has a source (datasheet, paper with DOI, our measurement) or is marked "assumed, to be measured". We never invent a value. An unknown value stays NULL.
7. Every entry ends with "What this entry commits us to, and what is still open".
8. Every entry has a matching `checks/check_NN_*.py` that verifies its arithmetic and claims, and a planted error in `checks/mutation_test.py` that this check must catch.
9. One symbol has one meaning in the whole notebook. If a letter is taken, we add an index, for example $\delta_m$ for the height mismatch and $\delta_b$ for the brush interference.

File names follow `entry_NN_snake_case_title.md`.

## Running the checks

From the root of the repository, after `pip install -r requirements.txt` (the checks need `sympy`, and the figures need `matplotlib`):

```
python notebook/checks/run_all.py
```

It prints PASS or FAIL for every claim, and ends with an error code if anything fails. At the end it runs `mutation_test.py`, which copies the repository to a temporary folder, plants one known error per entry, and confirms that the matching check fails. This shows that the checks can really find errors.

## Files

| File | What it holds |
|---|---|
| `entry_NN_*.md` | the entries |
| `decisions.md` | dated decisions, with the alternatives we rejected and why |
| `figures/` | figures of the entries, and the scripts that draw them |
| `checks/` | one check script per entry, `mutation_test.py` with the planted errors, and `run_all.py` |
