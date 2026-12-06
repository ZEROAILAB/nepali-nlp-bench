import json
import os
import tempfile
import unittest

from nepali_nlp_bench.cli import load_jsonl, main


class TestCLI(unittest.TestCase):

    def test_load_jsonl(self):
        content = (
            '{"reference":"नेपाल","hypothesis":"नेपाल"}\n'
            '{"reference":"नमस्ते","hypothesis":"नमस्ते"}\n'
        )

        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".jsonl", delete=False
        ) as stream:
            stream.write(content)
            path = stream.name

        try:
            references, hypotheses = load_jsonl(path)
            self.assertEqual(references, ["नेपाल", "नमस्ते"])
            self.assertEqual(hypotheses, ["नेपाल", "नमस्ते"])
        finally:
            os.unlink(path)

    def test_cli_writes_json_report(self):
        content = (
            '{"reference":"नेपाल राम्रो छ","hypothesis":"नेपाल राम्रो छ"}\n'
            '{"reference":"नमस्ते","hypothesis":"नमस्ते"}\n'
        )

        with tempfile.TemporaryDirectory() as directory:
            input_path = os.path.join(directory, "input.jsonl")
            output_path = os.path.join(directory, "report.json")

            with open(input_path, "w", encoding="utf-8") as stream:
                stream.write(content)

            result = main([
                input_path,
                "--output", output_path,
            ])

            self.assertEqual(result, 0)

            with open(output_path, "r", encoding="utf-8") as stream:
                report = json.load(stream)

            self.assertEqual(report["samples"], 2)
            self.assertEqual(report["exact_match_accuracy"], 1.0)
            self.assertEqual(report["protocol"]["normalization"], "NFC")

    def test_rejects_empty_dataset(self):
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".jsonl", delete=False
        ) as stream:
            path = stream.name

        try:
            with self.assertRaises(ValueError):
                load_jsonl(path)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
