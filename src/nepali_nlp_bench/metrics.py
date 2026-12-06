"""Reproducible NLP evaluation metrics."""

from .text import normalize_text


def levenshtein_distance(reference, hypothesis):
    """Calculate minimum insertions, deletions and substitutions."""
    if len(reference) < len(hypothesis):
        reference, hypothesis = hypothesis, reference

    previous = list(range(len(hypothesis) + 1))

    for i, ref_item in enumerate(reference, start=1):
        current = [i]

        for j, hyp_item in enumerate(hypothesis, start=1):
            insertion = current[j - 1] + 1
            deletion = previous[j] + 1
            substitution = previous[j - 1] + (
                ref_item != hyp_item
            )

            current.append(min(insertion, deletion, substitution))

        previous = current

    return previous[-1]


def _validate_pair(reference, hypothesis):
    if not isinstance(reference, str):
        raise TypeError("reference must be a string")
    if not isinstance(hypothesis, str):
        raise TypeError("hypothesis must be a string")


def _error_rate(errors, reference_units, hypothesis_units):
    """Return error rate, defining empty-reference behavior explicitly."""
    if reference_units == 0:
        return 0.0 if hypothesis_units == 0 else float("inf")

    return errors / reference_units


def character_error_rate(reference, hypothesis, form="NFC"):
    """Calculate CER using Unicode code points after normalization.

    CER = edit distance / reference character count.

    If both strings are empty, returns 0.
    If only the reference is empty, returns infinity.
    """
    _validate_pair(reference, hypothesis)

    reference = normalize_text(reference, form)
    hypothesis = normalize_text(hypothesis, form)

    errors = levenshtein_distance(reference, hypothesis)

    return _error_rate(errors, len(reference), len(hypothesis))


def word_error_rate(reference, hypothesis, form="NFC"):
    """Calculate WER using whitespace-separated tokens.

    Punctuation remains attached to tokens.
    Multiple whitespace characters act as one separator.
    """
    _validate_pair(reference, hypothesis)

    reference = normalize_text(reference, form).split()
    hypothesis = normalize_text(hypothesis, form).split()

    errors = levenshtein_distance(reference, hypothesis)

    return _error_rate(errors, len(reference), len(hypothesis))


def exact_match(reference, hypothesis, form="NFC"):
    """Check whether normalized reference and hypothesis are identical."""
    _validate_pair(reference, hypothesis)

    return (
        normalize_text(reference, form)
        == normalize_text(hypothesis, form)
    )


def evaluate_corpus(references, hypotheses, form="NFC"):
    """Calculate aggregate CER, WER and exact-match accuracy.

    Corpus rates aggregate edit counts and reference lengths, rather
    than taking an unweighted average of individual sentence rates.
    """
    if len(references) != len(hypotheses):
        raise ValueError("References and hypotheses must have equal length")

    if not references:
        raise ValueError("Evaluation corpus cannot be empty")

    total_char_errors = 0
    total_reference_chars = 0
    total_hypothesis_chars = 0

    total_word_errors = 0
    total_reference_words = 0
    total_hypothesis_words = 0

    exact_matches = 0

    for reference, hypothesis in zip(references, hypotheses):
        _validate_pair(reference, hypothesis)

        ref = normalize_text(reference, form)
        hyp = normalize_text(hypothesis, form)

        total_char_errors += levenshtein_distance(ref, hyp)
        total_reference_chars += len(ref)
        total_hypothesis_chars += len(hyp)

        ref_words = ref.split()
        hyp_words = hyp.split()

        total_word_errors += levenshtein_distance(ref_words, hyp_words)
        total_reference_words += len(ref_words)
        total_hypothesis_words += len(hyp_words)

        if ref == hyp:
            exact_matches += 1

    count = len(references)

    return {
        "samples": count,
        "corpus_cer": _error_rate(
            total_char_errors,
            total_reference_chars,
            total_hypothesis_chars,
        ),
        "corpus_wer": _error_rate(
            total_word_errors,
            total_reference_words,
            total_hypothesis_words,
        ),
        "exact_match_accuracy": exact_matches / count,
    }
