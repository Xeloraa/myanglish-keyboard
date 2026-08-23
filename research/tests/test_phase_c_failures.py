from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.failure_analysis import bucket_for, failures_to_public_dicts, analyze_failures
from myanglishnorm.metrics import Prediction
from myanglishnorm.schema import example_from_dict


def _ex(**kwargs):
    base = {
        "schema_version": "1.0.0",
        "id": "e1",
        "myanglish": "hello",
        "burmese": "မင်္ဂလာပါ",
        "origin": "test_only",
        "source": "unit",
        "annotator_id": "ann_x",
        "confidence": "high",
    }
    base.update(kwargs)
    return example_from_dict(base)


class FailureAnalysisTests(unittest.TestCase):
    def test_oov_vs_ranking(self) -> None:
        ex = _ex()
        self.assertEqual(bucket_for(ex, Prediction("e1", [])), "oov")
        self.assertEqual(bucket_for(ex, Prediction("e1", ["မြန်မာ", "မင်္ဂလာပါ"])), "correct_candidate_ranked_too_low")
        self.assertEqual(bucket_for(ex, Prediction("e1", ["မြန်မာ"])), "wrong_candidate")

    def test_public_output_has_no_participant(self) -> None:
        ex = _ex(participant_id="p_secret01aa")
        items = analyze_failures([ex], {"e1": Prediction("e1", [])})
        blob = str(failures_to_public_dicts(items))
        self.assertNotIn("p_secret01aa", blob)
        self.assertIn("oov", blob)
