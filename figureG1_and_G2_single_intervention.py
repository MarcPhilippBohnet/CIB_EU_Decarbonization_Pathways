"""
Replication code for Figures G1 and G2 (Appendix G).

Each figure shows a single-intervention analysis as a three-column layout:
  - Column 1 (left):   New consistent scenario that emerges from the >3°C scenario
                       after the policy intervention is forced.
  - Column 2 (centre): The original >3°C scenario with the forced intervention
                       descriptor state already in place (the starting point).
  - Column 3 (right):  New consistent scenario that emerges from the 1.5°C scenario
                       after the policy intervention is forced.

Arrows point from the centre column outward to illustrate the CIB transition.
Highlighted boxes mark the forced descriptor state and any states that change
as a result of the intervention.

Colour convention:
  - Brown shading: >3°C scenario family
  - Green shading: 1.5°C scenario family
  - Full opacity highlight: the forced intervention descriptor state
  - Semi-transparent highlight: states that change due to the intervention

Outputs:
  - Outputs/results/appendix/figure_G1.pdf  (intervention: A2)
  - Outputs/results/appendix/figure_G2.pdf  (intervention: E2)
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch
import os
from PATHS import PATH_TO_OUTPUT

# ---------------------------------------------------------------------------
# Layout constants
# ---------------------------------------------------------------------------
height = 0.6    # height of each descriptor box
space = 0.1     # vertical gap between boxes
box_width = 7.4  # width of each descriptor box

# Column x-offsets: centre column at 8.5, left at 0.5, right at 16.5
X_LEFT = 0.5
X_CENTRE = 8.5
X_RIGHT = 16.5


# ---------------------------------------------------------------------------
# Helper: draw a horizontal arrow from the centre column to left and right
# ---------------------------------------------------------------------------
def draw_arrow(ax, from_row, total_rows, color="black"):
    """
    Draw arrows from the centre column outward at a given row position.

    Parameters
    ----------
    from_row : int
        Row index (0 = bottom row in the plot, i.e. last descriptor when
        iterating in reverse). Determines the vertical arrow position.
    total_rows : int
        Total number of descriptor rows in the figure.
    """
    y = (height + space) * (total_rows - from_row - 1) + height / 2
    ax.add_patch(FancyArrowPatch((X_CENTRE, y), (X_LEFT + box_width, y),
                                 arrowstyle="->", color=color, mutation_scale=20, lw=2, zorder=2))
    ax.add_patch(FancyArrowPatch((X_CENTRE, y), (X_RIGHT, y),
                                 arrowstyle="->", color=color, mutation_scale=20, lw=2, zorder=2))


# ---------------------------------------------------------------------------
# Helper: draw all descriptor boxes for one scenario column
# ---------------------------------------------------------------------------
def add_scenario_boxes(ax, scenario, x_offset, base_color, highlight_color, rows_to_highlight):
    """
    Draw one column of descriptor boxes.

    Parameters
    ----------
    scenario : list of str
        Descriptor states from top (index 0) to bottom (index 14).
        Boxes are plotted bottom-up (reversed), so reversed index 0 = last item = O.
    x_offset : float
        Horizontal position of the column.
    base_color : RGBA tuple
        Fill colour for non-highlighted boxes.
    highlight_color : RGBA tuple
        Fill colour for highlighted boxes.
    rows_to_highlight : list of int
        Reversed-order row indices to highlight (0 = bottom of plot = descriptor O).
    """
    for i, state in enumerate(reversed(scenario)):
        box_color = highlight_color if i in rows_to_highlight else base_color
        bottom = (height + space) * i
        ax.add_patch(patches.Rectangle((x_offset, bottom), box_width, height,
                                       edgecolor='black', facecolor=box_color, zorder=3))
        ax.text(x_offset + 0.1, bottom + height / 2, state,
                va='center', color='black', fontsize=8, ha='left', zorder=4)


# ---------------------------------------------------------------------------
# Main figure factory
# ---------------------------------------------------------------------------
def make_figure(scenario_1, scenario_2, scenario_3,
                colors_1, colors_2, colors_3,
                highlight_1, highlight_2, highlight_3,
                title_1, title_2, title_3,
                arrow_rows, output_path):
    """
    Produce and save a single-intervention figure.

    Parameters
    ----------
    scenario_1/2/3 : list of str
        Descriptor states for left / centre / right column.
    colors_1/2/3 : tuple of (base_color, highlight_color)
        Each element is an RGBA tuple.
    highlight_1/2/3 : list of int
        Reversed-order row indices to highlight in each column.
    title_1/2/3 : str
        Column headline text.
    arrow_rows : list of int
        Reversed-order row indices where arrows should be drawn.
    output_path : str
        Full file path for the saved PDF.
    """
    _, ax = plt.subplots(figsize=(24, 10))
    total_rows = max(len(scenario_1), len(scenario_2), len(scenario_3))

    for row in arrow_rows:
        draw_arrow(ax, row, total_rows)

    add_scenario_boxes(ax, scenario_1, X_LEFT,   colors_1[0], colors_1[1], highlight_1)
    add_scenario_boxes(ax, scenario_2, X_CENTRE,  colors_2[0], colors_2[1], highlight_2)
    add_scenario_boxes(ax, scenario_3, X_RIGHT,   colors_3[0], colors_3[1], highlight_3)

    ax.text(X_LEFT   + box_width / 2, (height + space) * len(scenario_1) + space,
            title_1, ha='center', va='bottom', fontsize=12, color='black')
    ax.text(X_CENTRE + box_width / 2, (height + space) * len(scenario_2) + space,
            title_2, ha='center', va='bottom', fontsize=12, color='black')
    ax.text(X_RIGHT  + box_width / 2, (height + space) * len(scenario_3) + space,
            title_3, ha='center', va='bottom', fontsize=12, color='black')

    ax.set_xlim(0, 24)
    ax.set_ylim(0, (height + space) * total_rows + 2 * space)
    ax.axis('off')
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, bbox_inches='tight')
    plt.close()


# ===========================================================================
# FIGURE G1: Single intervention A2
# ===========================================================================
# Reversed index reference (15 items, index 0 = last item = O, index 14 = first item = A)

# Column 1: New >3°C scenario after forcing A2 (result)
g1_scenario_1 = [
    'A2: EU green financial policies will be ambitious',
    'B1: ECB will not adopt a climate mandate',
    'C1: EU Financial market actors will partially take climate transition risks into account',
    'D1: Carbon-intensive firms will have lower cost of capital than green firms',
    'E1: EU CO2 price will be low',
    'F1: Investments in climate adaptation will be moderate',
    'G1: Some fragmented climate risk data will be available',
    'H1: carbon-intensive sectors will not lobby against the low carbon transition',
    'I1: Climate movements have strong political influence (e.g., fridays for future)',
    'J1: EU GDP will decrease',
    'K2: Global mean temperature is on a path towards >3 degrees',
    'L2: Rest of the world will have less ambition in climate policies than the EU',
    'M1: EU income Inequality will be higher than today',
    'N1: Green technology prices will remain at today\'s level',
    'O1: EU climate policies will not be stable and will not be predictable over time'
]

# Column 2: Original >3°C scenario with A2 forced (starting point)
g1_scenario_2 = [
    'A2: EU green financial policies will be ambitious',
    'B1: ECB will not adopt a climate mandate',
    'C1: EU Financial market actors will partially take climate transition risks into account',
    'D1: Carbon-intensive firms will have lower cost of capital than green firms',
    'E1: EU CO2 price will be low',
    'F1: Investments in climate adaptation will be moderate',
    'G1: Some fragmented climate risk data will be available',
    'H1: carbon-intensive sectors will not lobby against the low carbon transition',
    'I1: Climate movements have strong political influence (e.g., fridays for future)',
    'J1: EU GDP will decrease',
    'K2: Global mean temperature is on a path towards >3 degrees',
    'L2: Rest of the world will have less ambition in climate policies than the EU',
    'M1: EU income Inequality will be higher than today',
    'N1: Green technology prices will remain at today\'s level',
    'O1: EU climate policies will not be stable and will not be predictable over time'
]

# Column 3: New 1.5°C scenario after forcing A2
g1_scenario_3 = [
    'A2: EU green financial policies will be ambitious',
    'B2: ECB will adopt a climate mandate (e.g., including green collateral framework and green Quantitative Easing)',
    'C2: EU Financial market actors will fully take climate transition risks into account',
    'D2: Carbon-intensive firms will have higher cost of capital than green firms',
    'E2: EU CO2 prices will be high (above 150€)',
    'F2: Investments in climate adaptation will be high',
    'G2: Comprehensive climate risk data will be available',
    'H2: carbon-intensive sectors will lobby strongly against the low carbon transition',
    'I2: Movements against climate policies have strong political influence (e.g., yellow vests)',
    'J2: EU GDP will increase',
    'K1: Global mean temperature is on a path towards 1.5 degrees',
    'L1: Rest of the world will have more ambition in climate policies than the EU',
    'M2: EU income inequality will be lower than today',
    'N2: Green technology prices will fall substantially compared to today\'s prices',
    'O2: EU climate policies will be stable and predictable over time'
]

make_figure(
    scenario_1=g1_scenario_1, scenario_2=g1_scenario_2, scenario_3=g1_scenario_3,
    colors_1=((0.6, 0.4, 0.2, 0.2), (0.6, 0.4, 0.2, 0.5)),
    colors_2=((0.6, 0.4, 0.2, 0.2), (0.6, 0.4, 0.2, 1.0)),
    colors_3=((0.0, 0.6, 0.0, 0.2), (0.0, 0.6, 0.0, 0.5)),
    highlight_1=[],
    highlight_2=[14],   # reversed index 14 = A (top row)
    highlight_3=[14],   # reversed index 14 = A (top row)
    title_1='New Scenario due to Intervention (>3°C Scenario)',
    title_2='Old Scenario with intervention descriptor state (>3°C Scenario)',
    title_3='New Scenario due to Intervention (1.5°C Scenario)',
    arrow_rows=[0],     # arrow at bottom row (reversed index 0 = O)
    output_path=os.path.join(PATH_TO_OUTPUT, 'results/appendix/figure_G1.pdf')
)


# ===========================================================================
# FIGURE G2: Single intervention E2
# ===========================================================================
# Reversed index reference: index 0=O, 1=N, 2=M, 3=L, 4=K, 5=J, 6=I, 7=H,
#                           8=G, 9=F, 10=E, 11=D, 12=C, 13=B, 14=A

# Column 1: New >3°C scenario after forcing E2 (result)
g2_scenario_1 = [
    'A1: EU green financial policies will not exist',
    'B1: ECB will not adopt a climate mandate',
    'C1: EU Financial market actors will partially take climate transition risks into account',
    'D1: Carbon-intensive firms will have lower cost of capital than green firms',
    'E2: EU CO2 prices will be high (above 150€)',
    'F1: Investments in climate adaptation will be moderate',
    'G1: Some fragmented climate risk data will be available',
    'H1: carbon-intensive sectors will not lobby against the low carbon transition',
    'I2: Movements against climate policies have strong political influence (e.g., yellow vests)',
    'J1: EU GDP will decrease',
    'K2: Global mean temperature is on a path towards >3 degrees',
    'L2: Rest of the world will have less ambition in climate policies than the EU',
    'M1: EU income Inequality will be higher than today',
    'N1: Green technology prices will remain at today\'s level',
    'O1: EU climate policies will not be stable and will not be predictable over time'
]

# Column 2: Original >3°C scenario with E2 forced (starting point)
g2_scenario_2 = [
    'A2: EU green financial policies will be ambitious',
    'B1: ECB will not adopt a climate mandate',
    'C1: EU Financial market actors will partially take climate transition risks into account',
    'D1: Carbon-intensive firms will have lower cost of capital than green firms',
    'E2: EU CO2 prices will be high (above 150€)',
    'F1: Investments in climate adaptation will be moderate',
    'G1: Some fragmented climate risk data will be available',
    'H1: carbon-intensive sectors will not lobby against the low carbon transition',
    'I1: Climate movements have strong political influence (e.g., fridays for future)',
    'J1: EU GDP will decrease',
    'K2: Global mean temperature is on a path towards >3 degrees',
    'L2: Rest of the world will have less ambition in climate policies than the EU',
    'M1: EU income Inequality will be higher than today',
    'N1: Green technology prices will remain at today\'s level',
    'O1: EU climate policies will not be stable and will not be predictable over time'
]

# Column 3: New 1.5°C scenario after forcing E2 (no highlights)
g2_scenario_3 = [
    'A1: EU green financial policies will not exist',
    'B2: ECB will adopt a climate mandate (e.g., including green collateral framework and green Quantitative Easing)',
    'C2: EU Financial market actors will fully take climate transition risks into account',
    'D2: Carbon-intensive firms will have higher cost of capital than green firms',
    'E2: EU CO2 prices will be high (above 150€)',
    'F2: Investments in climate adaptation will be high',
    'G2: Comprehensive climate risk data will be available',
    'H2: carbon-intensive sectors will lobby strongly against the low carbon transition',
    'I2: Movements against climate policies have strong political influence (e.g., yellow vests)',
    'J2: EU GDP will increase',
    'K1: Global mean temperature is on a path towards 1.5 degrees',
    'L1: Rest of the world will have more ambition in climate policies than the EU',
    'M2: EU income inequality will be lower than today',
    'N2: Green technology prices will fall substantially compared to today\'s prices',
    'O2: EU climate policies will be stable and predictable over time'
]

make_figure(
    scenario_1=g2_scenario_1, scenario_2=g2_scenario_2, scenario_3=g2_scenario_3,
    colors_1=((0.6, 0.4, 0.2, 0.2), (0.6, 0.4, 0.2, 0.5)),
    colors_2=((0.0, 0.6, 0.0, 0.2), (0.0, 0.6, 0.0, 1.0)),
    colors_3=((0.0, 0.6, 0.0, 0.2), (0.0, 0.6, 0.0, 0.5)),
    highlight_1=[14, 10, 6],  # A1=14, E2=10, I2=6 (changed states)
    highlight_2=[10],         # E2=10 (forced intervention descriptor)
    highlight_3=[],
    title_1='New Scenario due to Intervention (>3°C Scenario)',
    title_2='Old Scenario with intervention descriptor state (>3°C Scenario)',
    title_3='New Scenario due to Intervention (1.5°C Scenario)',
    arrow_rows=[4],     # arrow at reversed index 4 = K row
    output_path=os.path.join(PATH_TO_OUTPUT, 'results/appendix/figure_G2.pdf')
)
