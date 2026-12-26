"""Plant one known error per entry in a copy of the repository, and confirm that its check fails.

A check that always says PASS is worthless. So we copy the repository to a temporary folder,
plant one error at a time, run the matching check script there, and look for two things:
the script must fail, and the claim that fails must be the one that guards the planted value.
Your own files are never changed.

Where the errors come from: those for entries 01, 02, 04 and 05 repeat errors that we first
planted by hand. For entry 03 we did not record which errors we had planted, and for entry 00
we had planted none, so these two are new. Those for entries 06 and 07 were written with
the entry. The second group guards the numbers of the design review of 2026-12-25,
and the third those of the smaller prototype of 2026-12-27 (Q30).

Usage, from anywhere: python notebook/checks/mutation_test.py
"""
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEEDED = ("notebook", "docs", "data", "README.md")  # what the checks read
SITE = "data/raw/mist_site_panel.csv"

E02 = "notebook/entry_02_static_stability_on_inclined_surface.md"
E03 = "notebook/entry_03_contact_mechanics_and_abrasion.md"
E05 = "notebook/entry_05_coverage_and_kinematics.md"
DEC = "notebook/decisions.md"
E07 = "notebook/entry_07_gap_and_step_crossing.md"

# entry, what we plant, file, correct text, planted text, words in the claim that must fail
MUTATIONS = [
    ("00", "a reference score is raised by one point", "data/processed/reference_scores.csv", None, None, "total"),
    ("01", "the module width is changed from 1134 to 1143 mm", SITE, ",1134,mm,", ",1143,mm,", "width"),
    ("02", "a wet friction value from paper #16 is changed from 0.58 to 0.68", "notebook/entry_02_static_stability_on_inclined_surface.md",
     "| 0.44 | 4316 | 0.58 |", "| 0.44 | 4316 | 0.68 |", "pressure table"),
    ("03", "a track area is changed from 518 to 581 cm2", "notebook/entry_03_contact_mechanics_and_abrasion.md",
     "| 12.7 | 115.1 | 518 |", "| 12.7 | 115.1 | 581 |", "track table"),
    ("04", "the water for one published value is changed from 5.2 to 6.2 kg", "notebook/entry_04_soiling_and_removal.md",
     "| 0.50 | 5.2 |", "| 0.50 | 6.2 |", "water"),
    ("05", "a plan with 97.3% coverage is called full coverage", "notebook/entry_05_coverage_and_kinematics.md",
     "| 97.3% | **no**: a corner", "| 97.3% | **yes**: a corner", "full coverage"),
    ("06", "a turntable plate that is too wide is said to fit", "notebook/entry_06_candidate_concepts.md",
     "round plate, 347 across | **no** |", "round plate, 347 across | yes |", "fit table"),
    ("07", "the peak pressure under the main tracks at a gap is changed from 6320 to 3620 Pa", "notebook/entry_07_gap_and_step_crossing.md",
     "| 22.5 | 6320 |", "| 22.5 | 3620 |", "pressure table"),
    # Design review of 2026-12-25, one per new claim
    ("02", "the friction to hold at 25 deg is changed from 0.466 to 0.446", E02, "($n$ = 1) | 0.466 |", "($n$ = 1) | 0.446 |", "rated 25 deg"),
    ("02", "the braking left at 25 deg is changed from 0.36 to 0.63", E02, "about 0.36 m/s² is left", "about 0.63 m/s² is left", "leaves 0.36"),
    ("02", "the pull of the hose is changed from 9.4 to 4.9 N", E02, "9.4 N down the slope", "4.9 N down the slope", "hose estimate"),
    ("03", "the track area at 25 deg is changed from 630 to 530 cm2", E03, "| 6304 | 630 |", "| 6304 | 530 |", "prototype track table"),
    ("03", "the pressure under the lower crossed track is changed from 4910 to 3510 Pa", E03, "carries 4910 Pa", "carries 3510 Pa", "crossed tracks of the prototype"),
    ("03", "Q15 asks for 360 cm2 instead of 630", "notebook/decisions.md", "**630 cm²** instead of 360", "**360 cm²** instead of 360", "Q15 and Q25"),
    ("03", "the range for the centre of mass is changed from 666 to 606 cm2", E03, "595 to 666 cm²", "595 to 606 cm²", "10 mm lower or higher"),
    ("03", "the mass on the proposed tracks is changed from 16.4 to 18.4 kg", E03, "up to about 16.4 kg", "up to about 18.4 kg", "proposed tracks"),
    ("02", "the tilt for wet runs in Q26 is changed from 24.4 to 26.4 deg", DEC, "a tilt up to 24.4 deg", "a tilt up to 26.4 deg", "wet runs"),
    ("02", "Q27 no longer says that we clean dry at every tilt", DEC, "**We clean dry at every tilt in our range, and use water only on droppings** (Q22)", "**We clean wet on flat panels** (Q22)", "both say"),
    ("04", "the brush force per metre is changed from 5.5 to 6.5 N/m", "notebook/entry_04_soiling_and_removal.md", "3.7 to 5.5 N/m", "3.7 to 6.5 N/m", "prototype brush"),
    ("05", "the strip beside the roller is changed from 22 to 12 mm", "notebook/entry_05_coverage_and_kinematics.md",
     "leaves 22 mm of the module", "leaves 12 mm of the module", "prototype roller"),
    ("05", "the dirty strip at the top is changed from 658 to 528 mm", E05, "upper edge (mm) | 658 |", "upper edge (mm) | 528 |", "top strip"),
    ("05", "the strip of the back brush in Q29 is changed from 938 to 638 mm", DEC, "**938 mm**", "**638 mm**", "938 mm down"),
    ("05", "the module width in the site file is changed from 1134 to 1234 mm", SITE, ",1134,mm,", ",1234,mm,", "covers the block in two lanes"),
    ("05", "the heading limit of centred lanes is changed from 0.9 to 1.9 deg", E05, "each lane by itself | 0.9 |", "each lane by itself | 1.9 |", "heading limits"),
    ("07", "the shortest main track is changed from 221 to 321 mm", E07, "(mm) | 221 |", "(mm) | 321 |", "shortest lengths"),
    ("07", "the peak under the main tracks is changed from 8 to 3 kPa", E07, "(kPa) | 8 for 20 mm", "(kPa) | 3 for 20 mm", "main tracks 8 and 17"),
    ("07", "the peak under the crossed tracks is changed from 15 to 5 kPa", E07, "| 15 for 50.8 mm |", "| 5 for 50.8 mm |", "about 15 kPa"),
    ("07", "the peak under tracks of 450 mm is changed from 6 to 3 kPa", E07, "6 kPa at 60 mm", "3 kPa at 60 mm", "tracks of 450 mm"),
    ("07", "the friction on a lip is changed from 0.82 to 0.72", E07, "up the slope | 0.82 |", "up the slope | 0.72 |", "lip of 5.9 mm"),
    # Smaller prototype of 2026-12-27 (Q30), one per new claim
    ("02", "the friction with a hose is changed from 0.82 to 0.72", E02, "about **0.82**", "about **0.72**", "hose raises 0.70 to 0.82"),
    ("03", "a peak of the smaller prototype is changed from 3186 to 3816 Pa", E03, "| 3785 | 3186 |", "| 3785 | 3816 |", "track table by the method"),
    ("03", "Q30 says 3290 Pa instead of 3190 for the main tracks", DEC, "**3190 Pa**, meets", "**3290 Pa**, meets", "main tracks 3190 Pa"),
    ("03", "Q30 says 3370 Pa instead of 3570 for the crossed track", DEC, "about **3570 Pa**", "about **3370 Pa**", "lower crossed track 3570 Pa"),
    ("03", "the mass margin in Q30 is changed from 0.11 to 1.1 kg", DEC, "**about 0.11 kg more**", "**about 1.1 kg more**", "reach the limit at 12.96 kg"),
    ("03", "the mass in Q30 is changed from 12.85 to 12.58 kg", DEC, "| **12.85** before", "| **12.58** before", "Q30 has the new sizes"),
    ("04", "the brush force per metre is changed from 10.0 to 12.0 N/m", "notebook/entry_04_soiling_and_removal.md", "6.7 to 10.0 N/m", "6.7 to 12.0 N/m", "roller of 600 mm"),
    ("05", "the overlap of the lanes in Q30 is changed from 50 to 80 mm", DEC, "overlap of 50 mm (entry 05)", "overlap of 80 mm (entry 05)", "four lanes cover"),
    ("05", "the top strip is changed from 589 to 489 mm", E05, "589 mm stay dirty", "489 mm stay dirty", "top strip of 589 mm"),
    ("05", "the distance of the tracks from the edge is changed from 210 to 310 mm", E05, "still 210 mm away", "still 310 mm away", "stay 210 mm"),
    ("07", "the shortest main track is changed from 184 to 284 mm", E07, "(mm) | 184 |", "(mm) | 284 |", "184 and 134 mm"),
    ("07", "the peak under the crossed tracks is changed from 13 to 3 kPa", E07, "| 13 for 50.8 mm |", "| 3 for 50.8 mm |", "13 kPa under the crossed"),
    # Open points from the parts list, 2026-12-27
    ("02", "the friction with the smaller hose is changed from 0.74 to 0.70", DEC, "about **0.74**", "about **0.70**", "smaller hose"),
    ("02", "test 1 loses the wet and dusty case", "docs/test_plan.md", "**wet and dusty together** (added", "**wet again** (added", "wet and dusty glass together"),
    ("05", "the new top strip is changed from 593 to 493 mm", E05, "**593 mm** stay dirty", "**493 mm** stay dirty", "3 mm of bristle bend"),
    ("07", "the shortest track with wheels 75 mm apart is changed from 214 to 314 mm", E07, "then 214 mm", "then 314 mm", "at most one hangs"),
    ("07", "the peak with a hanging wheel is changed from 9 to 5 kPa", E07, "about **9 kPa**", "about **5 kPa**", "one wheel hanging"),
    ("07", "the pressure on 300 mm of track is changed from 3880 to 3380 Pa", DEC, "**3880 Pa**", "**3380 Pa**", "wheels span 300 mm"),
    ("07", "the number of settings in test 11 is changed from 64 to 46", "docs/test_plan.md", "x 4 places = 64", "x 4 places = 46", "test 11"),
    ("07", "test 9 goes back to crossed tracks of 220 mm", "docs/test_plan.md", "crossed tracks of 190 mm", "crossed tracks of 220 mm", "test 9 crossed"),
]


