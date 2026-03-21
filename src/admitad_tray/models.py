from dataclasses import dataclass


@dataclass(frozen=True)
class BalanceSnapshot:
    currency: str
    today: float
    processing: float
    stalled: float
    balance: float
