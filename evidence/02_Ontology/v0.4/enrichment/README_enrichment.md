# Ontology v0.4 – verified elevation and training rainfall enrichment

Extends v0.4 with 23/24 API-response DEM elevation values recovered from `02_data.zip`, and 24 train-derived seasonal rainfall harmonic descriptors. Location LOC016 has no archived API response, so its elevation remains null. Elevation is the **Open-Meteo API-provided DEM value**, not a surveyed elevation nor measured ERA5 terrain elevation. Open-Meteo documents a default 90m DEM used for downscaling; returned elevation refers to API selection and downscaling.

The harmonic descriptors use **only 2022-2023 training** monthly rainfall profiles. First (annual) vs second (semiannual) Fourier harmonic indicates relative periodic structure: it **does not assign official BMKG Monsunal/Equatorial/Local types**. These proxy features are data-derived and must be compared with same-information non-ontology baselines.

**Official Köppen–Geiger codes and BMKG ZOM classification are NOT completed** because the authoritative raster/polygon layers have not been sampled for the 24 ERA5 grid coordinates. A raster-sampling template is included, but its output must be interpreted with the source-specific legend and no-data treatment. There is no claim of full geographic knowledge completion or reasoner validation.

## Files
- `indonesia_solar_domain_ontology_v04_enriched.ttl` : extended RDF ontology
- `verified_elevation_and_rainfall_proxy.csv` : 24-location features and explicit evidence status
- `sample_koppen_when_raster_available.py` : future geospatial sampling template (needs published raster)
- `validation_report_enriched.json` : audited counts and unperformed checks
- Original v0.4 files are retained unchanged.

## Recommended Drive location
`Colab Notebook/Solar_Irradiance_Ontology_Forecasting/02_Ontology/v0.4/enrichment/`

## Sources
Open-Meteo Historical API documentation: https://open-meteo.com/en/docs/historical-weather-api
BMKG ZOM 1991–2020: https://iklim.bmkg.go.id/bmkgadmin/storage/buletin/Buku_ZOM9120_versi_cetak.pdf
Beck et al. (2018): https://doi.org/10.1038/sdata.2018.214
