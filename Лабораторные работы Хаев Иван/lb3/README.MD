# weather_app

Терминальная программа: вводишь город — получаешь текущую погоду.
Данные берёт с wttr.in — публичный API, ключ не нужен.

## Linux

cd lb3
python3 -m venv .venv
source .venv/bin/activate
pip install requests
python3 weather_app.py

## Windows

cd lb3
python -m venv .venv
.venv\Scripts\activate
pip install requests
python weather_app.py

## Использование

Ввести название города (латиницей, например Moscow) — программа покажет погоду.
q — выход.

## Если что-то не так

- externally-managed-environment — ставить пакеты только внутри venv (см. выше).
- python: command not found — в Linux используй python3.
- city not found — пиши город латиницей.