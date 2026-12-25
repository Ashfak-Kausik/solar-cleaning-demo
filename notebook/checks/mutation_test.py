"""Plant one known error per entry in a copy of the repository, and confirm that its check fails.

A check that always says PASS is worthless. So we copy the repository to a temporary folder,
plant one error at a time, run the matching check script there, and look for two things:
the script must fail, and the claim that fails must be the one that guards the planted value.
Your own files are never changed.

Where the errors come from: those for entries 01, 02, 04 and 05 repeat errors that we first
planted by hand. For entry 03 we did not record which errors we had planted, and for entry 00
we had planted none, so these two are new. Those for entries 06 and 07 were written with
the entry. The second group guards the numbers of the design review of 2026-12-25.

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
    ("03", "the track area at 25 deg is changed from 729 to 629 cm2", E03, "| 7288 | 729 |", "| 7288 | 629 |", "prototype track table"),
    ("03", "the pressure under the lower crossed track is changed from 5778 to 3578 Pa", E03, "carries 5778 Pa", "carries 3578 Pa", "crossed tracks of the prototype"),
    ("03", "Q15 asks for 279 cm2 instead of 729", "notebook/decisions.md", "**729 cm²** instead of 360", "**279 cm²** instead of 360", "Q15 and Q25"),
    ("03", "the longer track is changed from 493 to 393 mm", E03, "tracks 493 mm long", "tracks 393 mm long", "other ways out"),
    ("04", "the brush force per metre is changed from 5.5 to 6.5 N/m", "notebook/entry_04_soiling_and_removal.md", "3.7 to 5.5 N/m", "3.7 to 6.5 N/m", "prototype brush"),
    ("05", "the strip beside the roller is changed from 22 to 12 mm", "notebook/entry_05_coverage_and_kinematics.md",
     "leaves 22 mm of the module", "leaves 12 mm of the module", "prototype roller"),
    ("07", "the shortest main track is changed from 260 to 360 mm", E07, "(mm) | 260 |", "(mm) | 360 |", "shortest lengths"),
    ("07", "the peak pressure over the gap is changed from 18 to 8 kPa", E07, "(kPa) | 18 |", "(kPa) | 8 |", "about 18 kPa"),
    ("07", "the friction on a lip is changed from 0.81 to 0.71", E07, "up the slope | 0.81 |", "up the slope | 0.71 |", "lip of 5.9 mm"),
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
