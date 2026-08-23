from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.collection_schema import CollectionError, consent_from_dict
from tests.fixtures_collection import consent_ok


class ConsentTests(unittest.TestCase):
    def test_valid_research_without_release(self) -> None:
        consent_from_dict(consent_ok())

    def test_public_release_requires_research_use(self) -> None:
        with self.assertRaises(CollectionError):
            consent_from_dict(consent_ok(research_use=False, public_release=True))

    def test_publication_requires_public_release(self) -> None:
        with self.assertRaises(CollectionError):
            consent_from_dict(consent_ok(public_release=False, publication_examples=True))

    def test_missing_participation(self) -> None:
        with self.assertRaises(CollectionError):
            consent_from_dict(consent_ok(participation=False))

    def test_missing_age_attestation(self) -> None:
        with self.assertRaises(CollectionError):
            consent_from_dict(consent_ok(age_attested=False))

    def test_minimum_age_below_13_rejected(self) -> None:
        with self.assertRaises(CollectionError):
            consent_from_dict(consent_ok(minimum_age_policy=12))


if __name__ == "__main__":
    unittest.main()
