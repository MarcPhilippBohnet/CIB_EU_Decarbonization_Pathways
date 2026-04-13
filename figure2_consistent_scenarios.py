"""
Replication code for Figure 2 (main paper): The two consistent CIB scenarios.

Displays the two consistent scenarios identified by the Cross-Impact Balances
analysis as a side-by-side layout of colour-coded descriptor state boxes:
  - Left column  (brown): >3°C Scenario
  - Right column (green): 1.5°C Scenario

Output:
  Outputs/results/main_paper/figure_2.pdf
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os
from PATHS import PATH_TO_OUTPUT
from consistent_scenario_config import scenario_1, scenario_2

# Define colors with alpha=0.1
brown = (0.6, 0.4, 0.2, 0.1)
green = (0.0, 0.6, 0.0, 0.1)

# Settings for box size, spacing, and color
height = 0.6
space = 0.1
box_width = 7.0


def add_scenario_boxes(scenario, x_offset, base_color, text_color, highlight_color,
                       highlight_indices=[], ax=None):
    """Draw a column of descriptor state boxes."""
    num_items = len(scenario)
    for i, state in enumerate(reversed(scenario)):
        if (num_items - 1 - i) in highlight_indices:
            box_color = highlight_color
        else:
            box_color = base_color
        bottom = (height + space) * i
        rect = patches.Rectangle((x_offset, bottom), width=box_width, height=height,
                                 edgecolor=box_color, facecolor=box_color)
        ax.add_patch(rect)
        ax.text(x_offset + 0.1, bottom + height / 2, state, va='center', color=text_color,
                fontsize=10, wrap=True, ha='left')


fig, ax = plt.subplots(figsize=(16, 10))

add_scenario_boxes(scenario=scenario_1, x_offset=0.5, base_color=brown, text_color='black',
                   highlight_color=brown, highlight_indices=[], ax=ax)

add_scenario_boxes(scenario=scenario_2, x_offset=8.9, base_color=green, text_color='black',
                   highlight_color=green, highlight_indices=[], ax=ax)

ax.text(0.5 + box_width / 2, (height + space) * len(scenario_1) + space,
        '>3°C Scenario', ha='center', va='bottom', fontsize=14, color='black', weight='bold')

ax.text(8.9 + box_width / 2, (height + space) * len(scenario_2) + space,
        '1.5°C Scenario', ha='center', va='bottom', fontsize=14, color='black', weight='bold')

ax.set_xlim(0, 16.9)
ax.set_ylim(0, (height + space) * max(len(scenario_1), len(scenario_2)) + 2 * space)
ax.axis('off')

plt.tight_layout()
plt.savefig(os.path.join(PATH_TO_OUTPUT, 'results/main_paper/figure_2.pdf'))
plt.close()
