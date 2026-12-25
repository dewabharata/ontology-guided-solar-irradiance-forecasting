# Manuscript alignment — reproduction package v1.1

Manuscript: *Ontology-Guided Spatial Graph Augmentation for Day-Ahead Solar Irradiation Forecasting Across Deep Learning Backbones* (IJIES 20267078).

| Record | SHA-256 / version |
|---|---|
| Revised manuscript v1.6 (DOCX) | `eed65a7a6a007212cd0b0dbceac5d6b8a13f8026304016e09c2e1894b1a8c695` |
| Evidence reporting baseline v1.5 (DOCX) | `10db02bef77ee1399ee7d4b6dcabc1f9aba9a2c80b471f3cac9731fac162f00f` |
| IJIES_Reproduction_Package_v1.1.zip | `18eaaf83f70d4253875365042943e7562de20642dce74781f071ced1f03a9c93` |
| Original locked evaluation record | `8557f13ed723f8f8775a7b304fa827278232455a9a9601dc5531a0e305ebde35` |
| Official upstream TimeXer | [76011909357972bd55a27adba2e1be994d81b327](https://github.com/thuml/TimeXer/tree/76011909357972bd55a27adba2e1be994d81b327) |
| Dataset | [Zenodo v2](https://doi.org/10.5281/zenodo.25410352) |

The v1.1 package preserves the original frozen artifacts and report-evidence mapping. Manuscript v1.6 marks the latest reporting clarifications in red; these are: the first eligible training target date (31 January 2022), the distinction between 21,888 raw historical training/validation mappings and 21,168 eligible forecasts (720 lookback-only mappings), exact upstream implementation identity, and versioned resource availability. No results, figures, checkpoint bytes, graph snapshots, evaluation lock, preprocessing settings, or model-selection decisions are changed. The 2024 test period had been inspected before expansion of cross-backbone experiments; the 2025 locked evaluation retains its original protocol.

The archive and its individual-file representation are byte-equivalent on a per-file basis. The canonical manifest is [evidence/reproduction/README.md](../evidence/reproduction/README.md), and the integrated experiment index is [EXPERIMENT_REPRODUCTION_MANIFEST.csv](../evidence/reproduction/EXPERIMENT_REPRODUCTION_MANIFEST.csv). The archive contains 220 author-trained checkpoint instances; 140 were included in the original locked 2025 neural evaluation alongside two deterministic baselines. The other 80 checkpoints are validation-only, including 30 post-holdout exploratory runs. The upstream TimeXer source is referenced, not redistributed.

This record is the correspondence between the manuscript version above and the unchanged scientific package. If the manuscript file changes, its digest and revision description must be updated to match the file actually submitted.
