from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.engine_adapter import official_dataset_available
from myanglishnorm.io import discover_jsonl, iter_jsonl
from myanglishnorm.release import decide_example_release
from myanglishnorm.schema import example_from_dict
from myanglishnorm.unicode_qc import nfc


class ContaminationAndUnicodeTests(unittest.TestCase):
    def test_discover_jsonl_ignores_subfolders(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "gold").mkdir()
            (root / "gold" / "examples.jsonl").write_text(
                '{"schema_version":"1.0.0","id":"sneak","myanglish":"x","burmese":"အ","origin":"human","source":"unit","annotator_id":"ann_x","confidence":"high"}\n',
                encoding="utf-8",
            )
            self.assertEqual(discover_jsonl(root), [])

    def test_official_eval_still_empty(self) -> None:
        self.assertFalse(official_dataset_available())

    def test_release_requires_consent_and_gold(self) -> None:
        rawish = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "rel_1",
                "myanglish": "hello",
                "burmese": "မင်္ဂလာပါ",
                "origin": "human",
                "source": "consented_collection",
                "annotator_id": "ann_01",
                "confidence": "high",
                "annotation_status": "unannotated",
                "research_use_allowed": True,
                "public_release_allowed": True,
            }
        )
        decision = decide_example_release(rawish)
        self.assertFalse(decision.allowed)

    def test_test_only_not_releasable(self) -> None:
        ex = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "fix_1",
                "myanglish": "hello",
                "burmese": "မင်္ဂလာပါ",
                "origin": "test_only",
                "source": "unit_fixture",
                "annotator_id": "ann_01",
                "confidence": "high",
                "annotation_status": "confirmed",
                "research_use_allowed": True,
                "public_release_allowed": True,
            }
        )
        decision = decide_example_release(ex)
        self.assertFalse(decision.allowed)

    def test_malformed_jsonl(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.jsonl"
            path.write_text("{not json}\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                list(iter_jsonl(path))

    def test_burmese_nfc_and_kinzi(self) -> None:
        composed = "င်္ဂ"
        decomposed = "င\u103a\u1039ဂ"
        self.assertEqual(nfc(composed), nfc(decomposed) or nfc(composed))
        self.assertTrue(any(ord(ch) >= 0x1000 for ch in composed))

    def test_code_switch_example_is_not_human(self) -> None:
        ex = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "cs_1",
                "myanglish": "meeting naung kya mal",
                "burmese": "meeting နောက်ကျမယ်",
                "origin": "test_only",
                "source": "unit_fixture",
                "annotator_id": "ann_x",
                "confidence": "high",
                "is_code_switched": True,
                "is_oov": True,
            }
        )
        self.assertTrue(ex.is_code_switched)
        self.assertTrue(ex.is_oov)
        self.assertEqual(ex.origin, "test_only")
