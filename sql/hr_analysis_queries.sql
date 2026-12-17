-- Run after importing data/hr_employee_data.csv as hr_employee_data.
-- Overall KPIs
SELECT COUNT(*) AS total_employees,
 SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS employees_left,
 ROUND(100.0*SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS attrition_rate_pct,
 ROUND(AVG(Age),1) AS average_age,
 ROUND(AVG(MonthlyIncome),2) AS average_monthly_income,
 ROUND(AVG(YearsAtCompany),1) AS average_tenure
FROM hr_employee_data;

-- Attrition by department
SELECT Department, COUNT(*) AS employees,
 SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS attrition_count,
 ROUND(100.0*SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS attrition_rate_pct
FROM hr_employee_data GROUP BY Department ORDER BY attrition_rate_pct DESC;

-- Attrition by overtime
SELECT OverTime, COUNT(*) AS employees,
 SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS attrition_count
FROM hr_employee_data GROUP BY OverTime;

-- Attrition by job role
SELECT JobRole, COUNT(*) AS employees,
 SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS attrition_count
FROM hr_employee_data GROUP BY JobRole ORDER BY attrition_count DESC;

-- Attrition by job satisfaction
SELECT JobSatisfaction, COUNT(*) AS employees,
 SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS attrition_count
FROM hr_employee_data GROUP BY JobSatisfaction ORDER BY JobSatisfaction;
