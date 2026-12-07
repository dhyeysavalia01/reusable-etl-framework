# handles temporary failures
import time
import requests
from pipeline.logger import logger

def retry_request(url,max_retries=3,timeout=15):
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"🚀 API request attempt {attempt}/{max_retries}")
            response = requests.get(url,timeout=timeout)
            response.raise_for_status()
            return response

        except requests.RequestException:
            logger.exception(f"🔴 API request failed on attempt {attempt}")

            if attempt == max_retries:
                logger.error("⚠️ Maximum retries exceeded")
                raise

            wait_time = 2 ** attempt

            logger.info(f"🔄 Retrying after {wait_time} seconds")
            time.sleep(wait_time)
    raise RuntimeError("🔴 API request failed")