#!/usr/bin/env python3
"""
READIATED BUILD - Complete editorial correction of all 5 MERIDIAN PDFs
Key improvements:
- Typography matching original textbooks
- Professional covers (no overlapping)
- Consolidated answer sections at end of book
- Balanced exercise page layouts
- Consistent edition references (First Edition 2027)
"""
import json, os, math, textwrap
import pikepdf
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

REPO = '/home/user/MYP-SADIKOU-TEXBOOK'
BANK_DIR = os.path.join(REPO, 'production/exercise_banks')
TEMP = os.path.join(REPO, 'production/temp_remediated')
os.makedirs(TEMP, exist_ok=True)

# ── Brand colours (matching original textbook palette) ──
TEAL = HexColor('#0d3b3e')
TEAL_DARK = HexColor('#0a2e30')
TEAL_LIGHT = HexColor('#1a5c60')
GOLD = HexColor('#c9a961')
GOLD_LIGHT = HexColor('#dcc07a')
CREAM = HexColor('#faf8f2')
WHITE = HexColor('#ffffff')
INK = HexColor('#2d2d2d')
INK_LIGHT = HexColor('#555555')
GRAY = HexColor('#999999')
BORDER = HexColor('#d4c9a8')
W, H = A4
MARGIN = 2.0*cm

# Font choices matching original textbook families
# MYP1-3: similar to original Type3 (clean sans + serif math)
# MYP4-5: Inter + SourceSerif4 + BodoniModa → use Helvetica + Times + serif
FONT_BODY = 'Helvetica'
FONT_BODY_BOLD = 'Helvetica-Bold'
FONT_BODY_ITALIC = 'Helvetica-Oblique'
FONT_SERIF = 'Times-Roman'
FONT_SERIF_BOLD = 'Times-Bold'
FONT_SERIF_ITALIC = 'Times-Italic'
FONT_DISPLAY = 'Helvetica-Bold'  # Clean display font

BOOK_CONFIGS = {
    1: {'orig': 'MYP-Mathematics-1-Student-Coursebook.pdf', 'n_ch': 10, 'front': 18,
        'ranges': {1:(18,35),2:(36,53),3:(54,74),4:(75,93),5:(94,111),6:(112,129),7:(130,153),8:(154,174),9:(175,194),10:(195,215)},
        'back': 216, 'sub': 'Number, Algebra and Data Handling'},
    2: {'orig': 'MYP-Mathematics-2-Student-Coursebook.pdf', 'n_ch': 11, 'front': 18,
        'ranges': {1:(19,33),2:(34,48),3:(50,64),4:(66,81),5:(83,100),6:(102,120),7:(122,144),8:(146,164),9:(166,184),10:(186,204),11:(206,222)},
        'back': 223, 'sub': 'Ratio, Proportion and Algebraic Reasoning'},
    3: {'orig': 'MYP-Mathematics-3-Student-Coursebook.pdf', 'n_ch': 10, 'front': 17,
        'ranges': {1:(18,36),2:(38,54),3:(56,72),4:(74,90),5:(92,108),6:(110,128),7:(130,150),8:(152,172),9:(174,194),10:(196,216)},
        'back': 217, 'sub': 'Real Numbers, Functions and Geometry'},
    4: {'orig': 'MYP_Mathematics_4_Student_Coursebook.pdf', 'n_ch': 13, 'front': 11,
        'ranges': {1:(12,42),2:(43,68),3:(69,92),4:(93,116),5:(117,138),6:(139,160),7:(161,182),8:(183,204),9:(205,232),10:(233,262),11:(263,292),12:(293,326),13:(327,380)},
        'back': 381, 'sub': 'Quadratics, Trigonometry and Statistics'},
    5: {'orig': 'MYP_Mathematics_5_Student_Coursebook.pdf', 'n_ch': 11, 'front': 13,
        'ranges': {1:(14,36),2:(37,56),3:(57,76),4:(77,102),5:(103,122),6:(123,142),7:(143,164),8:(165,186),9:(187,208),10:(209,230),11:(231,252)},
        'back': 253, 'sub': 'Polynomials, Modelling and Advanced Topics'},
}

# ═══════════════════════════════════════════════════════════
# PAGE GENERATORS
# ═══════════════════════════════════════════════════════════

