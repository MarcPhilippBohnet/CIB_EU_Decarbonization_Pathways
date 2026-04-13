# Replication Repository
## Integrating Political Economy and Financial Markets in Qualitative Scenario Analysis to Elicit EU Decarbonization Pathways

This repository contains all code and data required to replicate the figures in the paper. The analysis applies the Cross-Impact Balances (CIB) methodology to expert survey responses from 21 experts, yielding two internally consistent climate scenarios for the EU and a series of single and dual policy intervention analyses.

---

## Repository Structure

```
CIB/
├── PATHS.py                              # Path configuration (edit before running)
├── descriptor_config.py                  # Shared descriptor and descriptor-state definitions
├── consistent_scenario_config.py         # Shared scenario definitions (>3°C and 1.5°C)
├── requirements.txt                      # Python package dependencies
│
├── figure2_consistent_scenarios.py       # Fig. 2  — The two consistent CIB scenarios
├── figure3_scenario_impact_comparison.py # Fig. 3  — Radar chart: scenario evaluation
├── figure4_heatmap.py                    # Fig. 4  — Expert disagreement heatmap
├── figure5_policy_intervention_example.py# Fig. 5  — Single intervention example (O2)
├── figure6_single_intervention_overview.py# Fig. 6 — Overview of all single interventions
│
├── figureA1_expert_groups.py             # Fig. A1 — Expert answers per interaction and group
├── figureB1_complete_matrix.py           # Fig. B1 — Complete 30×30 CIB matrix
├── figureG1_and_G2_single_intervention.py# Figs. G1–G2 — Single interventions A2 and E2
├── figureG3_to_G5_single_intervention.py # Figs. G3–G5 — Single interventions B2, G2, O2
├── figureG6_to_G11_dual_intervention.py  # Figs. G6–G11 — Dual intervention analyses
│
├── Inputs/
│   ├── workshop_dimensions.csv           # Workshop dimension ratings per descriptor state
│   └── expert_answers/
│       ├── experts_answers.csv           # Expert survey responses (Scores 1–21)
│       └── experts_answers_base.csv      # Survey responses before robustness adjustment
│
└── Outputs/
    └── results/
        ├── main_paper/                   # Output destination for Figs. 2–6
        └── appendix/                     # Output destination for Figs. A1, B1, G1–G11
```

---

## Setup

### 1. Configure paths

Open `PATHS.py` and set `PATH_TO_REPO` to the absolute path of this repository on your machine:

```python
PATH_TO_REPO = '/path/to/your/CIB'
```

`PATH_TO_INPUT` and `PATH_TO_OUTPUT` are derived from this variable automatically.

### 2. Install dependencies

Create a virtual environment and install the required packages:

