import unittest

from admitad_tray.admitad_client import select_balance_snapshot


class AdmitadClientTests(unittest.TestCase):
    def test_select_balance_snapshot_extracts_requested_currency(self) -> None:
        payload = [
            {"currency": "USD", "today": "0.00", "processing": "0.00", "stalled": "0.00", "balance": "0.00"},
            {"currency": "RUB", "today": "12.34", "processing": "56.78", "stalled": "90.12", "balance": "859.64"},
        ]

        snapshot = select_balance_snapshot(payload, "RUB")

        self.assertEqual(snapshot.currency, "RUB")
        self.assertEqual(snapshot.today, 12.34)
        self.assertEqual(snapshot.processing, 56.78)
        self.assertEqual(snapshot.stalled, 90.12)
        self.assertEqual(snapshot.balance, 859.64)

    def test_select_balance_snapshot_raises_for_missing_currency(self) -> None:
        with self.assertRaises(LookupError):
            select_balance_snapshot([], "RUB")


if __name__ == "__main__":
    unittest.main()
