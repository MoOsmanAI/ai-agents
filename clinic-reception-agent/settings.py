from pathlib import Path

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


BASE_DIR = Path(__file__).resolve().parent

class Settings(BaseSettings):
    ollama_model: str = "clinic-qwen-8192"
    embedding_model: str = "nomic-embed-text"

    telegram_bot_token: str




    google_credentials_file: str = (
        "credentials/credentials.json"
    )
    google_token_file: str = "credentials/token.json"
    google_calendar_id: str = "primary"

    clinic_timezone: str = "Asia/Riyadh"
    clinic_open_hour: int = 9
    clinic_close_hour: int = 17
    break_start_hour: int = 13
    break_end_hour: int = 14
    appointment_duration_minutes: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    @property
    def resolved_google_credentials_file(self) -> Path:
        return (BASE_DIR / self.google_credentials_file).resolve()

    @property
    def resolved_google_token_file(self) -> Path:
        return (BASE_DIR / self.google_token_file).resolve()

settings = Settings()
