# Ethiopia Financial Inclusion Forecasting System (2025–2027)

[![Unit Tests](https://github.com/selam-analytics/ethiopia-fi-forecast/actions/workflows/unittests.yml/badge.svg)](https://github.com/selam-analytics/ethiopia-fi-forecast/actions/workflows/unittests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25%2B-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Selam Analytics | 10 Academy Week 11 Challenge**
> Autonomous end-to-end Financial Inclusion Forecasting System for Ethiopia (2025–2027) projecting progress toward the National Bank of Ethiopia's (NBE) NFIS-II 60% inclusion target.

---

## 📌 Executive Highlights

- **Divergence Paradox Resolved**: Explains why 64M+ registered mobile wallets resulted in only a +3pp net Findex account growth (46% in 2021 to 49% in 2024) due to account duplication, dormancy, and KYC bottlenecks.
- **Event-Impact Matrix**: Features an S-curve lag decay propagation model mapping major policies (Fayda e-KYC mandate, EthSwitch QR interoperability, Telebirr launch) to inclusion metrics.
- **2025–2027 Scenario Forecasts**: Projecting **56.01% (2025)**, **59.34% (2026)**, and **62.37% (2027)** Account Ownership under the Base Case, achieving the **60% NFIS-II target by 2026/2027**.
- **Interactive Web Dashboard**: Built with Streamlit & Plotly featuring KPI metrics, scenario controls, dynamic lag simulator, and CSV export.

---

## 🏗️ Repository Structure

```
ethiopia-fi-forecast/
├── .github/
│   └── workflows/
│       └── unittests.yml               # GitHub Actions CI workflow
├── data/
│   ├── raw/
│   │   ├── ethiopia_fi_unified_data.csv# Starter & baseline Findex observation dataset
│   │   └── reference_codes.csv         # Indicator reference lookup table
│   └── processed/
│       ├── ethiopia_fi_enriched.csv    # Macro/event-enriched dataset (35 records)
│       └── data_enrichment_log.md      # Detailed audit trail of all additions
├── notebooks/
│   ├── 01_data_exploration_and_enrichment.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_event_impact_modeling.ipynb
│   └── 04_forecasting_access_and_usage.ipynb
├── src/
│   ├── __init__.py
│   ├── data_loader.py                  # Ingestion, validation, & enrichment engine
│   ├── impact_model.py                 # Association matrix & S-curve lag decay model
│   └── forecaster.py                   # OLS baseline + event-augmented forecaster
├── dashboard/
│   └── app.py                          # Multi-tab Streamlit web application
├── tests/
│   ├── __init__.py
│   ├── test_data.py                    # Data validation & enrichment unit tests
│   └── test_forecast.py                # Forecaster & scenario ordering unit tests
├── models/
│   ├── forecast_results.csv            # Tabular forecast outputs (2025-2027)
│   └── forecast_results.json           # JSON structured forecast outputs
├── reports/
│   ├── figures/                        # High-resolution dark-themed charts
│   │   ├── eda_findex_trajectory.png
│   │   ├── eda_gender_gap.png
│   │   ├── eda_event_timeline.png
│   │   ├── event_impact_matrix.png
│   │   └── forecast_scenarios.png
│   ├── interim_report.md               # Phase 2 Interim Progress Report
│   └── final_report.md                 # Complete Medium-style publication report
├── scripts/                            # Figure & notebook generator utilities
│   ├── eda_generate_figures.py
│   └── generate_notebooks.py
├── requirements.txt                    # Pinned Python dependencies
└── README.md                           # Project documentation
```

---

## 🚀 Quickstart Guide

### 1. Environment Setup

```bash
# Clone repository
git clone https://github.com/selam-analytics/ethiopia-fi-forecast.git
cd ethiopia-fi-forecast

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

### 2. Run Automated Unit Tests

Execute the full suite of 23 unit tests verifying schema integrity, data loader filters, S-curve decay functions, OLS fitting, and scenario ordering:

```bash
python -m pytest tests/ -v
```

---

### 3. Launch Interactive Streamlit Dashboard

Run the multi-tab interactive forecasting dashboard:

```bash
streamlit run dashboard/app.py
```

The web dashboard will open automatically at `http://localhost:8501`.

---

### 4. Execute Pipelines & Notebooks

Run Python scripts directly:

```bash
# Ingest data & run enrichment
python src/data_loader.py

# Generate EDA figures
python scripts/eda_generate_figures.py

# Build Event Impact Matrix
python src/impact_model.py

# Run Forecaster Engine
python src/forecaster.py

# Programmatically generate Jupyter Notebooks
python scripts/generate_notebooks.py
```

To view and run notebooks interactively:
```bash
jupyter notebook notebooks/
```

---

## 📊 Key Results Summary

### Account Ownership (`ACC_OWNERSHIP`) Forecast (2025–2027)

| Scenario | 2024 Baseline | 2025 Forecast | 2026 Forecast | 2027 Forecast | NFIS 60% Goal Target |
|----------|---------------|---------------|---------------|---------------|----------------------|
| **Base Case** | 49.0% | **56.01%** [50.1%–61.9%] | **59.34%** [53.4%–65.3%] | **62.37%** [56.5%–68.3%] | Achieved by ~2027 |
| **Optimistic** | 49.0% | **57.95%** [52.0%–63.9%] | **61.49%** [55.6%–67.4%] | **64.66%** [58.7%–70.6%] | Achieved by 2026 |
| **Pessimistic** | 49.0% | **54.07%** [48.2%–60.0%] | **57.19%** [51.3%–63.1%] | **60.09%** [54.2%–66.0%] | Achieved by 2027 |

---

## 📜 Reports & Documentation

- [Final Medium-Style Publication Report](reports/final_report.md)
- [Interim Progress Report](reports/interim_report.md)
- [Data Enrichment Audit Log](data/processed/data_enrichment_log.md)

---

## 🛠️ Tech Stack & Methodology

- **Language & Core**: Python 3.10+, Pandas, NumPy, Statsmodels, Scikit-learn
- **Visualization**: Matplotlib, Seaborn, Plotly
- **Web App**: Streamlit (Custom Dark Theme styling)
- **CI/CD & Testing**: Pytest, GitHub Actions Workflow

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

*Developed by Selam Analytics for 10 Academy Week 11 Challenge.*
