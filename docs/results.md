# Verified benchmark report

Source: [GitHub Actions run 49462003133](https://github.com/evonyxpro/sentinel-ai/actions/runs/49462003133), 15 December 2026. Unit tests and HTTP endpoint smoke tests passed.

| Model | Accuracy | F1 | False positive rate |
|---|---:|---:|---:|
| Local | .799 | .768166 | .190972 |
| Federated | .799 | .766551 | .185764 |
| Centralized | .799 | .766007 | .184028 |

Federated accuracy matches centralized accuracy on this synthetic holdout. No privacy guarantee or real-world intrusion detection claim follows.

See [methodology](methodology.md) for experimental assumptions and limitations.
