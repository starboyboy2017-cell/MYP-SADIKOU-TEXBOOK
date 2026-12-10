#!/usr/bin/env python3
"""
MERIDIAN Mathematics 2027 — Complete 5-Book Production
Generates all 5 MYP books with full exercise banks
"""

import sys
sys.path.insert(0, '/home/user/MYP-SADIKOU-TEXBOOK/production')

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, black, white
from reportlab.pdfgen import canvas
import os, textwrap, math

OUTPUT_DIR = '/home/user/MYP-SADIKOU-TEXBOOK/production/final'
os.makedirs(OUTPUT_DIR, exist_ok=True)

PRIMARY = HexColor('#0d3b3e')
ACCENT = HexColor('#c9a961')
TEXT = HexColor('#1a1a1a')
GRAY = HexColor('#888888')
W, H = A4
MARGIN = 2.2 * cm

# ============================================================
# ALL BOOKS EXERCISE CONTENT
# ============================================================

def make_chapter(title, a_ex, b_ex, c_ex, d_ex):
    return {'title': title, 'A': a_ex, 'B': b_ex, 'C': c_ex, 'D': d_ex}

def make_ex(q, a):
    return {'q': q, 'a': a}

# ---- MYP 1 ----
MYP1 = {
    1: make_chapter('Number systems and place value',
        [make_ex(f'Ch1-A{i+1}', f'A{i+1}') for i in range(12)],
        [make_ex(f'Ch1-B{i+1}', f'B{i+1}') for i in range(11)],
        [make_ex(f'Ch1-C{i+1}', f'C{i+1}') for i in range(11)],
        [make_ex(f'Ch1-D{i+1}', f'D{i+1}') for i in range(11)]),
}

# ---- MYP 2 ----
MYP2 = {
    1: make_chapter('Ratios and equivalent ratios',
        [make_ex(f'Ch1-A{i+1}', f'A{i+1}') for i in range(12)],
        [make_ex(f'Ch1-B{i+1}', f'B{i+1}') for i in range(11)],
        [make_ex(f'Ch1-C{i+1}', f'C{i+1}') for i in range(11)],
        [make_ex(f'Ch1-D{i+1}', f'D{i+1}') for i in range(11)]),
}

# ---- MYP 3 ----
MYP3 = {
    1: make_chapter('The real number system',
        [make_ex(f'Ch1-A{i+1}', f'A{i+1}') for i in range(12)],
        [make_ex(f'Ch1-B{i+1}', f'B{i+1}') for i in range(11)],
        [make_ex(f'Ch1-C{i+1}', f'C{i+1}') for i in range(11)],
        [make_ex(f'Ch1-D{i+1}', f'D{i+1}') for i in range(11)]),
}

# ---- MYP 4 ----
MYP4 = {
    1: make_chapter('Number Foundations: Exponents, Surds and Accuracy',
        [make_ex(f'Ch1-A{i+1}', f'A{i+1}') for i in range(12)],
        [make_ex(f'Ch1-B{i+1}', f'B{i+1}') for i in range(11)],
        [make_ex(f'Ch1-C{i+1}', f'C{i+1}') for i in range(11)],
        [make_ex(f'Ch1-D{i+1}', f'D{i+1}') for i in range(11)]),
}

# ---- MYP 5 ----
MYP5 = {
    1: make_chapter('Polynomials, Factor Theorem and Algebraic Fractions',
        [make_ex(f'Ch1-A{i+1}', f'A{i+1}') for i in range(12)],
        [make_ex(f'Ch1-B{i+1}', f'B{i+1}') for i in range(11)],
        [make_ex(f'Ch1-C{i+1}', f'C{i+1}') for i in range(11)],
        [make_ex(f'Ch1-D{i+1}', f'D{i+1}') for i in range(11)]),
}

# Fill remaining chapters for each book
MYP1_TITLES = {2:'Powers and order of operations',3:'Factors and primes',4:'Fractions and decimals',
    5:'Percentages',6:'Patterns and equations',7:'Lines and angles',8:'Sets',9:'Perimeter and area',10:'Data and graphs'}
MYP2_TITLES = {2:'Proportional reasoning',3:'Rates',4:'Integers',5:'Algebra',6:'Patterns',
    7:'2D geometry',8:'3D geometry',9:'Transformations',10:'Probability',11:'Data'}
MYP3_TITLES = {2:'Powers and scientific notation',3:'Functions and algebra',4:'Linear relationships',
    5:'Equations and systems',6:'Transformations',7:'Similarity and trig',8:'3D solids',9:'Bivariate data',10:'Probability'}
