from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    llm_base_url: str = "http://127.0.0.1:31415/v1"
    llm_api_key: str = "your_secret_key"
    llm_model: str = "gpt-4o"
    database_url: str = "postgresql://user:password@localhost:5432/gateway"
    redis_url: str = "redis://localhost:6379"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

@lru_cache()
def get_settings() -> Settings:
    return Settings()

