# Team and Ownership

The assignment allows 3–4 students (PDF p. 4). Five roles are proposed. Lecturer approval or a revised membership plan is pending. The technical work may proceed. Member names, NIMs and assignments are unconfirmed.

| Proposed role | Primary paths and rubric | Handoff and downstream owners |
| --- | --- | --- |
| Data Engineer | `data/`, `dvc.yaml`, `src/data/` · M1, K1 | Versioned dataset, validation, and split/replay manifest to ML and MLOps |
| ML Engineer | `src/features/`, `src/models/`, `MODEL_CARD.md` · K2–K3 | Fitted pipeline, inference signature, quality metrics, run IDs, and initial champion to Backend and MLOps |
| MLOps Engineer | `src/monitoring/`, `reports/` · K6–K7 | Consume released labels and Backend logs. Deliver replay, trigger, paired evaluation, and alias decision to Backend and QA |
| Backend Engineer | `api/`, `Dockerfile`, Compose · K4 | Agree API schema with ML. Provide prediction logs to MLOps and clean startup to QA |
| DevOps and QA Engineer | `tests/`, `.github/`, integration setup in README · K5 | Agree fixtures with component owners. Deliver lint, test, build, integration, and clean-start evidence to all owners |

All members share documentation, testing, reviews, integration, and presentation. Assign issues in GitHub and use individual feature branches. Review contract changes with affected owners. Require green CI and a human reviewer before merging. Keep focused commits and review records as evidence; record actual individual work in the signed contribution sheet. Read [RUBRIC](RUBRIC.md) for the contribution factor.

At M1 choose a coordinator from the approved roster to own lecturer confirmation, topic registration, and submissions. Assign speakers and operators before M3. If membership is capped at four, combine technical ownership only after the team agrees on the revised workload.
