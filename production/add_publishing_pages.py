#!/usr/bin/env python3
"""
Add front cover + acknowledgements + back cover to each MERIDIAN PDF.
PREPENDS/APPENDS only — existing content untouched.
"""
import pikepdf
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfgen import canvas
import os

REPO = '/home/user/MYP-SADIKOU-TEXBOOK'
TEMP = os.path.join(REPO, 'production/temp_publish')
os.makedirs(TEMP, exist_ok=True)

# Brand colours
TEAL = HexColor('#0a2e30')
TEAL2 = HexColor('#0d3b3e')
GOLD = HexColor('#c9a961')
GOLD_L = HexColor('#dcc07a')
CREAM = HexColor('#faf6ed')
WHITE = HexColor('#ffffff')
INK = HexColor('#1a1a1a')
W, H = A4

BOOKS = [
    (1, 'MYP 1', 'Number, Algebra and Data Handling'),
    (2, 'MYP 2', 'Ratio, Proportion and Algebraic Reasoning'),
    (3, 'MYP 3', 'Real Numbers, Functions and Geometry'),
    (4, 'MYP 4', 'Quadratics, Trigonometry and Statistics'),
    (5, 'MYP 5', 'Polynomials, Modelling and Advanced Topics'),
]

def gold_line(c, x1, y, x2, w=0.5):
    c.setStrokeColor(GOLD); c.setLineWidth(w)
    c.line(x1, y, x2, y)

def diamond(c, cx, cy, s=4):
    p = c.beginPath()
    p.moveTo(cx, cy+s); p.lineTo(cx+s, cy); p.lineTo(cx, cy-s); p.lineTo(cx-s, cy)
    p.close(); c.drawPath(p, fill=1, stroke=0)

def wrap_text(c, text, font, size, max_w):
    words = text.split(); lines = []; cur = ''
    for w in words:
        test = (cur+' '+w) if cur else w
        if c.stringWidth(test, font, size) <= max_w:
            cur = test
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

