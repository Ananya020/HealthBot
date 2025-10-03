from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI-Medical-Assistant"

    # security
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # Database and Cache
    DATABASE_URL: str
    REDIS_URL: str | None = None

    # Cloud KMS placeholders
    GCP_KMS_KEY: str | None = None
    AWS_KMS_KEY: str | None = None

    class Config:
        env_file= ".env"

@lru_cache
def get_settings():
    return Settings()

settings = get_settings()