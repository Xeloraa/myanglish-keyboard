from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.agreement import multi_reference_not_disagreement, pairwise_agreement, references_disagree
from myanglishnorm.annotation import annotation_from_dict
from myanglishnorm.phenomena import PhenomenonError
from myanglishnorm.sampling import SampledRow, SamplingConfig, select_double_annotation


def _ann(raw_id: str, annotator: str, refs: list[str], **extra):
    payload = {
        "annotation_schema_version": "1.0.0",
        "id": "r_" + annotator.replace("_", "") + "xx",
        "raw_record_id": raw_id,
        "annotator_id": annotator,
        "annotation_status": extra.pop("annotation_status", "confirmed"),
        "references": [{"burmese": item, "is_primary": i == 0} for i, item in enumerate(refs)],
        "round": extra.pop("round", "primary"),
    }
    payload.update(extra)
    return annotation_from_dict(payload)


class PhaseCAnnotationTests(unittest.TestCase):
    def test_multiple_references(self) -> None:
        rec = _ann("r_fixture000001", "ann_01aa", ["မင်္ဂလာပါ", "မင်္ဂလာပါရှင်"], ambiguity_class="multi_reference")
        self.assertEqual(len(rec.target_references), 2)
        self.assertTrue(multi_reference_not_disagreement(rec))

    def test_ambiguous_unresolved(self) -> None:
        rec = _ann(
            "r_fixture000001",
            "ann_01aa",
            ["စား", "စာ"],
            ambiguity_class="ambiguous",
            annotation_status="ambiguous",
        )
        self.assertEqual(rec.ambiguity_class, "ambiguous")

    def test_phenomena_other_requires_note(self) -> None:
        with self.assertRaises(PhenomenonError):
            _ann("r_fixture000001", "ann_01aa", ["မင်္ဂလာပါ"], phenomena=["unknown_other"])

    def test_code_switch_and_oov(self) -> None:
        rec = _ann(
            "r_fixture000001",
            "ann_01aa",
            ["meeting နောက်ကျမယ်"],
            is_code_switched=True,
            is_oov=True,
            phenomena=["english_code_switch"],
        )
        self.assertTrue(rec.is_oov)
        self.assertTrue(rec.is_code_switched)

    def test_sampling_deterministic(self) -> None:
        rows = [SampledRow(f"r_item{i:08d}", ambiguous=(i % 2 == 0), short=(i < 3)) for i in range(30)]
        a = select_double_annotation(rows, SamplingConfig(rate=0.1, seed=7))
        b = select_double_annotation(rows, SamplingConfig(rate=0.1, seed=7))
        c = select_double_annotation(rows, SamplingConfig(rate=0.1, seed=8))
        self.assertEqual(a, b)
        self.assertNotEqual(a, c)

    def test_sampling_independent_of_input_order(self) -> None:
        rows = [SampledRow(f"r_item{i:08d}") for i in range(15)]
        fwd = select_double_annotation(rows, SamplingConfig(rate=0.2, seed=3))
        rev = select_double_annotation(list(reversed(rows)), SamplingConfig(rate=0.2, seed=3))
        self.assertEqual(fwd, rev)

    def test_agreement_extended_and_disagreement(self) -> None:
        a = _ann("r_fixture000001", "ann_01aa", ["မင်္ဂလာပါ"], phenomena=["spacing_variation"])
        b = _ann("r_fixture000001", "ann_02aa", ["မင်္ဂလာပါ"], phenomena=["spacing_variation"])
        report = pairwise_agreement([a], [b])
        self.assertEqual(report.exact_set_agreement, 1.0)
        self.assertGreaterEqual(report.mean_char_similarity, 1.0)
        c = _ann("r_fixture000001", "ann_02aa", ["မင်္ဂလာပါလား"])
        self.assertTrue(references_disagree(a, c))

    def test_malformed_annotation(self) -> None:
        with self.assertRaises(Exception):
            annotation_from_dict({"annotation_schema_version": "1.0.0", "id": "bad"})

    def test_blind_second_sample_omits_references(self) -> None:
        import tempfile
        from pathlib import Path

        from myanglishnorm.io import write_jsonl
        from myanglishnorm.sampling import SampledRow, SamplingConfig, select_double_annotation

        rows = [SampledRow("r_item00000001"), SampledRow("r_item00000002")]
        chosen = select_double_annotation(rows, SamplingConfig(rate=1.0, seed=1))
        self.assertEqual(set(chosen), {"r_item00000001", "r_item00000002"})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "blind.jsonl"
            write_jsonl(
                path,
                (
                    {
                        "raw_record_id": item,
                        "raw_myanglish": "mingalar par",
                        "sampling_outcome": "sampled",
                        "round": "secondary",
                    }
                    for item in chosen
                ),
            )
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("references", text)
            self.assertNotIn("မင်္ဂလာပါ", text)
