"""
data_loader.py — Data Loading, Validation, and Enrichment Module

Handles loading the unified Ethiopia Financial Inclusion dataset,
validating schema integrity, and enriching with additional records.
"""

import os
import pandas as pd
from pathlib import Path

# Project root (assumes this file lives in src/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Default paths
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

UNIFIED_DATA_FILE = RAW_DATA_DIR / "ethiopia_fi_unified_data.csv"
REFERENCE_CODES_FILE = RAW_DATA_DIR / "reference_codes.csv"
ENRICHED_DATA_FILE = PROCESSED_DATA_DIR / "ethiopia_fi_enriched.csv"

# Mandatory columns for schema validation
MANDATORY_COLUMNS = [
    "record_id",
    "record_type",
    "confidence",
    "source_name",
    "collected_by",
]

# Valid record types
VALID_RECORD_TYPES = {"observation", "event", "impact_link", "target"}


def load_unified_data(filepath=None):
    """
    Load the unified Ethiopia Financial Inclusion dataset.

    Parameters
    ----------
    filepath : str or Path, optional
        Path to the CSV file. Defaults to data/raw/ethiopia_fi_unified_data.csv.

    Returns
    -------
    pd.DataFrame
        The loaded dataset.

    Raises
    ------
    FileNotFoundError
        If the data file does not exist.
    """
    filepath = Path(filepath) if filepath else UNIFIED_DATA_FILE
    if not filepath.exists():
        raise FileNotFoundError(f"Unified data file not found: {filepath}")

    df = pd.read_csv(filepath)
    return df


def load_reference_codes(filepath=None):
    """
    Load the indicator reference codes lookup table.

    Parameters
    ----------
    filepath : str or Path, optional
        Path to the reference codes CSV.

    Returns
    -------
    pd.DataFrame
        The reference codes dataframe.
    """
    filepath = Path(filepath) if filepath else REFERENCE_CODES_FILE
    if not filepath.exists():
        raise FileNotFoundError(f"Reference codes file not found: {filepath}")

    return pd.read_csv(filepath)


def validate_schema(df):
    """
    Validate the unified dataset schema.

    Checks:
    - All mandatory columns are present.
    - record_type values are from the valid set.
    - No duplicate record_ids.

    Parameters
    ----------
    df : pd.DataFrame
        The unified dataset.

    Returns
    -------
    dict
        Validation results with keys: 'valid', 'errors', 'warnings'.
    """
    results = {"valid": True, "errors": [], "warnings": []}

    # Check mandatory columns
    missing_cols = [col for col in MANDATORY_COLUMNS if col not in df.columns]
    if missing_cols:
        results["valid"] = False
        results["errors"].append(f"Missing mandatory columns: {missing_cols}")

    # Check record_type values
    if "record_type" in df.columns:
        invalid_types = set(df["record_type"].dropna().unique()) - VALID_RECORD_TYPES
        if invalid_types:
            results["valid"] = False
            results["errors"].append(f"Invalid record_type values: {invalid_types}")

    # Check for duplicate record_ids
    if "record_id" in df.columns:
        duplicates = df[df["record_id"].duplicated()]["record_id"].tolist()
        if duplicates:
            results["warnings"].append(f"Duplicate record_ids found: {duplicates}")

    # Check for null mandatory fields
    for col in MANDATORY_COLUMNS:
        if col in df.columns:
            null_count = df[col].isnull().sum()
            if null_count > 0:
                results["warnings"].append(
                    f"Column '{col}' has {null_count} null values"
                )

    return results


