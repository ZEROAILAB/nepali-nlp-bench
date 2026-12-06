"""Evaluation tools for Nepali natural language processing."""

from .metrics import (
    character_error_rate,
    word_error_rate,
    exact_match,
    evaluate_corpus,
    levenshtein_distance,
)
from .text import normalize_text

__version__ = "0.1.0"

__all__ = [
    "character_error_rate",
    "word_error_rate",
    "exact_match",
    "evaluate_corpus",
    "levenshtein_distance",
    "normalize_text",
]
