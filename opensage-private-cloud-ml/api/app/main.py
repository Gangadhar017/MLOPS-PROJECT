from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator
import logging
from app.models import PredictionRequest, PredictionResponse
from app.inference import predict_sentiment
from app.config import settings

app = FastAPI(title="OpenSage ML API", version="1.0.0")

app.add_m