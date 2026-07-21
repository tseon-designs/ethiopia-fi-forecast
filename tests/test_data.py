"""
test_data.py — Unit tests for data loading, schema validation, and enrichment.
"""

import sys
import os
import pytest
import pandas as pd
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import (
    load_unified_data,
    load_reference_codes,
    validate_schema,
    enrich_dataset,
    get_observations,
    get_events,
    get_impact_links,
    get_targets,
    get_indicator_series,
    MANDATORY_COLUMNS,
    VALID_RECORD_TYPES,
)


class TestDataLoading:
    """Tests for data loading functions."""

    def test_load_unified_data_returns_dataframe(self):
        """Unified data loads as a pandas DataFrame."""
        df = load_unified_data()
        assert isinstance(df, pd.DataFrame)
        assert len(df) > 0

    def test_load_unified_data_has_mandatory_columns(self):
        """All mandatory columns are present in unified data."""
        df = load_unified_data()
        for col in MANDATORY_COLUMNS:
            assert col in df.columns, f"Missing mandatory column: {col}"

    def test_load_unified_data_file_not_found(self):
        """Raises FileNotFoundError for non-existent file."""
        with pytest.raises(FileNotFoundError):
            load_unified_data("nonexistent_file.csv")

    def test_load_reference_codes_returns_dataframe(self):
        """Reference codes load as a pandas DataFrame."""
        df = load_reference_codes()
        assert isinstance(df, pd.DataFrame)
        assert "indicator_code" in df.columns

    def test_load_reference_codes_has_entries(self):
        """Reference codes table has at least 5 indicator codes."""
        df = load_reference_codes()
        assert len(df) >= 5


class TestSchemaValidation:
    """Tests for schema validation."""

    def test_valid_schema_passes(self):
        """The raw unified dataset passes schema validation."""
        df = load_unified_data()
        result = validate_schema(df)
        assert result["valid"] is True, f"Schema errors: {result['errors']}"

    def test_valid_record_types(self):
        """All record_type values are from the valid set."""
        df = load_unified_data()
        actual_types = set(df["record_type"].dropna().unique())
        assert actual_types.issubset(VALID_RECORD_TYPES), (
            f"Invalid types found: {actual_types - VALID_RECORD_TYPES}"
        )

    def test_no_duplicate_record_ids(self):
        """No duplicate record_ids exist."""
        df = load_unified_data()
        assert df["record_id"].duplicated().sum() == 0

    def test_invalid_schema_detected(self):
        """Schema validation catches missing mandatory columns."""
        bad_df = pd.DataFrame({"col_a": [1, 2], "col_b": [3, 4]})
        result = validate_schema(bad_df)
        assert result["valid"] is False
        assert len(result["errors"]) > 0

    def test_invalid_record_type_detected(self):
        """Schema validation catches invalid record_type values."""
        bad_df = pd.DataFrame({
            "record_id": ["test_1"],
            "record_type": ["invalid_type"],
            "confidence": ["high"],
            "source_name": ["test"],
            "collected_by": ["test"],
        })
        result = validate_schema(bad_df)
        assert result["valid"] is False


class TestEnrichment:
    """Tests for data enrichment."""

    def test_enrichment_adds_records(self):
        """Enrichment adds at least 5 new records."""
        df = load_unified_data()
        original_count = len(df)
        enriched = enrich_dataset(df, save=False)
        assert len(enriched) >= original_count + 5

    def test_enriched_schema_valid(self):
        """The enriched dataset still passes schema validation."""
        df = load_unified_data()
        enriched = enrich_dataset(df, save=False)
        result = validate_schema(enriched)
        assert result["valid"] is True, f"Schema errors: {result['errors']}"

    def test_enriched_has_impact_links(self):
        """Enriched dataset contains impact_link records."""
        df = load_unified_data()
        enriched = enrich_dataset(df, save=False)
        impact_links = get_impact_links(enriched)
        assert len(impact_links) >= 2

    def test_enriched_has_new_events(self):
        """Enriched dataset contains new event records."""
        df = load_unified_data()
        enriched = enrich_dataset(df, save=False)
        events = get_events(enriched)
        # Original dataset has events; enriched should have more
        original_events = get_events(df)
        assert len(events) > len(original_events)


class TestDataFilters:
    """Tests for data filtering helper functions."""

    def test_get_observations(self):
        """get_observations returns only observation records."""
        df = load_unified_data()
        obs = get_observations(df)
        assert all(obs["record_type"] == "observation")

    def test_get_events(self):
        """get_events returns only event records."""
        df = load_unified_data()
        events = get_events(df)
        assert all(events["record_type"] == "event")

    def test_get_indicator_series(self):
        """get_indicator_series extracts ACC_OWNERSHIP correctly."""
        df = load_unified_data()
        series = get_indicator_series(df, "ACC_OWNERSHIP")
        assert len(series) >= 5  # 2011, 2014, 2017, 2021, 2024
        assert series["year"].is_monotonic_increasing
        assert series["value"].iloc[0] == 14.0  # 2011 value
        assert series["value"].iloc[-1] == 49.0  # 2024 value

    def test_get_indicator_series_empty(self):
        """get_indicator_series returns empty for nonexistent indicator."""
        df = load_unified_data()
        series = get_indicator_series(df, "NONEXISTENT_CODE")
        assert len(series) == 0
