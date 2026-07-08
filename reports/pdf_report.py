from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(attack, severity, confidence, explanation, recommendations):

    filename = "reports/security_report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>SOCSense Security Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Attack Type:</b> {attack}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Severity:</b> {severity}", styles["BodyText"]))

    story.append(Paragraph(f"<b>AI Confidence:</b> {confidence:.2f}%", styles["BodyText"]))

    story.append(Paragraph("<b>Explanation:</b>", styles["Heading2"]))
    story.append(Paragraph(explanation, styles["BodyText"]))

    story.append(Paragraph("<b>Recommendations:</b>", styles["Heading2"]))

    for item in recommendations:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    doc.build(story)

    return filename