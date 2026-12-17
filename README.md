# HR Analytics — Employee Attrition & Workforce Insights

A portfolio project exploring employee attrition, workforce composition, compensation, satisfaction, overtime and tenure with Python, SQL and Power BI.

> **Data note:** The project uses 700 synthetic employee records created for learning and portfolio demonstration. They do not represent a real company or real people.

## Project contents
- `data/hr_employee_data.csv` — generated employee dataset
- `generate_data.py` — reproducibly creates the dataset
- `analyze.py` — calculates KPIs and exports charts/tables
- `sql/hr_analysis_queries.sql` — SQL analysis queries
- `powerbi/DAX_measures.txt` — DAX measures
- `powerbi/POWER_BI_BUILD_GUIDE.md` — dashboard build instructions
- `report/HR-Analytics-Employee-Attrition-Report.pdf` — project report (see PDF attachment in the conversation if this file is not present)

## Run locally
```bash
pip install -r requirements.txt
python generate_data.py
python analyze.py
```
Outputs are saved in `outputs/`.

## Power BI
Import `data/hr_employee_data.csv`, rename the table to `HR Data`, create the measures in `powerbi/DAX_measures.txt`, then follow the dashboard guide. Save the report as `HR_Analytics_Dashboard.pbix`.

## Main business questions
1. What is the overall employee attrition rate?
2. Which departments and job roles have higher attrition?
3. Is overtime associated with attrition?
4. How do satisfaction and work-life balance relate to attrition?
5. How do income and tenure vary across the workforce?
