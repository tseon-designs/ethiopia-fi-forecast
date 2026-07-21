"""
forecaster.py — Forecasting Access & Usage Engine (2025-2027)

Combines baseline OLS trend regression with event-augmented impacts and S-curve lag
propagation to produce scenario-based forecasts (Base Case, Optimistic, Pessimistic)
with 95% confidence intervals.
"""

import sys
import json
import numpy as np
import pandas as pd
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from statsmodels.api import OLS, add_constant

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_enriched_data, get_indicator_series
from src.impact_model import calculate_cumulative_event_impacts

MODELS_DIR = PROJECT_ROOT / "models"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"


class FinancialInclusionForecaster:
    """
    Forecasting engine for financial inclusion indicators.
    """

    def __init__(self, df=None):
        self.df = df if df is not None else load_enriched_data()

    def fit_baseline_ols(self, indicator_code):
        """
        Fit OLS linear regression on historical observations for baseline trend.
        If less than 2 data points exist, uses a fallback slope based on overall growth.

        Returns
        -------
        dict
            Contains 'model', 'params', 'se', 'r2', 'series'
        """
        series = get_indicator_series(self.df, indicator_code)

        if len(series) == 0:
            raise ValueError(f"No data for indicator {indicator_code}")

        if len(series) == 1:
            # Fallback for single observation (e.g. USG_DIGITAL_PAYMENT 2024 = 35%)
            # Assume 2.5pp annual baseline growth rate prior to event impacts
            val_2024 = series["value"].iloc[0]
            year_2024 = series["year"].iloc[0]
            slope = 2.5
            intercept = val_2024 - slope * year_2024
            params = np.array([intercept, slope])
            return {
                "model": None,
                "params": params,
                "se": 1.5,
                "r2": 1.0,
                "series": series,
                "predict": lambda X: params[0] + params[1] * X[:, 1]
            }

        X = add_constant(series["year"].values)
        y = series["value"].values

        model = OLS(y, X).fit()
        residual_std = np.std(model.resid, ddof=2) if len(series) > 2 else 1.5

        return {
            "model": model,
            "params": model.params,
            "se": residual_std,
            "r2": model.rsquared,
            "series": series,
            "predict": lambda X: model.predict(X)
        }

    def forecast_indicator(self, indicator_code, forecast_years=None, confidence_level=0.95):
        """
        Generate scenario-based forecasts for an indicator.

        Scenarios:
        - Base Case: Baseline OLS + 1.0x cumulative event impact
        - Optimistic: Baseline OLS * 1.1 + 1.25x cumulative event impact
        - Pessimistic: Baseline OLS * 0.9 + 0.75x cumulative event impact

        Parameters
        ----------
        indicator_code : str
            e.g. 'ACC_OWNERSHIP', 'USG_DIGITAL_PAYMENT'
        forecast_years : list, optional
            Years to forecast. Defaults to [2025, 2026, 2027]
        confidence_level : float
            Default 0.95 (1.96 * SE)

        Returns
        -------
        pd.DataFrame
            Forecast results table.
        """
        if forecast_years is None:
            forecast_years = [2025, 2026, 2027]

        # 1. Fit baseline OLS
        ols_res = self.fit_baseline_ols(indicator_code)
        model = ols_res["model"]
        se = ols_res["se"]

        # Z-multiplier for CI
        z = 1.96 if confidence_level == 0.95 else 1.645

        # 2. Cumulative event impact
        cum_impact = calculate_cumulative_event_impacts(
            self.df, indicator_code, years=forecast_years
        )
        impact_map = dict(zip(cum_impact["year"], cum_impact["cumulative_impact"]))

        rows = []
        for y in forecast_years:
            X_pred = np.array([[1.0, float(y)]])
            baseline_val = float(ols_res["predict"](X_pred)[0])
            evt_imp = impact_map.get(y, 0.0)

            # Base Case
            base_forecast = baseline_val + evt_imp
            base_ci_lower = max(0.0, base_forecast - z * se)
            base_ci_upper = min(100.0, base_forecast + z * se)

            # Optimistic
            opt_forecast = (baseline_val * 1.03) + (evt_imp * 1.25)
            opt_ci_lower = max(0.0, opt_forecast - z * se)
            opt_ci_upper = min(100.0, opt_forecast + z * se)

            # Pessimistic
            pess_forecast = (baseline_val * 0.97) + (evt_imp * 0.75)
            pess_ci_lower = max(0.0, pess_forecast - z * se)
            pess_ci_upper = min(100.0, pess_forecast + z * se)

            rows.append({
                "indicator_code": indicator_code,
                "year": y,
                "baseline_ols": round(baseline_val, 2),
                "event_impact": round(evt_imp, 2),
                "base_forecast": round(base_forecast, 2),
                "base_ci_lower": round(base_ci_lower, 2),
                "base_ci_upper": round(base_ci_upper, 2),
                "optimistic": round(opt_forecast, 2),
                "optimistic_ci_lower": round(opt_ci_lower, 2),
                "optimistic_ci_upper": round(opt_ci_upper, 2),
                "pessimistic": round(pess_forecast, 2),
                "pessimistic_ci_lower": round(pess_ci_lower, 2),
                "pessimistic_ci_upper": round(pess_ci_upper, 2),
            })

        return pd.DataFrame(rows)

    def run_all_forecasts(self, save=True):
        """
        Run forecasts for Access (ACC_OWNERSHIP) and Usage (USG_DIGITAL_PAYMENT).

        Returns
        -------
        pd.DataFrame
            Combined forecasts DataFrame.
        """
        access_df = self.forecast_indicator("ACC_OWNERSHIP")
        usage_df = self.forecast_indicator("USG_DIGITAL_PAYMENT")

        combined = pd.concat([access_df, usage_df], ignore_index=True)

        if save:
            MODELS_DIR.mkdir(parents=True, exist_ok=True)

            csv_path = MODELS_DIR / "forecast_results.csv"
            combined.to_csv(csv_path, index=False)

            json_path = MODELS_DIR / "forecast_results.json"
            with open(json_path, "w") as f:
                json.dump(combined.to_dict(orient="records"), f, indent=2)

            print(f"[OK] Forecast results saved to:\n  - {csv_path}\n  - {json_path}")

        return combined

    def export_forecast_scenarios_plot(self, combined_df=None, save_path=None):
        """
        Export forecast scenario plot with confidence intervals shading.
        """
        if combined_df is None:
            combined_df = self.run_all_forecasts(save=False)

        if save_path is None:
            save_path = FIGURES_DIR / "forecast_scenarios.png"

        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), facecolor="#0d1117")

        colors = {
            "history": "#58a6ff",
            "base": "#3fb950",
            "optimistic": "#39d2c0",
            "pessimistic": "#f85149",
            "target": "#d29922",
        }

        # 1. Access Plot (ACC_OWNERSHIP)
        acc_hist = get_indicator_series(self.df, "ACC_OWNERSHIP")
        acc_fc = combined_df[combined_df["indicator_code"] == "ACC_OWNERSHIP"]

        ax1.set_facecolor("#161b22")
        ax1.plot(acc_hist["year"], acc_hist["value"], "o-", color=colors["history"], label="Historical", linewidth=2.5, markersize=8)

        # Plot scenario lines
        all_years = list(acc_hist["year"]) + list(acc_fc["year"])
        last_hist_year = acc_hist["year"].iloc[-1]
        last_hist_val = acc_hist["value"].iloc[-1]

        fc_years = [last_hist_year] + list(acc_fc["year"])
        base_vals = [last_hist_val] + list(acc_fc["base_forecast"])
        opt_vals = [last_hist_val] + list(acc_fc["optimistic"])
        pess_vals = [last_hist_val] + list(acc_fc["pessimistic"])

        ax1.plot(fc_years, base_vals, "o--", color=colors["base"], label="Base Case", linewidth=2.5, markersize=7)
        ax1.plot(fc_years, opt_vals, "^:", color=colors["optimistic"], label="Optimistic", linewidth=2.0)
        ax1.plot(fc_years, pess_vals, "v:", color=colors["pessimistic"], label="Pessimistic", linewidth=2.0)

        # Shading for Base Case CI
        ci_lower = [last_hist_val] + list(acc_fc["base_ci_lower"])
        ci_upper = [last_hist_val] + list(acc_fc["base_ci_upper"])
        ax1.fill_between(fc_years, ci_lower, ci_upper, color=colors["base"], alpha=0.15, label="95% CI (Base)")

        # NFIS Target line
        ax1.axhline(y=60, color=colors["target"], linestyle="--", linewidth=1.5, alpha=0.8, label="NFIS Target (60%)")

        ax1.set_title("Account Ownership Forecast (2025–2027)", fontsize=13, fontweight="bold", color="#c9d1d9")
        ax1.set_xlabel("Year", fontsize=11, color="#c9d1d9")
        ax1.set_ylabel("Account Ownership (%)", fontsize=11, color="#c9d1d9")
        ax1.set_xticks(range(2011, 2028, 2))
        ax1.tick_params(colors="#8b949e")
        ax1.grid(True, alpha=0.25)
        ax1.legend(loc="upper left", facecolor="#161b22", edgecolor="#30363d", labelcolor="#c9d1d9", fontsize=9)

        # 2. Usage Plot (USG_DIGITAL_PAYMENT)
        usg_hist = get_indicator_series(self.df, "USG_DIGITAL_PAYMENT")
        usg_fc = combined_df[combined_df["indicator_code"] == "USG_DIGITAL_PAYMENT"]

        ax2.set_facecolor("#161b22")
        if len(usg_hist) > 0:
            ax2.plot(usg_hist["year"], usg_hist["value"], "s-", color=colors["history"], label="Historical", linewidth=2.5, markersize=8)
            last_usg_year = usg_hist["year"].iloc[-1]
            last_usg_val = usg_hist["value"].iloc[-1]
        else:
            last_usg_year = 2024
            last_usg_val = 35.0

        u_fc_years = [last_usg_year] + list(usg_fc["year"])
        u_base_vals = [last_usg_val] + list(usg_fc["base_forecast"])
        u_opt_vals = [last_usg_val] + list(usg_fc["optimistic"])
        u_pess_vals = [last_usg_val] + list(usg_fc["pessimistic"])

        ax2.plot(u_fc_years, u_base_vals, "s--", color=colors["base"], label="Base Case", linewidth=2.5, markersize=7)
        ax2.plot(u_fc_years, u_opt_vals, "^:", color=colors["optimistic"], label="Optimistic", linewidth=2.0)
        ax2.plot(u_fc_years, u_pess_vals, "v:", color=colors["pessimistic"], label="Pessimistic", linewidth=2.0)

        u_ci_lower = [last_usg_val] + list(usg_fc["base_ci_lower"])
        u_ci_upper = [last_usg_val] + list(usg_fc["base_ci_upper"])
        ax2.fill_between(u_fc_years, u_ci_lower, u_ci_upper, color=colors["base"], alpha=0.15, label="95% CI (Base)")

        ax2.set_title("Digital Payment Usage Forecast (2025–2027)", fontsize=13, fontweight="bold", color="#c9d1d9")
        ax2.set_xlabel("Year", fontsize=11, color="#c9d1d9")
        ax2.set_ylabel("Digital Payment Usage (%)", fontsize=11, color="#c9d1d9")
        ax2.set_xticks(range(2021, 2028))
        ax2.tick_params(colors="#8b949e")
        ax2.grid(True, alpha=0.25)
        ax2.legend(loc="upper left", facecolor="#161b22", edgecolor="#30363d", labelcolor="#c9d1d9", fontsize=9)

        fig.suptitle(
            "Ethiopia Financial Inclusion Forecasting System (2025–2027)\nScenario Analysis & Confidence Intervals",
            fontsize=15, fontweight="bold", color="#c9d1d9", y=1.03
        )

        fig.tight_layout()
        fig.savefig(save_path, dpi=150, facecolor="#0d1117")
        plt.close(fig)
        print(f"[OK] Forecast plot saved to {save_path}")


if __name__ == "__main__":
    print("=" * 60)
    print("Ethiopia Financial Inclusion — Forecaster Engine")
    print("=" * 60)

    forecaster = FinancialInclusionForecaster()
    forecasts = forecaster.run_all_forecasts(save=True)

    print("\nForecast Results Summary:")
    print(forecasts.to_string(index=False))

    forecaster.export_forecast_scenarios_plot(forecasts)
