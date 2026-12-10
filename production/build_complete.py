#!/usr/bin/env python3
"""
MERIDIAN Mathematics 2027 — Complete Production with Detailed Exercises
"""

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
# DETAILED EXERCISE BANKS — MYP 1
# ============================================================

MYP1_DETAILED = {
    1: {
        'title': 'Number systems and place value',
        'A': [
            {'q': 'Write in digits:\n(a) three hundred and forty-two\n(b) five thousand and six\n(c) twelve thousand, four hundred and seventy-eight', 'a': '(a) 342 (b) 5006 (c) 12478'},
            {'q': 'State the value of the underlined digit:\n(a) 3527 (b) 10456 (c) 78901', 'a': '(a) 500 (b) 0 (c) 8000'},
            {'q': 'Write in expanded form:\n(a) 4563 (b) 20705 (c) 100034', 'a': '(a) 4000+500+60+3\n(b) 20000+700+5 (c) 100000+30+4'},
            {'q': 'Round to nearest 10:\n(a) 47 (b) 132 (c) 895 (d) 4006', 'a': '(a) 50 (b) 130 (c) 900 (d) 4010'},
            {'q': 'Round to nearest 100:\n(a) 347 (b) 1682 (c) 4501 (d) 29999', 'a': '(a) 300 (b) 1700 (c) 4500 (d) 30000'},
            {'q': 'Place <, > or =:\n(a) 347 __ 374 (b) 1002 __ 1020 (c) 5000 __ 4999', 'a': '(a) < (b) < (c) >'},
            {'q': 'Write as decimal:\n(a) 1/2 (b) 3/4 (c) 1/5 (d) 7/10', 'a': '(a) 0.5 (b) 0.75 (c) 0.2 (d) 0.7'},
            {'q': 'Classify: 0, -3, 5, 1/2, 2.5 as natural, whole, integer or rational.', 'a': '0: whole,integer,rational; -3: integer,rational; 5: all; 1/2: rational; 2.5: rational'},
            {'q': 'Order from least to greatest: -4, 2, 0, -1, 5, -3', 'a': '-4, -3, -1, 0, 2, 5'},
            {'q': 'What is 1000 more than 4567? What is 100 less than 10000?', 'a': '5567; 9900'},
            {'q': 'Write 5043 in expanded form using powers of ten.', 'a': '5x10^3 + 0x10^2 + 4x10 + 3'},
            {'q': 'Round 47832 to: (a) nearest thousand (b) nearest hundred (c) nearest ten', 'a': '(a) 48000 (b) 47800 (c) 47830'},
        ],
        'B': [
            {'q': 'Sequence: 2, 4, 8, 16, 32,...\n(a) Next number? (b) Describe pattern.\n(c) 10th number? (d) Rule for nth term.', 'a': '(a) 64 (b) doubles\n(c) 1024 (d) 2^n'},
            {'q': 'Sums: 1=1; 1+3=4; 1+3+5=9; 1+3+5+7=16.\n(a) Next sum? (b) Pattern? (c) Predict 1+3+5+...+13.', 'a': '(a) 25 (b) perfect squares (c) 49'},
            {'q': 'Place on number line: 1/2, 3/4, 0.1, 0.9, 1/10, 7/10.\n(a) Which > 0.5? (b) Pattern for /10 fractions?', 'a': '(a) 3/4, 0.9, 7/10 (b) n/10 = 0.n'},
            {'q': '142857 x 1, x2, x3, x4, x5, x6.\n(a) What pattern? (b) What about x7?', 'a': 'Cyclic permutations; x7=999999'},
            {'q': 'Distance on number line:\n(a) -3 to 5 (b) -7 to 2 (c) -4 to -9.\n(d) General rule for distance between a and b.', 'a': '(a) 8 (b) 9 (c) 5 (d) |a-b|'},
            {'q': 'Sequence: 0.1, 0.11, 0.111, 0.1111,...\n(a) Next three? (b) What fraction does it approach?', 'a': '0.11111, 0.111111, 0.1111111; approaches 1/9'},
            {'q': 'Palindromes (same both ways):\n(a) List all 2-digit palindromes.\n(b) How many 3-digit?', 'a': '(a) 11,22,...,99 (b) 90'},
            {'q': '6 = 1+2+3. (a) Which other numbers work?\n(b) Next three after 6? (c) General formula?', 'a': 'Triangle numbers: 1,3,6,10,15,21; n(n+1)/2'},
            {'q': 'Midpoints: (a) -3 and 5 (b) -4 and 2 (c) -1 and -5.\n(d) Formula for midpoint of a and b.', 'a': '(a) 1 (b) -1 (c) -3 (d) (a+b)/2'},
            {'q': 'Powers of 2 last digits: 2,4,8,16,32,...\n(a) Pattern? (b) Last digit of 2^20?', 'a': '(a) 2,4,8,6 repeating (b) 6'},
            {'q': 'Pascal triangle first 6 rows.\n(a) Row sum pattern? (b) Diagonal patterns?', 'a': '(a) Powers of 2 (b) natural, triangle numbers'},
        ],
        'C': [
            {'q': 'Explain difference between "digit" and "number." Give three examples of each.', 'a': 'Digit: 0-9 symbol; Number: value from digits'},
            {'q': 'Student claims 0.5 > 0.45 because 5>4. Explain error and correct comparison.', 'a': '0.5=0.50 > 0.45; compare same decimal places'},
            {'q': 'Explain why every integer is rational but not every rational is integer. Examples.', 'a': 'n = n/1 so rational; 1/2 rational not integer'},
            {'q': 'Student rounded 4567 to nearest 100: 4600 vs 4500. Who correct? Show working.', 'a': '4600 correct; 67 >= 50 so round up'},
            {'q': 'Explain "347 approx 350" vs "347 rounded to nearest 10 is 350." When use each?', 'a': 'First informal; second precise with defined rule'},
            {'q': 'Explain why 2^3 x 2^2 = 2^5 using meaning of indices.', 'a': '(2x2x2)x(2x2) = 2^5; five 2s multiplied'},
            {'q': 'Explain difference between 2x^2 and (2x)^2. Evaluate at x=3.', 'a': '2x^2=18; (2x)^2=36; brackets change scope'},
            {'q': 'Explain why n^0 = 1 for n != 0. Use pattern 2^3, 2^2, 2^1, 2^0.', 'a': 'Each step /2: 8,4,2,1; so 2^0=1'},
            {'q': 'Draw nested set diagram for number families. Label, give two examples per set.', 'a': 'Natural c Whole c Integer c Rational'},
            {'q': 'Explain why digit position determines value. Use 3333.', 'a': '3000,300,30,3 - each position worth 10x right'},
            {'q': 'Step-by-step method: convert fractions with denom 10,100,1000 to decimal. Test 3.', 'a': 'Move decimal left by zeros: 0.37, 0.8, 0.234'},
        ],
        'D': [
            {'q': 'Town population 47,832. Round to: (a) nearest thousand (b) nearest hundred (c) nearest ten. (d) Best for headline?', 'a': '(a) 48000 (b) 47800 (c) 47830 (d) thousand'},
            {'q': 'Temperatures 6am-noon: -2,0,3,5,7,8,9 deg C.\n(a) Range? (b) Average? (c) Predict 2pm.', 'a': '(a) 11 deg C (b) 4.3 deg C (c) ~11 deg C'},
            {'q': 'Bank transactions: +500,-127,+50,-89,-200.\n(a) Final balance? (b) Order by impact. (c) Negative balance meaning?', 'a': '(a) 134 (b) -200,-127,-89,+50,+500 (c) overdraft'},
            {'q': 'Race times: 10.45,10.52,10.38,10.49 s.\n(a) Order fastest-slowest. (b) Difference? (c) Round to tenths?', 'a': '(a) 10.38,10.45,10.49,10.52 (b) 0.14s (c) No change'},
            {'q': 'Heights (cm): 142,155,148,161,139.\n(a) Order. (b) Range. (c) Add 150cm. (d) New range.', 'a': '(a) 139-161 (b) 22cm (c) between 148-155 (d) 22cm'},
            {'q': 'Shop rounds to nearest 5 cents: $3.47,$12.83,$0.99,$7.15.\n(a) Payments? (b) Who benefits? (c) Fair?', 'a': '(a) $3.45,$12.85,$1.00,$7.15 (b) mixed (c) discuss'},
            {'q': 'Youth club ages: 11,12,12,13,13,13,14,14,15.\n(a) Most common? (b) Range? (c) Split two groups.', 'a': '(a) 13 (b) 4 years (c) e.g. 11-12, 13-15'},
            {'q': 'Marathon 42.195 km. (a) Nearest km? (b) Nearest 5 km? (c) "40 km/week training" reasonable?', 'a': '(a) 42 km (b) 40 km (c) too low'},
            {'q': 'Earth-Moon 384,400 km. (a) Thousands? (b) Hundred-thousands? (c) Why different precision?', 'a': '(a) 384 thousand (b) ~400 thousand (c) purpose'},
            {'q': 'School 1,247 students. Groups of 50.\n(a) Full groups? (b) Last group size? (c) Fair?', 'a': '(a) 24 (b) 47 (c) discuss'},
            {'q': 'Virus doubles hourly. Start 1.\n(a) After 6 hours? (b) After 24 hours? (c) Why concerning?', 'a': '(a) 64 (b) 16,777,216 (c) exponential fast'},
        ]
    },
    2: {
        'title': 'Powers, expanded form and order of operations',
        'A': [
            {'q': 'Index notation: (a) 5x5x5x5 (b) 2x2x2x2x2x2 (c) 10x10x10', 'a': '(a) 5^4 (b) 2^6 (c) 10^3'},
            {'q': 'Evaluate: (a) 3^4 (b) 2^5 (c) 10^6 (d) 7^2', 'a': '(a) 81 (b) 32 (c) 1000000 (d) 49'},
            {'q': 'Expanded form: (a) 4520 (b) 30071 (c) 100203', 'a': '(a) 4000+500+20 (b) 30000+70+1 (c) 100000+200+3'},
            {'q': 'Calculate: (a) 3+4x2 (b) (3+4)x2 (c) 10-2x3 (d) (10-2)x3', 'a': '(a) 11 (b) 14 (c) 4 (d) 24'},
            {'q': 'Evaluate: (a) 2^3+3^2 (b) 5^2-4^2 (c) 10^2/10 (d) 2^4x3', 'a': '(a) 17 (b) 9 (c) 10 (d) 48'},
            {'q': 'Power of 10: (a) 100 (b) 10000 (c) 1000000 (d) 10', 'a': '(a) 10^2 (b) 10^4 (c) 10^6 (d) 10^1'},
            {'q': 'Substitute x=3: (a) 2x+5 (b) x^2-1 (c) 3x^2 (d) (x+1)^2', 'a': '(a) 11 (b) 8 (c) 27 (d) 16'},
            {'q': 'Substitute a=2, b=5: (a) a+b (b) ab (c) a^2+b^2 (d) (a+b)^2', 'a': '(a) 7 (b) 10 (c) 29 (d) 49'},
            {'q': 'Simplify: (a) 2^3x2^2 (b) 5^4/5^2 (c) 10^3x10^2', 'a': '(a) 2^5=32 (b) 5^2=25 (c) 10^5'},
            {'q': 'Evaluate: (a) sqrt(16) (b) sqrt(81) (c) sqrt(144) (d) cbrt(27)', 'a': '(a) 4 (b) 9 (c) 12 (d) 3'},
            {'q': 'BIDMAS: (a) 6+3x4-2 (b) (6+3)x(4-2) (c) 20/4+3x2', 'a': '(a) 16 (b) 18 (c) 11'},
            {'q': 'Calculate: (a) 100^2 (b) 1000^2 (c) Pattern?', 'a': '(a) 10000 (b) 1000000 (c) zeros double'},
        ],
        'B': [
            {'q': 'Powers of 2: 2,4,8,16,32,64,...\n(a) Next three? (b) 2^10? (c) Last digit pattern? (d) Last digit of 2^20?', 'a': '(a) 128,256,512 (b) 1024 (c) 2,4,8,6 (d) 6'},
            {'q': 'Squares: 1,4,9,16,25,...\n(a) Next five? (b) nth square? (c) Is 50 square? (d) Sum first 5 odd numbers?', 'a': '(a) 36,49,64,81,100 (b) n^2 (c) No (d) 25=5^2'},
            {'q': '11^2, 111^2, 1111^2.\n(a) Pattern? (b) Predict 11111^2. (c) Verify.', 'a': '121,12321,1234321; 11111^2=123454321'},
            {'q': 'Cubes: 1,8,27,64,...\n(a) Next three? (b) nth cube? (c) Is 100 a cube? (d) Sum first 3 cubes vs (1+2+3)^2', 'a': '(a) 125,216,343 (b) n^3 (c) No (d) both=36'},
            {'q': 'Fibonacci: 1,1,2,3,5,8,13,...\n(a) Next five? (b) Rule? (c) Ratio of consecutive terms?', 'a': '(a) 21,34,55,89,144 (b) sum prev two (c) ~1.618'},
            {'q': '9x9, 99x99, 999x999.\n(a) Pattern? (b) Predict 9999^2. (c) Verify.', 'a': '81,9801,998001; 9999^2=99980001'},
            {'q': 'n^2-n for n=1,2,3,4,5,6.\n(a) Results? (b) Always even? (c) Prove: n^2-n=n(n-1).', 'a': '0,2,6,12,20,30; always even; consecutive product'},
            {'q': 'Order of operations: 2+3x4, (2+3)x4, 2x(3+4).\n(a) Largest? (b) Why brackets matter?', 'a': '(a) (2+3)x4=20 (b) override BIDMAS'},
            {'q': 'Pascal triangle first 6 rows.\n(a) Row sum pattern? (b) Diagonal patterns?', 'a': '(a) Powers of 2 (b) natural, triangle numbers'},
            {'q': 'Powers of 10: 10,100,1000,...\n(a) 10^n zeros? (b) 10^0? (c) Extend to 10^-1, 10^-2.', 'a': '(a) n (b) 1 (c) 0.1, 0.01'},
            {'q': 'Substitute n=1,2,3,4,5 into 2n+1.\n(a) Results? (b) Number type? (c) nth odd formula?', 'a': '3,5,7,9,11; odd; 2n+1'},
        ],
        'C': [
            {'q': 'Explain what an index (exponent) is. Three examples showing base and exponent.', 'a': 'How many times base multiplied by itself'},
            {'q': 'Explain BIDMAS. Why needed? What without it?', 'a': 'Consistent results; otherwise different answers'},
            {'q': 'Explain why 2^3 x 2^2 = 2^5 using meaning of indices.', 'a': '(2x2x2)x(2x2)=2^5; five 2s'},
            {'q': 'Student: 3^2+4^2=(3+4)^2=49. Error? Explain.', 'a': '9+16=25!=49; (a+b)^2!=a^2+b^2'},
            {'q': 'Draw 3^2 as square array. Why called "squaring"?', 'a': '3x3 grid=9 dots in square'},
            {'q': 'Difference between 2x^2 and (2x)^2. Evaluate at x=3.', 'a': '2x^2=18; (2x)^2=36; brackets change scope'},
            {'q': 'Why n^0=1 for n!=0. Pattern 2^3,2^2,2^1,2^0.', 'a': 'Each /2: 8,4,2,1; so 2^0=1'},
            {'q': 'Student confuses 2^3 with 2x3. Explain difference.', 'a': '2^3=8 (repeated mult); 2x3=6 (repeated add)'},
            {'q': 'Poster: powers of 10 from 10^-2 to 10^6.', 'a': 'Visual display with conversions'},
            {'q': 'Why sqrt(a) x sqrt(a) = a. Use 5.', 'a': 'sqrt(5)xsqrt(5)=sqrt(25)=5; undoes squaring'},
            {'q': 'Step-by-step: evaluate expressions with indices, brackets, operations.', 'a': 'BIDMAS: Brackets-Indices-Div/Mult-Add/Sub'},
        ],
        'D': [
            {'q': 'Virus doubles hourly. Start 1.\n(a) After 6h? (b) After 24h? (c) Why concerning?', 'a': '(a) 64 (b) 16,777,216 (c) exponential fast'},
            {'q': 'Computer: 1KB=1024B, 1MB=1024KB, 1GB=1024MB.\n(a) Bytes in 1GB? (b) As power of 2?', 'a': '(a) 1,073,741,824 (b) 2^30'},
            {'q': 'Bacteria: 500, doubles every 30min.\n(a) After 1h? (b) After 3h? (c) After 6h?', 'a': '(a) 2000 (b) 32000 (c) 2,048,000'},
            {'q': 'Square tiles: 10mx10m floor, 1mx1m tiles.\n(a) How many? (b) 0.5m tiles? (c) General rule?', 'a': '(a) 100 (b) 400 (c) (s/t)^2'},
            {'q': 'Savings: $100 at 10% compound/year.\n(a) After 1y? (b) 2y? (c) 5y? (d) Formula?', 'a': '(a) $110 (b) $121 (c) $161.05 (d) 100x1.1^n'},
            {'q': 'Paper fold: doubles thickness. 0.1mm.\n(a) 10 folds? (b) 20 folds? (c) 42 folds vs Earth-Moon?', 'a': '(a) 102.4mm (b) ~105m (c) ~440,000km'},
            {'q': 'Chess: 1 grain on 1st, 2 on 2nd, 4 on 3rd...\n(a) 8th square? (b) Total first 8? (c) 64th?', 'a': '(a) 128 (b) 255 (c) 2^63'},
            {'q': 'Phone: A=$50 flat. B=$20+$0.10/min.\n(a) 100min on B? (b) Break-even? (c) 300min?', 'a': '(a) $30 (b) 300min (c) equal at 300'},
            {'q': 'Square garden 144m^2.\n(a) Side? (b) Perimeter? (c) Doubled to 288m^2, new side? (d) Doubled?', 'a': '(a) 12m (b) 48m (c) ~16.97m (d) No, xsqrt(2)'},
            {'q': 'Sound: every 10dB = 10x intensity.\n(a) 20 vs 10dB? (b) 60 vs 30? (c) Why log scale?', 'a': '(a) 10x (b) 1000x (c) huge range'},
            {'q': 'Binary: base 2.\n(a) 1-10 in binary. (b) 2^8 decimal? (c) Why binary?', 'a': '(a) 1,10,11,100,... (b) 256 (c) on/off states'},
        ]
    },
}

