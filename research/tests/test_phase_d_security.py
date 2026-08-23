from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "collection") not in sys.path:
    sys.path.insert(0, str(ROOT / "collection"))

import server  # noqa: E402
from myanglishnorm.launch_gate import LaunchBlocked
from myanglishnorm.schema import example_from_dict


class SecurityAndLaunchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.app = server.CollectionApp(
            {
                "mode": "development",
                "minimum_participant_age": 18,
                "collection_batch": "b_fixture",
                "session_task_counts": {"prompted_natural_typing": 1, "free_natural_input": 0},
                "researcher_token": "tok",
            },
            store_path=Path(self.tmp.name) / "submissions.jsonl",
        )
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.make_handler(self.app))
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()
        self.port = self.httpd.server_address[1]

    def tearDown(self) -> None:
        self.httpd.shutdown()
        self.tmp.cleanup()

    def _conn(self) -> HTTPConnection:
        return HTTPConnection("127.0.0.1", self.port, timeout=5)

    def test_production_launch_blocked(self) -> None:
        with self.assertRaises(LaunchBlocked):
            server.CollectionApp(
                {
                    "mode": "production",
                    "minimum_participant_age": 18,
                    "researcher_name": "[RESEARCHER NAME]",
                    "researcher_email": "[RESEARCH EMAIL]",
                    "institution": "[INSTITUTION]",
                    "ethics_launch_approved": False,
                    "collection_batch": "b_x",
                    "session_task_counts": {"prompted_natural_typing": 1, "free_natural_input": 0},
                },
                store_path=Path(self.tmp.name) / "prod.jsonl",
            )

    def test_path_traversal_and_jsonl_forbidden(self) -> None:
        conn = self._conn()
        conn.request("GET", "/../../collection/var/development/submissions.jsonl")
        resp = conn.getresponse()
        body = resp.read()
        self.assertIn(resp.status, {403, 404})
        self.assertNotIn(b"raw_myanglish", body)
        conn.close()

    def test_no_raw_data_route(self) -> None:
        conn = self._conn()
        conn.request("GET", "/api/raw")
        resp = conn.getresponse()
        resp.read()
        self.assertEqual(resp.status, 404)
        conn.close()

    def test_malformed_and_oversized_json(self) -> None:
        conn = self._conn()
        conn.request("POST", "/api/session", body="{not-json", headers={"Content-Type": "application/json"})
        resp = conn.getresponse()
        self.assertEqual(resp.status, 400)
        resp.read()
        conn.close()
        conn = self._conn()
        conn.request(
            "POST",
            "/api/session",
            body=b"x" * (server.MAX_BODY + 10),
            headers={"Content-Type": "application/json", "Content-Length": str(server.MAX_BODY + 10)},
        )
        resp = conn.getresponse()
        self.assertEqual(resp.status, 400)
        resp.read()
        conn.close()

    def test_admin_stats_do_not_include_answers_without_token(self) -> None:
        conn = self._conn()
        conn.request("GET", "/api/admin/stats")
        resp = conn.getresponse()
        body = resp.read()
        self.assertEqual(resp.status, 403)
        self.assertNotIn(b"raw_myanglish", body)
        conn.close()

    def test_synthetic_cannot_be_official_human(self) -> None:
        ex = example_from_dict(
            {
                "schema_version": "1.0.0",
                "id": "syn",
                "myanglish": "mingalarpar",
                "burmese": "မင်္ဂလာပါ",
                "origin": "synthetic",
                "source": "rule",
                "annotator_id": "ann_x",
                "confidence": "high",
                "annotation_status": "confirmed",
                "pipeline_status": "gold",
            }
        )
        from myanglishnorm.eligibility import eligible_for_official_test

        self.assertFalse(eligible_for_official_test(ex))
        from myanglishnorm.freeze import FreezeError, freeze_dataset

        with self.assertRaises(FreezeError):
            freeze_dataset([ex], Path(self.tmp.name) / "frozen", version="0.0.0")
