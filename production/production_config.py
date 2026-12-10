"""
MERIDIAN Mathematics - 2027 Edition Production Configuration
"""

# Book configuration
BOOKS = {
    'MYP1': {
        'title': 'MERIDIAN Mathematics',
        'subtitle': 'MYP Year 1',
        'original_pdf': 'MYP-Mathematics-1-Student-Coursebook.pdf',
        'chapters': 10,
        'pages': 240
    },
    'MYP2': {
        'title': 'MERIDIAN Mathematics',
        'subtitle': 'MYP Year 2',
        'original_pdf': 'MYP-Mathematics-2-Student-Coursebook.pdf',
        'chapters': 11,
        'pages': 260
    },
    'MYP3': {
        'title': 'MERIDIAN Mathematics',
        'subtitle': 'MYP Year 3',
        'original_pdf': 'MYP-Mathematics-3-Student-Coursebook.pdf',
        'chapters': 10,
        'pages': 274
    },
    'MYP4': {
        'title': 'MERIDIAN Mathematics',
        'subtitle': 'MYP Year 4',
        'original_pdf': 'MYP_Mathematics_4_Student_Coursebook.pdf',
        'chapters': 13,
        'pages': 458
    },
    'MYP5': {
        'title': 'MERIDIAN Mathematics',
        'subtitle': 'MYP Year 5',
        'original_pdf': 'MYP_Mathematics_5_Student_Coursebook.pdf',
        'chapters': 12,
        'pages': 340
    }
}

# Design specifications
DESIGN = {
    'primary_color': '#0d3b3e',  # Dark teal
    'accent_color': '#c9a961',   # Gold/amber
    'text_color': '#1a1a1a',
    'header_font': 'Helvetica-Bold',
    'body_font': 'Helvetica',
    'math_font': 'Helvetica-Oblique'
}

# Exercise targets per criterion
EXERCISE_TARGETS = {
    'A': 12,  # Knowing and Understanding
    'B': 11,  # Investigating Patterns
    'C': 11,  # Communicating
    'D': 11   # Applying Mathematics in Real-Life Contexts
}

print("Production configuration loaded")
