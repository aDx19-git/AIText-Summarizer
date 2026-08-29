import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Determine absolute path to the project root .env file
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE_PATH = ROOT_DIR / ".env"

# Explicitly load .env file from the project root into environment variables (override stale session vars)
if ENV_FILE_PATH.exists():
    load_dotenv(dotenv_path=ENV_FILE_PATH, override=True)


class Settings(BaseSettings):
    """
    Application configuration loaded from environment variables and root .env file.
    Supports free Hugging Face Inference API and deterministic NLP processing.
    """
    HUGGINGFACE_API_KEY: str = Field(
        default="",
        description="Optional free Hugging Face API Token (from https://huggingface.co/settings/tokens)"
    )
    HUGGINGFACE_MODEL: str = Field(
        default="facebook/bart-large-cnn",
        description="Hugging Face model repository for summarization"
    )
    MAX_TEXT_LENGTH: int = Field(
        default=50000,
        description="Maximum allowed input character length"
    )

    @field_validator("HUGGINGFACE_API_KEY", mode="before")
    @classmethod
    def clean_api_key(cls, v: str) -> str:
        if isinstance(v, str):
            # Strip whitespace and surrounding quotes
            return v.strip().strip("'\"").strip()
        return "" if v is None else str(v).strip()

    @field_validator("HUGGINGFACE_MODEL", mode="before")
    @classmethod
    def clean_model_name(cls, v: str) -> str:
        if isinstance(v, str) and v.strip():
            cleaned = v.strip().strip("'\"").strip()
            return cleaned if cleaned else "facebook/bart-large-cnn"
        return "facebook/bart-large-cnn"

    model_config = SettingsConfigDict(
        env_file=[str(ENV_FILE_PATH), ".env"],
        env_file_encoding="utf-8",
        extra="ignore"
    )


def get_settings() -> Settings:
    """
    Returns fresh application settings, ensuring .env updates take effect.
    """
    if ENV_FILE_PATH.exists():
        load_dotenv(dotenv_path=ENV_FILE_PATH, override=True)
    return Settings()


settings = get_settings()
