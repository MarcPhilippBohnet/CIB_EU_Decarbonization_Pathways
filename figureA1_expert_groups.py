# -*- coding: utf-8 -*-
"""
Replication code for Figure A1 (Appendix A): Expert group response matrix.

Produces a colour-coded 15x15 heatmap showing which expert group(s) answered
each descriptor-pair interaction and how many experts responded per cell.

Colour coding (one colour per expert group, Groups I-V):
  - Solid fill: one group answered the interaction.
  - Diagonal split: two groups answered the same interaction (values shown
    in each triangle).
  - Grey: no expert answered this interaction.

Input:
  Inputs/expert_answers/respondents_expert_groups.xlsx
    Sheet "experts": number of expert responses per cell (single value or
                     two comma-separated values for split cells).
    Sheet "groups":  group ID(s) (1-5, comma-separated) per cell.

Output:
  Outputs/results/appendix/figure_A1.pdf
"""

import os
from typing import List, Dict, Optional
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from PATHS import PATH_TO_OUTPUT, PATH_TO_INPUT

# =========================================================
# Variable descriptions (for axis labels)
# =========================================================
var_descriptions = {
    "A": "A: Ambition of EU green financial policies",
    "B": "B: ECB mandate",
    "C": "C: EU financial market actors' expectations",
    "D": "D: EU firms' cost of capital",
    "E": "E: EU CO2 price",
    "F": "F: Climate adaptation in Europe",
    "G": "G: Availability of EU climate risk data",
    "H": "H: Lobbying efforts of EU's carbon-intensive sectors",
    "I": "I: Political influence of climate movements in the EU",
    "J": "J: EU GDP",
    "K": "K: Global mean temperature path",
    "L": "L: Climate policy ambition of rest of world",
    "M": "M: EU income inequality",
    "N": "N: Price level of green technologies",
    "O": "O: Credibility of EU climate policies",
}


