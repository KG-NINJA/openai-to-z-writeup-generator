import json
import unittest
from pathlib import Path

from report_generator import render


class TestRender(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent
        self.data = json.loads((root / "results.json").read_text(encoding="utf-8"))
        self.template = (root / "template.md").read_text(encoding="utf-8")

    def test_example(self):
        first = self.data["locations"][0]
        self.assertIn(f"Coordinates: {first['lat']}, {first['lon']}", render(self.data, self.template))

    def test_zero_candidates(self):
        text = render(dict(self.data, candidate_count=0, locations=[]), self.template)
        self.assertIn("No candidate sites", text)
        self.assertNotIn("undocumented land use", text)
        self.assertIn("Coordinates: not provided", text)

    def test_locations_withheld(self):
        text = render(dict(self.data, locations=[]), self.template)
        self.assertIn("Coordinates: not provided", text)
        self.assertNotIn("No candidate sites", text)

    def test_inconsistent_input(self):
        for count in (False, -1, 0, 1.5):
            with self.assertRaises(ValueError):
                render(dict(self.data, candidate_count=count), self.template)
