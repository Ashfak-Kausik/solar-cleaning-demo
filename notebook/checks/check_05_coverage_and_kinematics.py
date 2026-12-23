"""Check entry 05: coverage, paths, times, turn sliding, wear per turn, stopping distance.

Coverage is worked out here a second time, exactly, as a union of rectangles, and
compared with the grid simulation of figures/make_entry_05_figures.py. The share of
glass that is rolled on before it is brushed is worked out from random points.
"""
import csv
import math
import re
import sys
from pathlib import Path

import numpy as np
import sympy as sp

from check_03_contact_mechanics_and_abrasion import HEADER, read_csv, same, table
from report import Report

ROOT = Path(__file__).resolve().parents[2]
ENTRY = ROOT / "notebook/entry_05_coverage_and_kinematics.md"
LB, WB, LT, WT, BT, EB, ME, OMIN = 600, 2 * math.sqrt(2 * 50 * 5 - 25), 400, 50, 300, 100, 50, 50
GX, GY, SPEED, G_ACC = 50.8, 20, 200, 9.81


def lanes(size, brush=LB, overlap=OMIN):
    if brush >= size:
        return [size / 2]
    n = math.ceil((size - overlap) / (brush - overlap) - 1e-9)
    return [brush / 2 + i * (size - brush) / (n - 1) for i in range(n)]


def covered(rects, W, L):
    """Exact share of the four glass panes inside a union of rectangles (x0, x1, y0, y1)."""
    panes = [(x, x + W, y, y + L) for x in (0, W + GX) for y in (0, L + GY)]
    xs, ys = (np.unique([v for q in rects + panes for v in q[i:i + 2]]) for i in (0, 2))
    mx, my = (xs[1:] + xs[:-1]) / 2, (ys[1:] + ys[:-1]) / 2
    area = np.outer(np.diff(ys), np.diff(xs))
    inside = lambda group: np.any([np.outer((my > c) & (my < d), (mx > a) & (mx < b)) for a, b, c, d in group], axis=0)
    glass = inside(panes)
    return (area * (inside(rects) & glass)).sum() / area[glass].sum()


def rolled_first(way, points):
    """Share of points where a track comes before the brush. way: list of (x, y, brush on) corners."""
    first_track, first_brush = np.full(len(points), np.inf), np.full(len(points), np.inf)
    clock = 0
    for (x0, y0, _), (x1, y1, on) in zip(way, way[1:]):
        steps = int(max(abs(x1 - x0), abs(y1 - y0)) / 4) + 1
        for a in np.linspace(0, 1, steps):
            dx, dy = points[:, 0] - x0 - a * (x1 - x0), points[:, 1] - y0 - a * (y1 - y0)
            clock += 1
            track = (np.abs(np.abs(dx) - BT / 2) < WT / 2) & (np.abs(dy) < LT / 2)
            first_track[track] = np.minimum(first_track[track], clock)
            if on:
                brush = (np.abs(dx) < LB / 2) & (np.abs(dy + LT / 2 + EB) < WB / 2)
                first_brush[brush] = np.minimum(first_brush[brush], clock)
    return np.mean(first_track < first_brush)


