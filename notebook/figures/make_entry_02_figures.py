"""Draw the figures of entry 02 and save the plotted numbers.

Run from anywhere: python notebook/figures/make_entry_02_figures.py
The numbers go to data/processed/entry_02_plot_data.csv, where
checks/check_02_static_stability_on_inclined_surface.py compares them with
equations that it derives separately.
"""
import csv
import math
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GRAVITY = 9.81  # m/s2
N_SAFE = 1.5  # safety factor, site sheet row 65
ACCEL = 0.5  # m/s2, assumed, to be measured
BRUSH = 0.1  # brush force as a share of the weight, assumed, to be measured

INK, MUTED, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE, AQUA, VIOLET, RED = "#257de0", "#f47230", "#00b894", "#6a4ce2", "#ec4647"
BLUES = ["#6aabf1", "#257de0", "#0f4a96"]  # one hue, light to dark, for mass

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": MUTED,
    "axes.edgecolor": AXIS, "xtick.color": MUTED, "ytick.color": MUTED, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titlelocation": "left", "axes.titleweight": "bold",
    "lines.linewidth": 2, "legend.frameon": False, "axes.axisbelow": True, "savefig.dpi": 160,
    "axes.unicode_minus": False,
})
saved = []


def keep(figure, curve, xs, ys):
    saved.extend((figure, curve, f"{x:.6g}", f"{y:.6g}") for x, y in zip(xs, ys))


def read_csv(name, skip=0):
    with open(ROOT / "data/raw" / name, encoding="utf-8-sig", newline="") as f:
        for _ in range(skip):
            f.readline()
        return {int(r["#"]): r for r in csv.DictReader(f)}


def required_mu(tilt, n=1.0, accel=0.0, brush=0.0, down=0.0):
    """Friction needed when moving along the slope; forces as shares of the weight."""
    return n * (np.sin(tilt) + brush + accel / GRAVITY) / (np.cos(tilt) + down)


def required_downforce(mu, tilt, n, weight, brush=0.0):
    return np.maximum(0.0, n * (weight * math.sin(tilt) + brush) / mu - weight * math.cos(tilt))


def arrow(ax, start, vector, color, label, offset=(0, 0), ha="center"):
    end = (start[0] + vector[0], start[1] + vector[1])
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2.2, shrinkA=0, shrinkB=0, mutation_scale=15))
    ax.text(end[0] + offset[0], end[1] + offset[1], label, color=INK, ha=ha, va="center", fontsize=11)


