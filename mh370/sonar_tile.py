"""Download one 5 m sonar tile from the public MH370 Phase 2 mosaics (AusSeabed WCS) and save a PNG preview.

Usage: python3 sonar_tile.py SOUTH_LAT WEST_LON [deep-tow|auv|dhj|go-phoenix] [SIZE_DEG]
Example: python3 sonar_tile.py -37.2 89.6 deep-tow
"""
import sys, urllib.request
import rasterio
from PIL import Image
BASE = "https://warehouse.ausseabed.gov.au/geoserver/ows?service=WCS&version=2.0.1&request=GetCoverage&format=image/geotiff&coverageId=ausseabed__MH370_Phase_2_Sonar_Imagery_Backscatter_"
LAYERS = {
    "deep-tow": "Inverse_Deep_Tow__SSS__5m_2018_OV",
    "auv": "Inverse_Autonomous_Underwater_Vehicle__SSS__5m_2018_OV",
    "dhj": "Wide_DHJ__SAS__5m_2018_OV",
    "go-phoenix": "Wide_GoPhoenix__SAS__5m_2018_OV",
}
if len(sys.argv) < 3:
    sys.exit(__doc__)
lat, lon = float(sys.argv[1]), float(sys.argv[2])
layer = sys.argv[3] if len(sys.argv) > 3 else "deep-tow"
size = float(sys.argv[4]) if len(sys.argv) > 4 else 0.1
name = f"sonar_{layer}_{lat}_{lon}"
url = f"{BASE}{LAYERS[layer]}&subset=Lat({lat},{lat + size:.6f})&subset=Long({lon},{lon + size:.6f})"
urllib.request.urlretrieve(url, name + ".tif")
with rasterio.open(name + ".tif") as d:
    a = d.read(1)
Image.fromarray(a.clip(0, 255).astype("uint8")).resize((900, 900)).save(name + ".png")
print(name, a.shape, "empty" if a.max() == 0 else f"{(a > 0).mean():.0%} filled")
