"""
MERIDIAN Mathematics - Professional Diagram Generator
Creates mathematically accurate diagrams using matplotlib
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Circle, Rectangle, FancyArrowPatch
import os

class DiagramGenerator:
    def __init__(self, output_dir='diagrams'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def create_number_line(self, start=-5, end=10, filename='number_line.png'):
        """Create a professional number line diagram"""
        fig, ax = plt.subplots(figsize=(12, 2))
        ax.set_xlim(start - 1, end + 1)
        ax.set_ylim(-1, 1)
        
        # Draw the line
        ax.axhline(y=0, color='black', linewidth=1.5, xmin=0.05, xmax=0.95)
        
        # Add ticks and labels
        for i in range(start, end + 1):
            ax.plot([i, i], [-0.2, 0.2], 'k-', linewidth=1)
            ax.text(i, -0.4, str(i), ha='center', va='top', fontsize=11)
        
        # Add arrow at right end
        ax.annotate('', xy=(end + 0.8, 0), xytext=(end + 0.5, 0),
                   arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
        
        ax.axis('off')
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        return filepath
    
    def create_coordinate_system(self, x_range=(-5, 5), y_range=(-5, 5), 
                                  filename='coordinate_system.png'):
        """Create a professional coordinate system"""
        fig, ax = plt.subplots(figsize=(8, 8))
        ax.set_xlim(x_range[0] - 0.5, x_range[1] + 0.5)
        ax.set_ylim(y_range[0] - 0.5, y_range[1] + 0.5)
        
        # Draw axes
        ax.axhline(y=0, color='black', linewidth=1.2)
        ax.axvline(x=0, color='black', linewidth=1.2)
        
        # Add arrows
        ax.annotate('', xy=(x_range[1] + 0.4, 0), xytext=(x_range[1] + 0.1, 0),
                   arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
        ax.annotate('', xy=(0, y_range[1] + 0.4), xytext=(0, y_range[1] + 0.1),
                   arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
        
        # Add grid
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_xticks(range(x_range[0], x_range[1] + 1))
        ax.set_yticks(range(y_range[0], y_range[1] + 1))
        
        # Label axes
        ax.text(x_range[1] + 0.3, -0.4, 'x', fontsize=12, style='italic')
        ax.text(0.3, y_range[1] + 0.3, 'y', fontsize=12, style='italic')
        ax.text(0.2, -0.4, 'O', fontsize=11)
        
        ax.set_aspect('equal')
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        return filepath
    
    def create_function_graph(self, func, x_range=(-5, 5), filename='function.png',
                             label='f(x)', color='blue'):
        """Plot a mathematical function"""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        x = np.linspace(x_range[0], x_range[1], 500)
        y = func(x)
        
        ax.plot(x, y, color=color, linewidth=2, label=label)
        ax.axhline(y=0, color='black', linewidth=1)
        ax.axvline(x=0, color='black', linewidth=1)
        
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=12)
        ax.set_xlabel('x', fontsize=12)
        ax.set_ylabel('y', fontsize=12)
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        return filepath
    
    def create_bar_chart(self, categories, values, title='Bar Chart', 
                        filename='bar_chart.png'):
        """Create a professional bar chart"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        bars = ax.bar(categories, values, color='#4a90e2', edgecolor='black', linewidth=1)
        
        # Add value labels on bars
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{value}', ha='center', va='bottom', fontsize=11)
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('Categories', fontsize=12)
        ax.set_ylabel('Values', fontsize=12)
        ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        return filepath
    
    def create_pie_chart(self, labels, sizes, title='Pie Chart', filename='pie_chart.png'):
        """Create a professional pie chart"""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        colors = ['#4a90e2', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                         colors=colors[:len(labels)], 
                                         startangle=90,
                                         textprops={'fontsize': 11})
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        return filepath
    
    def create_geometric_shape(self, shape_type='triangle', vertices=None, 
                              filename='shape.png', labels=None):
        """Create geometric shapes with labels"""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        if shape_type == 'triangle' and vertices:
            polygon = Polygon(vertices, fill=False, edgecolor='black', linewidth=2)
            ax.add_patch(polygon)
            
            # Add vertex labels
            if labels:
                for i, (v, label) in enumerate(zip(vertices, labels)):
                    offset_x = 0.3 if v[0] > 0 else -0.3
                    offset_y = 0.3 if v[1] > 0 else -0.3
                    ax.text(v[0] + offset_x, v[1] + offset_y, label, 
                           fontsize=12, fontweight='bold')
        
        ax.set_xlim(-6, 6)
        ax.set_ylim(-6, 6)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.axhline(y=0, color='gray', linewidth=0.5)
        ax.axvline(x=0, color='gray', linewidth=0.5)
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        return filepath

# Initialize diagram generator
diagram_gen = DiagramGenerator()
print("Diagram generator initialized")