# ─── FRONT COVER ─────────────────────────────────────────────
def make_cover(vol, label, subtitle):
    path = os.path.join(TEMP, f'front_{vol}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    # Background
    c.setFillColor(TEAL); c.rect(0, 0, W, H, fill=1, stroke=0)
    
    # Subtle lighter panel in centre
    c.setFillColor(Color(0.05, 0.25, 0.27))
    c.rect(2.5*cm, 12*cm, W-5*cm, H-20*cm, fill=1, stroke=0)
    
    # Double gold border
    m = 1.5*cm
    c.setStrokeColor(GOLD); c.setLineWidth(1.2)
    c.rect(m, m, W-2*m, H-2*m, fill=0, stroke=1)
    c.setLineWidth(0.4)
    c.rect(m+5, m+5, W-2*m-10, H-2*m-10, fill=0, stroke=1)
    
    # Top gold band with collection name
    c.setFillColor(GOLD)
    c.setFont('Helvetica-Bold', 10)
    c.drawCentredString(W/2, H-2.8*cm, 'MERIDIAN MATHEMATICS — 2027 EDITION')
    gold_line(c, 3*cm, H-3.2*cm, W-3*cm, 0.6)
    
    # Large MERIDIAN title
    c.setFillColor(GOLD)
    c.setFont('Helvetica-Bold', 56)
    c.drawCentredString(W/2, H-8*cm, 'MERIDIAN')
    
    # Decorative separator
    sy = H - 9.2*cm
    c.setFillColor(GOLD); diamond(c, W/2, sy, 4)
    c.setStrokeColor(GOLD); c.setLineWidth(0.5)
    c.line(W/2-5*cm, sy, W/2-8, sy); c.line(W/2+8, sy, W/2+5*cm, sy)
    
    # "Mathematics"
    c.setFillColor(WHITE); c.setFont('Helvetica', 30)
    c.drawCentredString(W/2, sy-2*cm, 'Mathematics')
    
    # "Student Coursebook"
    c.setFillColor(GOLD_L); c.setFont('Helvetica-Oblique', 16)
    c.drawCentredString(W/2, sy-3.5*cm, 'Student Coursebook')
    
    # Gold divider
    gold_line(c, W/2-3*cm, sy-4.3*cm, W/2+3*cm, 0.4)
    
    # MYP level - large
    c.setFillColor(GOLD); c.setFont('Helvetica-Bold', 44)
    c.drawCentredString(W/2, 19*cm, label)
    
    # Subtitle
    c.setFillColor(Color(0.75,0.75,0.75)); c.setFont('Helvetica', 11)
    c.drawCentredString(W/2, 17.2*cm, subtitle)
    
    # Geometric motif - simple intersecting circles
    cy_motif = 14.5*cm
    c.setStrokeColor(GOLD); c.setLineWidth(0.5)
    c.circle(W/2-0.8*cm, cy_motif, 1*cm, fill=0, stroke=1)
    c.circle(W/2+0.8*cm, cy_motif, 1*cm, fill=0, stroke=1)
    
    # 2027 Edition
    ey = 12.8*cm
    gold_line(c, W/2-3*cm, ey+0.7*cm, W/2+3*cm, 0.3)
    c.setFillColor(GOLD_L); c.setFont('Helvetica-Bold', 15)
    c.drawCentredString(W/2, ey, '2027 Edition')
    gold_line(c, W/2-3*cm, ey-0.5*cm, W/2+3*cm, 0.3)
    
    # Author
    c.setFillColor(Color(0.65,0.65,0.65)); c.setFont('Helvetica', 10)
    c.drawCentredString(W/2, 8.5*cm, 'Author')
    c.setFillColor(WHITE); c.setFont('Helvetica-Bold', 16)
    c.drawCentredString(W/2, 7.3*cm, 'SADIKOU MOUKODDIM')
    
    # Bottom band
    gold_line(c, 3*cm, 3*cm, W-3*cm, 0.6)
    c.setFillColor(GOLD); c.setFont('Helvetica', 7)
    c.drawCentredString(W/2, 2.2*cm, 'MERIDIAN Mathematics Collection')
    
    c.save()
    return path

# ─── ACKNOWLEDGEMENTS ────────────────────────────────────────
def make_ack(vol, label):
    path = os.path.join(TEMP, f'ack_{vol}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    # Cream background
    c.setFillColor(CREAM); c.rect(0, 0, W, H, fill=1, stroke=0)
    
    # Top teal bar
    c.setFillColor(TEAL2); c.rect(0, H-1.2*cm, W, 1.2*cm, fill=1, stroke=0)
    c.setFillColor(WHITE); c.setFont('Helvetica-Bold', 8)
    c.drawString(2.2*cm, H-0.85*cm, f'MERIDIAN Mathematics — {label}')
    c.drawCentredString(W/2, H-0.85*cm, 'Acknowledgements')
    c.drawRightString(W-2.2*cm, H-0.85*cm, '2027 Edition')
    c.setStrokeColor(GOLD); c.setLineWidth(0.8)
    c.line(2.2*cm, H-1.35*cm, W-2.2*cm, H-1.35*cm)
    
    ml = 2.8*cm; mr = W-2.8*cm; mw = mr-ml
    y = H - 4*cm
    
    # Title
    c.setFillColor(TEAL2); c.setFont('Helvetica-Bold', 24)
    c.drawCentredString(W/2, y, 'Acknowledgements')
    y -= 0.5*cm
    c.setFillColor(GOLD); c.setFont('Helvetica-Bold', 24)
    gold_line(c, W/2-3.5*cm, y, W/2+3.5*cm, 0.8)
    c.setFillColor(GOLD); diamond(c, W/2, y, 3)
    y -= 2*cm
    
    paras = [
        'This coursebook forms part of the MERIDIAN Mathematics — 2027 Edition, a comprehensive five-volume collection designed for the International Baccalaureate Middle Years Programme (MYP). Each volume has been carefully authored to provide students with rigorous, engaging, and fully worked mathematical exercises across every chapter of the IB syllabus.',
        
        'I wish to express my deepest gratitude to my wife, whose love, patience, and unwavering encouragement sustained this work from its conception to its completion. Without her steadfast support through countless hours of writing, editing, and refinement, this collection would not exist.',
        
        'To our four beloved children — you are the heart of everything I do. Your curiosity, your questions, and your bright spirits have been a constant source of inspiration. This collection is dedicated to you and to every young mathematician who will study from these pages.',
        
        'I am profoundly grateful to Oak International School for its generous support and for fostering an academic environment where excellence in mathematics education is both expected and celebrated. The school\'s commitment to its students and to pedagogical innovation has directly shaped the vision behind this work.',
        
        'My thanks also extend to the broader IB mathematics community, whose scholarship and dedication to developing mathematical thinkers across the world continue to inspire educators everywhere.',
        
        'To every student who opens this book: mathematics is not merely a collection of procedures — it is a way of thinking, a language of patterns, and a powerful tool for understanding our world. May these pages serve you well on your journey.',
    ]
    
    for para in paras:
        lines = wrap_text(c, para, 'Helvetica', 10.5, mw)
        c.setFillColor(INK); c.setFont('Helvetica', 10.5)
        for line in lines:
            c.drawString(ml, y, line)
            y -= 0.45*cm
        y -= 0.5*cm
    
    # Signature
    y -= 0.3*cm
    c.setStrokeColor(GOLD); c.setLineWidth(0.5)
    c.line(ml, y+0.2*cm, ml+5*cm, y+0.2*cm)
    c.setFillColor(TEAL2); c.setFont('Helvetica-Bold', 12)
    c.drawString(ml, y-0.6*cm, 'SADIKOU MOUKODDIM')
    c.setFillColor(INK); c.setFont('Helvetica-Oblique', 9)
    c.drawString(ml, y-1.3*cm, 'Author, MERIDIAN Mathematics — 2027 Edition')
    
    # Footer
    c.setStrokeColor(GOLD); c.setLineWidth(0.5)
    c.line(2.2*cm, 2*cm, W-2.2*cm, 2*cm)
    c.setFillColor(HexColor('#999999')); c.setFont('Helvetica', 7)
    c.drawCentredString(W/2, 1.3*cm, '© 2027 SADIKOU MOUKODDIM — MERIDIAN Mathematics. All rights reserved.')
    
    c.save()
    return path

# ─── BACK COVER ──────────────────────────────────────────────
def make_back(vol, label, subtitle):
    path = os.path.join(TEMP, f'back_{vol}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    # Teal background
    c.setFillColor(TEAL); c.rect(0, 0, W, H, fill=1, stroke=0)
    
    # Double gold border
    m = 1.5*cm
    c.setStrokeColor(GOLD); c.setLineWidth(1.2)
    c.rect(m, m, W-2*m, H-2*m, fill=0, stroke=1)
    c.setLineWidth(0.4)
    c.rect(m+5, m+5, W-2*m-10, H-2*m-10, fill=0, stroke=1)
    
    # Top collection name
    c.setFillColor(GOLD); c.setFont('Helvetica-Bold', 10)
    c.drawCentredString(W/2, H-2.8*cm, 'MERIDIAN MATHEMATICS')
    gold_line(c, 3*cm, H-3.2*cm, W-3*cm, 0.6)
    
    # Central content panel (slightly lighter)
    panel_top = H - 6*cm
    panel_bot = 6*cm
    c.setFillColor(Color(0.05, 0.25, 0.27))
    c.rect(3*cm, panel_bot, W-6*cm, panel_top-panel_bot, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.4)
    c.rect(3*cm, panel_bot, W-6*cm, panel_top-panel_bot, fill=0, stroke=1)
    
    y = panel_top - 1.5*cm
    pw = W - 8*cm; px = 4*cm
    
    # MERIDIAN Mathematics
    c.setFillColor(GOLD); c.setFont('Helvetica-Bold', 28)
    c.drawCentredString(W/2, y, 'MERIDIAN Mathematics')
    y -= 1.5*cm
    
    # 2027 Edition
    c.setFillColor(GOLD_L); c.setFont('Helvetica', 13)
    c.drawCentredString(W/2, y, '2027 Edition')
    y -= 1.5*cm
    
    # Divider
    c.setFillColor(GOLD); diamond(c, W/2, y, 3)
    c.setStrokeColor(GOLD); c.setLineWidth(0.4)
    c.line(W/2-4*cm, y, W/2-6, y); c.line(W/2+6, y, W/2+4*cm, y)
    y -= 1.5*cm
    
    # Level + subtitle
    c.setFillColor(WHITE); c.setFont('Helvetica-Bold', 20)
    c.drawCentredString(W/2, y, label)
    y -= 1*cm
    c.setFillColor(Color(0.7,0.7,0.7)); c.setFont('Helvetica', 10)
    c.drawCentredString(W/2, y, subtitle)
    y -= 2*cm
    
    # Description
    desc_lines = wrap_text(c,
        'MERIDIAN Mathematics — 2027 Edition is a five-volume collection of IB MYP Mathematics student coursebooks. '
        'Each volume provides comprehensive chapter-by-chapter coverage of the IB syllabus with fully authored exercises, '
        'worked solutions, and structured mathematical investigations across all four MYP assessment criteria. '
        'Designed for rigor, clarity, and student engagement, the MERIDIAN collection supports learners at every stage '
        'of their mathematical journey.',
        'Helvetica', 10, pw)
    
    c.setFillColor(Color(0.8,0.8,0.8)); c.setFont('Helvetica', 10)
    for line in desc_lines:
        c.drawString(px, y, line)
        y -= 0.42*cm
    y -= 1*cm
    
    # Feature bullets
    features = [
        'Genuine, chapter-specific exercises for every topic',
        'Structured across MYP Criteria A, B, C, and D',
        'Complete worked answers for every exercise',
        'Preserves all original educational content',
    ]
    for feat in features:
        c.setFillColor(GOLD); c.setFont('Helvetica-Bold', 8)
        c.drawString(px, y, '◆')
        c.setFillColor(Color(0.75,0.75,0.75)); c.setFont('Helvetica', 9)
        c.drawString(px+0.6*cm, y, feat)
        y -= 0.5*cm
    
    # Author attribution at bottom
    y = 4.5*cm
    gold_line(c, W/2-4*cm, y+0.5*cm, W/2+4*cm, 0.4)
    c.setFillColor(GOLD); c.setFont('Helvetica-Bold', 10)
    c.drawCentredString(W/2, y-0.3*cm, 'SADIKOU MOUKODDIM')
    c.setFillColor(Color(0.6,0.6,0.6)); c.setFont('Helvetica-Oblique', 8)
    c.drawCentredString(W/2, y-1*cm, 'Author')
    
    # Bottom bar
    gold_line(c, 3*cm, 2.5*cm, W-3*cm, 0.5)
    c.setFillColor(GOLD); c.setFont('Helvetica', 7)
    c.drawCentredString(W/2, 1.8*cm, '© 2027 SADIKOU MOUKODDIM — MERIDIAN Mathematics Collection')
    
    c.save()
    return path

# ─── ASSEMBLE ────────────────────────────────────────────────
def add_publishing_pages(vol, label, subtitle):
    front = make_cover(vol, label, subtitle)
    ack = make_ack(vol, label)
    back = make_back(vol, label, subtitle)
    
    pdf_path = os.path.join(REPO, f'MERIDIAN_Mathematics_MYP{vol}_2027.pdf')
    original = pikepdf.open(pdf_path)
    result = pikepdf.new()
    
    # Front cover
    for p in pikepdf.open(front).pages:
        result.pages.append(p)
    
    # Acknowledgements
    for p in pikepdf.open(ack).pages:
        result.pages.append(p)
    
    # ALL original content (untouched)
    for p in original.pages:
        result.pages.append(p)
    
    # Back cover
    for p in pikepdf.open(back).pages:
        result.pages.append(p)
    
    orig_n = len(original.pages)
    new_n = len(result.pages)
    result.save(pdf_path)
    
    # Cleanup temp
    for f in [front, ack, back]:
        os.remove(f)
    
    print(f"  MYP{vol}: {orig_n} → {new_n} pages (+cover, acknowledgements, back cover)")

# ─── RUN ─────────────────────────────────────────────────────
print("=" * 60)
print("Adding front cover, acknowledgements, back cover")
print("to all 5 MERIDIAN Mathematics PDFs")
print("=" * 60)
for vol, label, subtitle in BOOKS:
    add_publishing_pages(vol, label, subtitle)

print("\n✅ All 5 PDFs updated with publishing pages")
print("   Original content: UNTOUCHED")
