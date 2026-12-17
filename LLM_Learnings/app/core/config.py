from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR/'.env',
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    APP_NAME: str = ""
    API_PREFIX: str = "/api/v1"
    SUMMARY: str = ""
    GEMINI_API: str = ""
    LLM_MODEL: str = ""
    MAX_TOKEN_OUTPUT: int = 500
    TEMPERATURE: float = 0.5
    DEBUG: bool = True
    CONTEXT_MANAGER: bool = True
    SYSTEM_INSTRUCTIONS: str =  """
        You are a helpful AI assistant.
        Give clear and concise answers.
        Use simple English.
        Provide Python examples whenever relevant.
        Do not generate unnecessarily long responses.
    """



settings = Settings()