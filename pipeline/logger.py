import logging 
from pipeline.config import LOG_DIR, LOG_LEVEL

def setup_logger():
    logger = logging.getLogger('ETL')
    logger.setLevel(LOG_LEVEL)

    # preventing duplictae handlers
    if logger.handlers:
        return logger

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

    # file handler
    file_handler = logging.FileHandler(LOG_DIR / 'pipeline.log', encoding = 'utf-8')
    file_handler.setFormatter(formatter)

    # console handler -> logs  file and terminal as well
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

logger = setup_logger()

