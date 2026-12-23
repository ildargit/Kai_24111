# image-classifier

Классификатор изображений на FastAPI + предобученный MobileNetV2 (PyTorch).
POST /predict — загрузить картинку, получить топ-5 классов с вероятностями.
GET /docs — Swagger UI.

## Linux

cd lb10
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn pillow torch torchvision
uvicorn main:app --reload

Если тормозит установка torch — сначала поставь CPU-колёса:
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

## Windows

cd lb10
python -m venv .venv
.venv\Scripts\activate
pip install fastapi uvicorn pillow torch torchvision
uvicorn main:app --reload

## Проверка

curl -X POST http://127.0.0.1:8000/predict -F "file=@cat.jpg"