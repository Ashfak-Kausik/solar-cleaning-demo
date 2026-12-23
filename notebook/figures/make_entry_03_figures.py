"""Draw the figures of entry 03 and save the plotted numbers.

Run from anywhere: python notebook/figures/make_entry_03_figures.py
The numbers go to data/processed/entry_03_plot_data.csv, where
checks/check_03_contact_mechanics_and_abrasion.py compares them with equations
that it derives separately. The chart style comes from the script of entry 02.
"""
import csv
import math
import re

import numpy as np

from make_entry_02_figures import (AQUA, BLUE, BLUES, GRAVITY, HERE, INK, MUTED, N_SAFE, ORANGE, RED, ROOT, VIOLET, plt,
                                   read_csv)

LENGTH, HEIGHT = 0.400, 0.100  # m, track length and centre of mass height, assumed in entry 02
BRUSH_FRICTION = (0.2, 0.4, 0.6, 0.8)  # assumed range, to be measured
saved = []


def keep(figure, curve, xs, ys):
    saved.extend((figure, curve, f"{x:.6g}", f"{y:.6g}") for x, y in zip(xs, ys))


def pressure_against_area(masses, tilt, load):
    area = np.linspace(100, 1000, 91)  # cm2, both tracks together
    peak = 1 + 6 * HEIGHT * math.tan(tilt) / LENGTH
    fig, ax = plt.subplots(figsize=(9, 5.4))
    for mass, color in zip(masses, (AQUA, ORANGE, BLUE)):
        mean = mass * GRAVITY * math.cos(tilt) / (area * 1e-4) / 1000
        ax.plot(area, mean, color=color, label=f"{mass:g} kg, mean")
        ax.plot(area, peak * mean, color=color, ls=(0, (4, 2)), label=f"{mass:g} kg, highest")
        enough = mass * GRAVITY * math.cos(tilt) / load * peak * 1e4
        ax.plot([enough], [load / 1000], "o", color=color, ms=8, mec="white", mew=1.5, zorder=5)
        ax.annotate(f"{enough:.0f} cm²", (enough, load / 1000), (enough + 8, load / 1000 + 0.35), fontsize=9,
                    bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
        keep("pressure_vs_area_kPa", f"{mass:g} kg mean", area, mean)
        keep("pressure_vs_area_kPa", f"{mass:g} kg peak", area, peak * mean)
    ax.axhline(load / 1000, color=RED, lw=1.4)
    ax.annotate("yardstick 3.6 kPa:\neven load on a whole module", (940, load / 1000), (900, 7.6), ha="center", fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.set(xlabel="Contact area of both tracks together (cm²)", ylabel="Contact pressure (kPa)",
           xlim=(100, 1000), ylim=(0, 14))
    ax.set_title("Track pressure falls with contact area. Dots: area that meets limit L4")
    ax.legend(fontsize=9, ncol=3, loc="upper right")
    fig.tight_layout()
    fig.savefig(HERE / "entry_03_pressure_vs_track_area.png")


def brush_force(masses, tilt, mu_track):
    normal = np.linspace(0, 20, 81)
    fig, ax = plt.subplots(figsize=(9, 5.8))
    for mu, color in zip(BRUSH_FRICTION, (MUTED, AQUA, ORANGE, VIOLET)):
        ax.plot(normal, mu * normal, color=color, lw=1.8)
        x = 13.6 if mu == 0.4 else 19.0
        ax.text(x, mu * x + 0.3, f"$μ_b$ = {mu:g}", ha="right", fontsize=9)
        keep("brush_force", f"mu_b {mu:g}", normal, mu * normal)
    for mass, color in zip(masses, BLUES):
        weight = mass * GRAVITY
        margin = mu_track * (weight * math.cos(tilt) - normal) / N_SAFE - weight * math.sin(tilt)
        inside = margin >= 0
        ax.plot(normal[inside], margin[inside], color=color, ls=(0, (5, 2)), lw=2.2)
        ax.plot([0], [margin[0]], "o", color=color, ms=8, mec="white", mew=1.5, clip_on=False, zorder=5)
        ax.annotate(f"{mass:g} kg: 0.085 G = {margin[0]:.1f} N", (0, margin[0]), (0.45, margin[0] + 0.45), fontsize=9)
        keep("brush_margin", f"{mass:g} kg", normal[inside], margin[inside])
    ax.set(xlabel="Brush normal force $N_b$ (N)", ylabel="Size of the brush force $F_b$ (N)", xlim=(0, 20), ylim=(0, 18.5))
    ax.set_title("If the brush pushes down the slope, stay below the dashed line of the robot's mass")
    fig.tight_layout()
    fig.savefig(HERE / "entry_03_brush_force_vs_normal_force.png")


def main():
    site, catalogue = read_csv("mist_site_panel.csv", skip=1), read_csv("catalogue.csv")
    tilt = math.radians(float(site[42]["Value"]))
    masses = [float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]) for i in (1, 2, 6)]
    hexagon = float(re.search(r"hexagon grooves [\d.]+/(\d\.\d+)", catalogue[16]["Why it matters for us"])[1])
    pressure_against_area(masses, tilt, float(site[23]["Value"]))
    brush_force(masses, tilt, hexagon)
    with open(ROOT / "data/processed/entry_03_plot_data.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["figure", "curve", "x", "y"])
        writer.writerows(saved)


if __name__ == "__main__":
    main()
