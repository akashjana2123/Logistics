# src/auth.py
# -----------------------------------------------------------------------
# Handles authentication against ULIP staging server.
# Fetches JWT token on first call and refreshes it when expired.
# -----------------------------------------------------------------------

import os
import time
import logging
import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

BASE_URL  = os.getenv("ULIP_BASE_URL")
USERNAME  = os.getenv("ULIP_USERNAME")
PASSWORD  = os.getenv("ULIP_PASSWORD")


class ULIPAuth:
    """
    Manages login and token lifecycle for ULIP APIs.
    Token is cached in memory. Call get_token() before every request;
    it will re-login automatically if the token has expired.
    """

    def __init__(self, token_ttl_seconds: int = 1800):
        """
        token_ttl_seconds : how long (in seconds) before treating token as expired.
                            ULIP staging tokens are typically valid for 30 minutes.
        """
        self._token: str | None = None
        self._fetched_at: float = 0.0
        self._ttl: int = token_ttl_seconds

    # ------------------------------------------------------------------
    def _is_expired(self) -> bool:
        return (time.time() - self._fetched_at) >= self._ttl

    # ------------------------------------------------------------------
    def _login(self) -> str:
        """
        Calls the ULIP login endpoint and returns the raw token string.
        Raises RuntimeError if login fails.
        """
        login_url = f"{BASE_URL}/user/login"
        payload   = {"username": USERNAME, "password": PASSWORD}

        logger.info("Logging in to ULIP as '%s' ...", USERNAME)

        try:
            response = requests.post(
                login_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=30,
            )
            response.raise_for_status()
        except requests.RequestException as exc:
            raise RuntimeError(f"Login request failed: {exc}") from exc

        body = response.json()

        # ULIP may nest the token under different keys depending on version.
        # The list below covers the observed variants.
        token = (
            body.get("data", {}).get("token")
            or body.get("data", {}).get("authToken")
            or body.get("authToken")
            or body.get("token")
        )

        if not token:
            raise RuntimeError(
                f"Token not found in login response. Full response: {body}"
            )

        logger.info("Login successful. Token acquired.")
        return token

    # ------------------------------------------------------------------
    def get_token(self) -> str:
        """
        Returns a valid token.
        Automatically re-logs in if the cached token is missing or expired.
        """
        if self._token is None or self._is_expired():
            self._token      = self._login()
            self._fetched_at = time.time()
        return self._token

    # ------------------------------------------------------------------
    def invalidate(self) -> None:
        """Force a fresh login on the next get_token() call."""
        self._token      = None
        self._fetched_at = 0.0