def free_body(tilt):
    """Side view (robot heads up the slope) and view along the row (robot drives across)."""
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5.2))
    c, s = math.cos(tilt), math.sin(tilt)

    def at(y, z):  # panel coordinates to the drawing plane (world y, world z)
        return (y * c - z * s, y * s + z * c)

    def along(y, z):
        return at(y, z)

    def polygon(ax, points, **style):
        ax.add_patch(plt.Polygon([at(*p) for p in points], closed=True, **style))

    for ax, title in zip(axes, ("(a) Robot heads up the slope, seen from the side",
                                "(b) Robot drives across the slope, seen along the row")):
        polygon(ax, [(-3.6, -0.13), (4.2, -0.13), (4.2, 0), (-3.6, 0)], facecolor="#cce3fd", edgecolor=AXIS)
        foot = at(-3.6, -0.13)
        ax.plot([foot[0], foot[0] + 3.4], [foot[1]] * 2, color=AXIS, lw=1.2, ls="--")
        arc = np.linspace(0, tilt, 30)
        ax.plot(foot[0] + 1.9 * np.cos(arc), foot[1] + 1.9 * np.sin(arc), color=MUTED, lw=1.2)
        ax.text(foot[0] + 2.12, foot[1] + 0.38, "θ", color=INK, fontsize=12)
        base = at(-3.3, 1.7)
        for vector, name in (((0.85, 0), "y"), ((0, 0.85), "z")):
            tip = along(*vector)
            ax.annotate("", xy=(base[0] + tip[0], base[1] + tip[1]), xytext=base,
                        arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.3))
            ax.text(base[0] + 1.22 * tip[0], base[1] + 1.22 * tip[1], name, color=MUTED, ha="center", va="center")
        ax.set_title(title)
        ax.set_aspect("equal")
        ax.axis("off")

    # (a) side view: one track visible, brush at the front (uphill end)
    ax = axes[0]
    polygon(ax, [(-1.4, 0), (1.4, 0), (1.4, 0.42), (-1.4, 0.42)], facecolor="#d5d5d5", edgecolor=MUTED)
    polygon(ax, [(-1.2, 0.42), (1.2, 0.42), (1.2, 1.15), (-1.2, 1.15)], facecolor="#f3f3f3", edgecolor=MUTED)
    ax.add_patch(plt.Circle(at(1.85, 0.34), 0.34, facecolor="#e9e9e9", edgecolor=MUTED, hatch="///"))
    com = at(0, 0.8)
    arrow(ax, com, (0, -2.1), BLUE, "G", (0.24, 0.05))
    arrow(ax, at(0, 2.5), along(0, -1.3), VIOLET, "", (0, 0))
    ax.text(*at(0.36, 2.25), "$F_d$", fontsize=11, ha="center")
    arrow(ax, at(-0.33, -1.45), along(0, 1.45), AQUA, "", (0, 0))
    ax.text(*at(0.12, -1.62), "$N_1+N_2$", fontsize=11, ha="left")
    arrow(ax, at(-1.4, -0.32), along(1.9, 0), ORANGE, "", (0, 0))
    ax.text(*at(0.72, -0.4), "T", fontsize=11, ha="center")
    arrow(ax, at(3.15, -0.32), along(-1.3, 0), RED, "", (0, 0))
    ax.text(*at(3.4, -0.42), "$F_b$", fontsize=11, ha="center")
    ax.plot(*com, "o", color=INK, ms=7)
    ax.text(*at(-0.62, 0.8), "centre\nof mass", color=MUTED, fontsize=8, ha="center", va="center")
    ax.text(*at(1.85, 0.98), "brush", color=MUTED, fontsize=9, ha="center")
    ax.set_xlim(-4.3, 4.4)
    ax.set_ylim(-2.3, 3.4)

    # (b) view along the row: both tracks visible, lower track carries more
    ax = axes[1]
    for y in (-1.0, 1.0):
        polygon(ax, [(y - 0.24, 0), (y + 0.24, 0), (y + 0.24, 0.42), (y - 0.24, 0.42)],
                facecolor="#d5d5d5", edgecolor=MUTED)
    polygon(ax, [(-1.2, 0.42), (1.2, 0.42), (1.2, 1.15), (-1.2, 1.15)], facecolor="#f3f3f3", edgecolor=MUTED)
    arrow(ax, com, (0, -2.1), BLUE, "G", (0.24, 0.05))
    arrow(ax, at(0, 2.5), along(0, -1.3), VIOLET, "", (0, 0))
    ax.text(*at(0.36, 2.25), "$F_d$", fontsize=11, ha="center")
    for y, length, name, force in ((-1.0, 1.6, "$N_1$", "$T_1$"), (1.0, 0.85, "$N_2$", "$T_2$")):
        arrow(ax, at(y, -length), along(0, length), AQUA, "", (0, 0))
        ax.text(*at(y - 0.3, -length + 0.05), name, fontsize=11, ha="center")
        arrow(ax, at(y + 0.05, -0.32), along(0.55 + 0.35 * length, 0), ORANGE, "", (0, 0))
        ax.text(*at(y + 0.85 + 0.35 * length, -0.36), force, fontsize=11, ha="center")
    ax.plot(*com, "o", color=INK, ms=7)
    a, b = at(1.75, 0), at(1.75, 0.8)
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1.2))
    ax.plot(*zip(com, at(1.85, 0.8)), color=MUTED, lw=0.9, ls=":")
    ax.text(*at(2.05, 0.42), "$h_c$", color=INK, fontsize=11, ha="center", va="center")
    a, b = at(-1.0, 2.75), at(1.0, 2.75)
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1.2))
    ax.text(*at(0.0, 2.92), "$b_t$", color=INK, fontsize=11, ha="center")
    ax.set_xlim(-4.3, 4.4)
    ax.set_ylim(-2.3, 3.4)
    fig.text(0.5, 0.015, "G weight    N normal force    T tractive force (friction from the glass)    "
             "$F_b$ brush reaction, drawn positive (down the slope)    $F_d$ downforce.    Arrow lengths are not to scale.",
             ha="center", color=MUTED, fontsize=9)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(HERE / "entry_02_free_body_diagram.png")


