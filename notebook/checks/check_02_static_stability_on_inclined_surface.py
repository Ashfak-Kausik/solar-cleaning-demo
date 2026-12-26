"""Check entry 02: sliding, downforce, tipping, friction data and figures.

The conditions are derived again with sympy from force and moment balance, then
compared with the entry's tables, with the plotted data and with the catalogue.
This does not test the assumptions, for example that friction is Coulomb.
"""
import csv
import math
import re
import sys
from pathlib import Path

import sympy as sp

from report import Report

ROOT = Path(__file__).resolve().parents[2]
ENTRY = ROOT / "notebook/entry_02_static_stability_on_inclined_surface.md"
G_ACC = 9.81
HEADER = "| Symbol | Meaning | Unit | Value or source |"


def read_csv(name, skip=0):
    with open(ROOT / "data/raw" / name, encoding="utf-8-sig", newline="") as f:
        for _ in range(skip):
            f.readline()
        return {int(r["#"]): r for r in csv.DictReader(f)}


def table(entry, name):
    """Body cells of the marked table."""
    text = entry.split(f"<!-- {name} start -->")[1].split(f"<!-- {name} end -->")[0]
    return [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in text.strip().splitlines()][2:]


def number(text):
    return float(re.search(r"-?\d+(?:\.\d+)?", text)[0])


