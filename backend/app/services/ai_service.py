import re
import logging
from collections import Counter
from typing import Dict, Any, List, Set
import httpx
from fastapi import HTTPException

from backend.app.config import get_settings
from backend.app.schemas.request import SummaryLength
from backend.app.core.text_utils import detect_language

logger = logging.getLogger(__name__)

# Stopwords for English, Uzbek, and Russian
STOP_WORDS_EN: Set[str] = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are",
    "aren't", "as", "at", "be", "because", "been", "before", "being", "below", "between", "both",
    "but", "by", "can", "can't", "cannot", "could", "couldn't", "did", "didn't", "do", "does",
    "doesn't", "doing", "don't", "down", "during", "each", "few", "for", "from", "further", "had",
    "hadn't", "has", "hasn't", "have", "haven't", "having", "he", "he'd", "he'll", "he's", "her",
    "here", "here's", "hers", "herself", "him", "himself", "his", "how", "how's", "i", "i'd",
    "i'll", "i'm", "i've", "if", "in", "into", "is", "isn't", "it", "it's", "its", "itself", "let's",
    "me", "more", "most", "mustn't", "my", "myself", "no", "nor", "not", "of", "off", "on", "once",
    "only", "or", "other", "ought", "our", "ours", "ourselves", "out", "over", "own", "same", "shan't",
    "she", "she'd", "she'll", "she's", "should", "shouldn't", "so", "some", "such", "than", "that",
    "that's", "the", "their", "theirs", "them", "themselves", "then", "there", "there's", "these",
    "they", "they'd", "they'll", "they're", "they've", "this", "those", "through", "to", "too",
    "under", "until", "up", "very", "was", "wasn't", "we", "we'd", "we'll", "we're", "we've",
    "were", "weren't", "what", "what's", "when", "when's", "where", "where's", "which", "while",
    "who", "who's", "whom", "why", "why's", "with", "won't", "would", "wouldn't", "you", "you'd",
    "you'll", "you're", "you've", "your", "yours", "yourself", "yourselves", "also", "just", "like"
}

STOP_WORDS_RU: Set[str] = {
    "и", "в", "во", "не", "что", "он", "на", "я", "с", "со", "как", "а", "то", "все", "она", "так",
    "его", "но", "да", "ты", "к", "у", "же", "вы", "за", "бы", "по", "только", "ее", "мне", "было",
    "вот", "от", "меня", "еще", "нет", "о", "из", "ему", "теперь", "когда", "даже", "ну", "вдруг",
    "ли", "если", "уже", "или", "ни", "быть", "был", "него", "до", "вас", "нибудь", "опять", "уж",
    "вам", "ведь", "там", "потом", "себя", "ничего", "ей", "может", "они", "тут", "где", "есть",
    "надо", "ней", "для", "мы", "тебя", "их", "чем", "была", "сам", "чтоб", "без", "будто", "чего",
    "раз", "тоже", "себе", "под", "будет", "ж", "тогда", "кто", "этот", "того", "потому", "этого",
    "какой", "совсем", "ним", "здесь", "этом", "один", "почти", "мой", "тем", "чтобы", "также"
}

STOP_WORDS_UZ: Set[str] = {
    "va", "bilan", "uchun", "ham", "bu", "kerak", "emas", "haqida", "deb", "esa", "orqali",
    "bolgan", "bo'lgan", "bo\u2018lgan", "bo'lib", "bo\u2018lib", "o'z", "o\u2018z", "qilish", "shuningdek",
    "mumkin", "barcha", "yangi", "kabi", "shu", "ushbu", "keyin", "qadar", "faqat", "agar",
    "yana", "har", "bir", "biz", "ular", "siz", "men", "u", "yoxud", "yoki", "ammo", "lekin",
    "chunki", "bunda", "shunda", "go'yo", "bo'yicha", "bo\u2018yicha", "qaysi", "qanday", "nega"
}

LENGTH_CONFIGS = {
    SummaryLength.SHORT: {"min_length": 25, "max_length": 65, "sentences": 2},
    SummaryLength.MEDIUM: {"min_length": 60, "max_length": 150, "sentences": 3},
    SummaryLength.DETAILED: {"min_length": 120, "max_length": 280, "sentences": 5},
}


def get_stopwords(lang: str) -> Set[str]:
    if lang == "ru":
        return STOP_WORDS_RU
    if lang == "uz":
        return STOP_WORDS_UZ
    return STOP_WORDS_EN


def extract_sentences(text: str) -> List[str]:
    """
    Splits text into clean individual sentences across standard Latin & Cyrillic punctuation.
    """
    raw_sentences = re.split(r'(?<=[.!?\u2026])\s+', text.strip())
    sentences = [s.strip() for s in raw_sentences if len(s.strip()) > 15]
    return sentences if sentences else [text.strip()]


