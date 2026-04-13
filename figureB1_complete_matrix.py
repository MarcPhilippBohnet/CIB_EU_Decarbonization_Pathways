"""
Replication code for Figure B1 (Appendix B): Complete 30x30 CIB matrix.

Builds the full 30x30 matrix of average expert scores across all descriptor
state pairs (a1-o2). Missing values are filled using the letter-to-letter
group mean (linearisation rule). Cells are displayed as white (value present)
or grey (excluded same-letter pair), with the average score annotated.

Input:
  Inputs/expert_answers/experts_answers.csv

Output:
  Outputs/results/appendix/figure_B1.png
"""

import os
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from PATHS import PATH_TO_OUTPUT, PATH_TO_INPUT
from descriptor_config import descriptor_states

# ---------------------------
# 1. Load descriptor states
# ---------------------------
variables = descriptor_states

# ---------------------------
# 2. Create Initial DataFrame Structure
# ---------------------------
# Generate all possible pairs where 'source' and 'destination' start with different letters
data = {
    'VariableX': [var_x for var_x in variables for _ in range(len(variables))],
    'VariableY': [var_y for _ in range(len(variables)) for var_y in variables],
}

df = pd.DataFrame(data)

# ---------------------------
# 3. Extract 'source' and 'destination'
# ---------------------------
# Extract the identifier (e.g., 'a1') from the full variable name
df['source'] = df['VariableX'].str.split(':').str[0]
df['destination'] = df['VariableY'].str.split(':').str[0]

# ---------------------------
# 4. Filter Out Rows with Same Starting Letter
# ---------------------------
# Remove pairs where both variables start with the same letter (e.g., 'a1' vs 'a2')
df = df[df['source'].str[0] != df['destination'].str[0]]

# ---------------------------
# 5. Merge with Experts' Answers
# ---------------------------
# Load the 'experts_answers.csv' file into a DataFrame
# Ensure that 'experts_answers.csv' has columns named 'source', 'destination', and 'Score_1' to 'Score_21'
experts_df = pd.read_csv(os.path.join(PATH_TO_INPUT, 'expert_answers/experts_answers.csv'))

# Merge on 'source' and 'destination'
df = df.merge(experts_df, on=['source', 'destination'], how='left')

# ---------------------------
# 6. Fill Missing Score Values
# ---------------------------
# Create a dictionary to store mappings of 'source2-destination2' pairs to scores for each Score column
score_mapping = {}

# Define the list of Score columns you have (e.g., Score_1 to Score_21)
score_columns = [f'Score_{i}' for i in range(1, 21)]

# Populate the score_mapping dictionary
for col in score_columns:
    score_mapping[col] = {}
    for index, row in df.iterrows():
        source = row['source']
        destination = row['destination']
        score = row[col]
        if source.endswith('2') and destination.endswith('2') and not pd.isna(score):
            score_mapping[col][(source, destination)] = score

# Iterate through the DataFrame again and fill in missing values for each Score column
for col in score_columns:
    for index, row in df.iterrows():
        source = row['source']  # e.g., 'a1'
        destination = row['destination']  # e.g., 'b1'
        score = row[col]
        if source.endswith('1') and destination.endswith('1') and pd.isna(score):
            source2 = source[:-1] + '2'
            destination2 = destination[:-1] + '2'
            if (source2, destination2) in score_mapping[col]:
                df.at[index, col] = score_mapping[col][(source2, destination2)]

        # Fill in missing values for the opposite case with a negative value
        if source.endswith('2') and destination.endswith('1') and pd.isna(score):
            source2 = source[:-1] + '2'
            destination2 = destination[:-1] + '2'
            if (source2, destination2) in score_mapping[col]:
                df.at[index, col] = -score_mapping[col][(source2, destination2)]

        if source.endswith('1') and destination.endswith('2') and pd.isna(score):
            source2 = source[:-1] + '2'
            destination2 = destination[:-1] + '2'
            if (source2, destination2) in score_mapping[col]:
                df.at[index, col] = -score_mapping[col][(source2, destination2)]

# ---------------------------
# 7. Calculate Mean Score
# ---------------------------
# Select only the columns with scores (Score_1 to Score_21)
score_data = df[score_columns]

# Row-wise mean across expert scores, ignoring NaNs
row_mean = np.nanmean(score_data.values, axis=1)
df['avg'] = row_mean

# Define interaction as the leading letters of source/destination (e.g., a -> b)
df['src_letter'] = df['source'].str[0]
df['dst_letter'] = df['destination'].str[0]

# Compute the interaction-level mean for each letter→letter pair and align it to rows
interaction_mean_aligned = df.groupby(['src_letter', 'dst_letter'])['avg'].transform('mean')

# Fill row-level missing means with the interaction mean
df['avg_filled'] = df['avg'].fillna(interaction_mean_aligned)

# ---------------------------
# 8. Rename Columns
# ---------------------------
# Rename 'VariableX' and 'VariableY' to 'Direct effect of' and 'Direct effect on'
# After merging, ensure that 'VariableX' and 'VariableY' are correctly renamed
# Depending on the merge, they might have suffixes like '_x' or '_y'
# Let's inspect the columns first
variableX_cols = [col for col in df.columns if col.startswith('VariableX')]
variableY_cols = [col for col in df.columns if col.startswith('VariableY')]

# Create a rename dictionary
rename_dict = {}
if len(variableX_cols) > 0:
    rename_dict[variableX_cols[0]] = 'Direct effect of'
if len(variableY_cols) > 0:
    rename_dict[variableY_cols[0]] = 'Direct effect on'

# Rename the columns
df.rename(columns=rename_dict, inplace=True)

# ---------------------------
# 9. Pivot the DataFrame to Create a Matrix (use filled means)
# ---------------------------
if 'Direct effect of' not in df.columns or 'Direct effect on' not in df.columns:
    raise ValueError("Renaming failed. 'Direct effect of' and/or 'Direct effect on' columns not found.")

# Use the filled mean values
heatmap_data = df.pivot(index='Direct effect of', columns='Direct effect on', values='avg_filled')

# ---------------------------
# 10–12. Plot the matrix with averages as text (white cells) and grey for missing
# ---------------------------
# Binary background: 1 = has value (white), 0 = missing (grey)
binary_matrix = heatmap_data.notna().astype(int)

# Strings to annotate: show 2 decimals where available, blank if NaN
annot_df = heatmap_data.applymap(lambda x: f"{x:.2f}" if pd.notna(x) else "")

from matplotlib.colors import ListedColormap
cmap = ListedColormap(['lightgrey', 'white'])

plt.figure(figsize=(16, 11))
ax = sns.heatmap(
    binary_matrix,
    cmap=cmap,
    cbar=False,
    linewidths=0.5,
    linecolor='lightgray',
    xticklabels=True,
    yticklabels=True,
    annot=annot_df,   # put the averages into the cells
    fmt="",           # we already formatted strings
    annot_kws={"size": 6, "va": "center", "ha": "center"}
)

# Ticks & labels
ax.set_xticklabels(ax.get_xticklabels(), rotation=30, ha="right", fontsize=6)
plt.yticks(rotation=0, fontsize=6)
plt.xlabel('Direct effect on', fontsize=12, labelpad=10)
plt.ylabel('Direct effect of', fontsize=12, labelpad=10)

plt.tight_layout()

os.makedirs(os.path.join(PATH_TO_OUTPUT, 'results', 'appendix'), exist_ok=True)
output_path = os.path.join(PATH_TO_OUTPUT, 'results/appendix/figure_B1.png')
plt.savefig(output_path, bbox_inches='tight')
plt.close()