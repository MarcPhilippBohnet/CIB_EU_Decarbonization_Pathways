"""
Replication code for Figure 6 (main paper): Overview of single-intervention results.

For each of the five policy-relevant descriptor states (A2, B2, E2, G2, O2),
shows how many descriptor states remain unchanged relative to the original
consistent scenario after forcing that single intervention — separately for
the >3°C scenario (left, brown) and the 1.5°C scenario (right, green).

The x-axis represents the number of unchanged states (0–15), mirrored so that
the centre (0) is the no-change baseline and values spread outward.

Data source: results from ScenarioWizard software (hardcoded below).

Output:
  Outputs/results/main_paper/figure_6.pdf
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from PATHS import PATH_TO_OUTPUT

brown = (0.6, 0.4, 0.2, 0.3)
green = (0.0, 0.6, 0.0, 0.3)
brown_highlight = (0.6, 0.4, 0.2, 0.5)
green_highlight = (0.0, 0.6, 0.0, 0.5)

descriptions = [
    'a2: EU green financial policies will be ambitious',
    'b2: ECB will adopt a climate mandate',
    'e2: EU CO2 prices will be high (above 150€)',
    'g2: Comprehensive climate risk data will be available',
    'o2: EU climate policies will be stable and predictable over time'
]

# this data is hardcoded and based on the results that we get from the Scenario Wizard for the
# single intervention anaylsis. The values represent the number of unchanged states.
data = {
    'descriptions': descriptions,
    'scenario1': [np.nan, np.nan, -12, np.nan, -15],
    'scenario2': [15, 15, 15, 15, 14]
}
df = pd.DataFrame(data)

fig, ax = plt.subplots(figsize=(14, 2.5))

for i, row in df.iterrows():
    y = i + 1
    current_state_x = 0
    scenario1_x = row['scenario1']
    scenario2_x = row['scenario2']

    ax.scatter(scenario1_x, y, color=brown_highlight, label='Scenario 1' if i == 0 else "")
    ax.scatter(scenario2_x, y, color=green_highlight, label='Scenario 2' if i == 0 else "")

    ax.plot([current_state_x, scenario1_x], [y, y], color=brown, linewidth=1)
    ax.plot([current_state_x, scenario2_x], [y, y], color=green, linewidth=1)

ticks = list(range(-15, 16))
tick_labels = [str(15 - abs(abs(x) - 15)) for x in ticks]
ax.set_xticks(ticks)
ax.set_xticklabels(tick_labels, fontsize=7)
ax.set_xlim([-16, 16])
ax.set_yticks([])

x_text_offset = -17
for i, description in enumerate(reversed(df['descriptions']), start=1):
    ax.text(x_text_offset, i, description, ha='right', va='center', fontsize=8)

ax.axvline(x=0, color='black')
ax.set_xlabel('# Unchanged States')
ax.text(-16, -1.5, '>3°C Scenario', ha='center', va='center', fontsize=10)
ax.text(16, -1.5, '1.5°C Scenario', ha='center', va='center', fontsize=10)
ax.set_ylim([0, len(df) + 1])

plt.grid(True)
plt.tight_layout()
os.makedirs(os.path.join(PATH_TO_OUTPUT, 'results', 'main_paper'), exist_ok=True)
plt.savefig(os.path.join(PATH_TO_OUTPUT, 'results/main_paper/figure_6.pdf'))
plt.close()
