"""German whole-cardinal Euro amounts: offline evidence and boundary controls."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location(
    "row_sources_german_money", Path(__file__).parents[1] / "scripts/check-row-sources.py")
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)
URL = "https://www.gesetze-im-internet.de/ao_1977/__378.html"
# Complete AO §378(2), retained in the admitted 30 November primary quotation.
FINE = ("Die Ordnungswidrigkeit kann mit einer Geldbuße bis zu "
        "fünfzigtausend Euro geahndet werden.")


def row(amount):
    return f"| Fine | EUR {amount:,} | {URL} |"


class GermanCardinalMoney(unittest.TestCase):
    def test_complete_retained_fine_clause_closes_only_its_literal_amount(self):
        self.assertEqual(rs.check_text(row(50_000), lambda _: FINE), (1, [], []))
        values = rs.page_values(FINE)
        for wrong in [5_000, 49_999, 50_001, 150_000, 500_000]:
            with self.subTest(wrong=wrong):
                self.assertFalse(rs.found(f"{wrong:,}", values))

    def test_general_cardinals_are_not_a_fifty_thousand_special_case(self):
        for word, amount in [
            ("ein", 1), ("eins", 1), ("zwei", 2), ("zehn", 10), ("elf", 11),
            ("zwölf", 12), ("sechzehn", 16), ("siebzehn", 17),
            ("einundzwanzig", 21), ("fünfundfünfzig", 55), ("neunundachtzig", 89),
            ("hundert", 100), ("hunderteins", 101), ("zweihundert", 200),
            ("neunhundertdreizehn", 913), ("tausend", 1_000),
            ("tausendeins", 1_001), ("eintausendzehn", 1_010),
            ("eintausendzweihundertvierunddreißig", 1_234),
            ("fünftausend", 5_000), ("fünfzigtausend", 50_000),
            ("einhundertfünfzigtausend", 150_000),
            ("neunhundertneunundneunzigtausendneunhundertneunundneunzig", 999_999),
        ]:
            with self.subTest(word=word):
                source = f"Die Grenze beträgt {word} Euro."
                self.assertEqual(rs.german_money_values(source), {amount})
                self.assertTrue(rs.found(f"${amount:,}", rs.page_values(source)))

    def test_currency_case_spacing_and_complete_independent_amounts(self):
        for source in ["FÜNFZIGTAUSEND EURO", "fünfzigtausend\nEuro", "fünfzigtausend\u00a0Euro",
                       "fünfzigtausend Euros", "EUR fünfzigtausend Euro", "€ fünfzigtausend Euro",
                       "einschließlich fünfzigtausend Euro"]:
            with self.subTest(source=source):
                self.assertTrue(rs.found("50,000", rs.page_values(source)))
        source = "Die Grenzen sind fünfzigtausend Euro und dreißig Euro; die Rate beträgt 5%."
        values = rs.page_values(source)
        for figure in ["50,000", "$30", "5%"]:
            self.assertTrue(rs.found(figure, values))

    def test_larger_compounds_never_supply_smaller_suffixes_or_coefficients(self):
        for source, wrong in [
            ("einhundertfünfzigtausend Euro", 50_000),
            ("fünfhunderttausend Euro", 50_000),
            ("fünfzigtausend Euro", 5_000),
            ("fünfzigtausend Euro", 50),
            ("eintausendzweihundertvierunddreißig Euro", 234),
        ]:
            with self.subTest(source=source, wrong=wrong):
                self.assertFalse(rs.found(f"${wrong:,}", rs.page_values(source)))

    def test_malformed_complete_number_runs_and_units_do_not_match(self):
        for source in [
            "einshundert Euro", "zwanzighundert Euro", "hunderttausendtausend Euro",
            "eintausendhunderttausend Euro", "einhundertnull Euro", "nullfünfzigtausend Euro",
            "fünfzig tausend Euro", "eins fünfzigtausend Euro", "ein und fünfzigtausend Euro",
            "ein, fünfzigtausend Euro", "eins. fünfzigtausend Euro", "eins Komma fünfzigtausend Euro",
            "eine Million fünfzigtausend Euro", "zwei Milliarden fünfzigtausend Euro",
            "eine Billion fünfzigtausend Euro", "eine Million Euro", "einmillion Euro",
            "zehnmillionen fünfzigtausend Euro", "tausendtausend fünfzigtausend Euro",
            "fünfzigtausendtausend fünfzigtausend Euro", "tausend" * 1000 + " fünfzigtausend Euro",
            "1 fünfzigtausend Euro", "1, fünfzigtausend Euro", "1e0 fünfzigtausend Euro",
            "1fünfzigtausend Euro", "xfünfzigtausend Euro", "ref.fünfzigtausend Euro",
            "fünfzig-tausend Euro", "fünfzigtausendEuro", "fünfzigtausend Euro_id",
            "fünfzigtausend Euro-extra", "fünfzigtausend Euro3", "fünfzigtausend Euro.50",
            "fünfzigtausend" * 1000 + " Euro",
        ]:
            with self.subTest(source=source[:80]):
                self.assertEqual(rs.german_money_values(source), set())

    def test_signed_ratio_percentage_and_identifier_contexts_are_rejected(self):
        for source in [
            "-fünfzigtausend Euro", "- fünfzigtausend Euro", "+ fünfzigtausend Euro",
            "− fünfzigtausend Euro", "– fünfzigtausend Euro", "minus fünfzigtausend Euro",
            "plus fünfzigtausend Euro", "negativen fünfzigtausend Euro", "minus EUR fünfzigtausend Euro",
            "1/ fünfzigtausend Euro", "eins ÷ fünfzigtausend Euro", "fünfzigtausend Euro/2",
            "fünfzigtausend Euro / zwei", "fünfzigtausend Euro%", "fünfzigtausend Euro Prozent",
            "fünfzigtausend Euro vom Hundert", "Artikel fünfzigtausend Euro", "§ fünfzigtausend Euro",
            "Formular: fünfzigtausend Euro", "USD fünfzigtausend Euro", "$ fünfzigtausend Euro",
            "GBP fünfzigtausend Euro", "£ fünfzigtausend Euro", "fünfzigtausend Dollar",
            "fünfzigtausend Prozent Euro", "fünfzigtausend Besucher",
        ]:
            with self.subTest(source=source):
                self.assertEqual(rs.german_money_values(source), set())

    def test_new_money_channel_never_proves_percentages_or_decimal_ratios(self):
        for source, money in [("fünfzig Euro", 50), ("fünfzigtausend Euro", 50_000)]:
            values = rs.page_values(source)
            self.assertTrue(rs.found(f"${money:,}", values))
            self.assertNotIn(money, values)
            self.assertNotIn(money, values.ratio_values)
            for percent in [f"{money}%", f"{money * 100}%"]:
                self.assertFalse(rs.found(percent, values))
            self.assertFalse(rs.found("0.02%", values))
        values = rs.page_values("fünfzig Euro; der Steuersatz beträgt 50%.")
        self.assertTrue(rs.found("50%", values))

    def test_fraction_denominators_and_calculated_caps_remain_misses(self):
        values = rs.page_values("ein Zehntausendstel des Einkommens; fünfzigtausend Euro")
        self.assertFalse(rs.found("10,000", values))
        self.assertFalse(rs.found("0.01%", values))
        self.assertFalse(rs.found("30,826", rs.page_values("124 800 Euro und 24,7 Prozent")))
        self.assertFalse(rs.found("61,652", rs.page_values("124 800 Euro und 24,7 Prozent")))

    def test_other_language_and_existing_german_million_semantics_are_unchanged(self):
        for source, figure in [
            ("cincuenta mil euros", "50,000"), ("fifteen million euros", "15,000,000"),
            ("12,5 Millionen Euro", "12,500,000"), ("one-half of taxable income", "50%"),
        ]:
            with self.subTest(source=source):
                self.assertTrue(rs.found(figure, rs.page_values(source)))
        self.assertFalse(rs.found("5,000,000", rs.page_values("12,5 Millionen Euro")))

    def test_missing_source_and_independent_unreadable_rows_stay_failures(self):
        n, misses, unreadable = rs.check_text(row(50_000), lambda _: None)
        self.assertEqual((n, misses, len(unreadable)), (1, [], 1))
        second = "https://tax.example.gov/held"
        text = row(50_000) + f"\n| Other rate | 5% | {second} |"
        n, misses, unreadable = rs.check_text(text, lambda url: FINE if url == URL else None)
        self.assertEqual((n, misses, len(unreadable)), (2, [], 1))


if __name__ == "__main__":
    unittest.main()
