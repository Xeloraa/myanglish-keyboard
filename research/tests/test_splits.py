from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.io import load_examples
from myanglishnorm.splits import (
    group_blocked_split,
    seen_word_seen_spelling,
    seen_word_unseen_spelling,
    unseen_word_split,
)

FIXTURE = ROOT / "data" / "test_only" / "examples.jsonl"


class SplitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.examples = load_examples(FIXTURE)

    def test_unseen_word_has_no_lemma_overlap(self) -> None:
        split = unseen_word_split(self.examples, seed=13)
        train = {ex.lemma_key for ex in split.train + split.dev}
        test = {ex.lemma_key for ex in split.test}
        self.assertTrue(test)
        self.assertTrue(train.isdisjoint(test))

    def test_seen_word_unseen_spelling(self) -> None:
        split = seen_word_unseen_spelling(self.examples, seed=13)
        self.assertTrue(split.test)
        train_lemmas = {ex.lemma_key for ex in split.train}
        for example in split.test:
            self.assertIn(example.lemma_key, train_lemmas)
            train_spellings = {
                ex.spelling_key
                for ex in split.train
                if ex.lemma_key == example.lemma_key
            }
            self.assertNotIn(example.spelling_key, train_spellings)

    def test_seen_word_seen_spelling_reuses_pairs(self) -> None:
        split = seen_word_seen_spelling(self.examples, seed=13)
        train_pairs = {(ex.lemma_key, ex.spelling_key) for ex in split.train}
        self.assertTrue(split.test)
        self.assertTrue(
            any((ex.lemma_key, ex.spelling_key) in train_pairs for ex in split.test)
        )

    def test_annotator_grouping_blocks_leakage(self) -> None:
        split = group_blocked_split(self.examples, group_by="annotator", seed=7)
        train_ann = {ex.annotator_id for ex in split.train + split.dev}
        test_ann = {ex.annotator_id for ex in split.test}
        self.assertTrue(train_ann.isdisjoint(test_ann))

    def test_source_and_collection_grouping_exist(self) -> None:
        by_source = group_blocked_split(self.examples, group_by="source", seed=3)
        by_collection = group_blocked_split(self.examples, group_by="collection", seed=3)
        self.assertEqual(len(by_source.train) + len(by_source.dev) + len(by_source.test), len(self.examples))
        self.assertEqual(
            len(by_collection.train) + len(by_collection.dev) + len(by_collection.test),
            len(self.examples),
        )


if __name__ == "__main__":
    unittest.main()
