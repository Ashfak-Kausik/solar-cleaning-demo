"""Check entry 00: scores, totals, shortlists and the numbers in the text.

This verifies arithmetic and consistency. It cannot verify that a score is a
good judgement, or that a source is right.
"""
import csv
import itertools
import math
import re
import sys
from pathlib import Path

from report import Report

ROOT = Path(__file__).resolve().parents[2]
ENTRY = ROOT / "notebook" / "entry_00_reference_designs.md"
CRITERIA = ["fit", "evidence", "buildability", "safety", "open_material"]
WEIGHTS = [0.30, 0.25, 0.20, 0.15, 0.10]
CODES = "abcde"


def total(scores, weights=WEIGHTS):
    return round(sum(w * s for w, s in zip(weights, scores)), 6)


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def table_rows(text):
    """Cells of every table row that starts with a catalogue number."""
    return [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in text.splitlines() if re.match(r"\| \d+ \|", line)]


def main():
    r = Report("Entry 00: reference designs")
    entry = ENTRY.read_text(encoding="utf-8")
    decisions = (ROOT / "notebook" / "decisions.md").read_text(encoding="utf-8")
    with open(ROOT / "data/raw/catalogue.csv", encoding="utf-8-sig", newline="") as f:
        catalogue = {int(x["#"]): x["Name"] for x in csv.DictReader(f)}
    with open(ROOT / "data/processed/reference_scores.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    with open(ROOT / "data/raw/mist_site_panel.csv", encoding="utf-8-sig", newline="") as f:
        f.readline()  # the first line describes the sheet
        site = {int(x["#"]): x["Value"] for x in csv.DictReader(f)}

    # Weights
    r.claim("weights sum to 1", math.isclose(sum(WEIGHTS), 1.0), f"{sum(WEIGHTS):.2f}")
    stated = [float(x) for x in re.findall(r"^\| [^|]+\([FEBSO]\) \| (0\.\d\d) \|", entry, re.M)]
    r.claim("weights in the entry are the ones used here", stated == WEIGHTS, str(stated))
    decided = [float(x) for x in re.findall(r"0\.\d\d", section(
        decisions, "### Q4.", "**Alternatives rejected.**"))]
    r.claim("weights in decisions.md are the ones used here", decided == WEIGHTS, str(decided))

    # Scores
    scores, bad_range, bad_total, bad_name, no_reason = {}, [], [], [], []
    for x in rows:
        key = (x["subsystem_code"], int(x["id"]))
        values = [int(x[c]) for c in CRITERIA]
        if not all(1 <= v <= 5 for v in values):
            bad_range.append(key)
        if abs(total(values) - float(x["weighted_total"])) > 1e-6:
            bad_total.append(key)
        if catalogue.get(key[1]) != x["name"]:
            bad_name.append(key)
        if not all(x["reason_" + c].strip() for c in CRITERIA):
            no_reason.append(key)
        scores[key] = values
    r.claim("the catalogue has 31 entries", len(catalogue) == 31)
    r.claim("no example is scored twice in one subsystem", len(scores) == len(rows), f"{len(rows)} rows")
    r.claim("every score is a whole number from 1 to 5", not bad_range, str(bad_range or ""))
    r.claim("every weighted total is computed correctly", not bad_total, str(bad_total or ""))
    r.claim("every scored example exists in the catalogue under the same name", not bad_name, str(bad_name or ""))
    r.claim("every score has a reason", not no_reason, str(no_reason or ""))
    not_scored = {int(n) for n in re.findall(r"#(\d+)", section(entry, "**Not scored:**", "They inform"))}
    r.claim("every catalogue example is scored or listed as not scored",
            {i for _, i in scores} | not_scored == set(catalogue)
            and not {i for _, i in scores} & not_scored, f"not scored: {sorted(not_scored)}")

    # Tables in the entry against the CSV
    matrix = table_rows(section(entry, "### Overview: weighted totals", "**Not scored:**"))
    expected = [[f"{total(scores[c, i]):.2f}" if (c, i) in scores else "" for c in CODES] for i in catalogue]
    r.claim("the overview table matches the CSV, with blanks where not scored",
            [int(m[0]) for m in matrix] == list(catalogue) and [m[2:7] for m in matrix] == expected)
    detail = section(entry, "### Overview: weighted totals", "## Step 6: Shortlist").split("\n### (")[1:]
    for code, text in zip(CODES, detail):
        shown = {(code, int(t[0])): ([int(v) for v in t[2:7]], float(t[7])) for t in table_rows(text)}
        wanted = {k: (v, round(total(v), 2)) for k, v in scores.items() if k[0] == code}
        r.claim(f"score table ({code}) matches the CSV", shown == wanted, f"{len(wanted)} examples")

    # Shortlists
    shortlist_text = section(entry, "## Step 6: Shortlist", "## Step 7: Gaps")
    mentioned = {int(n) for n in re.findall(r"#(\d+)", shortlist_text)}
    r.claim("every example named beside the shortlists exists in the catalogue", mentioned <= set(catalogue))
    for code in CODES:
        part = section(shortlist_text + "\n### (z", f"\n### ({code})", "\n### (")
        listed = [int(n) for n in re.search(r"<!-- shortlist \w: (.*?) -->", part)[1].split(",")]
        table = table_rows(part)
        r.claim(f"shortlist ({code}) exists in the catalogue", set(listed) <= set(catalogue), str(listed))
        r.claim(f"shortlist ({code}) table shows these examples with the right totals",
                [int(t[0]) for t in table] == listed
                and all((code, int(t[0])) in scores
                        and abs(float(t[2]) - total(scores[code, int(t[0])])) < 1e-6 for t in table))
        group = {i: v for (c, i), v in scores.items() if c == code}
        r.claim(f"shortlist ({code}) examples are all scored in this subsystem", set(listed) <= set(group))
        if not set(listed) <= set(group):
            continue

        def lead(weights):
            """Lowest shortlisted total minus the highest total left out."""
            inside = min(total(group[i], weights) for i in listed)
            return round(inside - max(total(v, weights) for i, v in group.items() if i not in listed), 6)

        r.claim(f"shortlist ({code}) is the top {len(listed)} by weighted total", lead(WEIGHTS) > 0)
        cases = []
        for up, down in itertools.permutations(range(5), 2):
            w = list(WEIGHTS)
            w[up] += 0.05
            w[down] -= 0.05
            cases.append(lead(w))
        ties = cases.count(0)
        r.claim(f"shortlist ({code}) is never overtaken when 0.05 moves between two weights",
                min(cases) >= 0, f"{len(cases)} cases, {ties} ties")
        r.claim(f"number of ties in ({code}) is the one the entry states",
                ties == (2 if code == "e" else 0))

    # The lines beside the shortlists must hold text, not blanks
    kept = re.findall(r"^\*Keep in view:\*(.*)$", shortlist_text, re.M)
    r.claim("each subsystem has a 'Keep in view' line that names examples",
            len(kept) == len(CODES) and all("#" in k for k in kept), f"{len(kept)} lines")
    r.claim("formulas avoid the thin space that GitHub shows as a comma", "\\," not in entry)

    # Numbers in the text
    tilt = math.radians(float(site[42]))
    limit, target = math.tan(tilt), 1.5 * math.tan(tilt)
    r.close("minimum friction at 22.5 deg", limit, 0.414, 0.0005)
    r.close("friction target with safety factor 1.5", target, 0.621, 0.0005)
    r.claim("A35 wet friction 0.5275 is above the limit and below the target", limit < 0.5275 < target)
    r.claim("wet hexagon 0.76 and zigzag 0.73 are above the target", min(0.76, 0.73) > target)
    r.claim("wet friction 0.40 at 1.78 g/mm2 is below the limit", 0.40 < limit)
    pressures = [d * 1e-3 / 1e-6 * 9.81 for d in (0.44, 1.78)]
    r.close("pressure at 0.44 g/mm2, in Pa", pressures[0], 4316, 1)
    r.close("pressure at 1.78 g/mm2, in Pa", pressures[1], 17462, 1)
    design_load = float(site[21]) / 1.5
    r.close("derived front design load, in Pa", design_load, 3600, 0.5)
    r.claim("0.44 g/mm2 is above the derived design load", pressures[0] > design_load)
    gap = float(re.search(r"[\d.]+", site[45])[0])
    r.close("60 mm wheel sinks into the row gap, in mm", 30 - math.sqrt(30**2 - (gap / 2)**2), 14.0, 0.05)
    slopes = [math.degrees(math.atan(s)) for s in (0.30, 0.35)]
    r.claim("30 to 35 percent slope (Rony) is about 17 to 19 deg, below our tilt",
            [round(s) for s in slopes] == [17, 19] and slopes[1] < 22.5)
    r.close("2 x 2 block module area, in m2",
            4 * float(site[7]) * float(site[8]) / 1e6, 10.33, 0.005)

    # Writing rules a script can test
    files = [ENTRY, ROOT / "notebook/README.md", ROOT / "notebook/decisions.md",
             ROOT / "data/processed/reference_scores.csv"]
    dashes = [f.name for f in files if re.search("[\u2012-\u2015\u2212]", f.read_text(encoding="utf-8"))]
    r.claim("no em or en dashes in the notebook text or the scores", not dashes, str(dashes or ""))
    r.claim("entry ends with its commitments section, then references", re.findall(r"^## (.+)", entry, re.M)[-2:]
            == ["What this entry commits us to, and what is still open", "References"])
    blocks = entry.split("$$")[2::2]
    r.claim("every equation is followed by a symbol table before the next one",
            bool(blocks) and all("| Symbol | Meaning | Unit | Value or source |" in b for b in blocks), f"{len(blocks)} equations")
    cited, defined = set(re.findall(r"\[(R\d+)\](?! )|(?<!- )\[(R\d+)\]", entry)), set(re.findall(r"^- \[(R\d+)\]", entry, re.M))
    cited = {a or b for a, b in cited}
    r.claim("every citation has a reference, and every reference is cited", cited == defined, f"{len(defined)} references")
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
