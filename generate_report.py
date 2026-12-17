from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak

ROOT=Path(__file__).parent
DATA=ROOT/"data"/"hr_employee_data.csv"
OUT=ROOT/"report"/"HR-Analytics-Employee-Attrition-Report.pdf"
ASSETS=ROOT/"report_assets"; ASSETS.mkdir(exist_ok=True)
df=pd.read_csv(DATA)
n=len(df); left=int((df.Attrition=="Yes").sum()); rate=left/n
active=n-left
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="Small",parent=styles["BodyText"],fontSize=8,leading=11))
styles["Title"].textColor=colors.HexColor("#17365D")
styles["Heading1"].textColor=colors.HexColor("#17365D")
def chart(series,title,path,ylabel="Rate"):
    ax=series.plot(kind="bar",figsize=(7.2,3.2),rot=15)
    ax.set_title(title); ax.set_ylabel(ylabel); ax.set_xlabel("")
    ax.grid(axis="y",alpha=.2); plt.tight_layout()
    plt.savefig(path,dpi=150); plt.close()
dept=df.groupby("Department").apply(lambda x:(x.Attrition=="Yes").mean(),include_groups=False).sort_values(ascending=False)
ot=df.groupby("OverTime").apply(lambda x:(x.Attrition=="Yes").mean(),include_groups=False)
sat=df.groupby("JobSatisfaction").apply(lambda x:(x.Attrition=="Yes").mean(),include_groups=False)
chart(dept,"Attrition rate by department",ASSETS/"department_attrition.png","Attrition rate")
chart(ot,"Attrition rate by overtime",ASSETS/"overtime_attrition.png","Attrition rate")
chart(sat,"Attrition rate by job satisfaction",ASSETS/"satisfaction_attrition.png","Attrition rate")
doc=SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=16*mm,bottomMargin=16*mm)
story=[]
story += [Spacer(1,24*mm),Paragraph("HR ANALYTICS",styles["Title"]),Paragraph("Employee Attrition & Workforce Insights",styles["Heading1"]),Spacer(1,6*mm)]
story += [Paragraph("Portfolio analysis using Python, SQL and Power BI concepts",styles["BodyText"]),Spacer(1,12*mm)]
kpis=[["Total employees", "Employees left","Active employees","Attrition rate"],[str(n),str(left),str(active),f"{rate:.1%}"]]
t=Table(kpis,colWidths=[42*mm]*4,rowHeights=[11*mm,17*mm])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("BACKGROUND",(0,1),(-1,1),colors.HexColor("#EAF0F7")),("ALIGN",(0,0),(-1,-1),"CENTER"),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),9),("FONTSIZE",(0,1),(-1,1),16),("BOX",(0,0),(-1,-1),.5,colors.white)]))
story += [t,Spacer(1,12*mm),Paragraph("Executive summary",styles["Heading2"]),Paragraph(f"The synthetic sample contains {n} employee records. {left} records are labelled as attrition, producing an overall sample attrition rate of {rate:.1%}. Average age is {df.Age.mean():.1f} years, average monthly income is {df.MonthlyIncome.mean():,.0f} dataset units, and average tenure is {df.YearsAtCompany.mean():.1f} years.",styles["BodyText"]),Spacer(1,5*mm),Paragraph("Important: this is synthetic practice data. The results are illustrative and must not be interpreted as evidence about a real employer or workforce.",styles["Small"]),PageBreak()]
story += [Paragraph("Department insights",styles["Heading1"]),Image(str(ASSETS/"department_attrition.png"),width=165*mm,height=73*mm),Spacer(1,4*mm)]
rows=[["Department","Employees","Left","Attrition"]]
for d,g in df.groupby("Department"):
    rows.append([d,str(len(g)),str((g.Attrition=="Yes").sum()),f"{(g.Attrition=='Yes').mean():.1%}"])
tb=Table(rows,colWidths=[70*mm,28*mm,28*mm,35*mm],repeatRows=1)
tb.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.3,colors.grey),("FONTSIZE",(0,0),(-1,-1),8),("PADDING",(0,0),(-1,-1),6)]))
story += [tb,PageBreak(),Paragraph("Work patterns & satisfaction",styles["Heading1"]),Image(str(ASSETS/"overtime_attrition.png"),width=165*mm,height=73*mm),Spacer(1,5*mm),Image(str(ASSETS/"satisfaction_attrition.png"),width=165*mm,height=73*mm),PageBreak()]
story += [Paragraph("Recommendations & methodology",styles["Heading1"]),Paragraph("<b>Suggested areas for further investigation</b>",styles["Heading2"]),Paragraph("• Review workload, scheduling and overtime patterns with employee feedback.<br/>• Examine department and role-level retention trends over multiple periods.<br/>• Pair satisfaction surveys with qualitative interviews, while protecting employee privacy.<br/>• Avoid treating correlation as causation; validate findings with reliable, representative company data.",styles["BodyText"]),Spacer(1,6*mm),Paragraph("<b>Methodology</b>",styles["Heading2"]),Paragraph("The analysis uses a reproducible, programmatically generated dataset of 700 synthetic records. Python and Pandas calculate workforce metrics and grouped attrition rates. Matplotlib creates the charts. SQL examples and Power BI DAX measures are supplied separately in this repository.",styles["BodyText"]),Spacer(1,6*mm),Paragraph("<b>Limitations</b>",styles["Heading2"]),Paragraph("The dataset is synthetic and may encode arbitrary patterns. No causal inference, employee-level judgement or real-world HR decision should be based on this portfolio exercise.",styles["BodyText"])]
doc.build(story)
print(f"Created report: {OUT}")
