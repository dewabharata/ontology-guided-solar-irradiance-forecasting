# Ontology-guided spatial graph augmentation for day-ahead solar irradiation forecasting

Research notebooks and archived research artifacts for retrospective daily solar irradiation forecasting at 24 ERA5-derived sites in Indonesia. The workflow covers climate classification, ontology and graph construction, semantic validation, temporal forecasting, capacity-matched controls, graph sensitivity, locked temporal evaluation and statistical analysis.

## Study design

- Historical development: 2022–2023 training and January–June 2024 validation, with a 30-day lookback and one-day-ahead forecasting horizon. The historical training/validation audit covers 21,888 raw site–date mappings, of which 720 (1–30 January 2022 × 24 sites) are lookback-only. The first eligible training target is 31 January 2022; there are 21,168 eligible forecast samples (16,800 training and 4,368 validation).
- **The July–December 2024 test period had been examined before cross-backbone experiments were expanded. Later comparisons on that period are exploratory.**
- The separate 2025 locked independent temporal holdout covers 140 fixed neural models and two deterministic baselines. The evaluation population and analysis specification were locked before evaluating the new period.
- Residual-weight sensitivity was conducted after the locked 2025 evaluation using historical validation only; it does not provide an additional independent test.

## Repository organization

| Directory or file | Contents |
| --- | --- |
| [notebooks/external_classification](notebooks/external_classification/) | External Köppen–Geiger climate classification |
| [notebooks/ontology_integration](notebooks/ontology_integration/) | Ontology development, graph learning, forecasting experiments and statistical analysis |
| [docs/notebook_source_provenance.csv](docs/notebook_source_provenance.csv) | Archived and distributed source identities, original execution paths and SHA-256 digests |
| [tools/verify_dataset.py](tools/verify_dataset.py) | Dataset archive integrity verification |
| [tools/prepare_notebooks.py](tools/prepare_notebooks.py) | Copy verified notebooks to the original project-relative execution paths |
| [evidence/](evidence/) | Version 1.1 research artifacts, preserving the original scientific file paths |
| [docs/MANUSCRIPT_ALIGNMENT_v1.8.md](docs/MANUSCRIPT_ALIGNMENT_v1.8.md) | Manuscript, dataset, archive and evaluation-lock identities |
| [tools/verify_repository_evidence.py](tools/verify_repository_evidence.py) | Verify individual repository files against the versioned archive |

The public notebook filenames use descriptive names. The original numbered notebook identifiers and paths remain in the source-provenance table and in the experiment specifications. The archived execution paths under `evidence/03_Notebooks/` are intentionally preserved.

| Original notebook identifiers | Workflow |
| --- | --- |
| 06–08e | Climate classification, ontology feature extraction, time-causal graph construction and semantic validation |
| 09–14 | Historical spatiotemporal models, relation ablations and cross-backbone comparisons |
| 15–19 | Historical artifact audit, capacity-matched controls, independent data acquisition, alternative baselines and graph sensitivity |
| 20–21 | Locked temporal evaluation and paired statistical analysis |
| 22 | Consolidated analysis and ontology workflow evaluation |
| 23 | Exploratory residual-weight sensitivity |

The archived sensitivity experiment is version 1.0; its distributed notebook version 1.1 is a separately versioned source distribution with the same scientific configuration and a smoke-test default. The consolidated analysis notebook version 1.1 corrects a stored sensitivity table export; the corrected notebook was not fully rerun. The notebooks retain their documented experimental specifications.

## Data sources and access

Daily weather and solar irradiation data for 24 Indonesian locations are derived from ERA5 using the Open-Meteo Historical Weather API.

