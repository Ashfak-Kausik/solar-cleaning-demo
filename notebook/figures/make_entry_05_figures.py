"""Simulate the coverage of entry 05, draw its figures and save the numbers.

Run from anywhere: python notebook/figures/make_entry_05_figures.py
The robot moves in small steps over a 5 mm grid. Every step marks the glass under
the brush, and notes where a track rolls on glass that is not brushed yet.
Results go to data/processed/entry_05_coverage.csv and entry_05_plot_data.csv.
checks/check_05_coverage_and_kinematics.py compares them with an exact sum of
rectangles that it works out separately.
"""
import csv
import math

import numpy as np
from matplotlib.colors import ListedColormap

from make_entry_02_figures import AQUA, BLUE, BLUES, HERE, INK, MUTED, ORANGE, RED, ROOT, plt, read_csv

# Example sizes in mm. All assumed, to be decided or measured.
CELL = 5  # grid cell, also the step of the robot
BRUSH, STRIP = 600, 43.6  # brush length and contact width (entry 03)
TRACK, GAUGE = 400, 300  # entry 02
WIDTHS = {"6.2": 31.6, "12.7": 64.8, "20": 102.0}  # track width for each robot mass in kg that meets limit L4 (entry 03)
FACE = 10  # frame face width b_f, NULL at the site, assumed here; coverage counts glass, not frame
OFFSET = 100  # from the end of the tracks to the middle of the brush contact
MARGIN = 50  # the tracks stay this far from every edge
SLOPE_GAP = 20  # NULL at the site, assumed here
OVERLAP = 50  # smallest overlap we accept
SPEED = 200  # mm/s, entry 03


def lanes(size, brush=BRUSH, overlap=OVERLAP):
    """Middle of every lane, spread evenly so that the outer lanes end at the edges."""
    n = max(1, math.ceil((size - overlap) / (brush - overlap) - 1e-9))
    return [size / 2] if n == 1 else [brush / 2 + i * (size - brush) / (n - 1) for i in range(n)]


