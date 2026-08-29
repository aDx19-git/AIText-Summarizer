from typing import List
from pydantic import BaseModel, Field
from backend.app.schemas.request import SummaryLength, SupportedLanguage


class TextStats(BaseModel):
    char_count: int = Field(..., description="Character count of the text")
    word_count: int = Field(..., description="Word count of the text")
    estimated_reading_time_sec: int = Field(..., description="Estimated reading time in seconds (200 WPM)")


class SummaryStats(BaseModel):
    char_count: int = Field(..., description="Character count of the summary")
    word_count: int = Field(..., description="Word count of the summary")
    estimated_reading_time_sec: int = Field(..., description="Estimated reading time in seconds")
    reduction_percentage: float = Field(..., description="Percentage reduction compared to original word count")


class SummarizeResponse(BaseModel):
    summary: str = Field(..., description="Generated summary in the detected/selected language")
    key_points: List[str] = Field(default_factory=list, description="Extracted key bullet points")
    keywords: List[str] = Field(default_factory=list, description="Extracted keywords")
    length_type: SummaryLength = Field(..., description="The summary length setting used")
    detected_language: str = Field(default="en", description="Language of the processed text ('en', 'uz', 'ru')")
    original_stats: TextStats = Field(..., description="Original input statistics")
    summary_stats: SummaryStats = Field(..., description="Summary statistics and compression ratio")
