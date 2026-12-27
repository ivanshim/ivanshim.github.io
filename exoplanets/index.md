---
title: "Twenty-Two Candidates: Searching NASA's Exoplanet Archive for Habitable Worlds"
permalink: "/habitable-worlds/"
description: "A reproducible search of 6,488 confirmed planets for small worlds in the habitable zone, with charts, data and Python programs."
tags: ["Exoplanets", "Habitable Zone", "NASA Exoplanet Archive", "Python"]
last_reviewed: 2026-12-27
---

<style>
body {
  font-family: Georgia, 'Times New Roman', serif;
  max-width: 760px;
  margin: 40px auto;
  padding: 0 20px;
  color: #222;
  line-height: 1.7;
}
img { max-width: 100%; height: auto; }
table { display: block; overflow-x: auto; border-collapse: collapse; font-size: 0.9em; }
th, td { padding: 5px 12px; border-bottom: 1px solid #ddd; text-align: left; white-space: nowrap; }
a { color: #1a0dab; }
</style>

# Twenty-Two Candidates: Searching NASA's Exoplanet Archive for Habitable Worlds

*27 December 2026*

No planet beyond Earth is confirmed to be habitable. But of the 6,488 confirmed planets in the NASA Exoplanet Archive, **22 are small, probably rocky, and in the conservative habitable zone**, where liquid surface water is possible given a suitable atmosphere.

![Chart of starlight received against star temperature. Most of the 22 candidates cluster around stars cooler than 3,500 K.](/exoplanets/habitable-zone.png)

## The 22 candidates

Sizes and starlight are relative to Earth = 1. A radius is shown where it has been measured, and otherwise a mass. The sign ≥ marks a minimum mass.

| Planet | Light-years | Size | Starlight | Star temp. (K) | Found |
|---|---|---|---|---|---|
| Proxima Cen b | 4.2 | ≥1.06 mass | 0.64 | 2,900 | 2016 |
| GJ 1061 d | 12.0 | 1.67 mass | 0.60 | 2,953 | 2020 |
| Teegarden's Star c | 12.5 | ≥1.05 mass | 0.35 | 3,034 | 2019 |
| GJ 1002 c | 15.8 | ≥1.36 mass | 0.26 | 3,024 | 2022 |
| GJ 1002 b | 15.8 | ≥1.08 mass | 0.67 | 3,024 | 2022 |
| GJ 682 b † | 16.3 | ≥4.40 mass | 0.31 | 3,028 | 2014 |
| GJ 251 c | 18.2 | ≥3.88 mass | 0.40 | 3,342 | 2025 |
| Gl 725 B c | 22.3 | ≥3.40 mass | 0.47 | 3,379 | 2026 |
| GJ 667 C c | 23.6 | ≥3.80 mass | 0.88 | 3,350 | 2013 |
| GJ 3378 b | 25.2 | ≥2.30 mass | 0.91 | 3,340 | 2026 |
| Wolf 1069 b | 31.3 | ≥1.26 mass | 0.65 | 3,158 | 2023 |
| TRAPPIST-1 g | 40.5 | 1.13 radius | 0.25 | 2,566 | 2017 |
| TRAPPIST-1 e | 40.5 | 0.92 radius | 0.65 | 2,566 | 2017 |
| TRAPPIST-1 f | 40.5 | 1.04 radius | 0.37 | 2,566 | 2017 |
| TOI-700 d | 101.5 | 1.15 radius | 0.85 | 3,459 | 2020 |
| LP 890-9 c | 105.8 | 1.37 radius | 0.91 | 2,850 | 2022 |
| TOI-715 b | 138.3 | 1.55 radius | 0.67 | 3,075 | 2023 |
| Kepler-1649 c † | 300.7 | 1.06 radius | 0.75 | 3,240 | 2020 |
| Kepler-1652 b | 821.9 | 1.60 radius | 0.81 | 3,638 | 2017 |
| Kepler-1229 b | 865.9 | 1.40 radius | 0.52 | 3,784 | 2016 |
| Kepler-62 f | 981.3 | 1.41 radius | 0.50 | 4,925 | 2013 |
| Kepler-442 b | 1,193.6 | 1.34 radius | 0.66 | 4,402 | 2015 |

† The archive's own numbers disagree on how much starlight this planet receives, so its place in the zone is shaky.

![Chart of the distance to each candidate on a log scale, from Proxima Centauri b at 4.2 light-years to Kepler-442 b at 1,194 light-years.](/exoplanets/distances.png)

## Best leads for an atmosphere

- **TRAPPIST-1 e.** Four Webb transits gave [possible hints of methane](https://www.universetoday.com/articles/new-results-from-the-jwst-suggest-that-trappist-1e-could-have-a-methane-atmosphere), but the researchers urge caution because [the star's own activity contaminates the signal](https://arxiv.org/abs/2509.05407).
- **LHS 1140 b.** At 1.73 Earth radii it just misses the size cut used here. The [evidence for a nitrogen atmosphere](https://iopscience.iop.org/article/10.3847/2041-8213/ad5afa) is only 2.3σ, well short of a detection.

Twenty of the 22 orbit stars cooler than 4,000 K, whose flares may strip atmospheres away. Kepler-62 f and Kepler-442 b orbit warmer, calmer orange dwarfs, but are too far away to study closely.

## How the search worked

- **Size:** radius up to 1.6 Earths, or mass up to 5 Earths where no radius is measured.
- **Zone:** the habitable-zone limits of Kopparapu and colleagues, which vary with star temperature. The looser "optimistic" limits give 36 planets instead of 22.
- **Excluded:** three planets flagged as controversial in the archive (Kepler-186 f, GJ 667 C e and GJ 667 C f).
- **Not testable:** another 23 small planets lack the data needed.
- **Cross-check:** 20 of the 22 also appear in [a 2026 catalogue of 45 rocky habitable-zone worlds](https://arxiv.org/abs/2501.14054). The other two, GJ 3378 b and Gl 725 B c, were only found in 2026.

### Limits

- "Habitable zone" describes starlight only. It says nothing about air, water or life.
- A minimum mass can hide a much heavier planet that isn't rocky.
- The table combines measurements from different papers, so one planet's values may not be fully consistent.

## Programs and data

- [find_habitable_worlds.py](https://github.com/ivanshim/ivanshim.github.io/blob/main/exoplanets/find_habitable_worlds.py): downloads the archive table and applies the filters
- [plot_charts.py](https://github.com/ivanshim/ivanshim.github.io/blob/main/exoplanets/plot_charts.py): draws both charts
- [habitable_worlds.csv](/exoplanets/habitable_worlds.csv): all 39 optimistic-zone planets, including the three controversial ones
- [nasa_pscomppars_snapshot.csv](/exoplanets/nasa_pscomppars_snapshot.csv): the archive table as downloaded on 27 December 2026

To repeat the search:

```
pip install pandas numpy matplotlib
python find_habitable_worlds.py --offline
python plot_charts.py
```

Leave out `--offline` to search the latest archive data instead.

## Credits

This research has made use of the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/), which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.

Analysis, programs, charts and text were produced with Claude (Anthropic).
