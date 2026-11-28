# Admitad Tray

Легкое Windows-приложение в трее для Admitad. Показывает баланс `К снятию` прямо в области уведомлений, обновляет данные каждый час, меняет состояние при достижении порога и открывает кабинет Admitad по клику.

English version: [README.en.md](README.en.md)

## Скриншоты

### Иконка в трее

![Иконка в трее](assets/screenshots/tray-icon.png)

### Tooltip с балансами

![Tooltip с балансами](assets/screenshots/tray-tooltip.png)

### Контекстное меню

![Контекстное меню](assets/screenshots/tray-menu.png)

## Возможности

- Показ баланса `К снятию` прямо на иконке в трее
- Автообновление балансов каждый час
- Мгновенный запрос при старте приложения
- Цветовое состояние и уведомление при достижении порога
- Tooltip с ключевыми балансами:
  - `Сегодня`
  - `В обработке`
  - `Ожидают`
  - `К снятию`
- Открытие страницы Admitad по клику
- Автозапуск через реестр Windows (`HKCU\Software\Microsoft\Windows\CurrentVersion\Run`)

## Поддержка автора

Если вы хотите отблагодарить автора, зарегистрируйтесь, пожалуйста, в Admitad по его реферальной ссылке:

[https://www.admitad.com/affiliate-publishers/?ref=87b774593f](https://www.admitad.com/affiliate-publishers/?ref=87b774593f)

Сайт автора: [https://wp.org.ru](https://wp.org.ru))

## Стек

- Python 3.11+
- `requests`
- `pystray`
- `Pillow`
- `python-dotenv`
- `winotify`

## Требования

- Windows
- Python 3.11 или новее
- Доступ к Admitad Publisher API
- `client_id` и `client_secret` из кабинета Admitad

## Быстрый старт

### 1. Клонирование

```bash
git clone https://github.com/wporgru/admitad-balance-checker
cd Admitad
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка `.env`

Скопируйте `.env.example` в `.env` и заполните секреты:

```bash
copy .env.example .env
```

Обязательные поля:

| Переменная | Описание |
| --- | --- |
| `ADMITAD_CLIENT_ID` | Client ID из кабинета Admitad |
| `ADMITAD_CLIENT_SECRET` | Client Secret из кабинета Admitad |
| `ADMITAD_SCOPE` | Обычно `private_data_balance` |
| `ADMITAD_CURRENCY` | Валюта для показа, по умолчанию `RUB` |
| `ADMITAD_THRESHOLD` | Порог для alert-состояния, по умолчанию `1000` |
| `ADMITAD_POLL_INTERVAL_SECONDS` | Интервал обновления, по умолчанию `3600` |
| `ADMITAD_OPEN_URL` | Ссылка, которая откроется по клику |

## Запуск

### Режим tray

```bash
pythonw.exe run_tray.pyw
```

### Режим отладки

```bash
set PYTHONPATH=src
python -m admitad_tray.main
```

## Поведение приложения

- В трее показывается значение `К снятию`
- При значении ниже порога иконка в обычном состоянии
- При значении `>= ADMITAD_THRESHOLD` включается alert-состояние и отправляется уведомление
- При наведении показывается tooltip с четырьмя балансами
- При клике открывается `ADMITAD_OPEN_URL`
- При старте приложение записывает автозапуск для текущего пользователя Windows

## Тесты

```bash
set PYTHONPATH=src
python -m unittest discover -s tests -v
```

## Структура проекта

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

## Упаковка в `.exe`

Базовый вариант через PyInstaller:

```bash
pyinstaller --noconsole --onefile --name AdmitadTray run_tray.pyw
```

## Безопасность

- `.env` не должен попадать в git
- не публикуйте `client_id` и `client_secret`
- для публичного репозитория используйте только `.env.example` с пустыми значениями

## Troubleshooting

### Не видно иконку

- Проверьте скрытые значки Windows
- Запустите отладочный режим из консоли
- Убедитесь, что установлены зависимости из `requirements.txt`

### Не работает API

- Проверьте `ADMITAD_CLIENT_ID` и `ADMITAD_CLIENT_SECRET`
- Проверьте scope `private_data_balance`
- Убедитесь, что выбранная валюта существует в ответе API

## Лицензия

Проект распространяется по лицензии `MIT`.

Это означает, что код можно свободно использовать, изучать, изменять и распространять, включая коммерческое использование, при сохранении текста лицензии.

Подробности см. в файле [LICENSE](LICENSE).
