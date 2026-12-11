from pydantic_settings import BaseSettings, SettingsConfigDict;

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore");

    app_name: str = "Deepfind"
    database_url: str = "postgresql+asyncpg://app:app@localhost:5432/search"
    redis_url: str = "redis://localhost:6379/0"
    cors_origins: list[str] = ["http://localhost:5173"] 

    llm_api_key: str = ""
    embedding_api_key: str = ""
    search_api_key: str = ""

settings = Settings()