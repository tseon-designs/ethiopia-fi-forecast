# Ethiopia Financial Inclusion Forecasting System

> Forecasting Financial Inclusion in Ethiopia (2025–2027) — 10 Academy Week 11 Challenge

## Overview

This project builds an end-to-end forecasting system for Ethiopia's financial inclusion indicators, including Account Ownership (Access), Mobile Money Penetration, and Digital Payment Usage. It leverages World Bank Findex data, macroeconomic enrichment, event-impact modeling, and scenario-based forecasting to project progress toward Ethiopia's NFIS-II 60% financial inclusion target.

## Project Structure

```
ethiopia-fi-forecast/
├── .github/workflows/       # CI/CD pipeline
├── data/raw/                 # Original datasets
├── data/processed/           # Enriched & cleaned datasets
├── notebooks/                # Jupyter notebooks (exploration, EDA, modeling, forecasting)
├── src/                      # Core Python modules
│   ├── data_loader.py        # Data loading & enrichment
│   ├── impact_model.py       # Event-impact association matrix
│   └── forecaster.py         # Scenario-based forecasting engine
├── dashboard/                # Streamlit interactive dashboard
├── tests/                    # Unit tests
├── models/                   # Saved forecast outputs
├── reports/                  # Reports & figures
├── requirements.txt
└── README.md
```

## Setup

```bash
# Clone the repo
git clone <repo-url>
cd ethiopia-fi-forecast

# Create virtual environment
python -m venv .venv
source .venv/bin/activate      # Linux/Mac
# .venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt
```

## Running Tests

```bash
python -m pytest tests/ -v
```

## Running the Dashboard

```bash
streamlit run dashboard/app.py
```

## Notebooks

Run the notebooks in order:
1. `01_data_exploration_and_enrichment.ipynb` — Data loading & enrichment
2. `02_exploratory_data_analysis.ipynb` — EDA & visualization
3. `03_event_impact_modeling.ipynb` — Event-impact association matrix
4. `04_forecasting_access_and_usage.ipynb` — Scenario-based forecasting

## Author

Selam Analytics — 10 Academy Week 11 Challenge

## License

MIT
