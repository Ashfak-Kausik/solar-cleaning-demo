"""Work out gap and step crossing for entry 07, draw its figures and save the numbers.

Run from anywhere: python notebook/figures/make_entry_07_figures.py
Masses, areas and downforce come from make_entry_06_figures.py.
Results go to data/processed/entry_07_concepts.csv and entry_07_plot_data.csv.
Lengths in mm, forces in N, pressures in Pa, angles in deg.
"""
import csv
import math

import numpy as np

from make_entry_02_figures import AQUA, BLUE, HERE, INK, MUTED, ORANGE, RED, ROOT, VIOLET, plt
from make_entry_05_figures import MARGIN, TRACK, lanes
from make_entry_06_figures import (CONCEPTS, FRICTIONS, G_ACC, H_C, N_SAFE, P_MAX, crossed_area, downforce_share, mass_range,
                                   track_area)

GAP, GAP_MAX, APART = 50.8, 60, 300  # row gap (row 45), top of the range (Q7), distance between crossed tracks (entry 06)
BRAKE = 0.48  # m/s2, the braking room that Q18 prefers
PITCH = 50  # example spacing of the road wheels


def offset(tilt, push=0.0, a=0.0, along=True):
    """How far the load acts from the middle of the track, in mm: downhill, or forward when driving across the slope."""
    t = math.radians(tilt)
    return H_C * ((math.sin(t) if along else 0) + a / G_ACC) / (math.cos(t) + push)


def peak(length, start, end, load_at):
    """Highest pressure under a straight track on [start, end], over the mean pressure on its full length.

    The pressure changes in a straight line and cannot pull. Infinite if the load acts outside the contact."""
    size, e = end - start, abs(load_at - (start + end) / 2)
    if size <= 0 or e >= size / 2:
        return math.inf
    return length / size * (1 + 6 * e / size) if e <= size / 6 else length / (1.5 * (size / 2 - e))


def peak_split(length, a, b, load_at):
    """The same with the gap [a, b] somewhere under the track."""
    half = length / 2
    a, b = max(a, -half), min(b, half)
    if a <= -half:
        return peak(length, b, half, load_at)
    if b >= half:
        return peak(length, -half, a, load_at)
    s1, s2 = a + half, half - b
    size = s1 + s2
    middle = (s1 * (a - half) / 2 + s2 * (b + half) / 2) / size
    second = s1 ** 3 / 12 + s1 * ((a - half) / 2 - middle) ** 2 + s2 ** 3 / 12 + s2 * ((b + half) / 2 - middle) ** 2
    ends = [length * (1 / size + (load_at - middle) * (x - middle) / second) for x in (-half, half)]
    if min(ends) >= 0:
        return max(ends)
    return lifted(length, a, b, load_at)


def lifted(length, a, b, load_at):
    """Part of the track lifts off: find the line p = k (x - x0), only where positive, that carries the load at load_at."""
    half = length / 2
    left, right = a + half, half - b
    if load_at < (left * (a - half) + right * (b + half)) / 2 / (left + right):  # mirror: the end away from the load lifts off
        a, b, load_at = -b, -a, -load_at

    def moments(x0):
        force = moment = 0
        for lo, hi in ((-half, a), (b, half)):
            lo = max(lo, x0)
            if hi > lo:
                force += ((hi - x0) ** 2 - (lo - x0) ** 2) / 2
                moment += (hi ** 3 - lo ** 3) / 3 - x0 * (hi ** 2 - lo ** 2) / 2
        return force, moment

    low, high = -half, half - 1e-6
    for _ in range(80):
        x0 = (low + high) / 2
        force, moment = moments(x0)
        low, high = (x0, high) if moment / force < load_at else (low, x0)
    force, _ = moments(x0)
    return length * (half - x0) / force if load_at < half else math.inf


def crossing(length, gap, load_at, step=1.0):
    """Highest pressure ratio while the gap passes under the whole track, and the share of the track on the panels."""
    spots = np.arange(-length / 2 - gap, length / 2 + step / 2, step)
    return max(peak_split(length, s, s + gap, load_at) for s in spots), 1 - min(gap, length) / length


def reach_lost(gap, pitch):
    """Length at the end of a track that has no support when its end wheels hang over a gap."""
    return math.ceil(gap / pitch - 1e-9) * pitch


