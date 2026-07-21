"""
generate_notebooks.py — Script to programmatically create Jupyter Notebooks.
"""

import sys
import nbformat as nbf
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
NOTEBOOKS_DIR.mkdir(parents=True, exist_ok=True)


def create_nb_01():
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell("# 01. Data Exploration & Enrichment\n\n**Selam Analytics | Ethiopia Financial Inclusion Forecasting System**\n\nThis notebook demonstrates loading the unified dataset, performing schema validation, and enriching it with macroeconomic and policy indicators."),
        nbf.v4.new_code_cell("""import sys
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path('.').resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_unified_data, validate_schema, enrich_dataset, load_enriched_data, get_observations
"""),
        nbf.v4.new_markdown_cell("## 1. Load Raw Unified Dataset"),
        nbf.v4.new_code_cell("df_raw = load_unified_data(PROJECT_ROOT / 'data' / 'raw' / 'ethiopia_fi_unified_data.csv')\nprint(f'Raw dataset shape: {df_raw.shape}')\ndf_raw.head(10)"),
        nbf.v4.new_markdown_cell("## 2. Validate Schema Integrity"),
        nbf.v4.new_code_cell("validation = validate_schema(df_raw)\nprint('Schema Validation Result:', validation)"),
        nbf.v4.new_markdown_cell("## 3. Enrich Dataset & Save"),
        nbf.v4.new_code_cell("df_enriched = enrich_dataset(df_raw, save=True)\nprint(f'Enriched dataset shape: {df_enriched.shape}')\ndf_enriched.tail(10)"),
    ]
    path = NOTEBOOKS_DIR / "01_data_exploration_and_enrichment.ipynb"
    with open(path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"[OK] Created notebook: {path}")


def create_nb_02():
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell("# 02. Exploratory Data Analysis\n\n**Selam Analytics | Ethiopia Financial Inclusion Forecasting System**\n\nAnalyzing historical Findex trends, the gender gap, and event overlays."),
        nbf.v4.new_code_cell("""import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_ROOT = Path('.').resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_enriched_data, get_indicator_series
from scripts.eda_generate_figures import plot_findex_trajectory, plot_gender_gap, plot_event_timeline
"""),
        nbf.v4.new_markdown_cell("## 1. Load Enriched Data"),
        nbf.v4.new_code_cell("df = load_enriched_data(PROJECT_ROOT / 'data' / 'processed' / 'ethiopia_fi_enriched.csv')\nprint(f'Total records: {len(df)}')"),
        nbf.v4.new_markdown_cell("## 2. Findex Trajectory (2011–2024)"),
        nbf.v4.new_code_cell("acc = get_indicator_series(df, 'ACC_OWNERSHIP')\nmm = get_indicator_series(df, 'ACC_MM_ACCOUNT')\nprint('Account Ownership:\\n', acc)\nprint('\\nMobile Money:\\n', mm)"),
        nbf.v4.new_markdown_cell("## 3. Generate Visualizations"),
        nbf.v4.new_code_cell("plot_findex_trajectory(df)\nplot_gender_gap(df)\nplot_event_timeline(df)"),
    ]
    path = NOTEBOOKS_DIR / "02_exploratory_data_analysis.ipynb"
    with open(path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"[OK] Created notebook: {path}")


def create_nb_03():
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell("# 03. Event Impact Modeling\n\n**Selam Analytics | Ethiopia Financial Inclusion Forecasting System**\n\nBuilding the Event-Indicator Association Matrix and evaluating S-curve lag decay propagation."),
        nbf.v4.new_code_cell("""import sys
from pathlib import Path
import numpy as np
import pandas as pd

PROJECT_ROOT = Path('.').resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_enriched_data
from src.impact_model import build_event_indicator_matrix, calculate_cumulative_event_impacts, export_event_impact_matrix_plot
"""),
        nbf.v4.new_markdown_cell("## 1. Event-Indicator Association Matrix"),
        nbf.v4.new_code_cell("df = load_enriched_data(PROJECT_ROOT / 'data' / 'processed' / 'ethiopia_fi_enriched.csv')\nmatrix = build_event_indicator_matrix(df)\nmatrix"),
        nbf.v4.new_markdown_cell("## 2. Export Heatmap Figure"),
        nbf.v4.new_code_cell("export_event_impact_matrix_plot(matrix)"),
        nbf.v4.new_markdown_cell("## 3. Calculate Cumulative Event Impact over Time"),
        nbf.v4.new_code_cell("cum_impact = calculate_cumulative_event_impacts(df, 'ACC_OWNERSHIP', np.arange(2021, 2028))\ncum_impact"),
    ]
    path = NOTEBOOKS_DIR / "03_event_impact_modeling.ipynb"
    with open(path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"[OK] Created notebook: {path}")


def create_nb_04():
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell("# 04. Forecasting Access & Usage (2025–2027)\n\n**Selam Analytics | Ethiopia Financial Inclusion Forecasting System**\n\nGenerating scenario forecasts (Base, Optimistic, Pessimistic) with 95% confidence intervals."),
        nbf.v4.new_code_cell("""import sys
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path('.').resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_enriched_data
from src.forecaster import FinancialInclusionForecaster
"""),
        nbf.v4.new_markdown_cell("## 1. Run Scenario Forecasts"),
        nbf.v4.new_code_cell("df = load_enriched_data(PROJECT_ROOT / 'data' / 'processed' / 'ethiopia_fi_enriched.csv')\nforecaster = FinancialInclusionForecaster(df)\nforecasts = forecaster.run_all_forecasts(save=True)\nforecasts"),
        nbf.v4.new_markdown_cell("## 2. Export Forecast Scenario Plot"),
        nbf.v4.new_code_cell("forecaster.export_forecast_scenarios_plot(forecasts)"),
    ]
    path = NOTEBOOKS_DIR / "04_forecasting_access_and_usage.ipynb"
    with open(path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"[OK] Created notebook: {path}")


if __name__ == "__main__":
    create_nb_01()
    create_nb_02()
    create_nb_03()
    create_nb_04()
    print("\n[DONE] All 4 Jupyter notebooks created successfully!")