def get_enrichment_records():
    """
    Return a list of enrichment records to add to the dataset.

    Returns at least 5 new records covering observations, events,
    and impact links as specified by the 10 Academy challenge.

    Returns
    -------
    list[dict]
        List of dictionaries, each representing a new record.
    """
    enrichment = [
        # --- New Observations ---
        {
            "record_id": "OBS_P2P_CROSSOVER_2025",
            "record_type": "observation",
            "indicator_code": "USG_P2P_VOLUME",
            "indicator_name": "P2P Volume Surpasses ATM Withdrawals",
            "year": 2025,
            "value": None,
            "unit": "qualitative",
            "confidence": "medium",
            "source_name": "NBE Annual Report 2024/25",
            "source_url": "https://nbebank.com/annual-report-2025",
            "collected_by": "Selam Analytics",
            "parent_id": "",
            "related_indicator": "",
            "impact_magnitude": "",
            "lag_months": "",
            "notes": "P2P digital transfer volume surpassed ATM cash withdrawals for the first time in 2025",
        },
        {
            "record_id": "OBS_4G_COVERAGE_2025",
            "record_type": "observation",
            "indicator_code": "SUP_4G_COVERAGE",
            "indicator_name": "4G Population Coverage",
            "year": 2025,
            "value": 78.0,
            "unit": "percent",
            "confidence": "medium",
            "source_name": "Ethio Telecom/ECA Report",
            "source_url": "https://www.ethiotelecom.et/coverage",
            "collected_by": "Selam Analytics",
            "parent_id": "",
            "related_indicator": "",
            "impact_magnitude": "",
            "lag_months": "",
            "notes": "4G coverage reaches 78% of population, enabling wider mobile financial services access",
        },
        {
            "record_id": "OBS_FAYDA_REG_2025",
            "record_type": "observation",
            "indicator_code": "POL_FAYDA_ID",
            "indicator_name": "Fayda Digital ID Registrations",
            "year": 2025,
            "value": 12500000,
            "unit": "count",
            "confidence": "medium",
            "source_name": "NIDP/Fayda Progress Report",
            "source_url": "https://id.gov.et",
            "collected_by": "Selam Analytics",
            "parent_id": "",
            "related_indicator": "",
            "impact_magnitude": "",
            "lag_months": "",
            "notes": "Fayda Digital ID registrations exceed 12.5 million as of early 2025",
        },
        # --- New Events ---
        {
            "record_id": "EVT_FAYDA_EKYC_2024",
            "record_type": "event",
            "indicator_code": "POL_EKYC_MANDATE",
            "indicator_name": "Fayda Digital ID e-KYC Mandate",
            "year": 2024,
            "value": None,
            "unit": "",
            "confidence": "high",
            "source_name": "National Bank of Ethiopia",
            "source_url": "https://nbebank.com/directives",
            "collected_by": "Selam Analytics",
            "parent_id": "",
            "related_indicator": "",
            "impact_magnitude": "",
            "lag_months": "",
            "notes": "NBE mandates Fayda-based e-KYC for all financial account openings — September 2024",
        },
        {
            "record_id": "EVT_QR_INTEROP_2024",
            "record_type": "event",
            "indicator_code": "INF_QR_INTEROP",
            "indicator_name": "EthSwitch National Interoperable QR Launch",
            "year": 2024,
            "value": None,
            "unit": "",
            "confidence": "high",
            "source_name": "EthSwitch S.C.",
            "source_url": "https://ethswitch.com",
            "collected_by": "Selam Analytics",
            "parent_id": "",
            "related_indicator": "",
            "impact_magnitude": "",
            "lag_months": "",
            "notes": "EthSwitch launches national interoperable QR payment standard — November 2024",
        },
        {
            "record_id": "EVT_ETHIO_MERCHANT_2025",
            "record_type": "event",
            "indicator_code": "ACC_MM_ACCOUNT",
            "indicator_name": "Ethio Telecom Merchant Pay Push",
            "year": 2025,
            "value": None,
            "unit": "",
            "confidence": "medium",
            "source_name": "Ethio Telecom",
            "source_url": "https://www.ethiotelecom.et",
            "collected_by": "Selam Analytics",
            "parent_id": "",
            "related_indicator": "",
            "impact_magnitude": "",
            "lag_months": "",
            "notes": "Ethio Telecom aggressive merchant payment onboarding campaign targeting 500K+ merchants",
        },
        # --- Impact Links ---
        {
            "record_id": "IMP_FAYDA_ACCESS",
            "record_type": "impact_link",
            "indicator_code": "",
            "indicator_name": "Fayda e-KYC → Account Ownership Impact",
            "year": 2024,
            "value": None,
            "unit": "",
            "confidence": "medium",
            "source_name": "Selam Analytics Estimate",
            "source_url": "",
            "collected_by": "Selam Analytics",
            "parent_id": "EVT_FAYDA_EKYC_2024",
            "related_indicator": "ACC_OWNERSHIP",
            "impact_magnitude": 2.0,
            "lag_months": 12,
            "notes": "Fayda e-KYC mandate expected to add +2pp to account ownership with 12-month full propagation lag",
        },
        {
            "record_id": "IMP_QR_USAGE",
            "record_type": "impact_link",
            "indicator_code": "",
            "indicator_name": "Interoperable QR → Digital Payment Usage Impact",
            "year": 2024,
            "value": None,
            "unit": "",
            "confidence": "medium",
            "source_name": "Selam Analytics Estimate",
            "source_url": "",
            "collected_by": "Selam Analytics",
            "parent_id": "EVT_QR_INTEROP_2024",
            "related_indicator": "USG_DIGITAL_PAYMENT",
            "impact_magnitude": 3.5,
            "lag_months": 6,
            "notes": "Interoperable QR expected to add +3.5pp to digital payment usage with 6-month lag",
        },
        {
            "record_id": "IMP_TELEBIRR_MM",
            "record_type": "impact_link",
            "indicator_code": "",
            "indicator_name": "Telebirr Launch → Mobile Money Impact",
            "year": 2021,
            "value": None,
            "unit": "",
            "confidence": "high",
            "source_name": "Selam Analytics Estimate (validated against Findex)",
            "source_url": "",
            "collected_by": "Selam Analytics",
            "parent_id": "EVT_TELEBIRR_2021",
            "related_indicator": "ACC_MM_ACCOUNT",
            "impact_magnitude": 8.0,
            "lag_months": 18,
            "notes": "Telebirr drove mobile money from 0.3% to 4.7% (2017-2021) and onward; +8pp total expected impact over 18 months",
        },
        {
            "record_id": "IMP_MERCHANT_USAGE",
            "record_type": "impact_link",
            "indicator_code": "",
            "indicator_name": "Merchant Pay → Digital Payment Usage Impact",
            "year": 2025,
            "value": None,
            "unit": "",
            "confidence": "low",
            "source_name": "Selam Analytics Estimate",
            "source_url": "",
            "collected_by": "Selam Analytics",
            "parent_id": "EVT_ETHIO_MERCHANT_2025",
            "related_indicator": "USG_DIGITAL_PAYMENT",
            "impact_magnitude": 2.5,
            "lag_months": 9,
            "notes": "Merchant payment expansion expected to add +2.5pp to digital payment usage with 9-month lag",
        },
    ]
    return enrichment


