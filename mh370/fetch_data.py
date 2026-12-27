"""Download the searched-seabed grid used by simulate.py and make_map.py.

The grid belongs to the "Flight MH370 Revisited" project, which grants no public
licence, so it is fetched from the source rather than copied into this repository.
"""
import urllib.parse, urllib.request
PATH = "Claude Science Project Sep 29/Nov 8 EOF output/data/searched-area-coverage-0p01deg.npz"
URL = "https://raw.githubusercontent.com/gmkf7vfyfb-web/flight-mh370-revisited/HEAD/" + urllib.parse.quote(PATH)
urllib.request.urlretrieve(URL, "coverage.npz")
print("saved coverage.npz")
