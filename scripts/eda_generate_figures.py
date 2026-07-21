"""
eda_generate_figures.py — Exploratory Data Analysis Figure Generator

Generates publication-quality figures for the Ethiopia Financial Inclusion
Forecasting System and saves them to reports/figures/.

Figures produced:
1. eda_findex_trajectory.png — Account Ownership vs Mobile Money (2011-2024)
2. eda_gender_gap.png — Male vs Female account ownership trajectory
3. eda_event_timeline.png — Events overlaid on inclusion indicators
"""

import sys
import os
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for PNG export
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

from src.data_loader import (
    load_enriched_data,
    load_unified_data,
    enrich_dataset,
    get_observations,
    get_events,
    get_indicator_series,
)

# Style configuration
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#161b22",
    "axes.edgecolor": "#30363d",
    "axes.labelcolor": "#c9d1d9",
    "text.color": "#c9d1d9",
    "xtick.color": "#8b949e",
    "ytick.color": "#8b949e",
    "grid.color": "#21262d",
    "grid.alpha": 0.7,
    "font.family": "sans-serif",
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
    "savefig.facecolor": "#0d1117",
})

# Color palette
COLORS = {
    "primary": "#58a6ff",
    "secondary": "#f0883e",
    "success": "#3fb950",
    "danger": "#f85149",
    "purple": "#bc8cff",
    "pink": "#f778ba",
    "cyan": "#39d2c0",
    "gold": "#d29922",
    "male": "#58a6ff",
    "female": "#f778ba",
    "gap": "#f85149",
}

FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load enriched data, generating it if necessary."""
    enriched_path = PROJECT_ROOT / "data" / "processed" / "ethiopia_fi_enriched.csv"
    if enriched_path.exists():
        return load_enriched_data()
    else:
        df = load_unified_data()
        return enrich_dataset(df, save=True)


def plot_findex_trajectory(df):
    """
    Figure 1: Historical Findex Trajectory
    Account Ownership vs Mobile Money Ownership (2011-2024)
    """
    acc_series = get_indicator_series(df, "ACC_OWNERSHIP")
    mm_series = get_indicator_series(df, "ACC_MM_ACCOUNT")

    fig, ax = plt.subplots(figsize=(12, 7))

    # Account Ownership
    ax.plot(
        acc_series["year"], acc_series["value"],
        marker="o", markersize=10, linewidth=2.5,
        color=COLORS["primary"], label="Account Ownership",
        zorder=5,
    )
    for _, row in acc_series.iterrows():
        ax.annotate(
            f"{row['value']:.0f}%",
            (row["year"], row["value"]),
            textcoords="offset points", xytext=(0, 14),
            ha="center", fontsize=9, fontweight="bold",
            color=COLORS["primary"],
        )

    # Mobile Money
    ax.plot(
        mm_series["year"], mm_series["value"],
        marker="s", markersize=9, linewidth=2.5,
        color=COLORS["secondary"], label="Mobile Money Account",
        zorder=5,
    )
    for _, row in mm_series.iterrows():
        ax.annotate(
            f"{row['value']:.1f}%",
            (row["year"], row["value"]),
            textcoords="offset points", xytext=(0, -18),
            ha="center", fontsize=9, fontweight="bold",
            color=COLORS["secondary"],
        )

    # NFIS Target line
    ax.axhline(y=60, color=COLORS["gold"], linestyle="--", linewidth=1.5, alpha=0.7)
    ax.annotate(
        "NFIS-II Target: 60%",
        xy=(2024, 60), xytext=(2019, 62),
        fontsize=10, color=COLORS["gold"], fontweight="bold",
    )

    # Shading for Findex waves
    findex_years = [2011, 2014, 2017, 2021, 2024]
    for i, year in enumerate(findex_years):
        ax.axvspan(year - 0.15, year + 0.15, alpha=0.05, color=COLORS["primary"])

    ax.set_xlabel("Year", fontsize=12, fontweight="bold")
    ax.set_ylabel("Percentage (% of population age 15+)", fontsize=12, fontweight="bold")
    ax.set_title(
        "Ethiopia Financial Inclusion Trajectory (2011-2024)\nAccount Ownership vs Mobile Money Penetration",
        fontsize=15, fontweight="bold", pad=15,
    )
    ax.set_xlim(2010, 2025)
    ax.set_ylim(-2, 70)
    ax.set_xticks([2011, 2014, 2017, 2021, 2024])
    ax.legend(loc="upper left", framealpha=0.8, edgecolor="#30363d")
    ax.grid(True, alpha=0.3)

    # Add Findex wave labels
    for i, year in enumerate(findex_years):
        ax.text(
            year, -1, f"Wave {i+1}",
            ha="center", va="top", fontsize=8, color="#8b949e",
        )

    filepath = FIGURES_DIR / "eda_findex_trajectory.png"
    fig.savefig(filepath)
    plt.close(fig)
    print(f"[OK] Saved: {filepath}")


def plot_gender_gap(df):
    """
    Figure 2: Gender Gap Trajectory
    Male vs Female Account Ownership (2011-2024)
    """
    male = get_indicator_series(df, "ACC_OWNERSHIP_MALE")
    female = get_indicator_series(df, "ACC_OWNERSHIP_FEMALE")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7), gridspec_kw={"width_ratios": [2, 1]})

    # Panel 1: Trajectory lines
    ax1.plot(
        male["year"], male["value"],
        marker="o", markersize=9, linewidth=2.5,
        color=COLORS["male"], label="Male",
    )
    ax1.plot(
        female["year"], female["value"],
        marker="D", markersize=9, linewidth=2.5,
        color=COLORS["female"], label="Female",
    )

    # Shade the gap
    ax1.fill_between(
        male["year"], male["value"], female["value"],
        alpha=0.15, color=COLORS["danger"], label="Gender Gap",
    )

    for _, row in male.iterrows():
        ax1.annotate(
            f"{row['value']:.0f}%",
            (row["year"], row["value"]),
            textcoords="offset points", xytext=(0, 12),
            ha="center", fontsize=9, fontweight="bold",
            color=COLORS["male"],
        )
    for _, row in female.iterrows():
        ax1.annotate(
            f"{row['value']:.0f}%",
            (row["year"], row["value"]),
            textcoords="offset points", xytext=(0, -16),
            ha="center", fontsize=9, fontweight="bold",
            color=COLORS["female"],
        )

    ax1.set_xlabel("Year", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Account Ownership (%)", fontsize=12, fontweight="bold")
    ax1.set_title("Account Ownership by Gender", fontsize=14, fontweight="bold")
    ax1.legend(loc="upper left", framealpha=0.8, edgecolor="#30363d")
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(2010, 2025)

    # Panel 2: Gender gap bar chart
    gap = male["value"].values - female["value"].values
    years = male["year"].values
    bar_colors = [COLORS["danger"] if g > 10 else COLORS["gold"] for g in gap]

    bars = ax2.bar(years, gap, width=1.5, color=bar_colors, alpha=0.8, edgecolor="#30363d")
    for bar, g in zip(bars, gap):
        ax2.text(
            bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
            f"{g:.0f}pp", ha="center", fontsize=10, fontweight="bold",
            color=COLORS["danger"],
        )

    ax2.set_xlabel("Year", fontsize=12, fontweight="bold")
    ax2.set_ylabel("Gender Gap (pp)", fontsize=12, fontweight="bold")
    ax2.set_title("Gender Gap Trend", fontsize=14, fontweight="bold")
    ax2.set_xticks(years)
    ax2.set_xticklabels(years, rotation=45)
    ax2.grid(True, alpha=0.3, axis="y")

    fig.suptitle(
        "Ethiopia: Gender Gap in Financial Inclusion (2011-2024)",
        fontsize=16, fontweight="bold", y=1.02,
    )
    fig.tight_layout()

    filepath = FIGURES_DIR / "eda_gender_gap.png"
    fig.savefig(filepath)
    plt.close(fig)
    print(f"[OK] Saved: {filepath}")


def plot_event_timeline(df):
    """
    Figure 3: Event Timeline
    Key market events overlaid on inclusion indicators
    """
    acc_series = get_indicator_series(df, "ACC_OWNERSHIP")
    mm_series = get_indicator_series(df, "ACC_MM_ACCOUNT")

    # Key events with positioning
    events = [
        (2020, "NBE Mobile Money\nDirective", -25, COLORS["purple"]),
        (2021, "Telebirr Launch\n(May 2021)", 20, COLORS["success"]),
        (2022, "Safaricom\nEthiopia Entry", -25, COLORS["cyan"]),
        (2023, "M-Pesa\nLaunch", 20, COLORS["pink"]),
        (2024, "Fayda e-KYC\nMandate", -25, COLORS["gold"]),
        (2024.3, "EthSwitch\nQR Launch", 20, COLORS["secondary"]),
    ]

    fig, ax = plt.subplots(figsize=(14, 8))

    # Plot indicators
    ax.plot(
        acc_series["year"], acc_series["value"],
        marker="o", markersize=9, linewidth=2.5,
        color=COLORS["primary"], label="Account Ownership (%)",
        zorder=5,
    )
    ax.plot(
        mm_series["year"], mm_series["value"],
        marker="s", markersize=9, linewidth=2.5,
        color=COLORS["secondary"], label="Mobile Money (%)",
        zorder=5,
    )

    # Add event markers and annotations
    for year, label, y_offset, color in events:
        # Find the closest y-value for positioning
        if year <= 2024:
            closest_idx = (acc_series["year"] - year).abs().idxmin()
            y_pos = acc_series.loc[closest_idx, "value"]
        else:
            y_pos = 49  # Use latest value

        ax.axvline(x=year, color=color, linestyle=":", linewidth=1.2, alpha=0.5, zorder=2)
        ax.annotate(
            label,
            xy=(year, y_pos),
            xytext=(0, y_offset),
            textcoords="offset points",
            ha="center", fontsize=8.5, fontweight="bold",
            color=color,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#161b22", edgecolor=color, alpha=0.9),
            arrowprops=dict(arrowstyle="->", color=color, lw=1.2),
            zorder=10,
        )

    # Shade the "mobile money era"
    ax.axvspan(2020, 2025, alpha=0.04, color=COLORS["success"], label="Mobile Money Era")

    ax.set_xlabel("Year", fontsize=12, fontweight="bold")
    ax.set_ylabel("Percentage (% of population age 15+)", fontsize=12, fontweight="bold")
    ax.set_title(
        "Ethiopia Financial Inclusion: Event Timeline & Impact\n"
        "Key Market Events Overlaid on Findex Indicators",
        fontsize=15, fontweight="bold", pad=15,
    )
    ax.set_xlim(2010, 2025.5)
    ax.set_ylim(-3, 65)
    ax.legend(loc="upper left", framealpha=0.8, edgecolor="#30363d", fontsize=10)
    ax.grid(True, alpha=0.3)

    # Add insight annotation box
    insight_text = (
        "DIVERGENCE PARADOX:\n"
        "Despite 64M+ mobile money accounts,\n"
        "account ownership grew only +3pp\n"
        "(2021-2024), suggesting high\n"
        "duplication and dormancy rates."
    )
    ax.text(
        0.98, 0.35, insight_text,
        transform=ax.transAxes,
        fontsize=9, color=COLORS["danger"],
        verticalalignment="top", horizontalalignment="right",
        bbox=dict(
            boxstyle="round,pad=0.5",
            facecolor="#161b22",
            edgecolor=COLORS["danger"],
            alpha=0.9,
        ),
    )

    filepath = FIGURES_DIR / "eda_event_timeline.png"
    fig.savefig(filepath)
    plt.close(fig)
    print(f"[OK] Saved: {filepath}")


if __name__ == "__main__":
    print("=" * 60)
    print("Ethiopia FI — Generating EDA Figures")
    print("=" * 60)

    df = load_data()
    print(f"\nLoaded {len(df)} records")

    print("\nGenerating Figure 1: Findex Trajectory...")
    plot_findex_trajectory(df)

    print("Generating Figure 2: Gender Gap...")
    plot_gender_gap(df)

    print("Generating Figure 3: Event Timeline...")
    plot_event_timeline(df)

    print("\n[DONE] All EDA figures saved to reports/figures/")
