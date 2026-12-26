"""Check entry 03: track pressure, glass bending, brush forces, wear and figures.

Conditions are derived again from balance equations (sympy), the plate formula is
compared with our own Navier series, and every table and figure is recomputed.
This does not test the assumptions, for example a plate with small deflections.
"""
import csv
import math
import re
import sys
from pathlib import Path

import numpy as np
import sympy as sp

from report import Report

ROOT = Path(__file__).resolve().parents[2]
ENTRY = ROOT / "notebook/entry_03_contact_mechanics_and_abrasion.md"
G_ACC = 9.81
HEADER = "| Symbol | Meaning | Unit | Value or source |"
BETA, ALPHA = 0.958, 0.1805  # long side / short side = 2.0, simply supported, Poisson's ratio 0.3


def read_csv(name, skip=0):
    with open(ROOT / "data/raw" / name, encoding="utf-8-sig", newline="") as f:
        for _ in range(skip):
            f.readline()
        return {int(r["#"]): r for r in csv.DictReader(f)}


def table(entry, name):
    text = entry.split(f"<!-- {name} start -->")[1].split(f"<!-- {name} end -->")[0]
    return [[c.strip() for c in line.strip().strip("|").split("|")] for line in text.strip().splitlines()][2:]


def same(value, shown):
    """True if the shown text is the value rounded to the decimals shown."""
    decimals = len(shown.split(".")[1]) if "." in shown else 0
    return abs(value - float(shown)) <= 0.5 * 10 ** -decimals * 1.0001


def stress(load, t, radius, short, nu=0.3):
    """Highest flexural stress in Pa; needs radius >= t / 2."""
    assert radius >= t / 2
    return 3 * load / (2 * math.pi * t ** 2) * ((1 + nu) * math.log(2 * short / (math.pi * radius)) + BETA)


def navier(patches, a, b, nu=0.3, terms=500):
    """Largest 6 M (stress times t^2) and centre deflection times D, for patches (x, y, lx, ly, load)."""
    m = np.arange(1, terms)
    M, N = np.meshgrid(m, m, indexing="ij")
    al, be = M * np.pi / a, N * np.pi / b
    q = sum(16 * P / (np.pi ** 2 * M * N * lx * ly) * np.sin(al * x) * np.sin(be * y)
            * np.sin(al * lx / 2) * np.sin(be * ly / 2) for x, y, lx, ly, P in patches)
    w = q / (al ** 2 + be ** 2) ** 2
    xs, ys = np.linspace(a / 2 - 0.3, a / 2 + 0.3, 25), np.linspace(0.2, b - 0.2, 41)
    sx, sy = np.sin(np.outer(xs, m * np.pi / a)), np.sin(np.outer(ys, m * np.pi / b))
    moments = [sx @ (w * (u ** 2 + nu * v ** 2)) @ sy.T for u, v in ((al, be), (be, al))]
    centre = np.sin(m * np.pi / 2) @ w @ np.sin(m * np.pi / 2)
    return 6 * max(x.max() for x in moments), centre