def enrich_dataset(df=None, save=True):
    """
    Enrich the unified dataset with additional records.

    Parameters
    ----------
    df : pd.DataFrame, optional
        Base dataset. If None, loads from default path.
    save : bool
        Whether to save the enriched dataset to disk.

    Returns
    -------
    pd.DataFrame
        The enriched dataset.
    """
    if df is None:
        df = load_unified_data()

    new_records = get_enrichment_records()
    enrichment_df = pd.DataFrame(new_records)

    # Ensure column alignment
    for col in df.columns:
        if col not in enrichment_df.columns:
            enrichment_df[col] = ""
    enrichment_df = enrichment_df[df.columns]

    enriched = pd.concat([df, enrichment_df], ignore_index=True)

    if save:
        PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
        enriched.to_csv(ENRICHED_DATA_FILE, index=False)
        print(f"[OK] Enriched dataset saved to {ENRICHED_DATA_FILE}")
        print(f"   Original records: {len(df)}")
        print(f"   New records added: {len(new_records)}")
        print(f"   Total records: {len(enriched)}")

    return enriched


def load_enriched_data(filepath=None):
    """
    Load the enriched dataset.

    Parameters
    ----------
    filepath : str or Path, optional
        Path to the enriched CSV. Defaults to data/processed/ethiopia_fi_enriched.csv.

    Returns
    -------
    pd.DataFrame
        The enriched dataset.
    """
    filepath = Path(filepath) if filepath else ENRICHED_DATA_FILE
    if not filepath.exists():
        raise FileNotFoundError(
            f"Enriched data file not found: {filepath}. "
            "Run enrich_dataset() first."
        )
    return pd.read_csv(filepath)


def get_observations(df):
    """Filter dataset to observation records only."""
    return df[df["record_type"] == "observation"].copy()


def get_events(df):
    """Filter dataset to event records only."""
    return df[df["record_type"] == "event"].copy()


def get_impact_links(df):
    """Filter dataset to impact_link records only."""
    return df[df["record_type"] == "impact_link"].copy()


def get_targets(df):
    """Filter dataset to target records only."""
    return df[df["record_type"] == "target"].copy()


def get_indicator_series(df, indicator_code):
    """
    Extract a time series for a specific indicator from observations.

    Parameters
    ----------
    df : pd.DataFrame
        The unified/enriched dataset.
    indicator_code : str
        The indicator code (e.g., 'ACC_OWNERSHIP').

    Returns
    -------
    pd.DataFrame
        Sorted by year with columns: year, value.
    """
    obs = get_observations(df)
    series = obs[obs["indicator_code"] == indicator_code][["year", "value"]].copy()
    series = series.dropna(subset=["value"])
    series = series.sort_values("year").reset_index(drop=True)
    return series


if __name__ == "__main__":
    # Quick demo
    print("=" * 60)
    print("Ethiopia Financial Inclusion — Data Loader")
    print("=" * 60)

    # Load raw data
    df = load_unified_data()
    print(f"\nLoaded {len(df)} records from unified dataset")
    print(f"Record types: {df['record_type'].value_counts().to_dict()}")

    # Validate
    validation = validate_schema(df)
    print(f"\nSchema validation: {'PASS' if validation['valid'] else 'FAIL'}")
    for err in validation["errors"]:
        print(f"  ERROR: {err}")
    for warn in validation["warnings"]:
        print(f"  WARN: {warn}")

    # Enrich
    enriched = enrich_dataset(df, save=True)
    print(f"\nEnriched dataset record types: {enriched['record_type'].value_counts().to_dict()}")

    # Show ACC_OWNERSHIP series
    acc_series = get_indicator_series(enriched, "ACC_OWNERSHIP")
    print(f"\nAccount Ownership Trajectory:")
    print(acc_series.to_string(index=False))
