
import pandas as pd
from pipeline.logger import logger
from pipeline.validate import to_hashable_df


def standardize_columns(df):
    df = df.copy()
    
    df.columns = (df.columns.str.strip().str.lower()
        .str.replace(r"[^a-zA-Z0-9]+", "_", regex=True)
        .str.strip("_"))
    return df


def remove_duplicates(df, subset=None):
    before = len(df)

    target = df[subset] if subset is not None else df
    duplicated_mask = to_hashable_df(target).duplicated(keep="last")
    df = df.loc[~duplicated_mask].copy()
    removed = before - len(df)
    logger.info(f"🟡 Removed {removed} duplicate records")
    return df


def handle_missing_values(df, required_columns=None):
    df = df.copy()
    required_columns = required_columns or []

    # Remove records missing mandatory fields
    if required_columns:
        df = df.dropna(subset=required_columns)

    # Fill remaining numeric missing values
    numeric_columns = df.select_dtypes(include="number").columns

    for column in numeric_columns:
        if df[column].isnull().any():
            df[column] = df[column].fillna(
                df[column].median()
            )

    # Fill remaining categorical missing values
    categorical_columns = df.select_dtypes(include=["object", "string"]).columns

    for column in categorical_columns:
        if df[column].isnull().any():
            df[column] = df[column].fillna("Unknown")

    return df


def convert_date_columns(df, date_columns):
    df = df.copy()
    for column in date_columns:
        if column in df.columns:
            df[column] = pd.to_datetime(df[column],errors="coerce",utc=True)
    return df


def filter_date_range(df, date_column, start_date, end_date):

    if date_column not in df.columns:
        raise ValueError(
            f"Date column not found: {date_column}"
        )

    df = df.copy()
    dates = pd.to_datetime(df[date_column],errors="coerce",utc=True)

    start = pd.to_datetime(start_date, utc=True)
    end = pd.to_datetime(end_date, utc=True)

    if start >= end:
        raise ValueError("start_date must be earlier than end_date")

    mask = (dates >= start) & (dates < end)
    return df.loc[mask].copy()


def transform_data(df,primary_key="id",required_columns=None,date_columns=None):

    logger.info("Starting transformation")
    df = df.copy()
    df = standardize_columns(df)
    df = remove_duplicates(df)
    df = handle_missing_values(df,required_columns)

    df = convert_date_columns(df,date_columns or [])
    
    if primary_key in df.columns:
        df = remove_duplicates(
            df,subset=[primary_key])


    df = df.reset_index(drop=True)
    if df.empty:
        raise ValueError("No valid records remaining after transformation")

    logger.info(f"Transformation completed: {len(df)} records")
    return df
