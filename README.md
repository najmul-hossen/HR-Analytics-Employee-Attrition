# HR Analytics — Employee Attrition & Workforce Insights

A portfolio project exploring workforce composition, compensation, satisfaction, overtime, tenure and employee attrition using Python, SQL and Power BI.

> **Dataset disclosure:** 700 synthetic employee records generated for learning and portfolio demonstration. This is not real company or employee data.

## Project deliverables
- `data/hr_employee_data.csv` — generated employee dataset
- `generate_data.py` — reproducible dataset generator
- `analyze.py` — Python KPIs, grouped analysis and chart exports
- `sql/hr_analysis_queries.sql` — SQL analysis queries
- `powerbi/DAX_measures.txt` — DAX measures
- `powerbi/POWER_BI_BUILD_GUIDE.md` — dashboard setup instructions
- `generate_report.py` — creates the PDF report and chart assets
- `report/HR-Analytics-Employee-Attrition-Report.pdf` — generated report
- `outputs/` and `report_assets/` — generated charts and summary

## Run locally
```bash
pip install -r requirements.txt
pip install reportlab
python generate_data.py
python analyze.py
python generate_report.py
```

## Power BI
Import `data/hr_employee_data.csv`, rename the table to `HR Data`, add the measures from `powerbi/DAX_measures.txt`, and follow the build guide. Save the native dashboard as `HR_Analytics_Dashboard.pbix`.

## Automated build
GitHub Actions generates and commits the CSV dataset, analysis outputs and PDF report when project source files change. You can also run it manually from the repository's Actions tab.

## Limitations
The dataset is synthetic. Results are illustrative, not causal evidence or real HR findings. A native `.pbix` file must be saved from Power BI Desktop; the repository includes its data, DAX measures and build guide.
