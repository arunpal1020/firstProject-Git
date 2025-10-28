from pydantic_settings import BaseSettings
from pydantic import Field
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "HealthApp"
    environment: str = "development"

    secret_key: str = Field(default="change_this_secret_in_prod")
    access_token_expire_minutes: int = 60 * 24  # 1 day

    database_url: str = Field(default="sqlite:///./data.db")
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:5173", "http://127.0.0.1:5173"]) 

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
