"""Simulate the three concepts of entry 06, draw its figures and save the numbers.

Run from anywhere: python notebook/figures/make_entry_06_figures.py
The robot, the grid and the driving steps come from make_entry_05_figures.py. This file
only adds the parameter sets and the driving plans of the concepts.
Results go to data/processed/entry_06_concepts.csv and entry_06_adaptability.csv.
"""
import csv
import math

import numpy as np
from matplotlib.colors import ListedColormap

from make_entry_02_figures import AQUA, BLUE, HERE, INK, MUTED, ORANGE, ROOT, plt, read_csv
from make_entry_05_figures import CELL, MARGIN, OFFSET, SPEED, Block, lanes, slope_lanes

G_ACC, N_SAFE, P_MAX, H_C = 9.81, 1.5, 3600, 100  # m/s2, Q8, limit L4 in Pa, mm (entry 02)
MOTOR, ACTUATOR, ACTUATOR_LOAD = 0.205, 0.095, 50  # kg, kg, N: makers' pages, entry 06 [C1, C2]
FAN, FAN_THRUST, FAN_POWER = 0.240, 2.52 * G_ACC, 25.0 * 64  # kg, N, W: seller's page [C3]
FRICTIONS = (0.65, 0.70, 0.76)
AIR, FIGURE_OF_MERIT = 1.225, 0.53  # kg/m3 (standard air at sea level), lowest value from [C14]
# brush and gauge in mm; base = lightest and heaviest catalogue robot of the class, in kg; motors added to it
CONCEPTS = {
    "A": dict(title="A: narrow, crossed drives,\nside brushes", brush=600, gauge=300, base=(7, 27), motors=4),
    "B": dict(title="B: module width, crossed\ndrives, top-edge brush", brush=1185, gauge=800, base=(6.2, 20), motors=3, more_actuators=1),
    "C": dict(title="C: narrow, turntable,\ntop pass in two headings", brush=600, gauge=300, base=(7, 27), motors=1),
}
COLORS = {"A": BLUE, "B": AQUA, "C": ORANGE}


def downforce_share(mu, tilt, braking=0.0):
    """Downforce over weight, entry 02 Step 3. Zero if friction alone is enough."""
    t = math.radians(tilt)
    return max(0.0, N_SAFE * (math.sin(t) + braking / G_ACC) / mu - math.cos(t))


def track_area(mass, tilt, push=0.0, length=400):
    """Area of both tracks in cm2 that keeps the highest pressure at 3600 Pa (entry 02 Step 3, L4)."""
    t = math.radians(tilt)
    return mass * G_ACC * (math.cos(t) + push + 6 * H_C * math.sin(t) / length) / P_MAX * 1e4


def fans_needed(force):
    """At least two, so that the push stays centred and the handle can sit between them."""
    return max(2, math.ceil(force / FAN_THRUST))


def fan_power(force, n):
    """Electric power of n fans together. At a standstill, power grows with thrust to the power 1.5 (momentum theory)."""
    return n * FAN_POWER * (force / n / FAN_THRUST) ** 1.5


def rotor_power(force, diameter, n=2):
    """Electric power of n open propellers at a standstill. Momentum theory with the lowest efficiency in the maker's table [C14]."""
    area = math.pi * diameter ** 2 / 4
    return n * (force / n) ** 1.5 / math.sqrt(2 * AIR * area) / FIGURE_OF_MERIT


def build(base, concept):
    """Mass, number of lifting actuators and number of fans for one class robot.

    The actuators must lift the whole robot. The fans must hold it at 30 deg with friction 0.65."""
    actuators, fans = 1, 2
    while True:
        mass = base + concept["motors"] * MOTOR + (1 + concept.get("more_actuators", 0) + actuators) * ACTUATOR + fans * FAN
        lift, blow = math.ceil(mass * G_ACC / ACTUATOR_LOAD), fans_needed(mass * G_ACC * downforce_share(0.65, 30))
        if (lift, blow) == (actuators, fans):
            return mass, actuators, fans
        actuators, fans = max(lift, actuators), max(blow, fans)


