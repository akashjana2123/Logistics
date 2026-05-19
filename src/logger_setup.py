# src/logger_setup.py
# -----------------------------------------------------------------------
# Configures root logger to write to both console and a log file.
# -----------------------------------------------------------------------

import os
import logging
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

LOG_DIR   = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()


def setup_logger() -> None:
    """
    Call once at startup (in main.py).
    After this, any module-level logger = logging.getLogger(__name__)
    will automatically write to both console and the log file.
    """
    os.makedirs(LOG_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file  = os.path.join(LOG_DIR, f"ulip_run_{timestamp}.log")

    log_format = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"

    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL, logging.INFO),
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.StreamHandler(),                        # console
            logging.FileHandler(log_file, encoding="utf-8"),  # file
        ],
    )

    logging.info("Logger initialised. Writing to: %s", log_file)
