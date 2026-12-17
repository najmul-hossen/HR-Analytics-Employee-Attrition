# Power BI Dashboard Build Guide

1. Open Power BI Desktop and choose Get Data → Text/CSV.
2. Import `data/hr_employee_data.csv`; rename the table `HR Data`.
3. Set EmployeeID and category columns to Text; numeric columns to Whole Number.
4. Create the measures in `DAX_measures.txt`.
5. Add KPI cards: Total Employees, Employees Left, Attrition Rate, Average Monthly Income.
6. Add charts for attrition by Department, JobRole, OverTime, Gender and JobSatisfaction.
7. Add slicers for Department, Gender, JobRole and BusinessTravel.
8. Format Attrition Rate as Percentage.
9. Title the report HR Analytics — Workforce & Attrition Overview.
10. Save as `HR_Analytics_Dashboard.pbix`.

A PBIX file is a native Power BI Desktop artifact and is not created by the Python scripts. This guide and DAX measures provide the build steps.
