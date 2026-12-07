
import pandas as pd
import pytest

from pipeline.load import load_data, read_existing_data


def test_full_parquet_load(tmp_path):

    output = tmp_path / "users.parquet"

    df = pd.DataFrame({
        "id": [1, 2],
        "name": ["John", "Jane"]
    })

    result = load_data(
        df,
        output,
        mode="full",
        primary_key="id"
    )

    assert output.exists()
    assert len(result) == 2


def test_incremental_load(tmp_path):

    output = tmp_path / "users.parquet"

    existing = pd.DataFrame({
        "id": [1, 2],
        "name": ["John", "Jane"]
    })

    incoming = pd.DataFrame({
        "id": [2, 3],
        "name": ["Jane Updated", "Alex"]
    })

    load_data(
        existing,
        output,
        mode="full"
    )

    result = load_data(
        incoming,
        output,
        mode="incremental"
    )

    assert len(result) == 3

    updated = result.loc[
        result["id"] == 2,
        "name"
    ].iloc[0]

    assert updated == "Jane Updated"


def test_idempotent_loading(tmp_path):

    output = tmp_path / "users.parquet"

    df = pd.DataFrame({
        "id": [1, 2],
        "name": ["John", "Jane"]
    })

    load_data(df, output, mode="incremental")

    first = read_existing_data(output)

    load_data(df, output, mode="incremental")

    second = read_existing_data(output)

    assert len(first) == len(second) == 2


def test_duplicate_input_rejected(tmp_path):

    output = tmp_path / "users.parquet"

    df = pd.DataFrame({
        "id": [1, 1],
        "name": ["John", "Jane"]
    })

    with pytest.raises(ValueError):
        load_data(df, output, primary_key="id")


def test_invalid_load_mode(tmp_path):

    df = pd.DataFrame({
        "id": [1],
        "name": ["John"]
    })

    with pytest.raises(ValueError):
        load_data(
            df,
            tmp_path / "users.parquet",
            mode="invalid"
        )