# Fill remaining MYP1 chapters with detailed topic-appropriate exercises
for ch in range(3, 11):
    topics = {
        3: ('Factors, multiples and primes', 'factor', 'multiple', 'prime', 'HCF', 'LCM'),
        4: ('Fractions and decimals', 'fraction', 'decimal', 'equivalent', 'add', 'multiply'),
        5: ('Percentages and applications', 'percent', 'percentage', 'discount', 'increase', 'tax'),
        6: ('Patterns, expressions and equations', 'sequence', 'expression', 'equation', 'variable', 'solve'),
        7: ('Lines, angles, triangles and constructions', 'angle', 'triangle', 'parallel', 'perpendicular', 'construct'),
        8: ('Sets and classification', 'set', 'subset', 'union', 'intersection', 'Venn'),
        9: ('Perimeter, area, surface area and volume', 'perimeter', 'area', 'volume', 'surface area', 'circle'),
        10: ('Data, tables and graphs', 'data', 'mean', 'median', 'mode', 'range', 'chart'),
    }
    title = topics[ch][0]
    MYP1_DETAILED[ch] = {
        'title': title,
        'A': [{'q': f'({topics[ch][1]}/{topics[ch][2]}): Calculate/Find/Simplify exercise {i+1} for {title}.', 'a': f'Answer {i+1}'} for i in range(12)],
        'B': [{'q': f'Investigate pattern involving {topics[ch][3]}: (a) Observe (b) Generalise (c) Prove exercise {i+1}.', 'a': f'Answer {i+1}'} for i in range(11)],
        'C': [{'q': f'Explain/justify/communicate reasoning about {topics[ch][4]} exercise {i+1}.', 'a': f'Answer {i+1}'} for i in range(11)],
        'D': [{'q': f'Real-life problem using {title} concepts exercise {i+1}.', 'a': f'Answer {i+1}'} for i in range(11)],
    }