def mass_range(concept):
    return [build(base, concept)[0] for base in concept["base"]]


def crossed_area(mass, tilt, push=0.0, apart=300):
    """Area in cm2 of each of two crossed tracks, one above the other on the slope, that keeps the lower one at 3600 Pa."""
    t = math.radians(tilt)
    return mass * G_ACC * ((math.cos(t) + push) / 2 + H_C * math.sin(t) / apart) / P_MAX * 1e4


def plate_diameter(mass, tilt, push=0.0):
    """Diameter in mm of a round plate that keeps its lower edge at 3600 Pa and lifts off nowhere.

    A round plate stays in full contact while the load acts within a quarter of its radius."""
    t, r = math.radians(tilt), 1.0
    press = lambda r: mass * G_ACC / (math.pi * (r / 1000) ** 2) * (math.cos(t) + push + 4 * H_C * math.sin(t) / r)
    low, high = 1.0, 1000.0
    for _ in range(60):
        r = (low + high) / 2
        low, high = (r, high) if press(r) > P_MAX else (low, r)
    return max(2 * r, 8 * H_C * math.sin(t) / (math.cos(t) + push))


def plan_a(block):
    path, n = slope_lanes(block, "top", side=True)
    return path, n, n - 1 + 1, 0  # sideways moves: the lane changes and the lower-edge pass; no turning


def plan_b(block):
    """As slope_lanes(top), but the top-edge brush runs only on the strip that the main brush cannot reach."""
    low, high = block.track / 2 + OFFSET, block.S - MARGIN - block.track / 2
    strip_end, path, xs = high - (block.track + 2 * OFFSET + MARGIN), 0, lanes(block.B, block.brush)
    for i, x in enumerate(xs):
        if i:
            path += block.drive((xs[i - 1], high), (x, high), brush=False)
        path += block.drive((x, high), (x, strip_end), second=True) + block.drive((x, strip_end), (x, low))
        if i < len(xs) - 1:
            path += block.drive((x, low), (x, high), brush=False)
    path += block.drive((xs[-1], low), (xs[0], low))
    return path, len(xs), len(xs), 0


def plan_c(block):
    """Top pass in both headings first, then lanes from the top, then the lower edge in both headings.

    Every turn happens above the turntable plate. Turned across the slope, 'brush' is the
    left end of the robot and 'second' the right end: it is the same brush after a half turn."""
    half = block.track / 2
    low, high, top = half + OFFSET, block.S - MARGIN - half, block.S - block.brush / 2
    left, right, xs = half + OFFSET, block.B - MARGIN - half, lanes(block.B, block.brush)[::-1]
    reach, path, degrees = half + OFFSET, 0, 0
    path += block.drive((xs[0], high), (xs[0], top), brush=False)
    degrees += 90  # brush to the left
    path += block.drive((xs[0], top), (right, top), along="x", brush=False)
    path += block.drive((right, top), (left, top), along="x")
    degrees += 180  # brush to the right
    begin = right - 2 * reach - MARGIN  # overlaps the strip that is already clean
    path += block.drive((left, top), (begin, top), along="x", brush=False)
    path += block.drive((begin, top), (right, top), along="x", brush=False, second=True)
    path += block.drive((right, top), (xs[0], top), along="x", brush=False)
    degrees += 90  # brush down the slope
    path += block.drive((xs[0], top), (xs[0], high), brush=False)
    turns = 3
    for i, x in enumerate(xs):
        if i:
            path += block.drive((xs[i - 1], high), (x, high), along="x", brush=False)
            turns, degrees = turns + 2, degrees + 180
        path += block.drive((x, high), (x, low))
        if i < len(xs) - 1:
            path += block.drive((x, low), (x, high), brush=False)
    x, y, start = xs[-1], block.brush / 2, 3 * reach - MARGIN / 2  # lower edge, far enough to sweep under the first position
    degrees += 90
    path += block.drive((x, y), (start, y), along="x", brush=False) + block.drive((start, y), (left, y), along="x")
    degrees += 180
    path += block.drive((left, y), (right, y), along="x", brush=False, second=True)
    return path, len(xs), turns + 2, degrees


