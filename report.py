
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from io import BytesIO
from datetime import datetime


def create_diabetes_report(user_data, risk):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    story = []

    story.append(
        Paragraph("DIABETES RISK PREDICTION REPORT", title_style)
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Report Date: " + datetime.now().strftime("%d-%m-%Y %I:%M %p"),
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph("USER HEALTH DETAILS", styles["Heading2"])
    )

    table_data = [["Health Parameter", "User Value"]]

    for key, value in user_data.items():
        if key != "submit":
            table_data.append([str(key), str(value)])

    details_table = Table(table_data, colWidths=[250, 220])

    details_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7)
    ]))

    story.append(details_table)
    story.append(Spacer(1, 20))

    # BMI calculation
    try:
        height = float(user_data.get("Height_cm", 0))
        weight = float(user_data.get("Weight_kg", 0))

        if height > 0 and weight > 0:
            bmi = weight / ((height / 100) ** 2)
            bmi_text = f"{bmi:.2f}"
        else:
            bmi_text = "Not available"

    except (ValueError, TypeError):
        bmi_text = "Not available"

    story.append(
        Paragraph("BODY MASS INDEX (BMI)", styles["Heading2"])
    )

    story.append(
        Paragraph("BMI Value: " + bmi_text, styles["Normal"])
    )

    story.append(Spacer(1, 20))

    # Prediction
    story.append(
        Paragraph("PREDICTION RESULT", styles["Heading2"])
    )

    story.append(
        Paragraph(
            "Predicted Diabetes Risk: <b>" + str(risk) + "</b>",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # Health suggestions
    story.append(
        Paragraph("GENERAL HEALTH SUGGESTIONS", styles["Heading2"])
    )

    suggestions = [
        "Eat a balanced diet containing vegetables and whole grains.",
        "Maintain regular physical activity.",
        "Maintain a healthy body weight.",
        "Get sufficient sleep.",
        "Manage stress levels.",
        "Consult a healthcare professional for medical advice."
    ]

    for suggestion in suggestions:
        story.append(
            Paragraph("- " + suggestion, styles["Normal"])
        )
        story.append(Spacer(1, 7))

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Note: This is an educational machine-learning prediction "
            "report, not a medical diagnosis.",
            styles["Normal"]
        )
    )

    pdf.build(story)

    buffer.seek(0)

    return buffer
