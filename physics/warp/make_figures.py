"""Draw the page's figures. Needs numpy, scipy and matplotlib."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from bubble_energy import EARTH, JUPITER, SUN, dfdr, mass_kg
from travel_time import PLACES, trip

BG, INK, MUTED, GRID = "#ffffff", "#191919", "#666666", "#e7e7e7"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"font.size": 12, "text.color": INK, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG,
    "axes.facecolor": BG, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "axes.titleweight": "bold", "axes.titlesize": 14,
    "axes.titlepad": 14})


def save(fig, name):
    fig.savefig(name, dpi=160, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


# 1. Where the negative energy sits
x = np.linspace(-1.6, 1.6, 801)
X, Y = np.meshgrid(x, x)
r = np.maximum(np.hypot(X, Y), 1e-12)
rho = (0.25 / (32 * np.pi)) * dfdr(r, 1, 8) ** 2 * Y**2 / r**2
fig, ax = plt.subplots(figsize=(7, 6))
cmap = LinearSegmentedColormap.from_list("b", [BG, "#9dc8f7", BLUE, "#0e3d7e"])
im = ax.imshow(rho / rho.max(), extent=[-1.6, 1.6, -1.6, 1.6], origin="lower", cmap=cmap)
ax.annotate("", (0.5, 0), (-0.5, 0), arrowprops=dict(arrowstyle="->", color=INK, lw=1.5))
ax.text(0, 0.08, "direction of travel", ha="center")
ax.set(title="The negative energy forms a ring around the ship",
       xlabel="Along the direction of travel (bubble radii)", ylabel="Sideways (bubble radii)")
fig.colorbar(im, ax=ax, shrink=0.8, label="Size of negative energy density (peak = 1)").outline.set_visible(False)
save(fig, "bubble-energy-density.png")

# 2. Negative mass against speed
v = np.logspace(-2, np.log10(2), 60)
fig, ax = plt.subplots(figsize=(8, 5.4))
for sigma, col, lab in ((8.0, ORANGE, "0.3 m wall"), (0.08, BLUE, "27 m wall")):
    k = -mass_kg(1, 100, sigma)
    ax.loglog(v, k * v**2, color=col, lw=2)
    ax.text(2.15, k * 4, lab, va="center")
for m, lab in ((EARTH, "Earth"), (JUPITER, "Jupiter"), (SUN, "Sun")):
    ax.axhline(m, color=MUTED, lw=0.8, ls=(0, (4, 4)))
    ax.text(0.0105, m * 1.15, lab, color=MUTED, va="bottom")
ax.set_xticks([0.01, 0.1, 1, 2], ["0.01c", "0.1c", "1c", "2c"])
ax.minorticks_off()
ax.set(title="Negative mass needed by a bubble 100 m in radius", xlabel="Bubble speed",
       ylabel="Size of negative mass (kg)", xlim=(0.01, 2))
save(fig, "negative-mass-vs-speed.png")

# 3. Ship time at 1 g
d = np.logspace(0, 8.3, 300)
fig, ax = plt.subplots(figsize=(8, 5))
ax.semilogx(d, trip(d)[0], color=BLUE, lw=2)
for name, dist in PLACES.items():
    s = trip(dist)[0]
    ax.plot(dist, s, "o", ms=8, color=BLUE, mec=BG, mew=2)
    left = dist > 10
    ax.annotate(f"{name}\n{s:.1f} years", (dist, s), (-10 if left else 30, 4 if left else -4),
                textcoords="offset points", ha="right" if left else "left", va="bottom" if left else "center")
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.set(title="Years aboard ship at a constant 1 g, stopping on arrival",
       xlabel="Distance (light years)", ylabel="Ship time (years)", ylim=(0, 42), xlim=(1, 2e8))
save(fig, "ship-time-at-1g.png")
