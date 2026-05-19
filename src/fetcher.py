# src/fetcher.py
# -----------------------------------------------------------------------
# Makes POST requests to ULIP API endpoints.
# Includes retry logic and handles token expiry mid-run.
# -----------------------------------------------------------------------

import os
import time
import logging
import requests
from dotenv import load_dotenv
from src.auth import ULIPAuth

load_dotenv()

logger      = logging.getLogger(__name__)
BASE_URL    = os.getenv("ULIP_BASE_URL")
MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3))
DELAY       = float(os.getenv("REQUEST_DELAY_SECONDS", 1))


class ULIPFetcher:
    """
    Wraps a single API call to any ULIP endpoint.
    Re-authenticates automatically if a 401 is returned.
    """

    def __init__(self, auth: ULIPAuth):
        self._auth = auth

    # ------------------------------------------------------------------
    def fetch(self, api_id: str, payload: dict) -> dict:
        """
        Calls /ulip/v1.0.0/<api_id> with the given payload.

        Returns the parsed JSON response dict.
        Raises RuntimeError after MAX_RETRIES failed attempts.
        """
        url = f"{BASE_URL}/{api_id}"

        for attempt in range(1, MAX_RETRIES + 1):
            token   = self._auth.get_token()
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}",
            }

            logger.info("[%s] Attempt %d/%d ...", api_id, attempt, MAX_RETRIES)

            try:
                response = requests.post(
                    url,
                    json=payload,
                    headers=headers,
                    timeout=60,
                )
            except requests.RequestException as exc:
                logger.warning("[%s] Network error on attempt %d: %s", api_id, attempt, exc)
                time.sleep(DELAY * attempt)
                continue

            # Token expired mid-run → force re-login and retry immediately
            if response.status_code == 401:
                logger.warning("[%s] 401 Unauthorized. Re-logging in ...", api_id)
                self._auth.invalidate()
                continue

            # Any non-200 that is not 401 → log and retry
            if response.status_code != 200:
                logger.warning(
                    "[%s] HTTP %d on attempt %d. Body: %s",
                    api_id, response.status_code, attempt, response.text[:300],
                )
                time.sleep(DELAY * attempt)
                continue

            # Success
            time.sleep(DELAY)
            return response.json()

        # All retries exhausted
        raise RuntimeError(
            f"[{api_id}] Failed after {MAX_RETRIES} attempts. Skipping."
        )
