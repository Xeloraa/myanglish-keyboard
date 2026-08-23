from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.pii import find_priming
from myanglishnorm.tasks import CATEGORIES, load_task_bank

BANK = ROOT / "collection" / "tasks" / "task_bank.json"
APP_JS = ROOT / "collection" / "static" / "app.js"


class TaskBankTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tasks = load_task_bank(BANK)

    def test_all_minimum_categories_present(self) -> None:
        have = {task.category for task in self.tasks}
        self.assertTrue(CATEGORIES.issubset(have) or CATEGORIES == have)
        missing = CATEGORIES - have
        self.assertFalse(missing, missing)

    def test_both_task_types_exist(self) -> None:
        types = {task.task_type for task in self.tasks}
        self.assertIn("prompted_natural_typing", types)
        self.assertIn("free_natural_input", types)

    def test_no_romanization_in_public_payloads(self) -> None:
        for task in self.tasks:
            public = task.public_dict()
            blob = str(public).lower()
            self.assertFalse(find_priming(blob), task.task_id)
            self.assertNotIn("mingalarpar", blob)
            self.assertNotIn("expected_myanglish", public)

    def test_prompted_has_burmese_target_only(self) -> None:
        prompted = [t for t in self.tasks if t.task_type == "prompted_natural_typing"]
        self.assertGreaterEqual(len(prompted), 20)
        for task in prompted:
            self.assertTrue(task.target_burmese)
            self.assertFalse(task.scenario_en)

    def test_app_js_has_no_engine_or_example_spelling(self) -> None:
        text = APP_JS.read_text(encoding="utf-8").lower()
        self.assertNotIn("myanglishengine", text)
        self.assertNotIn("suggest(", text)
        self.assertNotIn("mingalarpar", text)


if __name__ == "__main__":
    unittest.main()
