# src/storage.py
# -----------------------------------------------------------------------
# Handles folder creation and saving JSON responses to disk.
# Each API family gets its own subfolder under /data/.
# -----------------------------------------------------------------------

import os
import json
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

# Root data directory (relative to project root)
DATA_ROOT = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def ensure_folder(folder_name: str) -> str:
    """
    Creates the subfolder under /data/ if it does not exist.
    Returns the full path to the folder.
    """
    folder_path = os.path.join(DATA_ROOT, folder_name)
    os.makedirs(folder_path, exist_ok=True)
    return folder_path


def save_response(api_id: str, folder_name: str, data: dict) -> str:
    """
    Saves the API response as a timestamped JSON file inside the folder.

    File naming convention:
        <API_ID>_<YYYYMMDD_HHMMSS>.json
    Example:
        ICEGATE_01_20240515_142300.json

    Returns the path of the saved file.
    """
    folder_path = ensure_folder(folder_name)
    timestamp   = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename    = f"{api_id}_{timestamp}.json"
    file_path   = os.path.join(folder_path, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    logger.info("[%s] Response saved -> %s", api_id, file_path)
    return file_path


def save_summary(summary: list[dict]) -> str:
    """
    Saves the final run summary (list of all API results) as a JSON
    file in the /data/ root.
    """
    os.makedirs(DATA_ROOT, exist_ok=True)
    timestamp    = datetime.now().strftime("%Y%m%d_%H%M%S")
    summary_path = os.path.join(DATA_ROOT, f"run_summary_{timestamp}.json")

    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4, ensure_ascii=False)

    logger.info("Run summary saved -> %s", summary_path)
    return summary_path
