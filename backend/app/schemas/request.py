from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, field_validator
from backend.app.config import settings


class SummaryLength(str, Enum):
    SHORT = "short"
    MEDIUM = "medium"
    DETAILED = "detailed"


class SupportedLanguage(str, Enum):
    AUTO = "auto"
    EN = "en"
    UZ = "uz"
    RU = "ru"


class SummarizeRequest(BaseModel):
    text: str = Field(
        ...,
        description="Text to be summarized in English, Uzbek, or Russian",
        examples=["Artificial intelligence and machine learning technologies are revolutionizing modern computing..."]
    )
    length: SummaryLength = Field(
        default=SummaryLength.MEDIUM,
        description="Target depth of the summary: short, medium, or detailed"
    )
    language: SupportedLanguage = Field(
        default=SupportedLanguage.AUTO,
        description="Language of input/summary: 'auto' (detect automatically), 'en', 'uz', or 'ru'"
    )

    @field_validator("text")
    @classmethod
    def validate_text_content(cls, v: str) -> str:
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Text cannot be empty or whitespace only.")
        if len(trimmed) < 50:
            raise ValueError(f"Text must contain at least 50 characters. Current length: {len(trimmed)}")
        if len(trimmed) > settings.MAX_TEXT_LENGTH:
            raise ValueError(f"Text must not exceed {settings.MAX_TEXT_LENGTH} characters. Current length: {len(trimmed)}")
        return trimmed
