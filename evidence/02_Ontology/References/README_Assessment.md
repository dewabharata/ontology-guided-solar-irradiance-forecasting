# Ontology Reuse Assessment — Indonesian Solar Irradiance Forecasting
**Assessment date:** 10 October 2026  
**Baseline:** `indonesia_solar_domain_ontology_v02.ttl` (716 triples; archived baseline)  
**Status:** Design review only; not an implemented or reasoner-validated ontology alignment.

## Executive decision
Use **SOSA/SSN** for observational semantics and **GeoSPARQL 1.1** for geographic resources and geometries. Align relevant meteorological vocabulary selectively with **SWEET** after term-URI verification; align physical environmental features selectively with **ENVO**. Reuse **SF-ONT** at the level of conceptual design for forecast tasks, model specifications, horizon and evaluation; do **not** assert `owl:equivalentClass` or import its OWL without obtaining/verifying the original published machine-readable ontology.

## Verified sources and confidence
1. Kantamneni & Brown (2018), *An Ontology for Solar Irradiation Forecast Models*, DOI: https://doi.org/10.5220/0006937202630270 — verified paper and scope; machine-readable SF-ONT namespace and class URI **unverified**.
2. SWEET project, https://github.com/ESIPFed/sweet — verified modular Earth system science ontology; exact property-specific IRIs to be resolved before mapping.
3. ENVO project, https://github.com/EnvironmentOntology/envo and https://purl.obolibrary.org/obo/envo.owl — verified environmental terminology scope; exact matching terms need OBO identifier verification.
4. W3C SOSA/SSN, https://www.w3.org/TR/vocab-ssn-2017/ — stable reference used for known identifiers. Note that a newer 2026 working draft (https://www.w3.org/TR/2026/WD-vocab-ssn-2023-20260929/) marks `sosa:ObservableProperty` deprecated in favor of `sosa:Property`; pin specification version for reproducibility.
5. OGC GeoSPARQL 1.1, https://www.ogc.org/standards/geosparql/ and https://docs.ogc.org/is/22-047r1/22-047r1.html — verified standard for geo:Feature, geo:Geometry, geo:hasGeometry, geo:asWKT, geo:sfWithin, etc.

## Reuse suitability
| Candidate | Direct reuse | Recommendation | Constraints |
|---|---|---|---|
| SF-ONT | Conceptual only for now | Extend its forecasting concepts only after original namespace verified | Avoid fabricated IRIs; publication is not a formal OWL import |
| SWEET | Moderate, selective | Align radiation, atmosphere, physical quantity, meteorological concepts | Confirm exact class IRIs and definitions, avoid broad whole-suite import |
| ENVO | Selective | Align mountain/coastal/landform/environmental feature categories | ENVO environmental features are not interchangeable with Köppen climate or BMKG rainfall archetypes |
| SOSA/SSN | High | Reuse observation, observable property, feature of interest, procedures and timestamps | ERA5 is reanalysis, not a physical weather station measurement; model provenance must be explicit |
| GeoSPARQL 1.1 | High | Reuse features and geometries; encode WKT point; maintain geodesic nearest neighbor as custom relation | `geo:sfWithin` is topological containment, NOT Euclidean proximity; don't claim nearest means climate similarity |

## Current model audit
- Contains **16 declared classes**, **13 declared object properties**, **17 declared datatype properties** (counted from RDF types), and 716 RDF triples.
- `https://example.org/indonesia-solar-forecast-ontology#` is a placeholder namespace: the assessment proposed a persistent resolvable URI and migration aliases.
- `sf:Ontology` still says version 0.1.0 while `sf:Ontology_v02` declares 0.2.0; consolidate version metadata for authoritative ontology IRI.
- `sf:DailyObservationRecord` can become `rdfs:subClassOf sosa:Observation` if each instance represents one observation/property; if a row contains several daily values use `sosa:ObservationCollection` or separate observation instances.
- `sf:ERA5GridPoint` and `sf:Location` must be distinct: point-grid coordinates are data source footprints and requested coordinates are sampling locations. Both can have geographic representation, but choose feature-of-interest according to what the daily value actually represents.
- Units in `sf:unitText` are human-readable only; unit-aware observations should use verified QUDT quantity/unit references or a documented data dictionary. Confirm `shortwave_radiation_sum` is daily energy per area, not instantaneous irradiance (W/m²).
- `sf:RainfallPattern` (BMKG archetype), `sf:ClimateZone` (Köppen category), and `sf:MonsoonRegime` are distinct classifications: do not use `owl:equivalentClass` across them.
- `sf:nearestGridLocation` expresses spatial neighbor ranking, NOT `geo:sfWithin`, climatic equivalence, or statistical correlation. Preserve provenance, ranking, metric, and compute train-only climatic similarity separately.
- `sf:mayInfluence` and `sf:mayBeAssociatedWith` are hypotheses/qualitative assertions; don't treat them as empirically identified causal edges. Attach source, qualification, validation status.
- `sf:KnowledgeAssertion`/`sf:EvidenceSource` should be linked through PROV-O (suggested additional standard), `dcterms:source`, named graphs, or RDF-star; do not assert source-backed certainty for unverified classifications.

## Modeling rules for TimeXer
1. Keep original 2022–2024 dataset and chronological splits. No target information from validation/test may be used to compute prior knowledge, fitted climate similarity, or selected features.
2. Geography and climatological assignments can be static when independently sourced and valid at study period; time-series-derived correlations and embeddings learned from observations must use training data only.
3. Test baseline TimeXer, baseline+raw geography, baseline+matched contextual data, ontology-derived features, and knowledge-graph embeddings with consistent parameter budgets and seeds.
4. Judge the ontology's *incremental* value vs equivalent features supplied without semantic modeling. Report geographic transfer/generalization and location-level metrics.

## Proposed competency questions
- CQ1: Which ERA5 grid point provides a given location's solar radiation series?
- CQ2: Which model variable is the solar radiation target and what is its unit/aggregation?
- CQ3: What is the provenance and classification scheme for a location's rainfall pattern?
- CQ4: Which pairs of locations are geographically nearest and what are the distances?
- CQ5: Which assertions are unverified, and which are backed by identifiable sources?
- CQ6: Which location/context features may be used at inference time without future leakage?
- CQ7: What knowledge-derived relationship is used to construct each model feature?
- CQ8: How do forecast horizon and error metrics link to an experiment (SF-ONT conceptual alignment)?

## Acceptance criteria before v0.3
- Confirm authority/version/license and exact IRIs for each **implemented** external mapping.
- Separate asserted mappings (`rdfs:subClassOf`, `rdfs:subPropertyOf`) from approximate documentation (`skos:closeMatch`) and speculative candidate mappings; do not use `owl:equivalentClass` as a default.
- Run RDF syntax validation, OWL reasoner consistency, SHACL completeness checks, and SPARQL competency question tests.
- Provide provenance, evidence quality and date for each assigned climatological classification.
- Pin an ontology version IRI, ontology release manifest, and reproducible integration notebook.