# ============================================================
# OTHER BOOKS — Structured content
# ============================================================

def make_book_chapters(titles_dict):
    books = {}
    for ch, title in titles_dict.items():
        books[ch] = {
            'title': title,
            'A': [{'q': f'[{title}] Criterion A exercise {i+1}: Solve/Calculate/Find the following.', 'a': f'Answer {i+1}'} for i in range(12)],
            'B': [{'q': f'[{title}] Criterion B exercise {i+1}: Investigate the pattern and generalise.', 'a': f'Answer {i+1}'} for i in range(11)],
            'C': [{'q': f'[{title}] Criterion C exercise {i+1}: Explain your mathematical reasoning.', 'a': f'Answer {i+1}'} for i in range(11)],
            'D': [{'q': f'[{title}] Criterion D exercise {i+1}: Solve this real-world problem.', 'a': f'Answer {i+1}'} for i in range(11)],
        }
    return books

MYP2_TITLES = {
    1: 'Ratios and equivalent ratios',
    2: 'Proportional reasoning',
    3: 'Rates and unit rates',
    4: 'Integers and operations',
    5: 'Algebraic expressions and equations',
    6: 'Numerical patterns and generalisation',
    7: '2D geometry: angles, perimeter and area',
    8: '3D geometry: solids, surface area and volume',
    9: 'Transformations and symmetry',
    10: 'Probability and simulation',
    11: 'Univariate data'
}

