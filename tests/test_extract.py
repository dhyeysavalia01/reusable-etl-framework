import pandas as pd
import pytest
from pipeline.extract import extract_csv


def test_extract_csv(tmp_path):
    file_path = tmp_path / "users.csv"

    df = pd.DataFrame({
        "id": [1, 2],
        "name": ["John", "Jane"]
    })

    df.to_csv(file_path, index=False)

    result = extract_csv(file_path)

    assert len(result) == 2
    assert list(result.columns) == ["id", "name"]


def test_missing_csv():

    with pytest.raises(FileNotFoundError):
        extract_csv("nonexistent.csv")


def test_empty_csv(tmp_path):

    file_path = tmp_path / "empty.csv"

    file_path.write_text("id,name\n")

    with pytest.raises(ValueError):
        extract_csv(file_path)
