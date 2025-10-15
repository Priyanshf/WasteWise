"""
Visualizations Module
--------------------
Functions for creating visualizations of carbon footprint data.
"""

import matplotlib.pyplot as plt
import numpy as np
from constants import THRESHOLD_VALUES

def create_footprint_chart(category_footprints, total_footprint):
    """
    Create a visualization of the carbon footprint breakdown.
    
    Args:
        category_footprints (dict): Footprint values by category
        total_footprint (float): Total carbon footprint
        
    Returns:
        matplotlib.figure.Figure: The figure object containing the chart
    """
    # Create a new figure with white background
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5), facecolor='white')
    
    # Pie chart of category breakdown
    categories = list(category_footprints.keys())
    values = list(category_footprints.values())
    
    # Calculate percentages for labels
    percentages = [val / total_footprint * 100 for val in values]
    labels = [f"{cat} ({val:.1f}t, {pct:.1f}%)" for cat, val, pct in zip(categories, values, percentages)]
    
    # Create pie chart
    wedges, texts = ax1.pie(
        values, 
        wedgeprops=dict(width=0.5),
        startangle=90
    )
    
    # Create legend
    ax1.legend(
        wedges, 
        labels,
        loc="center left",
        bbox_to_anchor=(0, 0.5),
        fontsize=8
    )
    
    ax1.set_title('Carbon Footprint Breakdown', pad=20)
    
    # Bar chart comparing to thresholds
    x = np.arange(len(categories))
    width = 0.35
    
    # Get threshold values for each category
    thresholds = [THRESHOLD_VALUES[cat.lower().replace(" ", "_")] for cat in categories]
    
    # Create bars
    rects1 = ax2.bar(x - width/2, values, width, label='Your Footprint')
    rects2 = ax2.bar(x + width/2, thresholds, width, label='Threshold')
    
    # Add labels and formatting
    ax2.set_ylabel('Tonnes CO₂e')
    ax2.set_title('Comparison to Thresholds')
    ax2.set_xticks(x)
    ax2.set_xticklabels(categories, rotation=45, ha='right')
    ax2.legend()
    
    # Add value labels on bars
    def add_labels(rects):
        for rect in rects:
            height = rect.get_height()
            ax2.annotate(
                f'{height:.1f}',
                xy=(rect.get_x() + rect.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha='center', 
                va='bottom',
                fontsize=8
            )
    
    add_labels(rects1)
    add_labels(rects2)
    
    plt.tight_layout()
    
    return fig
