#!/usr/bin/env python3
"""
PREMIUM COVER REDESIGN for all 5 MERIDIAN Mathematics PDFs.
Uses exact color palettes extracted from each book's third page.
"""
import pikepdf, os, math
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

REPO = '/home/user/MYP-SADIKOU-TEXBOOK'
W, H = A4  # 595.28 x 841.89

# Register DejaVu fonts
pdfmetrics.registerFont(TTFont('DejaVu', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DejaVu-Bold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuSerif', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuSerif-Bold', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'))

# ═══════════════════════════════════════════════════════════
# COLOR PALETTES (extracted from each book's third page)
# ═══════════════════════════════════════════════════════════
PALETTES = {
    1: {
        'bg': HexColor('#faf5ec'),        # warm cream
        'bg_deep': HexColor('#f0e8d8'),   # deeper cream
        'primary': HexColor('#0d2a28'),    # deep teal-green
        'primary_light': HexColor('#1a4a45'),
        'accent1': HexColor('#d6a55c'),    # gold/amber
        'accent2': HexColor('#c15b3c'),    # terracotta
        'neutral1': HexColor('#b6c6bd'),   # sage
        'neutral2': HexColor('#cbbaa6'),   # warm beige
        'neutral3': HexColor('#e7d5bc'),   # light tan
        'text_dark': HexColor('#0d2a28'),
        'text_light': HexColor('#faf5ec'),
        'muted': HexColor('#8a7a68'),
    },
    2: {
        'bg': HexColor('#faf5ec'),
        'bg_deep': HexColor('#f0e8d8'),
        'primary': HexColor('#0f1f2d'),    # deep navy
        'primary_light': HexColor('#1a3650'),
        'accent1': HexColor('#d9b68b'),    # warm gold
        'accent2': HexColor('#c1754b'),    # copper
        'neutral1': HexColor('#8fa69a'),   # sage
        'neutral2': HexColor('#b9c2be'),   # grey-green
        'neutral3': HexColor('#ece3d4'),   # cream
        'text_dark': HexColor('#0f1f2d'),
        'text_light': HexColor('#faf5ec'),
        'muted': HexColor('#7a6a58'),
    },
    3: {
        'bg': HexColor('#faf5ec'),
        'bg_deep': HexColor('#f0e8d8'),
        'primary': HexColor('#0d1b2a'),    # deep navy-indigo
        'primary_light': HexColor('#1a3550'),
        'accent1': HexColor('#d3a16b'),    # amber gold
        'accent2': HexColor('#bc5b3b'),    # terracotta
        'neutral1': HexColor('#aebdb8'),   # pale sage
        'neutral2': HexColor('#c7b8a2'),   # warm grey
        'neutral3': HexColor('#e3d1b9'),   # light tan
        'text_dark': HexColor('#0d1b2a'),
        'text_light': HexColor('#faf5ec'),
        'muted': HexColor('#8a7a65'),
    },
    4: {
        'bg': HexColor('#fbf7ec'),
        'bg_deep': HexColor('#f2ead8'),
        'primary': HexColor('#0f1b1b'),    # very dark teal
        'primary_light': HexColor('#1a3535'),
        'accent1': HexColor('#c7a264'),    # muted gold
        'accent2': HexColor('#d6be91'),    # light gold
        'neutral1': HexColor('#aeb8b0'),   # sage grey
        'neutral2': HexColor('#bec7bf'),   # light sage
        'neutral3': HexColor('#cfd4ca'),   # pale green-grey
        'text_dark': HexColor('#0f1b1b'),
        'text_light': HexColor('#fbf7ec'),
        'muted': HexColor('#8a7f6d'),
    },
    5: {
        'bg': HexColor('#fbf7ec'),
        'bg_deep': HexColor('#f2ead8'),
        'primary': HexColor('#0f1b1b'),
        'primary_light': HexColor('#1a3535'),
        'accent1': HexColor('#c7a264'),
        'accent2': HexColor('#d6be91'),
        'neutral1': HexColor('#aeb8b0'),
        'neutral2': HexColor('#bec7bf'),
        'neutral3': HexColor('#cfd4ca'),
        'text_dark': HexColor('#0f1b1b'),
        'text_light': HexColor('#fbf7ec'),
        'muted': HexColor('#8a7f6d'),
    },
}

BOOK_CONFIGS = {
    1: {'sub': 'Number, Algebra and Data Handling'},
    2: {'sub': 'Ratio, Proportion and Algebraic Reasoning'},
    3: {'sub': 'Real Numbers, Functions and Geometry'},
    4: {'sub': 'Quadratics, Trigonometry and Statistics'},
    5: {'sub': 'Polynomials, Modelling and Advanced Topics'},
}

# ═══════════════════════════════════════════════════════════
# MATHEMATICAL ILLUSTRATION DRAWING FUNCTIONS
# ═══════════════════════════════════════════════════════════

def draw_coordinate_system(c, cx, cy, size, pal, alpha=0.15):
    """Draw an elegant coordinate system with axes and grid."""
    c.saveState()
    # Grid lines
    c.setStrokeColor(pal['neutral1'])
    c.setLineWidth(0.3)
    step = size / 6
    for i in range(-3, 4):
        c.setLineWidth(0.2 if i != 0 else 0)
        if i != 0:
            c.line(cx + i*step, cy - size/2, cx + i*step, cy + size/2)
            c.line(cx - size/2, cy + i*step, cx + size/2, cy + i*step)
    
    # Axes
    c.setStrokeColor(pal['primary'])
    c.setLineWidth(1.0)
    c.line(cx - size/2, cy, cx + size/2, cy)  # x-axis
    c.line(cx, cy - size/2, cx, cy + size/2)  # y-axis
    
    # Arrow heads
    arrow = 4
    c.line(cx + size/2, cy, cx + size/2 - arrow, cy + arrow/2)
    c.line(cx + size/2, cy, cx + size/2 - arrow, cy - arrow/2)
    c.line(cx, cy + size/2, cx - arrow/2, cy + size/2 - arrow)
    c.line(cx, cy + size/2, cx + arrow/2, cy + size/2 - arrow)
    
    c.restoreState()

def draw_sine_curve(c, cx, cy, width, height, pal, phase=0):
    """Draw an elegant sine wave."""
    c.saveState()
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(1.5)
    path = c.beginPath()
    for i in range(100):
        x = cx - width/2 + (i/99) * width
        y = cy + height/2 * math.sin(2 * math.pi * i/99 * 2 + phase)
        if i == 0:
            path.moveTo(x, y)
        else:
            path.lineTo(x, y)
    c.drawPath(path, fill=0, stroke=1)
    c.restoreState()

def draw_parabola(c, cx, cy, width, height, pal, a=0.01):
    """Draw a parabola y = ax^2."""
    c.saveState()
    c.setStrokeColor(pal['accent2'])
    c.setLineWidth(1.5)
    path = c.beginPath()
    for i in range(100):
        x_norm = (i/99) * 2 - 1  # -1 to 1
        x = cx + x_norm * width/2
        y = cy + a * (x_norm * width/2)**2 - height/3
        if i == 0:
            path.moveTo(x, y)
        else:
            path.lineTo(x, y)
    c.drawPath(path, fill=0, stroke=1)
    c.restoreState()

def draw_circle_geometry(c, cx, cy, r, pal):
    """Draw concentric circles and geometric construction."""
    c.saveState()
    # Outer circle
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(1.0)
    c.circle(cx, cy, r, fill=0, stroke=1)
    # Inner circle
    c.setLineWidth(0.6)
    c.circle(cx, cy, r*0.6, fill=0, stroke=1)
    # Inscribed hexagon
    c.setStrokeColor(pal['primary'])
    c.setLineWidth(0.5)
    path = c.beginPath()
    for i in range(7):
        angle = math.pi/6 + i * math.pi/3
        px = cx + r * 0.8 * math.cos(angle)
        py = cy + r * 0.8 * math.sin(angle)
        if i == 0:
            path.moveTo(px, py)
        else:
            path.lineTo(px, py)
    path.close()
    c.drawPath(path, fill=0, stroke=1)
    # Radial lines
    c.setStrokeColor(pal['neutral2'])
    c.setLineWidth(0.3)
    for i in range(6):
        angle = i * math.pi/3
        c.line(cx, cy, cx + r*math.cos(angle), cy + r*math.sin(angle))
    c.restoreState()

def draw_unit_circle(c, cx, cy, r, pal, angle_deg=60):
    """Draw unit circle with angle indicator."""
    c.saveState()
    angle = math.radians(angle_deg)
    
    # Circle
    c.setStrokeColor(pal['neutral2'])
    c.setLineWidth(0.8)
    c.circle(cx, cy, r, fill=0, stroke=1)
    
    # Axes
    c.setStrokeColor(pal['neutral1'])
    c.setLineWidth(0.4)
    c.line(cx - r*1.3, cy, cx + r*1.3, cy)
    c.line(cx, cy - r*1.3, cx, cy + r*1.3)
    
    # Radius line
    ex = cx + r * math.cos(angle)
    ey = cy + r * math.sin(angle)
    c.setStrokeColor(pal['primary'])
    c.setLineWidth(1.2)
    c.line(cx, cy, ex, ey)
    
    # Projections (dashed)
    c.setDash(2, 2)
    c.setStrokeColor(pal['accent2'])
    c.setLineWidth(0.6)
    c.line(ex, ey, ex, cy)  # vertical (sin)
    c.line(ex, cy, cx, cy)  # horizontal (cos)
    c.setDash()
    
    # Angle arc
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(0.8)
    arc_r = r * 0.25
    # Draw small arc
    path = c.beginPath()
    for i in range(30):
        a = angle * i / 29
        px = cx + arc_r * math.cos(a)
        py = cy + arc_r * math.sin(a)
        if i == 0: path.moveTo(px, py)
        else: path.lineTo(px, py)
    c.drawPath(path, fill=0, stroke=1)
    
    # Point
    c.setFillColor(pal['accent2'])
    c.circle(ex, ey, 2.5, fill=1, stroke=0)
    
    c.restoreState()

def draw_vector_diagram(c, cx, cy, size, pal):
    """Draw elegant vector addition diagram."""
    c.saveState()
    s = size * 0.4
    
    # Vector A
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(1.5)
    ax, ay = cx + s, cy + s*0.3
    c.line(cx, cy, ax, ay)
    # Arrowhead
    angle_a = math.atan2(s*0.3, s)
    _draw_arrow(c, ax, ay, angle_a, 6, pal['accent1'])
    
    # Vector B
    c.setStrokeColor(pal['accent2'])
    bx, by = cx + s*0.4, cy + s*0.9
    c.line(cx, cy, bx, by)
    angle_b = math.atan2(s*0.9, s*0.4)
    _draw_arrow(c, bx, by, angle_b, 6, pal['accent2'])
    
    # Resultant
    c.setStrokeColor(pal['primary'])
    c.setLineWidth(1.8)
    rx, ry = ax + (bx - cx), ay + (by - cy)
    c.line(cx, cy, rx, ry)
    angle_r = math.atan2(ry - cy, rx - cx)
    _draw_arrow(c, rx, ry, angle_r, 7, pal['primary'])
    
    # Dashed parallelogram
    c.setDash(2, 2)
    c.setStrokeColor(pal['neutral2'])
    c.setLineWidth(0.4)
    c.line(ax, ay, rx, ry)
    c.line(bx, by, rx, ry)
    c.setDash()
    
    c.restoreState()

def _draw_arrow(c, x, y, angle, size, color):
    c.saveState()
    c.setFillColor(color)
    c.setStrokeColor(color)
    p = c.beginPath()
    p.moveTo(x, y)
    p.lineTo(x - size*math.cos(angle - 0.4), y - size*math.sin(angle - 0.4))
    p.lineTo(x - size*math.cos(angle + 0.4), y - size*math.sin(angle + 0.4))
    p.close()
    c.drawPath(p, fill=1, stroke=0)
    c.restoreState()

def draw_matrix_grid(c, cx, cy, size, pal):
    """Draw a decorative matrix/grid element."""
    c.saveState()
    n = 3
    cell = size / (n + 1)
    x0 = cx - size/2
    y0 = cy - size/2
    
    # Bracket lines
    c.setStrokeColor(pal['primary'])
    c.setLineWidth(1.5)
    # Left bracket
    c.line(x0 + cell*0.3, y0 + cell*0.3, x0 + cell*0.15, y0 + cell*0.3)
    c.line(x0 + cell*0.15, y0 + cell*0.3, x0 + cell*0.15, y0 + cell*(n+0.7))
    c.line(x0 + cell*0.15, y0 + cell*(n+0.7), x0 + cell*0.3, y0 + cell*(n+0.7))
    # Right bracket
    xr = x0 + cell*(n+0.7)
    c.line(xr - cell*0.3, y0 + cell*0.3, xr - cell*0.15, y0 + cell*0.3)
    c.line(xr - cell*0.15, y0 + cell*0.3, xr - cell*0.15, y0 + cell*(n+0.7))
    c.line(xr - cell*0.15, y0 + cell*(n+0.7), xr - cell*0.3, y0 + cell*(n+0.7))
    
    # Grid values
    values = [['3', '1', '4'], ['1', '5', '9'], ['2', '6', '5']]
    c.setFont('DejaVuSerif', 11)
    for row in range(n):
        for col in range(n):
            x = x0 + cell * (col + 0.8)
            y = y0 + cell * (row + 0.9)
            c.setFillColor(pal['primary'])
            c.drawCentredString(x, y, values[row][col])
    
    c.restoreState()

def draw_triangle(c, cx, cy, size, pal):
    """Draw a triangle with labels."""
    c.saveState()
    # Triangle vertices
    ax, ay = cx - size*0.4, cy - size*0.3
    bx, by = cx + size*0.4, cy - size*0.3
    px, py = cx - size*0.1, cy + size*0.35
    
    # Fill with very light color
    c.setFillColor(Color(pal['neutral3'].red, pal['neutral3'].green, pal['neutral3'].blue, 0.3))
    c.setStrokeColor(pal['primary'])
    c.setLineWidth(1.0)
    p = c.beginPath()
    p.moveTo(ax, ay); p.lineTo(bx, by); p.lineTo(px, py); p.close()
    c.drawPath(p, fill=1, stroke=1)
    
    # Height line (dashed)
    c.setDash(2, 2)
    c.setStrokeColor(pal['accent2'])
    c.setLineWidth(0.6)
    c.line(px, py, px, ay)
    c.setDash()
    
    # Angle arcs
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(0.5)
    # Small right angle at base
    s = 8
    c.line(px - s, ay, px - s, ay + s)
    c.line(px - s, ay + s, px, ay + s)
    
    c.restoreState()

def draw_golden_spiral(c, cx, cy, size, pal):
    """Draw a golden spiral approximation."""
    c.saveState()
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(1.0)
    path = c.beginPath()
    phi = 1.618
    for i in range(200):
        t = i * 0.05
        r = size * 0.05 * math.pow(phi, t / (2*math.pi))
        if r > size * 0.45:
            break
        x = cx + r * math.cos(t)
        y = cy + r * math.sin(t)
        if i == 0:
            path.moveTo(x, y)
        else:
            path.lineTo(x, y)
    c.drawPath(path, fill=0, stroke=1)
    c.restoreState()

def draw_function_graph(c, cx, cy, width, height, pal, func_type='cubic'):
    """Draw a function curve with axes."""
    c.saveState()
    
    # Light axes
    c.setStrokeColor(pal['neutral1'])
    c.setLineWidth(0.4)
    c.line(cx - width/2, cy, cx + width/2, cy)
    c.line(cx, cy - height/2, cx, cy + height/2)
    
    # Function curve
    c.setStrokeColor(pal['accent2'])
    c.setLineWidth(1.5)
    path = c.beginPath()
    for i in range(150):
        t = (i/149) * 4 - 2  # -2 to 2
        x = cx + (t/2) * width/2
        if func_type == 'cubic':
            y = cy + height/2 * (t**3 - 3*t) / 4
        elif func_type == 'exp':
            y = cy + height/3 * (math.exp(t) - 1) / 2
        elif func_type == 'log':
            if t > 0.1:
                y = cy + height/3 * math.log(t+0.1) / 1.5
            else:
                y = cy - height/3
        else:
            y = cy + height/2 * math.sin(t * math.pi)
        
        # Clip to bounds
        y = max(cy - height/2, min(cy + height/2, y))
        if i == 0:
            path.moveTo(x, y)
        else:
            path.lineTo(x, y)
    c.drawPath(path, fill=0, stroke=1)
    
    c.restoreState()

def draw_stat_bars(c, cx, cy, width, height, pal):
    """Draw a small statistical bar chart."""
    c.saveState()
    values = [0.4, 0.7, 0.55, 0.9, 0.65, 0.8]
    n = len(values)
    bar_w = width / (n * 1.8)
    colors = [pal['accent1'], pal['accent2'], pal['primary'], 
              pal['accent1'], pal['accent2'], pal['primary']]
    
    # Baseline
    c.setStrokeColor(pal['neutral1'])
    c.setLineWidth(0.4)
    c.line(cx - width/2, cy - height/2, cx + width/2, cy - height/2)
    
    for i, v in enumerate(values):
        x = cx - width/2 + bar_w * 0.5 + i * bar_w * 1.8
        bh = v * height * 0.8
        c.setFillColor(Color(colors[i].red, colors[i].green, colors[i].blue, 0.6))
        c.setStrokeColor(colors[i])
        c.setLineWidth(0.5)
        c.rect(x, cy - height/2, bar_w, bh, fill=1, stroke=1)
    
    c.restoreState()

def draw_integral_area(c, cx, cy, width, height, pal):
    """Draw area under curve (integral visualization)."""
    c.saveState()
    
    # Axes
    c.setStrokeColor(pal['neutral1'])
    c.setLineWidth(0.4)
    c.line(cx - width/2, cy - height*0.1, cx + width/2, cy - height*0.1)
    c.line(cx - width/2, cy - height/2, cx - width/2, cy + height/2)
    
    # Filled area
    c.setFillColor(Color(pal['accent1'].red, pal['accent1'].green, pal['accent1'].blue, 0.2))
    path = c.beginPath()
    path.moveTo(cx - width*0.3, cy - height*0.1)
    for i in range(60):
        t = i / 59
        x = cx - width*0.3 + t * width * 0.6
        y = cy - height*0.1 + height * 0.5 * math.sin(t * math.pi) * (1 + 0.3*t)
        path.lineTo(x, y)
    path.lineTo(cx + width*0.3, cy - height*0.1)
    path.close()
    c.drawPath(path, fill=1, stroke=0)
    
    # Curve on top
    c.setStrokeColor(pal['accent2'])
    c.setLineWidth(1.5)
    path = c.beginPath()
    for i in range(60):
        t = i / 59
        x = cx - width*0.3 + t * width * 0.6
        y = cy - height*0.1 + height * 0.5 * math.sin(t * math.pi) * (1 + 0.3*t)
        if i == 0: path.moveTo(x, y)
        else: path.lineTo(x, y)
    c.drawPath(path, fill=0, stroke=1)
    
    # Bound lines
    c.setDash(2, 2)
    c.setStrokeColor(pal['primary'])
    c.setLineWidth(0.5)
    c.line(cx - width*0.3, cy - height*0.1, cx - width*0.3, cy + height*0.3)
    c.line(cx + width*0.3, cy - height*0.1, cx + width*0.3, cy + height*0.3)
    c.setDash()
    
    c.restoreState()

# ═══════════════════════════════════════════════════════════
# FRONT COVER
# ═══════════════════════════════════════════════════════════
def make_front_cover(vol, outpath):
    pal = PALETTES[vol]
    cfg = BOOK_CONFIGS[vol]
    c = canvas.Canvas(outpath, pagesize=A4)
    
    # ── Background ──
    c.setFillColor(pal['bg'])
    c.rect(0, 0, W, H, fill=1, stroke=0)
    
    # ── Top decorative band ──
    band_h = 1.2*cm
    c.setFillColor(pal['primary'])
    c.rect(0, H - band_h, W, band_h, fill=1, stroke=0)
    
    # Collection name in band
    c.setFillColor(pal['text_light'])
    c.setFont('DejaVu', 8)
    c.drawString(2*cm, H - band_h + 0.35*cm, 'MERIDIAN')
    c.setFont('DejaVuSerif', 8)
    c.drawRightString(W - 2*cm, H - band_h + 0.35*cm, 'MATHEMATICS')
    
    # ── Main content area ──
    margin = 2.2*cm
    content_w = W - 2*margin
    
    # ── Upper section: Title area ──
    y = H - 5*cm
    
    # "Mathematics" - large elegant title
    c.setFillColor(pal['primary'])
    c.setFont('DejaVuSerif-Bold', 38)
    c.drawCentredString(W/2, y, 'Mathematics')
    
    # Decorative line under title
    y -= 0.8*cm
    line_w = 5*cm
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(0.8)
    c.line(W/2 - line_w, y, W/2 + line_w, y)
    
    # Small diamond at center
    y -= 0.05*cm
    d = 2.5
    c.setFillColor(pal['accent1'])
    p = c.beginPath()
    p.moveTo(W/2, y+d); p.lineTo(W/2+d, y); p.lineTo(W/2, y-d); p.lineTo(W/2-d, y)
    p.close()
    c.drawPath(p, fill=1, stroke=0)
    
    # "Student Coursebook"
    y -= 1.2*cm
    c.setFillColor(pal['muted'])
    c.setFont('DejaVuSerif', 13)
    c.drawCentredString(W/2, y, 'Student Coursebook')
    
    # ── MYP Level ──
    y -= 2.5*cm
    
    # Level in a subtle bordered box
    box_w = 6*cm
    box_h = 1.8*cm
    box_x = W/2 - box_w/2
    box_y = y - box_h/2
    
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(0.8)
    c.rect(box_x, box_y, box_w, box_h, fill=0, stroke=1)
    
    # Inner subtle fill
    c.setFillColor(Color(pal['accent1'].red, pal['accent1'].green, pal['accent1'].blue, 0.08))
    c.rect(box_x, box_y, box_w, box_h, fill=1, stroke=0)
    
    # MYP text
    c.setFillColor(pal['primary'])
    c.setFont('DejaVu-Bold', 22)
    c.drawCentredString(W/2, y - 0.2*cm, f'MYP {vol}')
    
    # Subtitle under MYP
    y -= 1.6*cm
    c.setFillColor(pal['muted'])
    c.setFont('DejaVu', 7.5)
    c.drawCentredString(W/2, y, cfg['sub'])
    
    # ── MATHEMATICAL ILLUSTRATION AREA (center) ──
    ill_y_center = H * 0.38
    ill_height = 7*cm
    ill_width = W - 2*margin
    
    # Light background panel for illustration
    c.setFillColor(Color(pal['neutral3'].red, pal['neutral3'].green, pal['neutral3'].blue, 0.25))
    c.roundRect(margin, ill_y_center - ill_height/2, ill_width, ill_height, 4, fill=1, stroke=0)
    
    # Border
    c.setStrokeColor(Color(pal['neutral2'].red, pal['neutral2'].green, pal['neutral2'].blue, 0.5))
    c.setLineWidth(0.4)
    c.roundRect(margin, ill_y_center - ill_height/2, ill_width, ill_height, 4, fill=0, stroke=1)
    
    # Draw mathematical elements based on MYP level
    if vol == 1:
        # Numbers, basic geometry, coordinates
        draw_coordinate_system(c, W/2 - 4*cm, ill_y_center, 5*cm, pal)
        draw_sine_curve(c, W/2 + 3*cm, ill_y_center + 0.5*cm, 5*cm, 2*cm, pal, 0)
        draw_circle_geometry(c, W/2 + 3*cm, ill_y_center - 1*cm, 1.5*cm, pal)
    elif vol == 2:
        # Ratios, proportions, algebra
        draw_unit_circle(c, W/2 - 3*cm, ill_y_center, 2.2*cm, pal, 55)
        draw_function_graph(c, W/2 + 3*cm, ill_y_center, 5*cm, 3.5*cm, pal, 'cubic')
        draw_triangle(c, W/2, ill_y_center - 1.5*cm, 3*cm, pal)
    elif vol == 3:
        # Functions, geometry, real numbers
        draw_integral_area(c, W/2, ill_y_center + 0.5*cm, 7*cm, 3.5*cm, pal)
        draw_triangle(c, W/2 - 5*cm, ill_y_center - 0.5*cm, 3*cm, pal)
        draw_golden_spiral(c, W/2 + 5*cm, ill_y_center + 0.5*cm, 3*cm, pal)
    elif vol == 4:
        # Quadratics, trigonometry, statistics
        draw_parabola(c, W/2 - 4*cm, ill_y_center, 4*cm, 3*cm, pal, 0.008)
        draw_unit_circle(c, W/2 + 1*cm, ill_y_center + 0.5*cm, 2*cm, pal, 45)
        draw_stat_bars(c, W/2 + 5*cm, ill_y_center - 1*cm, 3*cm, 2.5*cm, pal)
    elif vol == 5:
        # Polynomials, advanced topics
        draw_function_graph(c, W/2 - 4*cm, ill_y_center, 5*cm, 4*cm, pal, 'cubic')
        draw_vector_diagram(c, W/2 + 4*cm, ill_y_center + 0.5*cm, 4*cm, pal)
        draw_matrix_grid(c, W/2 + 4*cm, ill_y_center - 1.5*cm, 2.5*cm, pal)
    
    # ── BOTTOM SECTION ──
    # Author
    y = 3.5*cm
    c.setFillColor(pal['muted'])
    c.setFont('DejaVu', 7)
    c.drawCentredString(W/2, y + 0.8*cm, 'Author')
    
    c.setFillColor(pal['primary'])
    c.setFont('DejaVu-Bold', 11)
    c.drawCentredString(W/2, y - 0.3*cm, 'SADIKOU MOUKODDIM')
    
    # Edition
    y -= 1.5*cm
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(0.4)
    c.line(W/2 - 2.5*cm, y + 0.3*cm, W/2 + 2.5*cm, y + 0.3*cm)
    
    c.setFillColor(pal['muted'])
    c.setFont('DejaVuSerif', 8)
    c.drawCentredString(W/2, y - 0.4*cm, 'First Edition — 2027')
    
    # ── Bottom decorative band ──
    c.setFillColor(pal['primary'])
    c.rect(0, 0, W, 0.8*cm, fill=1, stroke=0)
    
    c.save()
    return outpath

# ═══════════════════════════════════════════════════════════
# BACK COVER
# ═══════════════════════════════════════════════════════════
def make_back_cover(vol, outpath):
    pal = PALETTES[vol]
    cfg = BOOK_CONFIGS[vol]
    c = canvas.Canvas(outpath, pagesize=A4)
    
    # Background
    c.setFillColor(pal['bg'])
    c.rect(0, 0, W, H, fill=1, stroke=0)
    
    margin = 2.2*cm
    px = 3*cm; pw = W - 6*cm
    
    # ── Top decorative band ──
    c.setFillColor(pal['primary'])
    c.rect(0, H - 1.2*cm, W, 1.2*cm, fill=1, stroke=0)
    c.setFillColor(pal['text_light'])
    c.setFont('DejaVu', 8)
    c.drawString(2*cm, H - 1.2*cm + 0.35*cm, 'MERIDIAN')
    c.setFont('DejaVuSerif', 8)
    c.drawRightString(W - 2*cm, H - 1.2*cm + 0.35*cm, 'MATHEMATICS')
    
    # ── Upper area: Collection identity ──
    y = H - 5*cm
    c.setFillColor(pal['primary'])
    c.setFont('DejaVuSerif-Bold', 22)
    c.drawCentredString(W/2, y, 'MERIDIAN Mathematics')
    
    y -= 1*cm
    c.setFillColor(pal['accent1'])
    c.setFont('DejaVuSerif', 11)
    c.drawCentredString(W/2, y, f'MYP {vol}')
    
    y -= 0.6*cm
    c.setFillColor(pal['muted'])
    c.setFont('DejaVu', 8)
    c.drawCentredString(W/2, y, cfg['sub'])
    
    # ── Decorative mathematical illustration (smaller, top right area) ──
    ill_cx = W - 5*cm
    ill_cy = H - 12*cm
    if vol <= 2:
        draw_circle_geometry(c, ill_cx, ill_cy, 2*cm, pal)
    elif vol == 3:
        draw_golden_spiral(c, ill_cx, ill_cy, 2.5*cm, pal)
    elif vol == 4:
        draw_unit_circle(c, ill_cx, ill_cy, 1.8*cm, pal, 30)
    else:
        draw_vector_diagram(c, ill_cx, ill_cy, 3*cm, pal)
    
    # ── Description ──
    y = H - 14*cm
    
    desc = (f'The MERIDIAN Mathematics Student Coursebook for MYP {vol} provides '
            f'comprehensive chapter-by-chapter coverage of the IB Middle Years Programme '
            f'mathematics curriculum. Each chapter presents clear explanations, worked examples, '
            f'and progressively challenging exercises designed to develop deep mathematical '
            f'understanding and problem-solving skills.')
    
    # Word-wrap the description
    from reportlab.lib.utils import simpleSplit
    lines = simpleSplit(desc, 'DejaVuSerif', 9.5, pw)
    c.setFillColor(pal['text_dark'])
    c.setFont('DejaVuSerif', 9.5)
    for line in lines:
        c.drawString(px, y, line)
        y -= 0.4*cm
    
    # ── Features list ──
    y -= 1.5*cm
    c.setFillColor(pal['primary'])
    c.setFont('DejaVu-Bold', 9)
    c.drawString(px, y, 'Key Features')
    
    y -= 0.2*cm
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(0.5)
    c.line(px, y, px + 3*cm, y)
    
    y -= 0.8*cm
    features = [
        'Comprehensive chapter-by-chapter coverage',
        'Clear explanations with worked examples',
        'Progressively challenging exercises',
        'Aligned with IB MYP assessment criteria',
        'Real-world applications and investigations',
    ]
    
    c.setFont('DejaVuSerif', 8.5)
    for feat in features:
        # Small diamond bullet
        d = 1.8
        c.setFillColor(pal['accent1'])
        p = c.beginPath()
        p.moveTo(px + d, y + d); p.lineTo(px + 2*d, y)
        p.lineTo(px + d, y - d); p.lineTo(px, y)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
        
        c.setFillColor(pal['text_dark'])
        c.setFont('DejaVuSerif', 8.5)
        c.drawString(px + 0.8*cm, y - 0.1*cm, feat)
        y -= 0.55*cm
    
    # ── Bottom section: Author & Edition ──
    y = 4*cm
    
    # Thin separator
    c.setStrokeColor(pal['accent1'])
    c.setLineWidth(0.4)
    c.line(W/2 - 4*cm, y + 1.2*cm, W/2 + 4*cm, y + 1.2*cm)
    
    c.setFillColor(pal['muted'])
    c.setFont('DejaVu', 7)
    c.drawCentredString(W/2, y + 0.5*cm, 'Author')
    
    c.setFillColor(pal['primary'])
    c.setFont('DejaVu-Bold', 10)
    c.drawCentredString(W/2, y - 0.3*cm, 'SADIKOU MOUKODDIM')
    
    y -= 1.2*cm
    c.setFillColor(pal['muted'])
    c.setFont('DejaVuSerif', 8)
    c.drawCentredString(W/2, y, 'First Edition — 2027')
    
    # Bottom band
    c.setFillColor(pal['primary'])
    c.rect(0, 0, W, 0.8*cm, fill=1, stroke=0)
    
    c.save()
    return outpath

# ═══════════════════════════════════════════════════════════
# ASSEMBLE PDFs
# ═══════════════════════════════════════════════════════════
def rebuild_pdf(vol):
    """Replace front cover (page 0) and back cover (last page) only."""
    orig_path = os.path.join(REPO, f'MERIDIAN_Mathematics_MYP{vol}_2027.pdf')
    temp_cover = os.path.join(REPO, f'production/temp_cover_{vol}.pdf')
    temp_back = os.path.join(REPO, f'production/temp_back_{vol}.pdf')
    
    # Generate new covers
    make_front_cover(vol, temp_cover)
    make_back_cover(vol, temp_back)
    
    # Open current PDF
    pdf = pikepdf.open(orig_path)
    n = len(pdf.pages)
    
    # Replace page 0 (front cover) and page n-1 (back cover)
    new_cover = pikepdf.open(temp_cover)
    new_back = pikepdf.open(temp_back)
    
    # Remove old cover and back, insert new ones
    # Strategy: build new PDF
    result = pikepdf.new()
    
    # New front cover
    for p in new_cover.pages:
        result.pages.append(p)
    
    # Keep everything from page 1 to n-2 (ack + all originals)
    for i in range(1, n - 1):
        result.pages.append(pdf.pages[i])
    
    # New back cover
    for p in new_back.pages:
        result.pages.append(p)
    
    # Save
    result.save(orig_path)
    
    # Cleanup
    os.remove(temp_cover)
    os.remove(temp_back)
    
    print(f"MYP{vol}: {n} → {len(result.pages)} pages (covers replaced) ✅")

print("=" * 60)
print("PREMIUM COVER REDESIGN — All 5 MERIDIAN PDFs")
print("=" * 60)
for vol in range(1, 6):
    rebuild_pdf(vol)

print("\n✅ All 5 covers redesigned with matching color palettes")
