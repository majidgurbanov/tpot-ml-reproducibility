# Reproducibility scope

The published CSVs are copies of saved experimental outputs, not newly trained results. The summary helper was added for this release and was not used to train the reported models.

## Protocols
Suricata: seed 42; uncapped Random Forest is primary. The 6,000-row cap is a sensitivity analysis. Primary test metrics use known-source alerts after sensor-source exclusion; preserved training partitions include missing-source alerts. Random, source-group and temporal evaluations must not be pooled. Macro-F1 in revised Suricata results averages test-supported classes.

Cowrie: seed 42; training-only source-group validation; 12,000-session training cap. Login predicts the first recorded authentication outcome. Command evaluation is restricted to eligible sessions lasting beyond one second with observed closure. Port ablations repeat model selection; they do not establish a proxy mechanism.

Transition pilot: original seed 20261122; 30-minute observations and subsequent 24-hour target; purged temporal validation selected KNN. Aggregate comparisons retain weak and negative results.

## How to inspect
1. Read README.md and the configurations.
2. Run `python scripts/summarize_results.py` to inspect file dimensions and column names.
3. Compare the appropriate task, split, population and metric with the manuscript; preserve denominators and distinguish accuracy fractions from percentages.

The package cannot independently regenerate predictions, reconstruct all training/validation membership, or retrain models. Raw data and training features are excluded. The published file checksums establish file integrity, not scientific correctness. The original inventory-script revision and deployed Cowrie authentication configuration remain unresolved provenance limitations.
