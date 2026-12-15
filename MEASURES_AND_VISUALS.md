# NHS A&E Operations — Power BI Build Guide

## Source data
Do not use `healthcare_visits.csv` for NHS findings; it is synthetic demo data. Download the latest official monthly A&E CSV/XLS from:
https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/

Save the downloaded CSV under `data/`. Inspect its headers and release notes before building the model. Use `PowerQuery/LoadNHSMonthlyAE.pq` as a starting point after changing its local file path.

## Model and measures
Create a fact table named `AE`. Map the official fields to `Period`, `Org_Code`, `Attendances`, `Admissions` and `Breaches` only after confirming the actual field definitions. Some releases provide a percentage metric rather than a raw breach count; do not calculate a breach rate from a percentage as if it were a count.

Use `measures.dax` only after mapping the fields. Create a calendar table related to the period field.

## Suggested report pages
1. **National Overview:** total attendances, admissions and four-hour performance.
2. **Monthly Trends:** attendance and performance trends by period.
3. **Provider Comparison:** activity and performance by provider, where the source supports it.

## Data-quality notes
- The monthly series before June 2015 contains estimates derived from weekly totals.
- Check provisional/final status and missing-provider notes in each release.
- This is operational statistics, not patient-level clinical data.
- The repository's `healthcare_visits.csv` is a synthetic demonstration file only.
