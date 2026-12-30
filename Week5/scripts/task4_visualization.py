#!/usr/bin/env python3

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

FILES = [
    ROOT / "results/initial/occupancy_grid.npz",
    ROOT / "results/task3/occupancy_grid_005.npz"
]

def load_grid(path):
    with np.load(path) as d:
        return {
            "log_odds": d["log_odds"].copy(),
            "observed": d["observed"].copy(),
            "resolution": float(d["resolution_m"]),
            "ox": float(d["origin_x_m"]),
            "oy": float(d["origin_y_m"]),
            "width": int(d["width"]),
            "height": int(d["height"]),
            "frame": str(d["frame_id"])
        }

def draw(ax, grid, title):
    probability = 1 / (1 + np.exp(-grid["log_odds"]))
    masked = np.ma.masked_where(~grid["observed"], probability)

    extent = [
        grid["ox"],
        grid["ox"] + grid["width"] * grid["resolution"],
        grid["oy"],
        grid["oy"] + grid["height"] * grid["resolution"]
    ]

    ax.set_facecolor("#bdbdbd")

    im = ax.imshow(
        masked,
        origin="lower",
        extent=extent,
        interpolation="nearest",
        cmap="RdYlBu_r",
        vmin=0,
        vmax=1,
        aspect="equal"
    )

    # Vehicle/base_link origin
    ax.scatter(
        [0], [0], marker="*", s=170,
        c="lime", edgecolors="black",
        label="base_link origin", zorder=5
    )

    # Actual lower-left grid origin
    ax.scatter(
        [grid["ox"]], [grid["oy"]],
        marker="s", s=65,
        c="black", label="Grid lower-left origin",
        zorder=5
    )

    ax.set_title(title, fontsize=13, pad=12)
    ax.set_xlabel("X base (m)")
    ax.set_ylabel("Y base (m)")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(alpha=0.15)

    return im

grids = [load_grid(f) for f in FILES]

# Original map
fig, ax = plt.subplots(figsize=(9, 7))
im = draw(ax, grids[0], "Original Resolution: 0.10 m")
fig.colorbar(im, ax=ax, label="Occupancy Probability")
fig.tight_layout()
fig.savefig(OUT / "06_grid_original.png", dpi=220)
plt.close(fig)

# Fine map
fig, ax = plt.subplots(figsize=(9, 7))
im = draw(ax, grids[1], "Fine Resolution: 0.05 m")
fig.colorbar(im, ax=ax, label="Occupancy Probability")
fig.tight_layout()
fig.savefig(OUT / "07_grid_fine.png", dpi=220)
plt.close(fig)

# Comparison
fig = plt.figure(figsize=(16, 8))
gs = fig.add_gridspec(
    1, 3,
    width_ratios=[1, 1, 0.045],
    left=0.07, right=0.94,
    bottom=0.10, top=0.86,
    wspace=0.24
)

ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[0, 1])
cax = fig.add_subplot(gs[0, 2])

im = draw(ax1, grids[0], "Original: 0.10 m")
draw(ax2, grids[1], "Fine: 0.05 m")

fig.colorbar(im, cax=cax, label="Occupancy Probability")

fig.suptitle(
    "Week 5 - Occupancy Grid Resolution Comparison",
    fontsize=17,
    y=0.96
)

fig.savefig(
    OUT / "08_resolution_comparison.png",
    dpi=250,
    bbox_inches="tight"
)
plt.close(fig)

print("VISUALIZATION: PASS")
print("Generated 3 figures.")

