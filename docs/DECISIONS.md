# Decisions

| ID | Status | Decision and rationale |
| --- | --- | --- |
| D01 | Brief-approved | Use UCI hourly rental counts and reserved chronological replay. Rehearse the core demo with local assets. |
| D02 | Brief-approved | Use a contract-first monorepo, minimal local infrastructure, and human review. Defer live APIs, Prefect, PostgreSQL, and Kubernetes unless approved. |
| D04 | Proposed | Use local MLflow with SQLite and local artifact storage. Verify selected MLflow versions, registry/alias persistence, and Compose volume behavior first. |
| D05 | Proposed | Adopt MAE as the primary metric and calendar-only v0 inputs. Freeze cutoffs, trigger, candidate gate, and slice safeguards after reviewing [CONTRACTS](CONTRACTS.md). Set the thresholds before tuning or measuring the promotion set. |
| D06 | Open | Lecturer confirmation of group size and topic registration. See [TEAM](TEAM.md). |
| D07 | Proposed | Use a single replay command for reports and label-gated retraining. Start modeling with scikit-learn on CPU and benchmark before adding dependencies. |

For each accepted proposal, record the approving owners, date, rationale, evidence, and any superseded entry. A proposed threshold is not a reported result.
