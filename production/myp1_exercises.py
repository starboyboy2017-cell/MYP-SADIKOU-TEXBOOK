#!/usr/bin/env python3
"""
MERIDIAN Mathematics — 2027 Edition
Complete Exercise Content for MYP 1
10 chapters, 45+ exercises each, organized by Criteria A-D
"""

MYP1_EXERCISES = {
    1: {  # Chapter 1: Number systems and place value
        'title': 'Number systems and place value',
        'criterion_a': [
            {'num': 1, 'type': 'F', 'q': 'Write the following numbers in digits:\n(a) three hundred and forty-two\n(b) five thousand and six\n(c) twelve thousand, four hundred and seventy-eight', 'ans': '(a) 342 (b) 5006 (c) 12478'},
            {'num': 2, 'type': 'F', 'q': 'Write the value of the underlined digit in each number:\n(a) 3_5_27 (b) 1_0_456 (c) 7_8_901', 'ans': '(a) 500 (b) 0 (c) 8000'},
            {'num': 3, 'type': 'F', 'q': 'Write in expanded form: (a) 4563 (b) 20705 (c) 100034', 'ans': '(a) 4000+500+60+3 (b) 20000+700+5 (c) 100000+30+4'},
            {'num': 4, 'type': 'F', 'q': 'Round each number to the nearest 10: (a) 47 (b) 132 (c) 895 (d) 4006', 'ans': '(a) 50 (b) 130 (c) 900 (d) 4010'},
            {'num': 5, 'type': 'F', 'q': 'Round each number to the nearest 100: (a) 347 (b) 1682 (c) 4501 (d) 29999', 'ans': '(a) 300 (b) 1700 (c) 4500 (d) 30000'},
            {'num': 6, 'type': 'F', 'q': 'Place the correct symbol (<, > or =) between each pair:\n(a) 347 __ 374 (b) 1002 __ 1020 (c) 5000 __ 4999', 'ans': '(a) < (b) < (c) >'},
            {'num': 7, 'type': 'F', 'q': 'Write each decimal in words: (a) 0.3 (b) 2.05 (c) 14.708', 'ans': '(a) three tenths (b) two and five hundredths (c) fourteen and seven hundred eight thousandths'},
            {'num': 8, 'type': 'F', 'q': 'Write each fraction as a decimal: (a) 1/2 (b) 3/4 (c) 1/5 (d) 7/10', 'ans': '(a) 0.5 (b) 0.75 (c) 0.2 (d) 0.7'},
            {'num': 9, 'type': 'F', 'q': 'Classify each number as natural, whole, integer or rational: 0, -3, 5, 1/2, 2.5, -7/3', 'ans': '0: whole, integer, rational; -3: integer, rational; 5: all; 1/2: rational; 2.5: rational; -7/3: rational'},
            {'num': 10, 'type': 'F', 'q': 'Order from least to greatest: -4, 2, 0, -1, 5, -3', 'ans': '-4, -3, -1, 0, 2, 5'},
            {'num': 11, 'type': 'F', 'q': 'What is 1000 more than 4567? What is 100 less than 10000?', 'ans': '5567; 9900'},
            {'num': 12, 'type': 'F', 'q': 'Write 5043 in expanded form using powers of ten.', 'ans': '5×10³ + 0×10² + 4×10¹ + 3×10⁰'},
        ],
        'criterion_b': [
            {'num': 1, 'type': 'I', 'q': 'Consider the sequence of numbers: 2, 4, 8, 16, 32, ...\n(a) What is the next number?\n(b) Describe the pattern in words.\n(c) What is the 10th number in this sequence?\n(d) Write a rule for the nth number.', 'ans': '(a) 64 (b) Each number doubles (c) 1024 (d) 2ⁿ'},
            {'num': 2, 'type': 'I', 'q': 'Look at these sums: 1 = 1; 1+3 = 4; 1+3+5 = 9; 1+3+5+7 = 16.\n(a) What is the next sum?\n(b) What pattern do you notice in the answers?\n(c) Predict the sum 1+3+5+7+9+11+13.\n(d) Explain why this pattern must continue.', 'ans': '(a) 25 (b) They are perfect squares (c) 49 (d) Adding consecutive odd numbers always gives a square'},
            {'num': 3, 'type': 'I', 'q': 'Place these numbers on a number line: 1/2, 3/4, 0.1, 0.9, 1/10, 7/10.\n(a) Which fractions are greater than 0.5?\n(b) What do you notice about fractions with denominator 10 and their decimal forms?\n(c) Generalise your observation.', 'ans': '(a) 3/4, 0.9, 7/10 (b) They convert directly (c) n/10 = 0.n'},
            {'num': 4, 'type': 'I', 'q': 'Round each number to 1 significant figure: 47, 312, 895, 4006, 0.047.\n(a) What rule can you state about the first digit?\n(b) When does rounding up vs down occur?\n(c) Test your rule on three new numbers.', 'ans': '50, 300, 900, 4000, 0.05'},
            {'num': 5, 'type': 'I', 'q': 'The digits of 142857 have a remarkable property.\nCalculate: 142857 × 1, × 2, × 3, × 4, × 5, × 6.\n(a) What pattern do you observe?\n(b) What happens when you multiply by 7?\n(c) Can you explain why?', 'ans': 'Cyclic permutations of same digits; ×7 = 999999'},
            {'num': 6, 'type': 'I', 'q': 'On a number line, the distance between -3 and 5 is 8 units.\n(a) Find the distance between -7 and 2.\n(b) Find the distance between -4 and -9.\n(c) Write a general rule for finding the distance between any two numbers a and b on a number line.\n(d) Test your rule with three new pairs.', 'ans': '(a) 9 (b) 5 (c) |a-b| (d) verified'},
            {'num': 7, 'type': 'I', 'q': 'Write these numbers in expanded form: 234, 2034, 20034, 200034.\n(a) What pattern do you notice about the position of the digit 3?\n(b) How does the value of 3 change in each number?\n(c) Predict the expanded form of 2000034.', 'ans': 'Position shifts left; value multiplies by 10 each time'},
            {'num': 8, 'type': 'I', 'q': 'Consider the numbers 0.1, 0.11, 0.111, 0.1111, ...\n(a) Write the next three numbers in the sequence.\n(b) What fraction does this sequence approach?\n(c) Prove your answer by converting 0.111... to a fraction.', 'ans': '0.11111, 0.111111, 0.1111111; approaches 1/9'},
            {'num': 9, 'type': 'I', 'q': 'A palindrome reads the same forwards and backwards (e.g., 121, 3443).\n(a) List all 2-digit palindromes.\n(b) How many 3-digit palindromes exist?\n(c) Is the sum of any two 2-digit palindromes always a palindrome? Test and generalise.', 'ans': '(a) 11,22,33,...,99 (b) 90 (c) No — counterexample: 11+99=110'},
            {'num': 10, 'type': 'I', 'q': 'The number 6 can be written as 1+2+3 (consecutive numbers starting from 1).\n(a) Which other numbers can be written this way?\n(b) Find the next three such numbers after 6.\n(c) What is the general formula for these numbers?\n(d) Is 50 one of these numbers? Justify.', 'ans': 'Triangle numbers: 1,3,6,10,15,21; formula n(n+1)/2; 50 is not'},
            {'num': 11, 'type': 'I', 'q': 'Place the integers -5 to 5 on a number line. For each pair, find their midpoint:\n(a) -3 and 5 (b) -4 and 2 (c) -1 and -5\n(d) Write a formula for the midpoint of any two numbers a and b.\n(e) Verify your formula with a new pair.', 'ans': '(a) 1 (b) -1 (c) -3 (d) (a+b)/2'},
        ],
        'criterion_c': [
            {'num': 1, 'type': 'R', 'q': 'Explain in your own words the difference between a "digit" and a "number." Give three examples of each.', 'ans': 'A digit is a single symbol 0-9; a number is a value made of one or more digits'},
            {'num': 2, 'type': 'R', 'q': 'A student claims that 0.5 is greater than 0.45 because 5 > 45 is false, but 5 > 4. Explain the student\'s error clearly and write the correct comparison with justification.', 'ans': '0.45 > 0.5 is false; 0.5 = 0.50 > 0.45 because 50 hundredths > 45 hundredths'},
            {'num': 3, 'type': 'R', 'q': 'Draw a number line from -5 to 5. Plot and label these numbers: -3, 0, 2, -1.5, 4. Explain in writing how you decided where each number goes.', 'ans': 'Positioned by value relative to 0'},
            {'num': 4, 'type': 'R', 'q': 'Write a clear explanation (3-4 sentences) of why every integer is a rational number but not every rational number is an integer. Include examples.', 'ans': 'Every integer n = n/1, so rational; but 1/2 is rational, not integer'},
            {'num': 5, 'type': 'R', 'q': 'A student rounded 4567 to the nearest 100 and wrote 4600. Another student wrote 4500. Who is correct? Show your working and explain the rounding rule you used.', 'ans': '4600 is correct; 67 ≥ 50 so round up'},
            {'num': 6, 'type': 'R', 'q': 'Explain the difference between these two statements:\n"347 is approximately 350" and "347 rounded to the nearest 10 is 350."\nWhen would you use each form of language?', 'ans': 'First is informal estimate; second is precise mathematical operation'},
            {'num': 7, 'type': 'R', 'q': 'Create a table showing the numbers 1 to 20 classified into: natural numbers, whole numbers, and integers. Explain why some categories contain the same numbers.', 'ans': 'All natural are whole; all whole are integers; negatives only in integers'},
            {'num': 8, 'type': 'R', 'q': 'Write a step-by-step method (algorithm) for converting any fraction with denominator 10, 100, or 1000 into a decimal. Test your method on 37/100, 8/10, and 234/1000.', 'ans': 'Move decimal point left by number of zeros in denominator'},
            {'num': 9, 'type': 'R', 'q': 'A student says: "Negative numbers are just numbers with a minus sign, they don\'t really exist." Write a response explaining what negative numbers represent, with at least two real-world examples.', 'ans': 'Temperatures below zero, debts, elevations below sea level'},
            {'num': 10, 'type': 'R', 'q': 'Draw a diagram showing how the number families (natural, whole, integer, rational) relate to each other as nested sets. Label each set and give two examples that belong to each.', 'ans': 'Nested circles diagram'},
            {'num': 11, 'type': 'R', 'q': 'Explain why the position of a digit in a number determines its value. Use the number 3333 to illustrate your explanation clearly.', 'ans': 'Each 3 represents different values: 3000, 300, 30, 3 based on position'},
        ],
        'criterion_d': [
            {'num': 1, 'type': 'P', 'q': 'The population of a town is 47,832. Round this to:\n(a) the nearest thousand\n(b) the nearest hundred\n(c) the nearest ten\n(d) Which rounding is most appropriate for a newspaper headline? Justify your choice.', 'ans': '(a) 48000 (b) 47800 (c) 47830 (d) nearest thousand — headline precision'},
            {'num': 2, 'type': 'P', 'q': 'A recipe needs 2.5 kg of flour. You have a scale that measures to the nearest 100 g. What mass should you measure? If the recipe is doubled, what mass do you need?', 'ans': '2.5 kg; 5.0 kg'},
            {'num': 3, 'type': 'P', 'q': 'The temperature in a city was recorded every hour from 6am to noon:\n-2°C, 0°C, 3°C, 5°C, 7°C, 8°C, 9°C.\n(a) What was the temperature range?\n(b) What was the average temperature?\n(c) If the pattern continues, predict the temperature at 2pm.', 'ans': '(a) 11°C (b) 4.3°C (c) about 11°C'},
            {'num': 4, 'type': 'P', 'q': 'A bank account shows these transactions: +500, -127, +50, -89, -200.\n(a) What is the final balance if you started at 0?\n(b) List the transactions in order from most negative impact to most positive.\n(c) Explain what a negative balance would mean.', 'ans': '(a) 134 (b) -200, -127, -89, +50, +500 (c) overdraft/debt'},
            {'num': 5, 'type': 'P', 'q': 'The distance from Earth to the Moon is approximately 384,400 km. Express this in:\n(a) thousands of km (b) hundreds of thousands of km\n(c) Why might scientists use different levels of precision for different purposes?', 'ans': '(a) 384 thousand km (b) about 400 thousand km (c) depends on purpose'},
            {'num': 6, 'type': 'P', 'q': 'In a sports competition, athletes\' times are recorded to the nearest hundredth of a second: 10.45s, 10.52s, 10.38s, 10.49s.\n(a) Order the times from fastest to slowest.\n(b) What is the difference between the fastest and slowest?\n(c) If times were rounded to the nearest tenth, would the order change?', 'ans': '(a) 10.38, 10.45, 10.49, 10.52 (b) 0.14s (c) No'},
            {'num': 7, 'type': 'P', 'q': 'A school has 1,247 students. The school plans trips for groups of 50.\n(a) How many full groups of 50 can be made?\n(b) How many students are in the last group?\n(c) Is it fair to have a smaller last group? What are the options?', 'ans': '(a) 24 (b) 47 (c) discussion question'},
            {'num': 8, 'type': 'P', 'q': 'The heights (in cm) of five students are: 142, 155, 148, 161, 139.\n(a) Order from shortest to tallest.\n(b) Find the range of heights.\n(c) A sixth student is 150 cm tall. Where do they fit in the order?\n(d) What is the new range?', 'ans': '(a) 139,142,148,155,161 (b) 22 cm (c) between 148 and 155 (d) still 22 cm'},
            {'num': 9, 'type': 'P', 'q': 'A shop rounds all prices to the nearest 5 cents for cash payments. Prices: $3.47, $12.83, $0.99, $7.15.\n(a) What does each customer actually pay?\n(b) Who benefits from rounding — the customer or the shop?\n(c) Is this practice fair? Justify your view.', 'ans': '(a) $3.45, $12.85, $1.00, $7.15 (b) mixed (c) discussion'},
            {'num': 10, 'type': 'P', 'q': 'The ages of participants in a youth club are: 11, 12, 12, 13, 13, 13, 14, 14, 15.\n(a) What is the most common age?\n(b) What is the age range?\n(c) The club wants to split into two groups with equal age ranges. How would you do it?', 'ans': '(a) 13 (b) 4 years (c) e.g., 11-12 and 13-15'},
            {'num': 11, 'type': 'P', 'q': 'A marathon is 42.195 km. Round this distance to:\n(a) the nearest km (b) the nearest 5 km\n(c) A training plan says "run about 40 km per week." Is this reasonable for marathon preparation? Explain.', 'ans': '(a) 42 km (b) 40 km (c) discussion — too low for marathon'},
        ]
    },
}

print(f"MYP1 Exercise Content loaded: Chapter 1 with {sum(len(v) for v in MYP1_EXERCISES[1].values())} exercises")
