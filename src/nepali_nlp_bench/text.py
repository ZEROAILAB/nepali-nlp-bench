"""Unicode text preparation utilities."""

import unicodedata


VALID_FORMS = {"NFC", "NFD", "NFKC", "NFKD"}


def normalize_text(text, form="NFC"):
    """Normalize Unicode text without removing punctuation or spaces."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    if form not in VALID_FORMS:
        raise ValueError("Invalid Unicode normalization form")

    return unicodedata.normalize(form, text)
