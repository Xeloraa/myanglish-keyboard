from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.io import load_examples
from myanglishnorm.schema import SchemaError, example_from_dict

FIXTURE = ROOT / "data" / "test_only" / "examples.jsonl"


class SchemaTests(unittest.TestCase):
    def test_fixtures_load(self) -> None:
        examples = load_examples(FIXTURE)
        self.assertGreaterEqual(len(examples), 5)
        self.assertTrue(all(ex.origin == "test_only" for ex in examples))
        multi = next(ex for ex in examples if ex.id == "test_ambiguous")
        self.assertGreaterEqual(len(multi.references), 2)
        self.assertTrue(multi.is_ambiguous)

    def test_burmese_alias(self) -> None:
        example = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "alias_1",
                "myanglish": "myanmar",
                "burmese": "မြန်မာ",
                "origin": "test_only",
                "source": "unit",
                "annotator_id": "ann_x",
                "confidence": "high",
            }
        )
        self.assertEqual(example.gold_strings, ["မြန်မာ"])

    def test_rejects_unknown_origin(self) -> None:
        with self.assertRaises(SchemaError):
            example_from_dict(
                {
                    "schema_version": "1.0.0",
                    "id": "bad",
                    "myanglish": "x",
                    "burmese": "ယ",
                    "origin": "real_human_i_promise",
                    "source": "unit",
                    "annotator_id": "ann_x",
                    "confidence": "high",
                }
            )

    def test_rejects_empty_myanglish(self) -> None:
        with self.assertRaises(SchemaError):
            example_from_dict(
                {
                    "schema_version": "1.0.0",
                    "id": "bad",
                    "myanglish": "  ",
                    "burmese": "ယ",
                    "origin": "test_only",
                    "source": "unit",
                    "annotator_id": "ann_x",
                    "confidence": "high",
                }
            )


if __name__ == "__main__":
    unittest.main()
