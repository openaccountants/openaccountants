"""Danish currency scaling, offline: admitted spellings and synthetic boundaries."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location(
    "row_sources_danish_money", Path(__file__).parents[1] / "scripts/check-row-sources.py")
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)
URL = "https://www.retsinformation.dk/eli/lta/2025/750"


def row(value):
    return f"| Threshold | DKK {value:,} | {URL} |"


class DanishMillionMoney(unittest.TestCase):
    def test_four_admitted_spellings_supply_full_amounts(self):
        for coefficient in [5, 50, 195, 391]:
            source = f"mindre end {coefficient} mio. kr."
            value = coefficient * 1_000_000
            with self.subTest(source=source):
                self.assertEqual(rs.check_text(row(value), lambda _: source), (1, [], []))
                for wrong in [value - 1, value + 1, value // 10, value * 10]:
                    self.assertFalse(rs.found(f"{wrong:,}", rs.page_values(source)))

    def test_scaled_coefficient_never_becomes_money_or_percentage(self):
        for coefficient in [5, 50, 195, 391]:
            values = rs.page_values(f"{coefficient} mio. kr.")
            for wrong in [f"${coefficient}", f"{coefficient}%", f"{coefficient * 100}%"]:
                self.assertFalse(rs.found(wrong, values), wrong)
        self.assertTrue(rs.found("5%", rs.page_values("5 mio. kr.; desuden 5 pct.")))

    def test_danish_grouping_and_decimal_comma_are_unambiguous(self):
        for source, value in [
            ("1,5 mio. kr.", 1_500_000), ("0,5 mio. kr.", 500_000),
            ("1.234 mio. kr.", 1_234_000_000), ("1.234,5 mio. kr.", 1_234_500_000),
            ("1 234,5 mio. kr.", 1_234_500_000), ("1\u00a0234,5 mio. kr.", 1_234_500_000),
            ("1\u202f234,5 mio. kr.", 1_234_500_000), ("1\u2009234,5 mio. kr.", 1_234_500_000),
            ("5,000 mio. kr.", 5_000_000), ("5.000 mio. kr.", 5_000_000_000),
            ("0,000001 mio. kr.", 1), ("DKK 5 mio. kr.", 5_000_000),
            ("5\nmio. kr.", 5_000_000), ("5 MIO. KR.", 5_000_000)]:
            with self.subTest(source=source):
                self.assertTrue(rs.found(f"${value}", rs.page_values(source)))
                if value >= 1_000:
                    self.assertEqual(rs.check_text(row(value), lambda _: source), (1, [], []))
        self.assertFalse(rs.found("5,000,000", rs.page_values("5.000 mio. kr.")))
        self.assertFalse(rs.found("5,000,000,000", rs.page_values("5,000 mio. kr.")))

    def test_malformed_complete_runs_do_not_supply_a_suffix_or_prefix(self):
        for source in [
            "-5 mio. kr.", "+5 mio. kr.", "−5 mio. kr.", "- 5 mio. kr.",
            "minus 5 mio. kr.", "plus 5 mio. kr.", "1- 5 mio. kr.", "1 . 5 mio. kr.",
            "1, 5 mio. kr.", "1 5 mio. kr.", "1,234.5 mio. kr.", "5.5 mio. kr.",
            "05 mio. kr.", "5, mio. kr.", "5. mio. kr.", "5,0,0 mio. kr.",
            "1.234 567 mio. kr.", "1 23 mio. kr.", "1\t234 mio. kr.",
            "1\n234 mio. kr.", "5% mio. kr.", "5/1 mio. kr.",
            "1 mia. 5 mio. kr.", "5 mio. mio. kr.", "5 mio. 50 kr.",
            "EUR 5 mio. kr.", "USD 5 mio. kr.", "$5 mio. kr.",
            "5 mio. kr.%", "5 mio. kr.3", "5 mio. kr.s", "x5 mio. kr.",
            "1e0 5 mio. kr."]:
            with self.subTest(source=source):
                self.assertFalse(rs.found("5,000,000", rs.page_values(source)))
                self.assertFalse(rs.found("1,234,000,000", rs.page_values(source)))

    def test_non_currency_and_other_scales_do_not_become_krone_millions(self):
        for source in ["5 mio. personer", "5 mio. EUR", "5 mio. USD", "5 mia. kr.",
                       "5 mio.", "5 kr.", "5 mio. kroner",
                       "5 mio. krone", "5mio. kr."]:
            with self.subTest(source=source):
                self.assertFalse(rs.found("5,000,000", rs.page_values(source)))
        # Existing English numeric-million handling is outside this change.
        self.assertEqual(rs.danish_money_values_and_text("5 million kr."),
                         (set(), "5 million kr."))
        self.assertTrue(rs.found("5,000,000", rs.page_values("5 million kr.")))

    def test_unrepresentable_precision_is_not_rounded_into_a_wrong_amount(self):
        for source in ["5,0000000000001 mio. kr.", "5,00000000000001 mio. kr.",
                       "9007199254,740993 mio. kr.", "9" * 5000 + " mio. kr."]:
            with self.subTest(source=source[:50]):
                values = rs.page_values(source)
                self.assertFalse(rs.found("5,000,000", values))
                self.assertFalse(rs.found("9,007,199,254,740,992", values))

    def test_rejected_run_does_not_hide_independent_money_and_rates(self):
        source = "1 5 mio. kr.; grænse 7 mio. kr.; rente 3,4 pct.; anden grænse 10.000 kr."
        values = rs.page_values(source)
        for expected in ["7,000,000", "3.4%", "10,000"]:
            self.assertTrue(rs.found(expected, values))
        for wrong in ["5,000,000", "$5", "700%"]:
            self.assertFalse(rs.found(wrong, values))

    def test_missing_source_still_fails_even_for_computed_rows(self):
        for text in [row(5_000_000), row(5_000_000).replace("Threshold", "Computed threshold")]:
            n, misses, unreadable = rs.check_text(text, lambda _: None)
            self.assertEqual((n, misses, len(unreadable)), (1, [], 1))


if __name__ == "__main__":
    unittest.main()