class Block:
    def __init__(self, module_w, module_l, gap_x, gap_y=SLOPE_GAP, face=FACE, width=WIDTHS["12.7"],
                 brush=BRUSH, track=TRACK, gauge=GAUGE):
        self.width, self.brush, self.track, self.gauge = width, brush, track, gauge  # entry 06 uses other robot sizes
        self.B, self.S = 2 * module_w + gap_x, 2 * module_l + gap_y
        self.x, self.y = (np.arange(int(self.B // CELL) + 1) + 0.5) * CELL, (np.arange(int(self.S // CELL) + 1) + 0.5) * CELL
        def visible(axis, size, gap):  # glass between the frame faces of the two modules
            return np.any([(axis > a + face) & (axis < a + size - face) for a in (0, size + gap)], axis=0)

        in_x, in_y = visible(self.x, module_w, gap_x), visible(self.y, module_l, gap_y)
        self.glass = in_y[:, None] & in_x[None, :]
        self.brushed = np.zeros_like(self.glass)
        self.rolled = np.zeros_like(self.glass)  # a track rolled here before the brush came

    def cut(self, axis, a, b):
        return slice(*np.searchsorted(axis, (a, b)))

    def mark(self, grid, x0, x1, y0, y1):
        grid[self.cut(self.y, y0, y1), self.cut(self.x, x0, x1)] = True

    def pose(self, x, y, along="y", brush=True, second=False, side=False):
        """x, y is the middle of the tracks. The brush sits at the lower end (y) or the left end (x)."""
        reach, WIDTH = self.track / 2 + OFFSET, self.width
        BRUSH, TRACK, GAUGE = self.brush, self.track, self.gauge
        for s in (-1, 1):
            t = (x + s * GAUGE / 2 - WIDTH / 2, x + s * GAUGE / 2 + WIDTH / 2, y - TRACK / 2, y + TRACK / 2)
            if along == "x":
                t = (x - TRACK / 2, x + TRACK / 2, y + s * GAUGE / 2 - WIDTH / 2, y + s * GAUGE / 2 + WIDTH / 2)
            part = self.cut(self.y, *t[2:]), self.cut(self.x, *t[:2])
            self.rolled[part] |= ~self.brushed[part]
        ends = ([-1] if brush else []) + ([1] if second else [])
        for e in ends:
            if along == "y":
                self.mark(self.brushed, x - BRUSH / 2, x + BRUSH / 2, y + e * reach - STRIP / 2, y + e * reach + STRIP / 2)
            else:
                self.mark(self.brushed, x + e * reach - STRIP / 2, x + e * reach + STRIP / 2, y - BRUSH / 2, y + BRUSH / 2)
        if side:  # one brush on each side, as far out as the ends of the main brush, along the whole robot
            for s in (-1, 1):
                self.mark(self.brushed, x + s * BRUSH / 2 - STRIP / 2, x + s * BRUSH / 2 + STRIP / 2, y - reach, y + TRACK / 2 + MARGIN)

    def drive(self, start, end, **how):
        steps = max(1, math.ceil(max(abs(end[0] - start[0]), abs(end[1] - start[1])) / CELL))
        for i in range(steps + 1):
            self.pose(*(a + (b - a) * i / steps for a, b in zip(start, end)), **how)
        return abs(end[0] - start[0]) + abs(end[1] - start[1])

    def coverage(self):
        return (self.brushed & self.glass).sum() / self.glass.sum()

    def rolled_dirty(self):
        return (self.rolled & self.glass).sum() / self.glass.sum()


def slope_lanes(block, order="top", second=False, side=False, mirror=False):
    """Lanes up and down the slope, then one pass along the lower edge (Q9).

    The brush reaches the lower edge, the tracks stop below the upper edge. The brush is
    lifted on every move that does not clean (Q12)."""
    low, high = block.track / 2 + OFFSET, block.S - MARGIN - block.track / 2
    path, xs = 0, lanes(block.B, block.brush)[::-1] if mirror else lanes(block.B, block.brush)
    y = low if order == "snake_bottom" else high
    if order == "top_placed_low":  # a person places the robot at the lower edge; it climbs with the brush lifted
        path += block.drive((xs[0], low), (xs[0], high), brush=False)
    for i, x in enumerate(xs):
        if i:
            path += block.drive((xs[i - 1], y), (x, y), brush=False, side=side)
        if order.startswith("top"):
            path += block.drive((x, high), (x, low), second=second)
            if i < len(xs) - 1:
                path += block.drive((x, low), (x, high), brush=False)
        else:
            other = low if y == high else high
            path += block.drive((x, y), (x, other), second=second)
            y = other
    if not order.startswith("top") and y == high:  # drive down with the brush lifted
        path += block.drive((xs[-1], high), (xs[-1], low), brush=False)
    path += block.drive((xs[-1], low), (xs[0], low))
    return path, len(xs)


def row_lanes(block, same_side=False):
    """Lanes along the row, starting at the top. The brush is at the left end of the robot."""
    left, right = TRACK / 2 + OFFSET, block.B - MARGIN - TRACK / 2
    path, x, ys = 0, right, lanes(block.S)[::-1]
    for i, y in enumerate(ys):
        if i:
            path += block.drive((x, ys[i - 1]), (x, y), along="x", brush=False)
        other = left if x == right else right
        path += block.drive((x, y), (other, y), along="x")
        x = other
        if same_side and i < len(ys) - 1:
            path += block.drive((x, y), (right, y), along="x", brush=False)
            x = right
    return path, len(ys)


def top_pass(block, both):
    """Extra pass with the robot turned across the slope, close to the upper edge."""
    y, left, right = block.S - BRUSH / 2, TRACK / 2 + OFFSET, block.B - MARGIN - TRACK / 2
    last, low, high = lanes(block.B)[-1], TRACK / 2 + OFFSET, block.S - MARGIN - TRACK / 2
    path = block.drive((last, low), (last, high), brush=False)  # climb back up on brushed glass, then point along the row
    path += abs(last - right) + abs(high - y) + block.drive((right, y), (left, y), along="x")
    if both:  # turned the other way, the brush is at the right end
        path += block.drive((left, y), (block.B - left, y), along="x", brush=False, second=True)
    return path


def simulate(size, width=WIDTHS["12.7"]):
    runs = {}

    def run(name, plan, extra=None):
        block = Block(*size, width=width)
        path, n = plan(block)
        if extra:
            path += extra(block)
        runs[name] = (block, path, n)

    run("slope lanes, snake from the bottom", lambda b: slope_lanes(b, "snake_bottom"))
    run("slope lanes, snake from the top", lambda b: slope_lanes(b, "snake_top"))
    run("slope lanes, each from the top", lambda b: slope_lanes(b, "top"))
    run("slope lanes, each from the top, placed low", lambda b: slope_lanes(b, "top_placed_low"))
    run("row lanes, snake from the top", row_lanes)
    run("row lanes, each from the right", lambda b: row_lanes(b, True))
    run("second brush at the uphill end", lambda b: slope_lanes(b, "top", second=True))
    run("side brushes during the lane change", lambda b: slope_lanes(b, "top", side=True))
    run("top pass, one heading", lambda b: slope_lanes(b, "top", mirror=True), lambda b: top_pass(b, False))
    run("top pass, two headings", lambda b: slope_lanes(b, "top", mirror=True), lambda b: top_pass(b, True))
    return runs


def coverage_maps(runs):
    chosen = [("slope lanes, each from the top", "Lanes up and down (Q10)"), ("row lanes, snake from the top", "Lanes along the row"),
              ("top pass, one heading", "Up and down, plus top pass,\none heading"), ("side brushes during the lane change", "Up and down, plus\nside brushes"),
              ("second brush at the uphill end", "Up and down, plus second\nbrush at the uphill end")]
    fig, axes = plt.subplots(1, 5, figsize=(14.5, 6.6), sharey=True)
    for ax, (name, title) in zip(axes, chosen):
        b = runs[name][0]
        picture = np.where(~b.glass, 0, np.where(b.brushed, 1, 2))
        ax.imshow(picture, origin="lower", extent=(0, len(b.x) * CELL / 1000, 0, len(b.y) * CELL / 1000),
                  cmap=ListedColormap(["#d9d9d9", "#bcd8f8", ORANGE]), vmin=0, vmax=2, interpolation="nearest")
        ax.set_title(f"{title}\n{100 * b.coverage():.0f}% covered" if "\n" in title else f"{title}\n\n{100 * b.coverage():.0f}% covered", fontsize=10)
        ax.set_xlabel("x along the row (m)")
        ax.grid(False)
    axes[0].set_ylabel("y up the slope (m)")
    fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in ("#bcd8f8", ORANGE, "#d9d9d9")],
               labels=["brushed glass", "glass not brushed", "frame face and gap"], loc="lower center", ncol=3, fontsize=10)
    fig.tight_layout(rect=(0, 0.06, 1, 0.98))
    fig.savefig(HERE / "entry_05_coverage_maps.png", bbox_inches="tight")
    plt.close(fig)


def rolled_maps(runs):
    chosen = [("slope lanes, snake from the bottom", "Snake, from the bottom"), ("slope lanes, snake from the top", "Snake, from the top"),
              ("slope lanes, each from the top", "Each lane from the top"), ("slope lanes, each from the top, placed low", "Each lane from the top,\nrobot placed low")]
    fig, axes = plt.subplots(1, 4, figsize=(12, 6.4), sharey=True)
    for ax, (name, title) in zip(axes, chosen):
        b = runs[name][0]
        picture = np.where(~b.glass, 0, np.where(b.rolled, 2, 1))
        ax.imshow(picture, origin="lower", extent=(0, len(b.x) * CELL / 1000, 0, len(b.y) * CELL / 1000),
                  cmap=ListedColormap(["#d9d9d9", "#e9eef4", RED]), vmin=0, vmax=2, interpolation="nearest")
        ax.set_title((title if "\n" in title else title + "\n") + f"\n{100 * b.rolled_dirty():.1f}% of the glass", fontsize=10)
        ax.set_xlabel("x along the row (m)")
        ax.grid(False)
    axes[0].set_ylabel("y up the slope (m)")
    fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in (RED, "#e9eef4", "#d9d9d9")],
               labels=["a track rolled here before the brush came", "brushed first, or never rolled on", "frame face and gap"], loc="lower center", ncol=3, fontsize=10)
    fig.tight_layout(rect=(0, 0.06, 1, 0.98))
    fig.savefig(HERE / "entry_05_tracks_on_dirty_glass.png", bbox_inches="tight")
    plt.close(fig)