def main():
    r = Report("Entry 05: coverage and kinematics")
    entry = ENTRY.read_text(encoding="utf-8")
    body, references = entry.split("## References")
    entry02 = (ROOT / "notebook/entry_02_static_stability_on_inclined_surface.md").read_text(encoding="utf-8")
    decisions = (ROOT / "notebook/decisions.md").read_text(encoding="utf-8")
    site, catalogue = read_csv("mist_site_panel.csv", 1), read_csv("catalogue.csv")
    L, W = float(site[7]["Value"]), float(site[8]["Value"])
    B, S = 2 * W + GX, 2 * L + GY
    tilt = math.radians(float(site[42]["Value"]))
    sin, cos, tan = math.sin(tilt), math.cos(tilt), math.tan(tilt)
    T = S - ME - LT - EB
    r.close("block width in mm", B, 2318.8, 1e-6)
    r.close("stroke in mm", T, 4026, 1e-6)
    r.claim("the slope gap is still NULL in the site file", site[46]["Value"] == "NULL")

    # --- Step 1: lanes, paths, times ------------------------------------------------
    wrong = []
    for row in table(entry, "lanes"):
        brush = float(row[0])
        n = len(lanes(B, brush))
        snake, top = n * T + B - brush, (2 * n - 1) * T + B - brush
        cells = [n, (n * brush - B) / (n - 1), snake / 1000, snake / SPEED, top / 1000, top / SPEED]
        wrong += [(row[0], round(v, 2), c) for v, c in zip(cells, row[1:]) if not same(v, c)]
    r.claim("every value in the lane table is right", not wrong, str(wrong or ""))
    r.claim("no required overlap: 4 lanes with 27 mm", len(lanes(B, LB, 0)) == 4 and round((4 * LB - B) / 3) == 27)
    r.claim("limiting case: zero overlap and a width of exactly 3 brushes gives 3 lanes that just touch",
            lanes(1800, 600, 0) == [300, 900, 1500])
    r.claim("limiting case: a brush wider than the block needs 1 lane", len(lanes(B, 3000)) == 1 == len(lanes(B, B)))

    # --- Coverage: exact rectangles against the grid ----------------------------------
    with open(ROOT / "data/processed/entry_05_coverage.csv", encoding="utf-8", newline="") as f:
        grid = {x["plan"]: x for x in csv.DictReader(f)}
    half = WB / 2
    slope = [(x - LB / 2, x + LB / 2, -half, T + half) for x in lanes(B)]
    row_plan = [(-half, B - ME - LT - EB + half, y - LB / 2, y + LB / 2) for y in lanes(S)]
    left_end = B - ME - LT - EB + half
    top_one = slope + [(-half, left_end, S - LB, S)]
    top_two = top_one + [(B - left_end, B + half, S - LB, S)]
    second = lambda brush: slope + [(x - brush / 2, x + brush / 2, T, S) for x in lanes(B)]
    x0, x1 = lanes(B)[0], lanes(B)[-1]
    sides = slope + [(x0 + s * LB / 2 - half, x1 + s * LB / 2 + half, T, S) for s in (-1, 1)]
    exact = {"slope lanes, snake from the bottom": slope, "slope lanes, snake from the top": slope, "slope lanes, each from the top": slope,
             "slope lanes, each from the top, placed low": slope, "row lanes, snake from the top": row_plan,
             "row lanes, each from the right": row_plan, "second brush at the uphill end": second(LB),
             "side brushes during the lane change": sides, "top pass, one heading": top_one, "top pass, two headings": top_two}
    exact = {k: covered(v, W, L) for k, v in exact.items()}
    gap = {k: abs(v - float(grid[k]["coverage"])) for k, v in exact.items()}
    r.claim("grid and exact coverage agree within 0.1 percentage points", set(exact) == set(grid) and max(gap.values()) < 0.001,
            f"{len(gap)} plans, largest difference {100 * max(gap.values()):.2f}")
    n, m = len(lanes(B)), len(lanes(S))
    Tr = B - ME - LT - EB
    snake, top = n * T + B - LB, (2 * n - 1) * T + B - LB
    # top pass: back up, over to the start, turn, one or two passes
    extra = T + abs(x1 - (B - ME - LT / 2)) + abs(S - LB / 2 - (S - ME - LT / 2)) + Tr
    paths = {"slope lanes, snake from the bottom": snake, "slope lanes, snake from the top": snake, "slope lanes, each from the top": top,
             "slope lanes, each from the top, placed low": top + T, "row lanes, snake from the top": m * Tr + S - LB,
             "row lanes, each from the right": (2 * m - 1) * Tr + S - LB, "second brush at the uphill end": top,
             "side brushes during the lane change": top, "top pass, one heading": top + extra,
             "top pass, two headings": top + extra + B - 2 * (LT / 2 + EB)}
    bad = [k for k, v in paths.items() if abs(v - float(grid[k]["path_mm"])) > 0.1 or abs(v / SPEED - float(grid[k]["time_s"])) > 0.06]
    r.claim("path lengths and times of the simulation match the formulas", not bad, str(bad or ""))
    names = ["slope lanes, snake from the top", "slope lanes, each from the top", "row lanes, snake from the top", "top pass, one heading",
             "top pass, two headings", "side brushes during the lane change", "second brush at the uphill end"]
    wrong = []
    for name, row in zip(names, table(entry, "coverage")):
        cells = [m if "row" in name else n, paths[name] / 1000, paths[name] / SPEED, 100 * float(grid[name]["coverage"])]
        wrong += [(name, v, c) for v, c in zip(cells, row[1:]) if not same(v, c.rstrip("%"))]
    r.claim("every value in the coverage table is right", not wrong and len(table(entry, "coverage")) == len(names), str(wrong or ""))
    r.claim("limiting case: a brush wider than the block, with no margin, covers everything",
            math.isclose(covered([(B / 2 - 1500, B / 2 + 1500, 0, S)], W, L), 1))
    r.claim("limiting case: no brush covers nothing", covered([(0, 0, 0, 0)], W, L) == 0)

    # --- Step 2: lane direction ----------------------------------------------------------
    r.close("lanes along the row for a band of 43.6 mm", math.ceil(S / WB), 105, 0)
    mu = lambda along, across=0: 1.5 * math.hypot(sin + along, across) / cos
    k = 0.5 / G_ACC
    cells = [(mu(0), mu(0)), (mu(-0.1), mu(0, 0.1)), (mu(k), mu(0, k)), (mu(k - 0.1), mu(0, k + 0.1))]
    wrong = [(row, c) for c, row in zip(cells, table(entry, "friction")) if not (same(c[0], row[1]) and same(c[1], row[2]))]
    r.claim("every value in the friction table is right", not wrong, str(wrong or ""))
    r.claim("shared friction values stand in entry 02 too", all(v in entry02 for v in ("0.621", "0.459", "0.704", "0.642")))
    crossing = lambda centres, a, b: [(sum((p + s * BT / 2 < a) != (q + s * BT / 2 < a) for p, q in zip(centres, centres[1:]))) for s in (-1, 1)]
    r.claim("each track crosses the other gap once in the lane changes", crossing(lanes(B), W, W + GX) == [1, 1] == crossing(lanes(S), L, L + GY))
    r.claim("no track stands in or beside a gap while it drives a lane", all(
        not (c + s * BT / 2 - WT / 2 < b and c + s * BT / 2 + WT / 2 > a)
        for cs, a, b in ((lanes(B), W, W + GX), (lanes(S), L, L + GY)) for c in cs for s in (-1, 1)))
    facts = "\n".join(" | ".join(x) for x in table(entry, "direction"))
    r.claim("lane, change and crossing counts are right", all(x in facts for x in (
        f"{n} lanes, {n - 1} changes", f"{m} lanes, {m - 1} changes", f"{n} (snake) or {2 * n - 1} (from the top)",
        f"{m} (snake) or {2 * m - 1} (from one side)")))
    r.claim("the entry does not choose a lane direction or a mechanism", "We keep both open" in body and "do not choose" in body)

    # --- Step 3: turning ---------------------------------------------------------------------
    s, l, phi, s0, mt, th = sp.symbols("s l phi s_0 mu_t theta", positive=True)
    mean = phi / l * 2 * sp.integrate(s, (s, 0, l / 2))
    r.claim("mean sliding is phi l / 4", sp.simplify(mean - phi * l / 4) == 0)
    r.claim("limiting case: a track of zero length does not slide", sp.limit(mean, l, 0) == 0)
    r.close("mean sliding in 90 deg, in mm", math.pi / 2 * LT / 4, 157, 0.5)
    r.close("sliding at the ends in 90 deg, in mm", math.pi / 2 * LT / 2, 314, 0.5)
    pos = (np.arange(4000) + 0.5) / 4000 * LT - LT / 2
    locked = lambda gauge, length=LT: math.pi / 2 * np.hypot(pos * length / LT, gauge / 2).mean()
    r.close("mean sliding with locked tracks, in mm", locked(BT), 293, 0.5)
    r.claim("limiting case: zero gauge gives the driven value", math.isclose(locked(0), math.pi / 2 * LT / 4, rel_tol=1e-6))
    shifted = phi / l * (sp.integrate(s0 - s, (s, -l / 2, s0)) + sp.integrate(s - s0, (s, s0, l / 2)))
    solved = l / 2 * sp.tan(th) / mt
    r.claim("sideways balance: the shift s0 makes friction carry the weight along the slope",
            sp.simplify(mt * sp.cos(th) * 2 * solved / l - sp.sin(th)) == 0)
    r.claim("sliding on the slope follows from that shift",
            sp.simplify(shifted.subs(s0, solved) - phi * l / 4 * (1 + sp.tan(th) ** 2 / mt ** 2)) == 0)
    r.close("shift of the ICR in mm", LT / 2 * tan / 0.76, 109, 0.5)
    r.close("extra sliding on the slope, in percent", 100 * (tan / 0.76) ** 2, 30, 0.5)
    r.close("tan of the tilt", tan, 0.414, 0.0005)

    # sliding that random spots of glass feel in one turn on the spot
    rng = np.random.default_rng(5)
    radius = math.hypot(LT / 2, BT / 2 + WT / 2)
    p = rng.uniform(-radius, radius, (12000, 2))
    felt, steps = np.zeros(len(p)), 700
    for a in (np.arange(steps) + 0.5) / steps * math.pi / 2:
        u, v = p[:, 0] * math.cos(a) + p[:, 1] * math.sin(a), p[:, 1] * math.cos(a) - p[:, 0] * math.sin(a)
        off = np.abs(u) - BT / 2
        felt += np.where((np.abs(off) < WT / 2) & (np.abs(v) < LT / 2), np.hypot(off, v), 0) * math.pi / 2 / steps
    spot = felt[felt > 0]
    r.close("mean sliding of the touched glass, in mm", spot.mean(), 39, 1)
    r.close("sliding at the worst spot, in mm", spot.max(), 106, 1.5)
    r.close("total sliding of glass against that of narrow tracks", felt.sum() / len(p) * (2 * radius) ** 2 / (2 * LT * WT * math.pi / 2 * LT / 4), 1.02, 0.03)
    one_pass = G_ACC * WB / 1000 * 1.88 / 0.2
    r.close("one gentle brush pass, in Pa m", one_pass, 4.0, 0.05)
    masses = [float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]) for i in (1, 2, 6)]
    wrong = []
    for mass, row in zip(masses, table(entry, "turn")):
        normal = mass * G_ACC * cos
        pressure = normal / (2 * LT * WT * 1e-6)
        moment = 0.76 * normal * LT / 1000 / 4
        cells = [mass, pressure, moment, moment / (BT / 1000), pressure * 0.03876 / one_pass, pressure * 0.10565 / one_pass]
        wrong += [(mass, round(v, 2), c) for v, c in zip(cells, row) if not same(v, c)]
    r.claim("every value in the turning table is right", not wrong, str(wrong or ""))
    r.claim("turning moment: integral of the friction over both tracks", sp.simplify(
        2 * sp.integrate(mt * s / l, (s, 0, l / 2)) - mt * l / 4) == 0)
    pitch = lanes(B)[1] - lanes(B)[0]
    total = 4 * math.atan(pitch / 4000)
    r.close("lane spacing in mm", pitch, 430, 0.5)
    r.close("total turn of an S-shaped lane change over 4 m, in deg", math.degrees(total), 25, 0.5)
    r.close("mean sliding of that lane change, in mm", total * LT / 4, 43, 0.5)
    plates = [1000 * math.sqrt(4 * mass * G_ACC * cos / 3600 / math.pi) for mass in masses]
    r.claim("turntable plates of 141, 202 and 253 mm", [round(x) for x in plates] == [141, 202, 253] and site[23]["Value"] == "3600")
    options = table(entry, "sideways")
    r.claim("six ways to move sideways, each with all four answers", len(options) == 6 and all(len(x) == 5 and all(x) for x in options))

    # --- Step 4: edges ---------------------------------------------------------------------------
    r.close("strip at the upper edge, in mm", ME + LT + EB - half, 528.2, 0.05)
    r.close("its share of the glass, in percent", 100 * (ME + LT + EB - half) / (2 * L), 11.6, 0.05)
    overhang = (LB - BT - WT) / 2
    r.claim("side overhang 125 mm is more than the margin", overhang == 125 and max(0, ME - overhang) == 0)
    r.claim("limiting case: a track of zero length still leaves margin and offset", ME + 0 + EB - half > 0)
    reach = {x[0]: x for x in table(entry, "reach")}
    want = [exact["slope lanes, each from the top"], exact["top pass, one heading"], 1, 1, 1, covered(second(430), W, L)]
    wrong = [(row[0], v) for v, row in zip(want, reach.values()) if abs(100 * v - float(row[1].rstrip("%"))) > 0.1]
    r.claim("coverage of every way to reach the upper edge is right", not wrong, str(wrong or ""))
    wrong = [row[0] for v, row in zip(want, reach.values()) if ("**yes**" in row[2]) != (v > 0.9999)]
    r.claim("'full coverage: yes' stands exactly where the exact coverage is 100%", not wrong, str(wrong or ""))
    r.close("corner missed by a second brush of 430 mm", lanes(B)[0] - 215, 85, 0.5)
    r.claim("extra path of the top passes", [round(x / 1000, 1) for x in (extra, extra + B - 600)] == [5.9, 7.6]
            and [round(x / SPEED) for x in (extra, extra + B - 600)] == [29, 38])
    r.claim("pass along the lower edge: 1.7 m, 9 s", round((B - LB) / 1000, 1) == 1.7 and round((B - LB) / SPEED) == 9)
    r.claim("the frame lip is NULL in the site file", site[18]["Value"] == site[19]["Value"] == "NULL")

    # --- Step 5: lane order ------------------------------------------------------------------------
    high, low, xs = S - ME - LT / 2, LT / 2 + EB, lanes(B)

    def snake_way(y):
        way = [(xs[0], y, False)]
        for i, x in enumerate(xs):
            if i:
                way.append((x, y, False))
            y = low if y == high else high
            way.append((x, y, True))
        return way

    from_top = [(xs[0], high, False)]
    for i, x in enumerate(xs):
        from_top += ([(xs[i - 1], high, False), (x, high, False)] if i else []) + [(x, low, True)]
    ways = {"slope lanes, snake from the bottom": snake_way(low), "slope lanes, snake from the top": snake_way(high),
            "slope lanes, each from the top": from_top, "slope lanes, each from the top, placed low": [(xs[0], low, False)] + from_top}
    points = rng.uniform((0, 0), (B, S), (12000, 2))
    points = points[((points[:, 0] < W) | (points[:, 0] > W + GX)) & ((points[:, 1] < L) | (points[:, 1] > L + GY))]
    worst = 0
    wrong = []
    for (name, way), row in zip(ways.items(), table(entry, "order")):
        share = float(grid[name]["rolled_before_brushing"])
        worst = max(worst, abs(rolled_first(way, points) - share))
        cells = [paths[name] / 1000, paths[name] / SPEED, 100 * share]
        wrong += [(name, v, c) for v, c in zip(cells, row[1:]) if not same(v, c.rstrip("%"))]
    r.claim("every value in the lane order table is right", not wrong, str(wrong or ""))
    r.claim("random points give the same shares within 1.2 percentage points", worst < 0.012, f"largest difference {100 * worst:.1f}")
    r.close("extra driving when each lane starts at the top, in percent", 100 * (top / snake - 1), 74, 0.5)
    r.close("height of the upper edge above the lower edge, in m", S * sin / 1000, 1.75, 0.005)
    r.claim("edge heights are NULL in the site file", site[47]["Value"] == site[48]["Value"] == "NULL")

    # --- Step 6: stopping -----------------------------------------------------------------------------
    wrong = []
    for row in table(entry, "stop"):
        v = float(row[0])
        react, brake = 100 * v, 1000 * v * v / (2 * 0.5)
        wrong += [(v, x, c) for x, c in zip((react, brake, react + brake, react + brake + ME), row[1:]) if not same(x, c)]
    r.claim("every value in the stopping table is right", not wrong, str(wrong or ""))
    limit = lambda u: G_ACC * (u * cos / 1.5 - sin)
    r.close("highest braking at friction 0.76, in m/s2", limit(0.76), 0.84, 0.005)
    r.close("highest braking at friction 0.621, in m/s2", limit(0.621), 0, 0.005)
    r.claim("lower edge: 160 mm ahead of the tracks, 60 mm past the brush", 60 + EB == 160 and "160 mm ahead of the tracks" in body)

    # --- Figures ----------------------------------------------------------------------------------------
    with open(ROOT / "data/processed/entry_05_plot_data.csv", encoding="utf-8", newline="") as f:
        data = list(csv.DictReader(f))
    errors = []
    for q in data:
        x, y = float(q["x"]), float(q["y"])
        if q["figure"] == "slide_vs_length":
            expected = math.pi / 2 * x / (4 if q["curve"] == "mean" else 2)
        else:
            length, mode = q["curve"].split()
            expected = locked(x if mode == "locked" else 0, float(length))
        errors.append(abs(y - expected))
    r.claim("plotted sliding distances follow the equations", len(errors) == 488 and max(errors) < 0.05, f"{len(errors)} points")
    images = re.findall(r"!\[.+?\]\((.+?)\)", entry)
    r.claim("all three figures exist", len(images) == 3 and all((ENTRY.parent / i).is_file() for i in images))

    # --- Decision and writing rules -----------------------------------------------------------------------
    q11 = decisions.split("### Q11.")[1]
    r.claim("Q11 is proposed and leaves the open choices open", "Status: **proposed**" in q11 and "not decided here" in q11
            and all(x in q11 for x in ("109 s against 190 s", "12.7% to 16.3%", "8.2%", "74%", "88.5%")))
    plan = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8")
    part_d = plan.split("### Part D: a loaded track piece")[1].split("## Test 4:")[0]
    link = "../docs/test_plan.md#part-d-a-loaded-track-piece"
    r.claim("entry 05 and Q11 link to test 3, part D", link in entry and link in q11 and "## Test 3:" in plan.split("### Part D: a loaded")[0])
    highest = [mass * G_ACC * cos / (2 * LT * WT * 1e-6) * (1 + 6 * 100 * tan / LT) for mass in (masses[0], masses[2])]
    r.claim("part D uses the highest track pressures of entry 03", all(f"{p:.0f} Pa" in part_d for p in highest), str([round(p) for p in highest]))
    r.claim("part D: loads for a piece of 100 x 50 mm", all(f"**{p * 0.005 / G_ACC:.2f} kg**" in part_d for p in highest))
    r.claim("part D: 12 rolled areas and 36 drag marks", 2 * 2 * 3 == 12 and 2 * 3 * 2 * 3 == 36 and "= 12 rolled areas" in part_d and "= 36 drag marks" in part_d)
    r.claim("part D drags at least as far as one turn slides", 40 >= spot.mean() and 110 >= spot.max() and "39 mm" in part_d and "106 mm" in part_d)
    r.claim("friction values match the catalogue", "0.76" in str(catalogue[16]) and "0.5275" in str(catalogue[15]))
    r.claim("no em or en dashes in the entry and in Q11", not re.search("[\u2012-\u2015\u2212]", entry + q11))
    r.claim("formulas avoid the thin space that GitHub shows as a comma", "\\," not in entry)
    r.claim("entry ends with its commitments section, then references", re.findall(r"^## (.+)", entry, re.M)[-2:]
            == ["What this entry commits us to, and what is still open", "References"])
    parts = re.split(r"^\$\$[^\n]+\$\$$", entry, flags=re.M)[1:]
    r.claim("every equation, or group of them, is followed by a symbol table",
            bool(parts) and all(len(q.split(HEADER)[0].strip()) < 220 for q in parts), f"{len(parts)} equations")
    cited, listed = (set(re.findall(r"\bR\d+\b", x)) for x in (" ".join(re.findall(r"\[R\d+[^\]]*\]", body)),
                                                             " ".join(re.findall(r"^- \[R\d+\]", references, re.M))))
    r.claim("every reference is cited and listed", cited == listed, str(sorted(cited ^ listed) or len(listed)))
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
