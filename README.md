# Contoso Health Analytics — Readmission Risk (Synthetic Demo)

This repository is a **synthetic training example** for the course *Git and GitHub: Team Workflows for ML Projects*. It does not contain real patient data or deployed models.

It demonstrates the three tracked artifacts needed to understand an ML training run:

1. **Code:** `src/train.py` (small illustrative training script).
2. **Environment:** `envs/train.yml` (pinned Python dependencies).
3. **Data version:** `configs/train-config.yml` (a pointer to a synthetic immutable data snapshot; no dataset committed to Git).

Changes to environment dependencies should be proposed from a feature branch, described in the pull request, and reviewed by a teammate who can assess ML compatibility. The example pull request template is in `.github/pull_request_template.md`.

**Important:** Model reproducibility also depends on immutable datasets, available dependencies, run parameters, seeds, and hardware/runtime behavior. A Git commit alone does not guarantee identical model outputs.
