from pathlib import Path
from xml.sax.saxutils import escape
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"reports"; CHARTS=ROOT/"visualizations"; OUT.mkdir(exist_ok=True)
df=pd.read_csv(ROOT/"cleaned_car_sales.csv",parse_dates=["Sale_Date"])
units=int(df.Units_Sold.sum()); revenue=float(df.Revenue_INR.sum())
avg_price=float(df.Selling_Price_INR.mean()); avg_mileage=float(df.Mileage_KMPL.mean())
brand_units=df.groupby("Brand").Units_Sold.sum(); fuel_units=df.groupby("Fuel_Type").Units_Sold.sum()
region_units=df.groupby("Region").Units_Sold.sum(); model_units=df.groupby(["Brand","Model"]).Units_Sold.sum()
top_brand=brand_units.idxmax(); top_fuel=fuel_units.idxmax(); top_region=region_units.idxmax()
top_model=model_units.idxmax(); threshold=float(df.Selling_Price_INR.quantile(.75))
premium=int((df.Selling_Price_INR>=threshold).sum())
start,end=df.Sale_Date.min().date(),df.Sale_Date.max().date()
df.describe(include="all").transpose().to_csv(OUT/"Statistical_Summary.csv")
insights=[
f"- Sales volume: {units:,} cars across {len(df):,} cleaned records.",
f"- Recorded revenue: INR {revenue:,.0f}; average listed price: INR {avg_price:,.0f}.",
f"- Leading brand by units: {top_brand} ({int(brand_units.max()):,} units).",
f"- Most popular fuel type: {top_fuel} ({int(fuel_units.max()):,} units).",
f"- Leading region by units: {top_region} ({int(region_units.max()):,} units).",
f"- Top model by units: {top_model[0]} {top_model[1]} ({int(model_units.max()):,} units).",
f"- Average mileage: {avg_mileage:,.1f} km/l.",
f"- Premium threshold: INR {threshold:,.0f} (75th percentile); {premium:,} records are at or above it."
]
(OUT/"Business_Insights_Report.md").write_text("# Business Insights Report\n\n"+"\n".join(insights)+f"\n\nAnalysis period: {start} to {end}. Values are calculated from the cleaned dataset.\n",encoding="utf-8")
executive=(f"The cleaned dataset contains {len(df):,} vehicle sale records and {units:,} cars sold, generating INR {revenue:,.0f} in recorded revenue. Average selling price is INR {avg_price:,.0f}; average mileage is {avg_mileage:,.1f} km/l. {top_brand} leads by units, {top_fuel} is the most common fuel type, and {top_region} leads by region. Premium vehicles are defined as those at or above the 75th percentile price (INR {threshold:,.0f}).")
(OUT/"Executive_Summary.md").write_text("# Executive Summary\n\n"+executive+"\n\nInterpret these results in light of the source data coverage and imputation described in README.md.\n",encoding="utf-8")
styles=getSampleStyleSheet(); styles.add(ParagraphStyle(name="ReportTitle",parent=styles["Title"],alignment=TA_CENTER,textColor=colors.HexColor("#12345A")))
story=[Paragraph("Project 12: Car Sales Analysis",styles["ReportTitle"]),Paragraph(f"Automated report | {start} to {end}",styles["Normal"]),Spacer(1,12),Paragraph("Executive Summary",styles["Heading1"]),Paragraph(escape(executive),styles["BodyText"]),Spacer(1,12)]
rows=[["KPI","Value"],["Total cars sold",f"{units:,}"],["Total revenue",f"INR {revenue:,.0f}"],["Average selling price",f"INR {avg_price:,.0f}"],["Best-selling brand",str(top_brand)],["Most popular fuel type",str(top_fuel)],["Average mileage",f"{avg_mileage:,.1f} km/l"]]
t=Table(rows,colWidths=[2.5*inch,3.7*inch]); t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#12345A")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.HexColor("#B7C7D9")),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#EEF3F8")]),("PADDING",(0,0),(-1,-1),7)]))
story.extend([t,Spacer(1,12),Paragraph("Business Insights",styles["Heading1"])])
for x in insights: story.extend([Paragraph(escape(x[2:]),styles["BodyText"]),Spacer(1,4)])
story.extend([PageBreak(),Paragraph("Charts",styles["Heading1"])])
charts=[("Brand-wise Sales","brand_sales.png"),("Fuel Type Distribution","fuel_distribution.png"),("Price Distribution","price_distribution.png"),("Mileage Distribution","mileage_histogram.png"),("Transmission Counts","transmission_count.png"),("Regional Sales","regional_sales.png"),("Price vs Mileage","price_vs_mileage.png"),("Selling Price Box Plot","price_boxplot.png"),("Correlation Heatmap","correlation_heatmap.png"),("Pair Plot","pair_plot.png")]
for i,(title,file) in enumerate(charts):
 path=CHARTS/file
 if path.exists(): story.extend([Paragraph(title,styles["Heading2"]),Image(str(path),width=6.3*inch,height=3.7*inch,kind="proportional"),Spacer(1,8)])
 if i in (1,3,5,7): story.append(PageBreak())
story.extend([PageBreak(),Paragraph("Statistical Summary",styles["Heading1"])])
summary=df[["Units_Sold","Selling_Price_INR","Mileage_KMPL","Odometer_KM","Year","Revenue_INR"]].describe().round(2)
data=[["Statistic"]+list(summary.columns)]+[[str(i)]+[f"{v:,.2f}" for v in row] for i,row in summary.iterrows()]
st=Table(data,repeatRows=1,colWidths=[1.1*inch]+[.85*inch]*6); st.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#12345A")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.3,colors.grey),("FONTSIZE",(0,0),(-1,-1),7),("PADDING",(0,0),(-1,-1),4)])); story.append(st)
pdf=OUT/"Car_Sales_Analysis_Report.pdf"
SimpleDocTemplate(str(pdf),pagesize=letter,rightMargin=.65*inch,leftMargin=.65*inch,topMargin=.6*inch,bottomMargin=.6*inch).build(story)
print("Generated",pdf)

