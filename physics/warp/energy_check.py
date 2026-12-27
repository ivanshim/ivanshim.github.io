"""Check the energy conditions of the Alcubierre warp bubble with warpax.

    python3 -m venv venv && venv/bin/pip install warpax==1.6.1
    venv/bin/python energy_check.py        (about 4 minutes on 2 CPU cores)

Units are G = c = 1, bubble radius R = 1, sigma = 8. Speeds are fractions of c.
A negative margin means the condition is violated at that point.
"""
import jax.numpy as jnp
import numpy as np
from warpax import certify
from warpax.benchmarks import AlcubierreMetric
from warpax.energy_conditions import shape_function_mask
from warpax.geometry.grid import build_coord_batch
from warpax.grids import wall_clustered

NOISE = 1e-10
CONDITIONS = ("nec", "wec", "sec", "dec")


def check(speed, n):
    metric = AlcubierreMetric(v_s=speed, R=1.0, sigma=8.0)
    shape = (n, n, n)
    result = certify(metric, shape=shape)
    grid = wall_clustered(metric, [(-3, 3)] * 3, shape, a=1.2)
    coords = build_coord_batch(grid, t=0.0)
    # Wall = points where the shape function lies between 0.1 and 0.9
    wall = np.asarray(shape_function_mask(metric, coords, shape, f_low=0.1, f_high=0.9))
    wall = wall.ravel().astype(bool)
    row = f"{speed:5.2f} {n:4d}^3 {wall.sum():6d}"
    for c in CONDITIONS:
        m = np.asarray(getattr(result.frame_free, f"{c}_margins")).ravel()[wall]
        row += f"   {100 * (m < -NOISE).mean():5.1f}% ({m.min():8.4f})"
    print(row, flush=True)


print("speed   grid   wall" + "".join(f"   {c.upper()} fail (worst) " for c in CONDITIONS))
for v in (0.0, 0.01, 0.1, 0.5, 0.9, 2.0):
    check(v, 24)
for n in (36, 50):
    for v in (0.5, 2.0):
        check(v, n)
