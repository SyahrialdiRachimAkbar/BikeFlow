# BikeFlow Project Specification

## Project title

Implementasi Pipeline MLOps End-to-End untuk Prediksi Permintaan Sepeda Sewaan dengan Deteksi Data Drift dan Pelatihan Ulang Model Otomatis.

## Objective and user

Build a reproducible hourly rental demand forecasting lifecycle. Proposed user: a bike-share operations planner who needs system-wide hourly demand estimates for staffing and availability planning. The dataset has no station-level targets.

## Dataset and target

Use `hour.csv` from UCI Bike Sharing, Hadi Fanaee-T (2013), CC BY 4.0. Its Capital Bikeshare observations cover 2011–2012. Predict `cnt`, total rentals in the hour. The downloaded hourly file contains 17,379 observations. The archive checksum and catalog count discrepancy are recorded with the [dataset provenance](../data/README.md). DVC versioning is pending.

## Evaluation and operating constraints

Propose MAE as the primary metric and RMSE and WAPE as secondary metrics. See [CONTRACTS](CONTRACTS.md) for split, replay, and evaluation rules. Reserve chronological historical observations for simulated production. Keep training CPU-compatible and verify the assignment's under-15-minute retraining constraint. A sub-60-second rehearsal target is a local goal subject to benchmarking. Stage images, dependencies, data, and artifacts before an offline core demo. The GitHub CI proof is a separate demo step.

## Scope

The mandatory lifecycle and permissible tools are in [RUBRIC](RUBRIC.md). Bonus work starts after the core lifecycle can be demonstrated with reproducible evidence.
