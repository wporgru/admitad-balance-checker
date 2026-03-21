from __future__ import annotations

import threading
import time
from typing import Callable

try:
    from dotenv import load_dotenv
except Exception:  # pragma: no cover
    def load_dotenv() -> bool:
        return False

from .admitad_client import AdmitadClient
from .autostart import ensure_autostart
from .config import load_config
from .models import BalanceSnapshot
from .notifier import WindowsNotifier
from .runtime import BalanceRuntime
from .tray_app import TrayApp


class Application:
    def __init__(self) -> None:
        load_dotenv()
        self.config = load_config()
        self.client = AdmitadClient(self.config.client_id, self.config.client_secret, self.config.scope)
        self.runtime = BalanceRuntime(threshold=self.config.threshold)
        self.notifier = WindowsNotifier()
        self.stop_event = threading.Event()
        self.tray = TrayApp(self.config.open_url, self.refresh_now, self.stop)

    def fetch_snapshot(self) -> BalanceSnapshot:
        return self.client.get_balance_snapshot(self.config.currency)

    def refresh_now(self) -> None:
        snapshot = self.fetch_snapshot()
        crossed = self.runtime.update(snapshot)
        state = self.tray.create_visual_state(snapshot, self.runtime.is_alert_state)
        self.tray.update(state)
        if crossed:
            self.notifier.notify("Admitad", f"Готовы к снятию: {snapshot.balance:.2f} {snapshot.currency}")

    def _poll_loop(self) -> None:
        while not self.stop_event.wait(self.config.poll_interval_seconds):
            try:
                self.refresh_now()
            except Exception:
                continue

    def run(self) -> None:
        ensure_autostart()
        initial_snapshot = self.fetch_snapshot()
        self.runtime.update(initial_snapshot)
        initial_state = self.tray.create_visual_state(initial_snapshot, self.runtime.is_alert_state)
        worker = threading.Thread(target=self._poll_loop, name="admitad-poll", daemon=True)
        worker.start()
        self.tray.run(initial_state)

    def stop(self) -> None:
        self.stop_event.set()
        self.tray.stop()


def main() -> None:
    Application().run()


if __name__ == "__main__":
    main()
