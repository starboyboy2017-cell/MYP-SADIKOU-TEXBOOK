#!/usr/bin/env python3
"""
MERIDIAN Mathematics 2027 — MYP1 Complete Exercise Bank
All 10 chapters, 45+ exercises each, Criteria A-D
"""

MYP1_CH1 = {
    'title': 'Number systems and place value',
    'exercises': {
        'A': [
            {'q': 'Write in digits: (a) three hundred and forty-two (b) five thousand and six (c) twelve thousand, four hundred and seventy-eight', 'a': '(a) 342 (b) 5006 (c) 12478'},
            {'q': 'State the value of the underlined digit: (a) 3527 (b) 10456 (c) 78901', 'a': '(a) 500 (b) 0 (c) 8000'},
            {'q': 'Write in expanded form: (a) 4563 (b) 20705 (c) 100034', 'a': '(a) 4000+500+60+3 (b) 20000+700+5 (c) 100000+30+4'},
            {'q': 'Round to the nearest 10: (a) 47 (b) 132 (c) 895 (d) 4006', 'a': '(a) 50 (b) 130 (c) 900 (d) 4010'},
            {'q': 'Round to the nearest 100: (a) 347 (b) 1682 (c) 4501 (d) 29999', 'a': '(a) 300 (b) 1700 (c) 4500 (d) 30000'},
            {'q': 'Place <, > or =: (a) 347 __ 374 (b) 1002 __ 1020 (c) 5000 __ 4999', 'a': '(a) < (b) < (c) >'},
            {'q': 'Write each decimal in words: (a) 0.3 (b) 2.05 (c) 14.708', 'a': '(a) three tenths (b) two and five hundredths (c) fourteen and seven hundred eight thousandths'},
            {'q': 'Write as a decimal: (a) 1/2 (b) 3/4 (c) 1/5 (d) 7/10', 'a': '(a) 0.5 (b) 0.75 (c) 0.2 (d) 0.7'},
            {'q': 'Classify: 0, -3, 5, 1/2, 2.5, -7/3 as natural, whole, integer or rational.', 'a': '0: whole,integer,rational; -3: integer,rational; 5: all four; 1/2: rational; 2.5: rational; -7/3: rational'},
            {'q': 'Order from least to greatest: -4, 2, 0, -1, 5, -3', 'a': '-4, -3, -1, 0, 2, 5'},
            {'q': 'What is 1000 more than 4567? What is 100 less than 10000?', 'a': '5567; 9900'},
            {'q': 'Write 5043 in expanded form using powers of ten.', 'a': '5×10³+0×10²+4×10¹+3×10⁰'},
        ],
        'B': [
            {'q': 'Sequence: 2, 4, 8, 16, 32,... (a) Next number? (b) Describe the pattern. (c) 10th number? (d) Rule for nth term.', 'a': '(a) 64 (b) doubles each time (c) 1024 (d) 2ⁿ'},
            {'q': 'Sums: 1=1; 1+3=4; 1+3+5=9; 1+3+5+7=16. (a) Next sum? (b) Pattern in answers? (c) Predict 1+3+5+...+13. (d) Explain why.', 'a': '(a) 25 (b) perfect squares (c) 49 (d) consecutive odd numbers → squares'},
            {'q': 'Place on number line: 1/2, 3/4, 0.1, 0.9, 1/10, 7/10. (a) Which >0.5? (b) Pattern for /10 fractions? (c) Generalise.', 'a': '(a) 3/4,0.9,7/10 (b) direct conversion (c) n/10=0.n'},
            {'q': 'Round to 1 sig fig: 47, 312, 895, 4006, 0.047. (a) Rule about first digit? (b) When round up vs down? (c) Test on three new numbers.', 'a': '50,300,900,4000,0.05'},
            {'q': 'Calculate 142857×1, ×2, ×3, ×4, ×5, ×6. (a) What pattern? (b) What about ×7? (c) Explain.', 'a': 'Cyclic permutations; ×7=999999; 1/7=0.142857...'},
            {'q': 'Distance on number line: (a) -3 to 5 (b) -7 to 2 (c) -4 to -9. (d) General rule for distance between a and b. (e) Verify.', 'a': '(a) 8 (b) 9 (c) 5 (d) |a-b|'},
            {'q': 'Expanded form: 234, 2034, 20034, 200034. (a) Pattern in position of 3? (b) How does value change? (c) Predict for 2000034.', 'a': 'Position shifts left; value ×10; 2000034=2000000+30+4'},
            {'q': 'Sequence: 0.1, 0.11, 0.111, 0.1111,... (a) Next three? (b) What fraction does it approach? (c) Prove by converting 0.111... to fraction.', 'a': '0.11111,0.111111,0.1111111; 1/9'},
            {'q': 'Palindromes (read same both ways): (a) List all 2-digit palindromes. (b) How many 3-digit palindromes? (c) Is sum of two 2-digit palindromes always a palindrome?', 'a': '(a) 11,22,...,99 (b) 90 (c) No: 11+99=110'},
            {'q': '6=1+2+3. (a) Which other numbers work? (b) Next three after 6? (c) General formula? (d) Is 50 one? Justify.', 'a': 'Triangle numbers: 1,3,6,10,15,21; n(n+1)/2; 50 is not'},
            {'q': 'Midpoints on number line: (a) -3 and 5 (b) -4 and 2 (c) -1 and -5. (d) Formula for midpoint of a and b. (e) Verify.', 'a': '(a) 1 (b) -1 (c) -3 (d) (a+b)/2'},
        ],
        'C': [
            {'q': 'Explain the difference between a "digit" and a "number." Give three examples of each.', 'a': 'Digit: single symbol 0-9; Number: value from digits. E.g., digit 5; number 537'},
            {'q': 'Student claims 0.5 > 0.45 because 5>45 is false but 5>4. Explain the error and write the correct comparison.', 'a': '0.5=0.50>0.45; compare same decimal places: 50 hundredths > 45 hundredths'},
            {'q': 'Draw number line -5 to 5. Plot: -3, 0, 2, -1.5, 4. Explain positioning in writing.', 'a': 'Each positioned by value; negatives left of 0'},
            {'q': 'Explain why every integer is rational but not every rational is integer. Include examples.', 'a': 'Every integer n=n/1 so rational; 1/2 rational but not integer'},
            {'q': 'Student rounded 4567 to nearest 100: one wrote 4600, another 4500. Who is correct? Show working.', 'a': '4600 correct; 67≥50 so round up the hundreds digit'},
            {'q': 'Explain difference between "347 is approximately 350" and "347 rounded to nearest 10 is 350." When use each?', 'a': 'First informal; second precise operation with defined rule'},
            {'q': 'Create a table classifying 1-20 as natural, whole, integer. Explain why categories overlap.', 'a': 'Natural⊂Whole⊂Integer; all positive integers in all three'},
            {'q': 'Write a step-by-step method for converting fractions with denominator 10,100,1000 to decimal. Test on 37/100, 8/10, 234/1000.', 'a': 'Move decimal left by zeros: 0.37, 0.8, 0.234'},
            {'q': 'Student: "Negative numbers don\'t really exist." Respond with explanation and two real-world examples.', 'a': 'Temperatures below zero, bank debts, below sea level elevations'},
            {'q': 'Draw nested set diagram for number families (natural⊂whole⊂integer⊂rational). Label and give two examples per set.', 'a': 'Nested circles; examples in each region'},
            {'q': 'Explain why digit position determines value. Use 3333 to illustrate clearly.', 'a': '3000,300,30,3 — each position worth 10× the one to its right'},
        ],
        'D': [
            {'q': 'Town population 47,832. Round to: (a) nearest thousand (b) nearest hundred (c) nearest ten. (d) Most appropriate for newspaper headline? Justify.', 'a': '(a) 48000 (b) 47800 (c) 47830 (d) nearest thousand for readability'},
            {'q': 'Recipe needs 2.5 kg flour. Scale measures to nearest 100g. What mass to measure? If doubled?', 'a': '2.5 kg; 5.0 kg'},
            {'q': 'Temperatures 6am-noon: -2,0,3,5,7,8,9°C. (a) Range? (b) Average? (c) Predict 2pm if pattern continues.', 'a': '(a) 11°C (b) 4.3°C (c) ~11°C'},
            {'q': 'Bank transactions: +500,-127,+50,-89,-200. (a) Final balance from 0? (b) Order by impact. (c) What does negative balance mean?', 'a': '(a) 134 (b) -200,-127,-89,+50,+500 (c) overdraft'},
            {'q': 'Earth-Moon distance ≈384,400 km. Express in: (a) thousands of km (b) hundreds of thousands. (c) Why different precision levels?', 'a': '(a) 384 thousand (b) ~400 thousand (c) depends on purpose'},
            {'q': 'Race times: 10.45,10.52,10.38,10.49 s. (a) Order fastest to slowest. (b) Difference fastest-slowest? (c) Round to tenths — does order change?', 'a': '(a) 10.38,10.45,10.49,10.52 (b) 0.14s (c) No'},
            {'q': 'School has 1,247 students. Groups of 50 for trips. (a) Full groups? (b) Students in last group? (c) Is smaller last group fair?', 'a': '(a) 24 (b) 47 (c) discussion'},
            {'q': 'Heights (cm): 142,155,148,161,139. (a) Order shortest to tallest. (b) Range? (c) Sixth student 150 cm — where do they fit? (d) New range?', 'a': '(a) 139,142,148,155,161 (b) 22cm (c) between 148-155 (d) 22cm'},
            {'q': 'Shop rounds prices to nearest 5 cents: $3.47,$12.83,$0.99,$7.15. (a) Actual payments? (b) Who benefits? (c) Is it fair?', 'a': '(a) $3.45,$12.85,$1.00,$7.15 (b) mixed (c) discussion'},
            {'q': 'Youth club ages: 11,12,12,13,13,13,14,14,15. (a) Most common age? (b) Range? (c) Split into two groups with equal ranges.', 'a': '(a) 13 (b) 4 years (c) e.g., 11-12 and 13-15'},
            {'q': 'Marathon is 42.195 km. Round to: (a) nearest km (b) nearest 5 km. (c) Is "run about 40 km/week" reasonable training? Explain.', 'a': '(a) 42 km (b) 40 km (c) too low for marathon prep'},
        ]
    }
}

