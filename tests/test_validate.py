
import pandas as pd
import pytest

from pipeline.validate import (
    validate_schema,
    validate_primary_key,
    data_quality_report
)


def test_valid_schema():

    df = pd.DataFrame({
        "id": [1, 2],
        "name": ["John", "Jane"]
    })

    assert validate_schema(
        df,
        ["id", "name"]
    )


def test_missing_column():

    df = pd.DataFrame({
        "id": [1, 2]
    })

    with pytest.raises(ValueError):
        validate_schema(
            df,
            ["id", "name"]
        )


def test_duplicate_primary_key():

    df = pd.DataFrame({
        "id": [1, 1],
        "name": ["John", "Jane"]
    })

    with pytest.raises(ValueError):
        validate_primary_key(df, "id")


def test_null_primary_key():

    df = pd.DataFrame({
        "id": [1, None],
        "name": ["John", "Jane"]
    })

    with pytest.raises(ValueError):
        validate_primary_key(df, "id")


def test_data_quality_report():

    df = pd.DataFrame({
        "id": [1, 1, 2],
        "name": ["John", "John", None]
    })

    report = data_quality_report(df)

    assert report["total_records"] == 3
    assert report["duplicate_records"] == 1
    assert report["missing_values"]["name"] == 1


def test_data_quality_report_with_dict_column():

    df = pd.DataFrame({
        "id": [1, 1, 2],
        "meta": [{"city": "NY"}, {"city": "NY"}, {"city": "LA"}]
    })

    report = data_quality_report(df)

    assert report["total_records"] == 3
    assert report["duplicate_records"] == 1
