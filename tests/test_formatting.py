import unittest

from admitad_tray.formatting import format_tray_balance, format_tooltip
from admitad_tray.models import BalanceSnapshot


class FormattingTests(unittest.TestCase):
    def test_format_tray_balance_compacts_values(self) -> None:
        self.assertEqual(format_tray_balance(859.64), "860")
        self.assertEqual(format_tray_balance(1000), "1k")
        self.assertEqual(format_tray_balance(1250), "1,2k")
        self.assertEqual(format_tray_balance(22500), "22,5k")
        self.assertEqual(format_tray_balance(148100), "148k")

    def test_format_tooltip_renders_all_balances(self) -> None:
        snapshot = BalanceSnapshot(
            currency="RUB",
            today=12.34,
            processing=56.78,
            stalled=90.12,
            balance=859.64,
        )

        tooltip = format_tooltip(snapshot)

        self.assertIn("Сегодня: 12.34", tooltip)
        self.assertIn("В обработке: 56.78", tooltip)
        self.assertIn("Ожидают: 90.12", tooltip)
        self.assertIn("К снятию: 859.64", tooltip)
        self.assertNotIn("RUB", tooltip)


if __name__ == "__main__":
    unittest.main()