- Historical raw data (2022–2024): [Zenodo dataset, DOI 10.5281/zenodo.23410974](https://doi.org/10.5281/zenodo.23410974).
- Prepared historical input tables and additional 2025 daily weather records: [Zenodo Version 2, DOI 10.5281/zenodo.25410352](https://doi.org/10.5281/zenodo.25410352), dataset archive `ERA5_Solar_Irradiation_24_Indonesian_Locations_2022_2025_v1.0.zip`.

Dataset archive SHA-256: `abf2267ca2d2db0f6779b1c8dac1972f45c4675880d6489a289983bf6e44d6ce`

To check the archive after obtaining it (Python 3.9+):

```bash
python tools/verify_dataset.py /path/to/ERA5_Solar_Irradiation_24_Indonesian_Locations_2022_2025_v1.0.zip
```

The dataset contains meteorological input data and acquisition metadata. The repository stores source notebooks and archived experimental evidence; the time-series input dataset remains on Zenodo.

## Research artifacts (v1.1)

The [evidence directory](evidence/) contains the versioned reproduction package corresponding to the revised manuscript v1.8 ([alignment record](docs/MANUSCRIPT_ALIGNMENT_v1.8.md)). The [original alignment record](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/blob/v1.1/docs/MANUSCRIPT_ALIGNMENT_v1.6.md) remains preserved at the frozen v1.1 tag. The package includes 220 author-trained neural checkpoint instances, frozen evaluation records, ontology and SHACL files, 25 dated graph snapshots, preprocessing settings, per-seed predictions and statistical results.

Of the 220 neural checkpoints, 140 were included in the original locked 2025 evaluation alongside two deterministic baselines. The remaining 80 are validation-only, including 30 post-holdout exploratory residual-weight runs. The 142 locked evaluation runs contain 1,243,920 prediction rows in total (8,760 site-days per run). Archived historical predictions fall outside the 2025 lock; the historical model checkpoints are not included or claimed to be verified.

### Evidence and manifest

| Resource | Contents |
| --- | --- |
| [Package guide](evidence/README.md) | Archive layout, verification procedure, data restoration and attribution |
| [Integrated reproduction manifest](evidence/reproduction/README.md) | Evaluation populations, chronology and manifest guide |
| [Experiment manifest](evidence/reproduction/EXPERIMENT_REPRODUCTION_MANIFEST.csv) | Run IDs, checkpoint hashes, predictions, graph and scaler identity, original lock and run records |
| [Graph snapshots](evidence/reproduction/GRAPH_SNAPSHOT_MANIFEST.csv) and [graph configurations](evidence/reproduction/GRAPH_CONFIGURATION_MANIFEST.csv) | Dated RDF assertions, graph tensors, cutoff metadata and SHA-256 digests |
| [Preprocessing and lock manifest](evidence/reproduction/PREPROCESSING_AND_LOCK_MANIFEST.csv) and [locked code provenance](evidence/reproduction/LOCKED_CODE_PROVENANCE.csv) | Input, scaler, split, protocol, freeze and source-code identities |
| [Report evidence map](evidence/reproduction/REPORT_EVIDENCE_MAP.csv) and [site–date reconciliation](evidence/reproduction/SITE_DATE_RECONCILIATION.csv) | Source artifacts for manuscript tables and figures, including the distinction between raw mappings and eligible forecasts |
| [Artifact index](evidence/reproduction/ARTIFACT_INDEX.csv) and [external data map](evidence/reproduction/EXTERNAL_DATA_MAP.csv) | Availability, exact paths and SHA-256 hashes of shipped and separately obtained files |
| [File inventory](evidence/REPRODUCTION_FILE_INVENTORY.csv) | Byte lengths and SHA-256 digests of the archived files, excluding the inventory itself |

Original locked evaluation record SHA-256: `8557f13ed723f8f8775a7b304fa827278232455a9a9601dc5531a0e305ebde35`.

### Archive distribution

The v1.1 archive distribution consists of `IJIES_Reproduction_Package_v1.1.zip` and its checksum sidecar `IJIES_Reproduction_Package_v1.1.sha256` (see [GitHub Releases](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/releases)). The ZIP and the 2,145 individual files under `evidence/` contain the same scientific material, byte-for-byte on a per-file basis. The ZIP is not tracked in the Git tree.

Archive SHA-256: `18eaaf83f70d4253875365042943e7562de20642dce74781f071ced1f03a9c93`

### Verify the stored evidence

From the repository root, with Python 3.9+ and Git installed, compare the checked-out files and committed Git tree against the original ZIP:

```bash
python tools/verify_repository_evidence.py --package /path/to/IJIES_Reproduction_Package_v1.1.zip --git-ref HEAD
```

Verify the run manifest, archived predictions, frozen checkpoint hashes, graph tensors and original input-file identities (NumPy is required for tensor reconstruction):

```bash
python evidence/reproduction/verify_reproduction.py /path/to/IJIES_Reproduction_Package_v1.1.zip --dataset /path/to/ERA5_Solar_Irradiation_24_Indonesian_Locations_2022_2025_v1.0.zip
```

The second command recomputes locked MAE/RMSE from saved predictions and reconstructs the graph tensors from stored RDF and tabular edge assertions. It does not rerun neural training or inference, bootstrap resampling, or a SHACL/OWL reasoner. See the [package guide](evidence/README.md) for restoring the 55 external input files to an isolated extracted working copy and preserving the frozen evidence.

## Notebook execution

The notebooks document the software dependencies and project-relative paths. Where original numbered notebook paths are required, copy the distributed notebooks to an existing project directory (Python 3.9+):

```bash
python tools/prepare_notebooks.py /path/to/project
```

The staging tool validates distributed notebook hashes, preserves the original filenames under `03_Notebooks/`, and refuses to overwrite different existing notebooks. It does not modify notebook content. Configure `SOLAR_PROJECT_ROOT` to point to the working project directory and use `SOLAR_ARCHIVE_ROOT` where supported.

The data archive uses a data-oriented directory layout rather than the complete experiment layout. Some downstream notebooks require separately generated ontology, graph, checkpoint or analysis inputs and cannot run end-to-end from the data archive alone. Full neural training uses a GPU; standard data inspection can use CPU.

Results concern fixed sites and retrospective weather records, not real-time PV generation or independent geographic validation.

## License

Original author-owned source code and associated repository documentation are released under the [MIT License](LICENSE). The author-owned ontology, documentation and experimental results in the archive are provided under CC BY 4.0, subject to applicable third-party terms. The archived checkpoints are author-trained model state dictionaries provided for verification of the reported experiments; the code license does not license third-party software or data. See the [package license and attribution notes](evidence/README.md#license-and-attribution).

## Third-party software and data

- **TimeXer**: [official upstream repository](https://github.com/thuml/TimeXer), pinned commit [`76011909357972bd55a27adba2e1be994d81b327`](https://github.com/thuml/TimeXer/tree/76011909357972bd55a27adba2e1be994d81b327). The notebooks retrieve TimeXer externally; the upstream repository is not bundled here. Credit the original authors of *TimeXer: Empowering Transformers for Time Series Forecasting with Exogenous Variables* (NeurIPS 2024). The applicable upstream licensing terms at the pinned revision have not been confirmed; use or redistribution requires compliance with the applicable terms and permissions. The MIT License in this repository does not license upstream TimeXer code.
- **ERA5 and Open-Meteo**: ERA5-derived weather records were acquired through the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api). Consult the [Open-Meteo data license](https://open-meteo.com/en/license) and [ERA5 dataset terms](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) and retain relevant attribution.
- **Köppen–Geiger climate classification**: Beck et al. (2018), [publication](https://doi.org/10.1038/sdata.2018.214), [Figshare dataset](https://figshare.com/articles/dataset/Present_and_future_K_ppen-Geiger_climate_classification_maps_at_1-km_resolution/6396959). The original climate raster is retrieved separately; follow its applicable data terms and attribution requirements.
- Other Python libraries and external software are identified in the notebooks and retain their respective licenses.
