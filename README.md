# Machine learning on T-Pot honeypot telemetry

Research artifacts for alert-category reconstruction, Cowrie session outcomes,
and subsequent cross-service activity. Negative results and majority baselines
are retained. This is an empirical evaluation, not a validated production IDS.

## Verify the published artifacts

Python 3.10.11 was used for the experiments. In a new environment:

```sh
python -m pip install -r requirements.txt
python verify_results.py
python verify_results.py --bootstrap
```

The verifier checks release SHA256 checksums, recomputes metrics from saved
predictions, and writes to a new `verification_output` directory. The optional
bootstrap reproduces the four paired source-group RF-minus-stump intervals
with 2,000 replicates and seed 42. No models are trained by these commands.
Use a different `--output` path for another run; existing outputs are refused.

## Contents and scope

- `predictions/`: anonymous source groups and saved predictions; no raw logs.
- `results/`: original aggregate outputs, including negative results.
- `configs/`: original recorded protocols, not a claim that every later
  sensitivity analysis uses the original cap.
- `archive/`: original historical source snapshots for methodological inspection.
  They require nonpublic inputs and their original directory layout. They are
  not the executable entry point for this public package.
- `provenance/`: original and release checksums and known limitations.

## Interpretation

Suricata labels are rule categories, not malicious/benign ground truth.
Sensor-source alerts were excluded before constructing the revised partitions.
No-cap RF training still included missing-source alerts. Primary reported
evaluation restricts the existing test partitions to known-source alerts;
it does NOT retrain on a known-source-only pool. Separate output records show
the full pool and missing-source subset. Macro-F1 uses test-support classes.
The SSH stump is the recorded capped-training rule, not refitted here.

The cap-sensitivity table retains missing-source test alerts and therefore has
a different temporal denominator from the primary known-source table.
The completed historical permutation test concerns the original unfiltered
capped binary source split, not the revised known-source uncapped model.

Cowrie login labels reflect the first recorded login outcome. Command prediction
is conditional on sessions lasting longer than one second with observed closure.
Random-split sources overlap. The ablation summary in `cowrie_check.csv` is
distinct from the original port/protocol versus full-feature experiments;
the latter are the prediction files distributed here.

The cross-service pilot uses seed 20261122 and has weak predictive performance.
Other principal experiments use seed 42. See DATA_AVAILABILITY.md for limits.

No manuscript DOI or archived release DOI has been assigned in this package.
No software/data license is asserted: licensing remains an author decision.

