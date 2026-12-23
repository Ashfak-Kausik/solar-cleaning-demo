"""Run every notebook check and print PASS or FAIL per claim, then the planted-error test.

Usage, from anywhere: python notebook/checks/run_all.py
"""
import re
import subprocess
import sys
from pathlib import Path

CHECKS = Path(__file__).resolve().parent
NOTEBOOK = CHECKS.parent


def main():
    failed = []
    scripts = sorted(CHECKS.glob("check_*.py"))
    for script in scripts:
        print(f"== {script.name}", flush=True)
        if subprocess.run([sys.executable, str(script)]).returncode != 0:
            failed.append(script.name)

    print("== notebook structure")
    index = (NOTEBOOK / "README.md").read_text(encoding="utf-8")
    entries = sorted(NOTEBOOK.glob("entry_*.md"))
    for entry in entries:
        number = re.match(r"entry_(\d\d)_[a-z0-9_]+\.md$", entry.name)
        tests = {
            "file name follows entry_NN_snake_case_title.md": bool(number),
            "has a matching check script": bool(number) and any(
                s.name.startswith(f"check_{number[1]}_") for s in scripts),
            "is listed in the README index": f"({entry.name})" in index,
        }
        for text, ok in tests.items():
            print(f"  {'PASS' if ok else 'FAIL'}  {entry.name} {text}")
            if not ok:
                failed.append(f"{entry.name}: {text}")

    # Symbols that once had two meanings. Each now has one: T is the tractive force, and the rest carry an index.
    reused = {"delta": r"\\delta(?!_)", "H (rise or hardness)": r"(?<![A-Za-z_{\\])H(?![A-Za-z_])",
              "T outside entry 02": r"(?<![A-Za-z_{^\\])T(?![A-Za-z_])"}
    for entry in entries:
        maths = " ".join(a or b for a, b in re.findall(r"\$\$([^$]+)\$\$|\$([^$\n]+)\$", entry.read_text(encoding="utf-8")))
        found = [name for name, pattern in reused.items() if re.search(pattern, maths)
                 and not (name.startswith("T") and entry.name.startswith("entry_02"))]
        print(f"  {'FAIL' if found else 'PASS'}  {entry.name} uses no symbol with two meanings {found or ''}".rstrip())
        if found:
            failed.append(f"{entry.name}: symbols {found}")

    print("== mutation_test.py (planted errors)", flush=True)
    if subprocess.run([sys.executable, str(CHECKS / "mutation_test.py")]).returncode != 0:
        failed.append("mutation_test.py")

    if not scripts or not entries:
        failed.append("no check scripts or no entries found")
    print("\nALL CHECKS PASS" if not failed else "\nFAILED: " + "; ".join(failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
