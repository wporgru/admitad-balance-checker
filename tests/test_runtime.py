import unittest

from admitad_tray.models import BalanceSnapshot
from admitad_tray.runtime import BalanceRuntime


class RuntimeTests(unittest.TestCase):
    def test_update_returns_true_only_when_threshold_crossed_from_below(self) -> None:
        runtime = BalanceRuntime(threshold=1000)

        low = BalanceSnapshot(currency="RUB", today=0, processing=0, stalled=0, balance=859.64)
        high = BalanceSnapshot(currency="RUB", today=0, processing=0, stalled=0, balance=1200)

        self.assertFalse(runtime.update(low))
        self.assertTrue(runtime.update(high))
        self.assertFalse(runtime.update(high))


if __name__ == "__main__":
    unittest.main()
