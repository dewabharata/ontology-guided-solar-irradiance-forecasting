# Manuscript alignment — reproduction package v1.1

Manuscript: *Ontology-Guided Spatial Graph Augmentation for Day-Ahead Solar Irradiation Forecasting Across Deep Learning Backbones* (IJIES 20267078).

| Record | SHA-256 / version |
|---|---|
| Revised manuscript v1.9 (DOCX, 700,506 bytes) | `1fe7f491da9b3430d3f4222396169c318d2df5616fe793c198bd2ea3622c91dc` |
| Previous alignment v1.8 | [Record](MANUSCRIPT_ALIGNMENT_v1.8.md) |
| Evidence reporting baseline v1.5 (DOCX) | `10db02bef77ee1399ee7d4b6dcabc1f9aba9a2c80b471f3cac9731fac162f00f` |
| Frozen reproduction package tag v1.1 | [c92d6761ff9e0222b77cf163650a518c9216b0f939861addba33e1a3350a6bfb](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/tree/v1.1) |
| IJIES_Reproduction_Package_v1.1.zip | `18eaaf83f70d4253875365042943e7562de20642dce74781f071ced1f03a9c93` |
| Original locked evaluation record | `8557f13ed723f8f8775a7b304fa827278232455a9a9601dc5531a0e305ebde35` |
| Official upstream TimeXer | [76011909357972bd55a27adba2e1be994d81b327](https://github.com/thuml/TimeXer/tree/76011909357972bd55a27adba2e1be994d81b327) |
| Dataset | [Zenodo v2](https://doi.org/10.5281/zenodo.25410352) |

The [original v1.6 alignment record](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/blob/v1.1/docs/MANUSCRIPT_ALIGNMENT_v1.6.md) documents the reporting clarifications for the frozen package: the first eligible training target date (31 January 2022), 21,888 raw historical training/validation site–date mappings versus 21,168 eligible forecasts (16,800 training and 4,368 validation), the 720 lookback-only mappings, exact upstream implementation identity, and availability of versioned resources. Manuscript v1.7 refined bibliographic and citation details. Manuscript v1.8 updated the wording of the GitHub availability statement. Manuscript v1.9 updates only the wording of the disclosure section, without changing the research methodology or reported results. The scientific findings, tables, figures, equations, underlying evidence and evaluation protocol are otherwise unchanged from the prior aligned manuscript.

The July–December 2024 test period had been examined before expansion of cross-backbone experiments. The separate 2025 locked evaluation retains its original protocol. The archive contains 220 author-trained neural checkpoint instances, of which 140 entered the original locked 2025 neural evaluation alongside two deterministic baselines; the remaining 80 are validation-only, including 30 post-holdout exploratory residual-weight runs. Historical archived predictions are not part of that lock. The upstream TimeXer source is referenced, not redistributed.

The [v1.1 release](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/releases/tag/v1.1) and [individual-file representation](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/tree/v1.1/evidence) preserve the original frozen evidence. The [integrated reproduction manifest](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/blob/v1.1/evidence/reproduction/README.md), [experiment manifest](https://github.com/dewabharata/ontology-guided-solar-irradiance-forecasting/blob/v1.1/evidence/reproduction/EXPERIMENT_REPRODUCTION_MANIFEST.csv), graph and preprocessing manifests, and report-evidence map identify the checkpoint hashes, original lock record, graph tensors and cutoff metadata, preprocessing settings and per-seed predictions.

This additional alignment record links the updated manuscript to the unchanged reproduction package; it does not alter or replace the v1.1 tag, release or frozen scientific files. If the manuscript changes again, the correspondence and digest must be updated to match the file actually submitted.
