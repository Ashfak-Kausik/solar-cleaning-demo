"""Check entry 06: simulation results, mass sums, downforce, areas, fits, fan power, comparison.

Coverage and paths are worked out a second time as exact rectangles and sums (with the
functions of check 05). Forces and areas are worked out here from the equations of entry 02.
"""
import csv
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "notebook/figures"))

import make_entry_06_figures as model
from check_05_coverage_and_kinematics import BF, EB, GX, GY, ME, WB, covered, lanes, read_csv, same, table
from make_entry_05_figures import Block, slope_lanes
from report import Report

ENTRY = ROOT / "notebook/entry_06_candidate_concepts.md"
LT, G_ACC, N_SAFE, P, HC, SPEED = 400, 9.81, 1.5, 3600, 0.1, 200
MU = (0.65, 0.70, 0.76)
SIZES = {"A": (600, 300), "B": (1185, 800), "C": (600, 300)}  # brush, gauge
BASE = {"A": (7, 27), "B": (6.2, 20), "C": (7, 27)}
CATALOGUE = {"A": (11, 7), "B": (1, 6), "C": (11, 7)}
PARTS = {"A": (4, 1), "B": (3, 2), "C": (1, 1)}  # motors, brush lifts


def push(mu, tilt, a=0.0):
    t = math.radians(tilt)
    return max(0, N_SAFE * (math.sin(t) + a / G_ACC) / mu - math.cos(t))


def tracks(m, tilt, share=0.0):
    t = math.radians(tilt)
    return 1e4 * m * G_ACC / P * (math.cos(t) + share + 6 * HC * math.sin(t) / (LT / 1000))


def values(text):
    return [x.strip() for x in text.split(",")]


def exact(key, W, L, gx, gy):
    """Coverage and path from rectangles and sums. Rectangles: x0, x1, y0, y1."""
    lb = SIZES[key][0]
    B, S = 2 * W + gx, 2 * L + gy
    low, high, xs = LT / 2 + EB, S - ME - LT / 2, lanes(B, lb)
    stroke, n = high - low, len(xs)
    lane = [(x - lb / 2, x + lb / 2, low - EB - LT / 2 - WB / 2, high - EB - LT / 2 + WB / 2) for x in xs]
    path = (2 * n - 1) * stroke + 2 * (xs[-1] - xs[0])
    if key == "A":  # side brushes from the first to the last lane, over the length of the robot
        extra = [(xs[0] + s * lb / 2 - WB / 2, xs[-1] + s * lb / 2 + WB / 2, high - LT / 2 - EB, S) for s in (-1, 1)]
    elif key == "B":  # the top-edge brush from above the upper edge down to the lanes
        extra = [(x - lb / 2, x + lb / 2, S - 2 * EB - LT - ME, S) for x in xs]
    else:
        left, right = LT / 2 + EB, B - ME - LT / 2
        extra = [(left - LT / 2 - EB, right - LT / 2 - EB, S - lb, S), (right - LT - EB, right + LT / 2 + EB, S - lb, S)]
        path = (2 * n - 1) * stroke + xs[-1] - xs[0]  # lanes, one way across at the top
        path += 2 * (high - (S - lb / 2)) + 2 * (right - xs[-1]) + 2 * (right - left)  # top pass, there and back
        path += 2 * (3 * (LT / 2 + EB) - ME / 2 - left) + right - left  # lower edge: first position, then all the way
    return covered(lane, W, L, gap=gy) if gx == GX else None, covered_any(lane + extra, W, L, gx, gy), path, n


def covered_any(rects, W, L, gx, gy):
    """covered() of check 05 for any row gap: move the second column so that the gap becomes 50.8 mm."""
    if gx == GX:
        return covered(rects, W, L, gap=gy)
    total = 0
    for column in (0, W + gx):  # each module column alone, cut out and placed twice
        part = [(max(a, column) - column, min(b, column + W) - column, c, d) for a, b, c, d in rects if min(b, column + W) > max(a, column)]
        total += covered(part + [(a + W + GX, b + W + GX, c, d) for a, b, c, d in part], W, L, gap=gy)
    return total / 2