def least_length(gap, load_at, pitch=0):
    """Shortest contact length that does not drop into the gap, with safety factor n on the moment."""
    return 2 * ((reach_lost(gap, pitch) if pitch else gap) + N_SAFE * load_at)


def step_friction(ramp, tilt, push=0.0, length=TRACK, across=False):
    """Friction needed, n included, while the front of the track climbs an edge at an angle ramp and the rest pushes.

    Up the slope the front carries 1/2 - e/l of the load. Across the slope it carries half, and gravity pulls sideways."""
    t, r = math.radians(tilt), math.radians(ramp)
    pull = math.sin(t) / (math.cos(t) + push)
    front = 0.5 if across else 0.5 - offset(tilt, push) / length

    def spare(mu):
        if not across:
            return (1 - front) * mu + front * math.tan(math.atan(mu) - r) - pull
        if mu <= pull:
            return -1
        rear = (1 - front) * math.sqrt(mu ** 2 - pull ** 2)
        low, high = -5.0, 5.0  # pull along the edge face per unit of normal force on it
        side = lambda f: pull * (math.cos(r) + f * math.sin(r))  # sideways share of the front, per unit normal force
        for _ in range(60):
            f = (low + high) / 2
            low, high = (f, high) if f <= 0 or f * f + side(f) ** 2 < mu ** 2 else (low, f)
        return rear + front * (f * math.cos(r) - math.sin(r)) / (math.cos(r) + f * math.sin(r))

    low, high = 0.0, 3.0
    for _ in range(60):
        mu = (low + high) / 2
        low, high = (mu, high) if spare(mu) < 0 else (low, mu)
    return N_SAFE * mu


def step_push(mu, ramp, tilt, across=False):
    """Downforce over weight that brings the friction needed on a step down to mu."""
    if step_friction(ramp, tilt, across=across) <= mu:
        return 0.0
    low, high = 0.0, 20.0
    for _ in range(50):
        push = (low + high) / 2
        low, high = (push, high) if step_friction(ramp, tilt, push, across=across) > mu else (low, push)
    return push


def wheel_angle(height, radius):
    return math.degrees(math.acos(1 - height / radius)) if height < radius else 90.0


def crossed(key, mass, gauge=None, tilt=30, gap=0, limit=P_MAX, mu=0.65):
    """Free length and width of one crossed track, and the area of both main tracks.

    Always at most 3600 Pa on flat glass. With a gap, also at most limit while crossing."""
    push = downforce_share(mu, tilt)
    main_area = track_area(mass, tilt, push)
    if gap:
        main_area *= max(1, crossing(TRACK, gap, offset(tilt, push))[0] / (1 + 6 * offset(tilt, push) / TRACK) * P_MAX / limit)
    free = (gauge or CONCEPTS[key]["gauge"]) - main_area * 100 / (2 * TRACK)
    if free <= 0:
        return free, math.inf, main_area
    ratio = max(1, crossing(free, gap, 0)[0] * P_MAX / limit) if gap else 1
    return free, crossed_area(mass, tilt, push) * 100 / free * ratio, main_area


def edge_angle(ramp, height, length=TRACK):
    """Angle at the edge when a ramp climbs a step: the ramp itself, plus the pitch of the robot at the end of the climb."""
    return ramp + math.degrees(math.atan(height / length))


def widest_gauge(main_area):
    """Widest gauge that keeps the tracks 50 mm inside the ends of a 600 mm brush (entry 06, Step 3)."""
    return 600 - 2 * MARGIN - main_area * 100 / (2 * TRACK)


def heaviest_a(gap, limit, wide=False, widest=150):
    """Highest mass of A, to 0.1 kg, whose crossed tracks stay at most 150 mm wide (entry 06) while they cross the gap."""
    best = 0.0
    for tenth in range(30, 320):
        mass = tenth / 10
        gauge = widest_gauge(crossed("A", mass, gap=gap, limit=limit)[2]) if wide else None
        free, width, _ = crossed("A", mass, gauge=gauge, gap=gap, limit=limit)
        if free <= 0 or width > widest:
            break
        best = mass
    return best


