from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.pipeline import AuditEvent, AuditLog, PipelineError, can_transition, now_utc, transition


class PipelineTests(unittest.TestCase):
    def test_allowed_forward(self) -> None:
        self.assertTrue(can_transition("unannotated", "primary_annotated"))
        self.assertTrue(can_transition("primary_annotated", "second_annotated", sampling_outcome="sampled"))
        self.assertTrue(can_transition("primary_annotated", "gold", sampling_outcome="not_sampled"))
        self.assertTrue(can_transition("disagreement", "adjudicated"))
        self.assertTrue(can_transition("adjudicated", "gold"))

    def test_cannot_skip_to_gold(self) -> None:
        self.assertFalse(can_transition("unannotated", "gold"))
        with self.assertRaises(PipelineError):
            transition("unannotated", "gold", actor="ann_01", reason="skip")

    def test_sampled_cannot_jump_to_gold(self) -> None:
        self.assertFalse(can_transition("primary_annotated", "gold", sampling_outcome="sampled"))

    def test_unsampled_cannot_open_second(self) -> None:
        self.assertFalse(can_transition("primary_annotated", "second_annotated", sampling_outcome="not_sampled"))

    def test_gold_is_terminal(self) -> None:
        self.assertFalse(can_transition("gold", "primary_annotated"))
        with self.assertRaises(PipelineError):
            transition("gold", "primary_annotated", actor="ann_01", reason="rewrite")

    def test_rejected_is_terminal(self) -> None:
        self.assertFalse(can_transition("rejected", "gold"))

    def test_audit_log_appends(self) -> None:
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as tmp:
            log = AuditLog(Path(tmp) / "audit.jsonl")
            log.append(
                AuditEvent(
                    raw_record_id="r_fixture000001",
                    from_status="unannotated",
                    to_status="primary_annotated",
                    actor="ann_01aa",
                    reason="primary",
                    timestamp=now_utc(),
                )
            )
            text = (Path(tmp) / "audit.jsonl").read_text(encoding="utf-8")
            self.assertIn("primary_annotated", text)
            self.assertIn("r_fixture000001", text)
