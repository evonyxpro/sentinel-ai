# Research methodology

## Research question
Compare federated and centralized learning under client distribution shift.

## Experimental design
Three clients generate 300 samples each with different feature means. A separate seed generates 1,000 evaluation samples. Logistic regression uses batch gradient descent; FedAvg weights client parameters by sample count. Compare accuracy, F1 and false-positive rate.

## Reproduction
Run `python experiment.py` and `python -m unittest discover -v`. GitHub Actions stores the generated JSON as a benchmark artifact.

## Limitations
Synthetic labels follow a logistic model, favoring the chosen classifier. No packet captures, adversarial robustness, differential privacy or network deployment are evaluated.

## Interpretation
Report both baseline and proposed method, including unfavorable outcomes. Do not generalize synthetic results to real-world performance. This is an AI-assisted exploratory prototype, not a peer-reviewed study.