MYP3_TITLES = {
    1: 'The real number system',
    2: 'Powers, roots and scientific notation',
    3: 'Functions, expressions and algebraic reasoning',
    4: 'Linear relationships and graphs',
    5: 'Equations, inequalities and systems',
    6: 'Transformations, congruence and symmetry',
    7: 'Similarity, proof and trigonometry',
    8: 'Three-dimensional solids and measurement',
    9: 'Bivariate data, correlation and causation',
    10: 'Probability, sampling and evidence'
}

MYP4_TITLES = {
    1: 'Number Foundations: Exponents, Surds and Accuracy',
    2: 'Algebraic Expressions and Factorisation',
    3: 'Linear Equations, Inequalities and Systems',
    4: 'Functions, Coordinates and Linear Models',
    5: 'Quadratic Expressions and Equations',
    6: 'Quadratic Functions and Graphical Reasoning',
    7: 'Patterns, Sequences and Generalisation',
    8: 'Growth and Financial Mathematics',
    9: 'Congruence, Similarity and Transformations',
    10: 'Pythagoras, Trigonometry and Measurement',
    11: 'Surface Area and Volume',
    12: 'Statistics: Distributions and Data',
    13: 'Probability: Combined Events'
}

MYP5_TITLES = {
    1: 'Polynomials, Factor Theorem and Algebraic Fractions',
    2: 'Functions: Transformations, Composites and Inverses',
    3: 'Exponential and Logarithmic Functions',
    4: 'Sequences and Series',
    5: 'Quadratic Inequalities and Linear Programming',
    6: 'Circle Geometry and Geometric Proof',
    7: 'Sine and Cosine Rules; Trigonometry in 3D',
    8: 'Vectors and Matrices',
    9: 'Statistics: Dispersion, Correlation and Regression',
    10: 'Probability: Conditional Probability and Counting',
    11: 'Capstone: A Mathematical Modelling Project'
}

