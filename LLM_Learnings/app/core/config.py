from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    APP_NAME: str = ""
    API_PREFIX: str = "/api/v1"
    SUMMARY: str = ""
    GEMINI_API: str = ""
    LLM_MODEL: str = ""
    DEBUG: bool = True



settings = Settings()