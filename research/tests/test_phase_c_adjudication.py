from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.adjudication import apply_adjudication
from myanglishnorm.annotation import AnnotationError, annotation_from_dict
from myanglishnorm.collection_schema import collection_record_from_dict
from myanglishnorm.export import apply_annotation
from tests.fixtures_collection import record_dict


def _ann(annotator: str, refs: list[str], **extra):
    payload = {
        "annotation_schema_version": "1.0.0",
        "id": "r_" + annotator.replace("_", "") + "xx",
        "raw_record_id": "r_fixture000001",
        "annotator_id": annotator,
        "annotation_status": "confirmed",
        "references": [{"burmese": item, "is_primary": i == 0} for i, item in enumerate(refs)],
        "round": extra.pop("round", "primary"),
    }
    payload.update(extra)
    return annotation_from_dict(payload)


class AdjudicationTests(unittest.TestCase):
    def test_select_a_records_provenance(self) -> None:
        a = _ann("ann_01aa", ["မင်္ဂလာပါ"])
        b = _ann("ann_02aa", ["မင်္ဂလာပါရှင်"], round="secondary")
        out = apply_adjudication(
            raw_record_id="r_fixture000001",
            primary=a,
            secondary=b,
            action="select_a",
            adjudicator_id="ann_99aa",
            notes="kept A",
        )
        self.assertEqual(out.adjudication_action, "select_a")
        self.assertEqual(out.selected_from, "a")
        self.assertEqual(out.adjudicator_id, "ann_99aa")
        self.assertEqual(out.pipeline_status, "adjudicated")
        self.assertEqual(out.target_references, ["မင်္ဂလာပါ"])
        self.assertEqual(a.target_references, ["မင်္ဂလာပါ"])
        self.assertEqual(b.target_references, ["မင်္ဂလာပါရှင်"])

    def test_preserve_multiple_references(self) -> None:
        a = _ann("ann_01aa", ["မင်္ဂလာပါ"])
        b = _ann("ann_02aa", ["မင်္ဂလာပါရှင်"], round="secondary")
        out = apply_adjudication(
            raw_record_id="r_fixture000001",
            primary=a,
            secondary=b,
            action="new_reference",
            adjudicator_id="ann_99aa",
            references=[
                {"burmese": "မင်္ဂလာပါ", "is_primary": True},
                {"burmese": "မင်္ဂလာပါရှင်", "is_primary": False},
            ],
        )
        self.assertEqual(len(out.target_references), 2)
        self.assertEqual(out.ambiguity_class, "multi_reference")
        self.assertEqual(out.selected_from, "new")

    def test_unresolved_and_reject(self) -> None:
        a = _ann("ann_01aa", ["စား"])
        b = _ann("ann_02aa", ["စာ"], round="secondary")
        unresolved = apply_adjudication(
            raw_record_id="r_fixture000001",
            primary=a,
            secondary=b,
            action="unresolved",
            adjudicator_id="ann_99aa",
        )
        self.assertEqual(unresolved.pipeline_status, "unresolved")
        rejected = apply_adjudication(
            raw_record_id="r_fixture000001",
            primary=a,
            secondary=b,
            action="reject",
            adjudicator_id="ann_99aa",
        )
        self.assertEqual(rejected.pipeline_status, "rejected")
        self.assertEqual(rejected.annotation_status, "rejected")

    def test_cannot_edit_raw_through_annotation(self) -> None:
        raw = collection_record_from_dict(record_dict())
        before = copy.deepcopy(raw.to_dict())
        overlay = _ann("ann_01aa", ["မင်္ဂလာပါ"])
        apply_annotation(raw, overlay)
        self.assertEqual(raw.to_dict(), before)
        self.assertEqual(raw.raw_myanglish, "hello there friend")

    def test_mismatched_ids_rejected(self) -> None:
        a = _ann("ann_01aa", ["မင်္ဂလာပါ"])
        b = _ann("ann_02aa", ["မင်္ဂလာပါ"], round="secondary")
        with self.assertRaises(AnnotationError):
            apply_adjudication(
                raw_record_id="r_other0000001",
                primary=a,
                secondary=b,
                action="select_a",
                adjudicator_id="ann_99aa",
            )
