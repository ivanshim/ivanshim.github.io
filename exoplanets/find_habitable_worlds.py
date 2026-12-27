#!/usr/bin/env python3
"""Find small planets in the habitable zone, using the NASA Exoplanet Archive.

Usage:
    pip install pandas numpy
    python find_habitable_worlds.py              # download today's table, then filter
    python find_habitable_worlds.py --offline    # reuse the saved snapshot

Writes habitable_worlds.csv (every small planet in the optimistic zone).

Method
  Size   radius <= 1.6 Earths if the planet transits (radius measured),
         otherwise mass (usually a minimum) <= 5 Earths.
  Zone   Kopparapu et al. habitable-zone limits, which depend on star temperature.
         Conservative: runaway greenhouse to maximum greenhouse.
         Optimistic:   recent Venus to early Mars.
  Light  the archive's own value if given, else luminosity / distance^2.

Data: NASA Exoplanet Archive, table "pscomppars".
"""
import sys
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

SNAPSHOT = "nasa_pscomppars_snapshot.csv"
OUTPUT = "habitable_worlds.csv"
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
COLUMNS = ("pl_name,hostname,pl_rade,pl_bmasse,pl_bmasselim,pl_bmassprov,pl_orbper,"
           "pl_orbsmax,pl_orbeccen,pl_insol,st_teff,st_rad,st_mass,st_lum,"
           "sy_dist,discoverymethod,disc_year,tran_flag,pl_controv_flag")

# S(T) = c0 + c1*t + c2*t^2 + c3*t^3 + c4*t^4, where t = T_star - 5780 K.
# Runaway-greenhouse coefficients are for a 1 Earth-mass planet.
LIMITS = {
    "recent_venus":       (1.776, 2.136e-4, 2.533e-8, -1.332e-11, -3.097e-15),
    "runaway_greenhouse": (1.107, 1.332e-4, 1.580e-8, -8.308e-12, -1.931e-15),
    "maximum_greenhouse": (0.356, 6.171e-5, 1.698e-9, -3.198e-12, -5.575e-16),
    "early_mars":         (0.320, 5.547e-5, 1.526e-9, -2.874e-12, -5.011e-16),
}


def limit(name, teff):
    """Starlight (Earth = 1) at a zone edge. The fit is valid for 2600-7200 K."""
    t = np.clip(teff, 2600, 7200) - 5780
    return sum(c * t**i for i, c in enumerate(LIMITS[name]))


def in_zone(s, teff, inner, outer):
    return (s <= limit(inner, teff)) & (s >= limit(outer, teff))


def download():
    query = urllib.parse.urlencode(
        {"query": f"select {COLUMNS} from pscomppars", "format": "csv"})
    with urllib.request.urlopen(f"{TAP}?{query}", timeout=180) as r:
        data = r.read()
    if not data.startswith(b"pl_name"):
        sys.exit("The archive returned an error:\n" + data[:500].decode())
    with open(SNAPSHOT, "wb") as f:
        f.write(data)


def analyse(d):
    teff = d.st_teff
    lum_catalogue = 10 ** d.st_lum
    lum_from_star = d.st_rad**2 * (teff / 5772) ** 4
    # Kepler's third law fills in missing orbital distances (AU)
    a = d.pl_orbsmax.fillna((d.st_mass * (d.pl_orbper / 365.25) ** 2) ** (1 / 3))
    s_lum = lum_catalogue.fillna(lum_from_star) / a**2
    s_star = lum_from_star / a**2

    d["distance_ly"] = d.sy_dist * 3.26156
    d["starlight"] = d.pl_insol.fillna(s_lum)
    d["radius_measured"] = d.tran_flag == 1
    d["small"] = np.where(d.radius_measured, d.pl_rade <= 1.6, d.pl_bmasse <= 5)

    cons = ("runaway_greenhouse", "maximum_greenhouse")
    d["conservative"] = in_zone(d.starlight, teff, *cons)
    d["optimistic"] = in_zone(d.starlight, teff, "recent_venus", "early_mars")
    # Do all available starlight estimates agree that it is in the zone?
    d["estimates_agree"] = d.conservative
    for s in (s_lum, s_star):
        d["estimates_agree"] &= s.isna() | in_zone(s, teff, *cons)
    d["controversial"] = d.pl_controv_flag == 1
    d["untestable"] = d.starlight.isna() | teff.isna()
    return d


def main():
    if "--offline" not in sys.argv:
        download()
    d = analyse(pd.read_csv(SNAPSHOT))
    opt = d[d.small & d.optimistic].sort_values("distance_ly")
    short = opt[opt.conservative & ~opt.controversial]

    out = opt[["pl_name", "distance_ly", "radius_measured", "pl_rade", "pl_bmasse",
               "pl_bmasselim", "pl_bmassprov", "pl_orbper", "starlight", "st_teff",
               "conservative", "estimates_agree", "controversial", "disc_year"]].copy()
    # Without a transit the archive's radius is only a guess from mass
    out.loc[~out.radius_measured, "pl_rade"] = np.nan
    out.round(4).to_csv(OUTPUT, index=False)

    print(f"{len(d)} confirmed planets")
    print(f"{len(opt)} small, optimistic zone ({(~opt.controversial).sum()} not controversial)")
    print(f"{len(short)} small, conservative zone, not controversial")
    print(f"{(d.small & d.untestable).sum()} small planets lack the data to test")
    print(short[["pl_name", "distance_ly", "pl_rade", "pl_bmasse", "starlight",
                 "estimates_agree"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
