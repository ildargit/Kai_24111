# shortener

Сокращатель ссылок на FastAPI + SQLite.
POST /shorten — получить короткий ключ.
GET /{key} — редирект на исходный URL (307).
GET /stats/{key} — статистика переходов.
GET /docs — Swagger UI.

## Linux

cd lb5
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload

## Windows

cd lb5
python -m venv .venv
.venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload

## Проверка

curl -X POST http://127.0.0.1:8000/shorten -H "Content-Type: application/json" -d '{"url":"https://example.com"}'
curl -i http://127.0.0.1:8000/<key>
curl http://127.0.0.1:8000/stats/<key>