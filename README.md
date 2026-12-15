# Healthcare Data Analysis

**Tool:** Power BI

## Overview
Analyze patient visits, department workload, admission patterns, length of stay and billing trends with synthetic data.

## Dataset
`healthcare_visits.csv` contains 24 synthetic sample records and fields: Visit_ID, Visit_Date, Patient_Age, Gender, Department, Visit_Type, Length_Of_Stay_Days, Bill_Amount, Outcome.

No real personal, financial-account or patient information is used.

## Workflow
1. Import the CSV and validate data types.
2. Check duplicates, missing values and outliers.
3. Create measures and grouped summaries.
4. Build charts and document actionable insights.

Open [index.html](index.html) for the responsive HTML/CSS project preview.

Author: Lakshay Kumar · https://github.com/lakshaykumar20054-debug


## Power Query setup
A reusable Power Query M script is included at [PowerQuery/TransformData.pq](PowerQuery/TransformData.pq). In Power BI Desktop, choose **Home → New Source → Blank Query → Advanced Editor**, paste the script, and select **Done**. The query reads the sample CSV from this public GitHub repository and applies basic text cleanup and data types. Refresh requires an internet connection.

## Report file status
This repository contains the sample data, reusable query, and project guidance. The HTML/CSS page is a portfolio preview, not an interactive Power BI report. A native PBIX report still needs to be assembled and saved in Power BI Desktop using the included assets.
