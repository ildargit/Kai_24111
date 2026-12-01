from io import BytesIO

import uvicorn
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import JSONResponse
from PIL import Image
from ultralytics import YOLO

app = FastAPI(
    title="Image Classifier API",
    description="Классификация изображений с помощью Ultralytics YOLO",
    version="1.0.0",
)

# Загружаем предобученную модель классификации (ImageNet)
model = YOLO("yolo26x-cls.pt")


@app.get("/health")
async def health_check():
    """Проверка работоспособности сервиса."""
    return {"status": "ok", "model": "yolo26x-cls"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """
    Принимает изображение и возвращает предсказанный класс с уверенностью.
    """
    # Проверяем тип файла
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Файл должен быть изображением (JPEG, PNG и т.п.).",
        )

    # Читаем изображение
    try:
        contents = await file.read()
        image = Image.open(BytesIO(contents)).convert("RGB")
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Не удалось прочитать изображение. Убедитесь, что файл не повреждён.",
        )

    # Запускаем инференс
    results = model(image)

    if not results:
        raise HTTPException(status_code=500, detail="Модель не вернула результат.")

    result = results[0]
    probs = result.probs  # вероятности по всем классам ImageNet

    best_class_name = None
    best_confidence = 0.0

    top1_idx = int(probs.top1)
    best_class_name = result.names[top1_idx]
    best_confidence = float(probs.top1conf)

    return JSONResponse(
        content={
            "predicted_class": best_class_name,
            "confidence": round(best_confidence, 4),
        }
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
