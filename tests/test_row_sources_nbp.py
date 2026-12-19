"""NBP EUR/date evidence: admitted quotation, synthetic transports, no network.

The 120-byte literal is retained evidence, not a historical wire-size assertion.
All mutated JSON/statuses below are clearly synthetic negative controls.
"""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest import mock


spec = importlib.util.spec_from_file_location(
    "row_sources_nbp", Path(__file__).parents[1] / "scripts/check-row-sources.py")
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)
URL = "https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json"
LAW = "https://api.sejm.gov.pl/eli/acts/DU/2025/843/text.pdf"
QUOTE = ('{"table":"A","currency":"euro","code":"EUR","rates":'
         '[{"no":"190/A/NBP/2025","effectiveDate":"2025-10-01","mid":4.2586}]}')


def row(value="4.2586", url=URL, label="NBP EUR/PLN mid rate"):
    return f"| {label} | {value} | 2025-10-01 | {url} |"


def response(raw=QUOTE, status=200, returncode=0):
    if isinstance(raw, str):
        raw = raw.encode()
    return SimpleNamespace(stdout=raw + f"\n{status}".encode(), returncode=returncode)


class NBPEvidence(unittest.TestCase):
    def setUp(self):
        rs._cache.clear()

    def fetch(self, raw=QUOTE, url=URL):
        with mock.patch.object(rs.subprocess, "run", return_value=response(raw)) as run:
            text = rs.fetch(url)
            self.assertEqual(run.call_count, 1)
            self.assertEqual(run.call_args.args[0][-1], url)
            self.assertNotIn("-sL", run.call_args.args[0])
            return text

    def test_complete_short_original_matches_only_actual_mid(self):
        self.assertEqual(len(QUOTE.encode()), 120)
        text = self.fetch()
        self.assertIsNotNone(text)
        self.assertIn("4.2586", text)
        self.assertNotIn("190", text)
        self.assertEqual(rs.check_text(row(), lambda _: text), (1, [], []))
        for value in ["4.2585", "4.2587", "4.25860001", "4.25859999", "2025.10"]:
            with self.subTest(value=value):
                n, misses, unreadable = rs.check_text(row(value), lambda _: text)
                self.assertEqual((n, [m[0] for m in misses], unreadable),
                                 (1, [value], []))
        for metadata in ["190%", "2,025", "$1", "425.86%"]:
            self.assertFalse(rs.found(metadata, rs.page_values(text)))

    def test_only_bounded_official_fx_row_extracts_plain_decimal(self):
        self.assertEqual(rs.figures(row()), ["4.2586"])
        self.assertEqual(rs.figures(row(label="NBP EUR/PLN exchange rate")), ["4.2586"])
        for url in ["https://example.invalid/rate", URL.replace("api.nbp.pl", "api.nbp.pl.evil")]:
            self.assertEqual(rs.figures(row(url=url)), [])
        for label in ["Date", "Article 4.2586", "PLN amount", "EUR/USD rate", "NBP EUR/PLN rate 2025"]:
            self.assertEqual(rs.figures(row(label=label)), [])
        self.assertEqual(rs.figures(row(label="Rate", value="17%; 2,000; Article 27; 2025-10-01; 4.2586")),
                         ["17%", "2,000"])

    def test_malformed_fx_is_a_whole_failed_operand_not_a_prefix(self):
        text = self.fetch()
        for value in ["4.2586.1", "4.2586,0", "4.2586suffix", "4.2586%", "4,2586",
                      "4.2586e0", "+4.2586", "-4.2586", "04.2586", "4.2586 7", "0.0000", ""]:
            with self.subTest(value=value):
                n, misses, unreadable = rs.check_text(row(value), lambda _: text)
                self.assertEqual(n, 1)
                self.assertTrue(misses)
                self.assertEqual(unreadable, [])

    def test_complete_precision_is_preserved(self):
        text = self.fetch(QUOTE.replace("4.2586", "4.25860001"))
        self.assertEqual(rs.check_text(row("4.25860001"), lambda _: text), (1, [], []))
        self.assertTrue(rs.check_text(row(), lambda _: text)[1])

    def test_mismatched_or_incomplete_identity_fails_closed(self):
        mutations = [
            lambda d: d.update(table="B"), lambda d: d.update(currency="dollar"),
            lambda d: d.update(code="USD"), lambda d: d.update(challenge="verify browser"),
            lambda d: d.pop("currency"), lambda d: d.update(rates=[]),
            lambda d: d["rates"].append(d["rates"][0].copy()),
            lambda d: d["rates"][0].update(effectiveDate="2025-10-02"),
            lambda d: d["rates"][0].update(no="190/B/NBP/2025"),
            lambda d: d["rates"][0].update(no="190/A/NBP/2024"),
            lambda d: d["rates"][0].update(no="000/A/NBP/2025"),
            lambda d: d["rates"][0].update(mid=True),
            lambda d: d["rates"][0].update(mid="4.2586"),
            lambda d: d["rates"][0].update(mid=0),
            lambda d: d["rates"][0].update(mid=-4.2586),
            lambda d: d["rates"][0].pop("effectiveDate"),
            lambda d: d["rates"][0].update(ask=4.2586),
        ]
        for change in mutations:
            d = json.loads(QUOTE)
            change(d)
            rs._cache.clear()
            with self.subTest(change=change):
                self.assertIsNone(self.fetch(json.dumps(d)))
        rs._cache.clear()
        self.assertIsNone(self.fetch(url=URL.replace("2025-10-01", "2025-10-02")))
        rs._cache.clear()
        self.assertIsNone(self.fetch(url=URL.replace("2025-10-01", "2025-02-30")))

    def test_duplicate_partial_nonjson_and_nonfinite_bodies_are_not_evidence(self):
        for raw in [QUOTE[:-1], QUOTE + " trailing", "[" + QUOTE + "]", "null",
                    '<html>Verify your browser 4.2586</html>' * 30,
                    QUOTE.replace('"table":"A"', '"table":"B","table":"A"'),
                    QUOTE.replace('"mid":4.2586', '"mid":9,"mid":4.2586'),
                    QUOTE.replace("4.2586", "NaN"), QUOTE.replace("4.2586", "Infinity"),
                    QUOTE.replace("4.2586", "1e9999"),
                    QUOTE.replace("4.2586", "1e999999999999999999999999"),
                    "[" * 1100 + "0" + "]" * 1100, b"\xff" + QUOTE.encode()]:
            rs._cache.clear()
            with self.subTest(raw=raw[:70]):
                self.assertIsNone(self.fetch(raw))

    def test_denial_redirect_and_transport_never_follow_or_retry(self):
        for status, returncode in [(403, 0), (429, 0), (500, 0), (302, 0),
                                   (201, 0), (204, 0), (206, 0), (200, 28)]:
            rs._cache.clear()
            with self.subTest(status=status, returncode=returncode), \
                    mock.patch.object(rs.subprocess, "run", return_value=response(status=status, returncode=returncode)) as run:
                self.assertIsNone(rs.fetch(URL))
                self.assertIsNone(rs.fetch(URL))
                self.assertEqual(run.call_count, 1)
                self.assertNotIn("-sL", run.call_args.args[0])
        rs._cache.clear()
        with mock.patch.object(rs.subprocess, "run", side_effect=OSError("synthetic transport failure")) as run:
            self.assertIsNone(rs.fetch(URL))
            self.assertIsNone(rs.fetch(URL))
            self.assertEqual(run.call_count, 1)

    def test_short_non_nbp_and_noncanonical_json_keep_generic_minimum(self):
        for url in ["https://tax.example.gov/source", URL.replace("/a/eur/", "/b/eur/"),
                    URL.replace("format=json", "format=xml")]:
            rs._cache.clear()
            with mock.patch.object(rs.subprocess, "run", return_value=response()) as run:
                self.assertIsNone(rs.fetch(url))
                self.assertEqual(run.call_count, 1)
        long_text = "Ordinary printed 17% text. " * 30
        with mock.patch.object(rs.subprocess, "run", return_value=response(long_text)):
            self.assertIn("17%", rs.fetch("https://tax.example.gov/long-source"))

    def test_all_literal_operands_survive_computed_product_rows(self):
        native = "nieprzekraczającej 2 000 000 euro; równowartość 200 000 euro."
        lines = [f"| Eligibility | EUR 2,000,000 | {LAW} |",
                 f"| Quarter | EUR 200,000 | {LAW} |", row(),
                 f"| Computed eligibility | 2,000,000 × 4.2586 = PLN 8,517,200 | {LAW} {URL} |",
                 f"| Computed quarterly | 200,000 × 4.2586 = PLN 851,720 | {LAW} {URL} |"]
        text = self.fetch()
        def evidence(url):
            return text if url == URL else native
        self.assertEqual(rs.check_text("\n".join(lines), evidence), (5, [], []))
        for index, old, wrong in [(0, "2,000,000", "2,000,001"),
                                  (1, "200,000", "200,001"), (2, "4.2586", "4.2587")]:
            changed = lines.copy()
            changed[index] = changed[index].replace(old, wrong)
            n, misses, unreadable = rs.check_text("\n".join(changed), evidence)
            self.assertEqual((n, [m[0] for m in misses], unreadable), (5, [wrong], []))
        n, misses, unreadable = rs.check_text("\n".join(lines), lambda u: None if u == URL else native)
        self.assertEqual((n, misses, len(unreadable)), (5, [], 1))


if __name__ == "__main__":
    unittest.main()
