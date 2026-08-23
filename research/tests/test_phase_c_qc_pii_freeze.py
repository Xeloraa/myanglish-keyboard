from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.collection_schema import collection_record_from_dict
from myanglishnorm.freeze import FreezeError, freeze_dataset, verify_freeze
from myanglishnorm.pii import scan_text
from myanglishnorm.qc import qc_collection, qc_examples
from myanglishnorm.schema import example_from_dict
from myanglishnorm.unicode_qc import nfc, zawgyi_hint
from tests.fixtures_collection import record_dict


def gold_example(**overrides):
    row = {
        "schema_version": "1.0.0",
        "id": "mn_gold_001",
        "myanglish": "sa pi lar",
        "references": [{"burmese": "စားပြီးလား", "is_primary": True}],
        "origin": "human",
        "source": "consented_collection",
        "annotator_id": "ann_01",
        "confidence": "high",
        "annotation_status": "confirmed",
        "pipeline_status": "gold",
        "research_use_allowed": True,
        "public_release_allowed": True,
        "participant_id": "p_fixture01aa",
        "session_id": "s_fixture01aa",
    }
    row.update(overrides)
    return example_from_dict(row)


class QcPiiFreezeTests(unittest.TestCase):
    def test_pii_pass_flag_fail(self) -> None:
        self.assertEqual(scan_text("sa pi lar").verdict, "PASS")
        self.assertEqual(scan_text("see you at the township office").verdict, "FLAG")
        self.assertEqual(scan_text("mail me at aung@example.com").verdict, "FAIL")
        self.assertEqual(scan_text("call 09123456789").verdict, "FAIL")

    def test_qc_flags_fixtures_and_dev(self) -> None:
        rec = collection_record_from_dict(record_dict())
        report = qc_collection([rec])
        codes = {item.code for item in report.issues}
        self.assertIn("non_human", codes)
        self.assertIn("environment", codes)
        self.assertIn("fixture", codes)

    def test_qc_gold_rejects_unannotated_and_test_only(self) -> None:
        bad = gold_example(origin="test_only", annotation_status="unannotated", pipeline_status="unannotated")
        report = qc_examples([bad], require_gold=True)
        self.assertGreater(report.fail_count, 0)

    def test_duplicate_detection(self) -> None:
        a = gold_example(id="mn_gold_001")
        b = gold_example(id="mn_gold_001", myanglish="other")
        report = qc_examples([a, b])
        self.assertTrue(any(item.code == "duplicate_id" for item in report.issues))

    def test_unicode_nfc_and_zawgyi_hint(self) -> None:
        text = "မင်္ဂလာပါ"
        self.assertEqual(nfc(text), text)
        self.assertFalse(zawgyi_hint(text))
        self.assertTrue(zawgyi_hint("\u1033"))

    def test_freeze_is_immutable(self) -> None:
        examples = [gold_example()]
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "0.1.0"
            freeze_dataset(examples, dest, version="0.1.0")
            self.assertTrue(verify_freeze(dest, examples))
            with self.assertRaises(FreezeError):
                freeze_dataset(examples, dest, version="0.1.0")

    def test_consent_missing_fails_qc_collection(self) -> None:
        rec = collection_record_from_dict(
            record_dict(
                origin="human",
                environment="production",
                source="consented_collection",
                consent={"research_use": False, "public_release": False},
            )
        )
        report = qc_collection([rec])
        self.assertTrue(any(item.code == "consent" for item in report.issues))

    def test_freeze_refuses_fixtures_and_empty(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "bad"
            with self.assertRaises(FreezeError):
                freeze_dataset([], dest, version="0.0.0")
            with self.assertRaises(FreezeError):
                freeze_dataset([gold_example(origin="test_only")], dest, version="0.0.0")

    def test_freeze_hash_is_reproducible(self) -> None:
        examples = [gold_example()]
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "0.1.0"
            b = Path(tmp) / "0.1.1"
            ma = freeze_dataset(examples, a, version="0.1.0")
            mb = freeze_dataset(examples, b, version="0.1.1")
            self.assertEqual(ma.content_sha256, mb.content_sha256)
            self.assertTrue(verify_freeze(a, examples))
            self.assertTrue(verify_freeze(b, examples))

    def test_unexpected_name_is_flag_not_silent(self) -> None:
        finding = scan_text("Aung Kyaw", field="speaker_name", names_unexpected=True)
        self.assertEqual(finding.verdict, "FLAG")
        self.assertIn("unexpected_name", finding.flags)

    def test_malformed_example(self) -> None:
        from myanglishnorm.schema import SchemaError

        with self.assertRaises(SchemaError):
            example_from_dict({"schema_version": "1.0.0", "id": "x"})