def extract_keywords(text: str, lang: str = "en", top_n: int = 6) -> List[str]:
    """
    Extracts top informative keywords from text in English, Uzbek, or Russian.
    """
    stopwords = get_stopwords(lang)
    words = re.findall(r"[\w'\`\u02bb\u02bc\u2018\u2019-]{3,}", text.lower(), flags=re.UNICODE)
    cleaned_words = [w.strip("'`\u02bb\u02bc\u2018\u2019-") for w in words]
    meaningful_words = [w.capitalize() for w in cleaned_words if len(w) >= 3 and w.lower() not in stopwords]

    if not meaningful_words:
        defaults = {
            "en": ["Summary", "Insights", "Key Concepts"],
            "uz": ["Xulosa", "Asosiy Fikrlar", "Tushunchalar"],
            "ru": ["Резюме", "Ключевые Мысли", "Концепции"]
        }
        return defaults.get(lang, defaults["en"])

    counts = Counter(meaningful_words)
    return [word for word, _ in counts.most_common(top_n)]


def extract_key_points(text: str, lang: str = "en", top_n: int = 3) -> List[str]:
    """
    Extracts the most salient sentences as structured bullet takeaways in the target language.
    """
    sentences = extract_sentences(text)
    if len(sentences) <= top_n:
        return [s.rstrip('. ') + '.' for s in sentences]

    stopwords = get_stopwords(lang)
    words = re.findall(r"[\w'\`\u02bb\u02bc\u2018\u2019-]{3,}", text.lower(), flags=re.UNICODE)
    freq = Counter([w.lower() for w in words if w.lower() not in stopwords])

    scored = []
    for idx, sentence in enumerate(sentences):
        sentence_words = re.findall(r"[\w'\`\u02bb\u02bc\u2018\u2019-]{3,}", sentence.lower(), flags=re.UNICODE)
        score = sum(freq.get(w.lower(), 0) for w in sentence_words)
        # Position weighting to value core thematic sentences
        position_weight = 1.0 + (1.0 / (idx + 1))
        scored.append((score * position_weight, idx, sentence))

    scored.sort(key=lambda x: x[0], reverse=True)
    top_sentences = sorted(scored[:top_n], key=lambda x: x[1])
    return [item[2].rstrip('. ') + '.' for item in top_sentences]


def generate_extractive_summary(text: str, length: SummaryLength, lang: str = "en") -> str:
    """
    Generates a deterministic, extractive summary in English, Uzbek, or Russian.
    """
    target_sentences = LENGTH_CONFIGS.get(length, LENGTH_CONFIGS[SummaryLength.MEDIUM])["sentences"]
    points = extract_key_points(text, lang=lang, top_n=target_sentences)
    return " ".join(points)


async def generate_ai_summary(text: str, length: SummaryLength, language: str = "auto") -> Dict[str, Any]:
    """
    Produces a structured summary, key points, and keywords.
    Supports English ('en'), Uzbek ('uz'), and Russian ('ru').
    Automatically detects language when 'auto' is specified.
    """
    current_settings = get_settings()
    hf_token = current_settings.HUGGINGFACE_API_KEY
    hf_model = current_settings.HUGGINGFACE_MODEL
    length_cfg = LENGTH_CONFIGS.get(length, LENGTH_CONFIGS[SummaryLength.MEDIUM])

    # 1. Detect or assign target language
    if not language or language == "auto":
        detected_lang = detect_language(text)
    else:
        detected_lang = language.lower()
        if detected_lang not in ["en", "uz", "ru"]:
            detected_lang = detect_language(text)

    # Safe diagnostic logging
    logger.info(
        f"Free Multilingual AI Check -> Language: {detected_lang}, HF Token Present: {bool(hf_token)}, Model: {hf_model}"
    )

    summary_text = ""

    # For English text, optionally query Hugging Face Inference API if configured/available
    if detected_lang == "en":
        hf_url = f"https://api-inference.huggingface.co/models/{hf_model}"
        headers = {"Content-Type": "application/json"}
        if hf_token:
            headers["Authorization"] = f"Bearer {hf_token}"

        payload = {
            "inputs": text[:3500],
            "parameters": {
                "min_length": length_cfg["min_length"],
                "max_length": length_cfg["max_length"],
                "do_sample": False
            },
            "options": {"wait_for_model": True}
        }

        try:
            async with httpx.AsyncClient(timeout=18.0) as client:
                response = await client.post(hf_url, headers=headers, json=payload)
                if response.status_code == 200:
                    data = response.json()
                    if isinstance(data, list) and len(data) > 0 and "summary_text" in data[0]:
                        summary_text = data[0]["summary_text"].strip()
        except Exception:
            pass

    # For Uzbek, Russian, or fallback English
    if not summary_text:
        summary_text = generate_extractive_summary(text, length=length, lang=detected_lang)

    # Compute key points and keywords in the detected language
    key_points = extract_key_points(text, lang=detected_lang, top_n=3 if length == SummaryLength.SHORT else 4)
    keywords = extract_keywords(text, lang=detected_lang, top_n=6)

    return {
        "summary": summary_text,
        "key_points": key_points,
        "keywords": keywords,
        "detected_language": detected_lang,
    }
