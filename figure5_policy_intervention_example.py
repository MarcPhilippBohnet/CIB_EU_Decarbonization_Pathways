"""
Replication code for Figure 5 (main paper): Policy intervention example.

Shows the same two consistent scenarios as Figure 2, with a red frame and
arrow highlighting descriptor O (credibility of EU climate policies) to
illustrate how a single policy intervention (forcing O2) shifts the system
from the >3°C scenario to the 1.5°C scenario.

Output:
  Outputs/results/main_paper/figure_5.pdf
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch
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
        'New scenario due to intervention\n(1.5°C Scenario)',
        ha='center', va='bottom', fontsize=14, color='black', weight='bold')

# Red frames around row O (last descriptor, index 14, plotted at position 0 when reversed)
row_o_index = 0
bottom_o = (height + space) * row_o_index

red_frame_1 = patches.Rectangle((0.5, bottom_o), width=box_width, height=height,
                                edgecolor='red', facecolor='none', linewidth=2.5)
ax.add_patch(red_frame_1)

red_frame_2 = patches.Rectangle((8.9, bottom_o), width=box_width, height=height,
                                edgecolor='red', facecolor='none', linewidth=2.5)
ax.add_patch(red_frame_2)

# Arrow from O1 box to O2 box
arrow = FancyArrowPatch(
    (0.5 + box_width, bottom_o + height / 2),
    (8.9, bottom_o + height / 2),
    arrowstyle='-|>',
    color='black',
    linewidth=2,
    mutation_scale=20
)
ax.add_patch(arrow)

ax.set_xlim(0, 16.9)
ax.set_ylim(0, (height + space) * max(len(scenario_1), len(scenario_2)) + 2 * space)
ax.axis('off')

plt.tight_layout()
os.makedirs(os.path.join(PATH_TO_OUTPUT, 'results', 'main_paper'), exist_ok=True)
plt.savefig(os.path.join(PATH_TO_OUTPUT, 'results/main_paper/figure_5.pdf'))
plt.close()
