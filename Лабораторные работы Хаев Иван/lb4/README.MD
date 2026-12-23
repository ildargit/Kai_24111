# news_parser

Парсер новостей Hacker News. Собирает заголовки с нескольких страниц
и сохраняет в CSV. Ключ не нужен — данные берутся из HTML.

## Linux

cd lb4
python3 -m venv .venv
source .venv/bin/activate
pip install requests beautifulsoup4
python3 news_parser.py 3

## Windows

cd lb4
python -m venv .venv
.venv\Scripts\activate
pip install requests beautifulsoup4
python news_parser.py 3

## Использование

python3 news_parser.py 3
Число 3 — сколько страниц обойти (по умолчанию 3).
Результат: news.csv в текущей папке.