def friction_against_tilt(tilt_site, wet):
    degrees = np.linspace(0, 30, 61)
    tilt = np.radians(degrees)
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    curves = [
        ("limit, no margin (n = 1)", dict(), BLUE, "-", -1),
        ("steady, n = 1.5", dict(n=N_SAFE), ORANGE, "-", 0),
        (f"n = 1.5, speeding up at {ACCEL} m/s²", dict(n=N_SAFE, accel=ACCEL), VIOLET, "-", 0),
        (f"n = 1.5, brush pushes down with {BRUSH:g} G", dict(n=N_SAFE, brush=BRUSH), RED, "-", 0),
    ]
    for name, options, color, style, _ in curves:
        y = required_mu(tilt, **options)
        ax.plot(degrees, y, color=color, ls=style, label=name)
        keep("mu_vs_tilt", name.replace("²", "2"), degrees, y)
    for value, name in wet:
        ax.axhline(value, color=MUTED, lw=1, ls=(0, (5, 4)))
        below = name.startswith("zigzag")
        ax.text(0.2, value - 0.008 if below else value + 0.008, f"{name}: {value:.2f}", color=MUTED,
                fontsize=8.5, va="top" if below else "bottom")
    ax.axvline(tilt_site, color=AXIS, lw=1.2)
    ax.text(tilt_site - 0.25, 0.02, f"MIST Site A, {tilt_site:g} deg", color=MUTED, fontsize=9, ha="right")
    ax.set(xlim=(0, 30), ylim=(0, 1.1), xlabel="Tilt (deg)", ylabel="Required static friction coefficient")
    ax.set_title("Required friction rises with tilt. Dashed lines: measured wet values")
    ax.legend(loc="upper left", fontsize=9, bbox_to_anchor=(0.0, 1.0), ncol=2)
    fig.tight_layout()
    fig.savefig(HERE / "entry_02_required_friction_vs_tilt.png")


