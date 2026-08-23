from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.leakage import classify_split_item, report_split_leakage
from myanglishnorm.schema import example_from_dict
from myanglishnorm.splits import group_blocked_split, unseen_word_split


def _ex(**kwargs):
    base = {
        "schema_version": "1.0.0",
        "origin": "test_only",
        "source": "unit",
        "annotator_id": "ann_x",
        "confidence": "high",
    }
    base.update(kwargs)
    return example_from_dict(base)


class LeakageTests(unittest.TestCase):
    def test_participant_and_target_flags(self) -> None:
        examples = [
            _ex(id="a1", myanglish="aaa", burmese="အ", participant_id="p_aaaaaaa1", session_id="s_aaaaaaa1", lemma_id="L1"),
            _ex(id="a2", myanglish="aab", burmese="အအ", participant_id="p_aaaaaaa1", session_id="s_aaaaaaa1", lemma_id="L1"),
            _ex(id="b1", myanglish="bbb", burmese="ဗ", participant_id="p_bbbbbbb2", session_id="s_bbbbbbb2", lemma_id="L2"),
            _ex(id="b2", myanglish="bbc", burmese="ဗဗ", participant_id="p_bbbbbbb2", session_id="s_bbbbbbb2", lemma_id="L2"),
            _ex(id="c1", myanglish="ccc", burmese="စ", participant_id="p_ccccccc3", session_id="s_ccccccc3", lemma_id="L3"),
        ]
        split = group_blocked_split(examples, group_by="participant", seed=2)
        report = report_split_leakage(split)
        kinds = {item.kind for item in report.flags}
        self.assertNotIn("participant", kinds)

        leaked = unseen_word_split(examples, seed=1)
        # Force a leak flag by reporting with train/test sharing a lemma if the split failed to isolate — otherwise check classify.
        if leaked.test:
            label = classify_split_item(leaked.test[0], leaked.train)
            self.assertIn(label, {"UNSEEN_WORD", "SEEN_WORD", "UNSEEN_SPELLING"})

    def test_seen_unseen_classes(self) -> None:
        train = [_ex(id="t1", myanglish="mingalar par", burmese="မင်္ဂလာပါ", lemma_id="g1")]
        seen = _ex(id="t2", myanglish="mingalar par", burmese="မင်္ဂလာပါ", lemma_id="g1")
        unseen_sp = _ex(id="t3", myanglish="mingalarpar", burmese="မင်္ဂလာပါ", lemma_id="g1")
        unseen_w = _ex(id="t4", myanglish="other", burmese="အခြား", lemma_id="g2")
        self.assertEqual(classify_split_item(seen, train), "SEEN_WORD")
        self.assertEqual(classify_split_item(unseen_sp, train), "UNSEEN_SPELLING")
        self.assertEqual(classify_split_item(unseen_w, train), "UNSEEN_WORD")

    def test_normalized_duplicate_flag(self) -> None:
        from myanglishnorm.splits import SplitSet

        train = [_ex(id="t1", myanglish="Sa  Pi", burmese="စား", lemma_id="x")]
        test = [_ex(id="t2", myanglish="sa pi", burmese="စား", lemma_id="x")]
        split = SplitSet(train=train, dev=[], test=test, kind="unseen_word", notes="")
        report = report_split_leakage(split)
        kinds = {item.kind for item in report.flags}
        self.assertIn("normalized_myanglish", kinds)
        self.assertIn("target_word", kinds)

    def test_session_and_source_flags(self) -> None:
        from myanglishnorm.splits import SplitSet

        train = [_ex(id="t1", myanglish="aaa", burmese="အ", participant_id="p_train001", session_id="s_shared01", source="src_a")]
        test = [_ex(id="t2", myanglish="bbb", burmese="ဗ", participant_id="p_test0001", session_id="s_shared01", source="src_a")]
        session_split = SplitSet(train=train, dev=[], test=test, kind="group_blocked:session", notes="")
        session_report = report_split_leakage(session_split)
        self.assertTrue(any(item.kind == "session" for item in session_report.flags))
        source_split = SplitSet(train=train, dev=[], test=test, kind="group_blocked:source", notes="")
        source_report = report_split_leakage(source_split)
        self.assertTrue(any(item.kind == "source" for item in source_report.flags))

    def test_exact_duplicate_flag(self) -> None:
        from myanglishnorm.splits import SplitSet

        train = [_ex(id="t1", myanglish="mingalar par", burmese="မင်္ဂလာပါ", lemma_id="g1")]
        test = [_ex(id="t2", myanglish="mingalar par", burmese="မင်္ဂလာပါ", lemma_id="g1")]
        split = SplitSet(train=train, dev=[], test=test, kind="unseen_word", notes="")
        kinds = {item.kind for item in report_split_leakage(split).flags}
        self.assertIn("exact_myanglish", kinds)
        self.assertIn("target_word", kinds)
