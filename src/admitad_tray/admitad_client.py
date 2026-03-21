from __future__ import annotations

from base64 import b64encode
from typing import Any, Iterable

import requests

from .models import BalanceSnapshot

TOKEN_URL = "https://api.admitad.com/token/"
BALANCE_URL = "https://api.admitad.com/me/balance/extended/"


class AdmitadClient:
    def __init__(self, client_id: str, client_secret: str, scope: str) -> None:
        self.client_id = client_id
        self.client_secret = client_secret
        self.scope = scope
        self._access_token: str | None = None

    def _basic_auth_header(self) -> str:
        raw = f"{self.client_id}:{self.client_secret}".encode("utf-8")
        return b64encode(raw).decode("ascii")

    def fetch_access_token(self) -> str:
        response = requests.post(
            TOKEN_URL,
            headers={"Authorization": f"Basic {self._basic_auth_header()}"},
            data={
                "grant_type": "client_credentials",
                "client_id": self.client_id,
                "scope": self.scope,
            },
            timeout=30,
        )
        response.raise_for_status()
        token = response.json()["access_token"]
        self._access_token = token
        return token

    def get_balance_snapshot(self, currency: str) -> BalanceSnapshot:
        if not self._access_token:
            self.fetch_access_token()
        response = requests.get(
            BALANCE_URL,
            headers={"Authorization": f"Bearer {self._access_token}"},
            timeout=30,
        )
        response.raise_for_status()
        return select_balance_snapshot(response.json(), currency)


def select_balance_snapshot(payload: Iterable[dict[str, Any]], currency: str) -> BalanceSnapshot:
    for item in payload:
        if item.get("currency") == currency:
            return BalanceSnapshot(
                currency=currency,
                today=float(item.get("today", 0.0)),
                processing=float(item.get("processing", 0.0)),
                stalled=float(item.get("stalled", 0.0)),
                balance=float(item.get("balance", 0.0)),
            )
    raise LookupError(f"Currency {currency} not found in Admitad balance payload")
