"""Application configuration module."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    app_name: str = "RFE Section Assistant API"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"
    log_level: str = "INFO"
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/rfe_assistant"
    upload_storage_path: str = "./data/fixtures/uploads"
    opensearch_url: str = "http://localhost:9200"
    vector_backend: str = "opensearch"

    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance for DI usage."""

    return Settings()
