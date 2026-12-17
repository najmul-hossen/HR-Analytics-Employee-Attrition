import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT=Path(__file__).parent
DATA=ROOT/"data"/"hr_employee_data.csv"
if not DATA.exists():
    raise FileNotFoundError("Run python generate_data.py first.")
df=pd.read_csv(DATA)
out=ROOT/"outputs"; out.mkdir(exist_ok=True)

left=(df.Attrition=="Yes").sum()
print("Employees:",len(df))
print("Employees left:",left)
print("Active employees:",len(df)-left)
print("Attrition rate:",f"{left/len(df):.2%}")
print("Average age:",round(df.Age.mean(),1))
print("Average monthly income:",round(df.MonthlyIncome.mean(),2))
print("Average tenure:",round(df.YearsAtCompany.mean(),1))
print("\nAttrition by department:")
print(pd.crosstab(df.Department,df.Attrition,normalize="index").round(3))
print("\nAttrition by overtime:")
print(pd.crosstab(df.OverTime,df.Attrition,normalize="index").round(3))

df.groupby("Department").agg(
    Employees=("EmployeeID","count"),
    Attrition_Count=("Attrition",lambda s:(s=="Yes").sum()),
    Avg_Monthly_Income=("MonthlyIncome","mean"),
    Avg_Tenure=("YearsAtCompany","mean")
).to_csv(out/"department_summary.csv")
for column,title,filename in [
    ("Department","Attrition rate by department","attrition_by_department.png"),
    ("OverTime","Attrition by overtime","overtime_attrition.png"),
    ("JobSatisfaction","Attrition by job satisfaction","satisfaction_attrition.png")
]:
    rates=df.groupby(column).apply(lambda x:(x.Attrition=="Yes").mean(),include_groups=False)
    ax=rates.plot(kind="bar",title=title,ylabel="Attrition rate",xlabel=column)
    plt.tight_layout(); plt.savefig(out/filename,dpi=160); plt.close()
print("Charts and summary saved in outputs/")
