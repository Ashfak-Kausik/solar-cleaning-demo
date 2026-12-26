"""Check entry 07: bridging, pressure while crossing, steps, sensor reach, envelope and figures.

The pressures are worked out a second time on a fine row of points under the track, by finding
the straight line that balances force and moment. The friction on a step comes from a quadratic
equation and from a scan over force directions, not from the search used for the figures.
This does not test the assumptions, for example the stiff body or the friction on the frame.
"""
import csv
import math
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "notebook/figures"))

import make_entry_07_figures as model
from check_05_coverage_and_kinematics import lanes, read_csv, same, table
from check_06_candidate_concepts import push, tracks
from report import Report

ENTRY = ROOT / "notebook/entry_07_gap_and_step_crossing.md"
HEADER = "| Symbol | Meaning | Unit | Value or source |"
G_ACC, N, P, LT, HC = 9.81, 1.5, 3600, 400, 100
GAPS, CASES = (50.8, 60), ("A", "A", "B", "B")
GAUGE, BRUSH = {"A": 300, "B": 800}, {"A": 600, "B": 1185}


def t(x):
    return math.radians(x)


def centre(tilt, share=0.0):
    return HC * math.sin(t(tilt)) / (math.cos(t(tilt)) + share)


def ratio(length, gap, load_at, step=2.0, points=1200):
    """Highest pressure over the full mean, from points under the track. Inf if the load is outside the support."""
    x = (np.arange(points) + 0.5) / points * length - length / 2
    worst = 0
    for start in np.arange(-length / 2 - gap, length / 2 + step, step):
        on = x[(x < start) | (x > start + gap)]
        if len(on) == 0 or not on[0] < load_at < on[-1]:
            return math.inf
        a, b = 1.0, 0.0  # p = max(0, a + b x), Newton steps on force and moment
        for _ in range(60):
            touch = on[a + b * on > 0]
            m = np.array([[len(touch), touch.sum()], [touch.sum(), (touch ** 2).sum()]])
            new = np.linalg.solve(m, [points, points * load_at])
            if abs(new - (a, b)).max() < 1e-9:
                break
            a, b = new
        worst = max(worst, a + b * on[0], a + b * on[-1])
    return worst


def needed(angle, tilt, share=0.0):
    """Friction up the slope: (1 - s) m + s (m - k) / (1 + m k) = q with k = tan(angle), a quadratic in m."""
    s, k = 0.5 - centre(tilt, share) / LT, math.tan(t(angle))
    q = math.sin(t(tilt)) / (math.cos(t(tilt)) + share)
    a, b, c = (1 - s) * k, 1 - q * k, -(q + s * k)
    return N * (-c if a == 0 else (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a))


def spare_sideways(m, angle, q):
    """Pull that is left along the row when every contact also holds its share q of the pull down the slope."""
    psi, c, s = np.linspace(-math.pi / 2, math.pi / 2, 20001), math.cos(t(angle)), math.sin(t(angle))
    along, aside = m * np.cos(psi), np.abs(m * np.sin(psi))
    carried = c + along * s
    good = aside >= q * carried
    front = np.where(good, (along * c - s) / carried, -9).max()
    return 0.5 * math.sqrt(max(0, m * m - q * q)) + 0.5 * front


