#!/usr/bin/env python3
"""
MERIDIAN Mathematics 2027 — PDF Generator
Creates professional PDF pages with exercises and diagrams
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, black, white
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
import os

class MERIDIAN_PDF_Generator:
    def __init__(self, output_path, book_title, year):
        self.output_path = output_path
        self.book_title = book_title
        self.year = year
        self.width, self.height = A4
        self.margin = 2*cm
        
        # Colors matching original design
        self.primary_color = HexColor('#0d3b3e')  # Dark teal
        self.accent_color = HexColor('#c9a961')   # Gold
        self.text_color = HexColor('#1a1a1a')
        
        self.setup_styles()
        
    def setup_styles(self):
        """Create paragraph styles matching book design"""
        self.styles = getSampleStyleSheet()
        
        self.styles.add(ParagraphStyle(
            name='ChapterTitle',
            fontName='Helvetica-Bold',
            fontSize=24,
            textColor=self.primary_color,
            spaceAfter=12,
            alignment=TA_LEFT
        ))
        
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            fontName='Helvetica-Bold',
            fontSize=14,
            textColor=self.accent_color,
            spaceAfter=8,
            spaceBefore=12
        ))
        
        self.styles.add(ParagraphStyle(
            name='CriterionHeader',
            fontName='Helvetica-Bold',
            fontSize=12,
            textColor=self.primary_color,
            spaceAfter=6,
            spaceBefore=10,
            borderWidth=1,
            borderColor=self.accent_color,
            borderPadding=5
        ))
        
        self.styles.add(ParagraphStyle(
            name='Exercise',
            fontName='Helvetica',
            fontSize=10,
            textColor=self.text_color,
            spaceAfter=8,
            leading=14,
            alignment=TA_JUSTIFY
        ))
        
        self.styles.add(ParagraphStyle(
            name='Answer',
            fontName='Helvetica-Oblique',
            fontSize=9,
            textColor=HexColor('#666666'),
            spaceAfter=6,
            leftIndent=20
        ))
        
    def create_cover_page(self, c, volume_number):
        """Create cover page matching original design"""
        # Background
        c.setFillColor(self.primary_color)
        c.rect(0, 0, self.width, self.height, fill=1, stroke=0)
        
        # Top text
        c.setFillColor(white)
        c.setFont('Helvetica', 10)
        c.drawString(2*cm, self.height - 3*cm, 'MIDDLE YEARS PROGRAMME')
        c.drawString(2*cm, self.height - 3.5*cm, f'YEAR {volume_number} · MATHEMATICS')
        
        c.setFont('Helvetica', 10)
        c.drawRightString(self.width - 2*cm, self.height - 3*cm, '2027 EDITION')
        
        # Title
        c.setFont('Helvetica-Bold', 48)
        c.drawString(2*cm, self.height/2 + 2*cm, 'MERIDIAN')
        
        c.setFont('Helvetica', 36)
        c.drawString(2*cm, self.height/2 + 0.5*cm, 'Mathematics')
        
        # Volume number
        c.setFont('Helvetica-Bold', 72)
        c.setFillColor(self.accent_color)
        c.drawString(2*cm, self.height/2 - 2*cm, str(volume_number))
        
        # Subtitle
        c.setFillColor(white)
        c.setFont('Helvetica', 14)
        c.drawString(6*cm, self.height/2 - 1.5*cm, 'Student Coursebook')
        
        # Decorative line
        c.setStrokeColor(self.accent_color)
        c.setLineWidth(2)
        c.line(2*cm, self.height/2 - 2.5*cm, 8*cm, self.height/2 - 2.5*cm)
        
        # Author
        c.setFont('Helvetica-Bold', 12)
        c.drawString(2*cm, 3*cm, 'SADIKOU Moukoddim')
        c.setFont('Helvetica', 9)
        c.drawString(2*cm, 2.5*cm, 'HEAD OF MATHEMATICS DEPARTMENT')
        
        # Gold geometric decoration (bottom right)
        c.setStrokeColor(self.accent_color)
        c.setLineWidth(1)
        for i in range(5):
            radius = (5 + i) * cm
            c.circle(self.width - 3*cm, 3*cm, radius, stroke=1, fill=0)
        
        c.showPage()
        
    def create_acknowledgements_page(self, c):
        """Create acknowledgements page"""
        c.setFillColor(white)
        c.rect(0, 0, self.width, self.height, fill=1, stroke=0)
        
        # Header
        c.setFillColor(self.primary_color)
        c.setFont('Helvetica-Bold', 24)
        c.drawString(2*cm, self.height - 3*cm, 'Acknowledgements')
        
        # Decorative line
        c.setStrokeColor(self.accent_color)
        c.setLineWidth(2)
        c.line(2*cm, self.height - 3.5*cm, 8*cm, self.height - 3.5*cm)
        
        # Content
        c.setFillColor(self.text_color)
        c.setFont('Helvetica', 11)
        y = self.height - 5*cm
        
        text_lines = [
            "The development of this coursebook series has been made possible by the",
            "unwavering support and encouragement of many people.",
            "",
            "To my wife — your patience, understanding, and constant encouragement",
            "have been the foundation upon which this work was built. Your belief in",
            "this project, even during the most demanding phases, gave me the strength",
            "to persist and complete what had been envisioned.",
            "",
            "To my four children — your curiosity about mathematics, your questions,",
            "and your enthusiasm for learning have been a continuous source of",
            "inspiration. You remind me daily why education matters and why creating",
            "resources that serve students is meaningful work.",
            "",
            "To Oak International School — thank you for fostering an educational",
            "environment that values inquiry, conceptual understanding, and excellence",
            "in mathematics teaching. The professional support and collaborative",
            "spirit of the school community have been instrumental in shaping this",
            "coursebook series.",
            "",
            "This 2027 Edition represents the collective effort of all who believe",
            "that mathematics education should be rigorous, accessible, and inspiring.",
            "",
            "— SADIKOU Moukoddim"
        ]
        
        for line in text_lines:
            if line:
                c.drawString(2*cm, y, line)
            y -= 0.6*cm
        
        c.showPage()
        
    def create_exercise_page(self, chapter_num, criterion, exercises, page_num):
        """Create a page of exercises for a specific criterion"""
        c = canvas.Canvas(self.output_path.replace('.pdf', f'_ch{chapter_num}.pdf'))
        c.setPageSize(A4)
        
        # Header
        c.setFillColor(self.primary_color)
        c.rect(0, self.height - 1.5*cm, self.width, 1.5*cm, fill=1, stroke=0)
        
        c.setFillColor(white)
        c.setFont('Helvetica-Bold', 10)
        c.drawString(2*cm, self.height - 1.1*cm, f'MERIDIAN Mathematics · MYP 1')
        c.drawRightString(self.width - 2*cm, self.height - 1.1*cm, f'Chapter {chapter_num}')
        
        # Criterion header
        criterion_names = {
            'A': 'Criterion A — Knowing and Understanding',
            'B': 'Criterion B — Investigating Patterns',
            'C': 'Criterion C — Communicating',
            'D': 'Criterion D — Applying Mathematics in Real-Life Contexts'
        }
        
        y = self.height - 3*cm
        c.setFillColor(self.accent_color)
        c.setFont('Helvetica-Bold', 14)
        c.drawString(2*cm, y, criterion_names[criterion])
        y -= 1*cm
        
        # Exercises
        c.setFillColor(self.text_color)
        for ex in exercises:
            if y < 3*cm:  # Need new page
                c.showPage()
                y = self.height - 3*cm
            
            # Exercise number and type
            c.setFont('Helvetica-Bold', 10)
            c.drawString(2*cm, y, f"{ex['num']}.")
            
            # Question
            c.setFont('Helvetica', 10)
            q_text = ex['q']
            # Simple text wrapping
            max_width = self.width - 4*cm
            words = q_text.split()
            line = ""
            for word in words:
                test_line = line + word + " "
                if c.stringWidth(test_line, 'Helvetica', 10) < max_width:
                    line = test_line
                else:
                    c.drawString(2.5*cm, y, line)
                    y -= 0.5*cm
                    line = word + " "
            if line:
                c.drawString(2.5*cm, y, line)
                y -= 0.7*cm
            
            # Answer (smaller, indented)
            c.setFont('Helvetica-Oblique', 8)
            c.setFillColor(HexColor('#666666'))
            c.drawString(3*cm, y, f"Answer: {ex['a']}")
            c.setFillColor(self.text_color)
            y -= 0.8*cm
        
        # Footer
        c.setFillColor(self.primary_color)
        c.setFont('Helvetica', 8)
        c.drawCentredString(self.width/2, 1*cm, f'Page {page_num}')
        
        c.save()
        return c

    def generate_sample(self):
        """Generate a sample PDF to test the system"""
        c = canvas.Canvas(self.output_path)
        c.setPageSize(A4)
        
        # Create cover
        self.create_cover_page(c, 1)
        
        # Create acknowledgements
        self.create_acknowledgements_page(c)
        
        c.save()
        print(f"Sample PDF generated: {self.output_path}")
        return True

# Test the generator
if __name__ == '__main__':
    generator = MERIDIAN_PDF_Generator(
        'production/final/MERIDIAN_Mathematics_MYP1_2027.pdf',
        'MERIDIAN Mathematics',
        1
    )
    generator.generate_sample()