# =========================================================
# Helpers
# =========================================================
def _clean_matrix_df(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ensures:
    - first column becomes row index (contains A, B, C, etc.)
    - first row becomes column headers (contains A, B, C, etc.)
    - handles unnamed/empty first cell
    """
    df = df.copy()

    # Check if first column has empty/unnamed header and contains the row labels
    first_col_name = df.columns[0]
    if str(first_col_name).lower().startswith("unnamed") or str(first_col_name).strip() == "":
        df = df.rename(columns={first_col_name: "row_label"})
        df = df.set_index("row_label")
    else:
        df = df.set_index(df.columns[0])

    # Clean up index and column names
    df.index = df.index.astype(str).str.strip()
    df.columns = df.columns.astype(str).str.strip()

    # Remove .0 from float conversions (e.g. "1.0" -> "1")
    df.index = df.index.str.replace(r"\.0$", "", regex=True)
    df.columns = df.columns.str.replace(r"\.0$", "", regex=True)

    # Filter to only keep valid descriptor letter labels (A-O)
    valid_labels = set("ABCDEFGHIJKLMNO")
    df = df.loc[df.index.isin(valid_labels), df.columns.isin(valid_labels)]

    return df


def parse_groups(cell) -> List[int]:
    """
    Parses group cell like:
    - NaN / '' -> []
    - '3' -> [3]
    - '1,4' -> [1,4]
    """
    if pd.isna(cell):
        return []
    s = str(cell).strip()
    if s == "" or s.lower() in {"nan", "none"}:
        return []
    parts = [p.strip() for p in s.split(",") if p.strip() != ""]
    out = []
    for p in parts:
        try:
            out.append(int(float(p)))  # Convert through float first in case of "1.0"
        except ValueError:
            # ignore weird tokens
            continue
    return out


def parse_expert_values(cell) -> List[str]:
    """
    Parses expert values from cell:
    - NaN / '' -> []
    - '5' -> ['5']
    - '3,7' -> ['3', '7']
    - '3.5' -> ['3.5']

    Returns list of string representations of the values.
    """
    if pd.isna(cell):
        return []
    s = str(cell).strip()
    if s == "" or s.lower() in {"nan", "none"}:
        return []

    parts = [p.strip() for p in s.split(",") if p.strip() != ""]
    out = []
    for p in parts:
        try:
            # Try to format nicely
            val = float(p)
            if val.is_integer():
                out.append(str(int(val)))
            else:
                out.append(f"{val:.1f}")
        except ValueError:
            # Keep as-is if not numeric
            out.append(p)
    return out

# =========================================================
# Group label helper (Roman numerals)
# =========================================================
GROUP_ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}

def group_label(g: int) -> str:
    return f"Group {GROUP_ROMAN.get(g, str(g))}"

def make_experts_groups_heatmap(
        experts_mat: pd.DataFrame,
        groups_mat: pd.DataFrame,
        outpath: str,
        group_colors: Optional[Dict[int, str]] = None,
        empty_color: str = "#E6E6E6",
        text_color: str = "black",
        figsize=(24, 18),
        dpi=300,
):
    """
    Draws a custom matrix plot using matplotlib patches (supports diagonal split colors).
    Now supports displaying two expert values in split cells.
    """
    # Journal-suitable color palette (colorblind-friendly, print-friendly)
    if group_colors is None:
        group_colors = {
            1: "#0173B2",  # blue
            2: "#DE8F05",  # orange
            3: "#029E73",  # teal/green
            4: "#CC78BC",  # purple/pink
            5: "#CA9161",  # tan/brown
        }

    # Align matrices to common order
    rows = [c for c in experts_mat.index if c in groups_mat.index]
    cols = [c for c in experts_mat.columns if c in groups_mat.columns]

    # If you want fixed A..O ordering regardless of input:
    desired = list("ABCDEFGHIJKLMNO")
    rows = [c for c in desired if c in rows]
    cols = [c for c in desired if c in cols]

    experts = experts_mat.loc[rows, cols]
    groups = groups_mat.loc[rows, cols]

    n_rows, n_cols = experts.shape
    fig, ax = plt.subplots(figsize=figsize)

    # Draw cells
    for i, r in enumerate(rows):
        for j, c in enumerate(cols):
            g_list = parse_groups(groups.loc[r, c])
            exp_values = parse_expert_values(experts.loc[r, c])

            # base rectangle (empty)
            ax.add_patch(Rectangle((j, i), 1, 1, facecolor=empty_color, edgecolor="lightgray", linewidth=0.6))

            if len(g_list) == 0:
                # No group - just display single value if present (centered)
                if len(exp_values) >= 1:
                    ax.text(j + 0.5, i + 0.5, exp_values[0], ha="center", va="center",
                            fontsize=14, color=text_color, fontweight="bold")

            elif len(g_list) == 1:
                # Single group - solid color
                g = g_list[0]
                ax.add_patch(Rectangle((j, i), 1, 1, facecolor=group_colors.get(g, empty_color),
                                       edgecolor="lightgray", linewidth=0.6))
                # Display single value centered
                if len(exp_values) >= 1:
                    ax.text(j + 0.5, i + 0.5, exp_values[0], ha="center", va="center",
                            fontsize=14, color=text_color, fontweight="bold")

            elif len(g_list) >= 2:
                # Split cell diagonally
                g1, g2 = g_list[0], g_list[1]
                col1 = group_colors.get(g1, empty_color)
                col2 = group_colors.get(g2, empty_color)

                # Split diagonally into two triangles
                # triangle 1: bottom-left
                tri1 = Polygon([(j, i), (j + 1, i), (j, i + 1)], closed=True, facecolor=col1, edgecolor="none")
                # triangle 2: top-right
                tri2 = Polygon([(j + 1, i + 1), (j + 1, i), (j, i + 1)], closed=True, facecolor=col2, edgecolor="none")
                ax.add_patch(tri1)
                ax.add_patch(tri2)

                # diagonal line for visibility
                ax.plot([j, j + 1], [i + 1, i], linewidth=1.2, color="white", alpha=0.95)

                # Display expert values in respective triangles
                if len(exp_values) >= 1:
                    # First value in bottom-left triangle
                    ax.text(j + 0.3, i + 0.3, exp_values[0], ha="center", va="center",
                            fontsize=14, color=text_color, fontweight="bold")

                if len(exp_values) >= 2:
                    # Second value in top-right triangle
                    ax.text(j + 0.7, i + 0.7, exp_values[1], ha="center", va="center",
                            fontsize=14, color=text_color, fontweight="bold")

                # If more than 2 groups, add a small marker "+N"
                if len(g_list) > 2:
                    extra_n = len(g_list) - 2
                    ax.text(j + 0.82, i + 0.18, f"+{extra_n}", ha="center", va="center",
                            fontsize=14, color="white", fontweight="bold",
                            bbox=dict(boxstyle="circle,pad=0.1", facecolor="black", alpha=0.7, edgecolor="none"))

    # Axes formatting
    ax.set_xlim(0, n_cols)
    ax.set_ylim(0, n_rows)
    ax.invert_yaxis()
    ax.set_aspect("equal")

    # Ticks & labels with increased font size
    ax.set_xticks(np.arange(n_cols) + 0.5)
    ax.set_yticks(np.arange(n_rows) + 0.5)

    x_labels = [var_descriptions.get(col, col) for col in cols]
    y_labels = [var_descriptions.get(row, row) for row in rows]

    ax.set_xticklabels(x_labels, rotation=45, ha="right", fontsize=14)
    ax.set_yticklabels(y_labels, rotation=0, fontsize=14)

    ax.set_xlabel("Direct effect on", fontsize=18, labelpad=10)
    ax.set_ylabel("Direct effect of", fontsize=18, labelpad=10)

    # Remove spines for cleaner look
    for spine in ax.spines.values():
        spine.set_visible(False)

    # Legend (groups 1..5 + empty) with increased font size
    # --- Roman numeral labels (Group I..V)
    group_labels = {g: group_label(g) for g in group_colors.keys()}
    handles = [Rectangle((0, 0), 1, 1, facecolor=empty_color, edgecolor="lightgray", label="No group / empty")]
    for g in sorted(group_colors.keys()):
        handles.append(Rectangle((0, 0), 1, 1, facecolor=group_colors[g], edgecolor="lightgray", label=f"Group {g}"))
        handles.append(Rectangle((0, 0), 1, 1, facecolor=group_colors[g], edgecolor="lightgray",
                                 label=group_labels.get(g, f"Group {g}")))
    # Use Roman-label handles only (avoid duplicates without deleting lines above)
    handles_roman = [handles[0]] + [
        Rectangle((0, 0), 1, 1, facecolor=group_colors[g], edgecolor="lightgray", label=group_labels.get(g, f"Group {g}"))
        for g in sorted(group_colors.keys())
    ]
    ax.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.30),  # move down; adjust -0.1 to -0.3 as needed
        ncol=len(handles),  # optional: horizontal legend
        frameon=False,
        fontsize=18
    )

    ax.legend(
        handles=handles_roman,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.30),  # slightly lower if you want second row
        ncol=len(handles_roman),
        frameon=False,
        fontsize=18
    )


    # Adjust layout BEFORE saving
    plt.subplots_adjust(left=0.15, right=0.85, top=0.95, bottom=0.15)

    os.makedirs(os.path.dirname(outpath), exist_ok=True)

    # Save with bbox_inches='tight' to include everything
    plt.savefig(outpath, bbox_inches="tight", dpi=dpi, pad_inches=0.5)
    plt.close(fig)


# =========================================================
# Main
# =========================================================
if __name__ == "__main__":
    excel_path = os.path.join(PATH_TO_INPUT, "expert_answers", "respondents_expert_groups.xlsx")

    experts_mat = pd.read_excel(excel_path, sheet_name="experts")
    groups_mat = pd.read_excel(excel_path, sheet_name="groups")

    experts_mat = _clean_matrix_df(experts_mat)
    groups_mat = _clean_matrix_df(groups_mat)

    # Transpose so Excel columns map to the y-axis (rows = "direct effect of")
    experts_mat = experts_mat.T
    groups_mat = groups_mat.T

    out_pdf = os.path.join(PATH_TO_OUTPUT, "results", "appendix", "figure_A1.pdf")

    make_experts_groups_heatmap(
        experts_mat=experts_mat,
        groups_mat=groups_mat,
        outpath=out_pdf,
        group_colors={
            1: "lightsteelblue",
            2: "lemonchiffon",
            3: "honeydew",
            4: "thistle",
            5: "mistyrose",
        },
        empty_color="#E6E6E6",
        figsize=(24, 18),
        dpi=300,
    )