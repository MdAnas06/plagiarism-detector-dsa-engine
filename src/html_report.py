from datetime import datetime

def generate_html_report(original, submitted, evidence, final_score):

    highlighted = submitted

    # highlight evidence words in red
    for phrase in evidence[:15]:
        highlighted = highlighted.replace(
            phrase,
            f"<mark style='background-color: yellow;'>{phrase}</mark>"
        )

    html = f"""
    <html>
    <head>
        <title>Plagiarism Report</title>
    </head>

    <body style="font-family: Arial; padding: 20px;">

        <h1>Plagiarism Detection Report</h1>

        <h3>Final Score: {final_score:.2f}%</h3>

        <h3>Date: {datetime.now()}</h3>

        <hr>

        <h2>Original Text</h2>
        <p>{original}</p>

        <h2>Submitted Text (Highlighted)</h2>
        <p>{highlighted}</p>

    </body>
    </html>
    """

    with open("outputs/report.html", "w", encoding="utf-8") as f:
        f.write(html)

    return "HTML report generated: outputs/report.html"

