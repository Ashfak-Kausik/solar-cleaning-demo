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
LB, WB, LT, BT, EB, ME, OMIN = 600, 2 * math.sqrt(2 * 50 * 5 - 25), 400, 300, 100, 50, 50
GX, GY, BF, SPEED, G_ACC = 50.8, 20, 10, 200, 9.81


def lanes(size, brush=LB, overlap=OMIN):
    if brush >= size:
        return [size / 2]
    n = math.ceil((size - overlap) / (brush - overlap) - 1e-9)
    return [brush / 2 + i * (size - brush) / (n - 1) for i in range(n)]


def covered(rects, W, L, face=BF, gap=GY):
    """Exact share of the visible glass of four modules inside a union of rectangles (x0, x1, y0, y1)."""
    panes = [(x + face, x + W - face, y + face, y + L - face) for x in (0, W + GX) for y in (0, L + gap)]
    xs, ys = (np.unique([v for q in rects + panes for v in q[i:i + 2]]) for i in (0, 2))
    mx, my = (xs[1:] + xs[:-1]) / 2, (ys[1:] + ys[:-1]) / 2
    area = np.outer(np.diff(ys), np.diff(xs))
    inside = lambda group: np.any([np.outer((my > c) & (my < d), (mx > a) & (mx < b)) for a, b, c, d in group], axis=0)
    glass = inside(panes)
    return (area * (inside(rects) & glass)).sum() / area[glass].sum()


