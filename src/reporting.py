from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
import io

class ReportGenerator:
    """
    Generates a PDF report for the deepfake analysis.
    """
    
    @staticmethod
    def generate_pdf(filename, metadata, findings, score, verdict):
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []

        # Title
        elements.append(Paragraph("Deepfake Detection Analysis Report", styles['Title']))
        elements.append(Spacer(1, 12))

        # Summary
        elements.append(Paragraph(f"<b>File:</b> {filename}", styles['Normal']))
        elements.append(Paragraph(f"<b>Overall Score:</b> {score}/100", styles['Normal']))
        
        # Color-coded verdict
        verdict_color = "red" if score > 60 else "orange" if score > 30 else "green"
        elements.append(Paragraph(f"<b>Verdict:</b> <font color='{verdict_color}'>{verdict}</font>", styles['Normal']))
        elements.append(Spacer(1, 24))

        # Inconsistencies Table
        elements.append(Paragraph("<b>Flagged Inconsistencies</b>", styles['Heading2']))
        if findings:
            data = [["Rule", "Severity", "Description"]]
            for f in findings:
                data.append([f['rule'], f['severity'], Paragraph(f['description'], styles['Normal'])])
            
            t = Table(data, colWidths=[120, 70, 300])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ]))
            elements.append(t)
        else:
            elements.append(Paragraph("No significant inconsistencies detected.", styles['Normal']))
        
        elements.append(Spacer(1, 24))

        # Metadata Breakdown
        elements.append(Paragraph("<b>Metadata Overview</b>", styles['Heading2']))
        meta_data = [["Field", "Value"]]
        
        # Adding basic info
        for k, v in metadata['basic_info'].items():
            meta_data.append([k, str(v)])
            
        if metadata.get('software'):
            meta_data.append(['Detected Software', str(metadata['software'])])
            
        t_meta = Table(meta_data, colWidths=[150, 340])
        t_meta.setStyle(TableStyle([
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        elements.append(t_meta)

        doc.build(elements)
        buffer.seek(0)
        return buffer
