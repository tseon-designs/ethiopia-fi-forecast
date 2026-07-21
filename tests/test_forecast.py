"""
test_forecast.py — Unit tests for the scenario-based forecasting engine.
"""

import sys
import pytest
import pandas as pd
import numpy as np
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.forecaster import FinancialInclusionForecaster
from src.data_loader import load_enriched_data


class TestForecaster:
    """Tests for FinancialInclusionForecaster."""

    @pytest.fixture
    def forecaster(self):
        df = load_enriched_data()
        return FinancialInclusionForecaster(df)

    def test_fit_baseline_ols(self, forecaster):
        """Baseline OLS model fits and returns valid stats."""
        res = forecaster.fit_baseline_ols("ACC_OWNERSHIP")
        assert "model" in res
        assert "params" in res
        assert "r2" in res
        assert res["r2"] > 0.8  # Strong trend over historical years

    def test_forecast_indicator_schema(self, forecaster):
        """forecast_indicator returns correct columns and rows."""
        fc = forecaster.forecast_indicator("ACC_OWNERSHIP", forecast_years=[2025, 2026, 2027])
        assert isinstance(fc, pd.DataFrame)
        assert len(fc) == 3
        required_cols = [
            "indicator_code", "year", "baseline_ols", "event_impact",
            "base_forecast", "base_ci_lower", "base_ci_upper",
            "optimistic", "pessimistic"
        ]
        for col in required_cols:
            assert col in fc.columns, f"Missing column: {col}"

    def test_forecast_values_range(self, forecaster):
        """Forecasted values are within realistic percentage bounds (0-100%)."""
        fc = forecaster.forecast_indicator("ACC_OWNERSHIP", forecast_years=[2025, 2026, 2027])
        for _, row in fc.iterrows():
            assert 0.0 <= row["base_forecast"] <= 100.0
            assert 0.0 <= row["optimistic"] <= 100.0
            assert 0.0 <= row["pessimistic"] <= 100.0
            assert row["base_ci_lower"] <= row["base_forecast"] <= row["base_ci_upper"]

    def test_scenario_ordering(self, forecaster):
        """Optimistic >= Base Case >= Pessimistic for all forecast years."""
        fc = forecaster.forecast_indicator("ACC_OWNERSHIP", forecast_years=[2025, 2026, 2027])
        for _, row in fc.iterrows():
            assert row["optimistic"] >= row["base_forecast"]
            assert row["base_forecast"] >= row["pessimistic"]

    def test_run_all_forecasts(self, forecaster):
        """run_all_forecasts combines ACC_OWNERSHIP and USG_DIGITAL_PAYMENT."""
        combined = forecaster.run_all_forecasts(save=False)
        assert len(combined) == 6  # 3 years x 2 indicators
        codes = set(combined["indicator_code"])
        assert "ACC_OWNERSHIP" in codes
        assert "USG_DIGITAL_PAYMENT" in codes
