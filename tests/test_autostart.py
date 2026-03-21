import unittest
from pathlib import Path

from admitad_tray.autostart import _default_command


class AutostartTests(unittest.TestCase):
    def test_default_command_targets_pythonw_and_run_tray(self) -> None:
        command = _default_command()

        self.assertIn('pythonw.exe', command.lower())
        self.assertIn('run_tray.pyw', command)
        self.assertIn(str(Path.cwd() / 'run_tray.pyw'), command)


if __name__ == '__main__':
    unittest.main()
