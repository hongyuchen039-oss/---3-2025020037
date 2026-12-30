# Resolution retest

Only grid resolution changed: 0.10 m/cell (baseline) to 0.05 m/cell (retest). The same seven `base_link` rays and the same free/occupied Log-odds increments were used. The baseline and retest NPZ files are kept in separate directories.

| Metric | Baseline 0.10 m | Retest 0.05 m |
|---|---:|---:|
| Grid dimensions (height × width) | 35 × 36 | 70 × 72 |
| Observed cells | 182 | 377 |
| Beam 0 path cells | 25 | 49 |
| Hit probability | 0.700567 | 0.700567 |
| Free probability | 0.057324 | 0.057324 |

The identical scores are the observed outcome for this dataset and update rule; they do not establish improved sensor or localization accuracy.