def main():
    r = Report("check_06_candidate_concepts")
    entry = ENTRY.read_text(encoding="utf-8")
    catalogue, site = read_csv("catalogue.csv"), read_csv("mist_site_panel.csv", 1)
    W, L = float(site[8]["Value"]), float(site[7]["Value"])
    saved = {x["concept"]: x for x in csv.DictReader(open(ROOT / "data/processed/entry_06_concepts.csv", encoding="utf-8"))}
    t = math.radians

    # Step 1
    r.claim("the overlaps are 170.3 and 51.2 mm", all(
        same(lanes(2 * W + GX, b)[0] + b - lanes(2 * W + GX, b)[1], s) and s in entry for b, s in ((600, "170.3"), (1185, "51.2"))))
    side = Block(W, L, GX, brush=1185, gauge=800)
    slope_lanes(side, "top", side=True)
    narrow = Block(1000, 1700, 0, 0, brush=1185, gauge=800)
    slope_lanes(narrow, "top", side=True)
    r.claim("side brushes would give B 100% here, but only 97.6% on 1000 x 1700 mm modules without gaps",
            side.coverage() == 1 and same(100 * narrow.coverage(), "97.6") and "97.6%" in entry)

    # Step 2: simulation again, against the saved file, the table and an exact calculation
    rows = {x[0]: x for x in table(entry, "simulation")}
    runs = {}
    for key in "ABC":
        block, path, n, changes, degrees = model.run(key, (W, L, GX))
        runs[key], row = path / SPEED, rows[key]
        only, whole, sums, count = exact(key, W, L, GX, GY)
        r.claim(f"{key}: grid and exact calculation agree on coverage, {row[5]} by the lanes and {row[6]} in all",
                same(100 * only, row[5][:-1]) and same(100 * whole, row[6][:-1]) and abs(block.coverage() - whole) < 0.001)
        r.claim(f"{key}: path {row[7]} m and driving time {row[8]} s, also by a separate sum",
                same(path / 1000, row[7]) and same(path / SPEED, row[8]) and abs(path - sums) < 1, f"{path:.0f} and {sums:.0f} mm")
        r.claim(f"{key}: lanes, changes, angles, share rolled on and the saved file match the simulation",
                [n, changes, degrees, 0] == [int(v) for v in row[1:5]] and count == n and same(100 * block.rolled_dirty(), row[9][:-1])
                and abs(float(saved[key]["path_mm"]) - path) < 0.1 and abs(float(saved[key]["rolled_before_brushing"]) - block.rolled_dirty()) < 1e-4)
        r.claim(f"{key}: the tracks never change heading on the glass", int(saved[key]["turn_on_glass_deg"]) == 0 and (degrees == 0 or key == "C"))
    r.claim("C turns 13 times: 5 half turns or quarter turns at the edges, 8 quarter turns at the lane changes",
            int(rows["C"][3]) == 90 + 180 + 90 + 8 * 90 + 90 + 180 and int(rows["C"][2]) == 3 + 8 + 2)
    r.claim("B drives 64% less than A", same(100 * (1 - runs["B"] / runs["A"]), "64"))
    stroke = 2 * L + GY - ME - LT - EB
    r.claim("the heading limits are 2.4 and 0.7 deg, and 2.2 deg for a brush of 1235 mm",
            all(same(math.degrees(math.asin(o / stroke)), s) for o, s in ((170.3, "2.4"), (51.2, "0.7"), (2 * 1235 - 2 * W - GX, "2.2")))
            and "151.2 mm of overlap and 2.2 deg" in entry)

    # Step 3
    mass = {}
    r.claim("the class robots have the masses of the catalogue", all(
        float(re.match(r"[\d.]+", catalogue[c]["Mass (kg)"])[0]) == b for k in BASE for c, b in zip(CATALOGUE[k], BASE[k])))
    for row in table(entry, "mass"):
        key, base = row[0][0], float(row[1])
        motors, lifts, act, fans = map(int, row[2:6])
        m = base + 0.205 * motors + 0.095 * (lifts + act) + 0.24 * fans
        mass.setdefault(key, []).append(m)
        force = m * G_ACC * push(0.65, 30)
        r.claim(f"mass table, {row[0]}: {row[6]} kg, and the actuators and fans can carry the load",
                same(m, row[6]) and base in BASE[key] and (motors, lifts) == PARTS[key] and 50 * act >= m * G_ACC > 50 * (act - 1)
                and fans == max(2, math.ceil(force / (2.52 * G_ACC))))
    pairs = [(k, m) for k in "ABC" for m in mass[k]]
    r.claim("the figure uses the same masses", all(abs(a - b) < 1e-6 for k in "ABC" for a, b in zip(mass[k], model.mass_range(model.CONCEPTS[k]))))

    def rows_match(name, compute):
        return all(row[0] == k and same(m, row[1]) and compute(m, row[2:], k) for (k, m), row in zip(pairs, table(entry, name), strict=True))

    cases = ((22.5, 0), (22.5, 0.48), (30, 0), (30, 0.48))
    r.claim("downforce table", rows_match("downforce", lambda m, c, k: all(
        same(m * G_ACC * push(mu, tilt, a), s) for (tilt, a), cell in zip(cases, c) for mu, s in zip(MU, values(cell), strict=True))))
    r.claim("track area table", rows_match("tracks", lambda m, c, k: same(tracks(m, 22.5), c[0]) and same(tracks(m + 5.2, 22.5), c[2]) and all(
        same(tracks(m, 30, push(mu, 30)), s) for mu, s in zip(MU, values(c[1]), strict=True))))
    share = [100 * 5.2 / mass[k][0] for k in "ABC"]
    r.claim("the smallest wash adds 61 to 68 percent", same(min(share), "61") and same(max(share), "68"))

    down = push(0.65, 30)

    def crossed(m):
        return m * G_ACC / P * ((math.cos(t(30)) + down) / 2 + HC * math.sin(t(30)) / 0.3) * 1e6  # mm2

    def edge(m, d, tilt=30, share=down):  # Pa, d in m
        return 4 * m * G_ACC / (math.pi * d * d) * (math.cos(t(tilt)) + share + 8 * HC * math.sin(t(tilt)) / d)

    whole = 8 * HC * math.sin(t(30)) / (math.cos(t(30)) + down) * 1000

    def fits(m, c, k):
        free = SIZES[k][1] - tracks(m, 30, down) * 100 / (2 * LT)
        numbers = [float(v) for v in re.findall(r"\d+", c[1])]
        if k == "C":
            d = numbers[0]
            right = d >= whole - 0.5 and (edge(m, d / 1000) <= P * 1.005) and (d <= whole + 0.5 or edge(m, d / 1000 - 0.001) > P)
            return same(free, c[0]) and right and c[2] == ("yes" if d <= free else "**no**")
        width = crossed(m) / free
        return same(free, c[0]) and same(width, str(int(numbers[1]))) and c[2] == ("yes" if width <= 300 else "**no**")

    r.claim("fit table: free width, crossed tracks, plate, and whether they fit", rows_match("fit", fits))
    m15 = next(m / 100 for m in range(500, 4000) if crossed(m / 100) / (300 - tracks(m / 100, 30, down) / 8) >= 150)
    r.claim("the crossed tracks of A become 150 mm wide at about 15 kg", same(m15, "15"), f"{m15:.1f} kg")
    widest = [600 - 100 - tracks(m, 30, down) / 8 for m in mass["C"]]
    r.claim("C with the widest gauge fits at the light end only", same(widest[0], "448") and widest[0] - tracks(mass["C"][0], 30, down) / 8 > 347
            and widest[1] - tracks(mass["C"][1], 30, down) / 8 < 452)
    r.claim("the middle lane lies on the row gap; it can move 120 mm but the plate needs about 200",
            abs(lanes(2 * W + GX)[2] - (W + GX / 2)) < 1e-6 and same(170.3 - 50, "120") and 195 < 331 / 2 + GX / 2 + BF < 205)
    limit = [m * G_ACC * (0.76 * math.cos(t(22.5)) - N_SAFE * math.sin(t(22.5))) / (0.76 + N_SAFE * 0.5) / (SIZES[k][0] / 1000)
             for k, m in ((k, mass[k][0]) for k in "ABC")]
    r.claim("L3 allows 11.9, 5.4 and 11.1 N per metre", all(same(v, s) for v, s in zip(limit, ("11.9", "5.4", "11.1")))
            and "11.9 N per metre on the lightest A, 5.4 on the lightest B and 11.1 on the lightest C" in entry)
    limits = {row[0][:2]: row for row in table(entry, "limits")}
    r.claim("all eight limits are judged, and L4 follows the fit table", sorted(limits) == [f"L{i}" for i in range(1, 9)]
            and "fails" in limits["L4"][1] and limits["L4"][2] == "meets" and "fails" in limits["L4"][3])

    # Step 4
    def fans(m, c, k):
        n, forces = int(c[0]), [m * G_ACC * push(mu, 30) for mu in MU]
        power = [n * 1600 * (f / n / (2.52 * G_ACC)) ** 1.5 for f in forces]
        return n == max(2, math.ceil(forces[0] / (2.52 * G_ACC))) and all(same(p, s) for p, s in zip(power, values(c[1]), strict=True)) and all(
            same(p * runs[k] / 3600, s) for p, s in zip(power, values(c[2]), strict=True))

    r.claim("fan table: number, power and energy", rows_match("fans", fans))
    r.claim("friction 0.76 instead of 0.65 takes away 73% of the fan power", same(100 * (1 - (push(0.76, 30) / down) ** 1.5), "73"))
    r.claim("suction needs 1.7 kPa for the heaviest A, over 0.05 m2", same(mass["A"][1] * G_ACC * down / 0.05 / 1000, "1.7"))

    # Step 4, sources of downforce
    bench = {15: ((830, 79.92), (1150, 130.98), (1430, 173.16), (1690, 224.22), (1920, 264.18), (1250, 126.54), (1630, 202.02), (1950, 266.4), (2370, 350.76), (2620, 415.14)),
             16: ((950, 95.46), (1420, 155.4), (1750, 213.12), (2060, 277.5), (2390, 326.34), (1410, 142.08), (1920, 244.2), (2380, 324.12), (2790, 424.02), (3020, 499.5)),
             17: ((1050, 104.34), (1580, 177.6), (1970, 237.54), (2300, 319.68), (2600, 377.4), (1530, 168.72), (2180, 284.16), (2550, 370.74), (3360, 570.54))}
    share = [(g * G_ACC / 1000) ** 1.5 / math.sqrt(2 * 1.225 * math.pi * (d * 0.0254) ** 2 / 4) / w for d, rows_ in bench.items() for g, w in rows_]
    r.claim("the maker's table [C14] gives 0.53 to 0.64 of the ideal power", same(min(share), "0.53") and same(max(share), "0.64"), f"{min(share):.3f} to {max(share):.3f}")

    def rotors(m, c, k):
        forces = [m * G_ACC * push(mu, 30) for mu in MU]
        small = {(x[0], x[1]): x[3] for x in table(entry, "fans")}[(k, f"{m:.1f}")]
        return c[0] == small and all(same(2 * (f / 2) ** 1.5 / math.sqrt(2 * 1.225 * math.pi * d * d / 4) / 0.53, s)
                                     for d, cell in zip((0.2, 0.3, 0.4), c[1:], strict=True) for f, s in zip(forces, values(cell), strict=True))

    r.claim("propeller table, for A and B", all(row[0] == k and same(m, row[1]) and rotors(m, row[2:], k) for (k, m), row in zip(pairs[:4], table(entry, "rotors"), strict=True)))
    held = mass["B"][1] * G_ACC * down / 0.05
    r.claim("two of four chambers lost: 1.2 kPa becomes 2.5 kPa, and an open one lets in 388 L/s", math.ceil(50.8 / 62.5) + 1 == 2 and same(held / 1000, "1.2")
            and same(2 * held, "2485") and same(0.6 * 0.0508 * 0.2 * math.sqrt(2 * 2 * held / 1.225) * 1000, "388") and same(388 / 180, "2"))
    r.claim("one block with B costs 5 to 73 Wh, and dry hexagon tread leaves 1 to 4 N", same(min(float(values(x[4])[2]) for x in table(entry, "fans") if x[0] == "B"), "5")
            and "| 73, 44, 20 |" in entry and same(mass["B"][0] * G_ACC * push(0.85, 30), "1") and same(mass["B"][1] * G_ACC * push(0.85, 30), "4"))

    # Step 5
    ends = [(1700, 1000, 0), (1700, 1000, 60), (2400, 1310, 0), (2400, 1310, 60)]
    ok = True
    for (length, width, gap), row in zip(ends, table(entry, "adapt"), strict=True):
        ok &= row[0] == f"{length} x {width}" and row[1] == str(gap)
        for key, cell in zip("ABC", row[2:]):
            _, share, path, n = exact(key, width, length, gap, gap)
            count, seconds, percent = re.findall(r"\d+", cell)
            ok &= int(count) == n and same(path / SPEED, seconds) and same(100 * share, percent) and abs(
                model.run(key, (width, length, gap), gap)[0].coverage() - share) < 0.002
    r.claim("adaptability table, by the grid and by the exact calculation", ok)
    r.claim("B: two lanes reach 2320 mm, 1.2 mm more than the block; 1310 mm modules need a brush of 1365 mm",
            2 * 1185 - 50 == 2320 and same(2320 - 2 * W - GX, "1.2") and (2 * 1310 + 60 + 50) / 2 == 1365)

    # Steps 6 and 7
    r.claim("shares of the 30 kg payload", all(same(m / 0.3, s) for m, s in ((mass["A"][0], "29"), (15, "50"), (mass["B"][0], "26"),
            (mass["B"][1], "73"), (mass["C"][0], "27"), (mass["C"][1], "96"))) and "29 to 50% | 26 to 73% | 27 to 96%" in entry)
    compare = {row[0]: [c.replace("*", "") for c in row[1:]] for row in table(entry, "comparison")}

    def span(name, low_high):
        return all(all(same(v, s) for v, s in zip(low_high(k), re.findall(r"[\d.]+", cell)[:2], strict=True)) for k, cell in zip("ABC", compare[name]))

    r.claim("comparison: mass", span("Mass, estimate (kg)", lambda k: mass[k]))
    for mu in MU:
        r.claim(f"comparison: downforce at 30 deg, friction {mu:.2f}",
                span(f"Downforce at 30 deg, friction {mu:.2f} (N)", lambda k: [m * G_ACC * push(mu, 30) for m in mass[k]]))
    r.claim("comparison: track areas", span("Track area at 22.5 deg (cm²)", lambda k: [tracks(m, 22.5) for m in mass[k]])
            and span("Track area at 30 deg, friction 0.70 (cm²)", lambda k: [tracks(m, 30, push(0.7, 30)) for m in mass[k]]))
    energy = {(x[0], x[1]): values(x[4])[1] for x in table(entry, "fans")}
    r.claim("comparison: fan energy", all([v for (k, _), v in energy.items() if k == key] == re.findall(r"\d+", cell)
            for key, cell in zip("ABC", compare["Fan energy at 30 deg, friction 0.70 (Wh)"])))
    twice = [100 * (n - 1) * o / (2 * W + GX) for n, o in ((5, 170.3), (2, 51.2), (5, 170.3))]
    r.claim("comparison: lanes, changes, time, share rolled on and double brushing", all(
        compare["Lanes / changes of mechanism"][i] == f"{rows[k][1]} / {rows[k][2]}" and compare["Driving time (s)"][i] == rows[k][8]
        and compare["Rolled on before it was brushed"][i] == rows[k][9] and same(twice[i], compare["Glass brushed twice, by lane overlap"][i][:-1])
        for i, k in enumerate("ABC")))
    decisions = (ROOT / "notebook/decisions.md").read_text(encoding="utf-8")
    q21 = decisions.split("### Q21.")[1].split("\n### ")[0]
    r.claim("Q21 is proposed, puts B first and A second, and quotes this entry", "Status: **proposed**" in q21 and "**B first:**" in q21
            and "**A second:**" in q21 and all(x in q21 for x in ("72 s", "198 s", "about 15 kg", "0.7 deg")))
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
