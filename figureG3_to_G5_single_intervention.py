"""
Replication code for Figures G3-G5 (Appendix G): Single-intervention analyses
for B2, G2, and O2 applied to the 1.5 degrees C scenario.

Each figure shows a two-column layout:
  - Column 1 (left):  The 1.5 degrees C scenario with the forced intervention descriptor
                      state highlighted (full opacity). Because B2, G2, and O2 are
                      already part of the 1.5 degrees C consistent scenario, forcing them
                      does not change the outcome.
  - Column 2 (right): The resulting consistent scenario (identical to the 1.5 degrees C
                      scenario -- no states change).

An arrow between the columns marks the forced intervention descriptor row.

Colour convention:
  - Green (full opacity):   the forced intervention descriptor state (left column).
  - Green (low opacity):    all other descriptor states.

Outputs (saved to Outputs/results/appendix/):
  figure_G3.pdf -- single intervention B2 (ECB climate mandate)
  figure_G4.pdf -- single intervention G2 (comprehensive climate risk data)
  figure_G5.pdf -- single intervention O2 (stable & predictable EU climate policies)
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch
from PATHS import PATH_TO_OUTPUT

# ---------------------------------------------------------------------------
# Layout constants
# ---------------------------------------------------------------------------
height = 0.6     # height of each descriptor box
space = 0.1      # vertical gap between boxes
box_width = 7.4  # width of each descriptor box

X_LEFT = 0.5    # x-offset for left column
X_RIGHT = 8.9   # x-offset for right column

# ---------------------------------------------------------------------------
# Colours
# ---------------------------------------------------------------------------
green_base      = (0.0, 0.6, 0.0, 0.2)   # background for non-highlighted rows
green_treatment = (0.0, 0.6, 0.0, 1.0)   # forced intervention descriptor state


# ---------------------------------------------------------------------------
# Helper: draw a small arrow between the two columns at a given row
# ---------------------------------------------------------------------------
def draw_arrow(ax, from_row, total_rows, color="black"):
    """
    Draw a horizontal arrow in the gap between the two columns.

    Parameters
    ----------
    from_row : int
        Original (top-down, 0-indexed) row index. Row 0 = descriptor A.
    total_rows : int
        Total number of descriptor rows.
    """
    y = (height + space) * (total_rows - from_row - 1) + height / 2
    mid_x = (X_LEFT + box_width + X_RIGHT) / 2
    ax.add_patch(FancyArrowPatch(
        (mid_x - 0.25, y), (mid_x + 0.25, y),
        arrowstyle="->", color=color, mutation_scale=20, lw=2
    ))


# ---------------------------------------------------------------------------
# Helper: draw one column of descriptor boxes
# ---------------------------------------------------------------------------
def add_scenario_boxes(ax, scenario, x_offset, highlight_row):
    """
    Draw descriptor boxes for one column.

    Parameters
    ----------
    scenario : list of str
        Descriptor states listed top-to-bottom (index 0 = descriptor A).
        Boxes are plotted bottom-up internally.
    x_offset : float
        Horizontal position of the column.
    highlight_row : int or None
        Original (top-down) row index to render at full opacity.
        Pass None for the right column where no row needs highlighting.
    """
    num_items = len(scenario)
    for i, state in enumerate(reversed(scenario)):
        original_pos = num_items - 1 - i
        box_color = green_treatment if original_pos == highlight_row else green_base
        bottom = (height + space) * i
        ax.add_patch(patches.Rectangle(
            (x_offset, bottom), box_width, height,
            edgecolor='black', facecolor=box_color
        ))
        ax.text(x_offset + 0.1, bottom + height / 2, state,
                va='center', color='black', fontsize=9, ha='left')


# ---------------------------------------------------------------------------
# Figure factory
# ---------------------------------------------------------------------------
def make_figure(scenario, highlight_row, arrow_row, title_left, title_right, output_path):
    """
    Produce and save one single-intervention figure (G3-G5).

    Both columns display the same 1.5 degrees C scenario. The left column highlights
    the forced descriptor state; the right column shows the unchanged result.

    Parameters
    ----------
    scenario : list of str
        The 1.5 degrees C consistent scenario (top-to-bottom order).
    highlight_row : int
        Original (top-down) row index of the forced descriptor state.
        Row 0 = A, Row 1 = B, ..., Row 14 = O.
    arrow_row : int
        Same as highlight_row -- row where the arrow is drawn.
    title_left / title_right : str
        Column headline text.
    output_path : str
        Full file path for the saved PDF.
    """
    _, ax = plt.subplots(figsize=(16, 10))
    total_rows = len(scenario)

    add_scenario_boxes(ax, scenario, X_LEFT,  highlight_row=highlight_row)
    add_scenario_boxes(ax, scenario, X_RIGHT, highlight_row=None)

    draw_arrow(ax, arrow_row, total_rows)

    ax.text(X_LEFT  + box_width / 2, (height + space) * total_rows + space,
            title_left,  ha='center', va='bottom', fontsize=12, color='black')
    ax.text(X_RIGHT + box_width / 2, (height + space) * total_rows + space,
            title_right, ha='center', va='bottom', fontsize=12, color='black')

    ax.set_xlim(0, 16.9)
    ax.set_ylim(0, (height + space) * total_rows + 2 * space)
    ax.axis('off')
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, bbox_inches='tight')
    plt.close()


# ---------------------------------------------------------------------------
# The 1.5 degrees C consistent scenario (shared across G3-G5)
# ---------------------------------------------------------------------------
scenario_15deg = [
    'A1: EU green financial policies will not exist',
    'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
    'C2: EU Financial market actors will fully take climate transition risks into account',
    'D2: Carbon-intensive firms will have higher cost of capital than green firms',
    'E2: EU CO2 prices will be high (above 150 EUR)',
    'F2: Investments in climate adaptation will be high',
    'G2: Comprehensive climate risk data will be available',
    'H2: carbon-intensive sectors will lobby strongly against the low carbon transition',
    'I2: Movements against climate policies have strong political influence (e.g., yellow vests)',
    'J2: EU GDP will increase',
    'K1: Global mean temperature is on a path towards 1.5 degrees',
    'L1: Rest of the world will have more ambition in climate policies than the EU',
    'M2: EU income inequality will be lower than today',
    'N2: Green technology prices will fall substantially compared to today\'s prices',
    'O2: EU climate policies will be stable and predictable over time',
]

OUT_DIR = os.path.join(PATH_TO_OUTPUT, 'results', 'appendix')

# ===========================================================================
# FIGURE G3: Single intervention B2 -- ECB climate mandate
# B2 is already present in the 1.5 degrees C scenario (original row index 1).
# ===========================================================================
make_figure(
    scenario=scenario_15deg,
    highlight_row=1,   # B = row 1
    arrow_row=1,
    title_left='Old scenario with intervention descriptor state (1.5°C Scenario)',
    title_right='New and only scenario due to intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G3.pdf')
)

# ===========================================================================
# FIGURE G4: Single intervention G2 -- comprehensive climate risk data
# G2 is already present in the 1.5 degrees C scenario (original row index 6).
# ===========================================================================
make_figure(
    scenario=scenario_15deg,
    highlight_row=6,   # G = row 6
    arrow_row=6,
    title_left='Old scenario with intervention descriptor state (1.5°C Scenario)',
    title_right='New and only scenario due to intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G4.pdf')
)

# ===========================================================================
# FIGURE G5: Single intervention O2 -- stable & predictable EU climate policies
# O2 is already present in the 1.5 degrees C scenario (original row index 14).
# ===========================================================================
make_figure(
    scenario=scenario_15deg,
    highlight_row=14,  # O = row 14
    arrow_row=14,
    title_left='Old scenario with intervention descriptor state (1.5°C Scenario)',
    title_right='New and only scenario due to intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G5.pdf')
)