def track_clearance(key, width, gap):
    """Smallest distance between a main track and the row gap over all lanes, for the light and the heavy robot."""
    c = CONCEPTS[key]
    middle = min(abs(x + s * c["gauge"] / 2 - (width + gap / 2)) for x in lanes(2 * width + gap, c["brush"]) for s in (-1, 1))
    return [middle - gap / 2 - track_area(m, 22.5) * 100 / (2 * TRACK) / 2 for m in mass_range(c)]


def stages():
    """Four moments of a main track that drives down over a 60 mm gap at 30 deg."""
    fig, axes = plt.subplots(4, 1, figsize=(9.5, 7.2), sharex=True)
    e, half = offset(30), TRACK / 2
    names = ("before the gap", "downhill end hangs over the gap: the critical moment", "gap under the middle", "uphill end leaves the first module")
    for ax, start, name in zip(axes, (260, half - GAP_MAX, -GAP_MAX / 2, -half), names):
        a, b = start, start + GAP_MAX
        for x0, x1 in ((-330, a), (b, 420)):
            ax.add_patch(plt.Rectangle((x0, -30), x1 - x0, 30, color="#bcd8f8", lw=0))
        for x0, x1 in ((a - 10, a), (b, b + 10)):
            ax.add_patch(plt.Rectangle((x0, -30), 10, 30, color="#8a8a8a", lw=0))
        ax.add_patch(plt.Rectangle((-half, 0), TRACK, 9, color=INK, lw=0))
        for x in np.arange(-half, half + 1, PITCH):
            hangs = a < x < b
            ax.add_patch(plt.Circle((x, 21), 11, fc="white" if hangs else "#666666", ec=RED if hangs else "#666666", lw=1.8))
        lo, hi = max(-half, -half if a > -half else b), min(half, a) if b >= half else half
        ax.plot([lo, hi], [-38, -38], color=AQUA, lw=3, solid_capstyle="butt")
        ax.annotate("", (e, 34), (e, 78), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.2))
        ax.set(xlim=(-330, 420), ylim=(-48, 84), yticks=[])
        ax.set_aspect("equal")
        ax.grid(False)
        ax.spines["left"].set_visible(False)
        ax.set_title(f"{name}", fontsize=10)
    axes[0].text(e + 8, 62, "load, 58 mm downhill of the middle", fontsize=9)
    axes[1].text(half - 50, 42, "wheel without support", fontsize=9, color=INK, ha="center")
    axes[-1].set_xlabel("Distance along the track, downhill to the right (mm)")
    fig.legend(handles=[plt.Line2D([], [], color=AQUA, lw=3), plt.Line2D([], [], color=RED, marker="o", mfc="white", lw=0, ms=8),
                        plt.Rectangle((0, 0), 1, 1, color="#8a8a8a")],
               labels=["stretch that must contain the load", "road wheel over the gap", "frame face"], loc="lower center", ncol=3, fontsize=9)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(HERE / "entry_07_crossing_stages.png", bbox_inches="tight")
    plt.close(fig)


def pressure_figure(rows):
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6), sharey=True)
    for ax, curves, title in (
            (axes[0], [("22.5 deg, no downforce", TRACK, offset(22.5), BLUE, 1 + 6 * offset(22.5) / TRACK),
                       ("30 deg, downforce for friction 0.65", TRACK, offset(30, downforce_share(0.65, 30)), ORANGE,
                        1 + 6 * offset(30, downforce_share(0.65, 30)) / TRACK)], "Main tracks (400 mm) over the slope gap"),
            (axes[1], [(f"{k}, {m:.1f} kg: {crossed(k, m)[0]:.0f} mm long", crossed(k, m)[0], 0, c, 1)
                       for k, m, c in (("A", mass_range(CONCEPTS["A"])[0], BLUE), ("B", mass_range(CONCEPTS["B"])[1], AQUA),
                                       ("B", mass_range(CONCEPTS["B"])[0], VIOLET))], "Crossed tracks over the row gap, 30 deg")):
        for name, length, load_at, color, flat in curves:
            place = np.arange(-length / 2 - GAP, length / 2 + 0.5, 2.0)
            y = [P_MAX / 1000 / flat * peak_split(length, s, s + GAP, load_at) for s in place]
            share = (place + length / 2 + GAP) / (length + GAP)
            ax.plot(100 * share, y, color=color, label=name)
            rows += [("pressure", f"{title}: {name}", f"{a:.4f}", f"{b:.5f}") for a, b in zip(share, y)]
        ax.axhline(P_MAX / 1000, color=RED, lw=1.3)
        ax.axhline(2 * P_MAX / 1000, color=MUTED, lw=1, ls=(0, (5, 4)))
        ax.text(1, 2.75, "3.6 kPa (L4)", fontsize=9, color=MUTED)
        ax.text(1, 7.35, "7.2 kPa, highest pressure of test 3 D", fontsize=9, color=MUTED)
        ax.set(xlabel="Progress of the crossing (%)", ylim=(0, 13.5), xlim=(0, 100))
        ax.set_title(title)
        ax.legend(fontsize=9, loc="upper left")
    axes[0].set_ylabel("Highest pressure (kPa)")
    fig.suptitle("Gap of 50.8 mm. Tracks sized for exactly 3.6 kPa on flat glass", x=0.01, ha="left", fontsize=11, color=MUTED)
    fig.tight_layout()
    fig.savefig(HERE / "entry_07_pressure_while_crossing.png", bbox_inches="tight")
    plt.close(fig)


