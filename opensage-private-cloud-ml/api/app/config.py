from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MODEL_NAME: str = "distilbert-base-uncased-finetuned-sst-2-english"
    MO