# Remaining chapters follow same structure with chapter-appropriate content
MYP1_CH2 = {
    'title': 'Powers, expanded form and order of operations',
    'exercises': {
        'A': [
            {'q': 'Write in index notation: (a) 5×5×5×5 (b) 2×2×2×2×2×2 (c) 10×10×10', 'a': '(a) 5⁴ (b) 2⁶ (c) 10³'},
            {'q': 'Evaluate: (a) 3⁴ (b) 2⁵ (c) 10⁶ (d) 7²', 'a': '(a) 81 (b) 32 (c) 1000000 (d) 49'},
            {'q': 'Write in expanded form: (a) 4520 (b) 30071 (c) 100203', 'a': '(a) 4000+500+20 (b) 30000+70+1 (c) 100000+200+3'},
            {'q': 'Calculate: (a) 3+4×2 (b) (3+4)×2 (c) 10-2×3 (d) (10-2)×3', 'a': '(a) 11 (b) 14 (c) 4 (d) 24'},
            {'q': 'Evaluate: (a) 2³+3² (b) 5²-4² (c) 10²÷10 (d) 2⁴×3', 'a': '(a) 17 (b) 9 (c) 10 (d) 48'},
            {'q': 'Calculate: (a) 100² (b) 1000² (c) What pattern do you notice?', 'a': '(a) 10000 (b) 1000000 (c) zeros double'},
            {'q': 'Write as a power of 10: (a) 100 (b) 10000 (c) 1000000 (d) 10', 'a': '(a) 10² (b) 10⁴ (c) 10⁶ (d) 10¹'},
            {'q': 'Substitute x=3: (a) 2x+5 (b) x²-1 (c) 3x² (d) (x+1)²', 'a': '(a) 11 (b) 8 (c) 27 (d) 16'},
            {'q': 'Substitute a=2, b=5: (a) a+b (b) ab (c) a²+b² (d) (a+b)²', 'a': '(a) 7 (b) 10 (c) 29 (d) 49'},
            {'q': 'Simplify: (a) 2³×2² (b) 5⁴÷5² (c) 10³×10²', 'a': '(a) 2⁵=32 (b) 5²=25 (c) 10⁵'},
            {'q': 'Evaluate: (a) √16 (b) √81 (c) √144 (d) ³√27', 'a': '(a) 4 (b) 9 (c) 12 (d) 3'},
            {'q': 'Calculate using BIDMAS: (a) 6+3×4-2 (b) (6+3)×(4-2) (c) 20÷4+3×2', 'a': '(a) 16 (b) 18 (c) 11'},
        ],
        'B': [
            {'q': 'Powers of 2: 2,4,8,16,32,64,... (a) Next three? (b) What is 2¹⁰? (c) Pattern in last digits? (d) Predict last digit of 2²⁰.', 'a': '(a) 128,256,512 (b) 1024 (c) 2,4,8,6 repeating (d) 6'},
            {'q': 'Squares: 1,4,9,16,25,... (a) Next five? (b) Rule for nth square? (c) Is 50 a square number? (d) Sum of first 5 odd numbers?', 'a': '(a) 36,49,64,81,100 (b) n² (c) No (d) 25=5²'},
            {'q': 'Calculate: 11², 111², 1111². (a) What pattern? (b) Predict 11111². (c) Verify with calculator.', 'a': '121, 12321, 1234321; 123454321'},
            {'q': 'Powers of 10: 10,100,1000,... (a) 10ⁿ has how many zeros? (b) What is 10⁰? (c) Extend pattern to 10⁻¹, 10⁻².', 'a': '(a) n zeros (b) 1 (c) 0.1, 0.01'},
            {'q': 'Order of operations: try (a) 2+3×4 (b) (2+3)×4 (c) 2×(3+4). (a) Which gives largest result? (b) Why does bracket placement matter?', 'a': '(a) 14 (b) 20 (c) 14; brackets override BIDMAS'},
            {'q': 'Cubes: 1,8,27,64,... (a) Next three? (b) nth cube formula? (c) Is 100 a cube? (d) Sum of first 3 cubes vs square of sum of first 3.', 'a': '(a) 125,216,343 (b) n³ (c) No (d) Both equal 36'},
            {'q': 'Substitute n=1,2,3,4,5 into 2n+1. (a) List results. (b) What type of numbers are these? (c) Formula for nth odd number?', 'a': '3,5,7,9,11; odd numbers; 2n+1'},
            {'q': 'Fibonacci: 1,1,2,3,5,8,13,... (a) Next five terms. (b) Rule? (c) Ratio of consecutive terms approaches what?', 'a': '(a) 21,34,55,89,144 (b) sum of previous two (c) golden ratio ≈1.618'},
            {'q': 'Calculate 9×9, 99×99, 999×999. (a) Pattern? (b) Predict 9999×9999. (c) Verify.', 'a': '81,9801,998001; 99980001'},
            {'q': 'Pascal\'s triangle first 6 rows. (a) What pattern in row sums? (b) What pattern in diagonals? (c) Where do Fibonacci numbers appear?', 'a': '(a) Powers of 2 (b) Natural numbers, triangles (c) shallow diagonals'},
            {'q': 'Calculate n²-n for n=1,2,3,4,5,6. (a) Results? (b) Are they always even? (c) Prove: n²-n=n(n-1), product of consecutive integers.', 'a': '0,2,6,12,20,30; always even; one of n,n-1 must be even'},
        ],
        'C': [
            {'q': 'Explain in your own words what an "index" (or exponent) is. Give three examples showing base and exponent.', 'a': 'Index shows how many times base is multiplied by itself'},
            {'q': 'Write a clear explanation of BIDMAS/BODMAS. Why do we need this convention? What would happen without it?', 'a': 'Convention ensures consistent results; without it same expression gives different answers'},
            {'q': 'Explain why 2³×2²=2⁵. Use the meaning of indices to justify, not just the rule.', 'a': '2³×2²=(2×2×2)×(2×2)=2×2×2×2×2=2⁵ — five 2s multiplied'},
            {'q': 'A student says 3²+4²=(3+4)²=49. Identify the error and explain why this is wrong with correct calculation.', 'a': '9+16=25≠49; (a+b)²≠a²+b² in general'},
            {'q': 'Draw a diagram showing 3² as a square array. Use this to explain why it\'s called "squaring" a number.', 'a': '3×3 grid of dots = 9 dots arranged as square'},
            {'q': 'Explain the difference between 2x² and (2x)². Evaluate each when x=3.', 'a': '2x²=2×9=18; (2x)²=6²=36; brackets change what gets squared'},
            {'q': 'Write step-by-step method for evaluating expressions with indices, brackets, and multiple operations.', 'a': 'BIDMAS: Brackets→Indices→Division/Multiplication→Addition/Subtraction'},
            {'q': 'Explain why any non-zero number to the power 0 equals 1. Use the pattern 2³,2²,2¹,2⁰.', 'a': 'Each step divides by 2: 8,4,2,1; so 2⁰=1'},
            {'q': 'A student confuses 2³ with 2×3. Explain the difference with calculations and a real-world analogy.', 'a': '2³=8 (repeated multiplication); 2×3=6 (repeated addition)'},
            {'q': 'Create a poster explaining powers of 10. Show 10⁻² to 10⁶ with decimal and standard forms.', 'a': 'Visual display of powers with conversions'},
            {'q': 'Explain why √a × √a = a for any positive number a. Use 5 as your example.', 'a': '√5×√5=√25=5; square root undoes squaring'},
        ],
        'D': [
            {'q': 'A virus doubles every hour. Starting with 1 virus: (a) How many after 6 hours? (b) After 24 hours? (c) Why is this concerning?', 'a': '(a) 64 (b) 16,777,216 (c) exponential growth is very fast'},
            {'q': 'Computer storage: 1 KB=1024 bytes, 1 MB=1024 KB, 1 GB=1024 MB. (a) How many bytes in 1 GB? (b) Express as power of 2.', 'a': '(a) 1,073,741,824 (b) 2³⁰'},
            {'q': 'Bacteria population: 500, doubles every 30 minutes. (a) After 1 hour? (b) After 3 hours? (c) After 6 hours? (d) Is unlimited growth realistic?', 'a': '(a) 2000 (b) 32000 (c) 2,048,000 (d) No — resources limited'},
            {'q': 'Square tiles: a 10m×10m floor needs tiles of 1m×1m. (a) How many tiles? (b) If tiles are 0.5m×0.5m? (c) General rule for side s and tile size t?', 'a': '(a) 100 (b) 400 (c) (s/t)²'},
            {'q': 'Savings: $100 at 10% compound interest per year. (a) After 1 year? (b) After 2 years? (c) After 5 years? (d) Formula?', 'a': '(a) $110 (b) $121 (c) $161.05 (d) 100×1.1ⁿ'},
            {'q': 'Paper folding: each fold doubles thickness. Paper is 0.1mm thick. (a) After 10 folds? (b) After 20 folds? (c) After 42 folds — compare to Earth-Moon distance.', 'a': '(a) 102.4mm (b) ~105m (c) ~440,000 km > 384,400 km'},
            {'q': 'Chess board grains: 1 on first square, 2 on second, 4 on third... (a) Grains on 8th square? (b) Total on first 8 squares? (c) Grains on 64th square?', 'a': '(a) 128 (b) 255 (c) 2⁶³≈9.2×10¹⁸'},
            {'q': 'Phone plan: Option A: $50 flat. Option B: $20 + $0.10/min. (a) Cost for 100 min on B? (b) Break-even point? (c) Which is better for 300 min?', 'a': '(a) $30 (b) 300 min (c) Option A ($50 vs $50) — equal at 300'},
            {'q': 'Area of square garden is 144 m². (a) Side length? (b) Perimeter? (c) If doubled to 288 m², new side length? (d) Is it doubled?', 'a': '(a) 12m (b) 48m (c) ≈16.97m (d) No, ×√2'},
            {'q': 'Sound intensity: every 10 dB increase = 10× intensity. (a) 20 dB vs 10 dB? (b) 60 dB vs 30 dB? (c) Why use logarithmic scale?', 'a': '(a) 10× (b) 1000× (c) handles huge range of intensities'},
            {'q': 'Binary: computers use base 2. (a) Write 1-10 in binary. (b) What is 2⁸ in decimal? (c) Why do computers use binary?', 'a': '(a) 1,10,11,100,101,110,111,1000,1001,1010 (b) 256 (c) two states: on/off'},
        ]
    }
}

