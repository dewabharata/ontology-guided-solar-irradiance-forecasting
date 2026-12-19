# Ontology-guided spatial graph augmentation for day-ahead solar irradiation forecasting

Research notebooks for retrospective daily solar irradiation forecasting at 24 ERA5-derived sites in Indonesia. The workflow covers climate classification, ontology and graph construction, semantic validation, temporal forecasting, capacity-matched controls, graph sensitivity, locked temporal evaluation and statistical analysis.

## Study design

- Historical development: 2022–2023 training and January–June 2024 validation, with a 30-day lookback and one-day-ahead forecasting horizon.
- **The July–December 2024 test period had been examined before cross-backbone experiments were expanded. Later comparisons on that period are exploratory.**
- The separate 2025 locked independent temporal holdout covers 140 fixed neural models and two deterministic baselines. The evaluation population and analysis specification were locked before evaluating the new period.
- Residual-weight sensitivity was conducted after the locked 2025 evaluation using historical validation only; it does not provide an additional independent test.

## Repository organization

| Directory or file | Contents |
| --- | --- |
| [notebooks/external_classification](notebooks/external_classification/) | External Köppen–Geiger climate classification |
| [notebooks/ontology_integration](notebooks/ontology_integration/) | Ontology development, graph learning, forecasting experiments and statistical analysis |
| [docs/notebook_source_provenance.csv](docs/notebook_source_provenance.csv) | Archived and distributed source identities, original execution paths and SHA-256 digests |
| [tools/verify_evidence.py](tools/verify_evidence.py) | Companion archive integrity verification |
| [tools/prepare_notebooks.py](tools/prepare_notebooks.py) | Copy verified notebooks to the original project-relative execution paths |

The public notebook filenames use descriptive names. The original numbered notebook identifiers and paths remain in the source-provenance table and in the experiment specifications.

| Original notebook identifiers | Workflow |
| --- | --- |
| 06–08e | Climate classification, ontology feature extraction, time-causal graph construction and semantic validation |
| 09–14 | Historical spatiotemporal models, relation ablations and cross-backbone comparisons |
| 15–19 | Historical artifact audit, capacity-matched controls, independent data acquisition, alternative baselines and graph sensitivity |
| 20–21 | Locked temporal evaluation and paired statistical analysis |
| 22 | Consolidated analysis and ontology workflow evaluation |
| 23 | Exploratory residual-weight sensitivity |

The archived sensitivity experiment is version 1.0; its distributed notebook version 1.1 is a separately versioned source distribution with the same scientific configuration and a smoke-test default. The consolidated analysis notebook version 1.1 corrects a stored sensitivity table export; the corrected notebook was not fully rerun. No archived result is replaced by these distributions.

## Inspecting the evidence and preparing execution

The companion evidence archive contains data, graph/ontology assets, frozen predictions, revision checkpoints and statistical outputs. It is maintained separately from this source repository.

Companion archive SHA-256: `85f91a8e402d598699b0751e49834cdeb973bab53027c6fddaaf9f1b67a9567b`

1. Verify the companion archive before extraction (Python 3.9+):

   ```bash
   python tools/verify_evidence.py /path/to/evidence.zip
   ```

2. Extract the verified archive into a new project directory. Preserve its original data, ontology and experiment paths.
3. Stage the notebooks using the verified source-provenance mapping (Python 3.9+):

   ```bash
   python tools/prepare_notebooks.py /path/to/extracted-project
   ```

   The staging tool validates distributed notebook hashes, uses their exact original filenames under `03_Notebooks/`, and refuses to overwrite any different existing notebook. It does not modify notebook content or experiment artifacts. Launch the staged copies for execution rather than the renamed repository copies.

4. Configure the `SOLAR_PROJECT_ROOT` environment variable to point to the extracted project directory, with `01_Data/`, `02_Ontology/`, `03_Notebooks/` and `04_Experiments/` at that root. For archived input layouts, `SOLAR_ARCHIVE_ROOT` can be set where supported.

Existing forecasts and result tables can be inspected without new training. The paired statistical analysis and consolidated analysis notebooks use frozen experimental results. The 2025 holdout files, original input manifests and frozen checkpoint hashes must not be altered.

## Execution and scope

The notebooks document software dependencies and fixed experimental configurations. Full neural training uses a GPU; statistical analysis and archive integrity checks can use CPU. Use an isolated run directory and preserve evidence identifiers.

The evidence archive includes revised checkpoints and stored forecasts; historical training checkpoints and external climate rasters are not included. Complete clean-environment execution and reconstruction of all historical training runs have not been demonstrated. Archive integrity verification does not establish independent replication of the findings. Results concern fixed sites and retrospective weather records, not real-time PV generation or independent geographic validation.

## License

Original author-owned source code and associated repository documentation are released under the [MIT License](LICENSE). The license does not grant rights over third-party materials, external dependencies, datasets, archived experimental artifacts or model checkpoints that are governed by separate terms.

## Third-party software and data

- **TimeXer**: [official upstream repository](https://github.com/thuml/TimeXer), pinned commit `76011909357972bd55a27adba2e1be994d81b327`. The notebooks retrieve TimeXer externally; the upstream repository is not bundled here. Credit the original authors of *TimeXer: Empowering Transformers for Time Series Forecasting with Exogenous Variables* (NeurIPS 2024). The applicable upstream licensing terms at the pinned revision have not been confirmed; use or redistribution requires compliance with the applicable terms and permissions. The MIT License in this repository does not license upstream TimeXer code.
- **ERA5 and Open-Meteo**: ERA5-derived weather records were acquired through the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api). Consult the [Open-Meteo data license](https://open-meteo.com/en/license) and [ERA5 dataset terms](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) and retain relevant attribution.
- **Köppen–Geiger climate classification**: Beck et al. (2018), [publication](https://doi.org/10.1038/sdata.2018.214), [Figshare dataset](https://figshare.com/articles/dataset/Present_and_future_K_ppen-Geiger_climate_classification_maps_at_1-km_resolution/6396959). The original climate raster is retrieved separately; follow its applicable data terms and attribution requirements.
- Other Python libraries and external software are identified in the notebooks and retain their respective licenses. Scientific evidence is distributed separately and is not relicensed by this repository.
