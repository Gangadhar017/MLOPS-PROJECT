from transformers import pipeline
from app.config import settings
import os

_model = None

def get_model():
    global _model
    if _model is None:
        model_path = os.path.join(settings.MODEL_PATH, "sentiment_model")
        if os.path.exists(model_path):
            _model = pipeline("sentiment-analysis", model=model_path)
        else:
            _model = pipeline("sentiment-analysis", model=settings.MODEL_NAME)
    return _model

def predict_sentiment(text: str):
    model = get_model()
    result = model(text)[0]
    return {"text": text, "label": result["label"], "confidence": float(result["score"])}
