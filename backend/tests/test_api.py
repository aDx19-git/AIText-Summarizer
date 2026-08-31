import unittest
import asyncio
from backend.app.config import Settings
from backend.app.schemas.request import SummarizeRequest, SummaryLength, SupportedLanguage
from backend.app.schemas.response import TextStats, SummaryStats, SummarizeResponse
from backend.app.core.text_utils import (
    count_words,
    count_characters,
    reading_time_seconds,
    reduction_percentage,
    detect_language,
)
from backend.app.services.ai_service import (
    extract_sentences,
    extract_keywords,
    extract_key_points,
    generate_extractive_summary,
    generate_ai_summary,
)
from backend.app.services.summarizer import process_summarization


class TestSchemasAndPipeline(unittest.TestCase):
    def test_schema_valid_creation(self):
        text = "This is a long enough text for testing schema validation constraints and properties."
        req = SummarizeRequest(text=text, length=SummaryLength.SHORT, language=SupportedLanguage.EN)
        self.assertEqual(req.length, SummaryLength.SHORT)
        self.assertEqual(req.language, SupportedLanguage.EN)
        self.assertEqual(req.text, text)

    def test_schema_validation_too_short(self):
        with self.assertRaises(ValueError):
            SummarizeRequest(text="Short text", length=SummaryLength.MEDIUM)

    def test_schema_validation_empty(self):
        with self.assertRaises(ValueError):
            SummarizeRequest(text="    ", length=SummaryLength.MEDIUM)

    def test_pipeline_stats_computation(self):
        original = "One two three four five six seven eight nine ten " * 10  # 100 words
        summary = "One two three four five six seven eight nine ten"      # 10 words

        orig_w = count_words(original)
        orig_c = count_characters(original)
        orig_rt = reading_time_seconds(orig_w)

        summ_w = count_words(summary)
        summ_c = count_characters(summary)
        summ_rt = reading_time_seconds(summ_w)
        red = reduction_percentage(orig_w, summ_w)

        self.assertEqual(orig_w, 100)
        self.assertEqual(summ_w, 10)
        self.assertEqual(red, 90.0)
        self.assertEqual(orig_rt, 30)
        self.assertEqual(summ_rt, 3)

    def test_settings_sanitization(self):
        custom_settings = Settings(
            HUGGINGFACE_API_KEY="  hf_mock_free_token_123  ",
            HUGGINGFACE_MODEL="  facebook/bart-large-cnn  "
        )
        self.assertEqual(custom_settings.HUGGINGFACE_API_KEY, "hf_mock_free_token_123")
        self.assertEqual(custom_settings.HUGGINGFACE_MODEL, "facebook/bart-large-cnn")

    def test_english_summarization_modes(self):
        en_text = (
            "Artificial intelligence is transforming software engineering across modern tech companies. "
            "Automated tools help engineers summarize documentation, identify bugs, and improve codebase quality. "
            "These advancements streamline development cycles and reduce manual overhead for engineering teams. "
            "Furthermore, real-time analytics provide deeper visibility into software architecture and performance metrics. "
            "As open-source models continue to evolve, high-quality text intelligence becomes accessible to all developers globally."
        )
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            res_short = loop.run_until_complete(process_summarization(en_text, SummaryLength.SHORT, SupportedLanguage.EN))
            res_detailed = loop.run_until_complete(process_summarization(en_text, SummaryLength.DETAILED, SupportedLanguage.EN))

            self.assertEqual(res_short.detected_language, "en")
            self.assertGreater(len(res_short.summary), 15)
            self.assertLessEqual(count_words(res_short.summary), count_words(res_detailed.summary))
            self.assertGreater(res_short.summary_stats.reduction_percentage, 0.0)
        finally:
            loop.close()

    def test_uzbek_summarization_pipeline(self):
        uz_text = (
            "Sun'iy intellekt texnologiyalari O'zbekistonda raqamli iqtisodiyotni rivojlantirishda muhim o'rin tutmoqda. "
            "Zamonaviy dasturlar matnlarni tahlil qilish, asosiy g'oyalarni ajratib ko'rsatish va samaradorlikni oshirishga xizmat qiladi. "
            "Bu esa talabalar va mutaxassislar uchun katta hajmdagi ma'lumotlarni tezda o'rganish imkoniyatini yaratadi. "
            "Bunday tizimlar yordamida har qanday hujjatdan kerakli xulosalarni soniyalar ichida ajratib olish mumkin."
        )
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            response = loop.run_until_complete(process_summarization(uz_text, SummaryLength.MEDIUM, SupportedLanguage.AUTO))
            self.assertEqual(response.detected_language, "uz")
            self.assertIsInstance(response.summary, str)
            self.assertGreater(len(response.summary), 15)
            self.assertGreater(len(response.key_points), 0)
            self.assertGreater(len(response.keywords), 0)
            self.assertGreater(response.summary_stats.reduction_percentage, 0.0)
        finally:
            loop.close()

    def test_russian_summarization_pipeline(self):
        ru_text = (
            "Искусственный интеллект открывает новые горизонты в обработке естественного языка и анализе данных. "
            "Современные алгоритмы позволяют мгновенно суммаризировать длинные технические статьи и отчеты. "
            "Это существенно экономит рабочее время аналитиков, исследователей и инженеров по всему миру. "
            "Благодаря внедрению открытых языковых моделей автоматизация анализа текстов становится доступной каждому."
        )
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            response = loop.run_until_complete(process_summarization(ru_text, SummaryLength.DETAILED, SupportedLanguage.RU))
            self.assertEqual(response.detected_language, "ru")
            self.assertIsInstance(response.summary, str)
            self.assertGreater(len(response.summary), 15)
            self.assertGreater(len(response.key_points), 0)
            self.assertGreater(len(response.keywords), 0)
        finally:
            loop.close()


if __name__ == "__main__":
    unittest.main()
