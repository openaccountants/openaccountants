"""Synthetic journals and first-party bookkeeping docs retain tax-source boundaries."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import domains
import skill_checks

PATH = "skills/global/integrations/shopify-integration.md"
FM = {"domain": "bookkeeping", "checked_on": "2026-12-07",
      "jurisdiction": "GLOBAL", "type": "cross-country-method"}
SHOPIFY = "https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details"
STRIPE = "https://docs.stripe.com/payouts"


def table(header, rows, heading="Worked examples"):
    return ("## " + heading + "\n\n| " + " | ".join(header) + " |\n|"
            + "|".join("---" for _ in header) + "|\n"
            + "".join("| " + " | ".join(row) + " |\n" for row in rows))


def source(url, label="Provider documentation"):
    return ("## Sources\n\n| Source | URL | Read on |\n|---|---|---|\n"
            + "| " + label + " | " + url + " | 2026-12-07 |\n")


class JournalAmounts(unittest.TestCase):
    def journal(self, heading="Worked examples"):
        return table(["ID / accounting date", "Debit", "Credit", "Amount USD", "Posting owner"],
                     [["J-1 / 1 April", "Bank", "Clearing", "98", "New proposal"],
                      ["J-2 / 1 April", "Fees", "Clearing", "2", "New proposal"]], heading)

    def test_journal_amounts_are_not_rate_rows(self):
        text = self.journal()
        self.assertEqual(skill_checks.rates_row_counts(text)["total"], 0)
        self.assertEqual(skill_checks.check_rates_rows_sourced(PATH, text, FM), [])
        self.assertEqual(skill_checks.source_evidence_regressions("", text, PATH, FM), [])

    def test_debit_credit_amount_columns_are_also_journals(self):
        text = table(["Account", "Debit amount", "Credit amount"], [["Bank", "98", "0"]])
        self.assertEqual(skill_checks.check_rates_rows_sourced(PATH, text, FM), [])

    def test_percent_valued_amount_cell_still_needs_a_source(self):
        for amount in ["20%", "20 %", "20 percent"]:
            with self.subTest(amount=amount):
                text = table(["Debit", "Credit", "Amount USD"],
                             [["VAT expense", "VAT payable", amount]])
                self.assertEqual(skill_checks.rates_row_counts(text)["missing"], 1)
                self.assertTrue(skill_checks.check_rates_rows_sourced(PATH, text, FM))
                self.assertEqual(len(skill_checks.source_evidence_regressions("", text, PATH, FM)), 1)

    def test_per_cent_amount_cells_still_need_a_source(self):
        for amount in ["20 per cent", "20 per\u00a0cent"]:
            with self.subTest(amount=amount):
                text = table(["Debit", "Credit", "Amount USD"],
                             [["VAT expense", "VAT payable", amount]])
                self.assertEqual(skill_checks.rates_row_counts(text)["missing"], 1)
                self.assertTrue(skill_checks.check_rates_rows_sourced(PATH, text, FM))
                self.assertEqual(len(skill_checks.source_evidence_regressions("", text, PATH, FM)), 1)

    def test_source_linked_per_cent_amount_cells_are_checked_and_linked(self):
        for amount in ["20 per cent", "20 per\u00a0cent"]:
            with self.subTest(amount=amount):
                text = table(["Debit", "Credit", "Amount USD", "Source"],
                             [["VAT expense", "VAT payable", amount, "https://example.gov/rates"]])
                counts = skill_checks.rates_row_counts(text)
                self.assertEqual((counts["total"], counts["linked"]), (1, 1))
                self.assertEqual(skill_checks.check_rates_rows_sourced(PATH, text, FM), [])
                self.assertEqual(skill_checks.source_evidence_regressions("", text, PATH, FM), [])

    def test_per_cent_account_name_with_money_amount_is_a_journal(self):
        for account in ["Fees (2 per cent)", "Fees (2 per\u00a0cent)"]:
            with self.subTest(account=account):
                text = table(["Debit", "Credit", "Amount USD"],
                             [[account, "Clearing", "20.00"]])
                self.assertEqual(skill_checks.rates_row_counts(text)["total"], 0)
                self.assertEqual(skill_checks.check_rates_rows_sourced(PATH, text, FM), [])
                self.assertEqual(skill_checks.source_evidence_regressions("", text, PATH, FM), [])

    def test_source_linked_percent_amount_is_checked_and_linked(self):
        text = table(["Debit", "Credit", "Amount USD", "Source"],
                     [["VAT expense", "VAT payable", "20%", "https://example.gov/rates"]])
        counts = skill_checks.rates_row_counts(text)
        self.assertEqual((counts["total"], counts["linked"]), (1, 1))
        self.assertEqual(skill_checks.check_rates_rows_sourced(PATH, text, FM), [])

    def test_percentage_account_name_with_money_amount_is_a_journal(self):
        text = table(["Debit", "Credit", "Amount USD"],
                     [["Fees (2%)", "Clearing", "20.00"]])
        self.assertEqual(skill_checks.rates_row_counts(text)["total"], 0)
        self.assertEqual(skill_checks.check_rates_rows_sourced(PATH, text, FM), [])

    def test_journal_does_not_hide_a_separate_uncited_rate_table(self):
        text = self.journal() + table(["Item", "Rate"], [["VAT", "20%"]], "Tax parameters")
        self.assertEqual(skill_checks.rates_row_counts(text)["missing"], 1)
        self.assertTrue(skill_checks.check_rates_rows_sourced(PATH, text, FM))
        self.assertEqual(len(skill_checks.source_evidence_regressions("", text, PATH, FM)), 1)

    def test_explicit_rates_section_is_still_checked(self):
        text = self.journal("Rates, bands and thresholds")
        self.assertEqual(skill_checks.rates_row_counts(text)["missing"], 2)
        self.assertTrue(skill_checks.check_rates_rows_sourced(PATH, text, FM))

    def test_rate_or_threshold_columns_are_not_a_journal_exemption(self):
        for extra in ["Rate", "Tax rate", "Threshold", "Percentage", "%"]:
            with self.subTest(extra=extra):
                text = table(["Debit", "Credit", "Amount USD", extra], [["Bank", "Clearing", "98", "20"]])
                self.assertEqual(skill_checks.rates_row_counts(text)["missing"], 1)
                self.assertTrue(skill_checks.check_rates_rows_sourced(PATH, text, FM))

    def test_missing_credit_column_does_not_bypass_amount_source_check(self):
        text = table(["Item", "Debit", "Amount USD"], [["Charge", "Bank", "98"]])
        self.assertTrue(skill_checks.check_rates_rows_sourced(PATH, text, FM))

    def test_payment_card_columns_are_not_debit_credit_journals(self):
        text = table(["Debit card", "Credit card", "Amount"], [["1%", "2%", "100"]])
        self.assertTrue(skill_checks.check_rates_rows_sourced(PATH, text, FM))

    def test_quoted_and_unverified_actual_rates_remain_enforced(self):
        for item, link, passes in [("VAT", "https://example.gov/rates", True),
                                   ("VAT", "Unverified: blocked", False)]:
            with self.subTest(link=link):
                text = table(["Item", "Rate", "Source"], [[item, "20%", link]])
                self.assertEqual(not skill_checks.check_rates_rows_sourced(PATH, text, FM), passes)


class BookkeepingProviderSources(unittest.TestCase):
    def test_official_shopify_and_stripe_docs_are_bookkeeping_sources(self):
        for url in [SHOPIFY, STRIPE]:
            with self.subTest(url=url):
                text = source(url)
                self.assertEqual(skill_checks.check_source_hosts(PATH, text, FM), [])
                self.assertEqual(skill_checks.source_evidence_regressions("", text, PATH, FM), [])

    def test_provider_sources_are_not_added_to_tax_or_other_domains(self):
        for host in ["help.shopify.com", "docs.stripe.com"]:
            for domain in ["tax", "payroll", "financial-reporting", "audit-assurance"]:
                with self.subTest(host=host, domain=domain):
                    self.assertFalse(domains.host_is_official(host, domain))

    def test_unsupported_and_lookalike_hosts_remain_rejected(self):
        for host in ["shopify.com", "stripe.com", "help.shopify.com.evil.example",
                     "evilhelp.shopify.com", "docs.stripe.com.evil.example",
                     "evildocs.stripe.com", "bookkeeping-adviser.example"]:
            with self.subTest(host=host):
                self.assertFalse(domains.host_is_official(host, "bookkeeping"))
                self.assertTrue(skill_checks.check_source_hosts(PATH, source("https://" + host + "/x"), FM))

    def test_provider_docs_cannot_impersonate_tax_authority(self):
        self.assertTrue(any("row names an authority" in p for p in
                            skill_checks.check_source_hosts(PATH, source(SHOPIFY, "IRS filing rule"), FM)))

    def test_tax_named_guide_still_overrides_bookkeeping_domain(self):
        self.assertEqual(skill_checks.applied_domain("skills/france/fr-vat-return.md", FM),
                         (None, "names-tax"))

    def test_government_sources_are_preserved(self):
        self.assertTrue(domains.host_is_official("www.irs.gov", "bookkeeping"))
        self.assertTrue(domains.host_is_official("www.irs.gov", "tax"))


if __name__ == "__main__":
    unittest.main()
