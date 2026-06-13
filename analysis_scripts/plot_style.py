"""
plot_style.py
Centralised styling for all figures (matplotlib).
Matches the specifications from config_figures.yaml and manuscript.
"""

import matplotlib.pyplot as plt
import matplotlib as mpl

def set_style():
    """
    Apply global matplotlib style for TLAP figures.
    Font: Arial, sizes as per manuscript, etc.
    """
    # Use Arial (fallback to sans-serif)
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica', 'DejaVu Sans']
    
    # Font sizes
    plt.rcParams['font.size'] = 8
    plt.rcParams['axes.labelsize'] = 9
    plt.rcParams['xtick.labelsize'] = 7
    plt.rcParams['ytick.labelsize'] = 7
    plt.rcParams['legend.fontsize'] = 8
    plt.rcParams['axes.titlesize'] = 9
    
    # Line widths
    plt.rcParams['lines.linewidth'] = 1.2
    plt.rcParams['axes.linewidth'] = 0.5
    plt.rcParams['xtick.major.width'] = 0.5
    plt.rcParams['ytick.major.width'] = 0.5
    
    # Markers
    plt.rcParams['lines.markersize'] = 4
    
    # Figure size defaults (can be overridden)
    plt.rcParams['figure.figsize'] = (3.54, 2.76)  # 90x70 mm
    
    # Colour cycle (optional)
    plt.rcParams['axes.prop_cycle'] = plt.cycler(color=['#1f77b4', '#d62728', '#2ca02c', '#ff7f0e', '#9467bd'])
    
    # Other
    plt.rcParams['figure.dpi'] = 150
    plt.rcParams['savefig.dpi'] = 300
    plt.rcParams['savefig.bbox'] = 'tight'

def get_colors():
    """Return dictionary of standard colors used in the manuscript."""
    return {
        'blue': '#1f77b4',
        'red': '#d62728',
        'green': '#2ca02c',
        'grey': '#808080',
        'light_blue': '#add8e6',
        'light_red': '#ffb6c1',
        'light_grey': '#f0f0f0'
    }

def get_line_thickness():
    return {'main': 1.2, 'thin': 0.5, 'dashed': 2.0}

def get_marker_sizes():
    return {'small': 2, 'medium': 4, 'large': 6}

if __name__ == "__main__":
    set_style()
    print("Plot style applied. Run this before creating any figure.")