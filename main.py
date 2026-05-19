# main.py
# -----------------------------------------------------------------------
# Entry point for the ULIP data collection pipeline.
#
# Usage:
#   python main.py
#   python main.py --apis ICEGATE_01 VAHAN_01     (run specific APIs only)
#   python main.py --folder ICEGATE                (run one folder/group)
#
# All responses are saved under /data/<FOLDER>/<API_ID>_<timestamp>.json
# A run summary is saved under /data/run_summary_<timestamp>.json
# Logs are saved under /logs/ulip_run_<timestamp>.log
# -----------------------------------------------------------------------

import sys
import logging
import argparse

from src.logger_setup import setup_logger
from src.auth         import ULIPAuth
from src.fetcher      import ULIPFetcher
from src.storage      import save_response, save_summary
from config.api_registry import API_REGISTRY

setup_logger()
logger = logging.getLogger(__name__)


# -----------------------------------------------------------------------
def parse_args():
    parser = argparse.ArgumentParser(
        description="ULIP API data collection script"
    )
    parser.add_argument(
        "--apis",
        nargs="+",
        help="Run only the specified API IDs. Example: --apis ICEGATE_01 VAHAN_01",
    )
    parser.add_argument(
        "--folder",
        type=str,
        help="Run only APIs belonging to a folder group. Example: --folder ICEGATE",
    )
    return parser.parse_args()


# -----------------------------------------------------------------------
def select_apis(args) -> list[dict]:
    """
    Filters API_REGISTRY based on CLI arguments.
    If no filter is given, all APIs are run.
    """
    if args.apis:
        ids = set(args.apis)
        selected = [entry for entry in API_REGISTRY if entry["api_id"] in ids]
        missing  = ids - {e["api_id"] for e in selected}
        if missing:
            logger.warning("These API IDs were not found in the registry: %s", missing)
        return selected

    if args.folder:
        selected = [
            entry for entry in API_REGISTRY
            if entry["folder"].upper() == args.folder.upper()
        ]
        if not selected:
            logger.error("No APIs found for folder: %s", args.folder)
            sys.exit(1)
        return selected

    return API_REGISTRY


# -----------------------------------------------------------------------
def run():
    args     = parse_args()
    apis     = select_apis(args)
    total    = len(apis)
    summary  = []

    logger.info("=" * 60)
    logger.info("ULIP Data Collection Started")
    logger.info("Total APIs to query: %d", total)
    logger.info("=" * 60)

    auth    = ULIPAuth(token_ttl_seconds=1800)
    fetcher = ULIPFetcher(auth)

    for index, entry in enumerate(apis, start=1):
        api_id  = entry["api_id"]
        folder  = entry["folder"]
        payload = entry["payload"]

        logger.info("[%d/%d] Fetching %s ...", index, total, api_id)

        result_entry = {
            "api_id":    api_id,
            "folder":    folder,
            "status":    None,
            "file_path": None,
            "error":     None,
        }

        try:
            data      = fetcher.fetch(api_id, payload)
            file_path = save_response(api_id, folder, data)
            result_entry["status"]    = "SUCCESS"
            result_entry["file_path"] = file_path

        except RuntimeError as exc:
            logger.error("[%s] ERROR: %s", api_id, exc)
            result_entry["status"] = "FAILED"
            result_entry["error"]  = str(exc)

    summary.append(result_entry)

    # ---- Final summary report ------------------------------------------
    summary_path = save_summary(summary)

    success_count = sum(1 for r in summary if r["status"] == "SUCCESS")
    fail_count    = sum(1 for r in summary if r["status"] == "FAILED")

    logger.info("=" * 60)
    logger.info("Run Complete.")
    logger.info("  Successful : %d", success_count)
    logger.info("  Failed     : %d", fail_count)
    logger.info("  Summary    : %s", summary_path)
    logger.info("=" * 60)

    if fail_count > 0:
        logger.warning("Failed APIs:")
        for r in summary:
            if r["status"] == "FAILED":
                logger.warning("  - %s : %s", r["api_id"], r["error"])


# -----------------------------------------------------------------------
if __name__ == "__main__":
    run()
