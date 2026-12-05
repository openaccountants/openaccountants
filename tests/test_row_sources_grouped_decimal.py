"""Complete grouped-decimal row tokens; synthetic sources, no transport."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location(
    "row_sources_grouped_decimal",
    Path(__file__).parents[1] / "scripts/check-row-sources.py",
)
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)
URL = "https://tax.example.gov/rates"


def row(figure):
    return f"| Ceiling | {figure} | {URL} |"


class GroupedDecimalTokens(unittest.TestCase):
    def test_suffix_preserves_the_complete_decimal(self):
        for printed, expected in [
            ("1,088.8m", "1,088.8"),
            ("12,345.67million", "12,345.67"),
            ("1,234,567.89bn", "1,234,567.89"),
        ]:
            with self.subTest(printed=printed):
                self.assertEqual(rs.figures(row(printed)), [expected])

    def test_full_coefficient_matches_the_source(self):
        self.assertEqual(
            rs.check_text(row("DKK 1,088.8m"), lambda _: "1.088,8 kr."),
            (1, [], []),
        )
        # A million-denominated source cannot prove the unscaled coefficient.
        self.assertEqual(len(rs.check_text(
            row("DKK 1,088.8m"), lambda _: "1.088,8 mio. kr.")[1]), 1)

    def test_wrong_smaller_or_fractional_coefficient_misses(self):
        for source in ["1.088 mio. kr.", "1.088,7 mio. kr.", "10.888 mio. kr."]:
            with self.subTest(source=source):
                n, misses, unreadable = rs.check_text(row("1,088.8m"), lambda _: source)
                self.assertEqual((n, len(misses), unreadable), (1, 1, []))
                self.assertEqual(misses[0][0], "1,088.8")

    def test_unsuffixed_decimal_still_matches(self):
        self.assertEqual(rs.figures(row("1,088.8")), ["1,088.8"])
        self.assertEqual(
            rs.check_text(row("1,088.8"), lambda _: "1.088,8 kr."),
            (1, [], []),
        )
        self.assertEqual(len(rs.check_text(
            row("1,088.8"), lambda _: "1.088,8 mio. kr.")[1]), 1)

    def test_malformed_run_cannot_supply_a_prefix_or_suffix(self):
        for printed in ["9,1,088.8m", "1,088.8.2m", "1,088,80m",
                        "1234,567.8m", "1,088.8,0m"]:
            with self.subTest(printed=printed):
                self.assertEqual(rs.figures(row(printed)), [])

    def test_nearby_percent_integer_and_identifiers_keep_their_contract(self):
        self.assertEqual(
            rs.figures(row("Form 706; section 17; 1,088.8m; 22%; 2,000; plain 900")),
            ["1,088.8", "22%", "2,000"],
        )
        self.assertEqual(rs.figures(row("1,000. Then 2,000, and 3,000.5.")),
                         ["1,000", "2,000", "3,000.5"])

    def test_rejected_run_does_not_hide_an_independent_amount(self):
        self.assertEqual(rs.figures(row("1,088.8.2m; separate 2,000")), ["2,000"])


if __name__ == "__main__":
    unittest.main()
