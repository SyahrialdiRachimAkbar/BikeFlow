# Architecture

Proposed contract-first monorepo. See [CONTRACTS](CONTRACTS.md) before implementing a handoff and [DECISIONS](DECISIONS.md) for approval status.

```mermaid
flowchart LR
    A["UCI hour.csv / DVC"] --> B["Validate and split"]
    B --> C["Train and tune / MLflow"]
    C --> D["Registry: champion and challenger"]
    D --> E["FastAPI / Docker Compose"]
    E --> F["Prediction logs"]
    B --> G["Reserved replay data"]
    F --> H["Drift and performance reports"]
    G --> H
    H -->|"Trigger and labels ready"| I["Retrain from released labels"]
    I --> J["Evaluate challenger on shared gate"]
    J -->|"Pass only"| D
```

| Path | Responsibility |
| --- | --- |
| `data/` | Raw DVC pointer, dataset provenance, versioned replay and split references |
| `src/data/`, `src/features/` | Validate, split, and transform through a shared fitted pipeline |
| `src/models/` | Baselines, training, tuning, evaluation, and model registry |
| `api/` | FastAPI endpoints, Pydantic schemas, champion resolution, prediction log |
| `src/monitoring/` | Replay, reports, trigger, retraining and promotion orchestration |
| `reports/` | Generated drift, performance, and v1/v2 evidence |
| `tests/`, `.github/` | Unit, model, API and integration tests, CI and contribution templates |
| `dashboard/` | Existing optional UI space; defer implementation |
| `docs/` | Assessment, project contracts, planning, and evidence pointers |

Start with Python, pandas, scikit-learn, Optuna, DVC, MLflow, FastAPI/Pydantic, Docker Compose, GitHub Actions, and pytest/Ruff. Use explicit schema checks and a statistical report as permitted by the assignment. The proposed first model comparison uses a historical-median baseline, ridge regression, and histogram gradient boosting within scikit-learn. Benchmark the candidates on CPU before extending the stack.

Use one local MLflow service with persistent SQLite and local artifacts, subject to version and restart tests. The model artifact owns fitted preprocessing. Use a single replay command to generate reports and conditionally run training and the promotion gate. Persist the result by batch and evaluated model versions so a repeat invocation can report the existing decision. Stage the same data, images, and model artifacts for offline rehearsal.