```bash
python3 -m venv venv
source venv/bin/activate          # macOS / Linux
# venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

### 3. Run scripts

All scripts must be run from the repository root (the folder containing `PATHS.py`):

```bash
python3 figure2_consistent_scenarios.py
python3 figure3_scenario_impact_comparison.py
# ... etc.
```

Output PDFs are written to `Outputs/results/main_paper/` (Figs. 2–6) and `Outputs/results/appendix/` (Appendix figures). Both directories are created automatically on first run.

---

## Shared Configuration Modules

These modules are imported by multiple figure scripts and should not be run directly.

### `descriptor_config.py`
Defines two shared objects used across scripts:
- `descriptors` — a dictionary mapping each letter (A–O) to its full descriptor name (e.g., `'A': 'Ambition of EU green financial policies'`).
- `descriptor_states` — the ordered list of all 30 descriptor states (a1, a2, b1, b2, ..., o1, o2) with their full text labels, as listed in Table 1 of the paper.

### `consistent_scenario_config.py`
Defines the two consistent scenarios identified by the CIB algorithm in the ScenarioWizard software:
- `scenario_1` — the **>3°C scenario** (15 descriptor states).
- `scenario_2` — the **1.5°C scenario** (15 descriptor states).

---

## Main Paper Figures

### `figure2_consistent_scenarios.py` → Fig. 2
Displays the two internally consistent scenarios as side-by-side columns of colour-coded descriptor state boxes. The left column (brown, semi-transparent) shows the >3°C scenario and the right column (green, semi-transparent) shows the 1.5°C scenario.

**Input:** `consistent_scenario_config.py`  
**Output:** `Outputs/results/main_paper/figure_2.pdf`

---

### `figure3_scenario_impact_comparison.py` → Fig. 3
Produces the radar (spider-web) chart comparing the two consistent scenarios across five workshop evaluation dimensions: No Transition Risk, Financial Stability, Political Stability, Probability of Occurrence, and Social Coherence. Scores are averaged across all descriptor states belonging to each scenario. Dimension labels appear outside the outer ring of the chart.

Workshop participants rated each descriptor state on each dimension on a scale from −10 to +10 (adverse to beneficial). The scenario-level score is the average across all 15 descriptor states in that scenario (see Section 2.4 of the paper).

**Input:** `Inputs/workshop_dimensions.csv`  
**Output:** `Outputs/results/main_paper/figure_3.pdf`

---

### `figure4_heatmap.py` → Fig. 4
Produces the expert disagreement heatmap. The standard deviation of expert responses is computed for each descriptor interaction and displayed as a colour-coded 15×15 matrix. Higher values indicate greater disagreement across experts for that interaction. Grey cells correspond to interactions that were not elicited from experts (pre-assigned zero interactions).

**Input:** `Inputs/expert_answers/experts_answers.csv`  
**Output:** `Outputs/results/main_paper/figure_4.pdf`

---

### `figure5_policy_intervention_example.py` → Fig. 5
Shows the worked example of a single intervention analysis for descriptor O (Credibility of EU climate policies). The left column displays the >3°C scenario with the O descriptor row highlighted (the starting point before intervention). The right column displays the new, unique consistent scenario that emerges after fixing O2 ("EU climate policies will be stable and predictable over time"), with changed descriptor states highlighted. An arrow between the columns marks the intervened descriptor row.

**Input:** `consistent_scenario_config.py`  
**Output:** `Outputs/results/main_paper/figure_5.pdf`

---

### `figure6_single_intervention_overview.py` → Fig. 6
Produces the dot-plot overview of single intervention results for all five policy-relevant descriptors (A2, B2, E2, G2, O2). For each intervention, a dot indicates how many of the 15 descriptor states in the newly established scenario remain unchanged relative to the original scenario — plotted on a mirrored x-axis so that dots to the right denote alignment with the 1.5°C scenario and dots to the left denote alignment with the >3°C scenario.

The outcome data (number of unchanged states) are hardcoded in the script, as they are derived from runs of the external ScenarioWizard software.

**Input:** None (data hardcoded from ScenarioWizard results)  
**Output:** `Outputs/results/main_paper/figure_6.pdf`

---

## Appendix Figures

### `figureA1_expert_groups.py` → Fig. A1
Produces the colour-coded matrix showing which expert groups answered which descriptor interactions, and how many responses were received per interaction. Each cell displays the count; background colour indicates which thematic group provided the answers (Groups I–V).

**Input:** `Inputs/expert_answers/experts_answers.csv`  
**Output:** `Outputs/results/appendix/figure_A1.pdf`

---

### `figureB1_complete_matrix.py` → Fig. B1
Produces the complete 30×30 CIB matrix of average expert scores, including filled values derived via the linearisation rule (see Section 2.2 of the paper). White cells show the average score as a number; grey cells mark same-letter pairs that were excluded from elicitation.

**Input:** `Inputs/expert_answers/experts_answers.csv`  
**Output:** `Outputs/results/appendix/figure_B1.png`

---

### `figureG1_and_G2_single_intervention.py` → Figs. G1 and G2
**Fig. G1 (A2 intervention):** Starting from the >3°C scenario (centre column), fixing A2 ("EU green financial policies will be ambitious") leads to two new consistent scenarios — one >3°C-aligned (left) and one 1.5°C-aligned (right). Changed descriptor states are highlighted.

**Fig. G2 (E2 intervention):** Starting from the 1.5°C scenario (centre column), fixing E2 ("EU CO2 prices will be high (above 150€)") leads to two consistent scenarios. Changed descriptor states are highlighted.

**Input:** `consistent_scenario_config.py`
The outcome data (descriptor states after running the intervention analyses) are hardcoded in the script, as they are derived from runs of the external ScenarioWizard software.  
**Output:** `Outputs/results/appendix/figure_G1.pdf`, `Outputs/results/appendix/figure_G2.pdf`

---

### `figureG3_to_G5_single_intervention.py` → Figs. G3, G4, G5
Each figure shows a decisive single intervention that eliminates the >3°C scenario entirely, leaving only the 1.5°C scenario. The left column shows the 1.5°C scenario with the forced descriptor highlighted; the right column shows the resulting new consistent scenario with any changed states highlighted.

- **Fig. G3** — intervention B2 (ECB climate mandate)
- **Fig. G4** — intervention G2 (comprehensive climate risk data)
- **Fig. G5** — intervention O2 (stable and predictable EU climate policies)

**Input:** `consistent_scenario_config.py`
The outcome data (descriptor states after running the intervention analyses) are hardcoded in the script, as they are derived from runs of the external ScenarioWizard software.    
**Output:** `Outputs/results/appendix/figure_G3.pdf`, `figure_G4.pdf`, `figure_G5.pdf`

---

### `figureG6_to_G11_dual_intervention.py` → Figs. G6–G11
Each figure shows a dual intervention — two descriptor states fixed simultaneously. The left column displays the starting configuration with both forced descriptors highlighted (brown = from >3°C family, green = from 1.5°C family). The right column shows the single new consistent scenario that results (always the 1.5°C pathway). All changed descriptor states are highlighted.

- **Fig. G6** — A2 + G2: left column is inconsistent (no aligned scenario exists for this combination in the >3°C family; generic descriptor labels shown for non-forced rows)
- **Fig. G7** — A2 + O2: same situation as G6
- **Fig. G8** — B2 + G2: starting from the 1.5°C scenario
- **Fig. G9** — B2 + O2: starting from the 1.5°C scenario
- **Fig. G10** — E2 + G2: starting from the 1.5°C scenario
- **Fig. G11** — G2 + O2: starting from the 1.5°C scenario

**Input:** `consistent_scenario_config.py`
The outcome data (descriptor states after running the intervention analyses) are hardcoded in the script, as they are derived from runs of the external ScenarioWizard software.  
**Output:** `Outputs/results/appendix/figure_G6.pdf` through `figure_G11.pdf`

---

## Note on the ScenarioWizard Software

The consistent scenarios (Fig. 2 and all intervention figures) were identified using the external **ScenarioWizard** software (Weimer-Jehle, 2021), which is not part of this Python repository. The average CIB matrix fed into ScenarioWizard is reproducible from the expert survey data using `figureB1_complete_matrix.py` multiplied by 10. The two consistent scenarios and all intervention outcomes derived from ScenarioWizard are encoded directly in `consistent_scenario_config.py` and in the hardcoded data within the intervention figure scripts, so no additional software is required to reproduce the figures here.

---

## Input Data

| File | Description | Used by |
|---|---|---|
| `Inputs/expert_answers/experts_answers.csv` | Raw expert survey scores (Score_1–Score_21) per descriptor interaction | `figure4_heatmap.py`, `figureA1_expert_groups.py`, `figureB1_complete_matrix.py` |
| `Inputs/expert_answers/experts_answers_base.csv` | Survey responses prior to robustness adjustment (see Appendix F) | `figureA1_expert_groups.py` |
| `Inputs/workshop_dimensions.csv` | Workshop dimension ratings per descriptor state (five dimensions, scale −10 to +10) | `figure3_scenario_impact_comparison.py` |

---

## Citation

If you use this code or data, please cite the paper:

Bohnet, Marc-Philipp, Philip Fliegel, Anne Schoenauer, Cosima van Mierlo, Maria Zioga, and Achim Hagen. 2026. "Integrating Political Economy and Financial Markets in Qualitative Scenario Analysis to Elicit EU Decarbonization Pathways." Earth System Governance 28: 100329.
https://doi.org/10.1016/j.esg.2026.100329.

---

## Dependencies

| Package | Purpose |
|---|---|
| `pandas` | Data loading and manipulation |
| `numpy` | Numerical computation |
| `matplotlib` | Figure rendering |
| `seaborn` | Heatmap visualisation (Fig. 4, Fig. B1) |
| `openpyxl` | Reading `.xlsx` input files |
