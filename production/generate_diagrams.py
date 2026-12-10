#!/usr/bin/env python3
"""
MERIDIAN Mathematics 2027 — Professional Diagram Generator
Creates all mathematical diagrams needed for the coursebooks
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Circle, Rectangle, FancyArrowPatch, Arc
from matplotlib.lines import Line2D
import os

OUTPUT_DIR = '/home/user/MYP-SADIKOU-TEXBOOK/production/diagrams'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_fig(fig, name, dpi=200):
    path = os.path.join(OUTPUT_DIR, f'{name}.png')
    fig.savefig(path, dpi=dpi, bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.close(fig)
    return path

# ============================================================
# MYP 1 DIAGRAMS
# ============================================================

# 1. Number line
fig, ax = plt.subplots(figsize=(14, 2))
ax.set_xlim(-6, 11)
ax.set_ylim(-1, 1)
ax.axhline(y=0, color='black', linewidth=1.5, xmin=0.02, xmax=0.98)
ax.annotate('', xy=(10.8, 0), xytext=(10.5, 0),
           arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
for i in range(-5, 11):
    ax.plot([i, i], [-0.15, 0.15], 'k-', linewidth=1.2)
    ax.text(i, -0.35, str(i), ha='center', va='top', fontsize=11, fontfamily='serif')
ax.text(10.7, 0.2, '', fontsize=10)
ax.axis('off')
save_fig(fig, 'myp1_number_line')

# 2. Nested number sets (Venn-style)
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
# Rational (outermost)
ellipse_rat = plt.matplotlib.patches.Ellipse((5, 3), 9, 5, fill=False, edgecolor='blue', linewidth=2)
ax.add_patch(ellipse_rat)
ax.text(0.5, 5.3, 'Rational ℚ', fontsize=11, color='blue', fontweight='bold')
# Integer
ellipse_int = plt.matplotlib.patches.Ellipse((5, 3), 7, 3.5, fill=False, edgecolor='green', linewidth=2)
ax.add_patch(ellipse_int)
ax.text(1.5, 4.5, 'Integer ℤ', fontsize=11, color='green', fontweight='bold')
# Whole
ellipse_whole = plt.matplotlib.patches.Ellipse((5, 3), 5, 2.2, fill=False, edgecolor='orange', linewidth=2)
ax.add_patch(ellipse_whole)
ax.text(2.5, 3.9, 'Whole', fontsize=11, color='orange', fontweight='bold')
# Natural
ellipse_nat = plt.matplotlib.patches.Ellipse((5, 3), 3, 1.2, fill=False, edgecolor='red', linewidth=2)
ax.add_patch(ellipse_nat)
ax.text(3.5, 3.4, 'Natural ℕ', fontsize=11, color='red', fontweight='bold')
ax.axis('off')
save_fig(fig, 'myp1_number_sets')

# 3. Coordinate system
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-6, 6)
ax.set_ylim(-6, 6)
ax.axhline(y=0, color='black', linewidth=1.2)
ax.axvline(x=0, color='black', linewidth=1.2)
ax.annotate('', xy=(5.8, 0), xytext=(5.5, 0), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.annotate('', xy=(0, 5.8), xytext=(0, 5.5), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.set_xticks(range(-5, 6))
ax.set_yticks(range(-5, 6))
ax.grid(True, alpha=0.3)
ax.text(5.5, -0.5, 'x', fontsize=14, style='italic')
ax.text(0.3, 5.5, 'y', fontsize=14, style='italic')
ax.text(0.2, -0.5, 'O', fontsize=12)
ax.set_aspect('equal')
save_fig(fig, 'myp1_coordinate_system')

# 4. Bar chart example
fig, ax = plt.subplots(figsize=(10, 6))
categories = ['Walk', 'Bus', 'Car', 'Bicycle', 'Other']
values = [12, 8, 15, 3, 2]
colors = ['#4a90e2', '#50c878', '#e74c3c', '#f39c12', '#9b59b6']
bars = ax.bar(categories, values, color=colors, edgecolor='black', linewidth=1)
for bar, val in zip(bars, values):
    ax.text(bar.get_x() + bar.get_width()/2., val + 0.3, str(val), ha='center', fontsize=12, fontweight='bold')
ax.set_title('How Students Travel to School', fontsize=14, fontweight='bold')
ax.set_ylabel('Number of Students')
ax.set_ylim(0, 20)
ax.grid(axis='y', alpha=0.3)
save_fig(fig, 'myp1_bar_chart')

# 5. Pie chart example
fig, ax = plt.subplots(figsize=(8, 8))
labels = ['Maths', 'English', 'Science', 'Art', 'Other']
sizes = [25, 30, 20, 15, 10]
colors = ['#4a90e2', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.0f%%', colors=colors, startangle=90, textprops={'fontsize': 12})
ax.set_title('Student Subject Preferences', fontsize=14, fontweight='bold')
save_fig(fig, 'myp1_pie_chart')

# 6. Triangle with labeled angles
fig, ax = plt.subplots(figsize=(8, 8))
vertices = [(1, 1), (7, 1), (4, 6)]
triangle = Polygon(vertices, fill=False, edgecolor='black', linewidth=2)
ax.add_patch(triangle)
labels = ['A', 'B', 'C']
offsets = [(-0.4, -0.4), (0.3, -0.4), (0, 0.3)]
for v, label, offset in zip(vertices, labels, offsets):
    ax.text(v[0]+offset[0], v[1]+offset[1], label, fontsize=14, fontweight='bold')
    ax.plot(v[0], v[1], 'ko', markersize=6)
ax.set_xlim(-1, 9)
ax.set_ylim(-1, 8)
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)
ax.set_title('Triangle ABC', fontsize=12)
save_fig(fig, 'myp1_triangle_labeled')

# 7. Rectangle with dimensions
fig, ax = plt.subplots(figsize=(10, 6))
rect = Rectangle((1, 1), 6, 3, fill=False, edgecolor='black', linewidth=2)
ax.add_patch(rect)
ax.text(4, 0.5, '6 cm', ha='center', fontsize=12)
ax.text(0.3, 2.5, '3 cm', va='center', fontsize=12, rotation=90)
# Dimension lines
ax.annotate('', xy=(7, 0.7), xytext=(1, 0.7), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
ax.annotate('', xy=(0.7, 4), xytext=(0.7, 1), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
ax.set_xlim(-0.5, 9)
ax.set_ylim(-0.5, 5.5)
ax.set_aspect('equal')
ax.axis('off')
save_fig(fig, 'myp1_rectangle_dims')

# 8. Circle with radius and diameter
fig, ax = plt.subplots(figsize=(8, 8))
circle = Circle((4, 4), 3, fill=False, edgecolor='black', linewidth=2)
ax.add_patch(circle)
# Center
ax.plot(4, 4, 'ko', markersize=6)
ax.text(4.2, 3.7, 'O', fontsize=12, fontweight='bold')
# Radius
ax.plot([4, 7], [4, 4], 'b-', linewidth=2)
ax.text(5.3, 4.2, 'r', fontsize=12, color='blue', fontweight='bold')
# Diameter
ax.plot([1, 7], [4, 4], 'r--', linewidth=1.5, alpha=0.5)
ax.set_xlim(0, 8)
ax.set_ylim(0, 8)
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)
save_fig(fig, 'myp1_circle_radius')

# 9. Venn diagram (two sets)
fig, ax = plt.subplots(figsize=(10, 6))
circle1 = plt.matplotlib.patches.Circle((3.5, 3), 2, fill=False, edgecolor='blue', linewidth=2)
circle2 = plt.matplotlib.patches.Circle((6.5, 3), 2, fill=False, edgecolor='red', linewidth=2)
ax.add_patch(circle1)
ax.add_patch(circle2)
ax.text(2, 5.2, 'A', fontsize=14, color='blue', fontweight='bold')
ax.text(7.5, 5.2, 'B', fontsize=14, color='red', fontweight='bold')
ax.text(5, 3, 'A∩B', fontsize=11, ha='center')
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis('off')
save_fig(fig, 'myp1_venn_two_sets')

# 10. Parallel lines with transversal
fig, ax = plt.subplots(figsize=(10, 8))
ax.plot([0, 10], [6, 6], 'k-', linewidth=2)
ax.plot([0, 10], [2, 2], 'k-', linewidth=2)
ax.plot([3, 7], [0, 8], 'k-', linewidth=2)
# Angle arcs
ax.text(3.5, 5.5, 'a', fontsize=12, fontweight='bold')
ax.text(6.5, 5.5, 'b', fontsize=12, fontweight='bold')
ax.text(3.5, 2.5, 'c', fontsize=12, fontweight='bold')
ax.text(6.5, 2.5, 'd', fontsize=12, fontweight='bold')
ax.text(1, 6.2, 'l', fontsize=12, style='italic')
ax.text(1, 2.2, 'm', fontsize=12, style='italic')
ax.text(7.2, 7.5, 't', fontsize=12, style='italic')
ax.set_xlim(-0.5, 10.5)
ax.set_ylim(-0.5, 8.5)
ax.axis('off')
save_fig(fig, 'myp1_parallel_lines')

# 11. Square numbers visual
fig, ax = plt.subplots(figsize=(12, 4))
for n in range(1, 6):
    for i in range(n):
        for j in range(n):
            rect = Rectangle((i + n*(n-1)/2 + n*0.3, j), 0.9, 0.9, 
                           facecolor='#4a90e2', edgecolor='black', linewidth=1)
            ax.add_patch(rect)
    ax.text(n*(n-1)/2 + n*0.3 + n/2 - 0.5, -0.5, f'{n}²={n*n}', 
           ha='center', fontsize=12, fontweight='bold')
ax.set_xlim(-1, 18)
ax.set_ylim(-1, 6)
ax.set_aspect('equal')
ax.axis('off')
save_fig(fig, 'myp1_square_numbers')

# 12. Fraction bars
fig, ax = plt.subplots(figsize=(12, 6))
fractions = [(1, 2), (1, 3), (1, 4), (2, 3), (3, 4)]
for idx, (num, den) in enumerate(fractions):
    y_pos = 5 - idx
    for i in range(den):
        color = '#4a90e2' if i < num else 'lightgray'
        rect = Rectangle((1 + i*1.5, y_pos), 1.4, 0.8, 
                       facecolor=color, edgecolor='black', linewidth=1)
        ax.add_patch(rect)
    ax.text(0.3, y_pos + 0.4, f'{num}/{den}', fontsize=12, va='center')
ax.set_xlim(0, 12)
ax.set_ylim(0, 7)
ax.axis('off')
save_fig(fig, 'myp1_fraction_bars')

print(f"Generated {len(os.listdir(OUTPUT_DIR))} diagrams in {OUTPUT_DIR}")
