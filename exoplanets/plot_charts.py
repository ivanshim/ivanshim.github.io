#!/usr/bin/env python3
"""Draw the page's two charts from habitable_worlds.csv.

Usage: pip install pandas numpy matplotlib && python plot_charts.py
Run find_habitable_worlds.py first.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from find_habitable_worlds import OUTPUT, limit

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
                     "axes.edgecolor": GRID, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.labelcolor": MUTED})
KINDS = ((True, BLUE, "o", "Radius measured"), (False, ORANGE, "D", "Mass only"))

d = pd.read_csv(OUTPUT)
d = d[d.conservative & ~d.controversial]


def clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)


def zone_chart():
    fig, ax = plt.subplots(figsize=(9, 6.6))
    t = np.linspace(2400, 6000, 300)
    ax.fill_betweenx(t, limit("early_mars", t), limit("recent_venus", t), color="#eef6ee", lw=0)
    ax.fill_betweenx(t, limit("maximum_greenhouse", t), limit("runaway_greenhouse", t),
                     color="#cfe8d1", lw=0)
    for measured, colour, marker, name in KINDS:
        p = d[d.radius_measured == measured]
        ax.scatter(p.starlight, p.st_teff, s=75, c=colour, marker=marker,
                   edgecolors="white", linewidths=1.5, label=name, zorder=3)
    ax.scatter([1], [5772], s=110, c=INK, marker="*", zorder=3)
    ax.annotate("Earth", (1, 5772), xytext=(9, -4), textcoords="offset points")
    labels = {"TRAPPIST-1 e": (-46, -4), "TOI-700 d": (36, -4), "Kepler-442 b": (0, 11),
              "Kepler-62 f": (0, 11), "Proxima Cen b": (4, -18), "Kepler-1229 b": (0, 11)}
    for r in d[d.pl_name.isin(labels)].itertuples():
        ax.annotate(r.pl_name, (r.starlight, r.st_teff), xytext=labels[r.pl_name],
                    textcoords="offset points", ha="center", fontsize=10)
    ax.text(0.70, 5380, "Conservative zone", ha="center", color=MUTED)
    ax.text(1.40, 5380, "Optimistic\nzone", ha="center", va="center", color=MUTED)
    ax.set_xlim(1.9, 0.15)
    ax.set_ylim(2400, 6000)
    ax.set_xlabel("Starlight received (Earth = 1), warmer to the left")
    ax.set_ylabel("Star temperature (K)")
    ax.legend(frameon=False, loc="lower left")
    clean(ax)
    ax.set_title("Most of the 22 candidates orbit cool red stars", loc="left", pad=12,
                 fontweight="bold")
    fig.savefig("habitable-zone.png", dpi=170, bbox_inches="tight")


def distance_chart():
    p = d.sort_values("distance_ly", ascending=False).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(9, 7.6))
    for measured, colour, marker, name in KINDS:
        q = p[p.radius_measured == measured]
        ax.scatter(q.distance_ly, q.index, s=75, c=colour, marker=marker,
                   edgecolors="white", linewidths=1.5, label=name, zorder=3)
    ax.set_yticks(p.index, p.pl_name)
    ax.tick_params(axis="y", labelcolor=INK)
    ax.set_xscale("log")
    ax.set_xlim(3, 2000)
    ax.set_xticks([4, 10, 40, 100, 400, 1000], ["4", "10", "40", "100", "400", "1,000"])
    ax.minorticks_off()
    ax.set_xlabel("Distance from Earth (light-years, log scale)")
    ax.grid(color=GRID, lw=0.8)
    ax.legend(loc="lower left", facecolor="white", edgecolor="none", framealpha=1)
    clean(ax)
    ax.set_title("The nearest candidates have no measured radius", loc="left", pad=12,
                 fontweight="bold")
    fig.savefig("distances.png", dpi=170, bbox_inches="tight")


zone_chart()
distance_chart()
