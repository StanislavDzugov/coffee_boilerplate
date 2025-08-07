from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """

    app_name: str = Field("CoffeeService", env="APP_NAME")
    debug: bool = Field(False, env="DEBUG")
    version: str = Field("1.0.0", env="VERSION")
    log_level: str = Field("INFO", env="LOG_LEVEL")

    # Database
    database_url: str = Field(..., env="DATABASE_URL")

    # Message broker
    rabbitmq_url: str = Field(..., env="RABBITMQ_URL")

    # Message broker
    redis_url: str = Field(..., env="REDIS_URL")

    # Security
    secret_key: str = Field(..., env="SECRET_KEY")

    # API
    api_prefix: str = Field("/api/v1", env="API_PREFIX")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """
    Cached settings instance for FastAPI dependency injection.
    """
    return Settings()