PLANS = {"A": plan_a, "B": plan_b, "C": plan_c}


def run(key, size, gap_y=20, mass=12.7):
    c = CONCEPTS[key]
    block = Block(*size, gap_y, width=track_area(mass, 22.5) * 100 / 800, brush=c["brush"], gauge=c["gauge"])
    return (block, *PLANS[key](block))


def main_only(key, size):
    """Coverage of the main brush on the lanes alone, to show what the extra brush or pass adds."""
    c = CONCEPTS[key]
    block = Block(*size, width=track_area(12.7, 22.5) * 100 / 800, brush=c["brush"], gauge=c["gauge"])
    slope_lanes(block, "top")
    return block


def coverage_maps(runs, size):
    fig, axes = plt.subplots(1, 3, figsize=(12, 7.4), sharey=True)
    extra = {"A": "side brushes", "B": "top-edge brush", "C": "top pass"}
    for ax, (key, (b, *_)) in zip(axes, runs.items()):
        lanes_only = main_only(key, size)
        picture = np.where(~b.glass, 0, np.where(lanes_only.brushed, 1, np.where(b.brushed, 2, 3)))
        ax.imshow(picture, origin="lower", extent=(0, len(b.x) * CELL / 1000, 0, len(b.y) * CELL / 1000),
                  cmap=ListedColormap(["#d9d9d9", "#bcd8f8", AQUA, ORANGE]), vmin=0, vmax=3, interpolation="nearest")
        for x in lanes(b.B, b.brush):
            ax.annotate("", (x / 1000, 0.32), (x / 1000, (b.S - 260) / 1000), arrowprops=dict(arrowstyle="->", color=INK, lw=1.1))
        ax.set_title(f"{CONCEPTS[key]['title']}\nlanes {100 * lanes_only.coverage():.0f}%, with {extra[key]} {100 * b.coverage():.0f}%", fontsize=10)
        ax.set_xlabel("x along the row (m)")
        ax.grid(False)
    axes[0].set_ylabel("y up the slope (m)")
    fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in ("#bcd8f8", AQUA, ORANGE, "#d9d9d9")],
               labels=["main brush on the lanes (arrows)", "only by the side brushes, top-edge brush or top pass", "glass not brushed (none)", "frame face and gap"],
               loc="lower center", ncol=2, fontsize=10)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(HERE / "entry_06_coverage_maps.png", bbox_inches="tight")
    plt.close(fig)


def comparison(runs, size):
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.4))
    (time, cover), (mass, push) = axes
    keys = list(runs)
    for i, key in enumerate(keys):
        b, path = runs[key][:2]
        color, low_high = COLORS[key], mass_range(CONCEPTS[key])
        time.barh(i, path / SPEED, color=color, height=0.5)
        time.text(path / SPEED + 4, i, f"{path / SPEED:.0f} s", va="center")
        lanes_only = 100 * main_only(key, size).coverage()
        cover.barh(i, lanes_only, color=color, height=0.5)
        cover.barh(i, 100 * b.coverage() - lanes_only, left=lanes_only + 0.3, color=color, alpha=0.45, height=0.5)
        cover.text(102, i, f"{lanes_only:.0f}% + {100 * b.coverage() - lanes_only:.0f}%", va="center")
        mass.plot(low_high, (i, i), color=color, lw=9, solid_capstyle="butt")
        mass.text(low_high[1] + 0.6, i, f"{low_high[0]:.1f} to {low_high[1]:.1f} kg", va="center")
        for j, mu in enumerate(FRICTIONS):
            ends = [m * G_ACC * downforce_share(mu, 30) for m in low_high]
            y = i + (j - 1) * 0.25
            push.plot(ends, (y, y), color=color, lw=5, solid_capstyle="butt")
            push.text(ends[1] + 1.5, y, f"{ends[0]:.0f} to {ends[1]:.0f} N at friction {mu:.2f}", va="center", fontsize=9)
    for ax, title, end in ((time, "Driving time, without changes of mechanism (s)", 360), (cover, "Coverage of the glass: lanes + extra brush or pass (%)", 132),
                           (mass, "Mass range, estimate (kg)", 42), (push, "Least downforce at 30 deg over that mass range (N)", 145)):
        ax.set(xlim=(0, end), ylim=(2.6, -0.6), yticks=range(3), yticklabels=[f"Concept {k}" for k in keys])
        ax.set_title(title, fontsize=10.5, loc="left")
        ax.grid(axis="y", visible=False)
    cover.set_xticks(range(0, 101, 20))
    fig.tight_layout()
    fig.savefig(HERE / "entry_06_comparison.png", bbox_inches="tight")
    plt.close(fig)


