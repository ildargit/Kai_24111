# todo-api

Простое REST API для списка задач (CRUD) на FastAPI + SQLite.
POST /tasks — создать задачу {"title": "..."}.
GET /tasks — список всех задач.
GET /tasks/{id} — одна задача.
PATCH /tasks/{id} — обновить title и/или done.
DELETE /tasks/{id} — удалить задачу.
GET /docs — Swagger UI.

## Linux

cd lb6
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload

## Windows

cd lb6
python -m venv .venv
.venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload

## Проверка

curl -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d '{"title":"купить хлеб"}'
curl http://127.0.0.1:8000/tasks
curl -X PATCH http://127.0.0.1:8000/tasks/1 -H "Content-Type: application/json" -d '{"done":true}'
curl -X DELETE http://127.0.0.1:8000/tasks/1