# Explicitly supply a published Köppen-Geiger GeoTIFF and its legend before executing.
# This is a TEMPLATE, not evidence that labels have been extracted.
import pandas as pd, rasterio
from rasterio.warp import transform
locations = pd.read_csv('verified_elevation_and_rainfall_proxy.csv')
RASTER_PATH = 'koppen_geiger_published.tif'  # User-provided official raster
with rasterio.open(RASTER_PATH) as ds:
    xs, ys = transform('EPSG:4326', ds.crs, locations.era5_longitude.tolist(), locations.era5_latitude.tolist())
    codes = [float(v[0]) for v in ds.sample(zip(xs, ys))]
locations['koppen_raster_code'] = codes
locations['koppen_source_raster'] = RASTER_PATH
locations.to_csv('koppen_raw_codes_for_legend_check.csv', index=False)
print('Raw raster codes only: interpret with the exact published legend; inspect no-data/boundaries.')
