import os
from pathlib import Path
from dotenv import load_dotenv

# root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# loading .env file
load_dotenv(BASE_DIR / '.env')

# get .env variables
def get_env(key, default = None):
    return os.getenv(key, default)

# directories
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
ARCHIVE_DIR = DATA_DIR / "archive"
LOG_DIR = BASE_DIR / "logs"

# create dirs if it doesn't exists
for x in [DATA_DIR, RAW_DIR, PROCESSED_DIR, ARCHIVE_DIR, LOG_DIR]:
    x.mkdir(parents=True, exist_ok=True)

# data src configuration
SOURCE_TYPE = get_env('SOURCE_TYPE','api').lower()
API_URL = get_env('API_URL', 'https://jsonplaceholder.typicode.com/users')
CSV_FILE = BASE_DIR / get_env('CSV_FILE', 'data/raw/users.csv')

# output configuration
OUTPUT_FORMAT = get_env('OUTPUT_FORMAT','parquet').lower()
LOAD_MODE = get_env('LOAD_MODE','incremental').lower()

PRIMARY_KEY = get_env('PRIMARY_KEY','id')
REQUIRED_COLUMNS = [col.strip() for col in get_env('REQUIRED_COLUMNS','id,name,username,email').split(",")]

# retry config 3 times
MAX_RETRIES = int(get_env('MAX_RETRIES',3))

# Logging configuration
LOG_LEVEL = get_env("LOG_LEVEL", "INFO").upper()


# Validate configuration
if SOURCE_TYPE not in ["api", "csv"]:
    raise ValueError("⚠️ SOURCE_TYPE must be api or csv")

if OUTPUT_FORMAT not in ["csv", "parquet"]:
    raise ValueError("⚠️ OUTPUT_FORMAT must be csv or parquet")

if LOAD_MODE not in ["full", "incremental"]:
    raise ValueError("⚠️ LOAD_MODE must be full or incremental")

if MAX_RETRIES < 1:
    raise ValueError("⚠️ MAX_RETRIES must be at least 1")
