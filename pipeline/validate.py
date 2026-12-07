# checks the structural and logical quality of the incoming data
import json
import pandas as pd
from pipeline.logger import logger


def _is_unhashable(val):
    try:
        hash(val)
        return False
    except TypeError:
        return True


def to_hashable_df(df):
    """Return a copy of df with unhashable values serialized so pandas can hash rows."""
    result = df.copy()
    for col in result.select_dtypes(include=["object"]).columns:
        if result[col].map(_is_unhashable).any():
            result[col] = result[col].map(
                lambda v: json.dumps(v, sort_keys=True, default=str)
                if _is_unhashable(v)
                else v
            )
    return result

def validate_not_empty(df):
    if df is None or df.empty:
        raise ValueError("Dataset is empty")

    return True


def validate_schema(df, required_columns):
    validate_not_empty(df)      # must have values
    missing_columns = (set(required_columns) - set(df.columns))

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    logger.info("Schema validation successful")
    return True


def validate_primary_key(df, primary_key):
    if primary_key not in df.columns:       # is must be in columns list
        raise ValueError(f"Primary key '{primary_key}' not found")

    if df[primary_key].isnull().any():      # PK must not have null values
        raise ValueError(f"Null values found in primary key: {primary_key}")

    if df[primary_key].duplicated().any():  # PK must be unique
        raise ValueError(f"Duplicate primary keys found: {primary_key}")
    logger.info("Primary key validation successful")

    return True


def validate_data_types(df, expected_types):
    for column, expected_type in expected_types.items():

        if column not in df.columns:
            raise ValueError(f"Column not found: {column}")

        if not pd.api.types.is_dtype_equal(df[column].dtype,expected_type):

            raise TypeError(
                f"Invalid datatype for {column}. "
                f"Expected {expected_type}, "
                f"got {df[column].dtype}"
            )

    return True


def data_quality_report(df):

    report = {
        "total_records": len(df),
        "total_columns": len(df.columns),
        "duplicate_records": int(to_hashable_df(df).duplicated().sum()),
        "missing_values": (
            df.isnull().sum().to_dict()
        )
    }

    logger.info(f"🚀 Data quality report: {report}")

    return report


def validate_data(df, required_columns, primary_key):

    validate_schema(df, required_columns)
    validate_primary_key(df, primary_key)
    report = data_quality_report(df)

    return report