def diamond(c, cx, cy, s=4):
    p = c.beginPath()
    p.moveTo(cx,cy+s); p.lineTo(cx+s,cy); p.lineTo(cx,cy-s); p.lineTo(cx-s,cy)
    p.close(); c.drawPath(p, fill=1, stroke=0)

def gold_hline(c, x1, y, x2, w=0.4):
    c.setStrokeColor(GOLD); c.setLineWidth(w); c.line(x1,y,x2,y)

def wrap(text, font, size, max_w, c=None):
    if c is None:
        # Estimate width
        avg_w = size * 0.5
        chars_per_line = int(max_w / avg_w)
        return textwrap.wrap(text, width=chars_per_line)
    words = text.split(); lines = []; cur = ''
    for w in words:
        test = (cur+' '+w) if cur else w
        if c.stringWidth(test, font, size) <= max_w: cur = test
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

# ── FRONT COVER ──
def make_cover(vol):
    cfg = BOOK_CONFIGS[vol]
    path = os.path.join(TEMP, f'cover_{vol}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    # Full teal background
    c.setFillColor(TEAL_DARK); c.rect(0,0,W,H,fill=1,stroke=0)
    
    # Inner panel (slightly lighter)
    c.setFillColor(Color(0.04, 0.20, 0.22))
    c.rect(2*cm, 8*cm, W-4*cm, H-14*cm, fill=1, stroke=0)
    
    # Double gold border frame
    m = 1.8*cm
    c.setStrokeColor(GOLD); c.setLineWidth(1.0)
    c.rect(m,m,W-2*m,H-2*m,fill=0,stroke=1)
    c.setLineWidth(0.3)
    c.rect(m+4,m+4,W-2*m-8,H-2*m-8,fill=0,stroke=1)
    
    # ── TOP SECTION: Collection name ──
    y = H - 3.5*cm
    c.setFillColor(GOLD); c.setFont(FONT_DISPLAY, 9)
    c.drawCentredString(W/2, y, 'MERIDIAN MATHEMATICS')
    gold_hline(c, 4*cm, y-0.4*cm, W-4*cm, 0.4)
    
    # ── MAIN TITLE ──
    y = H - 8*cm
    c.setFillColor(GOLD); c.setFont(FONT_DISPLAY, 48)
    c.drawCentredString(W/2, y, 'MERIDIAN')
    
    # Separator with diamond
    y -= 1.5*cm
    c.setFillColor(GOLD); diamond(c, W/2, y, 3)
    c.setStrokeColor(GOLD); c.setLineWidth(0.3)
    c.line(W/2-4*cm, y, W/2-6, y); c.line(W/2+6, y, W/2+4*cm, y)
    
    # "Mathematics"
    y -= 1.8*cm
    c.setFillColor(WHITE); c.setFont(FONT_BODY, 26)
    c.drawCentredString(W/2, y, 'Mathematics')
    
    # "Student Coursebook"
    y -= 1.3*cm
    c.setFillColor(GOLD_LIGHT); c.setFont(FONT_BODY_ITALIC, 14)
    c.drawCentredString(W/2, y, 'Student Coursebook')
    
    # ── MYP LEVEL (clearly separated, no overlap) ──
    y -= 3.5*cm
    gold_hline(c, W/2-3*cm, y+1*cm, W/2+3*cm, 0.3)
    c.setFillColor(GOLD); c.setFont(FONT_DISPLAY, 38)
    c.drawCentredString(W/2, y, f'MYP {vol}')
    gold_hline(c, W/2-3*cm, y-0.8*cm, W/2+3*cm, 0.3)
    
    # Subtitle
    y -= 1.8*cm
    c.setFillColor(Color(0.7,0.7,0.7)); c.setFont(FONT_BODY, 9)
    c.drawCentredString(W/2, y, cfg['sub'])
    
    # ── BOTTOM SECTION ──
    # Edition
    y = 5.5*cm
    c.setFillColor(GOLD_LIGHT); c.setFont(FONT_BODY, 12)
    c.drawCentredString(W/2, y, 'First Edition — 2027')
    
    # Author
    y -= 2*cm
    c.setFillColor(Color(0.6,0.6,0.6)); c.setFont(FONT_BODY, 8)
    c.drawCentredString(W/2, y, 'SADIKOU MOUKODDIM')
    
    c.save()
    return path

# ── ACKNOWLEDGEMENTS ──
def make_ack(vol):
    path = os.path.join(TEMP, f'ack_{vol}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    # Clean cream background matching textbook feel
    c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
    
    # Top bar (matching textbook header style)
    c.setFillColor(TEAL); c.rect(0, H-1.0*cm, W, 1.0*cm, fill=1, stroke=0)
    c.setFillColor(WHITE); c.setFont(FONT_BODY, 7)
    c.drawString(MARGIN, H-0.7*cm, f'MERIDIAN Mathematics — MYP {vol}')
    c.drawCentredString(W/2, H-0.7*cm, 'Acknowledgements')
    c.drawRightString(W-MARGIN, H-0.7*cm, 'First Edition 2027')
    c.setStrokeColor(GOLD); c.setLineWidth(0.5)
    c.line(MARGIN, H-1.15*cm, W-MARGIN, H-1.15*cm)
    
    ml = 2.5*cm; mr = W-2.5*cm; mw = mr-ml
    y = H - 3.5*cm
    
    # Title
    c.setFillColor(TEAL); c.setFont(FONT_DISPLAY, 20)
    c.drawCentredString(W/2, y, 'Acknowledgements')
    y -= 0.4*cm
    gold_hline(c, W/2-3*cm, y, W/2+3*cm, 0.6)
    c.setFillColor(GOLD); diamond(c, W/2, y, 2.5)
    y -= 1.8*cm
    
    paras = [
        'This coursebook forms part of the MERIDIAN Mathematics — First Edition 2027, a comprehensive five-volume collection designed for the International Baccalaureate Middle Years Programme.',
        'I wish to express my deepest gratitude to my wife, whose love, patience, and unwavering encouragement sustained this work from its conception to completion. Without her support, this collection would not exist.',
        'To our four beloved children — you are the inspiration behind every page. Your curiosity and bright spirits have been a constant source of motivation. This collection is dedicated to you and to every student who will learn from it.',
        'I am profoundly grateful to Oak International School for its generous support and for fostering an academic environment where excellence in mathematics education thrives. The school\'s commitment to its students has directly shaped the vision behind this work.',
        'My sincere thanks to the IB mathematics community and to educators worldwide whose scholarship continues to inspire the pursuit of excellence in mathematical education.',
        'To every student who opens this book: mathematics is a way of thinking, a language of patterns, and a tool for understanding the world. May these pages serve you well.',
    ]
    
    c.setFont(FONT_BODY, 10); c.setFillColor(INK)
    for para in paras:
        lines = wrap(para, FONT_BODY, 10, mw, c)
        for line in lines:
            c.drawString(ml, y, line)
            y -= 0.42*cm
        y -= 0.4*cm
    
    # Signature
    y -= 0.5*cm
    c.setStrokeColor(GOLD); c.setLineWidth(0.4)
    c.line(ml, y+0.15*cm, ml+4*cm, y+0.15*cm)
    c.setFillColor(TEAL); c.setFont(FONT_BODY_BOLD, 10)
    c.drawString(ml, y-0.5*cm, 'SADIKOU MOUKODDIM')
    c.setFillColor(INK_LIGHT); c.setFont(FONT_BODY_ITALIC, 8)
    c.drawString(ml, y-1*cm, 'Author, MERIDIAN Mathematics — First Edition 2027')
    
    # Footer
    c.setStrokeColor(GOLD); c.setLineWidth(0.3)
    c.line(MARGIN, 1.8*cm, W-MARGIN, 1.8*cm)
    c.setFillColor(GRAY); c.setFont(FONT_BODY, 6)
    c.drawCentredString(W/2, 1.2*cm, '© 2027 SADIKOU MOUKODDIM. MERIDIAN Mathematics. All rights reserved.')
    
    c.save()
    return path

# ── EXERCISE PAGES (improved layout - more exercises per page) ──
def make_exercise_pages(vol, ch_num, exercises, all_answer_pages):
    """Generate exercise pages with improved layout. Returns list of page paths.
    Also populates all_answer_pages with answer data."""
    cfg = BOOK_CONFIGS[vol]
    title = exercises['title']
    pages = []
    
    for crit in ['A','B','C','D']:
        ex_list = exercises[crit]
        crit_name = {'A':'Knowing and Understanding','B':'Investigating Patterns',
                     'C':'Communicating','D':'Applying Mathematics in Real-Life Contexts'}[crit]
        
        # Store answers for consolidated section
        all_answer_pages.append({
            'vol': vol, 'ch': ch_num, 'ch_title': title,
            'crit': crit, 'crit_name': crit_name,
            'exercises': ex_list
        })
        
        # Generate exercise pages - fit more exercises per page
        # Use smaller spacing, aim for 6-8 exercises per page for A, 5-6 for B/C/D
        items_per_page = 7 if crit == 'A' else 6
        
        for start in range(0, len(ex_list), items_per_page):
            chunk = ex_list[start:start+items_per_page]
            pidx = start // items_per_page
            path = os.path.join(TEMP, f'ex_{vol}_{ch_num}_{crit}_{pidx}.pdf')
            c = canvas.Canvas(path, pagesize=A4)
            
            # Header matching textbook style
            c.setFillColor(TEAL); c.rect(0, H-0.9*cm, W, 0.9*cm, fill=1, stroke=0)
            c.setFillColor(WHITE); c.setFont(FONT_BODY, 7)
            c.drawString(MARGIN, H-0.65*cm, f'MERIDIAN Mathematics — MYP {vol}')
            c.drawCentredString(W/2, H-0.65*cm, f'Chapter {ch_num}: {title[:30]}')
            c.drawRightString(W-MARGIN, H-0.65*cm, 'First Edition 2027')
            
            # Criterion banner
            y = H - 1.8*cm
            c.setFillColor(TEAL); c.rect(MARGIN, y, W-2*MARGIN, 0.55*cm, fill=1, stroke=0)
            c.setFillColor(WHITE); c.setFont(FONT_BODY_BOLD, 7.5)
            c.drawString(MARGIN+0.15*cm, y+0.15*cm, f'Criterion {crit} — {crit_name}')
            y -= 0.8*cm
            
            # Questions
            q_num = start
            for ex in chunk:
                if y < 2.2*cm: break
                q_num += 1
                q = ex['q']
                
                # Question number and text
                c.setFillColor(TEAL); c.setFont(FONT_BODY_BOLD, 8.5)
                c.drawString(MARGIN, y, f'{q_num}.')
                
                c.setFillColor(INK); c.setFont(FONT_BODY, 8)
                lines = wrap(q, FONT_BODY, 8, W-2*MARGIN-0.8*cm, c)
                first = True
                for line in lines:
                    if y < 2.2*cm: break
                    if first:
                        c.drawString(MARGIN+0.7*cm, y, line)
                        first = False
                    else:
                        c.drawString(MARGIN+0.7*cm, y, line)
                    y -= 0.35*cm
                
                # Working space for calculations
                if crit in ['A', 'D']:
                    y -= 0.2*cm  # Small gap for working
                else:
                    y -= 0.3*cm  # More space for investigations
            
            # Footer
            c.setStrokeColor(GOLD); c.setLineWidth(0.3)
            c.line(MARGIN, 1.5*cm, W-MARGIN, 1.5*cm)
            c.setFillColor(GRAY); c.setFont(FONT_BODY, 6)
            c.drawString(MARGIN, 1*cm, f'MYP {vol} · Ch {ch_num} · Criterion {crit}')
            
            c.save()
            pages.append(path)
    
    return pages

# ── CONSOLIDATED ANSWER SECTION ──
def make_consolidated_answers(vol, all_answers):
    """Generate consolidated answer pages for all chapters of this volume."""
    pages = []
    cfg = BOOK_CONFIGS[vol]
    
    # Title page for answers section
    title_path = os.path.join(TEMP, f'ans_title_{vol}.pdf')
    c = canvas.Canvas(title_path, pagesize=A4)
    c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
    
    c.setFillColor(TEAL); c.rect(0, H-0.9*cm, W, 0.9*cm, fill=1, stroke=0)
    c.setFillColor(WHITE); c.setFont(FONT_BODY, 7)
    c.drawString(MARGIN, H-0.65*cm, f'MERIDIAN Mathematics — MYP {vol}')
    c.drawCentredString(W/2, H-0.65*cm, 'Answers and Worked Solutions')
    c.drawRightString(W-MARGIN, H-0.65*cm, 'First Edition 2027')
    
    y = H - 5*cm
    c.setFillColor(TEAL); c.setFont(FONT_DISPLAY, 24)
    c.drawCentredString(W/2, y, 'Answers and')
    y -= 1.2*cm
    c.drawCentredString(W/2, y, 'Worked Solutions')
    y -= 1*cm
    gold_hline(c, W/2-3*cm, y, W/2+3*cm, 0.5)
    c.setFillColor(GOLD); diamond(c, W/2, y, 3)
    y -= 1.5*cm
    c.setFillColor(INK_LIGHT); c.setFont(FONT_BODY_ITALIC, 10)
    c.drawCentredString(W/2, y, 'MERIDIAN Enrichment Exercises')
    c.save()
    pages.append(title_path)
    
    # Generate answer pages grouped by chapter
    current_ch = None
    current_page = None
    c = None
    y = 0
    
    for ans in all_answers:
        if ans['vol'] != vol: continue
        
        # New chapter header
        if ans['ch'] != current_ch:
            current_ch = ans['ch']
            # Start new page for each chapter
            if current_page:
                c.save()
                pages.append(current_page)
            
            current_page = os.path.join(TEMP, f'ans_{vol}_ch{ans["ch"]}.pdf')
            c = canvas.Canvas(current_page, pagesize=A4)
            
            # Header
            c.setFillColor(TEAL); c.rect(0, H-0.9*cm, W, 0.9*cm, fill=1, stroke=0)
            c.setFillColor(WHITE); c.setFont(FONT_BODY, 7)
            c.drawString(MARGIN, H-0.65*cm, f'MERIDIAN Mathematics — MYP {vol}')
            c.drawCentredString(W/2, H-0.65*cm, 'Answers and Worked Solutions')
            c.drawRightString(W-MARGIN, H-0.65*cm, 'First Edition 2027')
            
            y = H - 1.8*cm
            c.setFillColor(TEAL); c.setFont(FONT_DISPLAY, 13)
            c.drawString(MARGIN, y, f'Chapter {ans["ch"]}: {ans["ch_title"][:40]}')
            y -= 0.3*cm
            gold_hline(c, MARGIN, y, W-MARGIN, 0.4)
            y -= 0.7*cm
        
        # Criterion sub-header
        crit_label = f'Criterion {ans["crit"]} — {ans["crit_name"]}'
        c.setFillColor(GOLD); c.setFont(FONT_BODY_BOLD, 8)
        if y < 3*cm:
            c.save(); pages.append(current_page)
            current_page = os.path.join(TEMP, f'ans_{vol}_ch{ans["ch"]}_{ans["crit"]}_cont.pdf')
            c = canvas.Canvas(current_page, pagesize=A4)
            c.setFillColor(TEAL); c.rect(0, H-0.9*cm, W, 0.9*cm, fill=1, stroke=0)
            c.setFillColor(WHITE); c.setFont(FONT_BODY, 7)
            c.drawString(MARGIN, H-0.65*cm, f'MYP {vol} — Answers Ch{ans["ch"]}')
            c.drawRightString(W-MARGIN, H-0.65*cm, 'First Edition 2027')
            y = H - 1.5*cm
        
        c.setFillColor(GOLD); c.setFont(FONT_BODY_BOLD, 8)
        c.drawString(MARGIN, y, crit_label)
        y -= 0.5*cm
        
        # Answers
        c.setFont(FONT_BODY, 7.5); c.setFillColor(INK)
        for i, ex in enumerate(ans['exercises']):
            if y < 2.5*cm:
                c.save(); pages.append(current_page)
                current_page = os.path.join(TEMP, f'ans_{vol}_ch{ans["ch"]}_{ans["crit"]}_{i}.pdf')
                c = canvas.Canvas(current_page, pagesize=A4)
                c.setFillColor(TEAL); c.rect(0, H-0.9*cm, W, 0.9*cm, fill=1, stroke=0)
                c.setFillColor(WHITE); c.setFont(FONT_BODY, 7)
                c.drawString(MARGIN, H-0.65*cm, f'MYP {vol} — Answers Ch{ans["ch"]} {ans["crit"]}')
                c.drawRightString(W-MARGIN, H-0.65*cm, 'First Edition 2027')
                y = H - 1.5*cm
            
            a = ex['a']
            c.setFillColor(TEAL); c.setFont(FONT_BODY_BOLD, 7.5)
            c.drawString(MARGIN, y, f'{i+1}.')
            c.setFillColor(INK); c.setFont(FONT_BODY, 7.5)
            lines = wrap(a, FONT_BODY, 7.5, W-2*MARGIN-0.7*cm, c)
            for line in lines:
                if y < 2.5*cm: break
                c.drawString(MARGIN+0.6*cm, y, line)
                y -= 0.32*cm
            y -= 0.1*cm
    
    if current_page and c:
        c.save()
        pages.append(current_page)
    
    return pages

# ── BACK COVER ──
def make_back_cover(vol):
    cfg = BOOK_CONFIGS[vol]
    path = os.path.join(TEMP, f'back_{vol}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    
    c.setFillColor(TEAL_DARK); c.rect(0,0,W,H,fill=1,stroke=0)
    
    # Double gold border
    m = 1.8*cm
    c.setStrokeColor(GOLD); c.setLineWidth(1.0)
    c.rect(m,m,W-2*m,H-2*m,fill=0,stroke=1)
    c.setLineWidth(0.3)
    c.rect(m+4,m+4,W-2*m-8,H-2*m-8,fill=0,stroke=1)
    
    # Central content panel
    c.setFillColor(Color(0.04,0.20,0.22))
    c.rect(2.5*cm, 8*cm, W-5*cm, H-14*cm, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.3)
    c.rect(2.5*cm, 8*cm, W-5*cm, H-14*cm, fill=0, stroke=1)
    
    px = 3.5*cm; pw = W-7*cm
    y = H - 5*cm
    
    # Collection name
    c.setFillColor(GOLD); c.setFont(FONT_DISPLAY, 22)
    c.drawCentredString(W/2, y, 'MERIDIAN Mathematics')
    y -= 1.5*cm
    
    # Edition
    c.setFillColor(GOLD_LIGHT); c.setFont(FONT_BODY, 11)
    c.drawCentredString(W/2, y, 'First Edition — 2027')
    y -= 1.5*cm
    
    # Diamond separator
    c.setFillColor(GOLD); diamond(c, W/2, y, 3)
    c.setStrokeColor(GOLD); c.setLineWidth(0.3)
    c.line(W/2-3.5*cm, y, W/2-5, y); c.line(W/2+5, y, W/2+3.5*cm, y)
    y -= 1.5*cm
    
    # Level
    c.setFillColor(WHITE); c.setFont(FONT_DISPLAY, 18)
    c.drawCentredString(W/2, y, f'MYP {vol}')
    y -= 0.9*cm
    c.setFillColor(Color(0.65,0.65,0.65)); c.setFont(FONT_BODY, 9)
    c.drawCentredString(W/2, y, cfg['sub'])
    y -= 2*cm
    
    # Description
    desc = ('MERIDIAN Mathematics is a five-volume collection of IB MYP Mathematics '
            'coursebooks providing comprehensive chapter-by-chapter coverage with '
            'genuinely authored exercises, worked solutions, and structured '
            'investigations across all four MYP assessment criteria.')
    lines = wrap(desc, FONT_BODY, 9, pw, c)
    c.setFillColor(Color(0.78,0.78,0.78)); c.setFont(FONT_BODY, 9)
    for line in lines:
        c.drawString(px, y, line); y -= 0.38*cm
    y -= 1*cm
    
    # Features
    features = [
        'Genuine, chapter-specific exercises for every topic',
        'Structured across MYP Criteria A, B, C and D',
        'Complete worked answers for every exercise',
        'All original educational content preserved',
    ]
    for feat in features:
        c.setFillColor(GOLD); c.setFont(FONT_BODY, 7); c.drawString(px, y, '◆')
        c.setFillColor(Color(0.7,0.7,0.7)); c.setFont(FONT_BODY, 8.5)
        c.drawString(px+0.5*cm, y, feat)
        y -= 0.45*cm
    
    # Author
    y = 6*cm
    gold_hline(c, W/2-3*cm, y+0.3*cm, W/2+3*cm, 0.3)
    c.setFillColor(GOLD); c.setFont(FONT_BODY_BOLD, 10)
    c.drawCentredString(W/2, y-0.4*cm, 'SADIKOU MOUKODDIM')
    c.setFillColor(Color(0.55,0.55,0.55)); c.setFont(FONT_BODY_ITALIC, 7)
    c.drawCentredString(W/2, y-1.1*cm, 'Author')
    
    # Bottom
    gold_hline(c, 3*cm, 2.5*cm, W-3*cm, 0.4)
    c.setFillColor(GOLD); c.setFont(FONT_BODY, 6.5)
    c.drawCentredString(W/2, 1.8*cm, '© 2027 SADIKOU MOUKODDIM — MERIDIAN Mathematics Collection')
    
    c.save()
    return path

# ═══════════════════════════════════════════════════════════
# MAIN BUILD
# ═══════════════════════════════════════════════════════════

def build_volume(vol):
    cfg = BOOK_CONFIGS[vol]
    
    # Load exercise banks
    exercises = {}
    for ch in range(1, cfg['n_ch']+1):
        path = os.path.join(BANK_DIR, f'myp{vol}_ch{ch}.json')
        if os.path.exists(path):
            with open(path) as f:
                exercises[ch] = json.load(f)
    
    # Generate publishing pages
    front = make_cover(vol)
    ack = make_ack(vol)
    back = make_back_cover(vol)
    
    # Generate exercise pages and collect answer data
    all_answers = []
    chapter_ex_pages = {}
    for ch_num in sorted(exercises.keys()):
        chapter_ex_pages[ch_num] = make_exercise_pages(vol, ch_num, exercises[ch_num], all_answers)
    
    # Generate consolidated answer section
    answer_pages = make_consolidated_answers(vol, all_answers)
    
    # Assemble final PDF
    original = pikepdf.open(os.path.join(REPO, cfg['orig']))
    result = pikepdf.new()
    
    # 1. Front cover
    for p in pikepdf.open(front).pages: result.pages.append(p)
    # 2. Acknowledgements
    for p in pikepdf.open(ack).pages: result.pages.append(p)
    # 3. Original front matter
    for i in range(cfg['front']):
        result.pages.append(original.pages[i])
    
    # 4. Chapters with exercise pages inserted
    for ch_num in range(1, cfg['n_ch']+1):
        start, end = cfg['ranges'][ch_num]
        for i in range(start, end+1):
            if i < len(original.pages):
                result.pages.append(original.pages[i])
        # Insert exercise pages for this chapter
        for pp in chapter_ex_pages.get(ch_num, []):
            for p in pikepdf.open(pp).pages:
                result.pages.append(p)
    
    # 5. Original back matter
    for i in range(cfg['back'], len(original.pages)):
        result.pages.append(original.pages[i])
    
    # 6. Consolidated answers section
    for pp in answer_pages:
        for p in pikepdf.open(pp).pages:
            result.pages.append(p)
    
    # 7. Back cover
    for p in pikepdf.open(back).pages: result.pages.append(p)
    
    output = os.path.join(REPO, f'MERIDIAN_Mathematics_MYP{vol}_2027.pdf')
    result.save(output)
    
    # Cleanup temp
    import glob
    for f in glob.glob(os.path.join(TEMP, f'*_{vol}*.pdf')):
        os.remove(f)
    for f in [front, ack, back]:
        if os.path.exists(f): os.remove(f)
    
    orig_n = len(original.pages)
    new_n = len(result.pages)
    total_ex = sum(sum(len(exercises[ch][c]) for c in 'ABCD') for ch in exercises)
    print(f"  MYP{vol}: {orig_n}→{new_n} pages (+{new_n-orig_n}) | {total_ex} exercises | {len(answer_pages)} answer pages")

print("="*60)
print("REMEDIATED BUILD — All 5 MERIDIAN Mathematics PDFs")
print("="*60)
for vol in range(1,6):
    build_volume(vol)
print("\n✅ All 5 PDFs built with consolidated answers and improved layout")
