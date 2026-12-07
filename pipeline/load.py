
import os
import uuid
import pandas as pd
from pathlib import Path
from pipeline.logger import logger


def read_existing_data(path):
    if not path.exists():
        return None

    if path.suffix == ".csv":
        return pd.read_csv(path)

    elif path.suffix == ".parquet":
        return pd.read_parquet(path)
    raise ValueError(f"Unsupported output format: {path.suffix}")


def atomic_write(df, path):
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)

    temp_path = path.with_name(f".{path.stem}.{uuid.uuid4().hex}.tmp{path.suffix}")

    try:
        if path.suffix == ".csv":
            df.to_csv(temp_path, index=False)

        elif path.suffix == ".parquet":
            df.to_parquet(temp_path,index=False)

        else:
            raise ValueError("Only CSV and Parquet are supported")
        os.replace(temp_path, path)

    finally:
        if temp_path.exists():
            temp_path.unlink()


def load_data(df,output_path,mode="full",primary_key="id"):

    path = Path(output_path)
    if df.empty:
        raise ValueError("Cannot load an empty dataset")

    if primary_key not in df.columns:
        raise ValueError(f"Primary key not found: {primary_key}")

    if df[primary_key].isnull().any():
        raise ValueError("Primary key contains null values")

    if df[primary_key].duplicated().any():
        raise ValueError("Input contains duplicate primary keys")

    if mode == "full":
        result = df.copy()
    elif mode == "incremental":
        existing = read_existing_data(path)

        if existing is not None:

            if set(existing.columns) != set(df.columns):
                raise ValueError("Existing and incoming schemas do not match")

            combined = pd.concat([existing, df],ignore_index=True)
            result = combined.drop_duplicates(subset=[primary_key],keep="last")

        else:
            result = df.copy()

    else:
        raise ValueError(f"Unsupported load mode: {mode}")

    atomic_write(result,path)

    logger.info(
        f"Loaded {len(df)} incoming records. "
        f"Destination contains {len(result)} records. "
        f"Mode: {mode}"
    )

    return result
