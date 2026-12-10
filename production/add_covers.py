#!/usr/bin/env python3
"""
Add professional front cover + acknowledgements pages to each MERIDIAN PDF.
PREPENDS pages only — does NOT modify existing content.
"""

import pikepdf
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor, white, Color
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os, math

REPO = '/home/user/MYP-SADIKOU-TEXBOOK'
TEMP = os.path.join(REPO, 'production/temp_covers')
os.makedirs(TEMP, exist_ok=True)

# MERIDIAN brand colours
TEAL_DARK = HexColor('#0a2e30')
TEAL_MID = HexColor('#0d3b3e')
TEAL_LIGHT = HexColor('#1a5c60')
GOLD = HexColor('#c9a961')
GOLD_LIGHT = HexColor('#dcc07a')
GOLD_PALE = HexColor('#f0e4c4')
CREAM = HexColor('#faf6ed')
WHITE = HexColor('#ffffff')
CHARCOAL = HexColor('#1a1a1a')

W, H = A4  # 595.28 x 841.89 points

BOOKS = [
    (1, 'MYP 1', 'Number, Algebra and Data Handling'),
    (2, 'MYP 2', 'Ratio, Proportion and Algebraic Reasoning'),
    (3, 'MYP 3', 'Real Numbers, Functions and Geometry'),
    (4, 'MYP 4', 'Quadratics, Trigonometry and Statistics'),
    (5, 'MYP 5', 'Polynomials, Calculus Foundations and Modelling'),
]


def draw_decorative_line(c, x1, y, x2, width=0.5):
    """Draw a gold decorative line."""
    c.setStrokeColor(GOLD)
    c.setLineWidth(width)
    c.line(x1, y, x2, y)


def draw_corner_ornament(c, cx, cy, size=1.5*cm, flip_x=1, flip_y=1):
    """Draw a simple elegant corner ornament."""
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.7)
    s = size
    # L-shape
    c.line(cx, cy, cx + flip_x*s*0.6, cy)
    c.line(cx, cy, cx, cy + flip_y*s*0.6)
    # Small diamond
    d = s * 0.12
    dcx = cx + flip_x * s * 0.15
    dcy = cy + flip_y * s * 0.15
    path = c.beginPath()
    path.moveTo(dcx, dcy + d)
    path.lineTo(dcx + d, dcy)
    path.lineTo(dcx, dcy - d)
    path.lineTo(dcx - d, dcy)
    path.close()
    c.drawPath(path, fill=1, stroke=0)


