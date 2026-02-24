from transformers import pipeline
import os
model_path = "models/sentiment_model"
os.makedirs(model_path, exist_ok=True)
pipe = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
pipe.save_pretrained(model_path)
print("✅ Model saved!")