def main():
    r = Report("check_07_gap_and_step_crossing")
    entry = ENTRY.read_text(encoding="utf-8")
    catalogue, site = read_csv("catalogue.csv"), read_csv("mist_site_panel.csv", 1)
    W = float(site[8]["Value"])
    masses = [float(x["mass_kg"]) for x in csv.DictReader(open(ROOT / "data/processed/entry_07_concepts.csv", encoding="utf-8")) if x["gap_mm"] == "60"]
    down = push(0.65, 30)

    # Step 1
    r.claim("the masses are those of entry 06", [f"{m:.1f}" for m in masses] == ["8.6", "29.4", "7.7", "22.0"])
    free = [GAUGE[k] - tracks(m, 30, down) / 8 for k, m in zip(CASES, masses)]
    lengths = [LT, *free]
    r.claim("share table: contact lengths and shares over the gap", all(same(length, row[1]) and all(
        same(100 * g / length, c[:-1]) for g, c in zip(GAPS, row[2:])) for length, row in zip(lengths, table(entry, "share"), strict=True)))
    r.claim("the load acts 41 and 58 mm from the middle", same(centre(22.5), "41") and same(centre(30), "58") and "41 at 22.5 deg, 58 at 30 deg" in entry)
    r.claim("least lengths 293 and 226 mm, and 137 mm for a sideways move with braking",
            same(2 * (60 + N * centre(30)), "293") and same(2 * (50.8 + N * centre(22.5)), "226")
            and same(2 * (60 + N * HC * 0.48 / G_ACC / math.cos(t(30))), "137") and all(x in entry for x in ("**293** for a gap", "226 for 50.8 mm", "at least 137 mm")))

    def hanging(gap, pitch):  # count wheels strictly inside the gap, for every position of the wheels
        return max(sum(0 < p + i * pitch < gap for i in range(-10, 40)) for p in np.arange(0.01, pitch, 0.37)) * pitch

    r.claim("spacing table, by counting wheels over the gap", all(
        hanging(50.8, float(a)) == float(b) and hanging(60, float(a)) == float(c) and same((LT / 2 - float(c)) / centre(30), d)
        for a, b, c, d in table(entry, "spacing")))
    wheel = 22.0 * G_ACC * math.cos(t(22.5)) / 18
    r.claim("belt example: 11.1 N per wheel, 70 N of tension for a dip of 2 mm", same(wheel, "11.1") and same(wheel * 50.8 / (4 * 2), "70"))
    r.claim("the main tracks cross the slope gap 9 and 3 times", 2 * len(lanes(2 * W + 50.8, 600)) - 1 == 9 and 2 * len(lanes(2 * W + 50.8, 1185)) - 1 == 3)

    # Step 2
    peaks = [[P * ratio(LT, g, centre(tilt, s)) / (1 + 6 * centre(tilt, s) / LT) for g in GAPS] for tilt, s in ((22.5, 0), (30, down))]
    peaks += [[P * ratio(length, g, 0) for g in GAPS] for length in free]
    text = lambda p, s: s == "drops in" if p == math.inf else (p > 20000 if s == "above 20,000" else abs(p / float(s) - 1) < 0.012)
    r.claim("pressure table, by a second solution on points under the track", all(
        text(p, s) for row, cells in zip(peaks, table(entry, "pressure"), strict=True) for p, s in zip(row, cells[2:])),
        "; ".join(f"{a:.0f}, {b:.0f}" for a, b in peaks))
    r.claim("hand formula with one end in the air agrees with the point solution", abs(
        (LT / 349.2 * (1 + 6 * 10 / 349.2)) / ratio_one_end(349.2, 10) - 1) < 0.005)
    wet = {4316: 0.58, 5788: 0.50, 8731: 0.43}
    quoted = catalogue[16]["Why it matters for us"]
    r.claim("wet friction falls by 14 and 26%, 1.5 becomes 1.29 to 1.11, and the main peaks lie between these pressures", "wet 0.58, 0.50, 0.43" in quoted
            and same(100 * (1 - wet[8731] / wet[4316]), "26") and same(1.5 * wet[8731] / wet[4316], "1.11") and all(5788 < p < 8731 for row in peaks[:2] for p in row)
            and same(100 * (1 - wet[5788] / wet[4316]), "14") and same(1.5 * wet[5788] / wet[4316], "1.29"))

    def sized(i, gap, limit):
        """Main area in cm2 and width of a crossed track in mm, from the point solution."""
        k, m = CASES[i], masses[i]
        base = tracks(m, 30, down)
        grow = max(1, ratio(LT, gap, centre(30, down)) / (1 + 6 * centre(30, down) / LT) * P / limit)
        room = GAUGE[k] - base * grow / 8
        if room <= 0:
            return base * grow, math.inf
        area = m * G_ACC / P * ((math.cos(t(30)) + down) / 2 + HC * math.sin(t(30)) / 300) * 1e6
        return base * grow, area / room * max(1, ratio(room, gap, 0) * P / limit)

    ok = True
    for n, row in enumerate(table(entry, "widths")):
        i, limit = n // 2, float(row[2])
        (a, w), (_, w6) = sized(i, 50.8, limit), sized(i, 60, limit)
        close = lambda v, s: v > 1000 if s == "no room" else abs(v / float(s) - 1) < (0.03 if float(s) <= 150 else 0.12)  # wide ones are close to tipping, where points are coarse
        ok &= row[0] == CASES[i] and same(masses[i], row[1]) and abs(a / float(row[3]) - 1) < 0.012 and close(w, row[4]) and close(w6, row[5])
        ok &= row[6] == ("yes" if max(w, w6) <= 150 else "**no**")
    r.claim("width table, and whether the crossed tracks fit", ok)
    grow = [ratio(LT, g, centre(30, down)) / (1 + 6 * centre(30, down) / LT) for g in GAPS]
    r.claim("the main tracks of B grow by 76 to 100 percent", abs(100 * (grow[0] - 1) - 76) < 2 and abs(100 * (grow[1] - 1) - 100) < 2)
    stated = ((50.8, 3600, False, "5.8"), (50.8, 3600, True, "9.2"), (60, 3600, True, "7.9"), (50.8, 7200, False, "11.1"),
              (50.8, 7200, True, "17.1"), (60, 7200, False, "9.7"), (60, 7200, True, "15.9"))
    r.claim("mass limits of A", all(f"{model.heaviest_a(g, p, w):.1f}" == s and f"{s} kg" in entry.replace("and 15.9", "15.9 kg and 15.9").replace("are 9.7", "are 9.7 kg") for g, p, w, s in stated))

    def beside(k, width, gap, m):
        seam = (width, width + gap)
        half = tracks(m, 22.5) / 8 / 2
        return min(max(seam[0] - (x + s * GAUGE[k] / 2 + half), (x + s * GAUGE[k] / 2 - half) - seam[1])
                   for x in lanes(2 * width + gap, BRUSH[k]) for s in (-1, 1))

    r.claim("the nearest track edge is 49 mm (A) and 85 mm (B) from the row gap at MIST", same(beside("A", W, 50.8, masses[1]), "49") and same(beside("B", W, 50.8, masses[3]), "85"))
    r.claim("on 1000 mm modules B drives in the gap, and the heavy A touches it at 50.8 and 60 mm", all(beside("B", 1000, g, m) < 0 for g in (0, 50.8, 60) for m in masses[2:])
            and beside("A", 1000, 0, masses[1]) > 0 and beside("A", 1000, 50.8, masses[1]) < 0 and beside("A", 1000, 60, masses[1]) < 0 < beside("A", 1000, 60, masses[0]))

    # Step 3
    wheel_angle = lambda h: math.degrees(math.acos(1 - h / 40))
    r.claim("a 40 mm wheel meets 5, 10 and 15 mm at 29, 41 and 51 deg", [round(wheel_angle(h)) for h in (5, 10, 15)] == [29, 41, 51])
    r.claim("without a step the friction is that of entry 02", abs(needed(0, 22.5) - N * math.tan(t(22.5))) < 1e-9 and abs(needed(0, 30) - N * math.tan(t(30))) < 1e-9)
    ok = True
    for row in table(entry, "step"):
        h = 0 if row[1] == "none" else float(row[1])
        ramp = wheel_angle(h) if "wheel" in row[0] else float(re.search(r"\d+", row[0])[0]) if "ramp" in row[0] else 0
        up, side = ramp + math.degrees(math.atan(h / LT)), ramp + math.degrees(math.atan(h / free[0]))
        ok &= same(up, row[2]) and same(side, row[5]) and same(needed(up, 22.5), row[3]) and same(needed(up, 30), row[4])
        for tilt, cell in ((22.5, row[6]), (30, row[7])):
            q, m = math.tan(t(tilt)), float(cell) / N
            ok &= spare_sideways(m + 0.0008, side, q) > 0 and (side == 0 or spare_sideways(m - 0.0008, side, q) < 0)
    r.claim("step table: angles, up the slope by a quadratic, sideways by a scan over directions", ok)
    r.claim("edge angles of 11.6, 6.5 and 2.4 deg need friction of 0.76, 0.70 and 0.65", all(
        abs(needed(a, 22.5) - mu) < 0.001 for a, mu in ((11.6, 0.76), (6.5, 0.70), (2.4, 0.65))) and "up to 11.6 deg, 0.70 only 6.5 deg, and 0.65 only 2.4 deg" in entry)
    end = 9 + math.degrees(math.atan(15 / LT))
    side = 9 + math.degrees(math.atan(15 / free[0]))
    r.claim("safety factors on the ramp: 1.51, 1.39 and 1.29 at MIST, 1.28 at 30 deg with downforce for flat glass only", all(
        same(N * mu / needed(end, 22.5), s) for mu, s in ((0.76, "1.51"), (0.70, "1.39"), (0.65, "1.29"))) and same(N * 0.76 / needed(end, 30, push(0.76, 30)), "1.28"))
    ok = True
    for mu, row in zip((0.65, 0.70, 0.76, 0.85), table(entry, "push"), strict=True):
        flat, climb, across = map(float, row[1:4])
        q = math.sin(t(30)) / (math.cos(t(30)) + across)
        ok &= same(push(mu, 30), row[1]) and abs(needed(end, 30, climb) - mu) < 0.001 and abs(spare_sideways(mu / N, side, q)) < 0.002
        for m, cell in zip(masses[2:], row[4:]):
            ok &= all(abs(m * G_ACC * share - float(v)) < 0.6 for share, v in zip((push(mu, 30), climb), cell.split(","), strict=True))
    r.claim("downforce table: with this push the friction needed on the step is the friction we have", ok)
    r.claim("ramp of 95 mm, contact speeds, drop and energy", same(15 / math.tan(t(9)), "95") and same(200 * math.sin(t(wheel_angle(5))), "97")
            and same(200 * math.sin(t(9)), "31") and same(math.sqrt(2 * G_ACC * math.cos(t(22.5)) * 0.015), "0.5")
            and same(0.5 * 22 * G_ACC * math.cos(t(22.5)) * 0.015, "1.5") and same(math.sqrt(2 * G_ACC * math.cos(t(22.5)) * 0.015) / 0.0313, "17"))
    r.claim("the front presses with 0.35 N per mm for every mass", all(same(
        m * G_ACC * math.cos(t(22.5)) * (0.5 - centre(22.5) / LT) / (tracks(m, 22.5) / 4), "0.35") for m in masses))
    r.claim("no slip on the edge up to 26.9 deg", same(math.degrees(math.atan(0.76 / N)), "26.9") and wheel_angle(5) > 26.9 > end)

    # Step 4
    ok = True
    for mu, v, see, gap in table(entry, "sensor"):
        a = G_ACC * (float(mu) * math.cos(t(22.5)) / N - math.sin(t(22.5)))
        d = 1000 * (float(v) * 0.1 + float(v) ** 2 / (2 * a)) + 50
        ok &= same(d, see) and same(d + 60, gap)
    r.claim("sensor table: stopping distance of entry 05 plus the widest gap", ok)
    a = G_ACC * (0.76 * math.cos(t(22.5)) / N - math.sin(t(22.5)))
    r.claim("204 mm past the tracks at the lower edge, 104 mm past the brush", same(1000 * (0.02 + 0.04 / (2 * a)) + 160, "204") and "204 mm past the tracks, which is 104 mm" in entry)
    r.claim("the inner brush end of B runs along the row gap", W <= lanes(2 * W + 50.8, 1185)[0] + 1185 / 2 <= W + 52 and "x = 1185 mm" in entry)

    # Step 5
    rows = table(entry, "envelope")
    fits = [[sized(i, 60, p)[1] <= 150 for i in range(4)] for p in (3600, 7200)]
    beside_ok = [all(beside(CASES[i], w, g, masses[i]) >= 0 for w in (1000, W, 1310) for g in (0, 50.8, 60)) for i in range(4)]
    say = lambda flags: ["yes" if f else "**no**" for f in flags]
    r.claim("envelope table follows from the steps above", [c.split(",")[0] for c in rows[1][1:]] == say(x >= 137 for x in free)
            and rows[3][1:] == say(fits[0]) and rows[4][1:] == say(fits[1]) and rows[7][1:] == say(beside_ok)
            and all(f"{math.ceil(100 * needed(end, 22.5)) / 100:.2f}" in c for c in rows[5][1:]))
    r.claim("the entry covers every value that is still NULL", all(site[i]["Value"] == "NULL" and str(i) in entry for i in (17, 18, 19, 46, 51)))

    # Figures, test plan, decisions
    points = list(csv.DictReader(open(ROOT / "data/processed/entry_07_plot_data.csv", encoding="utf-8")))
    steps = [p for p in points if p["figure"] == "step" and p["curve"].startswith("up")]
    r.claim("plotted friction on a step follows the quadratic", len(steps) == 130 and all(
        abs(needed(float(p["x"]), 30 if "30" in p["curve"] else 22.5) - float(p["y"])) < 1e-3 for p in steps))
    top = {}
    for p in points:
        if p["figure"] == "pressure":
            top[p["curve"]] = max(top.get(p["curve"], 0), float(p["y"]))
    r.claim("the highest plotted pressures match the table", len(top) == 5 and all(
        min(abs(v * 1000 / row[0] - 1) for row in peaks) < 0.03 for v in top.values()))
    images = re.findall(r"!\[.+?\]\((.+?)\)", entry)
    r.claim("all three figures exist", len(images) == 3 and all((ENTRY.parent / i).is_file() for i in images))
    plan = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8")
    test5 = plan.split("## Test 5:")[1].split("## After the tests")[0]
    r.claim("test 5 exists with the gap, both tilts and the three results", all(x in test5 for x in ("50.8 mm", "22.5 and 30 deg", "**Slip:**", "**Dip:**", "Marks"))
            and "2 directions x 2 tilts x 4 steps = 16 settings" in test5 and "80 runs" in test5)
    decisions = (ROOT / "notebook/decisions.md").read_text(encoding="utf-8")
    q21 = decisions.split("### Q21.")[1].split("\n### ")[0]
    r.claim("Q21 stays proposed and carries this result", "Status: **proposed**" in q21 and "Entry 07 widens the lead of B" in q21 and "not 15" in q21)

    # Revision note of 2026-12-25 (history, replaced by Q30): tracks of 300 and 220 mm at 25 deg, 15.27 kg, centre of mass 72 mm high
    short = table(entry, "short")
    weight, c, s = 15.27 * G_ACC, math.cos(t(25)), math.sin(t(25))
    low = 72 * math.tan(t(25))  # mm, the load acts this far downhill of the middle
    r.claim("prototype: shortest lengths for a gap of 60 mm are 221 and 132 mm, so 300 and 220 mm bridge it",
            same(2 * (60 + N * low), short[0][1]) and same(2 * (60 + N * 72 * 0.48 / G_ACC / c), short[0][2])
            and float(short[0][1]) < 300 and float(short[0][2]) < 220)
    main_peaks = [weight * c / 36 * ratio(300, g, low) for g in (20, 60)]  # kPa
    crossed_peak = weight * (c / 2 + 72 * s / 590) / 15.4 * ratio(220, 50.8, 0)
    r.claim("prototype: main tracks 8 and 17 kPa over a slope gap of 20 and 60 mm",
            f"{main_peaks[0]:.0f} for 20 mm, {main_peaks[1]:.0f} for 60 mm" == short[1][1], f"{main_peaks[0]:.1f}, {main_peaks[1]:.1f} kPa")
    r.claim("prototype: crossed tracks about 15 kPa over the row gap", f"{crossed_peak:.0f} for 50.8 mm" == short[1][2], f"{crossed_peak:.1f} kPa")
    long = [weight * c / 58.5 * ratio(450, g, low) for g in (20, 60)]
    r.claim("prototype: tracks of 450 mm would see about 4 and 6 kPa", [round(x) for x in long] == [4, 6] and "about 4 kPa at 20 mm and 6 kPa at 60 mm" in entry)
    k, share = math.tan(t(9) + math.atan(5.9 / 300)), 0.5 - low / 300
    x = 0.82 / N  # both sides of the balance at the stated friction
    r.claim("prototype: a lip of 5.9 mm at 25 deg needs 0.82", short[2][1] == "0.82"
            and abs((1 - share) * x + share * (x - k) / (1 + x * k) - math.tan(t(25))) < 0.004)

    # Revision note of 2026-12-27: smaller prototype (Q30), 12.85 kg, centre of mass 78 mm high (86.5 lifted) and 15 mm uphill
    q30, new = decisions.split("### Q30.")[1], entry.split("## Revision note, 2026-12-27")[1].split("## Revision note, 2026-12-25")[0]
    small = table(entry.split("## Revision note, 2026-12-27")[1].split("## Revision note, 2026-12-25")[0], "small")
    weight, low = 12.85 * G_ACC, 78 * math.tan(t(25)) - 15
    r.claim("smaller prototype: shortest lengths for a gap of 60 mm are 184 and 134 mm, so 350 and 190 mm bridge it",
            same(2 * (60 + N * low), small[0][1]) and same(2 * (60 + N * 86.5 * 0.48 / G_ACC / c), small[0][2])
            and float(small[0][1]) < 350 and float(small[0][2]) < 190)
    main_peaks = [weight * c / 49 * ratio(350, g, low) for g in (20, 60)]  # kPa
    crossed_peak = weight * (c / 2 + (86.5 * s - 15 * c) / 240) / 19.38 * ratio(190, 50.8, 0)
    r.claim("smaller prototype: peaks of 4 and 7 kPa under the main tracks, 13 kPa under the crossed ones",
            f"{main_peaks[0]:.0f} for 20 mm, {main_peaks[1]:.0f} for 60 mm" == small[1][1] and f"{crossed_peak:.0f} for 50.8 mm" == small[1][2]
            and min(main_peaks) > 3.6 and crossed_peak > 7.2, f"{main_peaks[0]:.1f}, {main_peaks[1]:.1f}, {crossed_peak:.1f} kPa")

    # Road wheels 75 mm apart, five on each side
    r.claim("wheels 75 mm apart: at most one hangs, 214 mm are enough, safety factors 4.7 and 2.7", all(hanging(g, 75) == 75 for g in (20, 50.8, 60, 75))
            and same(2 * (75 + N * low), "214") and same((175 - 75) / low, "4.7") and same((175 - 75) / (low + 15), "2.7")
            and all(x in new for x in ("214 mm", "is 4.7, and 2.7 if")))
    bare = weight * c / 49 * ratio(350, 75, low)
    r.claim("wheels 75 mm apart: about 9 kPa with one wheel hanging", f"{bare:.0f}" == "9" and bare > 7.2 and "about **9 kPa**" in new, f"{bare:.1f} kPa")
    span = 4 * 75
    short_top = weight * c / (2 * 0.070 * span / 1000) + weight * (78 * s - 15 * c) / 1000 / (2 * 0.070 * (span / 1000) ** 2 / 6)
    r.claim("wheels span 300 mm: 3880 Pa on flat glass if only that length carries load", span == 300 and abs(short_top - 3880) < 10 and short_top > P
            and all("**3880 Pa**" in x for x in (new, q30)), f"{short_top:.0f} Pa")
    test11 = plan.split("## Test 11:")[1].split("## After the tests")[0]
    r.claim("test 11 for the edge sensors has 64 settings and 6400 readings", 2 * 4 * 2 * 4 == 64 and "x 4 places = 64 settings" in test11 and "6400 readings" in test11
            and "ultrasonic and time-of-flight" in test11)
    r.claim("test 5 uses wheels 75 mm apart, and test 9 crossed tracks of 190 mm", "they are 75 mm apart" in test5 and "crossed tracks of 190 mm" in plan.split("## Test 9:")[1])

    # Writing rules
    r.claim("no em or en dashes", not re.search("[\u2012-\u2015\u2212]", entry))
    r.claim("entry ends with its commitments section, then references", re.findall(r"^## (.+)", entry, re.M)[-2:]
            == ["What this entry commits us to, and what is still open", "References"])
    parts = re.split(r"^\$\$[^\n]+\$\$$", entry, flags=re.M)[1:]
    r.claim("every equation is followed by a symbol table", bool(parts) and all(HEADER in p and len(p.split(HEADER)[0].strip()) < 120 for p in parts), f"{len(parts)} equations")
    return r.exit_code()


def ratio_one_end(length, load_at, points=2000):
    """As ratio(), for one straight contact with the load a little off its middle, over a full track of 400 mm."""
    x = (np.arange(points) + 0.5) / points * length - length / 2
    a, b = np.linalg.solve([[points, x.sum()], [x.sum(), (x ** 2).sum()]], [points, points * load_at])
    return LT / length * (a + b * length / 2)


if __name__ == "__main__":
    sys.exit(main())