def create_cover_page(vol_num, myp_label, subtitle):
    """Create a professional front cover page."""
    path = os.path.join(TEMP, f'cover_myp{vol_num}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    # Full background - dark teal
    c.setFillColor(TEAL_DARK)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    
    # Subtle gradient overlay (lighter at top)
    for i in range(50):
        alpha = 0.02 * (50 - i) / 50
        y_start = H - i * (H/50)
        c.setFillColor(Color(1, 1, 1, alpha=alpha))
        c.rect(0, y_start - H/50, W, H/50, fill=1, stroke=0)
    
    # Gold border frame (double line)
    margin = 1.8 * cm
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.rect(margin, margin, W - 2*margin, H - 2*margin, fill=0, stroke=1)
    c.setLineWidth(0.5)
    c.rect(margin + 4, margin + 4, W - 2*margin - 8, H - 2*margin - 8, fill=0, stroke=1)
    
    # Corner ornaments
    co = margin + 2
    draw_corner_ornament(c, co, H - co, size=2*cm, flip_x=1, flip_y=-1)
    draw_corner_ornament(c, W - co, H - co, size=2*cm, flip_x=-1, flip_y=-1)
    draw_corner_ornament(c, co, co, size=2*cm, flip_x=1, flip_y=1)
    draw_corner_ornament(c, W - co, co, size=2*cm, flip_x=-1, flip_y=1)
    
    # Top decorative band
    band_y = H - 4.5*cm
    draw_decorative_line(c, 3.5*cm, band_y, W - 3.5*cm, width=0.5)
    
    # "MERIDIAN" title - large, gold
    title_y = H - 9.5*cm
    c.setFillColor(GOLD)
    c.setFont('Helvetica-Bold', 52)
    c.drawCentredString(W/2, title_y, 'MERIDIAN')
    
    # Small gold diamond separator
    sep_y = title_y - 1.8*cm
    c.setFillColor(GOLD)
    d = 4
    path = c.beginPath()
    path.moveTo(W/2, sep_y + d)
    path.lineTo(W/2 + d*2, sep_y)
    path.lineTo(W/2, sep_y - d)
    path.lineTo(W/2 - d*2, sep_y)
    path.close()
    c.drawPath(path, fill=1, stroke=0)
    # Side lines
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.5)
    c.line(W/2 - 5*cm, sep_y, W/2 - d*3, sep_y)
    c.line(W/2 + d*3, sep_y, W/2 + 5*cm, sep_y)
    
    # "Mathematics" subtitle
    c.setFillColor(WHITE)
    c.setFont('Helvetica', 28)
    c.drawCentredString(W/2, sep_y - 2.2*cm, 'Mathematics')
    
    # Decorative line under Mathematics
    line_y = sep_y - 3*cm
    draw_decorative_line(c, W/2 - 4*cm, line_y, W/2 + 4*cm, width=0.3)
    
    # "Student Coursebook"
    c.setFont('Helvetica-Oblique', 18)
    c.setFillColor(GOLD_LIGHT)
    c.drawCentredString(W/2, line_y - 1.5*cm, 'Student Coursebook')
    
    # MYP Level - large, prominent
    myp_y = line_y - 5*cm
    c.setFillColor(GOLD)
    c.setFont('Helvetica-Bold', 42)
    c.drawCentredString(W/2, myp_y, myp_label)
    
    # Subtitle describing content area
    c.setFont('Helvetica', 11)
    c.setFillColor(Color(0.85, 0.85, 0.85))
    c.drawCentredString(W/2, myp_y - 1.8*cm, subtitle)
    
    # Central geometric ornament
    orn_y = myp_y - 5.5*cm
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.6)
    # Circle
    c.circle(W/2, orn_y, 1.2*cm, fill=0, stroke=1)
    c.circle(W/2, orn_y, 0.8*cm, fill=0, stroke=1)
    # Cross inside
    s = 0.6*cm
    c.line(W/2 - s, orn_y, W/2 + s, orn_y)
    c.line(W/2, orn_y - s, W/2, orn_y + s)
    
    # "2027 Edition" 
    ed_y = orn_y - 3.5*cm
    draw_decorative_line(c, W/2 - 3.5*cm, ed_y + 0.8*cm, W/2 + 3.5*cm, width=0.3)
    c.setFont('Helvetica', 16)
    c.setFillColor(GOLD_LIGHT)
    c.drawCentredString(W/2, ed_y, '2027 Edition')
    draw_decorative_line(c, W/2 - 3.5*cm, ed_y - 0.6*cm, W/2 + 3.5*cm, width=0.3)
    
    # Author name
    auth_y = ed_y - 3.5*cm
    c.setFont('Helvetica', 11)
    c.setFillColor(Color(0.75, 0.75, 0.75))
    c.drawCentredString(W/2, auth_y + 0.5*cm, 'Author')
    c.setFont('Helvetica-Bold', 16)
    c.setFillColor(WHITE)
    c.drawCentredString(W/2, auth_y - 0.8*cm, 'SADIKOU MOUKODDIM')
    
    # Bottom decorative band
    draw_decorative_line(c, 3.5*cm, 4*cm, W - 3.5*cm, width=0.5)
    
    c.save()
    return path


