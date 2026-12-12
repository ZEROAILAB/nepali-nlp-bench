<div align="center">

  <img src="https://raw.githubusercontent.com/ZEROAILAB/ZEROAILAB/main/zero-ai-lab.svg" alt="ZERO AI Lab" width="320"/>

  <h1>Nepali NLP Bench</h1>
  <p><strong>Reproducible evaluation tools for Nepali natural language processing.</strong></p>
  <p>
    <a href="https://github.com/ZEROAILAB"><img src="https://img.shields.io/badge/ZERO%20AI%20LAB-RESEARCH-0E7490?style=for-the-badge" alt="ZERO AI Lab"/></a>
    <img src="https://img.shields.io/badge/category-AI%20Evaluation-334155?style=for-the-badge" alt="AI Evaluation"/>
    <img src="https://img.shields.io/badge/status-early%20development-64748B?style=for-the-badge" alt="early development"/>
  </p>
  <p><a href="https://github.com/ZEROAILAB">Organization</a> · <a href="https://github.com/ZEROAILAB/nepali-nlp-bench">Repository</a></p>

</div>

---

Reproducible evaluation tools for Nepali natural language processing.

**Version:** 0.1.0  
**Status:** Early development  
**Maintained by:** ZERO AI Lab

## Features

- Character Error Rate (CER)
- Word Error Rate (WER)
- Exact-match accuracy
- Corpus-level aggregate evaluation
- Unicode normalization
- JSONL input and JSON reports
- Python API and command-line interface

## Installation

Clone and install:

    git clone https://github.com/ZEROAILAB/nepali-nlp-bench.git
    cd nepali-nlp-bench
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e .

## Command-line usage

Input files use JSON Lines. Each non-empty line must contain
a reference and a hypothesis:

    {"id":"sample-1","reference":"नेपाल राम्रो छ","hypothesis":"नेपाल राम्रो छ"}
    {"id":"sample-2","reference":"नमस्ते संसार","hypothesis":"नमस्ते दुनियाँ"}

Run:

    nepali-nlp-bench examples/smoke-test.jsonl

Save a report:

    nepali-nlp-bench examples/smoke-test.jsonl --output report.json

Choose another Unicode normalization form:

    nepali-nlp-bench examples/smoke-test.jsonl --normalization NFC

## Python API

    from nepali_nlp_bench import (
        character_error_rate,
        word_error_rate,
        exact_match,
        evaluate_corpus,
    )

    print(character_error_rate("नेपाल", "नेपल"))
    print(word_error_rate("म नेपाल जान्छु", "म भारत जान्छु"))
    print(exact_match("नेपाल", "नेपाल"))

    report = evaluate_corpus(
        ["नेपाल राम्रो छ", "नमस्ते संसार"],
        ["नेपाल राम्रो छ", "नमस्ते दुनियाँ"],
    )
    print(report)

## Metric definitions and protocol

**CER:** Levenshtein edit distance over Unicode code points divided
by the number of reference code points.

**WER:** Levenshtein edit distance over whitespace-separated tokens
divided by the number of reference tokens. Punctuation remains
attached to tokens.

**Exact match:** Fraction of samples whose normalized reference
and hypothesis strings are identical.

**Corpus scores:** Edit counts and reference lengths are aggregated
across the corpus before division. This is not an unweighted
average of individual sentence scores.

NFC normalization is the default. Punctuation and capitalization
are preserved. Whitespace is not collapsed for CER or exact match;
WER uses Python whitespace splitting.

When both reference and hypothesis are empty, the individual rate
is zero. When the reference is empty and the hypothesis is not,
the rate is infinite in the Python API. The CLI represents such
non-finite report values as JSON `null`.

## Important limitations

- CER counts Unicode code points, not grapheme clusters.
- WER tokenization is whitespace-based, not linguistic tokenization.
- Devanagari is used by several languages; script detection is not
  language identification.
- This project does not supply an official or validated Nepali
  benchmark dataset.
- The included smoke-test examples are demonstrations only and
  must not be used to claim model quality.
- Scores are comparable only when dataset versions, text
  normalization, tokenization and evaluation protocols match.

## Tests

    python -m unittest discover -s tests -v

## Dataset principles

Benchmark datasets should record their source, license, collection
method, language variety, consent conditions where applicable,
and train/development/test split.

Do not publish private conversations, personal information or
voice recordings without appropriate rights and informed consent.

See [metric methods and interpretation](docs/metric-methods.md) for the recurrence, complexity, corpus aggregation, and comparison checklist.

## Roadmap

- [x] CER, WER and exact match
- [x] Corpus aggregation
- [x] Unicode normalization
- [x] JSONL command-line evaluation
- [ ] Versioned Nepali benchmark datasets
- [ ] Language-variety and domain-specific evaluation
- [ ] Speech recognition benchmark protocol
- [ ] Translation and language-model task suites
- [ ] Grapheme-aware evaluation as an optional metric

## Contributing

Issues and pull requests are welcome. Please include tests,
reproduction steps and dataset provenance for new benchmark data.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. See [LICENSE](LICENSE).
