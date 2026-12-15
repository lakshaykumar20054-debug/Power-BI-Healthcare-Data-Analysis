# NHS A&E Operations Analytics (Power BI)

**Tools:** Power BI Desktop, Power Query and DAX.

## Official data
NHS England A&E Attendances and Emergency Admissions statistics:
https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/

Run python prepare_nhs_data.py to locate and download the latest monthly CSV from the official NHS publication page. The script records the source URL and retrieval date in data/SOURCE_METADATA.txt. GitHub Actions runs the download and validates that the CSV is readable before publishing it.

The source contains aggregated provider/system operational statistics, not patient-level clinical records. Monthly series before June 2015 contains estimates apportioned from weekly totals; flag this methodology break.

## Synthetic demo data
healthcare_visits.csv is synthetic practice data only. It is not NHS patient/provider data and must not be used for NHS findings.

## Power BI setup
Import data/nhs_monthly_ae_latest.csv after the workflow succeeds. Inspect its exact headers and release notes before mapping fields. Use PowerQuery/LoadNHSMonthlyAE.pq as a starting point. Do not apply starter DAX measures until the raw columns have been mapped and the meaning of four-hour metrics is confirmed.

## Report pages
1. National overview — attendances, emergency admissions and four-hour performance.
2. Monthly trends — activity and performance over time.
3. Provider comparison — only where the published file supports it.

## Delivery status
Automated official data retrieval, source metadata and Power BI starter materials are included. A native PBIX still needs to be assembled and verified in Power BI Desktop.