def main():
    r = Report("Entry 02: static stability on the inclined surface")
    entry = ENTRY.read_text(encoding="utf-8")
    site, catalogue = read_csv("mist_site_panel.csv", 1), read_csv("catalogue.csv")

    # --- Derivations from the balance equations -----------------------------
    G, g, n, mu = sp.symbols("G g n mu", positive=True)
    th = sp.symbols("theta", nonnegative=True)
    Fb, Fd, ay, ax, Nb = sp.symbols("F_b F_d a_y a_x N_b", real=True)
    h, d, lt, bt = sp.symbols("h_c d l_t b_t", positive=True)
    # Forces on the robot in panel axes (x, y, z); gravity comes through the rotation of entry 01
    R = sp.Matrix([[1, 0, 0], [0, sp.cos(th), -sp.sin(th)], [0, sp.sin(th), sp.cos(th)]])
    weight = R.T * sp.Matrix([0, 0, -G])
    T, N = sp.symbols("T N")
    T_sol = sp.solve(sp.Eq(T + weight[1] - Fb, G / g * ay), T)[0]
    N_sol = sp.solve(sp.Eq(N + weight[2] - Fd, 0), N)[0]
    r.claim("force balance gives T = G sin + F_b + (G/g) a_y",
            sp.simplify(T_sol - (G * sp.sin(th) + Fb + G / g * ay)) == 0)
    r.claim("force balance gives N = G cos + F_d", sp.simplify(N_sol - (G * sp.cos(th) + Fd)) == 0)
    need = n * T_sol / N_sol  # no slip when mu >= n T / N, with T positive
    rest = need.subs(ay, 0)

    bare = sp.simplify(need.subs({Fb: 0, Fd: 0}))
    r.claim("mass cancels when F_b = F_d = 0, also when accelerating", G not in bare.free_symbols)
    r.claim("F_b = F_d = 0 at rest gives n tan(theta)", sp.simplify(bare.subs(ay, 0) - n * sp.tan(th)) == 0)
    r.claim("theta = 0 at rest without a brush force gives no sliding demand", rest.subs({Fb: 0, th: 0}) == 0)
    r.claim("mass does not cancel with a brush force", G in sp.simplify(rest.subs(Fd, 0)).free_symbols)
    r.claim("mass does not cancel with downforce", G in sp.simplify(rest.subs(Fb, 0)).free_symbols)
    slope = n * (Fd * sp.sin(th) - Fb * sp.cos(th)) / (G * sp.cos(th) + Fd) ** 2
    r.claim("change of the needed friction with weight is as stated", sp.simplify(sp.diff(rest, G) - slope) == 0)
    test = {n: 1.5, G: 100, th: 0.4}
    r.claim("more weight helps against a brush force and hurts with downforce",
            slope.subs({**test, Fb: 10, Fd: 0}) < 0 < slope.subs({**test, Fb: 0, Fd: 10}))

    # Driving across: friction vector balances gravity along y and brush plus inertia along x
    across = n * sp.sqrt((G * sp.sin(th)) ** 2 + (Fb + G / g * ax) ** 2) / N_sol
    r.claim("driving across at steady speed without a brush force gives n tan(theta)",
            all(abs(float((across - n * sp.tan(th)).subs({Fb: 0, ax: 0, Fd: 0, n: 1.5, G: 50, th: t}))) < 1e-12
                for t in (0.1, 0.4)))

    down = sp.solve(sp.Eq(mu * N_sol, n * T_sol.subs(ay, 0)), Fd)[0]
    r.claim("required downforce is n (G sin + F_b) / mu - G cos",
            sp.simplify(down - (n * (G * sp.sin(th) + Fb) / mu - G * sp.cos(th))) == 0)
    down_brush = sp.solve(sp.Eq(mu * (N_sol - Nb), n * T_sol.subs(ay, 0)), Fd)[0]
    r.claim("a load N_b on the brush adds exactly N_b", sp.simplify(down_brush - down - Nb) == 0)
    r.claim("no downforce is needed when mu = n tan(theta) and F_b = 0",
            sp.simplify(down.subs({Fb: 0, mu: n * sp.tan(th)})) == 0)
    brush_max = sp.solve(sp.Eq(mu * G * sp.cos(th), n * (G * sp.sin(th) + Fb)), Fb)[0] / G
    r.claim("largest brush push is mu cos / n - sin", sp.simplify(brush_max - (mu * sp.cos(th) / n - sp.sin(th))) == 0)

    # Tipping: moments about the downhill edge (0, -d, 0), x component, from r x F
    edge = sp.Matrix([0, -d, 0])

    def moment(point, force):
        return ((sp.Matrix(point) - edge).cross(sp.Matrix(force)))[0]

    inertia = [0, -G / g * ay, 0]  # d'Alembert force, opposite to the acceleration
    parts = [moment([0, 0, h], weight), moment([0, 0, h], inertia), moment([0, 0, h], [0, 0, -Fd]),
             moment([0, lt, 0], [0, -Fb, 0])]
    # A negative x moment holds the robot down, a positive one turns it downhill
    total = sp.expand(sum(parts))
    stated = (G * sp.sin(th) + G / g * ay) * h - (G * sp.cos(th) + Fd) * d
    r.claim("moment balance about the downhill edge gives the tipping condition", sp.simplify(total - stated) == 0)
    r.claim("the brush force at the glass has no tipping moment", parts[3] == 0)
    tip = sp.solve(sp.Eq(stated.subs({ay: 0, Fd: 0}) / sp.cos(th), 0).subs(sp.sin(th), sp.tan(th) * sp.cos(th)), sp.tan(th))
    r.claim("at rest the robot tips at tan(theta) = d / h_c", len(tip) == 1 and sp.simplify(tip[0] - d / h) == 0)
    N1 = sp.symbols("N_1")
    share = sp.solve(sp.Eq(N1 * bt, G * sp.cos(th) * bt / 2 + G * sp.sin(th) * h), N1)[0] / (G * sp.cos(th))
    r.claim("lower track carries 1/2 + (h_c / b_t) tan(theta)",
            sp.simplify(share - sp.Rational(1, 2) - h / bt * sp.tan(th)) == 0)
    r.claim("the upper track unloads exactly at the tipping tilt",
            sp.simplify(share.subs(h, bt / (2 * sp.tan(th)))) == 1)
    # Linear pressure p(s) = p0 + k s on -l/2..l/2 with resultant shifted downhill by h tan(theta)
    p0, k, s = sp.symbols("p0 k s")
    shift = sp.solve(sp.Eq(sp.integrate((p0 + k * s) * s, (s, -lt / 2, lt / 2)), p0 * lt * h * sp.tan(th)), k)[0]
    peak = (p0 + shift * lt / 2) / p0
    r.claim("highest pressure is 1 + 6 h_c tan(theta) / l_t times the mean",
            sp.simplify(peak - 1 - 6 * h * sp.tan(th) / lt) == 0)

    # --- Numbers in the entry ------------------------------------------------
    tilt = math.radians(float(site[42]["Value"]))
    sin, cos, tan = math.sin(tilt), math.cos(tilt), math.tan(tilt)
    need_num = sp.lambdify((G, g, n, th, Fb, Fd, ay), sp.Abs(need), "math")
    across_num = sp.lambdify((G, g, n, th, Fb, Fd, ax), across, "math")
    wrong = []
    for name, brush, one, safe in table(entry, "cases"):
        f = across_num if "across" in name else need_num
        for factor, shown in ((1.0, one), (1.5, safe)):
            value = f(80.0, G_ACC, factor, tilt, 80.0 * float(brush), 0.0, 0.0)
            if abs(value - float(shown)) > 0.0005:
                wrong.append((name, factor, round(value, 4)))
    r.claim("every value in the table of cases is right", not wrong, str(wrong or f"{len(table(entry, 'cases'))} cases"))
    limit = sp.solve(sp.Eq(mu * N_sol.subs(Fd, 0), n * T_sol.subs(Fb, 0)), ay)[0]
    r.claim("largest acceleration is g (mu cos / n - sin)",
            sp.simplify(limit - g * (mu * sp.cos(th) / n - sp.sin(th))) == 0)
    r.claim("at a_max the friction needed is exactly the friction there is",
            sp.simplify(need.subs({Fb: 0, Fd: 0, ay: limit}) - mu) == 0)
    wrong = []
    for m, along_, across_ in table(entry, "accel"):
        grip = float(m) * cos / 1.5
        values = G_ACC * (grip - sin), G_ACC * math.sqrt(max(0, grip ** 2 - sin ** 2))
        # 0.621 is tan(22.5 deg) x 1.5 rounded down, so its limit is zero within 0.01
        wrong += [(m, v, s) for v, s in zip(values, (along_, across_)) if abs(v - float(s)) > 0.005]
    r.claim("every value in the acceleration table is right", not wrong and len(table(entry, "accel")) == 4, str(wrong or ""))
    r.claim("no fixed acceleration is left in the entry", "0.5 m/s" not in entry and "0.704" not in entry)
    plan = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8").split("## Test 1:")[1].split("## Test 2:")[0]
    q18 = (ROOT / "notebook/decisions.md").read_text(encoding="utf-8").split("### Q18.")[1]
    r.claim("the minimum 0.621 holds the robot and the preferred 0.70 leaves 0.48 m/s2 (Q18)",
            abs(1.5 * tan - 0.621) < 0.0005 and abs(G_ACC * (0.70 * cos / 1.5 - sin) - 0.48) < 0.005)
    r.claim("entry 02, test 1 and Q18 state the same two values", all(
        "0.621" in x and "0.70" in x and "0.48 m/s²" in x and re.search("prefer", x) for x in (entry, plan, q18)))
    steep = math.radians(25)
    r.claim("25 deg needs 0.699 and leaves 0.36 m/s2 at 0.76", abs(1.5 * math.tan(steep) - 0.699) < 0.0005
            and abs(G_ACC * (0.76 * math.cos(steep) / 1.5 - math.sin(steep)) - 0.36) < 0.005)
    r.close("friction target in site file row 65", 1.5 * tan, float(site[65]["Value"]), 0.0005)

    text = catalogue[16]["Why it matters for us"]
    hexagon = [float(x) for x in re.search(r"hexagon grooves (\d\.\d+)/(\d\.\d+)", text).groups()]
    zigzag = [float(x) for x in re.search(r"zigzag (\d\.\d+)/(\d\.\d+)", text).groups()]
    a35 = float(re.search(r"mu (\d\.\d+)", catalogue[15]["Why it matters for us"])[1])
    density, wet, dry = [[float(v) for v in x.split(",")] for x in re.search(
        r"area density ([\d., ]+) g/mm2: wet ([\d., ]+); dry ([\d., ]+) \(", text).groups()]
    r.claim("wet values quoted for hexagon, zigzag and A35 are those in catalogue.csv",
            f"(hexagon, {hexagon[1]}, #16)" in entry and f"zigzag ({zigzag[1]})" in entry
            and f"paper #15 ({a35})" in entry, f"{hexagon[1]}, {zigzag[1]}, {a35}")
    r.claim("zigzag values quoted beside the unclear pattern are those in catalogue.csv",
            f"not zigzag ({zigzag[1]} wet, {zigzag[0]} dry)" in entry and f"({wet[0]:.2f} wet, {dry[0]:.2f} dry)" in entry)

    def largest_brush(m):
        return m * cos / 1.5 - sin

    r.close("largest brush push, hexagon", largest_brush(hexagon[1]),
            number(re.search(r"#16\) allows \*\*(.+?)\*\*", entry)[1]), 0.0005)
    r.close("largest brush push, zigzag", largest_brush(zigzag[1]),
            number(re.search(r"zigzag \(0\.73\) allows \*\*(.+?)\*\*", entry)[1]), 0.0005)
    r.claim("A35 allows no brush push at n = 1.5", largest_brush(a35) < 0, f"{largest_brush(a35):.3f}")
    limits = re.search(r"works up to \*\*([\d.]+) deg\*\* and zigzag up to \*\*([\d.]+) deg", entry).groups()
    for name, m, shown in (("hexagon", hexagon[1], limits[0]), ("zigzag", zigzag[1], limits[1])):
        r.close(f"steepest tilt for {name} at n = 1.5, in deg", math.degrees(math.atan(m / 1.5)), float(shown), 0.05)
    at30 = 1.5 * math.tan(math.radians(30))
    r.close("friction needed at 30 deg", at30, 0.866, 0.0005)
    a20 = float(re.search(r"A20 \d\.\d+/(\d\.\d+)", text)[1])
    best = max(hexagon[1], zigzag[1], a35, a20, *wet)
    r.claim("no wet value in the catalogue reaches 0.784 or 0.866", best < 0.784, f"best is {best}")

    # Downforce table
    masses = [float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]) for i in (1, 2, 6)]
    r.claim("example masses are those of #1, #2 and #6", masses == [6.2, 12.7, 20.0], str(masses))
    load = float(site[23]["Value"])
    plan_text = (ROOT / "docs/test_plan.md").read_text(encoding="utf-8")
    wrong = []
    for row in table(entry, "downforce"):
        ratio = max(0.0, 1.5 * sin / float(row[0]) - cos)
        if abs(ratio - float(row[2])) > 0.0005 or any(
                abs(ratio * m * G_ACC - number(c)) > 0.05 for m, c in zip(masses, row[3:])):
            wrong.append(row[0])
        if float(row[0]) not in (hexagon[1], wet[0], a35, wet[-1]):
            wrong.append(f"{row[0]} is not in the catalogue")
    r.claim("every value in the downforce table is right", not wrong, str(wrong or ""))

    # Downforce at 30 deg, the top of the tilt range (Q19 and Q20)
    s30, c30 = 0.5, math.cos(math.radians(30))
    height_, length_ = 100, 400  # example of Step 4, in mm

    def highest_tilt(m, braking):
        """Tilt at which exactly this much braking is left, by bisection."""
        low, high = 0.0, 60.0
        for _ in range(60):
            middle = math.radians((low + high) / 2)
            left = G_ACC * (m * math.cos(middle) / 1.5 - math.sin(middle))
            low, high = (math.degrees(middle), high) if left > braking else (low, math.degrees(middle))
        return low

    wrong = []
    for name, braking in (("steep", 0.0), ("steepbrake", 0.48)):
        rows30 = table(entry, name)
        wrong += [f"{name}: friction values"] if [q[0] for q in rows30] != ["0.65", "0.70", "0.76"] else []
        for q in rows30:
            m = float(q[0])
            ratio = 1.5 * (s30 + braking / G_ACC) / m - c30
            want = [highest_tilt(m, braking), ratio, *(ratio * x * G_ACC for x in masses)]
            wrong += [(name, m, round(v, 3), x) for v, x, tol in zip(want, q[1:6], (0.051, 0.00051, 0.051, 0.051, 0.051)) if abs(v - float(x)) > tol]
            steady = 1.5 * s30 / m - c30
            tracks = [round(((c30 + steady) + 6 * height_ * s30 / length_) * x * G_ACC / load * 1e4) for x in masses] if braking else None
            wrong += [(name, m, "last column", q[6])] if (q[6] != ", ".join(map(str, tracks)) if braking else abs(m / math.tan(math.radians(30)) - float(q[6])) > 0.005) else []
    r.claim("downforce, tilt limits and track areas at 30 deg are right", not wrong, str(wrong or ""))
    r.claim("without braking the tilt limit is the angle whose tangent is mu / n",
            all(abs(highest_tilt(m, 0) - math.degrees(math.atan(m / 1.5))) < 1e-6 for m in (0.65, 0.70, 0.76)))
    r.close("friction that just holds at 30 deg", math.tan(math.radians(30)), 0.577, 0.0005)
    limit_down = sp.solve(sp.Eq(mu * N_sol, n * T_sol.subs(Fb, 0)), ay)[0]
    r.claim("braking limit with downforce is g (mu (cos + F_d / G) / n - sin)",
            sp.simplify(limit_down - g * (mu * (sp.cos(th) + Fd / G) / n - sp.sin(th))) == 0)
    # Straight-line pressure under a rigid track: mean plus the moment of the pull along the slope
    along, moment = sp.symbols("s M")
    peak = N_sol / lt + sp.solve(sp.Eq(sp.integrate(moment * along ** 2, (along, -lt / 2, lt / 2)), G * sp.sin(th) * h), moment)[0] * lt / 2
    r.claim("track area with downforce follows from the balance of moments",
            sp.simplify(peak - (G * sp.cos(th) + Fd + 6 * h * G * sp.sin(th) / lt) / lt) == 0)
    everything = (ROOT / "notebook/decisions.md").read_text(encoding="utf-8")
    q20 = everything.split("### Q20.")[1]
    first, second = table(entry, "steep"), table(entry, "steepbrake")
    list3 = lambda rows_, i: "{}, {} and {}".format(*(q[i] for q in rows_))
    r.claim("Q20 is proposed and quotes these tables", "Status: **proposed**" in q20 and all(x in q20 for x in (
        list3(first, 2), list3(first, 5) + " N", list3(second, 5) + " N", list3(second, 1) + " deg",
        *(f"{q[1]}" for q in first), f"{first[0][6]} to {first[2][6]}")))
    # Revision note of 2026-12-25: the prototype is rated for 25 deg (Q26), and the hose (Q27)
    note = entry.split("## Revision note, 2026-12-25")[1].split("## Why we are asking")[0]
    s25, c25 = math.sin(math.radians(25)), math.cos(math.radians(25))
    r.claim("friction table for the rated 25 deg is right", [row[1] for row in table(entry, "rated")]
            == [f"{s25 / c25:.3f}", f"{1.5 * s25 / c25:.2f}", f"{1.5 * (s25 + 0.48 / G_ACC) / c25:.2f}"]
            and "0.466 to hold and 0.70 with $n$ = 1.5" in everything.split("### Q26.")[1])
    r.claim("at 25 deg a friction of 0.76 leaves 0.36 m/s2 and 0.70 leaves nothing", f"{G_ACC * (0.76 * c25 / 1.5 - s25):.2f}" == "0.36"
            and abs(G_ACC * (0.70 * c25 / 1.5 - s25)) < 0.005 and "about 0.36 m/s² is left" in note)
    left = G_ACC * (0.76 * c25 / 1.5 - s25)
    q26 = everything.split("### Q26.")[1].split("\n### ")[0]
    r.claim("wet runs at friction 0.76: 0.16 m/s at 25 deg with 50 mm to stop, or up to 24.4 deg; at 0.70 up to 22.5 deg",
            f"{left * (math.sqrt(0.01 + 0.1 / left) - 0.1):.2f}" == "0.16" and f"{highest_tilt(0.76, 0.48):.1f}" == "24.4" and f"{highest_tilt(0.70, 0.48):.1f}" == "22.5"
            and all(x in q26 for x in ("about 0.16 m/s at 25 deg", "up to 24.4 deg", "at or below 22.5 deg", "0.78 keeps our braking room")))
    hose, robot = 0.5 * 2 * float(site[7]["Value"]) / 1000, 15.27  # kg, estimate and the old 3D model (history, Q30)
    r.claim("hose estimate: 2.3 kg pull with 9.4 N and raise 0.70 to 0.80", f"{hose:.1f}" == "2.3" and f"{hose * G_ACC * s25:.1f}" == "9.4"
            and f"{1.5 * s25 * (1 + hose / robot) / c25:.2f}" == "0.80" and "9.4 N down the slope" in note and "raises 0.70 to about 0.80" in note
            and "about 9.4 N" in everything.split("### Q27.")[1])

    # Dry friction (Q22): limits by stepping the tilt up until the friction runs out
    def highest(have, braking=0.0):
        i = 0
        while 1.5 * (math.sin(math.radians(i / 100)) + braking / G_ACC) <= have * math.cos(math.radians(i / 100)):
            i += 1
        return (i - 1) / 100

    words, rows, good = catalogue[16]["Why it matters for us"], table(entry, "dry"), True
    q22 = everything.split("### Q22.")[1].split("\n### ")[0]
    for row, name in zip(rows, ("A20 ", "zigzag ", "hexagon grooves "), strict=True):
        dry_mu, wet_mu = map(float, re.search(name + r"(\d\.\d+)/(\d\.\d+)", words).groups())
        good &= dry_mu == float(row[3]) and wet_mu == float(row[1]) and dry_mu > wet_mu
        good &= all(abs(highest(mu, a) - float(cell)) < 0.101 for mu, a, cell in ((wet_mu, 0, row[2]), (dry_mu, 0, row[4]), (dry_mu, 0.48, row[5])))
        extra = [1.5 * (0.5 + a / G_ACC) / dry_mu - math.cos(math.pi / 6) for a in (0, 0.48)]
        good &= abs(extra[0] - float(row[6])) < 0.0006 and all(abs(20 * G_ACC * x - float(c)) < 0.051 for x, c in zip(extra, row[7:], strict=True))
        good &= f"{wet_mu:.2f}: {row[2]} deg" in q22 and f"{dry_mu:.2f}: {row[4]} deg" in q22
    r.claim("dry friction table matches the catalogue and the equations, and Q22 quotes it", good)
    r.claim("dry friction limits are 25.6, 28.4 and 29.5 deg", [row[4] for row in rows] == ["25.6", "28.4", "29.5"])
    q27 = everything.split("### Q27.")[1].split("\n### ")[0]
    r.claim("Q22 and Q27 both say that we clean dry at every tilt", all("clean dry at every tilt in our range" in x for x in (q22, q27)))
    r.claim("Q22 is proposed and warns that dry is not dusty", "Status: **proposed**" in q22 and "Dry is not the same as dusty" in q22)
    q19 = everything.split("### Q19.")[1].split("### Q20.")[0]
    r.claim("Q19 quotes 0.577 and 0.866 at 30 deg, 1.05 at 35 and 1.26 at 40 deg", all(x in q19 for x in ("0.577", "0.866", "1.05", "1.26"))
            and abs(1.5 * math.tan(math.radians(35)) - 1.05) < 0.005 and abs(1.5 * math.tan(math.radians(40)) - 1.26) < 0.005)
    limits = table(plan_text, "limit")
    r.claim("test 1: slip angles and tilt limits are right, and the frame reaches them", len(limits) == 4 and all(
        abs(math.degrees(math.atan(float(m))) - float(slip)) < 0.051 and abs(math.degrees(math.atan(float(m) / 1.5)) - float(top)) < 0.051
        and float(slip) < 45 for slip, m, top in limits) and "at least 45 deg" in plan_text)

    # Tipping table
    length, gauge, height = [float(re.search(p + r"\$ = (\d+) mm", entry)[1]) for p in (r"\$l_t", r"\$b_t", r"\$h_c")]
    rows = [[float(c) for c in row[1:]] for row in table(entry, "tipping")]
    ok = True
    for i, arm in enumerate((length / 2, gauge / 2)):
        expected = [arm, math.degrees(math.atan(arm / height)), math.degrees(math.atan(hexagon[1])),
                    arm / hexagon[1], arm / (1.5 * tan), arm / at30]
        ok &= all(abs(e - row[i]) <= (0.05 if j in (1, 2) else 0.5) for j, (e, row) in enumerate(zip(expected, rows)))
    r.claim("every value in the tipping table is right", ok)
    r.close("load share of the lower track in the example", 0.5 + height / gauge * tan, 0.638, 0.0005)
    r.close("highest pressure compared with the mean in the example", 1 + 6 * height * tan / length, 1.62, 0.005)
    r.claim("the straight-line pressure model is valid in the example", height * tan <= length / 6,
            f"{height * tan:.0f} mm, limit {length / 6:.0f} mm")
    r.close("factor 2.485 handed to entry 03", 6 * tan, 2.485, 0.0005)

    # Pressure data
    wrong = [row[0] for row, a, w, dr in zip(table(entry, "pressure"), density, wet, dry)
             if [float(row[0]), float(row[2]), float(row[3])] != [a, w, dr]
             or abs(a * 1000 * G_ACC - float(row[1])) > 0.5 or abs(w / tan - float(row[4])) > 0.005]
    r.claim("the pressure table matches catalogue.csv, and pressures and factors are right",
            not wrong and len(density) == len(table(entry, "pressure")) == 4, str(wrong or ""))
    r.claim("wet and dry friction both fall as pressure rises",
            density == sorted(density) and wet == sorted(wet, reverse=True) and dry == sorted(dry, reverse=True))
    r.close("fall of the wet friction coefficient, in percent", 100 * (1 - wet[-1] / wet[0]), 31, 0.5)
    r.claim("the area densities follow from 1600 g on 4, 3, 2 and 1 specimens of 900 mm2",
            all(abs(1600 / (900 * i) - a) < 0.006 for i, a in zip((4, 3, 2, 1), density)))
    r.close("tan 25 deg", math.tan(math.radians(25)), 0.466, 0.0005)
    load = float(site[23]["Value"])
    r.claim("the derived design load lies below the measured pressures", load < density[0] * 1000 * G_ACC)
    areas = [m * G_ACC * cos / load * (1 + 6 * height * tan / length) * 1e4 for m in masses]
    r.claim("track areas for a highest pressure of 3600 Pa are 253, 518 and 816 cm2", [round(a) for a in areas] == [253, 518, 816]
            and entry.count("253") == entry.count("518") == entry.count("816") == 2, str([round(a, 1) for a in areas]))

    r.claim("0.76 is used only below the pressure at which it was measured", load <= density[0] * 1000 * G_ACC
            and "at or below the pressure at which it was measured" in entry)

    # Slide test
    r.claim("slide test masses are 0.50, 0.99 and 1.98 kg",
            [round(p * 3 * 900e-6 / G_ACC, 2) for p in (1800, 3600, 7200)] == [0.50, 0.99, 1.98]
            and "0.50, 0.99 and 1.98 kg" in entry)
    r.close("effect of a 0.5 deg error near 0.62", math.radians(0.5) * (1 + 0.62 ** 2), 0.012, 0.0005)
    r.claim("a 45 deg frame is steep enough for the highest friction in the catalogue",
            math.degrees(math.atan(max(hexagon + dry))) < 45)

    # --- Figures ---------------------------------------------------------------
    with open(ROOT / "data/processed/entry_02_plot_data.csv", encoding="utf-8", newline="") as f:
        points = [(p["figure"], p["curve"], float(p["x"]), float(p["y"])) for p in csv.DictReader(f)]
    options = {"limit": (1.0, 0.0, 0.0), "steady": (1.5, 0.0, 0.0),
               "n = 1.5, brush": (1.5, 0.1, 0.0)}
    down_num = sp.lambdify((G, n, th, Fb, mu), down, "math")
    worst, counted = {}, {}
    for figure, curve, x, y in points:
        if figure == "mu_vs_tilt":
            f, b, a = next(v for key, v in options.items() if curve.startswith(key))
            expected = need_num(60.0, G_ACC, f, math.radians(x), 60.0 * b, 0.0, a)
        elif figure.startswith("downforce_vs_mu"):
            angle = math.radians(float(re.search(r"([\d.]+)deg", figure)[1]))
            expected = max(0.0, down_num(number(curve) * G_ACC, 1.5, angle, 0.0, x))
        elif figure == "tipping" and curve == "tips at":
            expected = math.degrees(math.atan(1 / x))
        elif figure == "tipping":
            m = number(curve)
            expected = math.degrees(math.atan(m)) + abs(x - 1 / m)
        else:
            i = min(range(4), key=lambda j: abs(density[j] * G_ACC - x))
            expected = {"wet": wet, "dry": dry}[curve][i] + abs(density[i] * G_ACC - x)
        worst[figure] = max(worst.get(figure, 0), abs(expected - y))
        counted[figure] = counted.get(figure, 0) + 1
    r.claim("all five data sets of the figures are present", len(worst) == 5, str(sorted(worst)))
    for figure, error in worst.items():
        r.claim(f"plotted data of {figure} follow the equations", error < 2e-3, f"{counted[figure]} points")
    tilts = [x for f, _, x, _ in points if f == "mu_vs_tilt"]
    r.claim("the friction plot covers the envelope of entry 01, 0 to 30 deg", min(tilts) == 0 and max(tilts) == 30)
    images = re.findall(r"!\[.+?\]\((.+?)\)", entry)
    r.claim("all five figures exist", len(images) == 5 and all((ENTRY.parent / i).is_file() for i in images))

    # --- Writing rules a script can test ----------------------------------------
    r.claim("no em or en dashes", not re.search("[\u2012-\u2015\u2212]", entry))
    r.claim("formulas avoid the thin space that GitHub shows as a comma", "\\," not in entry)
    r.claim("entry ends with its commitments section, then references", re.findall(r"^## (.+)", entry, re.M)[-2:]
            == ["What this entry commits us to, and what is still open", "References"])
    parts = re.split(r"^\$\$[^\n]+\$\$$", entry, flags=re.M)[1:]
    r.claim("every equation is followed by a symbol table or, after one short line, by another equation",
            bool(parts) and HEADER in parts[-1] and all(len(p.split(HEADER)[0].strip()) < 120 for p in parts),
            f"{len(parts)} equations")

    # Revision note of 2026-12-27: smaller prototype (Q30)
    small, q30 = entry.split("## Revision note, 2026-12-27")[1].split("## Revision note, 2026-12-25")[0], everything.split("### Q30.")[1]
    r.claim("smaller prototype: the hose raises 0.70 to 0.82 at 12.85 kg", f"{1.5 * s25 * (1 + hose / 12.85) / c25:.2f}" == "0.82"
            and "12.85 kg" in small and "about **0.82**" in small and "from 0.70 to about 0.82" in q30)
    # The same day: hose of 14 mm outside and 9 mm inside, full of water, wall of 1300 kg/m3 (both assumed)
    thin = (math.pi * 0.009 ** 2 / 4 * 1000 + math.pi * (0.014 ** 2 - 0.009 ** 2) / 4 * 1300)
    full = thin * 2 * float(site[7]["Value"]) / 1000
    r.claim("smaller hose: 0.18 kg/m, 0.82 kg, pulls with 3.4 N and raises 0.70 to 0.74", f"{thin:.2f} {full:.2f} {full * G_ACC * s25:.1f}" == "0.18 0.82 3.4"
            and f"{1.5 * s25 * (1 + full / 12.85) / c25:.2f}" == "0.74" and f"{G_ACC * (0.76 * c25 / 1.5 - s25 * (1 + full / 12.85)):.2f}" == "0.09"
            and all(x in small for x in ("0.18 kg/m", "0.82 kg", "0.09 m/s²")) and all("**3.4 N**" in x and "about **0.74**" in x for x in (small, q30)))
    r.claim("test 1 has the case of wet and dusty glass together", "**wet and dusty together**" in plan and "wet **and wet-dusty** readings" in plan)
    return r.exit_code()


if __name__ == "__main__":
    sys.exit(main())
