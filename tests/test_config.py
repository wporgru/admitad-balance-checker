import os
import unittest

from admitad_tray.config import AppConfig, load_config


class ConfigTests(unittest.TestCase):
    def test_load_config_reads_required_values_and_defaults(self) -> None:
        env = {
            "ADMITAD_CLIENT_ID": "cid",
            "ADMITAD_CLIENT_SECRET": "secret",
        }

        config = load_config(env)

        self.assertIsInstance(config, AppConfig)
        self.assertEqual(config.client_id, "cid")
        self.assertEqual(config.client_secret, "secret")
        self.assertEqual(config.scope, "private_data_balance")
        self.assertEqual(config.currency, "RUB")
        self.assertEqual(config.threshold, 1000.0)
        self.assertEqual(config.poll_interval_seconds, 3600)

    def test_load_config_raises_on_missing_secret(self) -> None:
        with self.assertRaises(ValueError):
            load_config({"ADMITAD_CLIENT_ID": "cid"})


if __name__ == "__main__":
    unittest.main()