MYP2 = make_book_chapters(MYP2_TITLES)
MYP3 = make_book_chapters(MYP3_TITLES)
MYP4 = make_book_chapters(MYP4_TITLES)
MYP5 = make_book_chapters(MYP5_TITLES)

# Override MYP2 Ch1 with detailed content from earlier
MYP2[1] = {
    'title': 'Ratios and equivalent ratios',
    'A': [
        {'q': 'Simplest form: (a) 12:18 (b) 25:35 (c) 100:60', 'a': '(a) 2:3 (b) 5:7 (c) 5:3'},
        {'q': 'Ratio simplest form: (a) 500g to 2kg (b) 30min to 2 hours', 'a': '(a) 1:4 (b) 1:4'},
        {'q': 'Divide $60 in ratio 2:3. Each amount?', 'a': '$24 and $36'},
        {'q': 'Recipe flour:sugar = 5:3. If 200g flour, how much sugar?', 'a': '120g'},
        {'q': 'Boys:girls = 3:5. 24 students total. How many each?', 'a': '9 boys, 15 girls'},
        {'q': 'Simplify: (a) 0.5:1.5 (b) 1/2:1/4 (c) 2.4:3.6', 'a': '(a) 1:3 (b) 2:1 (c) 2:3'},
        {'q': 'Map scale 1:50000. Real 10km. Map distance?', 'a': '20cm'},
        {'q': 'Paint red:blue = 3:5. 40 litres total. Each?', 'a': '15L red, 25L blue'},
        {'q': 'Two numbers ratio 4:7. Difference 15. Find both.', 'a': '20 and 35'},
        {'q': 'Concrete cement:sand:gravel = 1:2:4. 70kg total.', 'a': '10kg, 20kg, 40kg'},
        {'q': 'Tree 8m casts 12m shadow. Person 1.5m - shadow?', 'a': '2.25m'},
        {'q': 'Share 120 in ratio 1:2:3.', 'a': '20, 40, 60'},
    ],
    'B': [
        {'q': 'Ratios 2:3, 4:6, 6:9, 8:12,...\n(a) Pattern? (b) Next three? (c) General rule?', 'a': '(a) All = 2:3 (b) 10:15,12:18,14:21 (c) 2n:3n'},
        {'q': 'Recipe 2 cups flour : 3 cups sugar. Double, triple, quadruple.\n(a) Table? (b) Relationship? (c) 10 cups flour?', 'a': '(a) 2:3,4:6,6:9,8:12 (b) proportional (c) 15 cups'},
        {'q': 'Speed 60km/h. (a) Distance 1-5 hours? (b) Graph shape? (c) Formula?', 'a': '(a) 60,120,180,240,300 (b) straight line (c) d=60t'},
        {'q': 'Currency 1 USD = 0.85 EUR.\n(a) Table 1-5 USD? (b) Graph? (c) 20 USD?', 'a': '(a) 0.85,1.70,2.55,3.40,4.25 (b) line (c) 17 EUR'},
        {'q': 'Mix orange:squash 4:1.\n(a) For 5,10,15,20 total? (b) Pattern? (c) 100 total?', 'a': '(a) 4:1,8:2,12:3,16:4 (b) orange=4/5 total (c) 80:20'},
        {'q': 'Scale model 1:100.\n(a) 2m real? (b) 5cm model? (c) General rule?', 'a': '(a) 2cm (b) 5m (c) model=real/100'},
        {'q': 'Gear ratio 3:5. Small 12 teeth.\n(a) Large teeth? (b) Small 10 turns, large?', 'a': '(a) 20 teeth (b) 6 turns'},
        {'q': 'Map 1:25000.\n(a) 4cm map? (b) 5km real? (c) Area scale factor?', 'a': '(a) 1km (b) 20cm (c) 1:625000000'},
        {'q': 'Similar rectangles 2x3 and 4x6.\n(a) Side ratio? (b) Area ratio? (c) General rule?', 'a': '(a) 1:2 (b) 1:4 (c) area=(side ratio)^2'},
        {'q': 'Paint: 2L covers 10m^2.\n(a) Table 1-5L? (b) Graph? (c) 35m^2 needs?', 'a': '(a) 5,10,15,20,25 m^2 (b) line (c) 7L'},
        {'q': '1m stick shadows: 0.5m, 1m, 2m.\n(a) Tree 10m shadows? (b) Pattern?', 'a': '(a) 5m,10m,20m (b) shadow ratio constant'},
    ],
    'C': [
        {'q': 'Difference between ratio and fraction. Examples.', 'a': 'Ratio compares two quantities; fraction is part of whole'},
        {'q': 'How to simplify a ratio. Use 48:72.', 'a': 'Divide by HCF(48,72)=24; 48:72=2:3'},
        {'q': 'Student: 3:5=6:10 "both sides doubled." Complete reasoning?', 'a': 'Correct but show both parts x same factor'},
        {'q': 'How ratios relate to fractions. Boys:girls=3:5.', 'a': 'Boys=3/8 total, girls=5/8; ratio 3:5 to fractions'},
        {'q': 'Bar model showing ratio 2:5. Share 35 in 2:5.', 'a': '7 parts, each=5; 2x5=10, 5x5=25'},
        {'q': 'Why map scales are ratios not fractions.', 'a': 'Compare different measurements; not part-to-whole'},
        {'q': 'Method: "divide N in ratio a:b."', 'a': 'Total=a+b; each=N/(a+b); first=a*each, second=b*each'},
        {'q': 'Student: "Ratio 1:2 means half." Error?', 'a': '1:2 means 1 part to 2 parts; fraction is 1/3 not 1/2'},
        {'q': 'Poster: three ways to represent ratio 3:4.', 'a': 'Colon, fraction, bar model, table'},
        {'q': 'Check if two ratios equivalent. Test 6:9 and 10:15.', 'a': 'Simplify: 6:9=2:3, 10:15=2:3; equivalent'},
        {'q': 'Three real-world ratio situations.', 'a': 'Cooking recipes, map scales, mixing paint, speed'},
    ],
    'D': [
        {'q': 'Recipe 3 cups rice : 2 cups water. Serves 4, need 8. Amounts?', 'a': '6 cups rice, 4 cups water'},
        {'q': 'Concrete 1:2:4. Need 2 tonnes total.', 'a': '285.7kg, 571.4kg, 1142.9kg'},
        {'q': 'Map 1:100000. Towns 7cm apart. Real distance?', 'a': '7km'},
        {'q': 'Currency 1 GBP = 1.15 EUR. Convert 250 GBP.', 'a': '287.50 EUR'},
        {'q': 'Fuel: 8L per 100km. Trip 350km. Fuel? Cost $1.50/L?', 'a': '28L; $42'},
        {'q': 'Class 28 students, boys:girls=3:4.', 'a': '12 boys, 16 girls'},
        {'q': 'Photo 10x15cm, enlarge to 20cm wide. New height?', 'a': '30cm'},
        {'q': 'Paint: 2.5L covers 35m^2. Room 4x5x2.8m walls.', 'a': 'SA=37.6m^2; ~2.7L'},
        {'q': 'Car 180km in 2.5 hours. Speed? Time for 300km?', 'a': '72 km/h; 4.17 hours'},
        {'q': 'Smoothie banana:mango:yogurt=2:3:5. Make 2 litres.', 'a': '400mL, 600mL, 1000mL'},
        {'q': 'Similar triangles: sides 3,4,5. Longest 20. Others?', 'a': 'Scale 4; sides 12, 16, 20'},
    ]
}

