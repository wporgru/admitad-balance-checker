from dataclasses import dataclass
from os import environ
from typing import Mapping


@dataclass(frozen=True)
class AppConfig:
    client_id: str
    client_secret: str
    scope: str = "private_data_balance"
    currency: str = "RUB"
    threshold: float = 1000.0
    poll_interval_seconds: int = 3600
    open_url: str = "https://www.admitad.com/affiliate-publishers/?ref=87b774593f"


def load_config(env: Mapping[str, str] | None = None) -> AppConfig:
    source = env or environ
    client_id = source.get("ADMITAD_CLIENT_ID", "").strip()
    client_secret = source.get("ADMITAD_CLIENT_SECRET", "").strip()
    if not client_id or not client_secret:
        raise ValueError("ADMITAD_CLIENT_ID and ADMITAD_CLIENT_SECRET are required")

    return AppConfig(
        client_id=client_id,
        client_secret=client_secret,
        scope=source.get("ADMITAD_SCOPE", "private_data_balance"),
        currency=source.get("ADMITAD_CURRENCY", "RUB"),
        threshold=float(source.get("ADMITAD_THRESHOLD", "1000")),
        poll_interval_seconds=int(source.get("ADMITAD_POLL_INTERVAL_SECONDS", "3600")),
        open_url=source.get(
            "ADMITAD_OPEN_URL",
            "https://www.admitad.com/affiliate-publishers/?ref=87b774593f",
        ),
    )
