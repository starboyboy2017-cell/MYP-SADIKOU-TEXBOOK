#!/usr/bin/env python3
"""
MERIDIAN Mathematics 2027 — Complete PDF Book Builder
Builds all 5 MYP books with exercises, diagrams, acknowledgements
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, black, white, Color
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
import os, textwrap, math

OUTPUT_DIR = '/home/user/MYP-SADIKOU-TEXBOOK/production/final'
DIAGRAM_DIR = '/home/user/MYP-SADIKOU-TEXBOOK/production/diagrams'
os.makedirs(OUTPUT_DIR, exist_ok=True)

PRIMARY = HexColor('#0d3b3e')
ACCENT = HexColor('#c9a961')
TEXT = HexColor('#1a1a1a')
LIGHT = HexColor('#f5f5f0')
GRAY = HexColor('#888888')

W, H = A4
MARGIN = 2.2 * cm

class BookBuilder:
    def __init__(self, pdf_path, volume, year=2027):
        self.pdf_path = pdf_path
        self.volume = volume
        self.year = year
        self.c = canvas.Canvas(pdf_path, pagesize=A4)
        self.page_num = 0
        self.setup_styles()
        
    def setup_styles(self):
        self.styles = getSampleStyleSheet()
        self.title_style = ParagraphStyle('Title', fontName='Helvetica-Bold', fontSize=22, textColor=PRIMARY, spaceAfter=6)
        self.section_style = ParagraphStyle('Section', fontName='Helvetica-Bold', fontSize=13, textColor=ACCENT, spaceAfter=6, spaceBefore=10)
        self.criterion_style = ParagraphStyle('Criterion', fontName='Helvetica-Bold', fontSize=11, textColor=PRIMARY, spaceAfter=4, spaceBefore=8)
        self.exercise_style = ParagraphStyle('Exercise', fontName='Helvetica', fontSize=10, textColor=TEXT, spaceAfter=4, leading=13)
        self.answer_style = ParagraphStyle('Answer', fontName='Helvetica-Oblique', fontSize=8, textColor=GRAY, leftIndent=15, spaceAfter=6)
        self.body_style = ParagraphStyle('Body', fontName='Helvetica', fontSize=10, textColor=TEXT, leading=14, spaceAfter=6)
        self.small_style = ParagraphStyle('Small', fontName='Helvetica', fontSize=8, textColor=GRAY, leading=10)
        
    def new_page(self):
        self.c.showPage()
        self.page_num += 1
        
    def header_footer(self, chapter_title=''):
        """Draw header and footer on content pages"""
        # Header bar
        self.c.setFillColor(PRIMARY)
        self.c.rect(0, H - 1.2*cm, W, 1.2*cm, fill=1, stroke=0)
        self.c.setFillColor(white)
        self.c.setFont('Helvetica-Bold', 8)
        self.c.drawString(MARGIN, H - 0.9*cm, f'MERIDIAN Mathematics · MYP {self.volume}')
        if chapter_title:
            self.c.drawCentredString(W/2, H - 0.9*cm, chapter_title[:40])
        self.c.drawRightString(W - MARGIN, H - 0.9*cm, f'2027 Edition')
        
        # Footer
        self.c.setFillColor(GRAY)
        self.c.setFont('Helvetica', 7)
        self.c.drawCentredString(W/2, 0.7*cm, f'— {self.page_num} —')
        self.c.line(MARGIN, 1.1*cm, W - MARGIN, 1.1*cm)
        
    def draw_cover(self, subtitle, tagline):
        """Draw cover page"""
        c = self.c
        # Background
        c.setFillColor(PRIMARY)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        
        # Top text
        c.setFillColor(white)
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, H - 2.5*cm, 'MIDDLE YEARS PROGRAMME')
        c.drawString(MARGIN, H - 3*cm, f'YEAR {self.volume} · MATHEMATICS')
        c.drawRightString(W - MARGIN, H - 2.5*cm, f'{self.year} EDITION')
        
        # MERIDIAN title
        c.setFillColor(white)
        c.setFont('Helvetica-Bold', 44)
        c.drawString(MARGIN, H/2 + 2.5*cm, 'MERIDIAN')
        
        c.setFont('Helvetica', 32)
        c.drawString(MARGIN, H/2 + 1*cm, 'Mathematics')
        
        # Volume number in gold
        c.setFillColor(ACCENT)
        c.setFont('Helvetica-Bold', 80)
        c.drawString(MARGIN, H/2 - 2.5*cm, str(self.volume))
        
        # Subtitle
        c.setFillColor(white)
        c.setFont('Helvetica', 13)
        c.drawString(6.5*cm, H/2 - 1.8*cm, 'Student Coursebook')
        
        # Gold line
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.5)
        c.line(MARGIN, H/2 - 2.8*cm, 8*cm, H/2 - 2.8*cm)
        
        # Tagline
        c.setFont('Helvetica-Oblique', 10)
        c.setFillColor(HexColor('#cccccc'))
        lines = textwrap.wrap(tagline, 55)
        y = H/2 - 3.5*cm
        for line in lines:
            c.drawString(MARGIN, y, line)
            y -= 0.4*cm
        
        # Bottom content
        c.setFillColor(white)
        c.setFont('Helvetica', 8)
        c.line(MARGIN, 4.5*cm, W - MARGIN, 4.5*cm)
        c.drawString(MARGIN, 3.8*cm, 'SADIKOU Moukoddim')
        c.setFont('Helvetica', 7)
        c.drawString(MARGIN, 3.3*cm, 'HEAD OF MATHEMATICS DEPARTMENT | MATHEMATICS TEACHER | CATEGORY 1')
        
        # Gold geometric decoration
        c.setStrokeColor(ACCENT)
        c.setLineWidth(0.8)
        cx, cy = W - 4*cm, 4*cm
        for r in [2, 3.5, 5, 6.5]:
            c.circle(cx, cy, r*cm, stroke=1, fill=0)
        # Add some dots
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            x = cx + 5*cm * math.cos(rad)
            y = cy + 5*cm * math.sin(rad)
            c.circle(x, y, 0.08*cm, stroke=0, fill=1)
        
        self.new_page()
        
    def draw_title_page(self, subtitle):
        """Draw title page"""
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, H - 2*cm, 'M Y P  M A T H E M A T I C S')
        c.drawString(MARGIN, H - 2.5*cm, f'Y E A R  {self.volume}')
        c.drawRightString(W - MARGIN, H - 2*cm, f'S T U D E N T  C O U R S E B O O K')
        c.drawRightString(W - MARGIN, H - 2.5*cm, f'{self.year}  E D I T I O N  ·  {self.year}')
        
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
        c.drawString(MARGIN, H/2 - 4.2*cm, f'An inquiry-led course built around the concepts,')
        c.drawString(MARGIN, H/2 - 4.7*cm, f'contexts and assessment criteria of the Middle Years Programme.')
        
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(MARGIN, 4*cm, 'SADIKOU Moukoddim')
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, 3.5*cm, 'HEAD OF MATHEMATICS DEPARTMENT |')
        c.drawString(MARGIN, 3.1*cm, 'MATHEMATICS TEACHER | CATEGORY 1')
        
        c.setFont('Helvetica', 8)
        c.drawRightString(W - MARGIN, 3.5*cm, f'MERIDIAN Mathematics')
        c.drawRightString(W - MARGIN, 3.1*cm, f'Volume {self.volume} of 5')
        
        self.new_page()
        
    def draw_copyright_page(self):
        """Draw copyright and publication page"""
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
            'All rights reserved. No part of this publication may be reproduced,',
            'stored in a retrieval system, or transmitted in any form or by any means—',
            'electronic, mechanical, photocopying, recording or otherwise—without prior',
            'written permission from the author, except for brief quotations in reviews',
            'and for classroom use by the purchasing teacher.',
            '',
            'Author and publisher: SADIKOU Moukoddim',
            'Head of Mathematics Department | Mathematics Teacher | Category 1',
            '',
            f'First published {self.year}',
            f'MERIDIAN Mathematics is a five-volume coursebook series',
            'for the IB Middle Years Programme.',
            '',
            'ISBN: [To be assigned]',
            '',
            'Printed and bound electronically.',
            'Cover and interior design: MERIDIAN Mathematics production pipeline.',
            '',
            'The author asserts the moral right to be identified as the author',
            'of this work.',
        ]
        
        for line in lines:
            c.drawString(MARGIN, y, line)
            y -= 0.45*cm
        
        self.new_page()
        
    def draw_acknowledgements(self):
        """Draw acknowledgements page"""
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        
        # Header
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
        
    def draw_contents_page(self, chapters):
        """Draw table of contents"""
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica-Bold', 20)
        c.drawString(MARGIN, H - 2*cm, 'Contents')
        
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.5)
        c.line(MARGIN, H - 2.4*cm, 5*cm, H - 2.4*cm)
        
        c.setFont('Helvetica-Bold', 10)
        c.setFillColor(ACCENT)
        c.drawString(MARGIN, H - 3.2*cm, 'FRONT MATTER')
        c.setFont('Helvetica', 9)
        c.setFillColor(TEXT)
        items = ['How to use this coursebook', 'The MYP framework', 'Assessment criteria', 'Course map', 'Notation and conventions']
        y = H - 3.7*cm
        for item in items:
            c.drawString(MARGIN + 0.5*cm, y, item)
            y -= 0.4*cm
        
        y -= 0.3*cm
        c.setFont('Helvetica-Bold', 10)
        c.setFillColor(ACCENT)
        c.drawString(MARGIN, y, 'CHAPTERS')
        y -= 0.5*cm
        
        c.setFont('Helvetica', 9)
        c.setFillColor(TEXT)
        for ch_num, ch_data in sorted(chapters.items()):
            title = ch_data['title']
            c.drawString(MARGIN + 0.5*cm, y, f'{ch_num}.  {title}')
            y -= 0.4*cm
        
        y -= 0.3*cm
        c.setFont('Helvetica-Bold', 10)
        c.setFillColor(ACCENT)
        c.drawString(MARGIN, y, 'REFERENCE')
        c.setFont('Helvetica', 9)
        c.setFillColor(TEXT)
        y -= 0.4*cm
        for item in ['Answers', 'Glossary', 'Index']:
            c.drawString(MARGIN + 0.5*cm, y, item)
            y -= 0.4*cm
        
        self.new_page()
        
    def draw_chapter_opener(self, ch_num, title, global_context, key_concepts):
        """Draw chapter opening page"""
        c = self.c
        c.setFillColor(PRIMARY)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        
        # Top
        c.setFillColor(white)
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, H - 2*cm, f'MERIDIAN Mathematics · MYP {self.volume}')
        c.drawRightString(W - MARGIN, H - 2*cm, '2027 Edition')
        
        # Chapter number
        c.setFillColor(ACCENT)
        c.setFont('Helvetica-Bold', 72)
        c.drawString(MARGIN, H/2 + 1*cm, str(ch_num))
        
        # Title
        c.setFillColor(white)
        c.setFont('Helvetica-Bold', 20)
        c.drawString(MARGIN, H/2 - 1*cm, title)
        
        # Concepts
        c.setFont('Helvetica', 10)
        c.setFillColor(HexColor('#aaaaaa'))
        c.drawString(MARGIN, H/2 - 2*cm, f'Key concepts: {key_concepts}')
        c.drawString(MARGIN, H/2 - 2.5*cm, f'Global context: {global_context}')
        
        # Gold line
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1)
        c.line(MARGIN, H/2 - 3*cm, 10*cm, H/2 - 3*cm)
        
        # Bottom
        c.setFillColor(white)
        c.setFont('Helvetica', 8)
        c.drawString(MARGIN, 2*cm, f'Chapter {ch_num} of {len(MYP1_CHAPTERS)}')
        
        self.new_page()
        
    def draw_criterion_header(self, criterion, page_y):
        """Draw criterion section header"""
        c = self.c
        names = {
            'A': 'CRITERION A — KNOWING AND UNDERSTANDING',
            'B': 'CRITERION B — INVESTIGATING PATTERNS',
            'C': 'CRITERION C — COMMUNICATING',
            'D': 'CRITERION D — APPLYING MATHEMATICS IN REAL-LIFE CONTEXTS'
        }
        descriptions = {
            'A': 'Demonstrate knowledge of mathematical facts, concepts and procedures.',
            'B': 'Identify patterns, formulate conjectures and test mathematical relationships.',
            'C': 'Communicate mathematical reasoning clearly using appropriate notation.',
            'D': 'Apply mathematics to solve problems in real-world contexts.'
        }
        
        # Header bar
        c.setFillColor(PRIMARY)
        c.rect(MARGIN, page_y - 0.1*cm, W - 2*MARGIN, 0.9*cm, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont('Helvetica-Bold', 10)
        c.drawString(MARGIN + 0.2*cm, page_y + 0.35*cm, names[criterion])
        
        # Description
        c.setFillColor(ACCENT)
        c.setFont('Helvetica-Oblique', 8)
        c.drawString(MARGIN + 0.2*cm, page_y - 0.4*cm, descriptions[criterion])
        
        return page_y - 0.8*cm
        
    def draw_exercise(self, ex_num, question, answer, page_y, max_page_y):
        """Draw a single exercise"""
        c = self.c
        if page_y < 3*cm:
            return page_y  # Signal need for new page
            
        # Exercise number
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica-Bold', 10)
        c.drawString(MARGIN, page_y, f'{ex_num}.')
        
        # Question text with wrapping
        c.setFillColor(TEXT)
        c.setFont('Helvetica', 9.5)
        lines = textwrap.wrap(question, width=72)
        y = page_y
        for line in lines:
            c.drawString(MARGIN + 0.7*cm, y, line)
            y -= 0.38*cm
            if y < 2.5*cm:
                break
        
        # Answer
        c.setFillColor(GRAY)
        c.setFont('Helvetica-Oblique', 7.5)
        ans_lines = textwrap.wrap(f'Answer: {answer}', width=68)
        for line in ans_lines:
            c.drawString(MARGIN + 1.2*cm, y - 0.1*cm, line)
            y -= 0.3*cm
        
        return y - 0.3*cm
        
    def build_chapter(self, ch_num, chapter_data):
        """Build a complete chapter"""
        title = chapter_data['title']
        
        # Chapter opener
        self.draw_chapter_opener(ch_num, title, 
            'Identities and relationships', 'Form, Quantity, Representation')
        
        # Learning intentions
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        self.header_footer(title)
        
        c.setFillColor(PRIMARY)
        c.setFont('Helvetica-Bold', 14)
        c.drawString(MARGIN, H - 2.5*cm, 'Learning Intentions')
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1)
        c.line(MARGIN, H - 2.9*cm, 6*cm, H - 2.9*cm)
        
        c.setFillColor(TEXT)
        c.setFont('Helvetica', 10)
        y = H - 3.5*cm
        
        intentions = [
            '• Understand the key mathematical concepts of this chapter',
            '• Apply procedures accurately and efficiently',
            '• Investigate patterns and formulate generalisations',
            '• Communicate mathematical reasoning clearly',
            '• Apply mathematics to real-world situations'
        ]
        for item in intentions:
            c.drawString(MARGIN + 0.3*cm, y, item)
            y -= 0.5*cm
        
        y -= 0.5*cm
        c.setFont('Helvetica-Bold', 10)
        c.setFillColor(PRIMARY)
        c.drawString(MARGIN, y, 'Success Criteria')
        y -= 0.5*cm
        c.setFont('Helvetica', 9)
        c.setFillColor(TEXT)
        criteria = [
            'I can classify numbers into the correct families.',
            'I can perform calculations accurately using appropriate methods.',
            'I can identify patterns and explain why they occur.',
            'I can present solutions with clear working and correct notation.',
            'I can solve problems in real-world contexts.'
        ]
        for item in criteria:
            c.drawString(MARGIN + 0.3*cm, y, item)
            y -= 0.45*cm
        
        self.new_page()
        
        # Exercise sections by criterion
        for criterion in ['A', 'B', 'C', 'D']:
            exercises = chapter_data.get(criterion, [])
            if not exercises:
                continue
                
            # New page for each criterion section
            c.setFillColor(white)
            c.rect(0, 0, W, H, fill=1, stroke=0)
            self.header_footer(title)
            
            y = H - 2.5*cm
            y = self.draw_criterion_header(criterion, y)
            y -= 0.5*cm
            
            for i, ex in enumerate(exercises):
                y = self.draw_exercise(i+1, ex['q'], ex['a'], y, H - 2*cm)
                if y < 2.5*cm:
                    # New page
                    c.setFillColor(white)
                    c.rect(0, 0, W, H, fill=1, stroke=0)
                    self.header_footer(title)
                    y = H - 2*cm
                    # Continue criterion header (compact)
                    c.setFillColor(ACCENT)
                    c.setFont('Helvetica-Bold', 9)
                    c.drawString(MARGIN, y, f'Criterion {criterion} (continued)')
                    y -= 0.6*cm
            
            self.new_page()
    
    def save(self):
        self.c.save()
        print(f"Saved: {self.pdf_path} ({self.page_num} pages)")


# ============================================================
# IMPORT EXERCISE DATA
# ============================================================
import sys
sys.path.insert(0, '/home/user/MYP-SADIKOU-TEXBOOK/production')
from build_myp1 import MYP1_CHAPTERS

# ============================================================
# BUILD MYP 1
# ============================================================
print("\n=== Building MYP Mathematics 1 — 2027 Edition ===")
builder = BookBuilder(
    os.path.join(OUTPUT_DIR, 'MERIDIAN_Mathematics_MYP1_2027.pdf'),
    volume=1, year=2027
)

# Cover
builder.draw_cover('Student Coursebook', 
    'A concept-driven inquiry course in number, proportion, algebra, shape and data.')

# Title page
builder.draw_title_page('Student Coursebook')

# Copyright
builder.draw_copyright_page()

# Acknowledgements
builder.draw_acknowledgements()

# Contents
builder.draw_contents_page(MYP1_CHAPTERS)

# Build all chapters
for ch_num in sorted(MYP1_CHAPTERS.keys()):
    print(f"  Building Chapter {ch_num}...")
    builder.build_chapter(ch_num, MYP1_CHAPTERS[ch_num])

builder.save()
print("MYP 1 complete!")