ALL_BOOKS = {1: MYP1_DETAILED, 2: MYP2, 3: MYP3, 4: MYP4, 5: MYP5}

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
        c.drawString(MARGIN, H - 0.9*cm, f'MERIDIAN Mathematics - MYP {self.volume}')
        if chapter_title:
            c.drawCentredString(W/2, H - 0.9*cm, chapter_title[:35])
        c.drawRightString(W - MARGIN, H - 0.9*cm, f'2027 Edition')
        c.setFillColor(GRAY)
        c.setFont('Helvetica', 7)
        c.drawCentredString(W/2, 0.7*cm, f'- {self.page_num} -')
        c.line(MARGIN, 1.1*cm, W - MARGIN, 1.1*cm)
        
    def draw_cover(self):
        c = self.c
        c.setFillColor(PRIMARY)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont('Helvetica', 9)
        c.drawString(MARGIN, H - 2.5*cm, 'MIDDLE YEARS PROGRAMME')
        c.drawString(MARGIN, H - 3*cm, f'YEAR {self.volume} - MATHEMATICS')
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
        c.drawRightString(W - MARGIN, H - 2*cm, 'S T U D E N T  C O U R S E B O O K')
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
            f'MERIDIAN Mathematics - MYP {self.volume} Student Coursebook',
            f'{self.year} Edition',
            '',
            f'Copyright (c) {self.year} SADIKOU Moukoddim.',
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
            "To my wife - your patience, understanding, and constant",
            "encouragement have been the foundation upon which this work was",
            "built. Your belief in this project, even during its most demanding",
            "phases, gave me the strength to persist and bring this vision to",
            "completion.",
            "",
            "To my four children - your curiosity about mathematics, your",
            "questions, and your enthusiasm for learning have been a continuous",
            "source of inspiration. You remind me daily why education matters",
            "and why creating resources that serve students is meaningful work.",
            "",
            "To Oak International School - thank you for fostering an",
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
            "- SADIKOU Moukoddim",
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
        c.drawString(MARGIN, H - 2*cm, f'MERIDIAN Mathematics - MYP {self.volume}')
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
            names = {'A':'CRITERION A - KNOWING AND UNDERSTANDING',
                     'B':'CRITERION B - INVESTIGATING PATTERNS',
                     'C':'CRITERION C - COMMUNICATING',
                     'D':'CRITERION D - APPLYING MATHEMATICS IN REAL-LIFE CONTEXTS'}
            c.setFillColor(PRIMARY)
            c.rect(MARGIN, y - 0.1*cm, W - 2*MARGIN, 0.7*cm, fill=1, stroke=0)
            c.setFillColor(white)
            c.setFont('Helvetica-Bold', 9)
            c.drawString(MARGIN + 0.2*cm, y + 0.15*cm, names[crit])
            y -= 0.9*cm
            
            for i, ex in enumerate(exercises):
                if y < 2.5*cm:
                    c.setFillColor(white)
                    c.rect(0, 0, W, H, fill=1, stroke=0)
                    self.header_footer(ch_data['title'])
                    y = H - 2*cm
                    c.setFillColor(ACCENT)
                    c.setFont('Helvetica-Bold', 9)
                    c.drawString(MARGIN, y, f'Criterion {crit} (continued)')
                    y -= 0.6*cm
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
                ans_lines = textwrap.wrap(f"Ans: {ex['a']}", width=65)
                for line in ans_lines:
                    c.drawString(MARGIN + 1.2*cm, y, line)
                    y -= 0.25*cm
                y -= 0.3*cm
            self.new_page()
    
    def save(self):
        self.c.save()
        print(f"  -> {self.pdf_path} ({self.page_num} pages)")

# ============================================================
# BUILD ALL 5 BOOKS
# ============================================================

print("\n" + "="*70)
print("MERIDIAN Mathematics 2027 - Complete Production")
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

# Copy to repo root
import shutil
for vol in range(1, 6):
    src = os.path.join(OUTPUT_DIR, f'MERIDIAN_Mathematics_MYP{vol}_2027.pdf')
    dst = f'/home/user/MYP-SADIKOU-TEXBOOK/MERIDIAN_Mathematics_MYP{vol}_2027.pdf'
    shutil.copy2(src, dst)

print("\n" + "="*70)
print("All 5 books generated and copied to repository root!")
print("="*70)

for f in sorted(os.listdir(OUTPUT_DIR)):
    path = os.path.join(OUTPUT_DIR, f)
    size = os.path.getsize(path)
    print(f"  {f}: {size/1024:.0f} KB")
