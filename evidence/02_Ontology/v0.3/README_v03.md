# Ontology v0.3: standards-aligned research artifact

## Purpose
Build on v0.2 without replacing raw Open-Meteo/ERA5 data or inventing unverified climate labels.

## Implemented reuse
- GeoSPARQL 1.1: `geo:Feature`, `geo:Geometry`, `geo:hasGeometry`, `geo:asWKT`, with longitude-latitude WKT points for requested locations and ERA5 grid centres.
- SOSA/SSN **2017 edition**: `sosa:FeatureOfInterest`, `sosa:ObservableProperty` and a subclass of `sosa:Observation` reserved for per-variable observation materialization. **No 26,304-row time series expansion** has been performed.
- Existing domain classes, climate evidence and 3-nearest relationships preserved. `nearestGridLocation` is NOT climatic similarity.

## Reviewed but not imported
SF-ONT, SWEET, ENVO: conceptual or candidate vocabulary only until exact resolvable term identifiers, applicable scope and licensing/provenance are checked.

## Important limitations
- `example.org` is a temporary namespace and must be replaced with a controlled, persistent IRI before journal submission.
- No `owl:equivalentClass` declarations or remote `owl:imports`.
- No unverified Köppen classifications, elevation, or local topography have been added.
- ERA5 is reanalysis. Do not represent ERA5 observations as directly measured by a weather station.
- WKT point syntax: `POINT (longitude latitude)` with default GeoSPARQL CRS84.
- `distanceToNearestGridKm` from v0.2 denotes inter-location nearest-neighbor distance; see source, do not confuse it with grid offset.
- Structural RDF validation is NOT equivalent to description-logic consistency reasoning or SHACL conformance.

## Suggested Drive destination
`Colab Notebook/Solar_Irradiance_Ontology_Forecasting/02_Ontology/v0.3/`

## Files
- `indonesia_solar_domain_ontology_v03.ttl`: RDF/OWL
- `alignment_decisions_v03.csv`: provenance-aware standards mapping
- `location_geometry_v03.csv`: requested/grid geometries
- `competency_queries.sparql`: example queries
- `validation_report_v03.json`: structural test results

## Next steps
1. Verify external vocabulary exact IRIs (SF-ONT, SWEET, ENVO); 2. assign climate classes using documented spatial layers; 3. construct leakage-safe graph/features; 4. benchmark against matched-information TimeXer baselines.

## Sources
- W3C SOSA/SSN (2017): https://www.w3.org/TR/vocab-ssn-2017/
- OGC GeoSPARQL 1.1: https://www.ogc.org/standards/geosparql/
- SWEET repository: https://github.com/ESIPFed/sweet
- ENVO repository: https://github.com/EnvironmentOntology/envo
- SF-ONT: https://doi.org/10.5220/0006937202630270
