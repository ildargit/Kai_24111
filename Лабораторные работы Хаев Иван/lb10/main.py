import io

import torch
from fastapi import FastAPI, File, HTTPException, UploadFile
from PIL import Image
from torchvision import models
from torchvision.models import MobileNet_V2_Weights

app = FastAPI(title="Image Classifier")

weights = MobileNet_V2_Weights.DEFAULT
model = models.mobilenet_v2(weights=weights)
model.eval()
preprocess = weights.transforms()
categories = weights.meta["categories"]


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(400, "not an image")
    try:
        img = Image.open(io.BytesIO(await file.read())).convert("RGB")
    except Exception:
        raise HTTPException(400, "cannot read image")
    batch = preprocess(img).unsqueeze(0)
    with torch.no_grad():
        out = model(batch).softmax(dim=1)[0]
    top = torch.topk(out, 5)
    return {
        "predictions": [
            {"label": categories[i], "score": round(float(s), 4)}
            for s, i in zip(top.values, top.indices)
        ]
    }


@app.get("/")
def root():
    return {"status": "ok", "usage": "POST /predict with image file"}