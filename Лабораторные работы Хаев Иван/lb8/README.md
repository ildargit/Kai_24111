# currency-converter

Десктопный конвертер валют на Tkinter. Курсы берутся с open.er-api.com
(бесплатно, без ключа). Запрос к API идёт в отдельном потоке, чтобы окно
не замирало.

## Linux

cd lb8
python3 -m venv .venv
source .venv/bin/activate
pip install requests
python3 main.py

Если Tkinter не установлен:
sudo apt install python3-tk

## Windows

cd lb8
python -m venv .venv
.venv\Scripts\activate
pip install requests
python main.py

Tkinter уже входит в стандартный установщик Python для Windows.