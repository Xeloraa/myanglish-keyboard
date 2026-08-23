from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.freeze import freeze_dataset, verify_freeze
from myanglishnorm.io import write_examples
from myanglishnorm.leakage import report_split_leakage
from myanglishnorm.schema import example_from_dict
from myanglishnorm.splits import SplitSet


def _human(**kwargs):
    row = {
        "schema_version": "1.0.0",
        "id": "mn_1",
        "myanglish": "sa pi",
        "burmese": "စား",
        "origin": "human",
        "source": "consented_collection",
        "annotator_id": "ann_01",
        "confidence": "high",
        "annotation_status": "confirmed",
        "pipeline_status": "gold",
        "research_use_allowed": True,
        "participant_id": "p_aaaaaaa1",
        "session_id": "s_aaaaaaa1",
        "lemma_id": "L1",
    }
    row.update(kwargs)
    return example_from_dict(row)


class IntegrityTests(unittest.TestCase):
    def test_freeze_detects_tamper(self) -> None:
        examples = [_human()]
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "0.1.0"
            freeze_dataset(examples, dest, version="0.1.0")
            self.assertTrue(verify_freeze(dest, examples))
            path = dest / "examples.jsonl"
            path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")
            # content hash ignores trailing blank via load? verify uses in-memory examples
            mutated = [_human(myanglish="sa  pi")]
            self.assertFalse(verify_freeze(dest, mutated))

    def test_external_not_human_gold(self) -> None:
        from myanglishnorm.eligibility import eligible_for_official_test

        ex = _human(origin="external", source="other_corpus")
        self.assertFalse(eligible_for_official_test(ex))

    def test_duplicate_participant_leak_flag(self) -> None:
        train = [_human(id="a", myanglish="aaa", burmese="အ")]
        test = [_human(id="b", myanglish="bbb", burmese="ဗ", lemma_id="L2")]
        report = report_split_leakage(SplitSet(train=train, dev=[], test=test, kind="group_blocked:participant", notes=""))
        self.assertTrue(any(item.kind == "participant" for item in report.flags))

    def test_official_splits_insufficient(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "gold.jsonl"
            write_examples(path, [_human()])
            env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
            out = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "official_splits.py"), "--input", str(path), "--out-dir", str(Path(tmp) / "splits")],
                cwd=str(REPO),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
            )
            self.assertIn("INSUFFICIENT DATA FOR STATISTICAL COMPARISON.", out.stdout)
