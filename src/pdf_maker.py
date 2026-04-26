from fpdf import FPDF
import os
from datetime import datetime

class PDFMaker:
    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def create_report(self, audit_text):
        """Generates a premium PDF report from the audit text."""
        pdf = FPDF()
        pdf.add_page()
        
        # Color Palette
        NAVY = (2, 6, 23)
        BLUE = (59, 130, 246)
        GRAY = (148, 163, 184)
        
        # Header Box
        pdf.set_fill_color(*NAVY)
        pdf.rect(0, 0, 210, 40, 'F')
        
        pdf.set_y(15)
        pdf.set_font("Arial", 'B', 24)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 10, txt="AUDIT INTELLIGENCE REPORT", ln=True, align='C')
        
        pdf.set_font("Arial", 'I', 10)
        pdf.set_text_color(*GRAY)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf.cell(0, 10, txt=f"Compliance Verification: {timestamp}", ln=True, align='C')
        
        pdf.set_y(45)
        pdf.ln(5)
        
        # Body
        pdf.set_text_color(0, 0, 0)
        
        # Process lines
        lines = audit_text.split('\n')
        for line in lines:
            if not line.strip():
                pdf.ln(2)
                continue
            
            # Detect Markdown Headers
            if line.startswith('###') or line.startswith('1.') or line.startswith('2.') or line.startswith('3.'):
                pdf.set_font("Arial", 'B', 14)
                pdf.set_text_color(*BLUE)
                pdf.ln(5)
                pdf.cell(0, 10, txt=line.strip('# ').encode('latin-1', 'replace').decode('latin-1'), ln=True)
                pdf.set_draw_color(*BLUE)
                pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + 50, pdf.get_y())
                pdf.ln(2)
            # Detect Tables
            elif '|' in line:
                pdf.set_font("Courier", size=9) # Monospaced for tables
                pdf.set_text_color(33, 37, 41)
                pdf.cell(0, 6, txt=line.encode('latin-1', 'replace').decode('latin-1'), ln=True)
            else:
                pdf.set_font("Arial", size=11)
                pdf.set_text_color(0, 0, 0)
                pdf.multi_cell(0, 7, txt=line.encode('latin-1', 'replace').decode('latin-1'))
        
        # Footer
        pdf.set_y(-20)
        pdf.set_font("Arial", 'I', 8)
        pdf.set_text_color(*GRAY)
        pdf.set_draw_color(*GRAY)
        pdf.line(10, 275, 200, 275)
        pdf.cell(0, 10, txt=f"AI-Driven Financial Compliance Auditor | Internal Document", align='L')
        pdf.cell(0, 10, txt=f"Page {pdf.page_no()}", align='R')
        
        # Save file with timestamp
        file_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"audit_report_{file_timestamp}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        pdf.output(filepath)
        return filepath
