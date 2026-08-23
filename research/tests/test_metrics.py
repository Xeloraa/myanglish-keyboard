from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.failures import FailureKind, classify_failure
from myanglishnorm.metrics import (
    Prediction,
    character_error_rate,
    evaluate,
    exact_match_at_k,
    recall_at_k,
    word_error_rate,
)
from myanglishnorm.schema import example_from_dict


def _ex(example_id: str, myanglish: str, refs: list[str], ambiguous: bool = False):
    return example_from_dict(
        {
            "schema_version": "1.0.0",
            "id": example_id,
            "myanglish": myanglish,
            "references": [
                {"burmese": ref, "is_primary": i == 0, "confidence": "high"}
                for i, ref in enumerate(refs)
            ],
            "origin": "test_only",
            "source": "unit",
            "annotator_id": "ann_x",
            "confidence": "high",
            "is_ambiguous": ambiguous,
        }
    )


class MetricTests(unittest.TestCase):
    def test_exact_match_and_recall(self) -> None:
        cands = ["မင်္ဂလာပါ", "မြန်မာ"]
        gold = ["မင်္ဂလာပါ"]
        self.assertEqual(exact_match_at_k(cands, gold, 1), 1.0)
        self.assertEqual(exact_match_at_k(["မြန်မာ"], gold, 1), 0.0)
        self.assertEqual(exact_match_at_k(["မြန်မာ", "မင်္ဂလာပါ"], gold, 3), 1.0)
        self.assertAlmostEqual(recall_at_k(["မင်္ဂလာပါ"], ["မင်္ဂလာပါ", "စာ"], 1), 0.5)

    def test_cer_and_wer(self) -> None:
        self.assertEqual(character_error_rate("abc", "abc"), 0.0)
        self.assertAlmostEqual(character_error_rate("ab", "abc"), 1 / 3)
        self.assertEqual(word_error_rate("order food", "order food"), 0.0)
        self.assertAlmostEqual(word_error_rate("order rice", "order food"), 0.5)

    def test_failure_partition(self) -> None:
        gold = ["မင်္ဂလာပါ"]
        self.assertEqual(classify_failure([], gold), FailureKind.OOV_VOCABULARY)
        self.assertEqual(classify_failure(["မြန်မာ"], gold), FailureKind.CANDIDATE_GENERATION)
        self.assertEqual(
            classify_failure(["မြန်မာ", "မင်္ဂလာပါ"], gold),
            FailureKind.RANKING,
        )
        self.assertEqual(classify_failure(["မင်္ဂလာပါ"], gold), FailureKind.TOP1_SUCCESS)

    def test_evaluate_report(self) -> None:
        examples = [
            _ex("a", "mingalarpar", ["မင်္ဂလာပါ"]),
            _ex("b", "mystery", ["ပဟေဠိ"]),
            _ex("c", "sa", ["စား", "စာ"], ambiguous=True),
        ]
        preds = {
            "a": Prediction("a", ["မင်္ဂလာပါ", "မြန်မာ"]),
            "b": Prediction("b", []),
            "c": Prediction("c", ["စာ"]),
        }
        report = evaluate(examples, preds)
        self.assertEqual(report.n, 3)
        self.assertAlmostEqual(report.exact_match_at_1, 2 / 3)
        self.assertAlmostEqual(report.oov_rate, 1 / 3)
        self.assertEqual(report.ambiguous_count, 1)
        self.assertAlmostEqual(report.ambiguous_em_at_1 or 0.0, 1.0)


if __name__ == "__main__":
    unittest.main()
