from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    POSTGRES_URL: str = "postgresql+psycopg2://postgres:postgres@db:5432/dementia"
    REDIS_URL: str = "redis://redis:6379/0"
    S3_ENDPOINT: str = "http://minio:9000"
    S3_ACCESS_KEY: str = "minioadmin"
    S3_SECRET_KEY: str = "minioadmin"
    S3_BUCKET: str = "dementia-assets"
    SECRET_KEY: str = "replace_me"
    MODEL_VERSION: str = "demo-v1"
    DEMO_MODE: bool = True
    PDF_LOCALE: str = "en"

settings = Settings()