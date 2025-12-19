import os
import markdown
from xhtml2pdf import pisa

# Configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(BASE_DIR, 'reports')
FIGURES_DIR = os.path.join(BASE_DIR, 'figures')
INPUT_FILE = os.path.join(REPORT_DIR, 'RAPPORT_NORTHWIND_BI.md')
OUTPUT_FILE = os.path.join(REPORT_DIR, 'Northwind_BI_Report.pdf')

def convert_md_to_pdf(input_path, output_path):
    print(f"Reading {input_path}...")
    with open(input_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Convert Markdown to HTML
    # Extensions: tables for table support, fenc_code for code blocks
    html_content = markdown.markdown(text, extensions=['tables', 'fenced_code'])

    # Fix image paths
    # Replace ../figures/ with absolute path to figures directory
    # Note: xhtml2pdf needs consistent paths. 
    # The markdown currently has "../figures/filename.png"
    # We replace "../figures/" with the absolute path + slash
    abs_figures_path = FIGURES_DIR.replace('\\', '/') + '/'
    html_content = html_content.replace('../figures/', abs_figures_path)

    # Add Basic CSS for PDF styling
    css = """
    <style>
        @page {
            size: A4;
            margin: 2cm;
            @frame footer_frame {
                -pdf-frame-content: footerContent;
                bottom: 1cm;
                margin-left: 2cm;
                margin-right: 2cm;
                height: 1cm;
            }
        }
        body {
            font-family: Helvetica, Arial, sans-serif;
            font-size: 11pt;
            line-height: 1.5;
            color: #333;
        }
        h1 { color: #2c3e50; font-size: 24pt; border-bottom: 2px solid #2c3e50; padding-bottom: 10px; margin-top: 30px; }
        h2 { color: #2c3e50; font-size: 18pt; margin-top: 25px; border-bottom: 1px solid #eee; }
        h3 { color: #34495e; font-size: 14pt; margin-top: 20px; }
        p { text-align: justify; margin-bottom: 10px; }
        ul, ol { margin-bottom: 10px; }
        li { margin-bottom: 5px; }
        code { background-color: #f8f9fa; padding: 2px 4px; font-family: Courier; font-size: 10pt; }
        pre { background-color: #f8f9fa; padding: 10px; border: 1px solid #ddd; overflow-x: auto; }
        table { width: 100%; border-collapse: collapse; margin-bottom: 20px; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #2c3e50; color: white; }
        tr:nth-child(even) { background-color: #f2f2f2; }
        img { max-width: 100%; height: auto; margin: 20px 0; border: 1px solid #ddd; padding: 5px; }
        .footer { text-align: center; color: #7f8c8d; font-size: 9pt; }
    </style>
    """

    # Prepare final HTML with CSS
    full_html = f"""
    <html>
    <head>
        <meta charset="utf-8">
        {css}
    </head>
    <body>
        {html_content}
        <div id="footerContent" class="footer">
            Page <pdf:pagenumber>
        </div>
    </body>
    </html>
    """

    # Generate PDF
    print(f"Generating PDF at {output_path}...")
    with open(output_path, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(
            full_html, 
            dest=pdf_file,
            encoding='utf-8'
        )

    if pisa_status.err:
        print(f"[X] Error generating PDF: {pisa_status.err}")
        return False
    
    print("[OK] PDF generated successfully.")
    return True

if __name__ == "__main__":
    success = convert_md_to_pdf(INPUT_FILE, OUTPUT_FILE)
    if not success:
        exit(1)