def rolled_first(way, points, WT):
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
    masses = [float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]) for i in (1, 2, 6)]
    normals = [mass * G_ACC * cos for mass in masses]
    areas = [x * (1 + 6 * 100 * tan / LT) / 3600 for x in normals]  # m2, limit L4, as in entry 03
    widths = [a / 2 / (LT / 1000) * 1000 for a in areas]
    r.claim("track widths of 31.6, 64.8 and 102.0 mm meet limit L4", [round(x, 1) for x in widths] == [31.6, 64.8, 102.0]
            and "31.6, 64.8 and 102.0" in entry and "400 cm" not in entry)
    r.close("block width in mm", B, 2318.8, 1e-6)
    r.close("stroke in mm", T, 4026, 1e-6)
    r.claim("slope gap and frame face are still NULL in the site file", site[46]["Value"] == "NULL" == site[19]["Value"])

    # --- Step 1: lanes, paths, times ------------------------------------------------
    wrong = []
    for row in table(entry, "lanes"):
        brush = float(row[0])
        n = len(lanes(B, brush))
        snake, top = n * T + 2 * (B - brush), (2 * n - 1) * T + 2 * (B - brush)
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
    snake, top = n * T + 2 * (B - LB), (2 * n - 1) * T + 2 * (B - LB)  # lane changes and the lower-edge pass
    # top pass: back up, over to the start, turn, one or two passes
    extra = T + abs(x1 - (B - ME - LT / 2)) + abs(S - LB / 2 - (S - ME - LT / 2)) + Tr
    paths = {"slope lanes, snake from the bottom": snake + T, "slope lanes, snake from the top": snake, "slope lanes, each from the top": top,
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
        cells = [m if "row" in name else n, paths[name] / 1000, paths[name] / SPEED, 100 * exact[name]]
        wrong += [(name, v, c) for v, c in zip(cells, row[1:]) if not same(v, c.rstrip("%"))]
    r.claim("every value in the coverage table is right", not wrong and len(table(entry, "coverage")) == len(names), str(wrong or ""))
    one = lambda face, gap=GY: 1 - (ME + LT + EB - half - face) / (2 * (L - 2 * face))
    r.claim("coverage formula agrees with the rectangles for frame faces of 0, 10 and 20 mm", all(
        abs(covered(slope, W, L, f) - one(f)) < 1e-9 for f in (0, 10, 20)) and [round(one(f), 3) for f in (0, 10, 20)] == [0.884, 0.885, 0.886])
    r.claim("grid 88.6%, exact 88.5% and missed 11.5% are all stated", round(100 * float(grid["slope lanes, snake from the top"]["coverage"]), 1) == 88.6
            and round(100 * one(BF), 1) == 88.5 and round(100 - 100 * one(BF), 1) == 11.5 and "88.6% on the grid, 88.5% exactly" in body)
    wrong = []
    for row in table(entry, "gap"):
        y = float(re.match(r"\d+", row[0])[0])
        t = 2 * L + y - ME - LT - EB
        lane = [(x - LB / 2, x + LB / 2, -half, t + half) for x in lanes(B)]
        long_way = (2 * n - 1) * t + 2 * (B - LB)
        cells = [t, (n * t + 2 * (B - LB)) / 1000, long_way / 1000, long_way / SPEED, 100 * covered(lane, W, L, BF, y)]
        wrong += [(row[0], v, c) for v, c in zip(cells, row[1:]) if not same(v, c.rstrip("%"))]
    r.claim("every value for slope gaps of 0, 20 and 60 mm is right", not wrong and len(table(entry, "gap")) == 3, str(wrong or ""))
    r.close("share of the width that gets two passes, in percent", 100 * (n - 1) * (n * LB - B) / (n - 1) / B, 29, 0.5)
    wrong = []
    for row in table(entry, "drop"):
        k = int(row[0])
        way = 2 * k * T + 2 * (B - LB) if k else 0
        wrong += [(k, v, c) for v, c in zip((way / 1000, way / SPEED, (top + way) / SPEED), row[1:]) if not same(v, c)]
    r.claim("every value in the droppings table is right", not wrong and len(table(entry, "drop")) == 4, str(wrong or ""))
    r.claim("limiting case: a brush wider than the block, with no margin, covers everything",
            math.isclose(covered([(B / 2 - 1500, B / 2 + 1500, 0, S)], W, L), 1))
    r.claim("limiting case: no brush covers nothing", covered([(0, 0, 0, 0)], W, L) == 0)

    # --- Step 2: lane direction ----------------------------------------------------------
    r.close("lanes along the row for a band of 43.6 mm", math.ceil(S / WB), 105, 0)
    mu = lambda along, across=0: 1.5 * math.hypot(sin + along, across) / cos
    cells = [(mu(0), mu(0)), (mu(-0.1), mu(0, 0.1))]
    grip = 0.76 * cos / 1.5
    sideways = math.sqrt(grip ** 2 - sin ** 2)
    room = [[G_ACC * (grip - sin), G_ACC * sideways], [G_ACC * (grip - sin + 0.1), G_ACC * (sideways - 0.1)]]
    wrong = [(c, row) for c, row in zip(room, table(entry, "accel")) if not (same(c[0], row[1]) and same(c[1], row[2]))]
    r.claim("the room for starts and stops is right", not wrong and len(table(entry, "accel")) == 2, str(wrong or ""))
    r.claim("0.76 is used only below its pressure of 4316 Pa", "measured at 4316 Pa, so valid for tracks at or below 3600 Pa" in body)
    wrong = [(row, c) for c, row in zip(cells, table(entry, "friction")) if not (same(c[0], row[1]) and same(c[1], row[2]))]
    r.claim("every value in the friction table is right", not wrong, str(wrong or ""))
    r.claim("shared friction values stand in entry 02 too", all(v in entry02 for v in ("0.621", "0.459", "0.84", "2.64", "0.642")))
    crossing = lambda centres, a, b: [(sum((p + s * BT / 2 < a) != (q + s * BT / 2 < a) for p, q in zip(centres, centres[1:]))) for s in (-1, 1)]
    r.claim("each track crosses the other gap once in the lane changes", crossing(lanes(B), W, W + GX) == [1, 1] == crossing(lanes(S), L, L + GY))
    r.claim("no track stands in or beside a gap while it drives a lane", all(
        not (c + s * BT / 2 - max(widths) / 2 < b and c + s * BT / 2 + max(widths) / 2 > a)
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

    def turn_on_glass(length, width, count=12000, steps=700):
        radius = math.hypot(length / 2, BT / 2 + width / 2)
        p = rng.uniform(-radius, radius, (count, 2))
        felt = np.zeros(count)
        for a in (np.arange(steps) + 0.5) / steps * math.pi / 2:
            u, v = p[:, 0] * math.cos(a) + p[:, 1] * math.sin(a), p[:, 1] * math.cos(a) - p[:, 0] * math.sin(a)
            off = np.abs(u) - BT / 2
            felt += np.where((np.abs(off) < width / 2) & (np.abs(v) < length / 2), np.hypot(off, v), 0) * math.pi / 2 / steps
        narrow = 2 * length * width * math.pi / 2 * length / 4  # total sliding of narrow tracks
        return felt[felt > 0].mean(), felt.max(), felt.sum() / count * (2 * radius) ** 2 / narrow

    one_pass = G_ACC * WB / 1000 * 1.88 / 0.2
    r.close("one gentle brush pass, in Pa m", one_pass, 4.0, 0.05)
    near = lambda v, shown, share: abs(v - float(shown)) <= max(0.5, share * v)  # random points, so allow a few percent
    wrong, spots, extra_width = [], [], []
    for mass, normal, area, width, row in zip(masses, normals, areas, widths, table(entry, "turn")):
        moment = 0.76 * normal * LT / 1000 / 4
        mean_spot, worst_spot, share = turn_on_glass(LT, width)
        spots.append((mean_spot, worst_spot))
        extra_width.append(share)
        wrong += [(mass, round(v, 2), c) for v, c in zip((mass, width, moment, moment / (BT / 1000)), row) if not same(v, c)]
        shown = row[4].split(" and ") + row[5:]
        values = (mean_spot, worst_spot, normal / area * mean_spot / 1000 / one_pass, normal / area * worst_spot / 1000 / one_pass)
        wrong += [(mass, round(v, 2), c) for v, c in zip(values, shown) if not near(v, c, 0.03)]
    r.claim("every value in the turning table is right", not wrong and len(table(entry, "turn")) == 3, str(wrong or ""))
    r.claim("track width adds less than 6 percent of sliding", 0.97 < min(extra_width) and max(extra_width) < 1.06,
            str([round(x, 3) for x in extra_width]))
    # Why the wear grows with mass at the same pressure: track area x slide of the rubber = touched glass x slide of the glass.
    def touched(width, cell=4, steps=500):
        radius = math.hypot(LT / 2, BT / 2 + width / 2)
        axis = np.arange(-radius, radius, cell) + cell / 2
        x, y = (q.ravel() for q in np.meshgrid(axis, axis))
        hit = np.zeros(x.size, bool)
        for a in (np.arange(steps) + 0.5) / steps * math.pi / 2:
            u, v = x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a)
            hit |= (np.abs(np.abs(u) - BT / 2) < width / 2) & (np.abs(v) < LT / 2)
        return hit.sum() * cell * cell / 100

    def rubber(width):
        across = (np.arange(200) + 0.5) / 200 * width - width / 2
        return math.pi / 2 * np.hypot(*np.meshgrid(across, pos[::10])).mean()

    wrong, passes, skid = [], [], 1000 * one_pass / (normals[0] / areas[0])
    for mass, area, width, spot, row, turned in zip(masses, areas, widths, spots, table(entry, "why"), table(entry, "turn")):
        track, slide, glass_area = 2 * LT * width / 100, rubber(width), touched(width)
        felt = track * slide / glass_area
        passes.append(felt / skid)
        wrong += [(mass, round(v, 1), c) for v, c in zip((mass, track, slide), row) if not same(v, c)]
        wrong += [(mass, round(v, 1), c) for v, c in zip((glass_area, felt, felt / skid), row[3:]) if abs(v - float(c)) > max(0.5, 0.03 * v)]  # simulated, so allow a few percent
        wrong += [(mass, "simulated", round(spot[0], 1), round(felt, 1))] if abs(spot[0] / felt - 1) > 0.03 else []
        wrong += [(mass, "tables differ", row[5], turned[5])] if row[5] != turned[5] or row[4] != turned[4].split(" and ")[0] else []
    r.claim("wear per turn is the slide felt by the glass, and follows from area x slide", not wrong and len(table(entry, "why")) == 3, str(wrong or ""))
    pressures = [n / a for n, a in zip(normals, areas)]
    r.claim("the pressure is the same for every mass, so only the track width makes the wear grow",
            max(pressures) / min(pressures) < 1.001 and passes[0] < passes[1] < passes[2]
            and max(rubber(w) for w in widths) / min(rubber(w) for w in widths) < 1.06)
    r.close("skid that wears like one gentle brush pass, in mm", skid, 1.8, 0.05)
    entry03 = next((ROOT / "notebook").glob("entry_03_*.md")).read_text(encoding="utf-8")
    review = (ROOT / "docs/status_review_2026-12-24.md").read_text(encoding="utf-8")
    shown = [[x[i] for x in table(entry, "why")] for i in (4, 5)]
    r.claim("entry 03, entry 05 and the status review tell the same story", "skid of two millimetres" in entry03 and "2 mm of skid" in review
            and all("{}, {} and {}".format(*x) in review for x in shown))
    wrong = []
    for mass, normal, row in zip(masses, normals, table(entry, "length")):
        k = normal / (2 * 0.05 * 3600)
        length = 1000 * (k + math.sqrt(k * k + 4 * k * 0.6 * tan)) / 2
        area = 2 * length * 50 / 100
        strip = ME + length + EB - half
        values = [mass, area, normal / area * 1e4, math.pi * length / 8, strip, 100 * (1 - (strip - BF) / (2 * (L - 2 * BF)))]
        shown = [row[0], row[2], row[3], row[4], row[6], row[7].rstrip("%")]
        wrong += [(mass, round(v, 2), c) for v, c in zip(values, shown) if not same(v, c)]
        wear = normal / area * 1e4 * turn_on_glass(length, 50)[0] / 1000 / one_pass
        wrong += [(mass, wear, row[5])] if not near(wear, row[5], 0.03) or row[1] != f"{length:.0f} x 50" else []
    r.claim("every value for longer, narrower tracks is right", not wrong and len(table(entry, "length")) == 3, str(wrong or ""))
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
    r.close("its share of the glass, in percent", 100 * (ME + LT + EB - half - BF) / (2 * (L - 2 * BF)), 11.5, 0.05)
    overhang = [(LB - BT - w) / 2 for w in widths]
    r.claim("side overhangs of 134, 118 and 99 mm are more than the margin", [round(x) for x in overhang] == [134, 118, 99] and min(overhang) > ME)
    r.claim("limiting case: a track of zero length still leaves margin and offset", ME + 0 + EB - half > 0)
    reach = {x[0]: x for x in table(entry, "reach")}
    want = [exact["slope lanes, each from the top"], exact["top pass, one heading"], 1, 1, 1, covered(second(430), W, L),
            covered(second(430) + [(0, 215, T, S), (B - 215, B, T, S)], W, L)]
    wrong = [(row[0], v) for v, row in zip(want, reach.values()) if not same(100 * v, row[1].rstrip("%"))]
    r.claim("coverage of every way to reach the upper edge is right", not wrong, str(wrong or ""))
    wrong = [row[0] for v, row in zip(want, reach.values()) if row[2].strip("*").startswith("yes") != (v > 0.9999)]
    r.claim("the full-length second brush is rejected and the short one stays an option (Q13)",
            "**rejected** (Q10 and Q13)" in body and "Q13 keeps it as an option" in body)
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
        if y == high:
            way.append((x, low, False))
        return way

    from_top = [(xs[0], high, False)]
    for i, x in enumerate(xs):
        from_top += ([(xs[i - 1], high, False), (x, high, False)] if i else []) + [(x, low, True)]
    ways = {"slope lanes, snake from the bottom": snake_way(low), "slope lanes, snake from the top": snake_way(high),
            "slope lanes, each from the top": from_top, "slope lanes, each from the top, placed low": [(xs[0], low, False)] + from_top}
    points = rng.uniform((0, 0), (B, S), (12000, 2))
    glass = [np.any([(points[:, i] > a + BF) & (points[:, i] < a + size - BF) for a in (0, size + gap)], axis=0)
             for i, size, gap in ((0, W, GX), (1, L, GY))]
    points = points[glass[0] & glass[1]]
    worst = 0
    wrong = []
    for (name, way), row in zip(ways.items(), table(entry, "order")):
        shares = [float(grid[name][f"rolled_before_brushing_{mass:g}kg"]) for mass in masses]
        worst = max(worst, *(abs(rolled_first(way, points, w) - s) for w, s in zip(widths, shares)))
        cells = [paths[name] / 1000, paths[name] / SPEED, *(100 * s for s in shares)]
        wrong += [(name, v, c) for v, c in zip(cells, row[1:]) if not same(v, c.rstrip("%"))]
    r.claim("every value in the lane order table is right", not wrong, str(wrong or ""))
    r.claim("random points give the same shares within 1.2 percentage points", worst < 0.012, f"largest difference {100 * worst:.1f}")
    r.close("extra driving when each lane starts at the top, in percent", 100 * (top / snake - 1), 68, 0.5)
    r.close("height of the upper edge above the lower edge, in m", S * sin / 1000, 1.75, 0.005)
    r.claim("edge heights are NULL in the site file", site[47]["Value"] == site[48]["Value"] == "NULL")

    # --- Step 6: stopping -----------------------------------------------------------------------------
    limit = lambda u: G_ACC * (u * cos / 1.5 - sin)
    v_room = lambda v, a: v * 0.1 + v * v / (2 * a)  # distance to stop from speed v
    wrong = []
    for row in table(entry, "stop"):
        a, v = limit(float(row[0])), float(row[2])
        react, brake = 100 * v, 1000 * v * v / (2 * a)
        wrong += [(row[0], v, x, c) for x, c in zip((a, react, brake, react + brake, react + brake + ME), [row[1], *row[3:]]) if not same(x, c)]
    r.claim("every value in the stopping table is right", not wrong and len(table(entry, "stop")) == 9, str(wrong or ""))
    r.close("highest braking at friction 0.76, in m/s2", limit(0.76), 0.84, 0.005)
    r.close("highest braking at friction 0.621, in m/s2", limit(0.621), 0, 0.005)
    r.claim("no fixed braking value is left", "0.5 m/s" not in body)
    stop = 1000 * (0.2 * 0.1 + 0.2 ** 2 / 2 / limit(0.76))
    r.claim("lower edge: 144 mm ahead of the tracks, 44 mm past the brush", round(stop) == 44 and round(stop + EB) == 144
            and "144 mm ahead of the tracks" in body and "44 mm beyond the middle" in body)

    top_speed = lambda u, room: limit(u) * (math.sqrt(0.1 ** 2 + 2 * room / limit(u)) - 0.1)
    down = lambda v: math.floor(100 * v) / 100
    plan = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8")
    wrong = []
    for row, brief in zip(table(entry, "speed"), table(plan, "speed")):
        u = float(row[0])
        speeds = [down(top_speed(u, room)) for room in (0.05, 0.1)]
        wrong += [(u, speeds, row, brief)] if speeds != [float(x) for x in row[2:4]] or [row[0], *row[2:4]] != brief else []
        wrong += [(u, "stop", row[4])] if not same(limit(u), row[1]) or not same(1000 * (0.02 + 0.04 / 2 / limit(u)), row[4]) else []
        wrong += [(u, "round trip")] if abs(v_room(top_speed(u, 0.05), limit(u)) - 0.05) > 1e-9 else []
    r.claim("highest speed downhill is right, here and in test 1", not wrong and len(table(entry, "speed")) == len(table(plan, "speed")) == 3, str(wrong or ""))
    r.claim("limiting case: with almost no braking left, the highest speed goes to zero", 1e-9 * (math.sqrt(0.01 + 0.1 / 1e-9) - 0.1) < 1e-4)
    q18 = decisions.split("### Q18.")[1]
    r.claim("Q18 is proposed and quotes these speeds", "Status: **proposed**" in q18 and "0.11 m/s at a friction of 0.65, 0.17 at 0.70 and 0.21 at 0.76" in q18
            and "0.16, 0.26 and 0.33" in q18)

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
    q11 = decisions.split("### Q11.")[1].split("### Q12.")[0]
    q14 = decisions.split("### Q14.")[1].split("### Q15.")[0]
    r.claim("Q11 is proposed and leaves the open choices open", "Status: **proposed**" in q11 and "not decided here" in q11
            and all(x in q11 for x in ("118 s against 198 s", "10.7% to 27.0%", "8.1% to 8.9%", "68% more", "88.5%", "**lower edge**")))
    low_mean, high_mean, low_worst, high_worst = (int(row[i]) for i, row in ((5, table(entry, "turn")[0]), (5, table(entry, "turn")[2]),
                                                                            (6, table(entry, "turn")[0]), (6, table(entry, "turn")[2])))
    r.claim("Q14 quotes the wear per turn of this entry", f"{low_mean} to {high_mean} gentle brush passes" in q14 and f"{low_worst} to {high_worst} at the worst" in q14)
    plan = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8")
    part_d = plan.split("### Part D: a loaded track piece")[1].split("## Test 4:")[0]
    link = "../docs/test_plan.md#part-d-a-loaded-track-piece"
    r.claim("entry 05 and Q11 link to test 3, part D", link in entry and link in q11 and "## Test 3:" in plan.split("### Part D: a loaded")[0])
    r.claim("part D uses limit L4 and twice that", "**3600 Pa and 7200 Pa**" in part_d)
    r.claim("part D: loads for a piece of 100 x 50 mm", all(f"**{q * 0.005 / G_ACC:.2f} kg**" in part_d for q in (3600, 7200)))
    r.claim("part D: 12 rolled areas and 36 drag marks", 2 * 2 * 3 == 12 and 2 * 3 * 2 * 3 == 36 and "= 12 rolled areas" in part_d and "= 36 drag marks" in part_d)
    r.claim("part D drags at least as far as the mean slide of a turn, and quotes this entry", 110 >= max(x[0] for x in spots)
            and "by 27 to 63 mm on average, and by 66 to 149 mm" in part_d)
    r.claim("the wear test runs to 4600 passes", "**4600 passes**" in plan and "4600 passes" in body and 2 * 25 * 365.25 / 4 < 4600)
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
    note = entry.split("## Revision note, 2026-12-25")[1].split("## Why we are asking")[0]
    side = (W - 1090) / 2
    r.claim("prototype roller of 1090 mm: 22 mm and 12 mm left at the sides, and two lanes cannot cover the block",
            f"leaves {side:.0f} mm of the module" in note and f"{side - BF:.0f} mm of glass stay dirty" in note
            and f"reach {2 * 1090} mm" in note and f"has {2 * (W - 2 * BF):.0f} mm of glass" in note and 2 * 1090 < 2 * (W - 2 * BF) <= 3 * 1090)
    # Prototype with the front brush only: rollers 480 mm from the middle, tracks of 300 or 450 mm
    dirty = [ME + length / 2 + 480 - WB / 2 for length in (300, 450)]
    stated = [row[1] for row in table(entry, "strip")]
    alone = covered([(0, B, 0, S - dirty[0])], W, L)
    q29 = decisions.split("### Q29.")[1].split("\n### ")[0]
    r.claim("top strip without a back brush: 658 mm, 733 mm with longer tracks, 85.6% coverage", [f"{dirty[0]:.0f}", f"{dirty[1]:.0f}", f"{100 * alone:.1f}%"] == stated
            and "**658 mm**" in q29 and "733 mm" in q29 and f"about **{100 * (1 - alone):.0f}% of the glass**" in q29)
    r.claim("with the back brush at the upper edge the tracks stay 330 mm away and the front brush starts 938 mm down",
            480 - 150 == 330 and round(2 * 480 - WB / 2) == 938 and "**938 mm**" in q29 and "330 mm" in q29 and "330 mm" in note and 680 / 2 - ME - 150 == 140)
    flush = [(x - 592.5, x + 592.5, 0, S) for x in lanes(B, 1185)]
    centred = [(x - 592.5, x + 592.5, 0, S) for x in (W / 2, B - W / 2)]
    angle = lambda gap, run: f"{math.degrees(math.asin(gap / run)):.1f}"
    spare = 1185 - (W - 2 * BF)
    r.claim("a roller of 1185 mm covers the block in two lanes, flush or centred", len(flush) == 2 and min(covered(flush, W, L), covered(centred, W, L)) > 0.999999)
    r.claim("heading limits of the 1185 mm roller: 0.8, 0.1 and 0.9 deg", [row[1] for row in table(entry, "heading")]
            == [angle(2 * 1185 - B, S - ME - 150 - 480), angle(BF, S), angle(spare, S)] and spare / 2 == 35.5
            and f"{(3 * 1090 - B) / 2:.0f}" == "476" and "overlap by 476 mm" in note)

    # Revision note of 2026-12-27: smaller prototype (Q30), rollers 600 x 90 mm, 385 mm from the middle, tracks of 350 mm
    small, q30 = entry.split("## Revision note, 2026-12-27")[1].split("## Revision note, 2026-12-25")[0], decisions.split("### Q30.")[1]
    contact = 2 * math.sqrt(2 * 45 * 5 - 25)
    middles = [x + side_ for x in (0, W + GX) for side_ in (300 - 8, W - 300 + 8)]
    four = [(x - 300, x + 300, 0, S) for x in middles]
    r.claim("smaller prototype: four lanes cover the block with 50 mm of overlap, three do not", covered(four, W, L) > 0.999999
            and covered(four[:3], W, L) < 0.99 and middles[0] + 600 - middles[1] == 50 and "overlap by 50 mm" in small and "overlap of 50 mm" in q30)
    strip = ME + 175 + 385 - contact / 2
    r.claim("smaller prototype: top strip of 589 mm and 87.2% without the back brush", f"{strip:.0f}" == "589"
            and f"{100 * covered([(0, B, 0, S - strip)], W, L):.1f}%" == "87.2%" and "87.2%" in small and all("589 mm" in x for x in (small, q30)))
    r.claim("smaller prototype: tracks stay 210 mm from the edge with the back brush there", 385 - 175 == 210 and "210 mm" in small)
    contact = 2 * math.sqrt(2 * 48 * 3 - 9)  # free radius 48 mm, bristles bent by 3 mm
    strip = ME + 175 + 385 - contact / 2
    r.claim("smaller prototype with 3 mm of bristle bend: top strip of 593 mm and 87.1%", f"{contact:.1f} {strip:.0f}" == "33.4 593"
            and f"{100 * covered([(0, B, 0, S - strip)], W, L):.1f}%" == "87.1%" and "33.4 mm" in small and "87.1%" in small and all("**593 mm**" in x for x in (small, q30)))
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
