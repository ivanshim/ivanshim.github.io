"""Total negative energy of an Alcubierre bubble, as an equivalent mass.

The Eulerian energy density is
    rho = -(v^2 / 32 pi) (df/dr)^2 (y^2 + z^2) / r^2        (G = c = 1)
Integrating over all space leaves
    E = -(v^2 / 12) * integral of r^2 (df/dr)^2 dr
Needs numpy and scipy.
"""
import numpy as np
from scipy.integrate import quad

C, G = 299792458.0, 6.6743e-11
EARTH, JUPITER, SUN = 5.972e24, 1.898e27, 1.988e30


def dfdr(r, R, sigma):
    sech2 = lambda x: np.cosh(np.clip(x, -300, 300)) ** -2
    return sigma * (sech2(sigma * (r + R)) - sech2(sigma * (r - R))) / (2 * np.tanh(sigma * R))


def energy_geometric(v, R, sigma):
    w = 20 / sigma
    integral, _ = quad(lambda r: (r * dfdr(r, R, sigma)) ** 2, max(0, R - w), R + w,
                       points=[R], limit=500)
    return -v**2 / 12 * integral


def mass_kg(v, R, sigma):
    """R in metres, sigma in 1/metres, v as a fraction of c."""
    return energy_geometric(v, R, sigma) * C**2 / G


def wall_thickness(sigma):
    """Distance over which f falls from 0.9 to 0.1."""
    return 2 * np.arctanh(0.8) / sigma


if __name__ == "__main__":
    for sigma in (0.08, 8.0):
        print(f"\nR = 100 m, wall {wall_thickness(sigma):.2f} m")
        for v in (0.01, 0.1, 0.5, 1, 2):
            m = mass_kg(v, 100, sigma)
            print(f"  v = {v:4}c  {m:10.3e} kg = {m/EARTH:10.3g} Earths"
                  f" = {m/JUPITER:9.3g} Jupiters = {m/SUN:9.3g} Suns")
    # Check the reduced integral against a direct 3D sum
    x = np.linspace(-2, 2, 201)
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    r = np.maximum(np.sqrt(X**2 + Y**2 + Z**2), 1e-12)
    rho = -(0.25 / (32 * np.pi)) * dfdr(r, 1, 8) ** 2 * (Y**2 + Z**2) / r**2
    print(f"\ncheck: 3D sum {rho.sum() * (x[1]-x[0])**3:.9f}, integral {energy_geometric(.5, 1, 8):.9f}")
