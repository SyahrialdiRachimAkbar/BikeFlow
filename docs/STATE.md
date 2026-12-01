# Project Status

## Verified on 2026-12-01

- The assignment PDF is present. [RUBRIC](RUBRIC.md) maps its mandatory K1–K7 and submission criteria to required evidence.
- The project has a documentation scaffold and contribution templates.
- The original UCI archive is present. ZIP integrity, hourly keys, and label arithmetic passed initial checks. DVC versioning, the split manifest, and implementation evidence for K1–K7 are pending. See [dataset provenance](../data/README.md).

## Open decisions

| Decision | Next evidence and proposed owner |
| --- | --- |
| Group size and unique topic | Coordinator obtains lecturer guidance on the five-person proposal versus the 3–4 student rule, then records the approved roster and topic registration. |
| Dataset and time handling | Data Engineer reviews nominal hour gaps and window coverage, then freezes a manifest and records the DVC version. |
| Evaluation and trigger | ML and monitoring owners approve replay and gate dates, trigger and promotion thresholds, quality fixture, and slice safeguards before experiments. |
| Runtime and clean startup | Backend and QA owners prove the version-pinned Compose and MLflow setup on a second machine. |
| Live demonstration | Team measures end-to-end timing, retains the actual trigger and promotion outcomes, and records a backup run. |

Use [ROADMAP](ROADMAP.md) for the next implementation sequence. At each handoff record the date, owner, rubric ID, exact check and result, evidence link or artifact ID, and unresolved dependency.