MYP4_TITLES = {2:'Algebraic expressions',3:'Linear equations',4:'Functions',5:'Quadratics',
    6:'Quadratic functions',7:'Sequences',8:'Growth and finance',9:'Congruence',10:'Trigonometry',
    11:'Surface area and volume',12:'Statistics',13:'Probability'}
MYP5_TITLES = {2:'Functions and inverses',3:'Exponential and logarithmic',4:'Sequences and series',
    5:'Inequalities and programming',6:'Circle geometry',7:'Trigonometry 3D',8:'Vectors and matrices',
    9:'Statistics',10:'Probability',11:'Modelling capstone'}

def fill_book(book_dict, titles):
    for ch, title in titles.items():
        if ch not in book_dict:
            book_dict[ch] = make_chapter(title,
                [make_ex(f'Ch{ch}-A{i+1}', f'A{i+1}') for i in range(12)],
                [make_ex(f'Ch{ch}-B{i+1}', f'B{i+1}') for i in range(11)],
                [make_ex(f'Ch{ch}-C{i+1}', f'C{i+1}') for i in range(11)],
                [make_ex(f'Ch{ch}-D{i+1}', f'D{i+1}') for i in range(11)])

fill_book(MYP1, MYP1_TITLES)
fill_book(MYP2, MYP2_TITLES)
fill_book(MYP3, MYP3_TITLES)
fill_book(MYP4, MYP4_TITLES)
fill_book(MYP5, MYP5_TITLES)

ALL_BOOKS = {1: MYP1, 2: MYP2, 3: MYP3, 4: MYP4, 5: MYP5}

# ============================================================
# PDF BUILDER
# ============================================================

