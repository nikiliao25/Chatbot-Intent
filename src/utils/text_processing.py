"""
Text Processing Utilities
==========================
Functions for normalizing and cleaning user input text
before matching against intents and FAQ entries.
"""

import re
import string


def normalize_text(text: str) -> str:
    """
    Normalize text for matching purposes.

    Steps:
        1. Lowercase
        2. Strip leading/trailing whitespace
        3. Remove punctuation (except apostrophes in contractions)
        4. Collapse multiple spaces

    Args:
        text: Raw input text.

    Returns:
        Normalized text string.
    """
    if not text or not isinstance(text, str):
        return ""

    result = text.lower().strip()

    # Remove punctuation except apostrophes (for contractions)
    result = re.sub(r"[^\w\s']", "", result)

    # Collapse whitespace
    result = re.sub(r"\s+", " ", result)

    return result.strip()


def extract_keywords(text: str, min_length: int = 2) -> list[str]:
    """
    Extract meaningful keywords from text by removing
    common stop words and short tokens.

    Args:
        text: Input text (will be normalized first).
        min_length: Minimum word length to keep.

    Returns:
        List of keyword strings.
    """
    # Basic stop words (no external dependency needed)
    STOP_WORDS = {
        "a", "an", "the", "is", "it", "in", "on", "at", "to", "of",
        "and", "or", "but", "for", "with", "this", "that", "was", "are",
        "be", "been", "being", "have", "has", "had", "do", "does", "did",
        "will", "would", "could", "should", "may", "might", "can", "shall",
        "not", "no", "so", "if", "then", "than", "too", "very", "just",
        "about", "up", "out", "all", "its", "my", "your", "our", "we",
        "they", "them", "he", "she", "me", "i", "you", "what", "which",
        "who", "when", "where", "how", "why", "there", "here",
    }

    normalized = normalize_text(text)
    words = normalized.split()

    keywords = [
        w for w in words
        if len(w) >= min_length and w not in STOP_WORDS
    ]

    return keywords


def compute_overlap_score(text_a: str, text_b: str) -> float:
    """
    Compute a simple word-overlap similarity between two texts.
    Returns a value between 0.0 (no overlap) and 1.0 (identical keywords).

    Used as a quick pre-filter before more expensive TF-IDF matching.

    Args:
        text_a: First text string.
        text_b: Second text string.

    Returns:
        Overlap score (0.0–1.0).
    """
    words_a = set(normalize_text(text_a).split())
    words_b = set(normalize_text(text_b).split())

    if not words_a or not words_b:
        return 0.0

    intersection = words_a & words_b
    union = words_a | words_b

    return len(intersection) / len(union)  # Jaccard similarity
