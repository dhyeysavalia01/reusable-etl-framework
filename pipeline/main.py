
import argparse
from datetime import datetime, timezone

from pipeline.config import (
    SOURCE_TYPE,
    API_URL,
    CSV_FILE,
    OUTPUT_FORMAT,
    LOAD_MODE,
    PRIMARY_KEY,
    REQUIRED_COLUMNS,
    PROCESSED_DIR
)

from pipeline.logger import logger
from pipeline.extract import extract
from pipeline.validate import validate_data
from pipeline.transform import (transform_data,filter_date_range)
from pipeline.load import load_data


def run_pipeline(
source_type=None,source=None,
load_mode=None,start_date=None,
end_date=None,date_column=None):

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    logger.info("=" * 60)
    logger.info(f"Pipeline started | Run ID: {run_id}")

    try:
        source_type = source_type or SOURCE_TYPE
        load_mode = load_mode or LOAD_MODE

        if source is None:
            source = (API_URL if source_type == "api" else CSV_FILE)

        extension = (".parquet" if OUTPUT_FORMAT == "parquet" else ".csv")

        output_path = (PROCESSED_DIR / f"users{extension}")
        logger.info("STEP 1: Extraction")
        raw_data = extract(source_type,source)

        logger.info(f"Extracted records: {len(raw_data)}")
        logger.info("STEP 2: Initial validation")
        validate_data(raw_data,REQUIRED_COLUMNS,PRIMARY_KEY)

        logger.info("STEP 3: Transformation")
        transformed_data = transform_data(raw_data,primary_key=PRIMARY_KEY,required_columns=REQUIRED_COLUMNS)

        if start_date or end_date:
            if not start_date or not end_date or not date_column:
                raise ValueError(
                    "Backfill requires start_date, "
                    "end_date and date_column")

            transformed_data = filter_date_range(
                transformed_data,date_column,start_date,end_date)


        logger.info("STEP 4: Final validation")
        validate_data(
            transformed_data,REQUIRED_COLUMNS,PRIMARY_KEY)

        logger.info("STEP 5: Loading")

        final_data = load_data(
            transformed_data,output_path,mode=load_mode,primary_key=PRIMARY_KEY)

        logger.info(f"Pipeline completed successfully | "f"Run ID: {run_id}")

        return {
            "run_id": run_id,
            "status": "SUCCESS",
            "source_records": len(raw_data),
            "loaded_records": len(transformed_data),
            "destination_records": len(final_data),
            "output_path": str(output_path)
        }

    except Exception:
        logger.exception(f"Pipeline failed | Run ID: {run_id}")
        raise

    finally:
        logger.info("=" * 60)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Reusable ETL Framework")
    parser.add_argument("--source-type",choices=["csv", "api"],default=None)
    parser.add_argument("--source",default=None)
    parser.add_argument("--load-mode",choices=["full", "incremental"],default=None)
    parser.add_argument("--start-date",default=None)
    parser.add_argument("--end-date",default=None)
    parser.add_argument("--date-column",default=None)

    args = parser.parse_args()

    result = run_pipeline(
        source_type=args.source_type,
        source=args.source,
        load_mode=args.load_mode,
        start_date=args.start_date,
        end_date=args.end_date,
        date_column=args.date_column
    )

    print("\nPIPELINE RESULT")
    print(result)