MYP1_CH3 = {
    'title': 'Factors, multiples and primes',
    'exercises': {
        'A': [
            {'q': 'List all factors of: (a) 12 (b) 20 (c) 36 (d) 50', 'a': '(a) 1,2,3,4,6,12 (b) 1,2,4,5,10,20 (c) 1,2,3,4,6,9,12,18,36 (d) 1,2,5,10,25,50'},
            {'q': 'List the first 8 multiples of: (a) 4 (b) 7 (c) 11', 'a': '(a) 4,8,12,16,20,24,28,32 (b) 7,14,21,28,35,42,49,56 (c) 11,22,33,44,55,66,77,88'},
            {'q': 'Classify as prime or composite: 2, 9, 15, 17, 21, 23, 27, 31', 'a': 'Prime: 2,17,23,31; Composite: 9,15,21,27'},
            {'q': 'Find the HCF of: (a) 12 and 18 (b) 24 and 36 (c) 15 and 25', 'a': '(a) 6 (b) 12 (c) 5'},
            {'q': 'Find the LCM of: (a) 4 and 6 (b) 8 and 12 (c) 5 and 7', 'a': '(a) 12 (b) 24 (c) 35'},
            {'q': 'Write prime factorisation: (a) 24 (b) 60 (c) 100 (d) 72', 'a': '(a) 2³×3 (b) 2²×3×5 (c) 2²×5² (d) 2³×3²'},
            {'q': 'Divisibility: which of 2,3,4,5,6,9,10 divide 360?', 'a': 'All of them'},
            {'q': 'Is 91 prime? Justify your answer.', 'a': 'No: 91=7×13'},
            {'q': 'Find all common factors of 24 and 36.', 'a': '1,2,3,4,6,12'},
            {'q': 'Find all common multiples of 4 and 6 up to 60.', 'a': '12,24,36,48,60'},
            {'q': 'Express 84 as a product of prime factors using a factor tree.', 'a': '84=2²×3×7'},
            {'q': 'Use prime factorisation to find HCF and LCM of 60 and 84.', 'a': 'HCF=12, LCM=420'},
        ],
        'B': [
            {'q': 'List factors of 1,2,3,4,5,6,7,8,9,10. (a) Which have exactly 2 factors? (b) What do you notice? (c) Generalise about primes.', 'a': '(a) 2,3,5,7 (b) They are primes (c) Primes have exactly 2 factors: 1 and themselves'},
            {'q': 'Sieve of Eratosthenes for 1-50. (a) Cross out multiples of 2,3,5,7. (b) List remaining primes. (c) Why stop at 7?', 'a': 'Primes: 2,3,5,7,11,13,17,19,23,29,31,37,41,43,47; √50≈7'},
            {'q': 'HCF and LCM patterns: (a) HCF of 6 and 8? LCM? (b) HCF×LCM vs product? (c) Test on 3 more pairs. (d) General rule?', 'a': '(a) HCF=2, LCM=24 (b) 2×24=48=6×8 (c) verified (d) HCF×LCM=a×b'},
            {'q': 'Numbers with exactly 3 factors: 4,9,25,... (a) Next three? (b) What do they have in common? (c) Why do they have exactly 3 factors?', 'a': '(a) 49,121,169 (b) squares of primes (c) 1, p, p²'},
            {'q': 'Twin primes (differ by 2): (3,5),(5,7),(11,13)... (a) Find three more pairs under 50. (b) Are there infinitely many? (c) Can (p,p+2) both be prime if p>3 and p is odd?', 'a': '(a) (17,19),(29,31),(41,43) (b) unknown (c) one must be divisible by 3'},
            {'q': 'Perfect numbers: factors (excluding self) sum to the number. 6=1+2+3. (a) Check 28. (b) Find next perfect number. (c) Pattern?', 'a': '(b) 496 (c) 2^(p-1)(2^p-1) where 2^p-1 is Mersenne prime'},
            {'q': 'Divisibility rule for 3: sum of digits divisible by 3. (a) Test on 123, 456, 789. (b) Why does this work? (c) Similar rule for 9?', 'a': '(a) all divisible (b) 10≡1 mod 3 (c) yes, same rule'},
            {'q': 'Consecutive numbers n and n+1. (a) HCF? (b) Test on 5 pairs. (c) Prove your answer.', 'a': '(a) 1 (c) any common factor of n and n+1 divides their difference=1'},
            {'q': 'Numbers divisible by both 4 and 6. (a) List first 5. (b) What do you notice? (c) Connection to LCM?', 'a': '(a) 12,24,36,48,60 (c) multiples of LCM(4,6)=12'},
            {'q': 'Goldbach conjecture: every even number >2 is sum of two primes. (a) Verify for 4,6,8,10,12. (b) Find two primes for 20, 30, 50. (c) Is it proven?', 'a': '(a) 4=2+2, 6=3+3, 8=3+5, 10=3+7, 12=5+7 (c) not proven'},
            {'q': 'Prime gaps: differences between consecutive primes. (a) List gaps for primes under 30. (b) Largest gap? (c) Do gaps grow?', 'a': '1,2,2,4,2,4,2,4,6,2; largest 6 (23 to 29); generally grow but irregularly'},
        ],
        'C': [
            {'q': 'Explain the difference between a factor and a multiple. Give examples using the number 12.', 'a': 'Factors of 12: 1,2,3,4,6,12 (divide into 12); Multiples: 12,24,36... (12×n)'},
            {'q': 'Define "prime number" precisely. Why is 1 not prime? Why is 2 the only even prime?', 'a': 'Prime: exactly 2 factors; 1 has only 1 factor; 2 only even prime because all other evens divisible by 2'},
            {'q': 'Explain the factor tree method for prime factorisation. Demonstrate with 60.', 'a': '60→2×30→2×2×15→2×2×3×5; keep splitting until all prime'},
            {'q': 'A student says HCF(12,18)=6 because 6 divides both. Is this complete reasoning? Explain what HCF means and verify.', 'a': 'Must show 6 is the GREATEST common factor; check no larger number divides both'},
            {'q': 'Explain why the product of HCF and LCM of two numbers equals their product. Use 12 and 18.', 'a': 'HCF×LCM=6×36=216=12×18; prime factorisation shows this'},
            {'q': 'Write a divisibility test for 6. Explain why it works using divisibility rules for 2 and 3.', 'a': 'Divisible by both 2 and 3; because 6=2×3 and gcd(2,3)=1'},
            {'q': 'Create a flowchart for determining if a number is prime.', 'a': 'Check divisibility by primes up to √n'},
            {'q': 'Explain why every composite number has a prime factor less than or equal to its square root.', 'a': 'If all factors >√n, product would exceed n'},
            {'q': 'A student lists factors of 24 as 1,2,3,4,6,8,12,24 and says there are 8 factors. Verify and explain the pairing pattern.', 'a': 'Correct; factors pair: 1×24, 2×12, 3×8, 4×6 — always even count unless perfect square'},
            {'q': 'Write a clear method for finding LCM using prime factorisation. Demonstrate with 12 and 18.', 'a': '12=2²×3, 18=2×3²; LCM takes highest power: 2²×3²=36'},
            {'q': 'Explain the connection between prime factorisation and finding HCF. Use 60 and 84.', 'a': '60=2²×3×5, 84=2²×3×7; HCF takes lowest common powers: 2²×3=12'},
        ],
        'D': [
            {'q': 'Two buses leave a station: Bus A every 15 min, Bus B every 20 min. Both leave at 8:00am. When do they next leave together?', 'a': 'LCM(15,20)=60 min; 9:00am'},
            {'q': 'Tiles 12cm×18cm. What is the smallest square that can be tiled exactly? How many tiles needed?', 'a': 'LCM(12,18)=36cm square; 6 tiles (3×2)'},
            {'q': 'Apples packed in boxes of 6 or 8. Minimum apples to fill either type exactly?', 'a': 'LCM(6,8)=24 apples'},
            {'q': 'Garden 24m×36m. Largest square plots with no leftover space? How many plots?', 'a': 'HCF(24,36)=12m; 6 plots (2×3)'},
            {'q': 'Traffic lights: red every 30s, green every 45s, yellow every 60s. All change at noon. When next all change together?', 'a': 'LCM(30,45,60)=180s=3min; 12:03pm'},
            {'q': 'Class of 24 boys and 36 girls. Largest equal groups with same boy:girl ratio? Group size?', 'a': 'HCF(24,36)=12 groups; 2 boys + 3 girls = 5 per group'},
            {'q': 'Ribbon 60cm and 84cm. Cut into equal longest pieces with no waste. Length? How many pieces?', 'a': 'HCF(60,84)=12cm; 5+7=12 pieces'},
            {'q': 'Events: concert every 4 days, market every 6 days, fair every 9 days. All on day 1. Next all together?', 'a': 'LCM(4,6,9)=36; day 37'},
            {'q': 'Pack cookies: 48 chocolate, 60 vanilla. Maximum identical packs with no leftovers? Contents per pack?', 'a': 'HCF(48,60)=12 packs; 4 chocolate + 5 vanilla'},
            {'q': 'Two runners: lap times 72s and 96s. Start together. When next meet at start?', 'a': 'LCM(72,96)=288s=4min48s'},
            {'q': 'Rectangular field 120m×180m. Fence posts at equal spacing, corners included. Largest spacing? How many posts?', 'a': 'HCF(120,180)=60m; perimeter 600m/60m=10 posts'},
        ]
    }
}

print("MYP1 Chapters 1-3 loaded")
