"""
impact_model.py — Event Impact Association Matrix and Lag Propagation Model

Parses impact_link relationships between events and inclusion indicators,
builds the Event-Indicator Association Matrix, and calculates S-curve lag decay
propagation over time.
"""

import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_enriched_data, get_events, get_impact_links, get_observations


def build_event_indicator_matrix(df=None):
    """
    Build the Event-Indicator Association Matrix.

    Rows = Events (parent_id / event name)
    Columns = Indicators (related_indicator)
    Values = Impact Magnitude (percentage points)

    Returns
    -------
    pd.DataFrame
        Event-Indicator Matrix (Events x Indicators).
    """
    if df is None:
        df = load_enriched_data()

    impact_links = get_impact_links(df)
    events = get_events(df)

    # Merge impact links with event names for clear labels
    merged = impact_links.merge(
        events[["record_id", "indicator_name", "year"]],
        left_on="parent_id",
        right_on="record_id",
        suffixes=("", "_evt"),
        how="left",
    )

    # Fallback to indicator_name or parent_id if missing
    merged["event_label"] = merged["indicator_name_evt"].fillna(merged["parent_id"]) + " (" + merged["year_evt"].astype(str) + ")"

    # Ensure impact_magnitude is numeric
    merged["impact_magnitude"] = pd.to_numeric(merged["impact_magnitude"], errors="coerce").fillna(0.0)

    # Pivot table
    matrix = merged.pivot_table(
        index="event_label",
        columns="related_indicator",
        values="impact_magnitude",
        aggfunc="sum",
        fill_value=0.0,
    )

    return matrix


def s_curve_lag_decay(t, event_year, magnitude, lag_months=12, tau=1.0):
    """
    Calculate S-curve lag propagation of an event impact at time t (in years).

    Impact(t) = Magnitude * (1 - exp(-(t - lag_years) / tau))  for t >= lag_years
    Impact(t) = 0  for t < event_year

    Parameters
    ----------
    t : float or np.ndarray
        Evaluation year (e.g. 2025.0)
    event_year : float
        Year the event occurred (e.g. 2021.0)
    magnitude : float
        Total impact magnitude (+pp or -pp)
    lag_months : float
        Lag in months until impact begins/scales
    tau : float
        Time constant controlling S-curve steepness (years)

    Returns
    -------
    float or np.ndarray
        Impact at time t.
    """
    t = np.array(t, dtype=float)
    lag_years = lag_months / 12.0
    effective_t = t - event_year

    # If before event_year, impact is 0
    # Between event_year and event_year + lag_years, impact ramps up
    # After event_year + lag_years, impact approaches magnitude according to exponential S-curve
    impact = np.where(
        effective_t < 0,
        0.0,
        magnitude * (1.0 - np.exp(-np.maximum(0.0, effective_t) / (tau + 0.1 * lag_years)))
    )

    return impact


def calculate_cumulative_event_impacts(df, target_indicator, years=None):
    """
    Calculate cumulative impact of all relevant events on a target indicator over time.

    Parameters
    ----------
    df : pd.DataFrame
        Enriched dataset
    target_indicator : str
        Indicator code (e.g. 'ACC_OWNERSHIP', 'USG_DIGITAL_PAYMENT')
    years : list or np.ndarray, optional
        Years to evaluate (e.g. [2021, 2022, 2023, 2024, 2025, 2026, 2027])

    Returns
    -------
    pd.DataFrame
        DataFrame with columns ['year', 'cumulative_impact']
    """
    if df is None:
        df = load_enriched_data()

    if years is None:
        years = np.arange(2020, 2028)

    impact_links = get_impact_links(df)
    events = get_events(df)

    # Filter links for target indicator
    target_links = impact_links[impact_links["related_indicator"] == target_indicator]

    merged = target_links.merge(
        events[["record_id", "year"]],
        left_on="parent_id",
        right_on="record_id",
        suffixes=("", "_evt"),
        how="left",
    )

    total_impacts = np.zeros(len(years), dtype=float)

    for _, row in merged.iterrows():
        evt_year = float(row["year_evt"]) if pd.notnull(row["year_evt"]) else float(row["year"])
        mag = float(row["impact_magnitude"]) if pd.notnull(row["impact_magnitude"]) else 0.0
        lag = float(row["lag_months"]) if pd.notnull(row["lag_months"]) else 12.0

        event_impact = s_curve_lag_decay(years, evt_year, mag, lag_months=lag)
        total_impacts += event_impact

    result = pd.DataFrame({
        "year": years,
        "cumulative_impact": total_impacts,
    })
    return result


def export_event_impact_matrix_plot(matrix=None, save_path=None):
    """
    Export Event-Indicator Association Matrix table and heatmap.

    Parameters
    ----------
    matrix : pd.DataFrame, optional
        Matrix generated by build_event_indicator_matrix()
    save_path : str or Path, optional
        Path to save figure. Defaults to reports/figures/event_impact_matrix.png
    """
    if matrix is None:
        matrix = build_event_indicator_matrix()

    if save_path is None:
        save_path = PROJECT_ROOT / "reports" / "figures" / "event_impact_matrix.png"

    save_path = Path(save_path)
    save_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 6), facecolor="#0d1117")
    ax.set_facecolor("#161b22")

    sns.heatmap(
        matrix,
        annot=True,
        fmt=".1f",
        cmap="YlGnBu",
        cbar=True,
        linewidths=1,
        linecolor="#30363d",
        ax=ax,
        annot_kws={"size": 11, "weight": "bold"},
    )

    ax.set_title(
        "Event-Indicator Association Matrix (Impact Magnitudes in pp)",
        fontsize=14,
        fontweight="bold",
        color="#c9d1d9",
        pad=15,
    )
    ax.set_xlabel("Target Indicator Code", fontsize=11, fontweight="bold", color="#c9d1d9")
    ax.set_ylabel("Market / Policy Event", fontsize=11, fontweight="bold", color="#c9d1d9")

    plt.xticks(rotation=45, ha="right", color="#8b949e")
    plt.yticks(rotation=0, color="#8b949e")

    fig.tight_layout()
    fig.savefig(save_path, dpi=150, facecolor="#0d1117")
    plt.close(fig)
    print(f"[OK] Event impact matrix plot saved to {save_path}")


if __name__ == "__main__":
    print("=" * 60)
    print("Ethiopia Financial Inclusion — Event Impact Model")
    print("=" * 60)

    df = load_enriched_data()
    matrix = build_event_indicator_matrix(df)
    print("\nEvent-Indicator Association Matrix:")
    print(matrix.to_string())

    export_event_impact_matrix_plot(matrix)

    print("\nCumulative Impact on Account Ownership (ACC_OWNERSHIP):")
    cum_acc = calculate_cumulative_event_impacts(df, "ACC_OWNERSHIP", np.arange(2021, 2028))
    print(cum_acc.to_string(index=False))
