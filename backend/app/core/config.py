from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI-Medical-Assistant"
    admin_email: str = "/api/v1"

    #security
    SECRET_KEY: str 
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 7

    #Database and Cache
    DB_URL: str
    REDIS_URL: str

    # Cloud KMS placeholders
    GCP_KMS_KEY: str | None = None
    AWS_KMS_KEY: str | None = None

    class Config:
        env_file= ".env"

@lru_cache
def get_settings():
    return Settings()

settings= get_settings()