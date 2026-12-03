"""The data-problems panel's dates: rebuilt from the export, and present for each passed-close-date and after-export deal."""
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import held_detail  # noqa: E402


class HeldDetail(unittest.TestCase):
    def test_saved_file_matches_a_rebuild(self):
        saved = json.loads((ROOT / "site" / "data" / "held_detail.json").read_text())
        self.assertEqual(saved, held_detail.build(ROOT / "sample" / "scored"))

    def test_each_dated_reason_has_its_date(self):
        week = json.loads((ROOT / "site" / "data" / "week.json").read_text())
        saved = json.loads((ROOT / "site" / "data" / "held_detail.json").read_text())["deals"]
        for r in week["held_out"]["rows"]:
            if r["rule"] in ("H4", "H14"):
                self.assertIn(r["id"], saved, r["id"])


if __name__ == "__main__":
    unittest.main()
