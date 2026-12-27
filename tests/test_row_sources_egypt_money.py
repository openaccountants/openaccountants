"""Egyptian tax authority whole-pound thresholds and evidence boundaries."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "row_sources_egypt_money", Path(__file__).parents[1] / "scripts/check-row-sources.py")
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)
LAW = "https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf"
FINE = "https://eta.gov.eg/sites/default/files/2026-05/law_no.211-2020.pdf"


def check(cell, source, url=LAW):
    return rs.check_text(f"| Threshold | {cell} | {url} |", lambda _: source)


class EgyptianMoney(unittest.TestCase):
    def test_income_bands(self):
        for clause, value in [
            ("عن خمسمائة ألف جنيه .", "500,000"),
            ("السنوي مليوني جنيه ويقل عن ثلاثة ملايين جنيه .", "2,000,000 to under EGP 3,000,000"),
            ("السنوى ثلاثة\nملايين جنيه ويقل عن عشرة ملايين جنيه .", "3,000,000 to under EGP 10,000,000"),
            ("السنوى عشرة ملايين جنيه ولا يجاوز عشرين مليون جنيه .", "10,000,000 to EGP 20,000,000"),
        ]:
            with self.subTest(clause=clause):
                self.assertEqual(check("EGP " + value, clause), (1, [], []))

    def test_fine_and_construct_duals(self):
        for dual in ("مليونى", "مليوني"):
            source = f"لا تقل عن خَمْسِـينَ أﻟﻒ جنيه ولا تجاوز {dual} جنيه ."
            self.assertEqual(check("EGP 50,000 to 2,000,000", source, FINE), (1, [], []))
            self.assertEqual(rs.eta_pounds(source), {50_000, 2_000_000})
        self.assertEqual(rs.eta_pounds("عن ألفي جنيه"), {2_000})

    def test_no_partial_or_damaged_amounts(self):
        for source in ["عن عشرين ألف", "عن ألف جنيه", "عن عشرين ألف دولار",
                       "عن خمسين ألف جنيه ونصف", "عن خمسين ألف جنيه إسترليني",
                       "عن مائة وخمسين ألف جنيه", "عن مليون و خمسين ألف جنيه",
                       "عن - خمسين ألف جنيه", "عن 2 / خمسين ألف جنيه",
                       "عن خ�مسين ألف جنيه", "عن خمسة مليون جنيه", "عن عشرين ملايين جنيه",
                       "عن خمسين ألف جنيه، وخمسة قروش", "عن خمسين ألف جنيه.50",
                       "عن خمسين ألف جنيه.إسترليني", "عن خمسين ألف جنيه. وخمسة قروش",
                       "عن خمسين ألف جنيه%", "عن خمسين ألف جنيه لكل مائة"]:
            with self.subTest(source=source):
                self.assertFalse(rs.eta_pounds(source))

    def test_exact_unit_host_and_row(self):
        text = "عن خمسين ألف جنيه"
        for cell in ["EGP 51,000", "USD 50,000", "$50,000", "50,000", "EGP 50000%",
                     "EGP 50,000%", "EGP 50,000 %", "EGP 50,000k", "EGP 50,000 million",
                     "EGP 50,000.000000000000000001", "EGP 50,000.01", "EGP 5,000", "EGP 5000000%"]:
            with self.subTest(cell=cell):
                self.assertEqual(len(check(cell, text)[1]), 1)
        for url in ["https://eta.gov.eg.invalid/test", "https://other.invalid/eta.gov.eg/"]:
            self.assertEqual(len(check("EGP 50,000", text, url)[1]), 1)
        self.assertEqual(len(check("EGP 50,000", None)[2]), 1)
        rows = f"| First | EGP 50,000 | {LAW} |\n| Second | EGP 50,000 | {FINE} |"
        result = rs.check_text(rows, lambda url: text if url == LAW else "عن مائة ألف جنيه")
        self.assertEqual([m[1] for m in result[1]], [[FINE]])

    def test_malformed_range_is_not_word_evidence(self):
        text = "عن خمسين ألف جنيه ولا تجاوز مليوني جنيه ."
        self.assertEqual(len(check("EGP 50,000 to 2,000,000%", text)[1]), 2)
        self.assertEqual(check("EGP 50,000 to 2,000,000 plus tax", text), (1, [], []))

    def test_rate_still_required(self):
        _, misses, _ = check("EGP 500,000 at 0.4%", "عن خمسمائة ألف جنيه")
        self.assertEqual([m[0] for m in misses], ["0.4%"])