def raise_first_score(text):
    """Raise the first score below 5 in the scores file by one point, and leave its total alone."""
    lines = text.splitlines(keepends=True)
    column = lines[0].strip().split(",").index("fit")
    for i, line in enumerate(lines[1:], 1):
        cells = line.split(",")
        if len(cells) > column and cells[column] in ("1", "2", "3", "4"):
            cells[column] = str(int(cells[column]) + 1)
            lines[i] = ",".join(cells)
            return "".join(lines)
    raise ValueError("no score found that can be raised")


def plant(mutation):
    """Return (entry, what, caught, detail) for one planted error."""
    entry, what, name, old, new, words = mutation
    with tempfile.TemporaryDirectory(prefix="mutation_") as folder:
        copy = Path(folder)
        skip = shutil.ignore_patterns("*.mp4", "*.gif", "*.pdf", "demo_screenshots", "__pycache__")
        for item in NEEDED:
            source = ROOT / item
            if source.is_dir():
                shutil.copytree(source, copy / item, ignore=skip)
            else:
                shutil.copy(source, copy / item)
        target = copy / name
        text = target.read_text(encoding="utf-8")
        if old is None:
            changed = raise_first_score(text)
        elif text.count(old) != 1:
            return entry, what, False, f"the text to change was found {text.count(old)} times, so nothing was planted"
        else:
            changed = text.replace(old, new)
        target.write_text(changed, encoding="utf-8")
        script = next((copy / "notebook/checks").glob(f"check_{entry}_*.py"))
        run = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
        failures = [line.strip()[4:].strip() for line in run.stdout.splitlines() if line.strip().startswith("FAIL")]
        right = [line for line in failures if words in line]
        if run.returncode == 0:
            return entry, what, False, "the check still passes"
        if not right:
            return entry, what, False, f"no failed claim mentions '{words}': {failures or run.stderr[-200:]}"
        return entry, what, True, right[0][:110]


def main():
    entries = {p.name[6:8] for p in (ROOT / "notebook").glob("entry_*.md")}
    missing = sorted(entries - {m[0] for m in MUTATIONS})
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(plant, MUTATIONS))
    for entry, what, caught, detail in results:
        print(f"  {'PASS' if caught else 'FAIL'}  entry {entry}: {what}: {'caught by' if caught else 'NOT caught,'} {detail}")
    if missing:
        print(f"  FAIL  no planted error for entries {missing}")
    caught = sum(x[2] for x in results)
    print(f"  {caught} of {len(results)} planted errors caught")
    return 0 if caught == len(results) and not missing else 1


if __name__ == "__main__":
    sys.exit(main())
