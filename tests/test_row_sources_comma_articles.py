"""Comma-joined statute article lists must not be parsed as amounts."""
import importlib.util
import os
import unittest

spec = importlib.util.spec_from_file_location(
    "row_sources",
    os.path.join(os.path.dirname(__file__), "..", "scripts", "check-row-sources.py"),
)
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)


class CommaJoinedArticlesTest(unittest.TestCase):
    def test_unspaced_article_lists_yield_no_false_figures(self):
        cases = [
            "| IPI | 10% | [RIPI arts.2–5,8–10,24,35,189–190,225–226](https://example.gov/ripi) |",
            "| IPI | 10% | [RIPI arts.2,8–10,24,35,189](https://example.gov/ripi) |",
            "| Rule | 5% | [art.12,345,678](https://example.gov/law) |",
            "| Rule | 5% | [articles 1,2,190,225](https://example.gov/law) |",
            "| Rule | 5% | [art.1–2,10–12(a),35,189–190](https://example.gov/law) |",
        ]
        for row in cases:
            with self.subTest(row=row):
                figs = rs.figures(row)
                self.assertNotIn("35,189", figs)
                self.assertNotIn("190,225", figs)
                self.assertNotIn("345,678", figs)
                self.assertEqual(len(figs), 1)
                self.assertTrue(figs[0].endswith("%"))

    def test_figures_following_article_citations_are_preserved(self):
        cases = [
            ("| Cap | $1,000 | [art. 5, $1,000](https://example.gov/law) |", ["$1,000", "$1,000"]),
            ("| Rate | 20% | [arts. 2, 20%](https://example.gov/law) |", ["20%", "20%"]),
            ("| Threshold | 1,234 | [art. 5, 1,234](https://example.gov/law) |", ["1,234", "1,234"]),
            ("| Mixed | 10% | [arts.2–5,8–10,24,35,189–190,225–226 (10%)](https://example.gov/law) |", ["10%", "10%"]),
        ]
        for row, expected in cases:
            with self.subTest(row=row):
                self.assertEqual(rs.figures(row), expected)

    def test_percentage_joined_without_space_is_not_swallowed(self):
        row = "| Rate | 15% | [art.10,15%](https://example.gov/law) |"
        self.assertIn("15%", rs.figures(row))
