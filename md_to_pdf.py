import markdown
import subprocess
import os

# Input and output paths
md_path = r"c:\Users\PC\Desktop\2SkyMobile_Development_Response.md"
html_path = r"c:\Users\PC\Desktop\2SkyMobile_Development_Response.html"
pdf_path = r"c:\Users\PC\Desktop\2SkyMobile_Development_Response.pdf"

# Read markdown file
with open(md_path, "r", encoding="utf-8") as f:
    md_content = f.read()

# Convert markdown to HTML
html_body = markdown.markdown(md_content, extensions=["tables", "fenced_code", "toc", "nl2br"])

# Wrap with styled HTML template
html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>2Sky Mobile eSIM Store — Technical Development Response</title>
    <style>
        @page {{
            size: A4;
            margin: 2cm;
        }}
        body {{
            font-family: "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            font-size: 11pt;
            line-height: 1.6;
            color: #333;
            max-width: 100%;
            margin: 0;
            padding: 0;
        }}
        h1 {{
            font-size: 20pt;
            color: #1a1a1a;
            border-bottom: 2px solid #2c5282;
            padding-bottom: 8px;
            margin-top: 24pt;
        }}
        h2 {{
            font-size: 16pt;
            color: #2c5282;
            margin-top: 20pt;
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 4px;
        }}
        h3 {{
            font-size: 13pt;
            color: #4a5568;
            margin-top: 16pt;
        }}
        h4 {{
            font-size: 11pt;
            color: #4a5568;
            margin-top: 12pt;
        }}
        p {{
            margin: 8pt 0;
        }}
        ul, ol {{
            margin: 8pt 0;
            padding-left: 24pt;
        }}
        li {{
            margin: 4pt 0;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 12pt 0;
            font-size: 10pt;
        }}
        th, td {{
            border: 1px solid #cbd5e0;
            padding: 6pt 8pt;
            text-align: left;
        }}
        th {{
            background-color: #edf2f7;
            font-weight: 600;
            color: #2d3748;
        }}
        tr:nth-child(even) {{
            background-color: #f7fafc;
        }}
        code {{
            background-color: #edf2f7;
            padding: 2pt 4pt;
            border-radius: 3pt;
            font-family: Consolas, Monaco, "Courier New", monospace;
            font-size: 10pt;
        }}
        pre {{
            background-color: #2d3748;
            color: #e2e8f0;
            padding: 10pt;
            border-radius: 4pt;
            overflow-x: auto;
            font-size: 9pt;
        }}
        blockquote {{
            border-left: 4px solid #2c5282;
            margin: 12pt 0;
            padding: 8pt 16pt;
            background-color: #f7fafc;
            color: #4a5568;
        }}
        hr {{
            border: none;
            border-top: 1px solid #e2e8f0;
            margin: 16pt 0;
        }}
        em {{
            color: #718096;
            font-style: italic;
        }}
        strong {{
            font-weight: 600;
            color: #2d3748;
        }}
    </style>
</head>
<body>
{html_body}
</body>
</html>
"""

# Write HTML file
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_template)

print(f"HTML generated: {html_path}")

# Convert HTML to PDF using Chrome headless
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
cmd = [
    chrome_path,
    "--headless",
    "--disable-gpu",
    "--no-sandbox",
    "--print-to-pdf=" + pdf_path,
    "--run-all-compositor-stages-before-draw",
    "--virtual-time-budget=10000",
    html_path
]

result = subprocess.run(cmd, capture_output=True, text=True)

if os.path.exists(pdf_path):
    print(f"PDF generated successfully: {pdf_path}")
    # Clean up intermediate HTML file
    os.remove(html_path)
    print("Cleaned up intermediate HTML file.")
else:
    print("PDF generation failed.")
    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)

