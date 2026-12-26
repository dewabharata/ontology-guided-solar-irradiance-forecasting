# Notebook 14 — Cross-backbone comparative findings

Results are based on recomputed prediction-level errors across five random seeds.
Validation Jan–Jun 2024; test Jul–Dec 2024 (post-hoc for later experiments).

## Within-backbone spatial GCN improvements
| Split | Backbone | Metric | Error reduction (%) | Improved seeds / 5 |
|---|---|---|---:|---:|
| validation | LSTM | MAE | +2.39% | 5/5 |
| validation | LSTM | RMSE | +2.35% | 5/5 |
| validation | BiLSTM | MAE | +2.61% | 5/5 |
| validation | BiLSTM | RMSE | +2.31% | 5/5 |
| validation | iTransformer-style | MAE | +3.42% | 5/5 |
| validation | iTransformer-style | RMSE | +4.22% | 5/5 |
| validation | TimeXer | MAE | +3.12% | 5/5 |
| validation | TimeXer | RMSE | +2.87% | 5/5 |
| test | LSTM | MAE | +4.03% | 5/5 |
| test | LSTM | RMSE | +3.08% | 5/5 |
| test | BiLSTM | MAE | +2.43% | 5/5 |
| test | BiLSTM | RMSE | +2.25% | 5/5 |
| test | iTransformer-style | MAE | +5.38% | 5/5 |
| test | iTransformer-style | RMSE | +5.96% | 5/5 |
| test | TimeXer | MAE | +6.18% | 5/5 |
| test | TimeXer | RMSE | +4.79% | 5/5 |

## Interpretation
The ontology-based pipeline supplies structured and validated relations for reusable graph learning. These results test predictive improvement from graph-augmented backbones, not a claim that every semantic edge improves error.

## Boundaries of evidence
- The 2024 test was already examined in Notebook 11; later arms (G10/G11 and Notebook 13) are post-hoc exploratory.
- Standalone backbone vs +GCN contrasts are not parameter-matched; improvements cannot be attributed solely to ontology semantics.
- G2 uses a spatial-only one-branch GCN; G11/G10 use two-branch GCN; G7/G8 use GATv2.
- The iTransformer-style implementation is a custom inverted-attention implementation, not official iTransformer.
- Data represent ERA5-derived daily irradiation and are not independently measured station targets.
- OWL2 DL consistency is shown for a derived normalized view, not the canonical RDF graph.
- Fewer than five independent data splits; five seeds are correlated through the same calendar/location observations.