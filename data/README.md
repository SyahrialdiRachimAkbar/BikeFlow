# Bike Sharing Dataset

The [original UCI archive](source/bike-sharing-dataset.zip) contains `hour.csv` (17,379 observations), `day.csv` (731 observations), and the publisher's `Readme.txt`. BikeFlow uses `hour.csv` to forecast the hourly total rental count, `cnt`.

- SHA-256 of the archive: `b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401`
- Coverage: 2011-01-01 00:00 through 2012-12-31 23:00, with 165 missing nominal hours. The observed calendar-hour keys are unique.
- UCI's catalog lists 17,389 instances. The recorded count of 17,379 comes from the archived hourly CSV.

The source archive is unchanged. DVC tracking and the frozen split manifest are pending.

Fanaee-T, H. (2013). Bike Sharing [Dataset]. UCI Machine Learning Repository. [Dataset catalog](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) · [DOI](https://doi.org/10.24432/C5W894) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