def create_acknowledgements_page(vol_num, myp_label):
    """Create an acknowledgements page."""
    path = os.path.join(TEMP, f'ack_myp{vol_num}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    # Cream background
    c.setFillColor(CREAM)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    
    # Subtle top teal bar
    c.setFillColor(TEAL_DARK)
    c.rect(0, H - 1.2*cm, W, 1.2*cm, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.setFont('Helvetica-Bold', 8)
    c.drawString(2.2*cm, H - 0.85*cm, f'MERIDIAN Mathematics — {myp_label}')
    c.drawCentredString(W/2, H - 0.85*cm, 'Acknowledgements')
    c.drawRightString(W - 2.2*cm, H - 0.85*cm, '2027 Edition')
    
    # Gold line under header
    c.setStrokeColor(GOLD)
    c.setLineWidth(1)
    c.line(2.2*cm, H - 1.35*cm, W - 2.2*cm, H - 1.35*cm)
    
    # Page content
    margin_l = 2.8*cm
    margin_r = W - 2.8*cm
    y = H - 4*cm
    
    # Title
    c.setFillColor(TEAL_DARK)
    c.setFont('Helvetica-Bold', 22)
    c.drawCentredString(W/2, y, 'Acknowledgements')
    y -= 0.6*cm
    
    # Gold decorative separator
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.8)
    c.line(W/2 - 3*cm, y, W/2 + 3*cm, y)
    # Small diamond in center
    d = 3
    c.setFillColor(GOLD)
    p = c.beginPath()
    p.moveTo(W/2, y + d); p.lineTo(W/2 + d, y); p.lineTo(W/2, y - d); p.lineTo(W/2 - d, y)
    p.close()
    c.drawPath(p, fill=1, stroke=0)
    y -= 1.8*cm
    
    # Acknowledgements text
    c.setFillColor(CHARCOAL)
    c.setFont('Helvetica', 10.5)
    
    paragraphs = [
        f'This {myp_label} Mathematics Student Coursebook is part of the MERIDIAN Mathematics — 2027 Edition collection, a comprehensive series of five coursebooks designed for the International Baccalaureate Middle Years Programme.',
        
        'The completion of this work would not have been possible without the love, patience, and unwavering support of my wonderful wife, whose encouragement sustained this endeavour from its earliest stages to its final form.',
        
        'To our four beloved children — you are the inspiration behind every page. This collection is dedicated to you and to every student who will use it. May it illuminate the beauty and power of mathematics for you, as you have illuminated our lives.',
        
        'I am deeply grateful to Oak International School for providing the environment, resources, and academic community that made this project possible. The dedication of the faculty and the curiosity of the students continually inspire the pursuit of excellence in mathematics education.',
        
        'My sincere thanks to the IB community and to mathematics educators worldwide whose scholarship and pedagogical insight have shaped the approach taken in these coursebooks.',
        
        'Finally, to every student who opens these pages: mathematics is not merely a subject to be studied — it is a way of thinking, a language of patterns, and a tool for understanding the world. May this book serve you well on that journey.',
    ]
    
    for para in paragraphs:
        # Word wrap
        words = para.split()
        lines = []
        current_line = ''
        max_width = margin_r - margin_l
        
        for word in words:
            test = current_line + ' ' + word if current_line else word
            if c.stringWidth(test, 'Helvetica', 10.5) <= max_width:
                current_line = test
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        
        for line in lines:
            c.drawString(margin_l, y, line)
            y -= 0.45*cm
        
        y -= 0.5*cm  # paragraph spacing
    
    # Signature area
    y -= 0.5*cm
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.5)
    c.line(margin_l, y + 0.3*cm, margin_l + 5*cm, y + 0.3*cm)
    
    c.setFillColor(TEAL_DARK)
    c.setFont('Helvetica-Bold', 11)
    c.drawString(margin_l, y - 0.5*cm, 'SADIKOU MOUKODDIM')
    c.setFont('Helvetica-Oblique', 9)
    c.drawString(margin_l, y - 1.1*cm, 'Author, MERIDIAN Mathematics — 2027 Edition')
    
    # Footer
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.5)
    c.line(2.2*cm, 2*cm, W - 2.2*cm, 2*cm)
    c.setFillColor(HexColor('#888888'))
    c.setFont('Helvetica', 7)
    c.drawCentredString(W/2, 1.4*cm, f'© 2027 SADIKOU MOUKODDIM. MERIDIAN Mathematics. All rights reserved.')
    
    c.save()
    return path


def add_front_matter_to_pdf(vol_num, myp_label, subtitle):
    """Prepend cover + acknowledgements to existing PDF."""
    # Create cover and ack pages
    cover_path = create_cover_page(vol_num, myp_label, subtitle)
    ack_path = create_acknowledgements_page(vol_num, myp_label)
    
    # Open existing PDF
    pdf_path = os.path.join(REPO, f'MERIDIAN_Mathematics_MYP{vol_num}_2027.pdf')
    original = pikepdf.open(pdf_path)
    
    # Create new PDF with cover + ack + all original pages
    result = pikepdf.new()
    
    # Add cover page
    cover = pikepdf.open(cover_path)
    for page in cover.pages:
        result.pages.append(page)
    
    # Add acknowledgements page
    ack = pikepdf.open(ack_path)
    for page in ack.pages:
        result.pages.append(page)
    
    # Add ALL original pages (unchanged)
    for page in original.pages:
        result.pages.append(page)
    
    # Save
    result.save(pdf_path)
    
    orig_count = len(original.pages)
    new_count = len(result.pages)
    print(f"  MYP{vol_num}: {orig_count} → {new_count} pages (+2: cover + acknowledgements)")
    
    # Clean up temp files
    os.remove(cover_path)
    os.remove(ack_path)


# Main execution
print("=" * 60)
print("Adding front covers and acknowledgements to all 5 PDFs")
print("=" * 60)
print()

for vol_num, myp_label, subtitle in BOOKS:
    print(f"Processing MYP{vol_num}...")
    add_front_matter_to_pdf(vol_num, myp_label, subtitle)

print()
print("✅ All 5 PDFs now include front cover + acknowledgements")
