# CSV and API extraction

import pandas as pd
from pathlib import Path
from pipeline.logger import logger
from pipeline.retry import retry_request
from pipeline.config import MAX_RETRIES

# extract CSV
def extract_csv(file_path):
    path = Path(file_path)
    logger.info(f'⌛️ extracting CSV from: {file_path}')

    if not path.exists():
        raise FileNotFoundError(f"⚠️ CSV file not found: {file_path}")

    df = pd.read_csv(path)
    if df.empty:
        raise ValueError('⚠️ CSV file is Empty')
    
    logger.info(f'✅ Successfully Extracted CSV file. {len(df)} rows')
    return df

def extract_api(url):
    logger.info('🚀 Extracting API data')
    response = retry_request(url, max_retries=MAX_RETRIES)
    records = response.json()

    if not isinstance(records, list):
        raise ValueError('Expected API response to contain a list of records')

    if not records:
        raise ValueError('API returned no records')
    
    df = pd.json_normalize(records)
    if df.empty:
        raise ValueError("No data extracted from API")

    logger.info(f"Successfully extracted {len(df)} API records")
    return df

def extract(source_type, source):
    if source_type == "csv":
        return extract_csv(source)

    elif source_type == "api":
        return extract_api(source)

    else:
        raise ValueError(f"Unsupported source type: {source_type}")

