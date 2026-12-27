"""Trip times with no warp: constant 1 g, flipping halfway, arriving at rest.

Flat spacetime; ignores the expansion of the universe, drag and radiation.
Fuel is for a perfect photon rocket (100% conversion of mass to light).
"""
import numpy as np

A = 9.80665 * (365.25 * 86400) / 299792458.0  # 1 g in light years / year^2
PLACES = {"Proxima Centauri": 4.25, "Centre of the Milky Way": 26_700,
          "Andromeda Galaxy": 2.5e6, "Virgo Cluster": 54e6}


def trip(d):
    ship = 2 / A * np.arccosh(1 + A * d / 2)
    earth = 2 / A * np.sinh(A * ship / 2)
    return ship, earth, np.exp(A * ship) - 1


if __name__ == "__main__":
    print(f"{'Destination':25}{'light years':>12}{'ship years':>12}{'Earth years':>14}{'kg fuel per kg':>16}")
    for name, d in PLACES.items():
        s, e, f = trip(d)
        print(f"{name:25}{d:12,.6g}{s:12.1f}{e:14,.0f}{f:16.2g}")
