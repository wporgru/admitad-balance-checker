from __future__ import annotations

import sys
import winreg
from pathlib import Path

RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
APP_NAME = "AdmitadTray"


def _pythonw_path() -> str:
    executable = Path(sys.executable)
    if executable.name.lower() == 'python.exe':
        candidate = executable.with_name('pythonw.exe')
        if candidate.exists():
            return str(candidate)
    return str(executable)


def _default_command() -> str:
    project_root = Path(__file__).resolve().parents[2]
    runner = project_root / 'run_tray.pyw'
    return f'"{_pythonw_path()}" "{runner}"'


def ensure_autostart(command: str | None = None) -> None:
    executable = command or _default_command()
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as key:
        winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, executable)