def downforce_against_mu(tilt_site, masses):
    mu = np.linspace(0.25, 0.90, 66)
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
    for ax, degrees in zip(axes, (tilt_site, 30.0)):
        for (mass, name), color in zip(masses, BLUES):
            y = required_downforce(mu, math.radians(degrees), N_SAFE, mass * GRAVITY)
            ax.plot(mu, y, color=color, label=f"{mass:g} kg (mass of {name})")
            keep(f"downforce_vs_mu_{degrees:g}deg", f"{mass:g} kg", mu, y)
        zero = N_SAFE * math.tan(math.radians(degrees))
        ax.plot([zero], [0], "o", color=INK, ms=6, clip_on=False, zorder=5)
        ax.annotate(f"none needed\nabove {zero:.3f}", (zero, 0), (min(zero, 0.82), 62), ha="center", fontsize=9, color=INK,
                    arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
        ax.set(xlabel="Available static friction coefficient", xlim=(0.25, 0.9), ylim=(0, 420))
        ax.set_title(f"Tilt {degrees:g} deg" + (" (MIST Site A)" if degrees == tilt_site else " (top of the envelope)"))
    axes[0].set_ylabel("Required downforce (N)")
    axes[0].legend(fontsize=9)
    fig.suptitle("Downforce needed with n = 1.5 and no brush force", x=0.01, ha="left", fontsize=11, color=MUTED)
    fig.tight_layout()
    fig.savefig(HERE / "entry_02_required_downforce_vs_friction.png")


def tipping_against_sliding(tilt_site, wet):
    ratio = np.linspace(0.2, 4, 153)
    fig, ax = plt.subplots(figsize=(9, 5.4))
    y = np.degrees(np.arctan(1 / ratio))
    ax.plot(ratio, y, color=BLUE, label="tips at this tilt")
    keep("tipping", "tips at", ratio, y)
    for (value, name), color in zip(wet, (ORANGE, AQUA, VIOLET)):
        slide = math.degrees(math.atan(value))
        ax.plot([0.2, 4], [slide] * 2, color=color, lw=1.6)
        low = slide < tilt_site
        ax.text(0.25 if low else 3.98, slide - 1 if low else slide + 0.8, f"slides at {slide:.1f} deg, friction {value:.2f} ({name})",
                ha="left" if low else "right", va="top" if low else "bottom", fontsize=9)
        ax.plot([1 / value], [slide], "o", color=color, ms=8, mec="white", mew=1.5, zorder=5)
        keep("tipping", f"crossing {value:g}", [1 / value], [slide])
    ax.axhline(tilt_site, color=AXIS, lw=1.2)
    ax.text(0.25, tilt_site + 0.8, f"MIST Site A, {tilt_site:g} deg", color=MUTED, fontsize=9)
    ax.annotate("tips at this tilt", (0.62, math.degrees(math.atan(1 / 0.62))), (0.9, 66), fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.set(xlabel="Centre of mass height divided by lever arm, $h_c/d$", ylabel="Tilt (deg)", xlim=(0.2, 4), ylim=(0, 80))
    ax.set_title("Left of each dot the robot slides first, right of it the robot tips first")
    fig.tight_layout()
    fig.savefig(HERE / "entry_02_tipping_vs_sliding.png")


def friction_against_pressure(series, tilt_site, design_load):
    fig, ax = plt.subplots(figsize=(9, 5.2))
    pressure = [d * 1000 * GRAVITY / 1000 for d in series["density"]]  # g/mm2 to kPa
    for name, color, marker in (("dry", BLUE, "s"), ("wet", ORANGE, "o")):
        ax.plot(pressure, series[name], color=color, marker=marker, ms=8, lw=0, label=f"{name}, measured (#16)")
        for x, y in zip(pressure, series[name]):
            ax.text(x + 0.3, y, f"{y:.2f}", ha="left", va="center", fontsize=9)
        keep("mu_vs_pressure_kPa", name, pressure, series[name])
    for value, name in ((1.5 * math.tan(math.radians(tilt_site)), "needed with n = 1.5"),
                        (math.tan(math.radians(tilt_site)), "needed at the limit")):
        ax.axhline(value, color=MUTED, lw=1, ls=(0, (5, 4)))
        ax.text(16.6, value + 0.008, f"{name}: {value:.3f}", ha="right", fontsize=9, color=MUTED)
    ax.axvspan(0, pressure[0], color="#f3f3f3", lw=0)
    ax.text(pressure[0] / 2, 0.12, "no data\nbelow\n4.3 kPa", ha="center", fontsize=9, color=MUTED)
    ax.axvline(design_load / 1000, color=RED, lw=1.4)
    ax.text(design_load / 1000 + 0.95, 0.03, "3.6 kPa: derived design load of the module", fontsize=9, color=INK)
    ax.set(xlabel="Nominal contact pressure (kPa)", ylabel="Static friction coefficient", xlim=(0, 19), ylim=(0, 0.95))
    ax.set_title("Measured rubber friction falls as contact pressure rises")
    ax.legend(loc="upper right", fontsize=9, ncol=2)
    fig.tight_layout()
    fig.savefig(HERE / "entry_02_friction_vs_pressure.png")


def main():
    site, catalogue = read_csv("mist_site_panel.csv", skip=1), read_csv("catalogue.csv")
    tilt_site = float(site[42]["Value"])
    text = catalogue[16]["Why it matters for us"]
    hexagon = float(re.search(r"hexagon grooves [\d.]+/(\d\.\d+)", text)[1])
    zigzag = float(re.search(r"zigzag [\d.]+/(\d\.\d+)", text)[1])
    a35 = float(re.search(r"mu (\d\.\d+)", catalogue[15]["Why it matters for us"])[1])
    rows = re.search(r"area density ([\d., ]+) g/mm2: wet ([\d., ]+); dry ([\d., ]+) \(", text).groups()
    series = dict(zip(("density", "wet", "dry"), ([float(v) for v in r.split(",")] for r in rows)))
    lowest = min(series["wet"])
    free_body(math.radians(tilt_site))
    friction_against_tilt(tilt_site, [(hexagon, "hexagon tread (#16)"), (zigzag, "zigzag tread (#16)"),
                                      (a35, "Shore A35 belt (#15)"), (lowest, "17.5 kPa contact pressure (#16)")])
    masses = [(float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]), f"#{i}") for i in (1, 2, 6)]
    downforce_against_mu(tilt_site, masses)
    tipping_against_sliding(tilt_site, [(hexagon, "hexagon, wet"), (a35, "Shore A35, wet"),
                                        (lowest, "17.5 kPa, wet")])
    friction_against_pressure(series, tilt_site, float(site[23]["Value"]))
    with open(ROOT / "data/processed/entry_02_plot_data.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["figure", "curve", "x", "y"])
        writer.writerows(saved)


if __name__ == "__main__":
    main()
