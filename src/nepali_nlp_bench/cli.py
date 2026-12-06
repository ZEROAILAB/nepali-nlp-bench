"""Command-line interface for Nepali NLP Bench."""

import argparse
import json
import math
import sys

from .metrics import evaluate_corpus


def load_jsonl(path):
    references = []
    hypotheses = []

    with open(path, "r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    "Invalid JSON on line {}".format(line_number)
                ) from exc

            if not isinstance(record, dict):
                raise ValueError(
                    "Line {} must contain a JSON object".format(line_number)
                )

            reference = record.get("reference")
            hypothesis = record.get("hypothesis")

            if not isinstance(reference, str):
                raise ValueError(
                    "Line {} needs a string reference".format(line_number)
                )
            if not isinstance(hypothesis, str):
                raise ValueError(
                    "Line {} needs a string hypothesis".format(line_number)
                )

            references.append(reference)
            hypotheses.append(hypothesis)

    if not references:
        raise ValueError("Input file contains no evaluation records")

    return references, hypotheses


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Evaluate Nepali NLP model predictions."
    )
    parser.add_argument("input", help="Input JSONL dataset")
    parser.add_argument(
        "--output",
        help="Output JSON report path; defaults to stdout",
    )
    parser.add_argument(
        "--normalization",
        choices=["NFC", "NFD", "NFKC", "NFKD"],
        default="NFC",
    )

    args = parser.parse_args(argv)

    try:
        references, hypotheses = load_jsonl(args.input)
        report = evaluate_corpus(
            references,
            hypotheses,
            form=args.normalization,
        )

        # Strict JSON does not permit Infinity. Use null when a rate
        # has a zero-length reference denominator.
        for key, value in report.items():
            if isinstance(value, float) and not math.isfinite(value):
                report[key] = None

        report["protocol"] = {
            "normalization": args.normalization,
            "word_tokenization": "whitespace",
            "punctuation": "preserved",
            "cer_unit": "Unicode code points",
        }

        output = json.dumps(
            report,
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
        )

        if args.output:
            with open(args.output, "w", encoding="utf-8") as stream:
                stream.write(output + "\n")
            print("Report saved to {}".format(args.output))
        else:
            print(output)

        return 0

    except (OSError, ValueError, TypeError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
