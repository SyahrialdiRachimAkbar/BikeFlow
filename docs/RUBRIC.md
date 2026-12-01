# Assessment Rubric

Authority: [Project Akhir MLOps](../project_mlops.pdf), PDF pages cited below. Regular weights total 100%. Bonus maximum is 10 points across eligible additions; the PDF gives no per-item allocations.

| Criterion | Weight | Acceptance and evidence to collect |
| --- | ---: | --- |
| M1 Proposal (pp. 14, 17) | 5% | Max. 2 pages with group and NIMs, problem/user, dataset source/size/license and replay plan, main metric and measurable promotion threshold, and architecture diagram. |
| K1 Data and versioning (pp. 6, 17–18) | 10% | DVC-tracked data or sample; fixed train/val/test split with recorded seed and data hash/version in tracking; validate columns, types, ranges and missingness before training; reserve a new batch. Provide automated validation and reproducible `dvc.yaml` for the top band. The PDF allows local or Google Drive DVC storage. |
| K2–K3 Tracking and registry (pp. 6–7, 17–18) | 15% | At least 10 runs and 3 algorithms/architectures including baseline. Record train/validation metrics, parameters, data version, Git SHA and artifacts for each run. Track at least one hyperparameter study as a parent run with nested trial runs. Explain selection. Register models and use `champion`/`challenger` aliases with alias-based serving. |
| K4 Serving and Docker (pp. 7, 17–18) | 15% | Docker Compose clean startup; GET /health exposes status and active version; POST /predict validates JSON with Pydantic; log input, output, time and model version. |
| K5 CI and tests (pp. 8, 17–18) | 15% | GitHub Actions on push and PR, Ruff or flake8, pytest data validation/preprocessing tests, model shape/domain and preset quality check on a small evaluation fixture, API health 200 and invalid prediction 422, Docker build, README CI badge. |
| K6–K7 Monitoring and redevelopment (pp. 5, 9, 16–18) | 15% | Compare training reference and new production data; show drift and performance reports with an explicit trigger. Retrain from new labeled data, log challenger, compare v1/v2 on identical evaluation data, promote only if the preset gate passes, show new active version without changing code and link runs in the comparison. The rubric expects an improved v2 and a successful promotion in the full demo; report a failed gate honestly. |
| Reproducibility and documentation (pp. 12, 15, 17–18, 20) | 10% | Another member reproduces clone → DVC pull → Compose. README covers problem, data, architecture, setup, MLflow links/screenshots, v1/v2 and ownership. Model card covers intended use, limitations, training data, metrics and bias risks. Collect technical report and traceable evidence. |
| Presentation and demo (pp. 16–18) | 15% | All members speak. Run the six steps in [DEMO](DEMO.md), explain the complete lifecycle and answer questions. |

## Permitted tools (PDF pp. 6–10)

Python ≥ 3.10 with `requirements.txt` or `pyproject.toml` (Conda `environment.yml` allowed), Git + GitHub, and DVC (justified Git LFS alternative). Validation may use Pandera, Great Expectations, or assertions. Tracking/registry may use MLflow or W&B. Tuning may use Optuna, GridSearchCV, or Ray Tune. FastAPI is the listed API choice, with Flask or BentoML permitted; Docker + Compose is the container choice, with Podman listed. The tool table allows GitLab CI as an alternative, while K5 explicitly specifies GitHub Actions; BikeFlow targets GitHub Actions. Testing uses pytest and Ruff or flake8. Monitoring may use Evidently, Prometheus/Grafana, or manual statistical tests such as KS or PSI. Model framework is open. Justify equivalent tools in the report.

## Milestones, submission, and integrity

- Weeks 13–15 deliverables and final file formats are in [ROADMAP](ROADMAP.md) (PDF pp. 14–15).
- Use one GitHub repository per group, invite the lecturer if private, and register a unique topic at M1. Train at least one model yourselves, keep retraining under 15 minutes on a laptop or Colab, use legal data, and choose Indonesian or English consistently for code and README. See the group-size discrepancy in [TEAM](TEAM.md) (p. 4).
- Individual mark = group mark × contribution factor 0.6–1.0, based on commit/PR history, signed contribution sheet and Q&A. Use feature branches, CI before merging, peer review and issues to record ownership (pp. 13, 17).
- Attribute external and AI-assisted material in the README/report; members must explain their code. Unattributed copying or plagiarism can result in a project grade of zero. Use lawful data and keep credentials out of Git (p. 19).
- Bonus options (p. 17): cloud deployment, automated CD, scheduled continuous training, Prometheus/Grafana, or Streamlit/Gradio.

Mark a criterion complete only with actual evidence, such as a test result, artifact, run ID, repository reference, or rehearsed demo check.
