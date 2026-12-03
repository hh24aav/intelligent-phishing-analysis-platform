from reportlab.pdfgen import canvas


def generate_report(
    filename,
    url,
    score,
    risk_level
):

    pdf = canvas.Canvas(filename)

    pdf.drawString(
        100,
        800,
        "Phishing Analysis Report"
    )

    pdf.drawString(
        100,
        760,
        f"URL: {url}"
    )

    pdf.drawString(
        100,
        740,
        f"Score: {score}"
    )

    pdf.drawString(
        100,
        720,
        f"Risk Level: {risk_level}"
    )

    pdf.save()
