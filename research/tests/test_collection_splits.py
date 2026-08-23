from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.schema import example_from_dict
from myanglishnorm.splits import group_blocked_split


def _ex(ex_id: str, participant: str, session: str, source: str, myanglish: str, burmese: str):
    return example_from_dict(
        {
            "schema_version": "1.0.0",
            "id": ex_id,
            "myanglish": myanglish,
            "burmese": burmese,
            "origin": "test_only",
            "source": source,
            "annotator_id": "ann_x",
            "confidence": "high",
            "participant_id": participant,
            "session_id": session,
            "speaker_id": participant,
        }
    )


class CollectionSplitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.examples = [
            _ex("a1", "p_aaaaaaa1", "s_aaaaaaa1", "src_a", "aaa", "အ"),
            _ex("a2", "p_aaaaaaa1", "s_aaaaaaa1", "src_a", "aab", "အအ"),
            _ex("b1", "p_bbbbbbb2", "s_bbbbbbb2", "src_b", "bbb", "ဗ"),
            _ex("b2", "p_bbbbbbb2", "s_bbbbbbb2", "src_b", "bbc", "ဗဗ"),
            _ex("c1", "p_ccccccc3", "s_ccccccc3", "src_c", "ccc", "စ"),
            _ex("c2", "p_ccccccc3", "s_ccccccc3", "src_c", "ccd", "စစ"),
        ]

    def test_participant_disjoint(self) -> None:
        split = group_blocked_split(self.examples, group_by="participant", seed=4)
        train = {ex.participant_id for ex in split.train + split.dev}
        test = {ex.participant_id for ex in split.test}
        self.assertTrue(test)
        self.assertTrue(train.isdisjoint(test))

    def test_session_disjoint(self) -> None:
        split = group_blocked_split(self.examples, group_by="session", seed=4)
        train = {ex.session_id for ex in split.train + split.dev}
        test = {ex.session_id for ex in split.test}
        self.assertTrue(train.isdisjoint(test))

    def test_source_disjoint(self) -> None:
        split = group_blocked_split(self.examples, group_by="source", seed=4)
        train = {ex.source for ex in split.train + split.dev}
        test = {ex.source for ex in split.test}
        self.assertTrue(train.isdisjoint(test))


if __name__ == "__main__":
    unittest.main()
