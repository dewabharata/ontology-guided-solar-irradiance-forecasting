# Ontology v0.4 — training-only climatology enrichment

## Summary
Extends v0.3 with **24 training-period climate descriptor profiles** and **288 month-by-location profiles**, generated strictly from 2022–2023 ERA5 training records in `02_data.zip`. 2024 validation/test observations were not used to compute profiles. Each profile carries `prov:wasDerivedFrom` back to the archived ERA5 training source.

## What these ARE / ARE NOT
- Training-derived, quantitative seasonal descriptors useful for an ML ablation experiment. Monthly rainfall CV and peak month **are not** official BMKG rainfall-pattern classes, nor Köppen–Geiger climate classes.
- No externally verified Köppen raster samples or elevation rasters were available in the supplied files; those classifications remain explicitly **NOT_VERIFIED**.
- v0.3's three BMKG city archetypes remain explanatory examples, not independently verified ERA5 pixel-level classifications.
- The baseline training data's daily radiation features retain their original units; see Open-Meteo metadata for authoritative unit definitions.

## File placement
`Colab Notebook/Solar_Irradiance_Ontology_Forecasting/02_Ontology/v0.4/`

## Main files
- `indonesia_solar_domain_ontology_v04.ttl`: extended OWL/RDF Turtle.
- `training_climatology_features_v04.csv`: one location per row; useful for joining numerical descriptors by `location_id`.
- `monthly_climatology_v04.csv`: 24 x 12 month profiles.
- `ontology_shapes_v04.ttl`: SHACL constraints.
- `validate_v04.py`: executable SHACL validation using `pip install rdflib pyshacl`.
- `validation_report_v04.json`: executed checks and explicitly unperformed validations.

## Leakage caution
Climate descriptors computed from the same training period may be useful representations but not truly external ontology knowledge; compare with a matched-information non-ontology feature baseline. Recompute using training split of each fold; DO NOT use 2024 validation/test to generate them. For held-out location tests, compute features from permissible historical observations for those locations or define cold-start feature restrictions.

## Outstanding for fully enriched v0.4
- Sample published Köppen–Geiger classification and confidence layer at grid centres (Beck et al. 2018) with documented raster version and sampling method.
- Add provenance-verified elevation data and terrain-derived features (not guessed from city names).
- Verify rainfall-regime assignments from an appropriate BMKG spatial classification source; BMKG city examples do not establish the 24 pixel labels.
- Execute full SHACL (if runtime dependency unavailable) and OWL reasoner (not equivalent to RDF parsing).
- Replace example.org namespace with persistent project IRI.

## Sources
Beck et al. (2018) https://doi.org/10.1038/sdata.2018.214
W3C SHACL https://www.w3.org/TR/shacl/
W3C SSN 2017 https://www.w3.org/TR/vocab-ssn-2017/
OGC GeoSPARQL 1.1 https://www.ogc.org/standards/geosparql/
