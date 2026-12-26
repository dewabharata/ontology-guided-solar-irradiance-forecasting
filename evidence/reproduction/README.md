# Integrated reproduction manifest — v1.1

The manifest identifies the original scientific runs and stored evidence for the article. All 220 revision checkpoints are included at their original paths and checked against their frozen SHA-256 values. Meteorological inputs remain in the separate Zenodo Version 2 archive; `EXTERNAL_DATA_MAP.csv` identifies the byte-identical files.

## Evaluation populations

| Source | Neural checkpoints | Locked 2025 neural | Validation only |
| --- | ---: | ---: | ---: |
| NB16 capacity-matched controls | 80 | 80 | 0 |
| NB18 alternative graph/baseline experiments | 50 | 50 | 0 |
| NB19 graph sensitivity | 60 | 10 | 50 |
| NB23 residual-weight sensitivity | 30 | 0 | 30 |
| Total | 220 | 140 | 80 |

Two deterministic baselines (persistence P0 and ridge P1) are additional, for 222 validation runs and 142 locked evaluation runs. Each locked prediction contains 8,760 site-days (365 dates × 24 sites); total 1,243,920. NB23 is post-holdout exploratory, validation-only. The July–December 2024 test period had been examined before the cross-backbone expansion; historical comparisons are exploratory, not the locked independent 2025 evaluation.

The original evaluation lock is unchanged: SHA-256 `8557f13ed723f8f8775a7b304fa827278232455a9a9601dc5531a0e305ebde35`. The exact upstream TimeXer commit recorded in the protocols is `76011909357972bd55a27adba2e1be994d81b327` (https://github.com/thuml/TimeXer). The lock and release times are project-record times, not third-party timestamp attestations.

## Manifest guide

- `EXPERIMENT_REPRODUCTION_MANIFEST.csv`: one row per run (unique run ID), including checkpoint bytes and SHA-256, original protocol, run log/history, graph, scaler and validation prediction. For the selected cohort, the original lock, frozen 2025 record and prediction paths/hashes are provided. P0 requires no weights; P1 uses frozen ridge coefficients.
- `ARTIFACT_INDEX.csv`: exact original artifact paths, bytes, checksums and availability. IN_RELEASE means present; EXTERNAL_ZENODO_V2 means obtainable separately at the mapped path.
- `GRAPH_SNAPSHOT_MANIFEST.csv` and `GRAPH_CONFIGURATION_MANIFEST.csv`: 25 dated RDF snapshots, graph tensors, cutoff and array-byte hashes. Raw tensor and container-file hashes are distinct. G3's bank entry is a zero placeholder for learned adjacency; use checkpoint and learned-edge export. B2 raw zeros become effective self-loop-only adjacency. NB23 has a separate NPZ container hash and S0 tensor hash.
- `PREPROCESSING_AND_LOCK_MANIFEST.csv`: exact input/scaler/split settings, freeze and lock records, original data acquisition, and distributed notebook identities.
- `LOCKED_CODE_PROVENANCE.csv`: eleven locked source-cell hashes and full normalized NB20 evaluation code hash.
- `REPORT_EVIDENCE_MAP.csv`: source artifacts for the manuscript's tables, figures and Section 5.4, based on the version 1.5 scientific reporting baseline; the reported results are unchanged by this packaging revision. File digests identify source data, not pixel-identical renderings.
- `HISTORICAL_PREDICTION_INDEX.csv`: 223 archived historical prediction files; they are outside the 2025 lock, and their historical model checkpoints are not included or claimed to be verified.
- `SITE_DATE_RECONCILIATION.csv`: 21,888 raw historical training/validation site–date mappings = 21,168 eligible target samples + 720 lookback-only mappings (1–30 January 2022, 24 sites). Training eligible targets start 31 January 2022; validation has 4,368 targets.
- `EXTERNAL_DATA_MAP.csv`: 5 historical prepared files and 50 original 2025 data/acquisition files, with exact Zenodo member paths, restoration paths and hashes.
- `PACKAGE_METADATA.json`: package version, dataset and lock identity, counts, and reporting baseline.
- `verify_reproduction.py`: validates the ZIP, manifest and checkpoints, replays archived locked prediction MAE/RMSE, and reconstructs the 25 snapshot tensors from the RDF/tabular edge assertions (with NumPy). The optional dataset argument verifies and restores the exact input bytes.

The underlying scientific run versions are preserved. Notebook 22 v1.1 corrects a sensitivity export from already stored intervals; Notebook 23 distributed v1.1 has a safer smoke-test default, not evidence of a full new experiment. Original scientific manifests can list historical artifacts that are not shipped; consult the release inventory and external data map for actual availability. The stored query and integrity-test outcomes are provided; the verification script does not rerun a SHACL/OWL reasoner, neural inference, training or bootstrap resampling.
