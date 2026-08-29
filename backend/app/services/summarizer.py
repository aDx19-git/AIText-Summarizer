from backend.app.schemas.request import SummaryLength, SupportedLanguage
from backend.app.schemas.response import (
    SummarizeResponse,
    TextStats,
    SummaryStats,
)
from backend.app.core.text_utils import (
    count_words,
    count_characters,
    reading_time_seconds,
    reduction_percentage,
)
from backend.app.services.ai_service import generate_ai_summary


async def process_summarization(
    text: str,
    length: SummaryLength,
    language: SupportedLanguage = SupportedLanguage.AUTO
) -> SummarizeResponse:
    """
    Orchestrates multilingual text analysis, AI generation, and comparative metrics computation.
    """
    # 1. Calculate original text metrics
    orig_chars = count_characters(text)
    orig_words = count_words(text)
    orig_reading_time = reading_time_seconds(orig_words)

    original_stats = TextStats(
        char_count=orig_chars,
        word_count=orig_words,
        estimated_reading_time_sec=orig_reading_time,
    )

    # 2. Generate structured AI summary in the target language
    ai_result = await generate_ai_summary(text, length, language.value)
    summary_text = ai_result["summary"]
    key_points = ai_result["key_points"]
    keywords = ai_result["keywords"]
    detected_lang = ai_result.get("detected_language", "en")

    # 3. Calculate summary metrics
    summ_chars = count_characters(summary_text)
    summ_words = count_words(summary_text)
    summ_reading_time = reading_time_seconds(summ_words)
    reduction = reduction_percentage(orig_words, summ_words)

    summary_stats = SummaryStats(
        char_count=summ_chars,
        word_count=summ_words,
        estimated_reading_time_sec=summ_reading_time,
        reduction_percentage=reduction,
    )

    # 4. Return unified multilingual response
    return SummarizeResponse(
        summary=summary_text,
        key_points=key_points,
        keywords=keywords,
        length_type=length,
        detected_language=detected_lang,
        original_stats=original_stats,
        summary_stats=summary_stats,
    )