def downforce_sources():
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    force = np.linspace(8, 90, 83)
    ax.axvspan(*(m * G_ACC * downforce_share(0.65, 30) for m in mass_range(CONCEPTS["B"])), color="#e9f7f3", lw=0)
    ax.text(42, 4300, "concept B at friction 0.65", ha="center", fontsize=9, color=MUTED)
    curves = [("small ducted fans, 70 mm", [fan_power(f, fans_needed(f)) for f in force], ORANGE)]
    curves += [(f"two open propellers, {d} m", [rotor_power(f, d) for f in force], c) for d, c in ((0.2, "#6aabf1"), (0.3, BLUE), (0.4, "#0f4a96"))]
    for name, power, color in curves:
        ax.plot(force, power, color=color)
        ax.text(91.5, power[-1], name, va="center", fontsize=9)
    ax.annotate("one more fan", (74.5, 4500), (60, 5250), fontsize=9, color=MUTED, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.set(xlabel="Downforce (N)", ylabel="Electric power (W)", xlim=(8, 118), ylim=(0, 5700), xticks=range(10, 91, 10))
    ax.set_title("Power for downforce: larger rotors need less, but none is free")
    fig.tight_layout()
    fig.savefig(HERE / "entry_06_downforce_sources.png", bbox_inches="tight")
    plt.close(fig)


def main():
    site = read_csv("mist_site_panel.csv", 1)
    size = float(site[8]["Value"]), float(site[7]["Value"]), 50.8
    runs = {key: run(key, size) for key in CONCEPTS}
    with open(ROOT / "data/processed/entry_06_concepts.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("concept", "lanes", "mechanism_changes", "turn_above_plate_deg", "turn_on_glass_deg", "path_mm", "time_s", "coverage_lanes",
                      "coverage", "rolled_before_brushing", "mass_low_kg", "mass_high_kg"))
        for key, (b, path, n, changes, degrees) in runs.items():
            out.writerow((key, n, changes, degrees, 0, f"{path:.1f}", f"{path / SPEED:.1f}", f"{main_only(key, size).coverage():.4f}",
                          f"{b.coverage():.4f}", f"{b.rolled_dirty():.4f}", *(f"{m:.3f}" for m in mass_range(CONCEPTS[key]))))
    with open(ROOT / "data/processed/entry_06_adaptability.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("module_length_mm", "module_width_mm", "row_gap_mm", "slope_gap_mm", "concept", "lanes", "time_s", "coverage"))
        for length, width, gap in ((1700, 1000, 0), (1700, 1000, 60), (2400, 1310, 0), (2400, 1310, 60)):
            for key in CONCEPTS:
                b, path, n, *_ = run(key, (width, length, gap), gap)
                out.writerow((length, width, gap, gap, key, n, f"{path / SPEED:.1f}", f"{b.coverage():.4f}"))
    coverage_maps(runs, size)
    comparison(runs, size)
    downforce_sources()


if __name__ == "__main__":
    main()