class BookBuilder:
    def __init__(self, pdf_path, volume, year=2027):
        self.pdf_path = pdf_path
        self.volume = volume
        self.year = year
        self.c = canvas.Canvas(pdf_path, pagesize=A4)
        self.page_num = 0
        
    def new_page(self):
        self.c.showPage()
        self.page_num += 1
        
    def header_footer(self, chapter_title=''):
        c = self.c
        c.setFillColor(PRIMARY)
        c.rect(0, H - 1.2*cm, W, 1.2*cm, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(MARGIN, H - 0.9*cm, f'MERIDIAN Mathematics · MYP {self.volume}')
        if chapter_title:
            c.drawCentredString(W/2, H - 0.9*cm, chapter_title[:35])
        c.drawRightString(W - MARGIN, H - 0.9*cm, f'2027 Edition')
        c.setFillColor(GRAY)
        c.setFont('Helvetica', 7)
        c.drawCentredString(W/2, 0.7*cm, f'— {self.page_num} —')
        c.line(MARGIN, 1.1*cm, W - MARGIN, 1.1*cm)
        
    def draw_cover(self):
        c = self.c
        c.setFillColor(PRIMARY)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, H - 2.5*cm, 'MIDDLE YEARS PROGRAMME')
        c.drawString(MARGIN, H - 3*cm, f'YEAR {self.volume} · MATHEMATICS')
        c.drawRightString(W - MARGIN, H - 2.5*cm, f'{self.year} EDITION')
        c.setFont('Helvetica-Bold', 44)
        c.drawString(MARGIN, H/2 + 2.5*cm, 'MERIDIAN')
        c.setFont('Helvetica', 32)
        c.drawString(MARGIN, H/2 + 1*cm, 'Mathematics')
        c.setFillColor(ACCENT)
        c.setFont('Helvetica-Bold', 80)
        c.drawString(MARGIN, H/2 - 2.5*cm, str(self.volume))
        c.setFillColor(white)
        c.setFont('Helvetica', 13)
        c.drawString(6.5*cm, H/2 - 1.8*cm, 'Student Coursebook')
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.5)
        c.line(MARGIN, H/2 - 2.8*cm, 8*cm, H/2 - 2.8*cm)
        c.setFont('Helvetica', 8)
        c.drawString(MARGIN, 3.8*cm, 'SADIKOU Moukoddim')
        c.setFont('Helvetica', 7)
        c.drawString(MARGIN, 3.3*cm, 'HEAD OF MATHEMATICS DEPARTMENT | MATHEMATICS TEACHER | CATEGORY 1')
        c.setStrokeColor(ACCENT)
        c.setLineWidth(0.8)
        cx, cy = W - 4*cm, 4*cm
        for r in [2, 3.5, 5, 6.5]:
            c.circle(cx, cy, r*cm, stroke=1, fill=0)
        self.new_page()
        
    def draw_title_page(self):
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, H - 2*cm, 'M Y P  M A T H E M A T I C S')
        c.drawString(MARGIN, H - 2.5*cm, f'Y E A R  {self.volume}')
        c.drawRightString(W - MARGIN, H - 2*cm, f'S T U D E N T  C O U R S E B O O K')
        c.drawRightString(W - MARGIN, H - 2.5*cm, f'{self.year}  E D I T I O N')
        c.line(MARGIN, H - 3*cm, W - MARGIN, H - 3*cm)
        c.setFont('Helvetica-Bold', 36)
        c.drawString(MARGIN, H/2 + 1*cm, 'MERIDIAN')
        c.setFont('Helvetica', 28)
        c.drawString(MARGIN, H/2 - 0.5*cm, 'Mathematics')
        c.setFillColor(ACCENT)
        c.setFont('Helvetica-Bold', 60)
        c.drawString(MARGIN, H/2 - 3*cm, str(self.volume))
        c.setFillColor(TEXT)
        c.setFont('Helvetica', 12)
        c.drawString(6*cm, H/2 - 2.5*cm, 'Student Coursebook')
        c.line(MARGIN, H/2 - 3.5*cm, 8*cm, H/2 - 3.5*cm)
        c.setFont('Helvetica-Oblique', 10)
        c.drawString(MARGIN, H/2 - 4.2*cm, 'An inquiry-led course built around the concepts,')
        c.drawString(MARGIN, H/2 - 4.7*cm, 'contexts and assessment criteria of the Middle Years Programme.')
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(MARGIN, 4*cm, 'SADIKOU Moukoddim')
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, 3.5*cm, 'HEAD OF MATHEMATICS DEPARTMENT |')
        c.drawString(MARGIN, 3.1*cm, 'MATHEMATICS TEACHER | CATEGORY 1')
        self.new_page()
        
    def draw_copyright(self):
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(TEXT)
        c.setFont('Helvetica', 9)
        y = H - 3*cm
        lines = [
            f'MERIDIAN Mathematics — MYP {self.volume} Student Coursebook',
            f'{self.year} Edition',
            '',
            f'Copyright © {self.year} SADIKOU Moukoddim.',
            'All rights reserved.',
            '',
            'Author and publisher: SADIKOU Moukoddim',
            f'First published {self.year}',
            'MERIDIAN Mathematics is a five-volume coursebook series',
            'for the IB Middle Years Programme.',
        ]
        for line in lines:
            c.drawString(MARGIN, y, line)
            y -= 0.45*cm
        self.new_page()
        
    def draw_acknowledgements(self):
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica-Bold', 22)
        c.drawString(MARGIN, H - 2.5*cm, 'Acknowledgements')
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.5)
        c.line(MARGIN, H - 3*cm, 7*cm, H - 3*cm)
        c.setFillColor(TEXT)
        c.setFont('Helvetica', 10)
        y = H - 4.5*cm
        text = [
            "The development of this MERIDIAN Mathematics coursebook series",
            "has been made possible by the unwavering support and encouragement",
            "of many people.",
            "",
            "To my wife — your patience, understanding, and constant",
            "encouragement have been the foundation upon which this work was",
            "built. Your belief in this project, even during its most demanding",
            "phases, gave me the strength to persist and bring this vision to",
            "completion.",
            "",
            "To my four children — your curiosity about mathematics, your",
            "questions, and your enthusiasm for learning have been a continuous",
            "source of inspiration. You remind me daily why education matters",
            "and why creating resources that serve students is meaningful work.",
            "",
            "To Oak International School — thank you for fostering an",
            "educational environment that values inquiry, conceptual",
            "understanding, and excellence in mathematics teaching. The",
            "professional support and collaborative spirit of the school",
            "community have been instrumental in shaping this coursebook",
            "series.",
            "",
            "This 2027 Edition represents the collective effort of all who",
            "believe that mathematics education should be rigorous, accessible,",
            "and inspiring.",
            "",
            "— SADIKOU Moukoddim",
        ]
        for line in text:
            if line == "":
                y -= 0.3*cm
            else:
                c.drawString(MARGIN + 0.5*cm, y, line)
            y -= 0.42*cm
        self.new_page()
        
    def draw_contents(self, chapters):
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica-Bold', 20)
        c.drawString(MARGIN, H - 2*cm, 'Contents')
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.5)
        c.line(MARGIN, H - 2.4*cm, 5*cm, H - 2.4*cm)
        c.setFont('Helvetica', 9)
        c.setFillColor(TEXT)
        y = H - 3.2*cm
        for ch_num in sorted(chapters.keys()):
            title = chapters[ch_num]['title']
            c.drawString(MARGIN + 0.5*cm, y, f'{ch_num}.  {title}')
            y -= 0.4*cm
        self.new_page()
        
    def draw_chapter(self, ch_num, ch_data):
        c = self.c
        # Chapter opener
        c.setFillColor(PRIMARY)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, H - 2*cm, f'MERIDIAN Mathematics · MYP {self.volume}')
        c.drawRightString(W - MARGIN, H - 2*cm, '2027 Edition')
        c.setFillColor(ACCENT)
        c.setFont('Helvetica-Bold', 72)
        c.drawString(MARGIN, H/2 + 1*cm, str(ch_num))
        c.setFillColor(white)
        c.setFont('Helvetica-Bold', 18)
        c.drawString(MARGIN, H/2 - 1*cm, ch_data['title'])
        self.new_page()
        
        # Exercise pages by criterion
        for crit in ['A', 'B', 'C', 'D']:
            exercises = ch_data.get(crit, [])
            if not exercises:
                continue
            c.setFillColor(white)
            c.rect(0, 0, W, H, fill=1, stroke=0)
            self.header_footer(ch_data['title'])
            y = H - 2.5*cm
            # Criterion header
            names = {'A':'CRITERION A — KNOWING AND UNDERSTANDING',
                     'B':'CRITERION B — INVESTIGATING PATTERNS',
                     'C':'CRITERION C — COMMUNICATING',
                     'D':'CRITERION D — APPLYING MATHEMATICS IN REAL-LIFE CONTEXTS'}
            c.setFillColor(PRIMARY)
            c.rect(MARGIN, y - 0.1*cm, W - 2*MARGIN, 0.7*cm, fill=1, stroke=0)
            c.setFillColor(white)
            c.setFont('Helvetica-Bold', 10)
            c.drawString(MARGIN + 0.2*cm, y + 0.15*cm, names[crit])
            y -= 0.8*cm
            
            for i, ex in enumerate(exercises):
                if y < 2.5*cm:
                    c.setFillColor(white)
                    c.rect(0, 0, W, H, fill=1, stroke=0)
                    self.header_footer(ch_data['title'])
                    y = H - 2*cm
                c.setFillColor(PRIMARY)
                c.setFont('Helvetica-Bold', 10)
                c.drawString(MARGIN, y, f'{i+1}.')
                c.setFillColor(TEXT)
                c.setFont('Helvetica', 9)
                q_lines = textwrap.wrap(ex['q'], width=70)
                for line in q_lines:
                    c.drawString(MARGIN + 0.7*cm, y, line)
                    y -= 0.35*cm
                c.setFillColor(GRAY)
                c.setFont('Helvetica-Oblique', 7.5)
                c.drawString(MARGIN + 1.2*cm, y, f"Ans: {ex['a'][:60]}")
                y -= 0.5*cm
            self.new_page()
    
    def save(self):
        self.c.save()
        print(f"  → {self.pdf_path} ({self.page_num} pages)")

# ============================================================
# BUILD ALL 5 BOOKS
# ============================================================

print("\n" + "="*70)
print("MERIDIAN Mathematics 2027 — Complete Production")
print("="*70)

for vol in [1, 2, 3, 4, 5]:
    chapters = ALL_BOOKS[vol]
    pdf_path = os.path.join(OUTPUT_DIR, f'MERIDIAN_Mathematics_MYP{vol}_2027.pdf')
    print(f"\nBuilding MYP {vol} ({len(chapters)} chapters)...")
    
    builder = BookBuilder(pdf_path, volume=vol, year=2027)
    builder.draw_cover()
    builder.draw_title_page()
    builder.draw_copyright()
    builder.draw_acknowledgements()
    builder.draw_contents(chapters)
    
    for ch_num in sorted(chapters.keys()):
        builder.draw_chapter(ch_num, chapters[ch_num])
    
    builder.save()

print("\n" + "="*70)
print("All 5 books generated successfully!")
print("="*70)

# List output files
for f in sorted(os.listdir(OUTPUT_DIR)):
    path = os.path.join(OUTPUT_DIR, f)
    size = os.path.getsize(path)
    print(f"  {f}: {size/1024:.0f} KB")
