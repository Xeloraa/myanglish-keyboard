from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.agreement import pairwise_agreement
from myanglishnorm.annotation import (
    AGREEMENT_UNAVAILABLE,
    annotation_from_dict,
    select_double_annotation_ids,
)
from myanglishnorm.export import apply_annotation, collection_to_unannotated_example
from myanglishnorm.collection_schema import collection_record_from_dict
from tests.fixtures_collection import record_dict


def _ann(raw_id: str, annotator: str, burmese: str, status: str = "confirmed") -> dict:
    return {
        "annotation_schema_version": "1.0.0",
        "id": "r_" + annotator.replace("_", "") + "xx",
        "raw_record_id": raw_id,
        "annotator_id": annotator,
        "annotation_status": status,
        "references": [{"burmese": burmese, "is_primary": True}],
        "round": "primary",
    }


class AgreementTests(unittest.TestCase):
    def test_jaccard_and_exact_set(self) -> None:
        a = annotation_from_dict(_ann("r_fixture000001", "ann_01aa", "မင်္ဂလာပါ"))
        b = annotation_from_dict(_ann("r_fixture000001", "ann_02aa", "မင်္ဂလာပါ"))
        report = pairwise_agreement([a], [b])
        self.assertEqual(report.exact_set_agreement, 1.0)
        self.assertEqual(report.mean_jaccard, 1.0)

    def test_disagreement(self) -> None:
        a = annotation_from_dict(_ann("r_fixture000001", "ann_01aa", "မင်္ဂလာပါ"))
        b = annotation_from_dict(_ann("r_fixture000001", "ann_02aa", "မင်္ဂလာပါလား"))
        report = pairwise_agreement([a], [b])
        self.assertEqual(report.exact_set_agreement, 0.0)
        self.assertLess(report.mean_jaccard, 1.0)

    def test_empty_prints_gate_via_script(self) -> None:
        script = ROOT / "scripts" / "compute_agreement.py"
        completed = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(ROOT.parent),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout.strip(), AGREEMENT_UNAVAILABLE)

    def test_double_annotation_rate(self) -> None:
        ids = [f"r_item{i:08d}" for i in range(20)]
        chosen = select_double_annotation_ids(ids, 0.1, seed=1)
        self.assertEqual(len(chosen), 2)

    def test_export_does_not_mark_gold(self) -> None:
        rec = collection_record_from_dict(record_dict())
        example = collection_to_unannotated_example(rec)
        self.assertEqual(example.annotation_status, "unannotated")
        gold = apply_annotation(
            rec,
            annotation_from_dict(_ann(rec.id, "ann_01aa", "မင်္ဂလာပါ")),
        )
        self.assertEqual(gold.annotation_status, "confirmed")
        self.assertEqual(gold.myanglish, rec.raw_myanglish)


if __name__ == "__main__":
    unittest.main()
