# todo-auth

To-Do API с регистрацией, JWT-аутентификацией и привязкой задач к пользователю.
POST /register {"username","password"} — создать аккаунт, получить JWT.
POST /login {"username","password"} — получить JWT.
POST /tasks, GET /tasks, GET/PATCH/DELETE /tasks/{id} — только свои задачи.
Запросы к /tasks требуют заголовок Authorization: Bearer <token>.
GET /docs — Swagger UI.

## Linux

cd lb9
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn sqlalchemy passlib pyjwt
uvicorn main:app --reload

## Windows

cd lb9
python -m venv .venv
.venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy passlib pyjwt
uvicorn main:app --reload

## Проверка

curl -X POST http://127.0.0.1:8000/register -H "Content-Type: application/json" -d '{"username":"amber","password":"secret123"}'
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/login -H "Content-Type: application/json" -d '{"username":"amber","password":"secret123"}' | python3 -c "import sys,json;print(json.load(sys.stdin)['access_token'])")
curl -X POST http://127.0.0.1:8000/tasks -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"title":"купить хлеб"}'
curl http://127.0.0.1:8000/tasks -H "Authorization: Bearer $TOKEN"