import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_report(excel_file, output_pdf):
    df = pd.read_excel(excel_file)
    summary = df.describe()

    c = canvas.Canvas(output_pdf, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Automated Data Report")

    c.setFont("Helvetica", 10)
    c.drawString(50, height - 80, f"Generated on: {datetime.now()}")

    y = height - 120
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Summary Statistics")

    y -= 20
    c.setFont("Helvetica", 9)

    for col in summary.columns:
        c.drawString(50, y, f"{col}:")
        y -= 15
        for stat in summary.index:
            c.drawString(70, y, f"{stat}: {round(summary[col][stat], 2)}")
            y -= 15
        y -= 10

    c.save()
