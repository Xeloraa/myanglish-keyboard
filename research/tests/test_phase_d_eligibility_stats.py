from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.baselines import dictionary_only, edit_distance, neural_interface, transliteration_table
from myanglishnorm.eligibility import eligible_for_diagnostic, eligible_for_official_test, eligible_for_train
from myanglishnorm.metrics import Prediction, evaluate, mean_reciprocal_rank
from myanglishnorm.quality import quality_from_examples
from myanglishnorm.schema import example_from_dict
from myanglishnorm.stats import INSUFFICIENT, bootstrap_mean_ci, paired_wins


def _ex(**kwargs):
    row = {
        "schema_version": "1.0.0",
        "id": "e1",
        "myanglish": "mingalar par",
        "burmese": "မင်္ဂလာပါ",
        "origin": "human",
        "source": "consented_collection",
        "annotator_id": "ann_01",
        "confidence": "high",
        "annotation_status": "confirmed",
        "pipeline_status": "gold",
        "research_use_allowed": True,
        "participant_id": "p_aaaaaaa1",
        "session_id": "s_aaaaaaa1",
    }
    row.update(kwargs)
    return example_from_dict(row)


class EligibilityStatsTests(unittest.TestCase):
    def test_multi_reference_official(self) -> None:
        ex = _ex(
            references=[
                {"burmese": "မင်္ဂလာပါ", "is_primary": True},
                {"burmese": "မင်္ဂလာပါရှင်", "is_primary": False},
            ],
            ambiguity_class="multi_reference",
            is_ambiguous=True,
        )
        self.assertTrue(eligible_for_official_test(ex))
        self.assertTrue(eligible_for_train(ex))

    def test_ambiguous_and_unresolved_not_official(self) -> None:
        amb = _ex(annotation_status="ambiguous", ambiguity_class="ambiguous", is_ambiguous=True)
        un = _ex(annotation_status="unresolved", ambiguity_class="unresolved", pipeline_status="unresolved")
        self.assertFalse(eligible_for_official_test(amb))
        self.assertTrue(eligible_for_train(amb))
        self.assertFalse(eligible_for_official_test(un))
        self.assertTrue(eligible_for_diagnostic(un))

    def test_rejected_and_test_only_excluded(self) -> None:
        bad = _ex(annotation_status="rejected", pipeline_status="rejected")
        self.assertFalse(eligible_for_train(bad))
        fixture = _ex(origin="test_only")
        self.assertFalse(eligible_for_official_test(fixture))

    def test_quality_one_human_row(self) -> None:
        report = quality_from_examples([_ex()])
        self.assertEqual(report["total_rows"], 1)
        self.assertEqual(report["unique_participants"], 1)

    def test_quality_ignores_fixtures(self) -> None:
        report = quality_from_examples([_ex(origin="test_only")])
        self.assertEqual(report["status"], "NO HUMAN DATA AVAILABLE")

    def test_bootstrap_insufficient(self) -> None:
        self.assertIsNone(bootstrap_mean_ci([1.0, 0.0, 1.0]))
        self.assertIsNone(paired_wins([True, False], [False, True]))
        self.assertIn("INSUFFICIENT", INSUFFICIENT)

    def test_mrr_and_multi_ref_em(self) -> None:
        self.assertEqual(mean_reciprocal_rank(["x", "မင်္ဂလာပါ"], ["မင်္ဂလာပါ"]), 0.5)
        examples = [_ex(id="a")]
        report = evaluate(examples, {"a": Prediction("a", ["မြန်မာ", "မင်္ဂလာပါ"])})
        self.assertEqual(report.exact_match_at_1, 0.0)
        self.assertEqual(report.exact_match_at_3, 1.0)
        self.assertGreater(report.mrr, 0)
        self.assertEqual(report.ranking_failure_rate, 1.0)
        self.assertEqual(report.lexicon_failure_rate, 0.0)

    def test_unavailable_baselines(self) -> None:
        examples = [_ex(origin="test_only")]
        self.assertFalse(dictionary_only(examples, {}).available)
        self.assertFalse(edit_distance(examples, []).available)
        self.assertFalse(neural_interface(examples, None).available)
        self.assertFalse(transliteration_table(examples, None).available)
        self.assertNotEqual(dictionary_only(examples, {}).reason, "0")
