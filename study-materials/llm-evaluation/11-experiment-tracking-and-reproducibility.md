# 11 — Experiment Tracking and Reproducibility

## Start here: Leave enough evidence to repeat a comparison

Experiment tracking means recording what ran, not just its score. A result is hard to interpret later without the code revision, model or offline mode, prompt version, dataset, evaluator and test settings. Save enough detail to rerun a comparison without storing private prompts or customer data.

### Worked example

Use the [starter cases](../../projects/python/01-developer-knowledge-assistant/evals/cases.json) as a template. For an invented comparison, keep dataset and evaluator at version 1 for both runs. Candidate B fixes two no-answer cases but loses the expected source on `gateway`; A gets 6/9 and B gets 7/9. The report should show the three changed case IDs, not just the higher total. These are training numbers, not results from the repository's current assistant.

### Try it yourself

From the repository root run `python projects/python/01-developer-knowledge-assistant/evaluate.py`. Draft a local manifest with the repo commit, dataset path, evaluator command, mode `offline`, and the result. How would you record a later change to the dataset?

**Expected result:** The published baseline reports 9/9. Record a distinct dataset version or hash for a changed dataset, and rerun the baseline and candidate on the same revised cases before comparing their scores.

## Reference notes

Read the details below after you can explain the example in your own words.

## Why results must be reproducible

An evaluation score is useful only when the team knows what produced it. If the dataset, model, prompt, parameters, or retrieval index changes without being recorded, comparing results becomes unreliable.

## 1. Track the complete configuration

Record:
- Application commit/version.
- Model provider and model/deployment identifier.
- Model version where available.
- Prompt template version or hash.
- Generation parameters.
- Retrieval configuration and index version.
- Embedding model and version.
- Dataset version.
- Evaluator version and rubric.
- Run timestamp and environment.
- Results, errors, latency, and usage.

Do not store credentials or restricted prompt content in experiment metadata.

## 2. Use a run manifest

```json
{
  "run_id": "eval-2026-001",
  "dataset_version": "support-cases-v3",
  "prompt_version": "support-prompt-v5",
  "model_id": "approved-model-deployment",
  "temperature": 0,
  "application_commit": "abc1234",
  "evaluator_version": "rubric-v2"
}
```

These are illustrative identifiers, not actual deployed model names.

## 3. Compare runs

A comparison should show overall and per-category scores, hard safety failures, example-level regressions, latency, token use, cost, and errors.

Do not promote based on one overall number.

## 4. Store artifacts safely

Evaluation outputs may contain sensitive user content. Store only what is needed, protect access, and apply retention/deletion rules. For public learning projects, use synthetic data.

## Practice exercise

Create a run manifest and a simple results file for two prompt versions. Compare case-level outcomes and identify the ten largest changes. Record the reasons for accepting or rejecting the new version.

## Self-check

- Why record the application commit?
- Why track the dataset and evaluator version?
- What is a prompt version/hash useful for?
- Why should evaluation output storage be protected?
- What information belongs in a run manifest?

## Official references

- MLflow tracking: https://mlflow.org/docs/latest/ml/tracking/
- Weights & Biases experiments: https://docs.wandb.ai/
