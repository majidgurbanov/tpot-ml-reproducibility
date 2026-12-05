# T-Pot ML research materials

A compact companion repository for a study of evaluation reliability in T-Pot telemetry.

- **results/**: aggregate Suricata primary, factorial and ablation results; Cowrie comparisons; cross-service prediction and multiservice prevalence.
- **configs/**: recorded model and environment settings.
- **scripts/**: a small helper to inspect the aggregate tables.
- **REPRODUCIBILITY.md**: experimental scope and limitations.

Run `python scripts/summarize_results.py` with Python 3.10 or later. It reads the released tables; it does not independently recompute their metrics.

Suricata labels are detector categories, not independently verified attack labels. Cowrie login success represents an emulated response. Negative forecasting results are retained.

No raw logs, databases, individual predictions, split manifests, fitted models, source identifiers, credentials or manuscript files are included. This is an aggregate-results and configuration release, not a full training reproduction package. Original training scripts and private input tables are not distributed here. No dataset DOI is claimed. Licensing terms have not been selected by the authors.
