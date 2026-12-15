# Healthcare Data Analysis — Power BI Build Guide

Import `healthcare_visits.csv` and name the table `Data`. Load `PowerQuery/TransformData.pq` for type conversion and text cleanup. Create the measures in `measures.dax`.

## Suggested report pages
1. **Visit Overview:** Visits, Total Billing, Average Bill and Average Length of Stay.
2. **Department Workload:** Visit counts by Department and Visit_Type.
3. **Visit Patterns:** Monthly visit trend, length-of-stay distribution and outcome mix.

## Visuals and slicers
Use KPI cards, a department bar chart, monthly trend line, visit-type breakdown and slicers for Visit_Date, Department and Visit_Type.

## Validation and responsible use
Confirm Visit_Date is a date, Patient_Age and Length_Of_Stay_Days are whole numbers, and Bill_Amount is currency. The sample records are synthetic and are only for analytics practice; do not infer clinical quality or make patient-care decisions from this demonstration dataset.

The HTML/CSS page is a portfolio preview. The native PBIX must be created and saved in Power BI Desktop.
