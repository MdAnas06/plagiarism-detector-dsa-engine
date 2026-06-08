from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_pdf_report(final_score, evidence):

    file = "outputs/report.pdf"
    c = canvas.Canvas(file, pagesize=letter)

    c.drawString(100, 750, "Plagiarism Detection Report")
    c.drawString(100, 730, f"Final Score: {final_score:.2f}%")

    y = 700
    c.drawString(100, y, "Evidence:")
    y -= 20

    for e in evidence[:15]:
        c.drawString(100, y, f"- {e}")
        y -= 15

    c.save()

    return "PDF generated: outputs/report.pdf"