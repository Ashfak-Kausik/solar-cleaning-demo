"""Draw the figures of entry 04 and save the plotted numbers.

Run from anywhere: python notebook/figures/make_entry_04_figures.py
The numbers go to data/processed/entry_04_plot_data.csv, where
checks/check_04_soiling_and_removal.py compares them with equations that it
derives separately. The chart style comes from the script of entry 02.
"""
import csv
import math
import re

import numpy as np

from make_entry_02_figures import AQUA, BLUE, GRAVITY, HERE, INK, MUTED, ORANGE, RED, ROOT, VIOLET, plt, read_csv

HAMAKER, GAP = 6.5e-20, 4e-10  # J and m, fused quartz and usual closest distance [R1]
TENSION, DENSITY = 0.072, 2650  # N/m [R4], kg/m3 [R5]
saved = []


def keep(figure, curve, xs, ys):
    saved.extend((figure, curve, f"{x:.6g}", f"{y:.6g}") for x, y in zip(xs, ys))


def forces():
    d = np.logspace(0, 3, 61)  # micrometres
    m = d * 1e-6
    curves = {
        "capillary force": (2 * math.pi * TENSION * m, BLUE),
        "van der Waals force": (HAMAKER * m / (12 * GAP ** 2), ORANGE),
        "weight": (DENSITY * GRAVITY * math.pi / 6 * m ** 3, AQUA),
    }
    fig, ax = plt.subplots(figsize=(9, 5.6))
    for name, (force, color) in curves.items():
        ax.loglog(d, force * 1e9, color=color)
        keep("forces_nN", name, d, force * 1e9)
    ax.text(30, 26000, "Capillary force (humid air)", color=INK, rotation=9)
    ax.text(30, 290, "Van der Waals force", color=INK, rotation=9)
    ax.text(50, 0.13, "Weight of a quartz grain", color=INK, rotation=25.5)
    for force, marker, color, label in ((1500, "o", ORANGE, "measured, van der Waals"), (2000, "D", BLUE, "measured, capillary"),
                                        (11000, "^", RED, "measured, electrostatic at 350 V")):
        ax.plot(20, force, marker, color=color, ms=8, mfc="none" if marker == "D" else color, mew=1.8, ls="none", label=label, zorder=5)
    ax.axvspan(1, 20, color=MUTED, alpha=0.08, lw=0)
    ax.text(4.5, 2e-5, "wind cannot remove\nthese sizes", color=MUTED, ha="center", fontsize=9)
    ax.set(xlabel="Particle diameter (micrometres)", ylabel="Force (nN)", xlim=(1, 1000), ylim=(1e-5, 1e6))
    ax.set_title("What holds a dust particle: formulas for a smooth sphere")
    ax.legend(loc="lower right", fontsize=9)
    fig.tight_layout()
    fig.savefig(HERE / "entry_04_adhesion_forces_vs_particle_size.png")
    plt.close(fig)


def water(masses, area, power, module):
    q = np.linspace(0, 2.5, 51)  # L/m2
    fig, ax = plt.subplots(figsize=(9, 5.4))
    ax.plot(q, q * area, color=BLUE)
    keep("water_mass_kg", "one fill", q, q * area)
    for mass in masses:
        ax.axhline(mass, color=MUTED, lw=1.2, ls=(0, (4, 3)))
        ax.text(0.03, mass + 0.35, f"robot of {mass:g} kg", color=MUTED, fontsize=9)
    per_area = power / module / 1000  # m3 per MWp to L/m2, for our module
    ax.axvspan(2.5 * per_area, 6 * per_area, color=VIOLET, alpha=0.13, lw=0)
    ax.text((2.5 + 6) / 2 * per_area, 23.4, "tractor cleaning", ha="center", fontsize=9)
    for x, label, dx in ((0.5, "low-water\nbrush robot", 0.1), (2.0, "semi-automated\ncleaning", 0.05)):
        ax.plot(x, x * area, "o", color=BLUE, ms=9, mec="white", mew=1.5, zorder=5)
        ax.text(x + dx, x * area - 2.9, label, ha="left", fontsize=9)
    ax.set(xlabel="Specific water consumption (L/m²)", ylabel="Water for the 2 x 2 block (kg)", xlim=(0, 2.5), ylim=(0, 26))
    ax.set_title("A full wash weighs as much as the robot")
    fig.tight_layout()
    fig.savefig(HERE / "entry_04_water_mass_vs_consumption.png")
    plt.close(fig)


def main():
    site, catalogue = read_csv("mist_site_panel.csv", 1), read_csv("catalogue.csv")
    masses = [float(re.match(r"[\d.]+", catalogue[i]["Mass (kg)"])[0]) for i in (1, 2, 6)]
    long, short = (float(site[i]["Value"]) / 1000 for i in (7, 8))
    forces()
    water(masses, float(site[63]["Value"]), float(site[31]["Value"]), long * short)
    with open(ROOT / "data/processed/entry_04_plot_data.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows([("figure", "curve", "x", "y"), *saved])


if __name__ == "__main__":
    main()
