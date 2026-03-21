# Admitad Tray

Lightweight Windows tray utility for Admitad. It shows the `Ready to withdraw` balance directly in the notification area, refreshes data every hour, changes state when the threshold is reached, and opens Admitad on click.

Russian version: [README.md](README.md)

## Screenshots

### Tray icon

![Tray icon](assets/screenshots/tray-icon.png)

### Balances tooltip

![Balances tooltip](assets/screenshots/tray-tooltip.png)

### Context menu

![Context menu](assets/screenshots/tray-menu.png)

## Features

- Shows the `Ready to withdraw` balance directly on the tray icon
- Refreshes balances every hour
- Performs an immediate API request on startup
- Changes icon state and sends a notification when the threshold is reached
- Tooltip with key balances:
  - `Today`
  - `Processing`
  - `Pending`
  - `Ready to withdraw`
- Opens Admitad on click
- Configures autostart through the Windows registry (`HKCU\Software\Microsoft\Windows\CurrentVersion\Run`)

## Support the author

If you would like to support the author, please register in Admitad using this referral link:

[https://www.admitad.com/affiliate-publishers/?ref=87b774593f](https://www.admitad.com/affiliate-publishers/?ref=87b774593f)

## Stack

- Python 3.11+
- `requests`
- `pystray`
- `Pillow`
- `python-dotenv`
- `winotify`

## Requirements

- Windows
- Python 3.11 or newer
- Access to the Admitad Publisher API
- `client_id` and `client_secret` from your Admitad account

## Quick start

### 1. Clone

```bash
git clone https://github.com/wporgru/admitad-balance-checker
cd Admitad
```

### 2. Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure `.env`

Copy `.env.example` to `.env` and fill in your secrets:

```bash
copy .env.example .env
```

Required variables:

| Variable | Description |
| --- | --- |
| `ADMITAD_CLIENT_ID` | Client ID from Admitad |
| `ADMITAD_CLIENT_SECRET` | Client Secret from Admitad |
| `ADMITAD_SCOPE` | Usually `private_data_balance` |
| `ADMITAD_CURRENCY` | Currency to display, default is `RUB` |
| `ADMITAD_THRESHOLD` | Alert threshold, default is `1000` |
| `ADMITAD_POLL_INTERVAL_SECONDS` | Refresh interval, default is `3600` |
| `ADMITAD_OPEN_URL` | URL opened on click |

## Run

### Tray mode

```bash
pythonw.exe run_tray.pyw
```

### Debug mode

```bash
set PYTHONPATH=src
python -m admitad_tray.main
```

## Application behavior

- The tray shows the `Ready to withdraw` value
- Below the threshold the icon stays in the normal state
- At `>= ADMITAD_THRESHOLD` it switches to the alert state and sends a notification
- Hovering shows a tooltip with four balance values
- Clicking opens `ADMITAD_OPEN_URL`
- On startup the app writes an autostart entry for the current Windows user

## Tests

```bash
set PYTHONPATH=src
python -m unittest discover -s tests -v
```

## Project structure

```text
.
├── assets/
│   └── screenshots/
├── src/
│   └── admitad_tray/
│       ├── admitad_client.py
│       ├── autostart.py
│       ├── config.py
│       ├── formatting.py
│       ├── main.py
│       ├── models.py
│       ├── notifier.py
│       ├── runtime.py
│       └── tray_app.py
├── tests/
├── .env.example
├── pyproject.toml
├── requirements.txt
└── run_tray.pyw
```

## Packaging as `.exe`

Basic PyInstaller command:

```bash
pyinstaller --noconsole --onefile --name AdmitadTray run_tray.pyw
```

## Security

- `.env` must never be committed
- do not publish `client_id` and `client_secret`
- for a public repository use only `.env.example` with empty values

## Troubleshooting

### Tray icon is not visible

- Check hidden Windows tray icons
- Run the debug mode from a console
- Make sure dependencies from `requirements.txt` are installed

### API does not work

- Check `ADMITAD_CLIENT_ID` and `ADMITAD_CLIENT_SECRET`
- Check the `private_data_balance` scope
- Make sure the selected currency exists in the API response

## License

This project is distributed under the `MIT` license.

That means the code can be freely used, studied, modified, and distributed, including commercial use, as long as the license text is preserved.

See [LICENSE](LICENSE) for details.
