import math
import re
from typing import Set

# Core vocabulary markers for zero-dependency language detection
UZBEK_WORDS: Set[str] = {
    "va", "bilan", "uchun", "ham", "bu", "kerak", "emas", "haqida", "deb", "esa",
    "orqali", "bolgan", "bo'lgan", "bo\u2018lgan", "bo'lib", "bo\u2018lib", "o'z", "o\u2018z",
    "qilish", "shuningdek", "mumkin", "barcha", "texnologiya", "inson", "tizim",
    "yordamida", "amalga", "oshirish", "yangi", "asosiy", "muhim", "qilingan",
    "rivojlanishi", "imkonini", "beradi", "katta", "kichik", "foydalanuvchilar"
}

RUSSIAN_WORDS: Set[str] = {
    "и", "в", "не", "на", "что", "с", "по", "как", "из", "для", "это", "к",
    "от", "о", "так", "же", "было", "может", "только", "или", "если", "уже",
    "все", "при", "после", "быть", "то", "мы", "они", "их", "его", "ее", "также",
    "который", "которые", "которая", "интеллект", "технологии", "системы", "данных"
}


def count_words(text: str) -> int:
    """
    Counts the number of words in a string.
    Handles multiple spaces, newlines, tabs, and Unicode text correctly.
    """
    if not text or not text.strip():
        return 0
    words = re.findall(r"[\w'\`\u02bb\u02bc\u2018\u2019-]+", text, flags=re.UNICODE)
    return len(words)


def count_characters(text: str) -> int:
    """
    Counts the total number of characters in a string.
    """
    if not text:
        return 0
    return len(text)


def reading_time_seconds(word_count: int, words_per_minute: int = 200) -> int:
    """
    Estimates reading time in seconds based on 200 words per minute.
    Returns 0 if word_count is 0, otherwise at least 1 second.
    """
    if word_count <= 0 or words_per_minute <= 0:
        return 0
    seconds = math.ceil((word_count / words_per_minute) * 60)
    return max(1, seconds)


def reduction_percentage(original_count: int, summary_count: int) -> float:
    """
    Calculates the percentage reduction from original word count to summary word count.
    Avoids division by zero. Clamped between 0.0 and 100.0.
    """
    if original_count <= 0:
        return 0.0
    if summary_count >= original_count:
        return 0.0
    
    reduction = ((original_count - summary_count) / original_count) * 100.0
    return round(reduction, 1)


def detect_language(text: str) -> str:
    """
    Detects the dominant language of the input text among English ('en'), Uzbek ('uz'), and Russian ('ru').
    Returns 'en', 'uz', or 'ru'.
    """
    if not text or not text.strip():
        return "en"

    # Check for Cyrillic letters
    cyrillic_chars = len(re.findall(r'[\u0400-\u04FF]', text))
    latin_chars = len(re.findall(r'[a-zA-Z]', text))

    # If predominantly Cyrillic
    if cyrillic_chars > latin_chars:
        # Check for specific Uzbek Cyrillic letters (ў, қ, ғ, ҳ)
        uzbek_cyrillic_chars = len(re.findall(r'[\u040E\u045E\u049A\u049B\u0492\u0493\u04B2\u04B3]', text))
        if uzbek_cyrillic_chars > 0:
            return "uz"
        return "ru"

    # If predominantly Latin
    words = [w.lower().strip(".,!?:;\"'()") for w in re.findall(r"[\w'\`\u02bb\u02bc\u2018\u2019-]+", text.lower(), flags=re.UNICODE)]
    if not words:
        return "en"

    uzbek_matches = sum(1 for w in words if w in UZBEK_WORDS or "o‘" in w or "g‘" in w or "o'" in w or "g'" in w or "sh" in w or "ch" in w and any(m in w for m in ["lar", "ning", "dan", "ga", "da"]))
    
    # Specific Uzbek suffix heuristics
    uzbek_suffix_count = sum(1 for w in words if len(w) > 4 and (w.endswith("lar") or w.endswith("ning") or w.endswith("dan") or w.endswith("dagi") or w.endswith("moqda") or w.endswith("gani") or w.endswith("ishi")))
    
    total_uzbek_score = uzbek_matches + (uzbek_suffix_count * 0.5)

    if total_uzbek_score >= 2 or (len(words) > 0 and (total_uzbek_score / len(words)) > 0.08):
        return "uz"

    return "en"
