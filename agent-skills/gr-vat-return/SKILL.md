---
name: gr-vat-return
description: "Routing-only pointer for Greek VAT returns in tax year 2026. Load greece-vat-return for its supported VAT method and explicit boundaries on island eligibility, filing periods, portal procedures and penalties. It covers registration, rates, small-business and EU SME schemes, input tax, reverse charge, intra-EU trade, OSS, payment and refunds. Load greece-einvoice for myDATA. This file supplies no tax computation or filing calendar. Trigger phrases: Greek VAT return, ΦΠΑ, do the VAT Greece, myAADE VAT, TAXISnet VAT."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/gr-vat-return"
  jurisdiction: "GR"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Greek VAT return: routing to greece-vat-return (v0.4)

## The method, step by step

1. Load [greece-vat-return](greece-vat-return.md). Use its supported method for registration, the VAT Code, rates, small-business and EU SME schemes, input VAT and blocked costs, reverse charge, intra-EU trade, OSS, periodic returns, payment and refunds. Retain its explicit boundaries on island eligibility, filing periods, procedures and penalties.
2. Establish the transaction and place of supply, book category, registration/start date, actual applicable tax period, any accepted periodicity election with its effective date, and exemption and island facts. Article 43(12) permits AADE to vary tax periods: do not infer quarterly filing from single-entry books alone. The owner supplies no usable start-cohort or election method. Establish the applicable period from the actual AADE record/decision before using a monthly or quarterly timetable.
3. For invoice creation, myDATA and e-invoicing, load [greece-einvoice](greece-einvoice.md). Use [gr-tax-overview](gr-tax-overview.md) to locate other Greek tax jobs. These are routing destinations; this pointer does not establish their substantive outcomes.
4. Hand off the facts, selected owner/version, exact applicable section and source, unresolved questions and proposed working papers. This pointer supplies no independent tax figures, filing calendar or computation. The owner's unsupported portal workflow, filing-period election procedure and penalty/interest computations remain non-usable; obtain the actual applicable instructions or separate verified analysis before acting on those topics.

## When to refuse or refer

Do not use a superseded VAT Code or historical figures from this pointer, infer a rate from an island's name, assume exemption eligibility, or describe a prepared return as filed. Keep the owner's unresolved transaction, credit, filing and procedure conditions explicit. An unresolved boundary is not permission to supply the withdrawn outcome or treat it as established by this pointer.

## Sources

| Source and scope | URL | Read on |
|---|---|---|
| Ministry of Finance VAT Code administrative codification, current through 18 September 2026: article 43(12), AADE's power to vary tax periods | https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf | 2026-12-02 |
| Owning Guide: supported method and explicit filing-period, portal and penalty boundaries | https://github.com/openaccountants/openaccountants/blob/923755cc36a6091392b59b90e3b1ab4f6e931468/skills/greece/greece-vat-return.md | 2026-12-03 |

Not yet confirmed: this pointer does not establish the owner's unresolved transaction-specific island, exemption, input-credit or filing conditions. It supplies no cohort/election procedure, portal workflow or penalty/interest outcome.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `gr-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/gr-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
