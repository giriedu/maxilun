# Machine Learning Lifecycle: Train, Evaluate, Operate

Use this for models trained on the project's own data: classification, regression, forecasting, anomaly detection, clustering, recommendation, vision, audio, and other neural models. For changing the weights of a language model, read `local-model-training.md`.

---

## 1. Frame the Decision

Write down: the decision the prediction changes, the unit predicted, the target, the horizon, what is known at prediction time, and the cost of each kind of error. If nobody acts on the output, stop.

Build a baseline first: last value or seasonal value for forecasts, majority class or a simple rule for classification. A model that cannot beat it is not ready.

## 2. Split Without Leakage

| Data | Split |
|---|---|
| Forecasting | By time, with rolling-origin backtests |
| Several rows per person, device, or site | By group |
| Images or audio from sessions | By session or location |
| Independent rows | Random, stratified when classes are rare |

Fit scaling, imputation, encoding, feature selection, resampling, and calibration on the training part only. Keep a final holdout that tuning never sees.

Leakage to look for: values recorded after the outcome, aggregates over the whole period, target encoding on all rows, IDs that stand in for the label, and duplicates across splits. A surprisingly good score is a reason to search for leakage.

Do not relabel data or drop outliers to raise a score.

## 3. Metrics

- Pick the metric from the error cost. For rare events use precision, recall, and a threshold set by cost; accuracy misleads.
- Report forecasts per horizon and state which future inputs the forecast needs.
- Validate anomaly scores against labelled incidents. An unusual value is not automatically a fault.
- Show the baseline, the spread across folds, and results per relevant segment. For decisions about people, compare error rates between affected groups.

## 4. Neural Models

- Prefer a pretrained model. State what a larger architecture is expected to improve.
- Before a long run, inspect one batch by hand: shapes, dtype, masks, normalization, labels.
- Overfit a handful of samples on purpose. If the loss does not collapse, the pipeline is broken. If it does, that proves the pipeline, not the model.
- Watch for NaN or Inf, exploding gradients, and a loss that never moves.
- Augment training data only, and only in ways that keep the label true.
- To resume, save optimizer, scheduler, scaler, and RNG state. Weights alone are enough for inference, not for continuing a run.
- Passing on one GPU does not prove multi-GPU: check sharding, metric aggregation, and that one rank saves.
- In reinforcement learning, separate termination from truncation and evaluate in a different environment instance.

## 5. Reproducible Artifacts

Store together: model, preprocessing, feature schema, label map, config, seed, split definition, dataset version, library lock, and metrics. Serving must load this same bundle.

Load models only from sources you trust: pickle-based formats can run code on load. Prefer formats that hold tensors only, such as safetensors, when supported.

## 6. Operate (MLOps)

- Use the platform already present. A versioned folder with a manifest is a valid registry for one team.
- Choose batch, online, or streaming from how fast the decision is needed.
- Share one transformation between training and serving. Test that both give the same output for the same row.
- Release by shadow, canary, or batch comparison, with the threshold agreed beforehand. Shadow traffic still copies real data; apply the same access rules.
- Monitor input quality, latency, errors, and prediction quality once labels arrive. Statistical drift is a prompt to investigate, not proof of worse results.
- Name an alert owner. Rollback restores the model **and** its feature schema. It does not reverse decisions already made.
- Retraining promotes a model only through the same evaluation gate as the first release.

## 7. Proof

Report the split, baseline, holdout metrics, and known blind spots. Test inference with a missing value, an unseen category, a wrong schema, and an empty batch. After export or quantization, compare predictions with the original within a stated tolerance. If the holdout has not been run, make no quality claim.
