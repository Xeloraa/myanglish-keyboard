from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.collection_schema import CollectionError, collection_record_from_dict
from myanglishnorm.ids import looks_identifying
from myanglishnorm.pii import PiiError
from tests.fixtures_collection import record_dict


class CollectionSchemaTests(unittest.TestCase):
    def test_preserves_raw_spacing_and_capitals(self) -> None:
        rec = collection_record_from_dict(
            record_dict(raw_myanglish="  SaP  LAR!!")
        )
        self.assertEqual(rec.raw_myanglish, "  SaP  LAR!!")

    def test_empty_response_rejected(self) -> None:
        with self.assertRaises(CollectionError):
            collection_record_from_dict(record_dict(raw_myanglish="   "))

    def test_free_task_requires_intended_burmese(self) -> None:
        with self.assertRaises(CollectionError):
            collection_record_from_dict(
                record_dict(
                    task_type="free_natural_input",
                    task_id="t_free_eaten",
                    intended_burmese=[],
                    target_burmese=[],
                )
            )

    def test_multiple_intended_references(self) -> None:
        rec = collection_record_from_dict(
            record_dict(
                task_type="free_natural_input",
                task_id="t_free_eaten",
                intended_burmese=["ထမင်းစားပြီးပြီလား", "ထမင်းစားပြီးလား"],
            )
        )
        self.assertEqual(len(rec.intended_burmese), 2)

    def test_code_switched_latin_and_burmese_allowed(self) -> None:
        rec = collection_record_from_dict(
            record_dict(raw_myanglish="meeting nout kya mal", task_id="t_code_meeting")
        )
        self.assertIn("meeting", rec.raw_myanglish)

    def test_identifying_participant_id_rejected(self) -> None:
        self.assertTrue(looks_identifying("Ada Lovelace"))
        with self.assertRaises(CollectionError):
            collection_record_from_dict(record_dict(participant_id="Ada Lovelace"))

    def test_email_in_production_human_rejected(self) -> None:
        with self.assertRaises(PiiError):
            collection_record_from_dict(
                record_dict(
                    origin="human",
                    environment="production",
                    raw_myanglish="email me at aung@example.com",
                )
            )

    def test_unsupported_schema_version(self) -> None:
        with self.assertRaises(CollectionError):
            collection_record_from_dict(record_dict(collection_schema_version="9.9.9"))

    def test_raw_must_stay_unannotated(self) -> None:
        with self.assertRaises(CollectionError):
            collection_record_from_dict(record_dict(annotation_status="confirmed"))

    def test_missing_provenance(self) -> None:
        with self.assertRaises(CollectionError):
            collection_record_from_dict(record_dict(source=""))

    def test_phase_a_examples_still_need_no_collection_fields(self) -> None:
        from myanglishnorm.schema import example_from_dict

        ex = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "compat",
                "myanglish": "myanmar",
                "burmese": "မြန်မာ",
                "origin": "test_only",
                "source": "unit",
                "annotator_id": "ann_x",
                "confidence": "high",
            }
        )
        self.assertEqual(ex.participant_id, "")
        self.assertEqual(ex.annotation_status, "")


if __name__ == "__main__":
    unittest.main()
