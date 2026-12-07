
import pandas as pd
import pytest

from pipeline.transform import (
    standardize_columns,
    remove_duplicates,
    filter_date_range,
    transform_data
)


def test_standardize_columns():

    df = pd.DataFrame({
        "First Name": ["John"],
        "Email Address": ["john@example.com"]
    })

    result = standardize_columns(df)

    assert "first_name" in result.columns
    assert "email_address" in result.columns


def test_remove_duplicates():

    df = pd.DataFrame({
        "id": [1, 1, 2],
        "name": ["John", "John", "Jane"]
    })

    result = remove_duplicates(df)

    assert len(result) == 2


def test_remove_duplicates_with_dict_column():

    df = pd.DataFrame({
        "id": [1, 1, 2],
        "meta": [{"city": "NY"}, {"city": "NY"}, {"city": "LA"}]
    })

    result = remove_duplicates(df)

    assert len(result) == 2
    assert isinstance(result.iloc[0]["meta"], dict)


def test_transform_data():

    df = pd.DataFrame({
        "ID": [1, 2, 2],
        "Name": ["John", "Jane", "Jane"],
        "Email": [
            "john@example.com",
            "jane@example.com",
            "jane@example.com"
        ]
    })

    result = transform_data(
        df,
        primary_key="id",
        required_columns=["id"]
    )

    assert len(result) == 2
    assert "id" in result.columns
    assert "name" in result.columns


def test_filter_date_range():

    df = pd.DataFrame({
        "date": [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ],
        "value": [10, 20, 30]
    })

    result = filter_date_range(
        df,
        "date",
        "2026-12-01",
        "2026-12-03"
    )

    assert len(result) == 2


def test_invalid_date_range():

    df = pd.DataFrame({
        "date": ["2026-12-01"],
        "value": [10]
    })

    with pytest.raises(ValueError):
        filter_date_range(
            df,
            "date",
            "2026-12-05",
            "2026-12-01"
        )
