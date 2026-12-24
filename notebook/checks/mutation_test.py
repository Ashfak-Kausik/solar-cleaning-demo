"""Plant one known error per entry in a copy of the repository, and confirm that its check fails.

A check that always says PASS is worthless. So we copy the repository to a temporary folder,
plant one error at a time, run the matching check script there, and look for two things:
the script must fail, and the claim that fails must be the one that guards the planted value.
Your own files are never changed.

Where the errors come from: those for entries 01, 02, 04 and 05 repeat errors that we first
planted by hand. For entry 03 we did not record which errors we had planted, and for entry 00
we had planted none, so these two are new. Those for entries 06 and 07 were written with
the entry.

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
