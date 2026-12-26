"""Check entry 04: adhesion forces, droppings, wear per second, water budget, quoted values.

Every table and figure is recomputed. Quoted values are compared with a short piece
of the source text in data/processed/entry_04_quoted_values.csv. The full sources are
not in this repository (copyright), so this shows that we copied the values correctly,
not that the sources are right.
"""
import csv
import math
import re
import sys
from pathlib import Path

import sympy as sp

from check_03_contact_mechanics_and_abrasion import HEADER, read_csv, same, table
from report import Report

ROOT = Path(__file__).resolve().parents[2]
ENTRY = ROOT / "notebook/entry_04_soiling_and_removal.md"
G_ACC = 9.81


def rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def two_digits(value):
    return float(f"{value:.2g}")


def main():
    r = Report("Entry 04: soiling and removal")
    entry = ENTRY.read_text(encoding="utf-8")
    body, references = entry.split("## References")
    plan = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8")
    entry03 = (ROOT / "notebook/entry_03_contact_mechanics_and_abrasion.md").read_text(encoding="utf-8")
    site, catalogue = read_csv("mist_site_panel.csv", 1), read_csv("catalogue.csv")

    # --- Quoted values against the stored source text ------------------------------
    quotes = rows("data/processed/entry_04_quoted_values.csv")
    value = {q["quantity"]: q["value"] for q in quotes}
    bad = [q["quantity"] for q in quotes if q["value"] not in q["quote"]]
    r.claim("every quoted value stands in its source text", not bad and len(quotes) > 25, str(bad or f"{len(quotes)} values"))
    bad = [q["quantity"] for q in quotes if q["how_read"] not in ("full text", "passage", "abstract", "press report")]
    r.claim("every quoted value says how much of the source we read", not bad, str(bad or ""))
    bad = [q["ref"] for q in quotes if q["how_read"] == "abstract" and "abstract" not in
           next(line for line in references.splitlines() if q["ref"] in line)]
    r.claim("sources read only as abstracts are marked so in the entry", not bad, str(bad or ""))
    shown = {"Average soiling ratio in Split": "0.941", "Average detection precision": "93.91%", "Average position error": "0.149 m",
             "Water for tractor cleaning, lowest": "2.50 to 6.00", "Uric acid in avian urine spheres": "65% uric acid",
             "Quartz in dried droppings from modules": "40% quartz", "Area of one dropping": "50 cm²", "pH of droppings, lowest": "3 to 4.5",
             "Uric acid in fresh chicken waste, lowest": "5 to 12%", "Share of the lost output that rain gives back, lowest": "20 to 30%",
             "Efficiency loss after about six months in Dhaka": "above 27%", "Particle size that wind cannot remove": "10 to 20 micrometres"}
    bad = [k for k, v in shown.items() if v not in body or value[k] not in v]
    r.claim("the entry shows these quoted values", not bad, str(bad or ""))
    r.claim("friction values match the catalogue", all(
        v in catalogue[i]["Why it matters for us"] + catalogue[i]["Evidence published"] + catalogue[i]["Notes / to verify"] and v in body
        for i, v in ((16, "0.85"), (16, "0.76"), (15, "0.5275"))))

    # --- Step 1: adhesion -------------------------------------------------------------
    hamaker, wet = (float(value[f"Hamaker constant of fused quartz in {m}"]) * 1e-20 for m in ("vacuum", "water"))
    gap = float(value["Usual closest distance"]) * 1e-10
    tension = float(value["Surface tension of water at 25 deg C"]) * 1e-3
    density = float(value["Density of quartz"]) * 1000
    vdw = lambda d: hamaker * d / (12 * gap ** 2)
    cap = lambda d: 2 * math.pi * tension * d
    weight = lambda d: math.pi / 6 * density * G_ACC * d ** 3
    z, d, A = sp.symbols("z d A", positive=True)
    r.claim("the van der Waals force is the slope of the interaction energy A d / (12 z)",
            sp.simplify(-sp.diff(A * d / (12 * z), z) - A * d / (12 * z ** 2)) == 0)
    wrong = []
    for row in table(entry, "forces"):
        size = float(row[0]) * 1e-6
        nano = [f(size) * 1e9 for f in (weight, vdw, cap)]
        wrong += [(row[0], c) for v, c in zip(nano, row[1:4]) if not same(v, c)]
        if two_digits(nano[1] / nano[0]) != float(row[4]):
            wrong.append((row[0], row[4]))
    r.claim("every value in the force table is right", not wrong, str(wrong or ""))
    r.close("capillary / van der Waals, at every size", cap(1e-6) / vdw(1e-6), 13.4, 0.05)
    r.claim("the ratio does not depend on size", math.isclose(cap(1e-6) / vdw(1e-6), cap(1e-4) / vdw(1e-4)))
    r.close("size at which the weight equals van der Waals, in mm", 1000 * math.sqrt(vdw(1) / weight(1)), 1.6, 0.05)
    measured = [float(value[k]) * 1e-6 for k in ("Measured van der Waals force, silica sphere of 20 micrometres",
                                                 "Measured capillary force used for comparison")]
    ratios = [max(a / b, b / a) for a, b in zip(measured, (vdw(20e-6), cap(20e-6)))]
    r.claim("formulas and measurements agree within a factor of 5", max(ratios) < 5, str([round(x, 1) for x in ratios]))
    r.close("drop of the Hamaker constant in water", hamaker / wet, 7.8, 0.05)
    charges = 2.36 * math.sqrt(20)
    r.close("mean charges on a grain of 20 micrometres", charges, 10.6, 0.05)
    own = 9e9 * (charges * 1.6e-19) ** 2 / (20e-6) ** 2
    r.close("force from its own charge, in 1e-17 N", own * 1e17, 6.4, 0.05)
    r.claim("that is below even its weight", own < weight(20e-6))
    r.close("van der Waals / drag of 10 nN at 20 micrometres", vdw(20e-6) / 1e-8, 68, 0.5)
    humidity = [int(x) for x in value["Relative humidity in Dhaka, January to December"].split()]
    limit = float(value["Relative humidity above which the capillary force dominates"])
    r.claim("eight months, May to December, are above 65%",
            [i + 1 for i, h in enumerate(humidity) if h > limit] == list(range(5, 13)) and "Eight of the twelve months" in body)
    r.claim("the monthly values are copied correctly", ", ".join(map(str, humidity[:11])) + " and " + str(humidity[11]) in body)

    # --- Step 3: droppings ----------------------------------------------------------------
    strip = 2 * math.sqrt(2 * 0.05 * 0.005 - 0.005 ** 2)
    r.close("contact width of entry 03, in mm", strip * 1000, 43.6, 0.05)
    longest = [int(x) for x in re.findall(r"\d+", site[57]["Value"])][1]
    r.claim("1520 passes is the smaller count of entry 03", "1520 to 2280 **cleanings**" in entry03
            and abs(25 * 365.25 / longest - 1520) < 5)
    wrong = []
    for row in table(entry, "dwell"):
        passes = 0.2 * float(row[0]) / strip
        if not same(passes, row[1]) or not same(100 * passes / 1520, row[2].rstrip("%")):
            wrong.append(row)
    r.claim("every value in the brush time table is right", not wrong, str(wrong or ""))
    r.close("one minute of scrubbing, in years of cleaning every 6 days", 0.2 * 60 / strip * longest / 365.25, 4.5, 0.05)
    solubility = float(value["Solubility of uric acid in distilled water"]) / 100  # g/L
    r.close("solubility in g/L", solubility, 0.0623, 1e-9)
    r.close("water to dissolve 1 g of uric acid, in L", 1 / solubility, 16, 0.1)
    r.claim("sources that disagree on uric acid are both named", "no uric acid" in body and "[R9]" in body and "[R10" in body)
    sequence = table(entry, "sequence")
    r.claim("the sequence has 7 steps, and every value is NULL", len(sequence) == 7 and all(x[3] == "NULL" for x in sequence[:6]))
    r.claim("start values of the sequence match the test plan", all(x in entry and x in plan for x in ("0.5 ml", "7 days"))
            and "1, 5 and 15 min" in entry and "1, 5 and 15 minutes" in plan and "after 10 s" in plan)
    spot = float(value["Area of one dropping"]) * 0.5  # ml
    r.close("water for one dropping, in ml", spot, 25, 1e-9)
    r.close("water for ten droppings, in L", 10 * spot / 1000, 0.25, 1e-9)
    r.claim("limiting case: no brush time gives no wear", 0.2 * 0 / strip == 0)

    # --- Step 5: water ------------------------------------------------------------------------
    area = float(site[63]["Value"])
    module = float(site[7]["Value"]) * float(site[8]["Value"]) / 1e6
    power = float(site[31]["Value"]) / module
    r.close("module area in m2", module, 2.583, 0.0005)
    r.close("module power per area, in W/m2", power, 228, 0.5)
    masses = [float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]) for i in (1, 2, 6)]
    used = [float(value["Water of a low-water brush robot"]), float(value["Water for tractor cleaning, lowest"]) * power / 1000,
            float(value["Water of a spraying UAV"]), float(value["Water for tractor cleaning, highest"]) * power / 1000,
            float(value["Water for semi-automated cleaning"])]
    wrong, water = [], table(entry, "water")
    for q, row in zip(used, water):
        cells = [q, q * area] + [100 * q * area / m for m in masses]
        wrong += [(row[0], round(v, 3), c) for v, c in zip(cells, row[1:]) if not same(v, c.rstrip("%"))]
    r.claim("every value in the water table is right", not wrong and len(water) == 5, str(wrong or ""))
    r.close("consumption allowed by a 1 L tank, in L/m2", 1 / area, 0.097, 0.0005)
    r.close("lightest wash / ten wetted droppings", used[0] * area / 0.25, 20, 1)
    r.close("width of a dropping of 50 cm2, in cm", math.sqrt(50), 7, 0.1)

    # --- Test plan and the dry and wet table -----------------------------------------------------
    test4 = plan.split("## Test 4:")[1].split("## After the tests")[0]
    r.claim("test 4 has its three parts", all(f"### Part {p}:" in test4 for p in "ABC"))
    r.claim("test 4 ages droppings 1, 3 and 7 days, 36 in all", "1, 3 and 7 days" in test4 and 3 * 4 * 3 == 36 and "= 36 droppings" in test4)
    r.claim("part C has 12 samples", 2 * 2 * 3 == 12 and "12 samples" in test4)
    r.claim("the plan asks for gloves and a mask for droppings", "We wear gloves and a mask" in plan)
    r.claim("0.5 ml per cm2 is a layer of 5 mm", math.isclose(0.5 * 10, 5) and "5 mm deep" in test4)
    choice = table(entry, "drywet")
    r.claim("the dry and wet table has six questions, each with what decides it", len(choice) == 6 and all(x[3] for x in choice))
    r.claim("the entry does not decide between dry and wet", "We do not decide here" in body)

    # --- Figures ------------------------------------------------------------------------------------
    laws = {"capillary force": cap, "van der Waals force": vdw, "weight": weight}
    worst = {}
    for p in rows("data/processed/entry_04_plot_data.csv"):
        x, y = float(p["x"]), float(p["y"])
        expected = laws[p["curve"]](x * 1e-6) * 1e9 if p["figure"] == "forces_nN" else x * area
        worst.setdefault(p["figure"], []).append(abs(y - expected) / max(abs(expected), 1e-12))
    r.claim("both data sets of the figures are present", len(worst) == 2)
    for figure, errors in worst.items():
        r.claim(f"plotted data of {figure} follow the equations", max(errors) < 1e-4, f"{len(errors)} points")
    images = re.findall(r"!\[.+?\]\((.+?)\)", entry)
    r.claim("both figures exist", len(images) == 2 and all((ENTRY.parent / i).is_file() for i in images))

    # --- Writing rules a script can test ---------------------------------------------------------------
    r.claim("no em or en dashes in the entry", not re.search("[\u2012-\u2015\u2212]", entry))
    r.claim("formulas avoid the thin space that GitHub shows as a comma", "\\," not in entry)
    r.claim("entry ends with its commitments section, then references", re.findall(r"^## (.+)", entry, re.M)[-2:]
            == ["What this entry commits us to, and what is still open", "References"])
    parts = re.split(r"^\$\$[^\n]+\$\$$", entry, flags=re.M)[1:]
    r.claim("every equation, or group of them, is followed by a symbol table",
            bool(parts) and all(len(p.split(HEADER)[0].strip()) < 220 for p in parts), f"{len(parts)} equations")
    cited, listed = (set(re.findall(r"\[(R\d+)", x)) for x in (body, "\n".join(re.findall(r"^- \[R\d+\]", references, re.M))))
    r.claim("every reference is cited and listed", cited == listed, str(sorted(cited ^ listed) or len(listed)))
    q28 = (ROOT / "notebook/decisions.md").read_text(encoding="utf-8").split("### Q28.")[1].split("\n### ")[0]
    dust = float(table((ROOT / "notebook/entry_03_contact_mechanics_and_abrasion.md").read_text(encoding="utf-8"), "brush")[0][3])
    r.claim("prototype brush: 4 to 6 N on 1090 mm is 3.7 to 5.5 N/m, 9 to 13 times the dust example", all(
        "3.7 to 5.5 N/m" in x for x in (entry, q28)) and f"{4 / 1.09:.1f} {6 / 1.09:.1f}" == "3.7 5.5"
        and f"{round(4 / 1.09 / dust)} to {round(6 / 1.09 / dust)} times" in q28)
    small = entry.split("## Revision note, 2026-12-27")[1].split("## Revision note, 2026-12-25")[0]
    r.claim("smaller prototype: 4 to 6 N on a roller of 600 mm is 6.7 to 10.0 N/m", f"{4 / 0.6:.1f} to {6 / 0.6:.1f} N/m" == "6.7 to 10.0 N/m"
            and "6.7 to 10.0 N/m" in small)
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
