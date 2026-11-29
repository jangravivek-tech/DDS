# convert_report_to_pdf.py
# Generates a formal, beautifully formatted PDF report for J.C. Bose UST, YMCA

import os
import subprocess
from markdown_it import MarkdownIt

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
MD_PATH = os.path.join(BASE_DIR, "Project_Report.md")
HTML_PATH = os.path.join(BASE_DIR, "report_styled.html")
PDF_PATH = os.path.join(BASE_DIR, "Driver_Drowsiness_Detection_Project_Report.pdf")

# 1. Read Markdown content
with open(MD_PATH, "r", encoding="utf-8") as f:
    md_content = f.read()

# Replace \newpage with standard page break div
md_content = md_content.replace("\\newpage", '<div class="page-break"></div>')

# 2. Render Markdown to HTML
md = MarkdownIt("commonmark", {"html": True, "typographer": True}).enable("table")
body_html = md.render(md_content)

# 3. Academic Report CSS Styling
full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>AI-Based Driver Drowsiness Detection System - Capstone Project Report</title>
<style>
    @page {{
        size: A4;
        margin: 25mm 20mm 25mm 20mm;
        @bottom-right {{
            content: counter(page);
        }}
    }}
    
    body {{
        font-family: 'Times New Roman', Times, serif;
        font-size: 12pt;
        line-height: 1.6;
        color: #111;
        text-align: justify;
    }}

    .page-break {{
        page-break-before: always;
        break-before: page;
    }}

    h1, h2, h3, h4 {{
        font-family: Arial, Helvetica, sans-serif;
        color: #0d233a;
        margin-top: 1.2em;
        margin-bottom: 0.5em;
    }}

    h1 {{
        font-size: 20pt;
        text-align: center;
        border-bottom: 2px solid #0d233a;
        padding-bottom: 6px;
        margin-top: 0;
    }}

    h2 {{
        font-size: 15pt;
        border-bottom: 1px solid #ccc;
        padding-bottom: 4px;
    }}

    h3 {{
        font-size: 13pt;
    }}

    h4 {{
        font-size: 11pt;
        font-style: italic;
    }}

    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 18px 0;
        font-size: 10.5pt;
    }}

    th, td {{
        border: 1px solid #444;
        padding: 7px 10px;
        text-align: left;
    }}

    th {{
        background-color: #f0f4f8;
        font-weight: bold;
        color: #102a43;
    }}

    tr:nth-child(even) {{
        background-color: #fafbfc;
    }}

    pre, code {{
        font-family: Consolas, 'Courier New', Courier, monospace;
        background-color: #f4f5f7;
    }}

    pre {{
        padding: 10px;
        border: 1px solid #ddd;
        border-radius: 4px;
        font-size: 9pt;
        overflow-x: auto;
        line-height: 1.3;
    }}

    blockquote {{
        border-left: 4px solid #1e88e5;
        padding-left: 12px;
        color: #444;
        margin: 15px 0;
        font-style: italic;
    }}

    hr {{
        border: 0;
        height: 1px;
        background: #ccc;
        margin: 20px 0;
    }}

    img {{
        display: block;
        max-width: 96%;
        height: auto;
        margin: 14px auto;
    }}

    .title-page {{
        text-align: center;
        margin-top: 30px;
    }}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(full_html)

print(f"[+] Rendered styled HTML report to: {HTML_PATH}")

# 4. Use Google Chrome / Edge headless to compile pixel-perfect PDF
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

browser_path = chrome_path if os.path.exists(chrome_path) else edge_path

cmd = [
    browser_path,
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={PDF_PATH}",
    HTML_PATH
]

print(f"[+] Executing headless print using: {browser_path}")
res = subprocess.run(cmd, capture_output=True, text=True)

if os.path.exists(PDF_PATH) and os.path.getsize(PDF_PATH) > 0:
    size_kb = os.path.getsize(PDF_PATH) / 1024
    print(f"[SUCCESS] PDF generated successfully!")
    print(f"Path: {PDF_PATH}")
    print(f"File Size: {size_kb:.2f} KB")
else:
    print(f"[-] Error: PDF was not generated. Return code: {res.returncode}")
    print(res.stderr)
