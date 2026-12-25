"""Check entry 01: parameters, derived geometry, frame rotation, envelope, plan.

Every number is recomputed from data/raw/mist_site_panel.csv and compared with
what the entry says. This cannot tell whether a value in the CSV is right.
"""
import csv
import math
import re
import sys
from pathlib import Path

from report import Report

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "data/raw/mist_site_panel.csv"
ENTRY = ROOT / "notebook/entry_01_site_and_panel_parameters.md"
PLAN = ROOT / "docs/measurement_plan.md"
DECISIONS = ROOT / "notebook/decisions.md"

# Units each input row must have, so that no value is read in the wrong unit
UNITS = {7: "mm", 8: "mm", 21: "Pa", 22: "Pa", 23: "Pa", 24: "Pa", 42: "deg", 45: "mm", 46: "mm",
         18: "mm", 51: "mm", 59: "mm", 60: "mm", 61: "mm", 62: "mm", 63: "m2", 66: "N"}
UNCONFIRMED = ("confirm", "conflict", "approx", "to be measured")


def numbers(text):
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", text)]


def between(text, name):
    return text.split(f"<!-- {name} start -->")[1].split(f"<!-- {name} end -->")[0].strip()


def cells(text):
    """Body rows of all Markdown tables in the text."""
    rows, previous_was_rule = [], False
    for line in text.splitlines():
        if not line.startswith("|"):
            previous_was_rule = False
        elif set(line) <= set("|- "):
            previous_was_rule = True
        elif previous_was_rule:
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def rotate(matrix, vector):
    return [sum(m * v for m, v in zip(row, vector)) for row in matrix]


def same(a, b, tolerance=1e-12):
    return all(abs(p - q) <= tolerance for p, q in zip(a, b))


