# Power BI Dashboard Build Guide

1. Open Power BI Desktop → Get Data → Text/CSV.
2. Import `data/hr_employee_data.csv` and rename the table `HR Data`.
3. Confirm EmployeeID and category columns are Text; numeric columns are Whole Number.
4. Create measures from `DAX_measures.txt`.
5. Add KPI cards: Total Employees, Employees Left, Attrition Rate, Average Monthly Income.
6. Add charts: Attrition by Department, Attrition by JobRole, Attrition by Overtime, Attrition by Gender, Attrition by JobSatisfaction.
7. Add slicers for Department, Gender, JobRole, BusinessTravel.
8. Format Attrition Rate as Percentage.
9. Title the report `HR Analytics — Workforce & Attrition Overview`.
10. Save as `HR_Analytics_Dashboard.pbix`.

The PBIX file is not included; create it in Power BI Desktop using these steps.
