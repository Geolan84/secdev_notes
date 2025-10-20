from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    db_name: str
    secret_key: str


@lru_cache
def get_app_config() -> Settings:
    return Settings()


app_config = get_app_config()
DB_URL = f"sqlite+aiosqlite:///./{app_config.db_name}.db"
