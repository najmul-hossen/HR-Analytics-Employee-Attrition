from pathlib import Path
import numpy as np
import pandas as pd

# Reproducible synthetic portfolio dataset; never represents real employees.
rng=np.random.default_rng(42)
n=700
departments=np.array(["Human Resources","Sales","Research & Development"])
dept=rng.choice(departments,n,p=[.12,.28,.60])
roles=[]
for d in dept:
    if d=="Human Resources": roles.append(rng.choice(["Human Resources","Manager"]))
    elif d=="Sales": roles.append(rng.choice(["Sales Executive","Sales Representative","Manager"]))
    else: roles.append(rng.choice(["Research Scientist","Laboratory Technician","Manufacturing Director","Research Director"]))
age=np.clip(rng.normal(39,10,n).round(),18,60).astype(int)
tenure=np.clip(rng.gamma(2.2,4,n).round(),0,21).astype(int)
overtime=rng.choice(["Yes","No"],n,p=[.28,.72])
satisfaction=rng.integers(1,5,n)
travel=rng.choice(["Non-Travel","Travel_Rarely","Travel_Frequently"],n,p=[.12,.68,.20])
base=rng.normal(8500,3000,n).clip(2500,20000).round().astype(int)
# Attrition is generated from illustrative probabilities, not a real-world model.
p=.055 + (overtime=="Yes")*.10 + (satisfaction==1)*.10 + (tenure<2)*.07 + (dept=="Sales")*.035
attrition=np.where(rng.random(n)<np.clip(p,.02,.55),"Yes","No")
df=pd.DataFrame({
"EmployeeID":[f"EMP{i:04d}" for i in range(1,n+1)],
"Age":age,
"Gender":rng.choice(["Male","Female"],n),
"MaritalStatus":rng.choice(["Single","Married","Divorced"],n,p=[.38,.48,.14]),
"Department":dept,
"JobRole":roles,
"EducationField":rng.choice(["Life Sciences","Medical","Marketing","Technical Degree","Human Resources","Other"],n),
"Education":rng.integers(1,6,n),
"MonthlyIncome":base,
"YearsAtCompany":tenure,
"YearsSinceLastPromotion":np.minimum(tenure,rng.integers(0,9,n)),
"TrainingTimesLastYear":rng.integers(0,7,n),
"OverTime":overtime,
"DistanceFromHome":rng.integers(1,30,n),
"BusinessTravel":travel,
"JobSatisfaction":satisfaction,
"EnvironmentSatisfaction":rng.integers(1,5,n),
"WorkLifeBalance":rng.integers(1,5,n),
"PerformanceRating":rng.choice([3,4],n,p=[.82,.18]),
"Attrition":attrition,
"HireYear":2025-tenure-rng.integers(0,4,n)
})
out=Path(__file__).parent/"data"/"hr_employee_data.csv"
out.parent.mkdir(parents=True,exist_ok=True)
df.to_csv(out,index=False)
print(f"Wrote {len(df)} synthetic rows to {out}")
