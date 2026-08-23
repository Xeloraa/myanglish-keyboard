from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "collection") not in sys.path:
    sys.path.insert(0, str(ROOT / "collection"))

import server  # noqa: E402
from myanglishnorm.collection_schema import CollectionError  # noqa: E402


class CollectionAppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        store = Path(self.tmp.name) / "submissions.jsonl"
        self.app = server.CollectionApp(
            {
                "mode": "development",
                "minimum_participant_age": 18,
                "collection_batch": "b_fixture",
                "session_task_counts": {
                    "prompted_natural_typing": 2,
                    "free_natural_input": 1,
                },
            },
            store_path=store,
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_development_writes_test_only_not_human(self) -> None:
        started = self.app.start_session({})
        self.app.save_consent(
            {
                "session_id": started["session_id"],
                "participation": True,
                "research_use": True,
                "public_release": False,
                "publication_examples": False,
                "age_attested": True,
            }
        )
        task_id = self.app.sessions[started["session_id"]]["assigned"][0]
        task = self.app.tasks_by_id[task_id]
        payload = {
            "session_id": started["session_id"],
            "task_id": task_id,
            "raw_myanglish": "typed by fixture only",
            "intended_burmese": ["dummy"] if task.task_type == "free_natural_input" else [],
        }
        self.app.submit(payload)
        rec = self.app.store.records()[0]
        self.assertEqual(rec.origin, "test_only")
        self.assertEqual(rec.environment, "development")
        self.assertEqual(rec.raw_myanglish, "typed by fixture only")

    def test_rejects_submit_before_consent(self) -> None:
        started = self.app.start_session({})
        task_id = self.app.sessions[started["session_id"]]["assigned"][0]
        with self.assertRaises(CollectionError):
            self.app.submit(
                {
                    "session_id": started["session_id"],
                    "task_id": task_id,
                    "raw_myanglish": "nope",
                }
            )

    def test_rejects_duplicate_task(self) -> None:
        started = self.app.start_session({"participant_id": "p_customid01"})
        self.assertEqual(started["participant_id"], "p_customid01")
        self.app.save_consent(
            {
                "session_id": started["session_id"],
                "participation": True,
                "research_use": True,
                "public_release": False,
                "publication_examples": False,
                "age_attested": True,
            }
        )
        task_id = next(
            tid
            for tid in self.app.sessions[started["session_id"]]["assigned"]
            if self.app.tasks_by_id[tid].task_type == "prompted_natural_typing"
        )
        payload = {
            "session_id": started["session_id"],
            "task_id": task_id,
            "raw_myanglish": "once",
        }
        self.app.submit(payload)
        with self.assertRaises(CollectionError):
            self.app.submit(payload)

    def test_dashboard_empty_message_via_missing_store(self) -> None:
        from myanglishnorm.dashboard import stats_to_public_dict, summarize

        payload = stats_to_public_dict(summarize([]))
        self.assertEqual(payload["total_submissions"], 0)
        self.assertNotIn("accuracy", str(payload).lower())


class EngineIsolationTests(unittest.TestCase):
    def test_collection_modules_do_not_import_engine(self) -> None:
        forbidden = ("MyanglishEngine", "suggest(", "com.myanglish.keyboard.engine")
        paths = [
            ROOT / "collection" / "server.py",
            ROOT / "collection" / "static" / "app.js",
            ROOT / "myanglishnorm" / "collection_schema.py",
            ROOT / "myanglishnorm" / "tasks.py",
        ]
        for path in paths:
            text = path.read_text(encoding="utf-8")
            for token in forbidden:
                self.assertNotIn(token, text, path.name)


if __name__ == "__main__":
    unittest.main()
