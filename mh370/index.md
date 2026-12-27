---
title: "Where Could MH370 Be? What the Public Data Shows"
description: "A cross-check of the public MH370 satellite, sonar, drift and hydrophone data, with the code to rerun it."
permalink: /mh370/
---

# Where Could MH370 Be? What the Public Data Shows

*27 December 2026*

**No public dataset checked here shows the wreckage of MH370.** The best remaining area is close to the 7th arc, the ring set by the aircraft's last satellite signal, at about 33–36°S. That is roughly where Ocean Infinity is searching now.

> This is a simplified cross-check, not a search recommendation. The analysis, code and text were produced with Claude, an AI model, and have not been independently reviewed.

## The map

![Map of the southern Indian Ocean showing the 7th arc, the seabed already scanned and the probability that remains](mh370-remaining-probability-map.png)

*Ocean Infinity coverage is inferred, not official: it is a community tracing of published maps and vessel tracks. The 2014–17 coverage uses official survey geometry from Geoscience Australia.*

## What the analysis found

The program rebuilds Inmarsat's satellite model from the released signal logs. It matches Inmarsat's published example flight to about 1 Hz. It then simulates millions of flight paths and removes the seabed that has already been scanned.

- **Satellite data only:** the crash is most likely around 34–35°S, but anywhere from 26°S to 40°S fits. No simulated path that fits the signals ends north of the equator.
- **After removing scanned seabed:** past searches covered about 84% of that probability. The figure runs from 67% to 89%, depending on how far from the arc the aircraft came down. What is left is spread thinly, with no standout spot.
- **After adding debris drift:** about 72% of what is left falls within 33–36°S. This depends heavily on an assumption that drift points to 35°S, give or take 1.5°.

## What the public data shows

| Data | Finding | Source |
|---|---|---|
| Satellite logs | The last two signals imply a descent of at least 2,900, then 13,800 feet per minute | [Holland, 2018](https://arxiv.org/abs/1702.02432) |
| Debris drift | CSIRO's best estimate is 35.6°S, 92.8°E | [CSIRO report III](https://atsb.gov.au/sites/default/files/2024-02/mh370_csiro-ocean-drift-iiil.pdf) |
| Expert review, 2016 | Within about 25 nautical miles of the 7th arc, 33–36°S | [ATSB First Principles Review](https://www.atsb.gov.au/sites/default/files/media/5772107/ae2014054_final-first-principles-report.pdf) |
| Underwater microphones | Only two very weak signals in the crash window | [Kadri et al., 2017](https://doi.org/10.1038/s41598-017-14177-3) |
| Seabed sonar, 2014–17 | Free to download; not re-screened here | [Geoscience Australia](https://www.ga.gov.au/scientific-topics/marine-and-coastal/showcase/mh370-data-release) |

## The current search

As of 26 December 2026:

- The search [resumed on 6 December](https://www.aljazeera.com/news/2026/12/7/search-for-missing-malaysia-airlines-flight-mh370-resumes) with the vessel Armada 86 05, for a cumulative 60 days.
- By 14 December, [2.7% of the planned survey lines](https://mh370map.com/ocean-infinity-search) were done. The ship was back on site on 24 December.
- No find had been reported.
- The contract runs to 30 June 2027 and pays US$70 million only if the wreckage is located.

## The sonar images

The 5-metre sonar mosaics from the 2014–17 search can be downloaded without a login. These two samples each cover about 9–10 km by 11 km of seabed. They are shown as examples, not as possible wreckage.

![Deep-tow sonar tile near 37.15°S 89.65°E, mostly smooth seabed crossed by survey strips](sonar-deep-tow-sample.png)

*Deep-tow side scan sonar, near 37.15°S 89.65°E*

![Synthetic aperture sonar tile near 33.95°S 94.15°E, showing rugged seabed](sonar-go-phoenix-34s.png)

*Go Phoenix synthetic aperture sonar, near 33.95°S 94.15°E*

*Source: Governments of Australia, Malaysia and the People's Republic of China, 2018. MH370 Phase 2 data. Resized from the original.*

At 5 metres per pixel, a 64-metre Boeing 777 would span only about 13 pixels, and a broken-up debris field could look like rocks. Screening these images could suggest spots to check in the raw files. It could not confirm wreckage.

## Limits

- The simulation has no fuel or wind limits.
- It assumes scans detect wreckage 95% of the time.
- It assumes the aircraft came down within a typical 25 km of the arc.
- Raw sonar files, original hydrophone recordings, satellite photos and military radar were not checked.

## Run it yourself

| File | What it does |
|---|---|
| [model.py](model.py) | Satellite timing and frequency model; run alone, it checks itself against Inmarsat's table |
| [fetch_data.py](fetch_data.py) | Downloads the searched-seabed grid |
| [simulate.py](simulate.py) | Simulates flight paths and removes searched seabed (about 3 minutes) |
| [make_map.py](make_map.py) | Draws the map |
| [sonar_tile.py](sonar_tile.py) | Downloads any sonar tile by latitude and longitude |
| [results.txt](results.txt) | Full simulation output, including sensitivity tests |
| [requirements.txt](requirements.txt) | Python packages needed |

```
pip install -r requirements.txt
python3 model.py
python3 fetch_data.py
python3 simulate.py
python3 make_map.py
python3 sonar_tile.py -37.2 89.6 deep-tow
```

## Data credits

- Satellite model, positions and signal values: [Ashton et al., *The Search for MH370*](https://doi.org/10.1017/S037346331400068X), Journal of Navigation
- Signal logs as CSV: [BigDataMalaysia/MH370_Inmarsat](https://github.com/BigDataMalaysia/MH370_Inmarsat)
- Searched-seabed grid: [Flight MH370 Revisited](https://github.com/gmkf7vfyfb-web/flight-mh370-revisited). It is downloaded from the source, not copied here, because that project grants no public licence.
- Sonar mosaics: [Geoscience Australia / AusSeabed](https://portal.ga.gov.au/persona/marine)

*In memory of the 239 people aboard.*
