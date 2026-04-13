"""
Replication code for Figures G6–G11 (Appendix G): Dual-intervention analyses.

Each figure shows a two-column layout comparing:
  - Column 1 (left):  The starting scenario with both forced intervention descriptor
                      states already in place.
                      For A2+G2 and A2+O2 this is the >3°C scenario with the two
                      states forced (producing an inconsistent configuration — no
                      aligned scenario exists).
                      For all other pairs this is the 1.5°C scenario with the two
                      states already consistent.
  - Column 2 (right): The new consistent scenario that results from the dual
                      intervention (always the 1.5°C pathway).

Arrows between the columns mark the forced intervention descriptor rows.
Highlighted boxes (full opacity) show the two forced descriptor states.

Colour convention:
  - Brown (full opacity): forced descriptor state originating from the >3°C family.
  - Green (full opacity): forced descriptor state from the 1.5°C family.
  - Green (semi-transparent): other descriptor states in the right-hand column.

Outputs (saved to Outputs/results/appendix/):
  figure_G6.pdf  — dual intervention A2 + G2
  figure_G7.pdf  — dual intervention A2 + O2
  figure_G8.pdf  — dual intervention B2 + G2
  figure_G9.pdf  — dual intervention B2 + O2
  figure_G10.pdf — dual intervention E2 + G2
  figure_G11.pdf — dual intervention G2 + O2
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
# Naming convention:
#   *_treatment : full opacity — the forced (intervened) descriptor state
#   *_base      : low opacity  — background colour for non-highlighted rows
# ---------------------------------------------------------------------------
brown_treatment = (0.6, 0.4, 0.2, 1.0)   # forced state from >3°C family
green_treatment = (0.0, 0.6, 0.0, 1.0)   # forced state from 1.5°C family
green_base      = (0.0, 0.6, 0.0, 0.2)   # background for 1.5°C column
green_changed   = (0.0, 0.6, 0.0, 0.5)   # changed states in right column
grey_base       = (0.7, 0.7, 0.7, 0.2)   # background for inconsistent left column


# ---------------------------------------------------------------------------
# Helper: draw a small arrow in the gap between the two columns at a given row
# ---------------------------------------------------------------------------
def draw_arrow(ax, from_row, total_rows, color="black"):
    """
    Draw a horizontal arrow in the gap between the two columns.

    Parameters
    ----------
    from_row : int
        Original (non-reversed) row index (0 = descriptor A at the top).
    total_rows : int
        Total number of descriptor rows.
    """
    # Convert original index to y-position (plotted bottom-up, so index 0 = top)
    y = (height + space) * (total_rows - from_row - 1) + height / 2
    start_x = X_LEFT + box_width
    end_x = X_RIGHT
    mid_x = (start_x + end_x) / 2
    ax.add_patch(FancyArrowPatch(
        (mid_x - 0.25, y), (mid_x + 0.25, y),
        arrowstyle="->", color=color, mutation_scale=20, lw=2
    ))


# ---------------------------------------------------------------------------
# Helper: draw one column of descriptor boxes
# ---------------------------------------------------------------------------
def add_scenario_boxes(ax, scenario, x_offset, base_color, special_color_rows,
                       highlight_rows, highlight_color):
    """
    Draw descriptor boxes for one column.

    Parameters
    ----------
    scenario : list of str
        Descriptor states listed top-to-bottom (index 0 = descriptor A).
        Boxes are plotted bottom-up internally.
    x_offset : float
        Horizontal position of the column.
    base_color : RGBA tuple
        Fill colour for non-highlighted rows.
    special_color_rows : dict {int: RGBA}
        Mapping of original row index → colour override (for forced descriptor states).
    highlight_rows : list of int
        Original row indices to colour with highlight_color.
    highlight_color : RGBA tuple
        Colour used for rows in highlight_rows.
    """
    num_items = len(scenario)
    for i, state in enumerate(reversed(scenario)):
        original_pos = num_items - 1 - i  # convert back to original (top-down) index
        if original_pos in special_color_rows:
            box_color = special_color_rows[original_pos]
        elif original_pos in highlight_rows:
            box_color = highlight_color
        else:
            box_color = base_color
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
def make_figure(left_scenario, right_scenario,
                left_base_color, left_special_rows,
                right_highlight_rows,
                arrow_rows,
                title_left, title_right,
                output_path):
    """
    Produce and save one dual-intervention figure.

    Parameters
    ----------
    left_scenario : list of str
        Descriptor states for the left column (top-to-bottom order).
    right_scenario : list of str
        Descriptor states for the right column (top-to-bottom order).
    left_base_color : RGBA tuple
        Background colour for non-highlighted rows in the left column.
    left_special_rows : dict {int: RGBA}
        Original row indices → colour overrides for the left column
        (used to mark the forced descriptor states).
    right_highlight_rows : list of int
        Original row indices to highlight (semi-transparent) in the right column.
    arrow_rows : list of int
        Original row indices where arrows are drawn between columns.
    title_left / title_right : str
        Column headline text.
    output_path : str
        Full file path for the saved PDF.
    """
    _, ax = plt.subplots(figsize=(16, 10))
    total_rows = max(len(left_scenario), len(right_scenario))

    add_scenario_boxes(ax, left_scenario, X_LEFT,
                       base_color=left_base_color,
                       special_color_rows=left_special_rows,
                       highlight_rows=[],
                       highlight_color=None)

    add_scenario_boxes(ax, right_scenario, X_RIGHT,
                       base_color=green_base,
                       special_color_rows={},
                       highlight_rows=right_highlight_rows,
                       highlight_color=green_changed)

    for row in arrow_rows:
        draw_arrow(ax, row, total_rows)

    ax.text(X_LEFT + box_width / 2, (height + space) * len(left_scenario) + space,
            title_left, ha='center', va='bottom', fontsize=12, color='black')
    ax.text(X_RIGHT + box_width / 2, (height + space) * len(right_scenario) + space,
            title_right, ha='center', va='bottom', fontsize=12, color='black')

    ax.set_xlim(0, 16.9)
    ax.set_ylim(0, (height + space) * total_rows + 2 * space)
    ax.axis('off')
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, bbox_inches='tight')
    plt.close()


OUT_DIR = os.path.join(PATH_TO_OUTPUT, 'results', 'appendix')

# ===========================================================================
# FIGURE G6: Dual intervention A2 + G2
# Starting from the >3°C scenario, A2 is already present; G2 is forced.
# This creates an inconsistent configuration — no aligned >3°C scenario exists.
# The only outcome is the 1.5°C consistent scenario (right column).
# Original row indices: A=0, G=6
# ===========================================================================
make_figure(
    left_scenario=[
        'A2: EU green financial policies will be ambitious',
        'B: ECB mandate',
        'C: EU financial market actors\' expectations (financial institutions, private investors)',
        'D: EU firms\' cost of capital (bonds, credits, equity)',
        'E: EU CO2 price',
        'F: Climate adaptation in Europe',
        'G2: Comprehensive climate risk data will be available',
        'H: carbon-intensive sectors will lobby strongly against the low carbon transition',
        'I: Movements against climate policies have strong political influence (e.g., yellow vests)',
        'J: EU GDP',
        'K: Global mean temperature path',
        'L: The climate policy ambition of the rest of the world',
        'M: EU income inequality (Gini coefficient)',
        'N: Price level of green technologies',
        'O: Credibility of EU climate policies',
    ],
    right_scenario=[
        'A2: EU green financial policies will be ambitious',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    left_base_color=grey_base,
    left_special_rows={0: brown_treatment, 6: green_treatment},  # A2=0, G2=6
    right_highlight_rows=[0],  # A2 in right column
    arrow_rows=[0, 6],
    title_left='No aligned scenario with dual intervention descriptor states',
    title_right='New and only scenario due to dual intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G6.pdf')
)

# ===========================================================================
# FIGURE G7: Dual intervention A2 + O2
# Starting from the >3°C scenario, A2 is already present; O2 is forced.
# This creates an inconsistent configuration — no aligned >3°C scenario exists.
# Original row indices: A=0, O=14
# ===========================================================================
make_figure(
    left_scenario=[
        'A2: EU green financial policies will be ambitious',
        'B: ECB mandate',
        'C: EU financial market actors\' expectations (financial institutions, private investors)',
        'D: EU firms\' cost of capital (bonds, credits, equity)',
        'E: EU CO2 price',
        'F: Climate adaptation in Europe',
        'G: Availability of EU data on physical/transition climate risk exposure',
        'H: carbon-intensive sectors will lobby strongly against the low carbon transition',
        'I: Movements against climate policies have strong political influence (e.g., yellow vests)',
        'J: EU GDP',
        'K: Global mean temperature path',
        'L: The climate policy ambition of the rest of the world',
        'M: EU income inequality (Gini coefficient)',
        'N: Price level of green technologies',
        'O2: EU climate policies will be stable and predictable over time',
    ],
    right_scenario=[
        'A2: EU green financial policies will be ambitious',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    left_base_color=grey_base,
    left_special_rows={0: brown_treatment, 14: green_treatment},  # A2=0, O2=14
    right_highlight_rows=[0],  # A2 in right column
    arrow_rows=[0, 14],
    title_left='No aligned scenario with dual intervention descriptor states',
    title_right='New and only scenario due to dual intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G7.pdf')
)

# ===========================================================================
# FIGURE G8: Dual intervention B2 + G2
# Starting from the 1.5°C scenario (B2 and G2 already present and consistent).
# The dual intervention does not change the 1.5°C scenario.
# Original row indices: B=1, G=6
# ===========================================================================
make_figure(
    left_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    right_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    left_base_color=green_base,
    left_special_rows={1: green_treatment, 6: green_treatment},  # B2=1, G2=6
    right_highlight_rows=[],
    arrow_rows=[1, 6],
    title_left='Old scenario with intervention descriptor states (1.5°C Scenario)',
    title_right='New and only scenario due to dual intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G8.pdf')
)

# ===========================================================================
# FIGURE G9: Dual intervention B2 + O2
# Starting from the 1.5°C scenario (B2 and O2 already present and consistent).
# Original row indices: B=1, O=14
# ===========================================================================
make_figure(
    left_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    right_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    left_base_color=green_base,
    left_special_rows={1: green_treatment, 14: green_treatment},  # B2=1, O2=14
    right_highlight_rows=[],
    arrow_rows=[1, 14],
    title_left='Old scenario with intervention descriptor states (1.5°C Scenario)',
    title_right='New and only scenario due to dual intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G9.pdf')
)

# ===========================================================================
# FIGURE G10: Dual intervention E2 + G2
# Starting from the 1.5°C scenario (E2 and G2 already present and consistent).
# Original row indices: E=4, G=6
# ===========================================================================
make_figure(
    left_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    right_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    left_base_color=green_base,
    left_special_rows={4: green_treatment, 6: green_treatment},  # E2=4, G2=6
    right_highlight_rows=[],
    arrow_rows=[4, 6],
    title_left='Old scenario with intervention descriptor states (1.5°C Scenario)',
    title_right='New and only scenario due to dual intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G10.pdf')
)

# ===========================================================================
# FIGURE G11: Dual intervention G2 + O2
# Starting from the 1.5°C scenario (G2 and O2 already present and consistent).
# Original row indices: G=6, O=14
# ===========================================================================
make_figure(
    left_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    right_scenario=[
        'A1: EU green financial policies will not exist',
        'B2: ECB will adopt a climate mandate\n(e.g., including green collateral framework and green Quantitative Easing)',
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
        'O2: EU climate policies will be stable and predictable over time',
    ],
    left_base_color=green_base,
    left_special_rows={6: green_treatment, 14: green_treatment},  # G2=6, O2=14
    right_highlight_rows=[],
    arrow_rows=[6, 14],
    title_left='Old scenario with intervention descriptor states (1.5°C Scenario)',
    title_right='New and only scenario due to dual intervention (1.5°C Scenario)',
    output_path=os.path.join(OUT_DIR, 'figure_G11.pdf')
)
