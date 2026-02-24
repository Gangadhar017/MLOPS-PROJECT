from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MODEL_NAME: str = "distilbert-base-uncased-finetuned-sst-2-english"
    MODEL_PATH: str = "/app/models"
    DEBUG: bool = False

settings = Settings()