def step_figure(rows):
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    ramp = np.linspace(0, 32, 65)
    for tilt, across, color, name, dy in ((30, False, ORANGE, "up the slope, 30 deg", 0), (30, True, RED, "across the slope, 30 deg", -0.012),
                                      (22.5, False, BLUE, "up the slope, 22.5 deg", 0), (22.5, True, AQUA, "across the slope, 22.5 deg", 0)):
        y = [step_friction(r, tilt, across=across) for r in ramp]
        ax.plot(ramp, y, color=color)
        ax.text(32.4, y[-1] + dy, name, va="center", fontsize=9)
        rows += [("step", name, f"{a:.4f}", f"{b:.5f}") for a, b in zip(ramp, y)]
    for value, name in ((0.76, "hexagon, wet: 0.76"), (0.85, "hexagon, dry and clean: 0.85")):
        ax.plot((0, 32), (value, value), color=MUTED, lw=1, ls=(0, (5, 4)))
        ax.text(0.3, value - 0.02, name, fontsize=9, color=MUTED)
    ax.axvline(edge_angle(wheel_angle(5, 40), 5), color="#c2c2c2", lw=1.2)
    ax.text(edge_angle(wheel_angle(5, 40), 5) - 0.3, 1.27, "5 mm step on a round\nend wheel of 40 mm radius", fontsize=9, ha="right", va="top")
    ax.set(xlabel="Angle at which the track meets the edge (deg)", ylabel="Friction needed, safety factor 1.5", xlim=(0, 43), ylim=(0.55, 1.3),
           xticks=range(0, 31, 5))
    ax.set_title("A step costs grip going up the slope, and little across it")
    fig.tight_layout()
    fig.savefig(HERE / "entry_07_step_friction.png", bbox_inches="tight")
    plt.close(fig)


def main():
    with open(ROOT / "data/processed/entry_07_concepts.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("concept", "mass_kg", "gap_mm", "main_peak_22_Pa", "main_peak_30_Pa", "crossed_length_mm", "crossed_peak_30_Pa",
                      "crossed_width_3600_mm", "crossed_width_7200_mm"))
        for key in "AB":
            for mass in mass_range(CONCEPTS[key]):
                for gap in (GAP, GAP_MAX):
                    peaks = [P_MAX * crossing(TRACK, gap, e)[0] / (1 + 6 * e / TRACK)
                             for e in (offset(22.5), offset(30, downforce_share(0.65, 30)))]
                    free = crossed(key, mass)[0]
                    widths = [crossed(key, mass, gap=gap, limit=p)[1] for p in (P_MAX, 2 * P_MAX)]
                    out.writerow((key, f"{mass:.3f}", gap, *(f"{p:.1f}" for p in peaks), f"{free:.2f}", f"{P_MAX * crossing(free, gap, 0)[0]:.1f}",
                                  *(f"{w:.2f}" for w in widths)))
    rows = []
    stages()
    pressure_figure(rows)
    step_figure(rows)
    with open(ROOT / "data/processed/entry_07_plot_data.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("figure", "curve", "x", "y"))
        out.writerows(rows)


if __name__ == "__main__":
    main()
