import unittest
from backend.app.core.text_utils import (
    count_words,
    count_characters,
    reading_time_seconds,
    reduction_percentage,
    detect_language,
)


class TestTextUtils(unittest.TestCase):
    def test_count_words_basic(self):
        text = "The quick brown fox jumps over the lazy dog."
        self.assertEqual(count_words(text), 9)

    def test_count_words_whitespace_and_newlines(self):
        text = "  Word1   \t\n  Word2\n\nWord3   Word4  "
        self.assertEqual(count_words(text), 4)

    def test_count_words_empty_and_whitespace(self):
        self.assertEqual(count_words(""), 0)
        self.assertEqual(count_words("   \t\n  "), 0)
        self.assertEqual(count_words(None), 0)

    def test_count_words_unicode_russian(self):
        text = "Искусственный интеллект меняет мир и технологии."
        self.assertEqual(count_words(text), 6)

    def test_count_words_uzbek_with_apostrophes(self):
        text = "Sun'iy intellekt texnologiyalari O'zbekiston bo'ylab keng rivojlanmoqda."
        self.assertEqual(count_words(text), 7)

    def test_count_characters_basic(self):
        text = "Hello, world!"
        self.assertEqual(count_characters(text), 13)

    def test_count_characters_empty(self):
        self.assertEqual(count_characters(""), 0)
        self.assertEqual(count_characters(None), 0)

    def test_reading_time_seconds_calculation(self):
        # 200 words at 200 WPM = 60 seconds
        self.assertEqual(reading_time_seconds(200, words_per_minute=200), 60)

        # 100 words at 200 WPM = 30 seconds
        self.assertEqual(reading_time_seconds(100, words_per_minute=200), 30)

        # 1 word should return minimum 1 second
        self.assertEqual(reading_time_seconds(1, words_per_minute=200), 1)

        # 0 words should return 0 seconds
        self.assertEqual(reading_time_seconds(0, words_per_minute=200), 0)

    def test_reduction_percentage_calculation(self):
        # 100 words to 20 words = 80.0% reduction
        self.assertEqual(reduction_percentage(100, 20), 80.0)

        # 200 words to 50 words = 75.0% reduction
        self.assertEqual(reduction_percentage(200, 50), 75.0)

        # Summary larger than original should clamp to 0.0%
        self.assertEqual(reduction_percentage(50, 100), 0.0)

        # Identical counts should be 0.0%
        self.assertEqual(reduction_percentage(50, 50), 0.0)

        # Zero original count edge case
        self.assertEqual(reduction_percentage(0, 10), 0.0)
        self.assertEqual(reduction_percentage(0, 0), 0.0)

    def test_detect_language_english(self):
        en_text = "Artificial intelligence and machine learning are revolutionizing software development worldwide."
        self.assertEqual(detect_language(en_text), "en")

    def test_detect_language_uzbek(self):
        uz_text = "Sun'iy intellekt texnologiyalari jamiyatimizda axborotlarni qayta ishlash uchun juda katta yordam bermoqda."
        self.assertEqual(detect_language(uz_text), "uz")

    def test_detect_language_russian(self):
        ru_text = "Искусственный интеллект позволяет автоматизировать рутинные задачи и повысить продуктивность разработки."
        self.assertEqual(detect_language(ru_text), "ru")


if __name__ == "__main__":
    unittest.main()
