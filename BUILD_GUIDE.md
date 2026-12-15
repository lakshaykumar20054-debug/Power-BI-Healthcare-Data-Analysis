# Power BI Healthcare Operations — NHS England

## Authoritative source
NHS England A&E Attendances and Emergency Admissions statistics: https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/
Download a monthly workbook/CSV from the official publication page. Record the exact release month, file name, and download date in the report.

## Preparation
1. Import the downloaded official workbook/CSV in Power BI.
2. Read its worksheet names and data dictionary first; do not assume column names or meanings.
3. Preserve the published grain (provider and reporting month). Never add provider-level percentages together.
4. Keep provisional/revised flags if present. Create a proper Date table and month relationship.

## Report pages
Executive overview: attendances, emergency admissions, published four-hour performance.
Monthly trend: activity and performance over time.
Provider comparison: attendances and performance by provider.
Data notes: source release, definitions, missing values and revisions.

**Important:** The repository's existing healthcare_visits.csv is illustrative sample data, not NHS administrative data. Do not present it as real patient or NHS data. The native .pbix and source-file-specific model remain to be built and validated in Power BI Desktop.
