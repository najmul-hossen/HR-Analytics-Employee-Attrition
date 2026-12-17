import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "hr_employee_data.csv"
if not DATA.exists():
    raise FileNotFoundError("Dataset not found. Run: python generate_data.py")

df = pd.read_csv(DATA)
out = ROOT / "outputs"
out.mkdir(exist_ok=True)

print("Rows, columns:", df.shape)
print("Missing values:\n", df.isna().sum())
print("\nEmployees:", len(df))
print("Employees left:", (df.Attrition == "Yes").sum())
print("Attrition rate:", f"{(df.Attrition == 'Yes').mean():.1%}")
print("Average age:", round(df.Age.mean(), 1))
print("Average monthly income:", round(df.MonthlyIncome.mean(), 2))
print("Average tenure:", round(df.YearsAtCompany.mean(), 1))

print("\nAttrition by department:")
print(pd.crosstab(df.Department, df.Attrition, normalize="index").round(3))
print("\nAttrition by overtime:")
print(pd.crosstab(df.OverTime, df.Attrition, normalize="index").round(3))

df.groupby("Department").agg(
    Employees=("EmployeeID", "count"),
    Attrition_Count=("Attrition", lambda s: (s == "Yes").sum()),
    Avg_Monthly_Income=("MonthlyIncome", "mean"),
    Avg_Tenure=("YearsAtCompany", "mean")
).to_csv(out / "department_summary.csv")

pd.crosstab(df.Department, df.Attrition, normalize="index")["Yes"].plot(kind="bar", title="Attrition Rate by Department")
plt.tight_layout()
plt.savefig(out / "attrition_by_department.png", dpi=150)
plt.close()

pd.crosstab(df.OverTime, df.Attrition, normalize="index").plot(kind="bar", title="Attrition by Overtime")
plt.tight_layout()
plt.savefig(out / "overtime_attrition.png", dpi=150)
plt.close()
print("Analysis outputs saved in:", out)
