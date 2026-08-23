from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.collection_schema import collection_record_from_dict
from myanglishnorm.pii import PiiError
from myanglishnorm.release import (
    RELEASE_DENIED,
    assert_not_raw_in_release,
    decide_collection_release,
    decide_example_release,
    require_release_dir_clean,
)
from myanglishnorm.schema import example_from_dict
from tests.fixtures_collection import record_dict


class ReleaseTests(unittest.TestCase):
    def test_denies_without_public_consent(self) -> None:
        rec = collection_record_from_dict(
            record_dict(origin="human", environment="production")
        )
        decision = decide_collection_release(rec)
        self.assertFalse(decision.allowed)
        self.assertTrue(any("public_release" in item for item in decision.reasons))

    def test_denies_development_even_with_consent(self) -> None:
        rec = collection_record_from_dict(
            record_dict(consent={"public_release": True, "research_use": True})
        )
        decision = decide_collection_release(rec)
        self.assertFalse(decision.allowed)

    def test_allows_consented_production_human(self) -> None:
        rec = collection_record_from_dict(
            record_dict(
                origin="human",
                environment="production",
                consent={"public_release": True, "research_use": True},
            )
        )
        decision = decide_collection_release(rec)
        self.assertTrue(decision.allowed)
        assert decision.public_row is not None
        self.assertNotIn("participant_id", decision.public_row)
        self.assertNotIn("session_id", decision.public_row)

    def test_example_unannotated_not_released(self) -> None:
        ex = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "rel_ex",
                "myanglish": "hello",
                "burmese": "မင်္ဂလာပါ",
                "origin": "human",
                "source": "unit",
                "annotator_id": "ann_01",
                "confidence": "high",
                "annotation_status": "unannotated",
                "research_use_allowed": True,
                "public_release_allowed": True,
            }
        )
        self.assertFalse(decide_example_release(ex).allowed)

    def test_release_dir_rejects_raw_path(self) -> None:
        with self.assertRaises(Exception):
            require_release_dir_clean(["research/data/human/raw/x.jsonl"])

    def test_release_text_cannot_contain_ids(self) -> None:
        with self.assertRaises(PiiError):
            assert_not_raw_in_release('{"participant_id":"p_abc"}')
        self.assertIn("DENIED", RELEASE_DENIED)

    def test_external_origin_not_human_release(self) -> None:
        ex = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "ext",
                "myanglish": "hello",
                "burmese": "မင်္ဂလာပါ",
                "origin": "external",
                "source": "unit",
                "annotator_id": "ann_01",
                "confidence": "high",
                "annotation_status": "confirmed",
                "research_use_allowed": True,
                "public_release_allowed": True,
            }
        )
        self.assertFalse(decide_example_release(ex).allowed)


if __name__ == "__main__":
    unittest.main()
