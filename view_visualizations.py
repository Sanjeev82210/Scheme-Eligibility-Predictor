"""
Simple script to view data visualizations
Opens each visualization plot in a window
"""

import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os
from pathlib import Path

# Get all PNG files from static/plots
plots_dir = Path("static/plots")
plot_files = sorted(plots_dir.glob("*.png"))

if not plot_files:
    print("❌ No visualization files found!")
    print("   Run 'python app_enhanced.py' first to generate visualizations.")
    exit(1)

print(f"\n✓ Found {len(plot_files)} visualization files\n")

# Display each plot
for idx, plot_file in enumerate(plot_files, 1):
    print(f"[{idx}/{len(plot_files)}] Displaying: {plot_file.name}")
    
    # Read and display image
    img = mpimg.imread(str(plot_file))
    
    plt.figure(figsize=(12, 8))
    plt.imshow(img)
    plt.axis('off')
    plt.title(plot_file.stem.replace('_', ' ').title(), fontsize=16, fontweight='bold')
    plt.tight_layout()
    
    # Show the plot (close window to see next plot)
    plt.show()
    
    print(f"   ✓ Close the window to see the next plot...\n")

print("✅ All visualizations displayed!")
