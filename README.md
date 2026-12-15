# NHS A&E Operations Analytics (Power BI)

**Tools:** Power BI Desktop, Power Query and DAX.

## Genuine dataset
Use the official NHS England **A&E Attendances and Emergency Admissions** monthly time series:
https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/

The official series reports attendances, emergency admissions and four-hour performance at provider/system level. Download the latest monthly time-series CSV/XLS from the NHS England page and save the source file under `data/`. Check the release notes and data dictionary because layouts/column names can change. Monthly data before June 2015 includes estimated values derived from weekly totals; flag this methodology break when comparing long time periods.

## Important data integrity note
The tracked `healthcare_visits.csv` is a **synthetic demonstration file**, not NHS patient or provider data. It is retained only as a practice template and must not be used for NHS findings. Do not describe it as genuine patient data.

## Analysis plan
- Monthly A&E attendances and emergency admissions
- Four-hour performance and breaches (use the exact official field definitions)
- Provider-level comparison where the downloaded file supports it
- Trend and data-quality checks

See `DATA_SOURCE.md`, `MEASURES_AND_VISUALS.md` and `project_artifacts/Healthcare_Operations_Measures.dax`.

## Report status
The official source is identified, and a Power BI report plan/DAX starter is included. A finished `.pbix` and verified screenshots are **not included yet**. The actual NHS workbook must be downloaded and its column names mapped before measures can be validated.
