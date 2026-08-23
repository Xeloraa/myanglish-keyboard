from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.collection_schema import collection_record_from_dict
from myanglishnorm.store import CollectionStore, ImmutabilityError, snapshot_copy
from tests.fixtures_collection import record_dict


class StoreTests(unittest.TestCase):
    def test_append_only_rejects_duplicate_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "raw.jsonl"
            store = CollectionStore(path)
            rec = collection_record_from_dict(record_dict())
            store.append_record(rec)
            with self.assertRaises(ImmutabilityError):
                store.append_record(rec)

    def test_snapshot_refuses_collision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "a.jsonl"
            dest = Path(tmp) / "b.jsonl"
            store = CollectionStore(src)
            store.append_record(collection_record_from_dict(record_dict()))
            snapshot_copy(src, dest)
            with self.assertRaises(ImmutabilityError):
                snapshot_copy(src, dest)


if __name__ == "__main__":
    unittest.main()
