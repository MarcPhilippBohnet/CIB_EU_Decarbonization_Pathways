"""
Replication code for Figure 3 (main paper): Radar chart comparing the two
consistent CIB scenarios across five workshop evaluation dimensions.

Workshop participants rated each descriptor state on five dimensions:
  - No Transition Risk
  - Financial Stability
  - Political Stability
  - Probability of Occurrence
  - Social Coherence

Scores are averaged across all descriptor states belonging to each scenario,
then plotted as overlapping spider-web (radar) charts with dimension labels
displayed outside the circle at each axis point.

Input:
  Inputs/workshop_dimensions.csv

Output:
  Outputs/results/main_paper/figure_3.pdf
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from PATHS import PATH_TO_INPUT, PATH_TO_OUTPUT
from consistent_scenario_config import scenario_1, scenario_2

# ---------------------------------------------------------------------------
# Load and prepare workshop dimension data
# ---------------------------------------------------------------------------
dimensions = pd.read_csv(os.path.join(PATH_TO_INPUT, 'workshop_dimensions.csv'),
                         dtype={'Future realization of descriptor': str})
dimensions.rename(columns={'Transition Risk': 'No Transition Risk'}, inplace=True)

numeric_columns = ['No Transition Risk', 'Financial Stability', 'Political Stability',
                   'Probability of Occurance', 'Social Coherence']

# Display labels (one line each, matching the paper)
axis_labels = ['No Transition Risk', 'Financial Stability', 'Political Stability',
               'Probability of Occurrence', 'Social Coherence']

for col in numeric_columns:
    dimensions[col] = pd.to_numeric(dimensions[col], errors='coerce').fillna(0).astype(float)

# Strip newlines from scenario lists for matching
scenario_1_flat = [s.replace('\n', '') for s in scenario_1]
scenario_2_flat = [s.replace('\n', '') for s in scenario_2]

# Subset data for each scenario and calculate means
dimensions_scenario1 = dimensions[dimensions['Future realization of descriptor'].isin(scenario_1_flat)]
dimensions_scenario2 = dimensions[dimensions['Future realization of descriptor'].isin(scenario_2_flat)]

dimensions_scenario1_mean = dimensions_scenario1.drop('Future realization of descriptor', axis=1).mean().to_frame().T
dimensions_scenario2_mean = dimensions_scenario2.drop('Future realization of descriptor', axis=1).mean().to_frame().T

# ---------------------------------------------------------------------------
# Set up radar chart angles
# ---------------------------------------------------------------------------
n = len(numeric_columns)
angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
angles += angles[:1]  # close the loop

# ---------------------------------------------------------------------------
# Plot
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(19.2, 10.8), subplot_kw=dict(polar=True))

lines = []
labels_legend = []

# Plot >3°C Scenario (brown/dark red)
stats1 = dimensions_scenario1_mean[numeric_columns].values[0]
stats1 = np.concatenate((stats1, [stats1[0]]))
ax.fill(angles, stats1, color='brown', alpha=0.1)
line1 = ax.plot(angles, stats1, color='brown', linewidth=2)[0]
lines.append(line1)
labels_legend.append('>3°C Scenario')

# Plot 1.5°C Scenario (green)
stats2 = dimensions_scenario2_mean[numeric_columns].values[0]
stats2 = np.concatenate((stats2, [stats2[0]]))
ax.fill(angles, stats2, color='green', alpha=0.1)
line2 = ax.plot(angles, stats2, color='green', linewidth=2)[0]
lines.append(line2)
labels_legend.append('1.5°C Scenario')

# ---------------------------------------------------------------------------
# Axis formatting
# ---------------------------------------------------------------------------
ax.set_ylim(-10, 10)
ax.set_rticks([-10, -5, 0, 5, 10])
ax.set_yticklabels([])
ax.grid(True, color='grey', alpha=0.3)

# Remove default tick labels — we add custom ones below
ax.set_xticks(angles[:-1])
ax.set_xticklabels([])

# Red circle at value 0 (neutral line)
circle = Circle((0, 0), 10, transform=ax.transData._b,
                color='red', fill=False, linestyle='-', linewidth=1)
ax.add_artist(circle)

# ---------------------------------------------------------------------------
# Add dimension labels outside the chart at each axis tip.
# On polar axes ax.text(theta, r, ...) places text at polar coordinate (theta, r).
# We use r=12 (beyond the scale max of 10) so labels appear outside the ring.
# Horizontal alignment is adjusted based on which side of the chart each label falls.
# ---------------------------------------------------------------------------
# Place labels at r=12 to ensure they clear the outer circle (scale max = 10)
label_radius = 12

for angle, label in zip(angles[:-1], axis_labels):
    # Left side of chart
    if np.pi / 2 < angle < 3 * np.pi / 2:
        ha = 'right'
    # Right side
    elif angle < np.pi / 2 or angle > 3 * np.pi / 2:
        ha = 'left'
    else:
        ha = 'center'

    ax.text(angle, label_radius, label,
            ha=ha, va='center',
            fontsize=12)

# ---------------------------------------------------------------------------
# Legend and save
# ---------------------------------------------------------------------------
ax.legend(lines, labels_legend, loc='upper right', bbox_to_anchor=(1.15, 1.15),
          fontsize=14)

os.makedirs(os.path.join(PATH_TO_OUTPUT, 'results', 'main_paper'), exist_ok=True)
plt.savefig(os.path.join(PATH_TO_OUTPUT, 'results/main_paper/figure_3.pdf'), dpi=100,
            bbox_inches='tight')
plt.close()
