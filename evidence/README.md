# Ontology-guided spatial graph augmentation for day-ahead solar irradiation forecasting

**Reproduction package v1.1**

This archive contains archived scientific artifacts for the reported experiments, including 220 author-trained neural checkpoints, their original training and validation records, dated graph and semantic artifacts, frozen preprocessing and evaluation records, per-seed predictions, and statistical analysis outputs. The integrated manifest links each run and reported table to the corresponding artifacts. This package is intended for verification and reuse with the associated article.

## Resources

- Research repository: https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting
- Meteorological dataset, Version 2: https://doi.org/10.5281/zenodo.25410352
- TimeXer original implementation: https://github.com/thuml/TimeXer, commit `76011909357972bd55a27adba2e1be994d81b327`. Obtain the original implementation separately under its applicable terms. No upstream TimeXer source tree or pretrained upstream weights are redistributed.

## Organization

| Path | Contents |
| --- | --- |
| `01_Data/Metadata/` | Original validated site metadata. Time-series input data are available separately from Zenodo. |
| `02_Ontology/` | Ontology development assets, external climate classifications, RDF, SHACL and presentation views. |
| `03_Notebooks/` | 22 source notebooks preserving the archived execution paths. |
| `04_Experiments/` | Frozen checkpoints, canonical and alternative graph tensors, records, predictions, graph mappings, and analysis results. |
| `reproduction/` | Integrated run/graph/data/lock manifest, manuscript evidence map, external input map, and read-only verification script. |
| `docs/notebook_source_provenance.csv` | Source and distributed notebook identities. |
| `REPRODUCTION_FILE_INVENTORY.csv` | Byte lengths and SHA-256 for every other file in this archive. |

## Verify the archive

Download the release asset and the dataset archive `ERA5_Solar_Irradiation_24_Indonesian_Locations_2022_2025_v1.0.zip` from the Zenodo Version 2 record. Extract the release ZIP to a new directory, preserving paths. From the extracted directory run (Python 3.9+, NumPy for exact tensor reconstruction):

```bash
python reproduction/verify_reproduction.py /path/to/IJIES_Reproduction_Package_v1.1.zip --dataset /path/to/ERA5_Solar_Irradiation_24_Indonesian_Locations_2022_2025_v1.0.zip
```

To additionally restore the 55 exact external input files to the extracted project tree, pass `--restore-to .`. The script verifies the dataset archive and every input hash before restoring missing files, and refuses to overwrite differing files. The canonical input CSVs are restored in `01_Data/Processed/` and the original Notebook 17 directory. The legacy historical data ZIP itself is not redistributed; its exact prepared CSV inputs are supplied through Zenodo. The original historical per-site raw CSVs are also available from https://doi.org/10.5281/zenodo.23410974. Some early exploratory notebooks and historical training checkpoints need additional original dependencies or outputs; the retained historical predictions and results are provided for audit.

See [reproduction/README.md](reproduction/README.md) for interpreting the manifest and frozen experiment chronology. Set `SOLAR_PROJECT_ROOT` to the extracted project root where supported, and use an isolated working copy for execution so the frozen evidence is not overwritten. The verification command checks saved predictions and recomputes locked MAE/RMSE without training or inference; it does not certify end-to-end rerunning all notebooks.

## License and attribution

The author-owned original notebook and script code is available under the MIT license in `CODE_LICENSE`. The author-owned ontology, documentation and experimental results are provided under CC BY 4.0, subject to applicable third-party terms. Checkpoints are author-trained model state dictionaries provided for reproducing the reported experiments; the code license does not confer rights over third-party software or data and no separate checkpoint relicensing of upstream software is asserted.

The meteorological inputs derive from ERA5 reanalysis accessed through Open-Meteo. See the linked Zenodo dataset documentation and source attribution, including Copernicus Climate Change Service / ECMWF and Open-Meteo. The external Köppen-Geiger classification reference is Beck et al. (2018), https://doi.org/10.1038/sdata.2018.214. Obtain external raster and software dependencies separately under their applicable terms.
