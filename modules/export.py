import os
from datetime import datetime
from fpdf import FPDF


def export_excel(report):

    os.makedirs(
        "reports/monthly_reports",
        exist_ok=True
    )

    filename = (
        f"reports/monthly_reports/"
        f"attendance_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    )

    report.to_excel(
        filename,
        engine="openpyxl"
    )

    return filename


def export_pdf(report):

    os.makedirs(
        "reports/monthly_reports",
        exist_ok=True
    )

    filename = (
        f"reports/monthly_reports/"
        f"attendance_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font(
        "Arial",
        "B",
        16
    )

    pdf.cell(
        200,
        10,
        "Monthly Attendance Report",
        ln=True,
        align="C"
    )

    pdf.ln(10)

    pdf.set_font(
        "Arial",
        size=12
    )

    pdf.cell(
        120,
        10,
        "Student Name",
        border=1
    )

    pdf.cell(
        50,
        10,
        "Present Days",
        border=1
    )

    pdf.ln()

    for index, row in report.iterrows():

        pdf.cell(
            120,
            10,
            str(index),
            border=1
        )

        pdf.cell(
            50,
            10,
            str(row["Present_Days"]),
            border=1
        )

        pdf.ln()

    pdf.output(filename)

    return filename