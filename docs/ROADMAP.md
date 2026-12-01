# Roadmap

| Milestone | Assessment time | Work and exit evidence |
| --- | --- | --- |
| M1 Proposal | Week 13 | Confirm topic and proposed user, human ownership, dataset/license, replay design, MAE and draft promotion gate. Deliver proposal of at most 2 pages including a pipeline diagram. |
| M2 Progress | Week 14 | K1–K4. Version and validate data, freeze splits, track baseline and tuning runs, register aliases, and prove health/prediction from Compose. Start K5 tests and CI during this milestone. |
| M3 Final | Week 15 | Complete K5–K7, report drift and performance, replay/retrain, measure paired v1/v2 results, demonstrate gate and active serving version, and reproduce the full setup on a second machine. Package submission and rehearsal evidence. |

## First implementation sequence

1. Confirm the approved team size, topic and owner assignments, then identify the shared GitHub repository. Open contract-review issues and verify the downloaded dataset's hash, row count, and chronological coverage before freezing K1 split boundaries.
2. After handoffs are approved, build the baseline and tracking, add the API schema and a development fixture, and establish CI lint, test, and build gates. Owners can take these in parallel.
3. Integrate the trained champion and prove clean Compose startup. Then add replay, reports, and gated retraining. Rehearse before attempting bonuses.

## Submission checklist

PDF pp. 14–16, 20: use GitHub tag/release `v1.0` before the deadline; send repo URL, technical report PDF (at most 10 pages), presentation PDF (10–15 slides), linked 5–7 minute demo video (unlisted YouTube or Google Drive), and signed role/percentage contribution sheet. One representative submits per the lecturer's instructions. Use `MLOPS_Kel<XX>_<JudulSingkat>_<Jenis>.pdf` for the PDFs. Late penalty is 10 points/day up to 3 days, then zero. Check actual dates and submission link with the lecturer.
