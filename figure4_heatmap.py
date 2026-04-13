"""
Replication code for Figure 4 (main paper): Expert disagreement heatmap.

For each pair of descriptors (A–O), computes the mean standard deviation of
expert scores across the two descriptor states (e.g. a1→b1 and a2→b2),
producing a condensed 15x15 heatmap. Higher values indicate more disagreement
among experts about the direction or strength of the cross-impact.

Input:
  Inputs/expert_answers/experts_answers.csv

Output:
  Outputs/results/main_paper/figure_4.pdf
"""

import pandas as pd
import numpy as np
import os
import seaborn as sns
import matplotlib.pyplot as plt
from PATHS import PATH_TO_OUTPUT, PATH_TO_INPUT
from descriptor_config import descriptors, descriptor_states

variables = descriptor_states


def get_base_variable(var):
    """Return the letter identifier (e.g. 'a') from a descriptor state string."""
    return var.split(':')[0][0]

# Create a dataframe
data = {
    'VariableX': [var_x for var_x in variables for _ in range(len(variables))],
    'VariableY': [var_y for _ in range(len(variables)) for var_y in variables],
}

df = pd.DataFrame(data)

# Extract 'source' and 'destination' from 'VariableX' and 'VariableY'
df['source'] = df['VariableX'].str.split(':').str[0]
df['destination'] = df['VariableY'].str.split(':').str[0]
# Filter out rows where the first character in 'source' and 'destination' are the same
df = df[df['source'].str[0] != df['destination'].str[0]]

# Merge with expert data
experts_df = pd.read_csv(os.path.join(PATH_TO_INPUT, 'expert_answers/experts_answers.csv'))
df = df.merge(experts_df, on=['source', 'destination'], how='left')

# Define score columns
score_columns = [f'Score_{i}' for i in range(1, 21)]

# Calculate standard deviation across score columns
score_data = df[score_columns]
row_std = np.nanstd(score_data, axis=1)
df['std'] = row_std

# Add base variable columns
df['base_source'] = df['source'].apply(get_base_variable)
df['base_destination'] = df['destination'].apply(get_base_variable)

# Group by base variables and calculate mean standard deviation
condensed_df = df.groupby(['base_source', 'base_destination'])['std'].mean().reset_index()

# Pivot the condensed dataframe
heatmap_data = condensed_df.pivot(index='base_source', columns='base_destination', values='std')

# Create the heatmap with increased figure size for better label visibility
plt.figure(figsize=(20, 14))  # Increased figure size
ax = sns.heatmap(heatmap_data,
                 cmap='viridis',
                 annot=True,
                 fmt=".2f",
                 cbar=True,
                 annot_kws={"size": 14},
                 linewidths=0.5,
                 linecolor='lightgray',
                 cbar_kws={'label': 'Standard deviation'})

# Use the new detailed labels
x_labels = [descriptors[col] for col in heatmap_data.columns]
y_labels = [descriptors[idx] for idx in heatmap_data.index]

# Adjust label parameters for better readability
ax.set_xticklabels(x_labels, rotation=45, ha="right", fontsize=14)
ax.set_yticklabels(y_labels, rotation=0, fontsize=14)

# Add custom axis labels
plt.xlabel('Direct effect on', fontsize=18, labelpad=10)  # Add x-axis label
plt.ylabel('Direct effect of', fontsize=18, labelpad=10)  # Add y-axis label
plt.tight_layout()

os.makedirs(os.path.join(PATH_TO_OUTPUT, 'results', 'main_paper'), exist_ok=True)
plt.savefig(os.path.join(PATH_TO_OUTPUT, 'results/main_paper/figure_4.pdf'),
            bbox_inches='tight',
            dpi=300)
plt.close()
