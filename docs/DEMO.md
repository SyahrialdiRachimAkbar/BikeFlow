# Live Demo Runbook

Source: assignment PDF p. 16. Timebox presentation and demo to 15 minutes total, then allow 5–10 minutes for Q&A. Every member speaks.

## Prepare

On a second teammate machine verify a clean setup and stage images, DVC files, local MLflow state and the initial champion before rehearsal. Capture the Git SHA, dataset version, v1 ID, replay batch ID, predetermined trigger/gate, and latest CI status. Benchmark retraining and have a verified video ready. Keep a recorded initial state so rehearsals can be repeated safely. Assign a speaker and operator for each handoff in [TEAM](TEAM.md).

## Sequence

1. Open MLflow. Show tracked runs, comparison metrics and the champion alias.
2. Call `POST /predict` against the Docker API. Record a valid prediction and the active v1 version.
3. Replay the reserved batch. Present drift, labeled performance, sample coverage, and the predeclared trigger result.
4. Show that the trigger and released labels started retraining. Open the MLflow run and its challenger version.
5. Show the predeclared gate and paired v1/v2 results. On a pass, show the alias change, restart or reload the API, and verify the new version with `GET /health`. On a failure, show the retained champion and mark the promotion step incomplete.
6. Show green GitHub Actions for the last commit. Preserve the run URL and exact SHA.

Afterward record timestamps, run IDs, reports, before/after version checks, elapsed time and any failed steps in [STATE](STATE.md). Use the backup recording honestly if live conditions fail.
