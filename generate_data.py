"""Generate a reproducible synthetic HR employee dataset (700 rows)."""
import csv
import random
from pathlib import Path

random.seed(42)
OUT = Path(__file__).parent / "data" / "hr_employee_data.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)

departments = {
    "Human Resources": ["Human Resources"],
    "Sales": ["Sales Executive", "Sales Representative", "Sales Manager"],
    "Research & Development": ["Research Scientist", "Laboratory Technician", "Manufacturing Director", "Research Director", "Healthcare Representative"]
}
fields = ["Life Sciences", "Medical", "Marketing", "Technical Degree", "Other", "Human Resources"]
headers = ["EmployeeID","Age","Gender","MaritalStatus","Department","JobRole","EducationField","Education","MonthlyIncome","YearsAtCompany","YearsSinceLastPromotion","TrainingTimesLastYear","OverTime","DistanceFromHome","BusinessTravel","JobSatisfaction","EnvironmentSatisfaction","WorkLifeBalance","PerformanceRating","Attrition","HireYear"]
rows=[]
for i in range(1,701):
    dept=random.choices(list(departments), weights=[0.12,0.32,0.56])[0]
    role=random.choice(departments[dept])
    age=random.randint(19,60)
    tenure=random.randint(0,min(30,age-18))
    overtime=random.choices(["Yes","No"],weights=[0.32,0.68])[0]
    satisfaction=random.choices([1,2,3,4],weights=[0.12,0.20,0.43,0.25])[0]
    # Synthetic probability only; deliberately not intended as a real-world estimate.
    p=0.06 + (0.12 if overtime=="Yes" else 0) + (0.09 if satisfaction==1 else 0) + (0.04 if tenure<2 else 0)
    attrition="Yes" if random.random()<p else "No"
    rows.append([f"EMP{i:04d}",age,random.choice(["Male","Female"]),random.choice(["Single","Married","Divorced"]),dept,role,random.choice(fields),random.randint(1,5),random.randint(1800,18000),tenure,random.randint(0,min(15,tenure)),random.randint(0,6),overtime,random.randint(1,29),random.choice(["Non-Travel","Travel_Rarely","Travel_Frequently"]),satisfaction,random.randint(1,4),random.randint(1,4),random.choice([3,4]),attrition,random.randint(2010,2026)])
with OUT.open("w",newline="",encoding="utf-8") as f:
    writer=csv.writer(f); writer.writerow(headers); writer.writerows(rows)
print(f"Created {len(rows)} synthetic employee records at {OUT}")
