from enum import Enum


class SummaryLength(str, Enum):
    """
    Summary depth levels.
    """
    SHORT = "short"       # ~50 words / 1-2 sentences
    MEDIUM = "medium"     # ~150 words / 1-2 paragraphs
    DETAILED = "detailed" # ~300 words / comprehensive analysis
