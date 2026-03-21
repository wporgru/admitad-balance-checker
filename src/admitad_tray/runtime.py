from dataclasses import dataclass

from .models import BalanceSnapshot


@dataclass
class BalanceRuntime:
    threshold: float
    last_snapshot: BalanceSnapshot | None = None

    def update(self, snapshot: BalanceSnapshot) -> bool:
        previous_balance = self.last_snapshot.balance if self.last_snapshot else None
        self.last_snapshot = snapshot
        if previous_balance is None:
            return False
        return previous_balance < self.threshold <= snapshot.balance

    @property
    def is_alert_state(self) -> bool:
        return bool(self.last_snapshot and self.last_snapshot.balance >= self.threshold)