def mean_slide(length, gauge, angle, driven=True, points=400):
    """Mean sliding distance of the contact area when the robot turns on the spot (narrow tracks)."""
    y = (np.arange(points) + 0.5) / points * length - length / 2
    across = 0 if driven else gauge / 2  # driven belts cancel the motion along the track
    return angle * np.hypot(y, across).mean()


def turning(saved):
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5), sharey=True)
    lengths = np.linspace(0, 600, 61)
    axes[0].plot(lengths, [mean_slide(v, 0, math.pi / 2) for v in lengths], color=BLUE, label="mean over the track")
    axes[0].plot(lengths, math.pi / 2 * lengths / 2, color=ORANGE, label="at the ends of the track")
    saved += [("slide_vs_length", "mean", v, mean_slide(v, 0, math.pi / 2)) for v in lengths]
    saved += [("slide_vs_length", "ends", v, math.pi / 2 * v / 2) for v in lengths]
    axes[0].plot(TRACK, mean_slide(TRACK, 0, math.pi / 2), "o", color=BLUE, ms=8)
    axes[0].annotate("400 mm: our example tracks,\n32, 65 and 102 mm wide", (TRACK, mean_slide(TRACK, 0, math.pi / 2)), (425, 62), fontsize=9, ha="center",
                     arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    axes[0].set(xlabel="Track contact length (mm)", ylabel="Sliding distance per 90 deg turn (mm)", xlim=(0, 600), ylim=(0, 500))
    axes[0].set_title("Longer tracks slide more")
    axes[0].legend(loc="upper left")
    gauges = np.linspace(0, 600, 61)
    for length, color in zip((200, 400, 600), BLUES):
        for driven, style in ((True, "-"), (False, (0, (4, 2)))):
            values = [mean_slide(length, v, math.pi / 2, driven) for v in gauges]
            axes[1].plot(gauges, values, color=color, ls=style)
            saved += [("slide_vs_gauge", f"{length} {'driven' if driven else 'locked'}", g, v) for g, v in zip(gauges, values)]
        axes[1].text(8, mean_slide(length, 0, math.pi / 2) - 20, f"track {length} mm", fontsize=9, color=INK)
    axes[1].plot([], [], color=MUTED, label="tracks driven in opposite directions")
    axes[1].plot([], [], color=MUTED, ls=(0, (4, 2)), label="tracks locked (fault, or turned by hand)")
    axes[1].set(xlabel="Track gauge (mm)", xlim=(0, 600))
    axes[1].set_title("The gauge matters only if the tracks are locked")
    axes[1].legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    fig.savefig(HERE / "entry_05_sliding_per_turn.png")
    plt.close(fig)


def wear_map(length=TRACK, width=WIDTHS["12.7"], gauge=GAUGE, angle=math.pi / 2, steps=360, cell=5):
    """Sliding distance that each spot of glass feels in one turn on the spot, in mm."""
    r = np.hypot(length / 2, gauge / 2 + width / 2)
    axis = np.arange(-r, r, cell) + cell / 2
    X, Y = np.meshgrid(axis, axis)
    slide = np.zeros_like(X)
    for i in range(steps):
        a = angle * (i + 0.5) / steps
        u, v = X * math.cos(a) + Y * math.sin(a), -X * math.sin(a) + Y * math.cos(a)  # robot axes: u across, v along
        off = np.abs(u) - gauge / 2
        slide += np.where((np.abs(off) < width / 2) & (np.abs(v) < length / 2), np.hypot(off, v), 0) * angle / steps
    return slide


def main():
    site = read_csv("mist_site_panel.csv", 1)
    size = float(site[8]["Value"]), float(site[7]["Value"]), 50.8
    by_mass = {mass: simulate(size, width) for mass, width in WIDTHS.items()}
    runs = by_mass["12.7"]
    with open(ROOT / "data/processed/entry_05_coverage.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("plan", "lanes", "path_mm", "time_s", "coverage", *(f"rolled_before_brushing_{m}kg" for m in WIDTHS)))
        for name, (b, path, n) in runs.items():
            out.writerow((name, n, f"{path:.1f}", f"{path / SPEED:.1f}", f"{b.coverage():.4f}",
                          *(f"{r[name][0].rolled_dirty():.4f}" for r in by_mass.values())))
    coverage_maps(runs)
    rolled_maps(runs)
    saved = []
    turning(saved)
    with open(ROOT / "data/processed/entry_05_plot_data.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows([("figure", "curve", "x", "y"), *((a, b, f"{x:.6g}", f"{y:.6g}") for a, b, x, y in saved)])


if __name__ == "__main__":
    main()