def main():
    r = Report("Entry 01: site and panel parameters")
    with open(SITE, encoding="utf-8-sig", newline="") as f:
        f.readline()  # the first line describes the columns
        site = {int(x["#"]): x for x in csv.DictReader(f)}
    entry = ENTRY.read_text(encoding="utf-8")
    plan = PLAN.read_text(encoding="utf-8")
    decisions = DECISIONS.read_text(encoding="utf-8")

    # Units and inputs
    wrong = {n: site[n]["Unit"] for n, u in UNITS.items() if site[n]["Unit"] != u}
    r.claim("CSV units are the ones the equations expect", not wrong, str(wrong or ""))
    length, width, row_gap, tilt_deg = (numbers(site[n]["Value"])[0] for n in (7, 8, 45, 42))
    tilt = math.radians(tilt_deg)
    sin, cos = math.sin(tilt), math.cos(tilt)

    # Parameter table against the CSV
    table = cells(between(entry, "parameters"))
    differ = [t[6] for t in table if (t[2], t[3]) != (
        site[int(t[6])]["Value"], site[int(t[6])]["Unit"] or "none")]
    r.claim("every value and unit in the parameter table matches the CSV", bool(table) and not differ,
            f"{len(table)} parameters" if not differ else f"rows {differ}")
    r.claim("NULL values, and only those, have the status NULL",
            all((t[2] == "NULL") == (t[4] == "NULL") for t in table))
    status = {int(t[6]): t[4] for t in table}
    r.claim("tilt is marked as stated by the site technician, to be measured",
            status[42] == "stated by the site technician, to be measured"
            and "technician" in site[42]["Status"])

    order = list(site)  # file order
    purpose = [x["Purpose"] for x in site.values()]
    sections = {"A Robot design": 30, "B Checking the result": 15, "C Deployment and operations": 12,
                "D Lab test rig": 3, "E Panel identity and reference": 10}
    r.claim("the site file has rows 1 to 70 once each, sorted into its five purpose sections",
            sorted(order) == list(range(1, 71)) and purpose == [p for p, n in sections.items() for _ in range(n)])
    r.claim("the parameter table follows the order and the purpose of the site file",
            [int(t[6]) for t in table] == [n for n in order if n in status]
            and all(site[int(t[6])]["Purpose"][0] == t[7] for t in table))
    glossary = (ROOT / "docs/glossary.md").read_text(encoding="utf-8")
    r.claim("the glossary explains the Purpose column and all five sections", "| Purpose |" in glossary
            and all(f"| {p} |" in glossary for p in sections))

    # Derived quantities: computed value, value in the entry, value in the CSV
    def stated(symbol):
        """Bold result in the first table row that starts with this symbol."""
        line = next(x for x in entry.splitlines() if x.startswith(f"| {symbol} |") and "**" in x)
        return numbers(re.search(r"\*\*(.+?)\*\*", line)[1].replace("$g_y$", ""))

    r.close("block width B, in mm", 2 * width + row_gap, stated("$B$")[0], 0.05)
    r.close("block slope length S without the slope gap, in mm", 2 * length, stated("$S$")[0], 0.05)
    for name, symbol, factor, csv_row in (("rise H_r", "$H_r$", sin, 60), ("horizontal run D", "$D$", cos, 61)):
        fixed, per_gap = stated(symbol)
        r.close(f"{name} without the slope gap, in mm", 2 * length * factor, fixed, 0.05)
        r.close(f"{name}, share of the slope gap", factor, per_gap, 0.0005)
        in_csv = numbers(site[csv_row]["Value"])
        r.claim(f"{name} agrees with CSV row {csv_row}",
                abs(2 * length * factor - in_csv[0]) <= 0.5 and abs(factor - in_csv[1]) <= 0.0005)
    r.claim("rise and run give back the slope length (Pythagoras)",
            math.isclose(math.hypot(2 * length * sin, 2 * length * cos), 2 * length))
    area = length * width / 1e6  # mm2 to m2
    r.close("module area, in m2", area, stated("$A_m$")[0], 0.0005)
    r.close("area of four modules, in m2", 4 * area, stated("$A_b$")[0], 0.005)
    r.close("weight share down the slope", sin, stated("$G_s / G$")[0], 0.0005)
    r.close("weight share onto the glass", cos, stated("$G_n / G$")[0], 0.0005)
    r.claim("CSV rows 59, 62, 63 and 66 agree with our values",
            numbers(site[59]["Value"])[0] == 2 * length
            and abs(numbers(site[62]["Value"])[0] - (width + row_gap)) < 0.05
            and abs(numbers(site[63]["Value"])[0] - 4 * area) < 0.005
            and abs(numbers(site[66]["Value"])[0] - sin) < 0.0005)
    r.claim("CSV design loads are the test loads divided by 1.5",
            all(math.isclose(float(site[t]["Value"]) / 1.5, float(site[d]["Value"]))
                for t, d in ((21, 23), (22, 24))))
    pitch = float(re.search(r"right column therefore starts at x = ([\d.]+) mm", entry)[1])
    r.close("start of the right column (module pitch), in mm", width + row_gap, pitch, 0.05)
    more = math.radians(tilt_deg + 1)
    change = [float(x) for x in re.search(
        r"grow by about ([\d.]+) percent.*?fall by about ([\d.]+) percent", entry).groups()]
    r.close("1 deg more tilt: extra pull down the slope, in percent",
            100 * (math.sin(more) / sin - 1), change[0], 0.05)
    r.close("1 deg more tilt: less force on the glass, in percent",
            100 * (1 - math.cos(more) / cos), change[1], 0.05)

    # Frame rotation, using the matrix written in the entry
    body = re.search(r"\\begin\{bmatrix\}(.*?)\\end\{bmatrix\}", entry, re.S)[1]
    meaning = {"0": 0.0, "1": 1.0, r"\cos\theta": cos, r"\sin\theta": sin, r"-\sin\theta": -sin}
    matrix = [[meaning[c.strip()] for c in row.split("&")] for row in body.split(r"\\")]
    transpose = [list(c) for c in zip(*matrix)]
    x, y, z = transpose  # the panel axes in world axes are the columns of the matrix
    identity = [rotate(matrix, row) for row in matrix]
    r.claim("the matrix is a rotation: its rows are perpendicular unit vectors",
            all(same(identity[i], [float(i == j) for j in range(3)]) for i in range(3)))
    cross = [x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0]]
    r.claim("the panel frame is right-handed (x cross y gives z)", same(cross, z))
    r.claim("panel y points up the slope and panel z out of the glass", y[1] > 0 and y[2] > 0 and z[2] > 0)
    gravity = rotate(transpose, [0.0, 0.0, -1.0])
    r.claim("gravity maps to (0, -sin, -cos) in panel axes at the tilt in the CSV",
            same(gravity, [0.0, -sin, -cos]) and tilt_deg == 22.5,
            "(" + ", ".join(f"{g + 0:.4f}" for g in gravity) + f") at {tilt_deg} deg")
    r.claim("rotating back returns gravity to straight down", same(rotate(matrix, gravity), [0, 0, -1]))
    top = rotate(matrix, [0.0, 2 * length, 0.0])
    r.claim("the upper edge lands at the horizontal run and the rise",
            same(top, [0.0, 2 * length * cos, 2 * length * sin], 1e-9))

    # Envelope
    envelope = cells(between(entry, "envelope"))
    r.claim("the envelope has seven parameters: the tilt is decided (Q19), the others are proposed",
            len(envelope) == 7 and all(e[6] == ("decided (Q19)" if e[1] == "tilt" else "proposed, to be decided") for e in envelope))
    row_of = {"tilt": 42, "module length": 7, "module width": 8, "row gap": 45,
              "slope gap": 46, "frame lip height": 18, "height mismatch": 51}
    ok_value, ok_range = True, True
    for e in envelope:
        value = site[row_of[e[1]]]["Value"]
        low, high = numbers(e[3])
        if value == "NULL":
            ok_value &= e[2] == "NULL"
        else:
            ok_value &= numbers(e[2])[0] == numbers(value)[0]
            ok_range &= low <= numbers(value)[0] <= high
    r.claim("MIST values in the envelope match the CSV", ok_value)
    r.claim("every known MIST value lies inside its proposed range", ok_range)
    q7 = decisions.split("### Q7.")[1].split("\n### ")[0]
    r.claim("decisions.md lists the same ranges as an open decision", "**Open decision.**" in q7
            and [[e[1], e[3], e[4]] for e in envelope] == cells(q7))

    q19 = decisions.split("### Q19.")[1].split("\n### ")[0]
    tilt_range = next(e[3] for e in envelope if e[1] == "tilt")
    r.claim("Q19 is decided, replaces the tilt part of Q7, and gives the range of the envelope",
            "Status: **decided**" in q19 and "replaces the tilt part of Q7" in q19 and "closed by Q19" in q7
            and f"**from {tilt_range} deg**" in q19)
    r.claim("Q19 rests on checked sources: 20.8 to 30 deg all year, 10 and 40 deg by season (abstract only), 24 deg not for Dhaka",
            "source to add" not in q19 and "**between 20.8 and 30 deg** [T2, T3, #29]" in q19 and "[T1, abstract only]" in q19
            and "belongs to the Sarishabari study [T4], not to Dhaka" in q19 and "35 deg as a possible later stretch goal, not decided" in q19)

    # Measurement plan
    items = cells(between(entry, "plan"))
    planned = [int(i[1]) for i in items]
    nulls = {n for n, x in site.items() if "NULL" in x["Value"] or "NULL" in x["Status"]}
    doubtful = {n for n, x in site.items() if any(w in x["Status"] for w in UNCONFIRMED)}
    r.claim("every NULL in the CSV is in the measurement plan", nulls <= set(planned),
            f"{len(nulls)} rows" if nulls <= set(planned) else f"missing {sorted(nulls - set(planned))}")
    r.claim("every unconfirmed value in the CSV is in the measurement plan", doubtful <= set(planned),
            f"{len(doubtful)} rows" if doubtful <= set(planned) else f"missing {sorted(doubtful - set(planned))}")
    r.claim("the plan has one item per CSV row, numbered in order, with no empty cell",
            len(set(planned)) == len(planned) and [int(i[0]) for i in items] == list(range(1, len(items) + 1))
            and all(all(i) and len(i) == 7 for i in items), f"{len(items)} items")
    r.claim("the printable plan has the same tables", between(plan, "plan") == between(entry, "plan"))

    # Writing rules a script can test
    dashes = [p.name for p in (ENTRY, PLAN, DECISIONS, SITE)
              if re.search("[\u2012-\u2015\u2212]", p.read_text(encoding="utf-8"))]
    r.claim("no em or en dashes in the texts or the CSV", not dashes, str(dashes or ""))
    r.claim("formulas avoid the thin space that GitHub shows as a comma", "\\," not in entry)
    r.claim("entry ends with its commitments section, then references", re.findall(r"^## (.+)", entry, re.M)[-2:]
            == ["What this entry commits us to, and what is still open", "References"])
    # Equations may share a table when they directly follow each other
    parts = re.split(r"^\$\$[^\n]+\$\$$|^```math\n.*?^```$", entry, flags=re.M | re.S)[1:]
    r.claim("every equation, or group of them, is followed by a symbol table",
            all(not p.strip() or p.lstrip().startswith("| Symbol | Meaning | Unit | Value or source |")
                for p in parts), f"{len(parts)} equations")
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