def main():
    r = Report("Entry 03: contact mechanics and abrasion")
    entry = ENTRY.read_text(encoding="utf-8")
    plan = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8")
    entry02 = (ROOT / "notebook/entry_02_static_stability_on_inclined_surface.md").read_text(encoding="utf-8")
    decisions = (ROOT / "notebook/decisions.md").read_text(encoding="utf-8")
    site, catalogue = read_csv("mist_site_panel.csv", 1), read_csv("catalogue.csv")
    tilt = math.radians(float(site[42]["Value"]))
    sin, cos, tan = math.sin(tilt), math.cos(tilt), math.tan(tilt)
    masses = [float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]) for i in (1, 2, 6)]
    load_limit = float(site[23]["Value"])
    long, short, glass = (float(site[i]["Value"]) / 1000 for i in (7, 8, 13))

    # --- Step 1: tracks -------------------------------------------------------
    length, gauge, height = 0.4, 0.3, 0.1
    r.claim("example sizes are stated and marked assumed", all(
        re.search(rf"\| mm \| {v}, assumed \|", entry) for v in (400, 300, 100)))
    along, across = 1 + 6 * height * tan / length, 1 + 2 * height / gauge * tan
    r.close("highest pressure factor, along", along, 1.62, 0.005)
    r.close("lower track factor, across", across, 1.28, 0.005)
    r.close("upper bound for any heading", along * across, 2.07, 0.005)
    phi = np.linspace(0, np.pi / 2, 181)
    diagonal = (1 + (along - 1) * np.cos(phi)) * (1 + (across - 1) * np.sin(phi))
    r.claim("no heading exceeds the upper bound", diagonal.max() < along * across, f"worst heading {diagonal.max():.2f}")
    wrong = []
    areas = [m * G_ACC * cos * along / load_limit for m in masses]
    for m, area, row in zip(masses, areas, table(entry, "tracks")):
        normal = m * G_ACC * cos
        mean = normal / area
        values = [m, normal, area * 1e4, area / 2 / length * 1000, mean, mean * across, mean * along, mean * along * across]
        wrong += [(m, v, c) for v, c in zip(values, row) if not same(v, c)]
    r.claim("every value in the track table is right", not wrong, str(wrong or ""))
    longer = []
    for m in masses:  # width fixed at 50 mm: mean x (1 + 6 h tan / l) = 3600 is a quadratic in the length
        k = m * G_ACC * cos / (2 * 0.05 * load_limit)
        longer.append((k + math.sqrt(k * k + 4 * k * 6 * height * tan)) / 2)
    r.claim("tracks 50 mm wide need 290, 484 and 686 mm of length", [round(1000 * x) for x in longer] == [290, 484, 686]
            and "290, 484 and 686 mm" in entry and all(height * tan <= x / 6 for x in longer))
    r.claim("limiting case: on level glass the pressure is even", 1 + 6 * height * math.tan(0) / length == 1)
    whole = load_limit * long * short
    r.close("3600 Pa on a whole module, in N", whole, 9300, 5)
    r.close("20 kg robot as a share of that, in percent", 100 * masses[2] * G_ACC * cos / whole, 1.9, 0.05)

    # --- Step 2: glass ----------------------------------------------------------
    r.close("long side / short side is 2.0, as the coefficients need", long / short, 2.0, 0.01)
    side = 0.1  # a small square patch, compared with a circle through its equivalent radius
    series, _ = navier([(1.0, 0.5, side, side, 1.0)], 2.0, 1.0)
    # For a square patch the equivalent circle has the same mean of ln(r) as the square
    grid = (np.arange(400) + 0.5) / 400 * side / 2
    X, Y = np.meshgrid(grid, grid)
    radius = math.exp(np.log(np.hypot(X, Y)).mean() + 0.5)
    r.claim("Roark's formula agrees with our Navier series within 0.2 percent",
            abs(series / (stress(1.0, 0.001, radius, 1.0) * 0.001 ** 2) - 1) < 0.002,
            f"series {series:.4f}, formula {stress(1.0, 0.001, radius, 1.0) * 0.001 ** 2:.4f}")
    _, w = navier([(1.0, 0.5, 0.01, 0.01, 1.0)], 2.0, 1.0)
    r.close("deflection coefficient from the series", w * 12 * (1 - 0.3 ** 2), ALPHA, 0.0005)
    radii = [math.sqrt(a / 2 / math.pi) for a in areas]
    one_track, width = radii[2], areas[2] / 2 / length
    bound = stress(1.0, 0.002, one_track, short) * 0.002 ** 2
    strips = max(
        navier([(long / 2, short / 2 - 0.15, 0.4, width, 0.5), (long / 2, short / 2 + 0.15, 0.4, width, 0.5)], long, short)[0],
        navier([(long / 2 - 0.15, short / 2, width, 0.4, across / 2),
                (long / 2 + 0.15, short / 2, width, 0.4, 1 - across / 2)], long, short)[0])
    r.close("one circle against two track strips, ratio of stress", bound / strips, 1.4, 0.05)
    loads = [(m * G_ACC * cos, x) for m, x in zip(masses, radii)] + [(20 * G_ACC, 0.010), (35 * G_ACC, 0.030)]
    wrong, stresses = [], []
    for (P, rad), row in zip(loads, table(entry, "bending")):
        a = stress(P, glass, rad, short) / 1e6
        stresses.append((a, a / 2, stress(P, 2 * glass, rad, short) / 1e6))
        wrong += [(row[0], v, c) for v, c in zip((P, rad * 1000, *stresses[-1]), row[1:]) if not same(v, c)]
    r.claim("every value in the bending table is right", not wrong and len(stresses) == 5, str(wrong or ""))
    r.claim("one 4 mm plate has a quarter of the stress", all(abs(a / c - 4) < 1e-9 for a, _, c in stresses))
    r.close("one spot against a track, 20 kg", stresses[3][0] / stresses[2][0], 2.1, 0.05)
    r.claim("a knee gives more stress than any robot case", stresses[4][0] > max(x[0] for x in stresses[:4]))
    r.claim("a lower Poisson's ratio gives a lower stress", stress(1, 0.002, one_track, short, 0.22) < stress(1, 0.002, one_track, short))
    deflection = ALPHA * loads[2][0] * short ** 2 / (70e9 * 0.004 ** 3) * 1000
    r.close("deflection for 20 kg in case C, in mm", deflection, 9.4, 0.05)
    r.claim("this is more than twice the plate thickness, so the formula is outside its range", deflection > 2 * 4)
    # Even load: Navier series with a patch over the whole plate
    even = navier([(long / 2, short / 2, long, short, float(site[21]["Value"]) * long * short)], long, short)[0]
    r.claim("5400 Pa gives 1059 and 265 MPa in the same theory",
            abs(even / 0.002 ** 2 / 1e6 / 1059 - 1) < 0.005 and abs(even / 0.004 ** 2 / 1e6 / 265 - 1) < 0.005,
            f"{even / 0.002 ** 2 / 1e6:.0f} and {even / 0.004 ** 2 / 1e6:.0f} MPa")
    wrong = [(row[0], c) for row in table(entry, "strength")
             for v, c in zip((stresses[2][0], stresses[2][2], stresses[3][2]), row[3:]) if not same(v / float(row[2]), c)]
    r.claim("stress ratios are right", not wrong, str(wrong or ""))
    r.claim("glass type is still NULL in the site file", site[15]["Value"] == "NULL")

    # --- Step 3: brush -------------------------------------------------------------
    R, dl, x = sp.symbols("R delta x", positive=True)
    chord = sp.solve(sp.Eq(x ** 2 + (R - dl) ** 2, R ** 2), x)
    r.claim("contact width is the chord of the brush circle",
            any(sp.simplify((2 * c) ** 2 - 4 * (2 * R * dl - dl ** 2)) == 0 for c in chord))
    radius_b, depth, brush = 0.05, 0.005, 0.6
    strip = 2 * math.sqrt(2 * radius_b * depth - depth ** 2)
    speed = 2 * math.pi * radius_b * 360 / 60
    r.close("bristle speed at 360 rpm, in m/s", speed, 1.88, 0.006)
    wrong = []
    for pressure, row in zip((9.81, 49.05, 98.1, 1500), table(entry, "brush")):
        N = pressure * strip * brush
        F = 0.5 * N
        values = (pressure, N, N / brush, F, F * (radius_b - depth), F * speed)
        wrong += [(row[0], v, c) for v, c in zip(values, row[1:]) if not same(v, c)]
    r.claim("every value in the brush table is right", not wrong, str(wrong or ""))
    r.claim("limiting case: no interference gives no contact width", 2 * math.sqrt(2 * radius_b * 0 - 0) == 0)

    G, th, n, mt, mb = sp.symbols("G theta n mu_s mu_b", positive=True)
    Nb = sp.symbols("N_b", nonnegative=True)
    need = n * (G * sp.sin(th) - mb * Nb) / (G * sp.cos(th) - Nb)
    slope = sp.simplify(sp.diff(need, Nb) * (G * sp.cos(th) - Nb) ** 2 / (n * G))
    r.claim("pressing harder helps grip only if mu_b > tan(theta)",
            sp.simplify(slope - (sp.sin(th) - mb * sp.cos(th))) == 0)
    r.claim("limiting case: without a brush the need is n tan(theta), as in entry 02",
            sp.simplify(need.subs(Nb, 0) - n * sp.tan(th)) == 0)
    fault = sp.solve(sp.Eq(mt * (G * sp.cos(th) - Nb), n * (G * sp.sin(th) + mb * Nb)), Nb)[0]
    r.claim("fault case limit follows from the force balance",
            sp.simplify(fault - G * (mt * sp.cos(th) - n * sp.sin(th)) / (mt + n * mb)) == 0)
    hexagon = float(re.search(r"hexagon grooves [\d.]+/(\d\.\d+)", catalogue[16]["Why it matters for us"])[1])
    r.close("track friction used for the fault case", hexagon, 0.76, 1e-9)
    limit = sp.lambdify((G, th, n, mt, mb), fault, "math")
    wrong = [(m, c) for m, row in zip(masses, table(entry, "fault")) for u, c in zip((0.2, 0.4, 0.6, 0.8), row[1:])
             if not same(limit(m * G_ACC, tilt, 1.5, hexagon, u), c)]
    r.claim("every value in the fault table is right", not wrong, str(wrong or ""))
    r.claim("the microfibre examples stay inside for the lightest robot",
            98.1 * strip * brush < limit(masses[0] * G_ACC, tilt, 1.5, hexagon, 0.8))
    r.close("margin of entry 02 at N_b = 0, as a share of G", hexagon * cos / 1.5 - sin, 0.085, 0.0005)

    # --- Step 4: wear -----------------------------------------------------------------
    K, H, q, w_, vb, vr, p_ = sp.symbols("K H q w v_b v_r p", positive=True)
    per_area = K * (q / w_) * (vb * w_ / vr) / H  # Archard per area: K p s / H, one pass
    r.claim("contact width drops out of the wear per pass", w_ not in sp.simplify(per_area).free_symbols
            and sp.simplify(per_area - K / H * q * vb / vr) == 0)
    r.close("speed ratio", speed / 0.2, 9.4, 0.05)
    r.close("passes per second of standing still", 0.2 / strip, 4.6, 0.05)
    r.close("sliding distance in one pass, in mm", strip * speed / 0.2 * 1000, 411, 0.5)
    r.close("skid of 1 mm at the mean pressure of our example tracks, in Pa m", load_limit / along * 0.001, 2.2, 0.05)
    r.close("skid that costs one gentle brush pass, in mm", 9.81 * strip * speed / 0.2 / (load_limit / along * 0.001), 2, 0.25)
    r.close("one gentle brush pass, in Pa m", 9.81 * strip * speed / 0.2, 4.0, 0.05)
    days = [int(d) for d in re.findall(r"\d+", site[57]["Value"])]
    passes = [25 * 365.25 / d for d in days]
    r.claim("4 to 6 days give 1520 to 2280 cleanings in 25 years, and up to 4560 passes where lanes overlap",
            days == [4, 6] and abs(passes[0] - 2280) < 5 and abs(passes[1] - 1520) < 5
            and "3040 to 4560 passes" in entry and 4600 >= 2 * passes[0], str([round(p) for p in passes]))

    # --- Step 5, decision Q9 and test plan ------------------------------------------------
    limits = table(entry, "limits")
    r.claim("all limits are numbered, L1 to L7 are proposed and L8 is addressed by Q10",
            [x[0] for x in limits] == [f"L{i}" for i in range(1, 9)] and all(x[-1] == "proposed" for x in limits[:7])
            and limits[7][-1] == "addressed by Q10, to be confirmed in test 2")
    q9, q10 = decisions.split("### Q9.")[1].split("### Q10.")
    r.claim("Q10 is marked proposed and names what it replaces",
            "**proposed**" in q10 and "replaces the motor-reversal consequence of Q9" in q10 and "motor keeps one direction" in q10)
    r.claim("entries 02 and 03 follow Q10 and no longer ask the motor to reverse", all(
        "Q10" in x and "motor keeps one direction" in x and not re.search("motor must reverse|slow to reverse", x)
        for x in (entry, entry02)))
    r.claim("test 2 has a grit check that can confirm L8", "Grit check for L8" in plan and "L8 is confirmed if" in plan)
    q12 = decisions.split("### Q12.")[1].split("### Q13.")[0]
    q14 = decisions.split("### Q14.")[1].split("### Q15.")[0]
    r.claim("L1 forbids every turn and a dragged brush, as Q12 and Q14 say", "never turn on the glass, at any friction (Q14)" in limits[0][1]
            and "(Q12)" in limits[0][1] and "clean or wet" not in limits[0][1] and "**never turn on the glass**" in q14 and "lifted off the glass" in q12)
    r.claim("0.76 is used only for tracks at or below 4316 Pa", load_limit <= 4316 and "4316 Pa" in entry)
    r.claim("Q9 is marked proposed and names what it replaces", "**proposed**" in q9 and "replaces the brush-sign part of Q8" in q9)
    for share, shown in ((-0.05, "0.540"), (-0.1, "0.459"), (0.1, "0.784")):
        r.claim(f"Q9 quotes the right need for F_b = {share:g} G", same(1.5 * (sin + share) / cos, shown) and shown in q9)
    r.claim("the test plan holds the four tests", all(f"## Test {i}:" in plan for i in (1, 2, 3, 4)))
    r.claim("the slide test moved: entry 02 links to it and no longer holds the steps",
            "docs/test_plan.md" in entry02 and "Raise the frame slowly" in plan and "Raise the frame slowly" not in entry02)
    r.claim("slide test numbers agree in both places",
            all(x in plan and x in entry02 for x in ("0.50, 0.99 and 1.98 kg", "0.621", "1800, 3600 and 7200 Pa")))
    r.claim("brush test: 12 settings and 60 readings per brush", 3 * 2 * 2 == 12 and "= 12 settings" in plan and "60 readings" in plan)
    r.claim("the test covers 25 years at one cleaning every 4 days", 4600 >= 2 * passes[0] and "4600 passes" in plan and "2300 passes" not in entry)
    r.claim("the grip threshold in the test plan is tan(theta)", same(tan, "0.414") and "**0.414**" in plan)

    # --- Figures ----------------------------------------------------------------------------
    with open(ROOT / "data/processed/entry_03_plot_data.csv", encoding="utf-8", newline="") as f:
        points = [(p["figure"], p["curve"], float(p["x"]), float(p["y"])) for p in csv.DictReader(f)]
    worst = {}
    for figure, curve, x_, y in points:
        if figure == "pressure_vs_area_kPa":
            expected = float(curve.split()[0]) * G_ACC * cos / (x_ * 1e-4) / 1000 * (along if "peak" in curve else 1)
        elif figure == "brush_force":
            expected = float(curve.split()[1]) * x_
        else:  # on the margin, the available friction equals 1.5 times the need
            weight = float(curve.split()[0]) * G_ACC
            expected = y + hexagon * (weight * cos - x_) - 1.5 * (weight * sin + y)
        worst.setdefault(figure, []).append(abs(expected - y))
    r.claim("all three data sets of the figures are present", len(worst) == 3, str(sorted(worst)))
    for figure, errors in worst.items():
        r.claim(f"plotted data of {figure} follow the equations", max(errors) < 2e-3, f"{len(errors)} points")
    images = re.findall(r"!\[.+?\]\((.+?)\)", entry)
    r.claim("both figures exist", len(images) == 2 and all((ENTRY.parent / i).is_file() for i in images))

    # --- Writing rules a script can test --------------------------------------------------------
    r.claim("no em or en dashes in the entry and the test plan", not re.search("[\u2012-\u2015\u2212]", entry + plan))
    r.claim("formulas avoid the thin space that GitHub shows as a comma", "\\," not in entry + plan)
    r.claim("entry ends with its commitments section, then references", re.findall(r"^## (.+)", entry, re.M)[-2:]
            == ["What this entry commits us to, and what is still open", "References"])
    parts = re.split(r"^\$\$[^\n]+\$\$$", entry, flags=re.M)[1:]
    r.claim("every equation, or group of them, is followed by a symbol table",
            bool(parts) and HEADER in parts[-1] and all(len(p.split(HEADER)[0].strip()) < 220 for p in parts),
            f"{len(parts)} equations")
    cited, listed = (set(re.findall(r"\[(R\d)\]", x)) for x in entry.split("## References"))
    r.claim("every reference is cited and listed", cited == listed, str(sorted(listed)))
    # Revision note of 2026-12-25 (history, replaced by Q30): tracks of the old 3D model (Q23), with the method of Step 1.
    # The highest pressure comes from the moment about the middle of the track, not from the formula.
    robot, centre = 15.27 * G_ACC, 0.072

    def tracks25(deg, length_, width_, weight=robot):
        """Mean and highest pressure in Pa of two tracks, sizes in m."""
        a_ = math.radians(deg)
        section = 2 * width_ * length_ ** 2 / 6
        mean_ = weight * math.cos(a_) / (2 * width_ * length_)
        return mean_, mean_ + weight * math.sin(a_) * centre / section

    wrong = []
    for row in table(entry, "proto"):
        deg = float(row[0])
        mean_, top = tracks25(deg, 0.300, 0.060)
        need = 360 * top / load_limit
        need400 = 2 * 400 * 10 * tracks25(deg, 0.400, 0.010)[1] / load_limit / 100
        want = (mean_, top, need, need * 100 / 2 / 300, need400)
        wrong += [(deg, round(v, 1), x) for v, x in zip(want, row[1:], strict=True) if abs(v - float(x)) > 0.51]
    r.claim("prototype track table: pressures and areas by the method of Step 1", not wrong, str(wrong or ""))
    s25, c25 = math.sin(math.radians(25)), math.cos(math.radians(25))
    lower = robot * (c25 / 2 + centre * s25 / 0.590) / (0.070 * 0.220)
    r.claim("crossed tracks of the prototype: 4864 Pa level, 4910 Pa for the lower one, 420 cm2 needed", round(robot / (2 * 0.070 * 0.220)) == 4864
            and round(lower) == 4910 and round(308 * lower / load_limit) == 420 and all(x in entry for x in ("is 4864 Pa", "carries 4910 Pa", "about 420 cm²")))
    q15, q25 = (decisions.split(f"### Q{i}.")[1].split("\n### ")[0] for i in (15, 25))
    light = 360 * tracks25(25, 0.300, 0.060, 15 * G_ACC)[1] / load_limit
    r.claim("Q15 and Q25 quote these areas as an open problem", "OPEN PROBLEM" in q15 and "**630 cm²** instead of 360" in q15 and "about 420 cm²" in q15
            and round(light) == 619 and "619 cm²" in q15 and "619 cm²" in q25 and "NOT met" in q25)
    spread = [round(360 * (tracks25(25, 0.300, 0.060)[0] + (tracks25(25, 0.300, 0.060)[1] - tracks25(25, 0.300, 0.060)[0]) * x / 72) / load_limit) for x in (62, 82)]
    r.claim("a centre of mass 10 mm lower or higher gives 595 to 666 cm2, and 360 cm2 carry 8.7 kg", spread == [595, 666]
            and f"{15.27 * load_limit / tracks25(25, 0.300, 0.060)[1]:.1f}" == "8.7" and all("595 to 666 cm²" in x and "8.7 kg" in x for x in (entry, q15)))
    longer = tracks25(25, 0.450, 0.065)[1]
    r.claim("proposed tracks of 2 x 65 x 450 mm: 585 cm2, 3360 Pa, up to 16.4 kg at 25 deg", 2 * 65 * 450 / 100 == 585 and round(longer) == 3360
            and f"{15.27 * load_limit / longer:.1f}" == "16.4" and all(all(v in x for v in ("585 cm²", "3360 Pa", "16.4 kg")) for x in (entry, q15)))

    # Revision note of 2026-12-27: smaller prototype (Q30). Lengths in m. The centre of mass is up_ uphill of the middle.
    small, q30 = entry.split("## Revision note, 2026-12-27")[1].split("## Revision note, 2026-12-25")[0], decisions.split("### Q30.")[1]
    mass, high, lifted, uphill, apart = 12.85, 0.078, 0.0865, 0.015, 0.240

    def main_peak(deg, up_):
        a_ = math.radians(deg)
        moment = mass * G_ACC * (math.sin(a_) * high - math.cos(a_) * up_)
        return mass * G_ACC * math.cos(a_) / (2 * 0.070 * 0.350) + abs(moment) / (2 * 0.070 * 0.350 ** 2 / 6)

    def lower_crossed(up_, kg=mass):
        return kg * G_ACC * (c25 / 2 + (s25 * lifted - c25 * up_) / apart) / (0.102 * 0.190)

    wrong = []
    for row in table(small, "small"):
        deg = float(row[0])
        want = (mass * G_ACC * math.cos(math.radians(deg)) / 0.049, main_peak(deg, 0), main_peak(deg, uphill))
        wrong += [(deg, round(v, 1), x) for v, x in zip(want, row[1:], strict=True) if abs(v - float(x)) > 0.51]
    r.claim("smaller prototype: track table by the method of Step 1", not wrong and len(table(small, "small")) == 4, str(wrong or ""))
    r.claim("smaller prototype: main tracks 3190 Pa with the centre 15 mm uphill, 3780 Pa without", abs(main_peak(25, uphill) - 3190) < 10
            and abs(main_peak(25, 0) - 3780) < 10 and 3190 < load_limit < 3780 and all("3190 Pa" in x and "3780 Pa" in x for x in (small, q30)))
    r.claim("smaller prototype: lower crossed track 3570 Pa, and 3940 Pa with the centre in the middle", abs(lower_crossed(uphill) - 3570) < 5
            and abs(lower_crossed(0) - 3940) < 5 and all("3570" in x and "3940 Pa" in x for x in (small, q30)))
    most = mass * load_limit / lower_crossed(uphill)
    r.claim("smaller prototype: crossed tracks reach the limit at 12.96 kg, and 1 kg more gives 3850 Pa", f"{most:.2f} {most - mass:.2f}" == "12.96 0.11"
            and abs(lower_crossed(uphill, mass + 1) - 3850) < 5 and all("12.96 kg" in x and "0.11 kg" in x for x in (small, q30)) and "3850 Pa" in q30
            and f"{mass * load_limit / main_peak(25, uphill):.1f}" == "14.5" and "14.5 kg" in small)
    r.claim("Q30 has the new sizes and names the models it replaces", all(x in q30 for x in ("17.45 kg", "15.27", "**12.85**", "**937 x 651 x 238**",
            "**600 long, 90 diameter**", "**2 x 70 x 350**", "**2 x 102 x 190**", "**4**, two per module")))
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
