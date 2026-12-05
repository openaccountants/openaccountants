---
name: pl-vat-return
description: "Routing pointer for Polish VAT returns in tax year 2026. Load poland-vat-return for registration, rates, exemptions, JPK, split payment, the white list, reverse charge and return consequences; load poland-einvoice for KSeF. Apply each destination’s stated conditions and source holds. This pointer does not calculate tax or establish filing readiness."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pl-vat-return"
  jurisdiction: "PL"
  tax_year: "2026"
  last_updated: "2026-12-01"
---

# Polish VAT return: see poland-vat-return (v3.1)

## Scope

This is a routing pointer for [poland-vat-return](poland-vat-return.md). The slug is retained for existing links, including [pl-cross-border](pl-cross-border.md) and [pl-cit-corporate-tax](pl-cit-corporate-tax.md).

**A pointer is not source verification.** Load the relevant Guide, read its complete conditions and unresolved-source list, and hold any affected outcome whose evidence or client facts are missing. Neither the existence of this pointer nor a destination's headline proves a rate, exemption, deadline, deduction, penalty or actual filing. This pointer supplies no independent tax computation.

## The method, step by step

1. For VAT-R, rates, exemptions, JPK_V7M/JPK_V7K, payment, refunds, split payment, the white list, reverse charge or return consequences, load [poland-vat-return](poland-vat-return.md).
2. For KSeF mandate scope, transition concessions, receipt/issue dates, offline modes, permissions, storage or invoice penalties, load [poland-einvoice](poland-einvoice.md).
3. For VAT on cross-border supplies together with income-tax residence, permanent establishment or withholding, also load [pl-cross-border](pl-cross-border.md). Do not use an income-tax permanent-establishment test as a VAT fixed-establishment conclusion.
4. For a company also asking about income tax, also load [pl-cit-corporate-tax](pl-cit-corporate-tax.md). A VAT payment/penalty rule does not by itself establish income-tax cost deductibility.

Do not infer a rate, place, customer status, deduction or supplier's legal entity solely from a bank description. Obtain the actual invoice/supply and business-use evidence. Do not copy old JPK box or GTU defaults into a current filing without the applicable technical specification.

## Earlier topics and case destinations

The earlier duplicate's rates, registration, exemptions, cash/quarterly method, tax points, deduction, car use, mixed supplies, refunds, MPP, white list, FX and penalty topics belong in the VAT destination; KSeF belongs in the e-invoice destination. Supplier-pattern categories, intake/refusal routes, Transactions/Box Summary worksheets, bank-language/CSV conventions, JPK/GTU assignments and reconciliation remain workflow destinations. Their historical defaults are not validated by this pointer. Actual legal scope and current schema take precedence over a vendor-name rule or old worksheet.

These six original April 2026 transaction inputs are preserved for that review. They are **reference inputs only**, with no tax treatment or current box assignment established here:

| Original case | Original input |
|---|---|
| Non-EU SaaS | 03.04.2026; NOTION LABS INC; DEBIT; Monthly subscription; USD 16.00; PLN 64.32 |
| EU advertising service | 10.04.2026; GOOGLE IRELAND LIMITED; DEBIT; Google Ads April 2026; −PLN 3,800.00 |
| Client dinner | 15.04.2026; RESTAURACJA POD SAMSONEM; DEBIT; Client dinner; −PLN 450.00 |
| Domestic laptop | 18.04.2026; DELL POLSKA; DEBIT; Invoice FV/2026/04/41 Laptop; −PLN 7,995.00 |
| German business receipt | 22.04.2026; STUDIO KREBS GMBH; CREDIT; Invoice PL-2026-018 IT consultancy; +PLN 16,500.00 |
| Mixed-use car lease | 28.04.2026; TOYOTA LEASING POLSKA; DEBIT; Car lease May; −PLN 2,200.00 |

Load the destination's corresponding purchase, service-place, blocked-input, vehicle and payment conditions before resolving a case. In particular, do not turn an outside-Poland service into a Polish zero-rated sale or assume absence from KSeF automatically denies deduction.

## When to refuse or refer

- If the actual period, transaction, special scheme, law commencement or source conditions are outside the destination's qualified coverage, hold the affected answer. Do not infer that every part of an amending act starts on the same date.
- Excise, customs and retail sales tax require their own appropriate coverage; this VAT router does not decide them.
- Missing operative proof is a non-usable hold, not an instruction to apply an unsupported default.

## Sources

| Routing reference | URL | Applicability checked |
|---|---|---|
| Polish VAT return Guide, including its conditions and unresolved-source list; no full current proof inherited here | https://github.com/openaccountants/openaccountants/blob/main/skills/poland/poland-vat-return.md | 2026-12-01 |
| Polish KSeF Guide, including its separate mode and source conditions | https://github.com/openaccountants/openaccountants/blob/main/skills/poland/poland-einvoice.md | 2026-12-01 |
| VAT Act1263 and amending Act1270 are primary references used by the destinations; this pointer supplies no substitute legal method | https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf ; https://api.sejm.gov.pl/eli/acts/DU/2026/1270/text.pdf | Selected matching passages already read 2026-12-01; no new whole-act read |

Not yet confirmed: a destination's unresolved legal or technical outcome remains unresolved when reached through this pointer. No live filing, complete schema, independent legal PASS or actual taxpayer eligibility is established here.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-01. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pl-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pl-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
