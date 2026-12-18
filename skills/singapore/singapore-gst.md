---
name: singapore-gst
description: Route Singapore GST registration, F5 returns, input tax, reverse charge, InvoiceNow, corrections and penalties to sg-gst-return. Refer final GST F8 preparation and filing to a partner accountant.
version: 3.1
jurisdiction: SG
tax_year: 2026
last_updated: 2026-12-04
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
type: router
depends_on:
  - sg-gst-return
---

# Singapore GST method handoff v3.1

## Scope and who this is for

Load `sg-gst-return` for the GST work listed here. Refer final GST F8 preparation and filing before starting the workflow below.

## Headline figures

`sg-gst-return` is the method for registration timing, F5 boxes and exceptions. These two figures are the ones that method applies.

| Figure | Amount | Official source |
|---|---|---|
| GST rate on standard-rated supplies | 9% from 1 January 2024, and the current rate through 2026 | [IRAS current GST rates](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/basics-of-gst/current-gst-rates) |
| Compulsory registration | Taxable turnover of more than S$1 million, on the retrospective calendar-year view or when more than S$1 million is expected in the next 12 months. Exactly S$1 million is not over the line | [IRAS: Do I need to register for GST](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-registration-deregistration/do-i-need-to-register-for-gst) |

## Ask the client first

Establish Singapore jurisdiction, the client's GST registration effective date, the return period and the job. For a final GST F8 return, obtain the cancellation effective date from the IRAS cancellation approval notice. Keep income tax residence separate from GST registration and customer belonging.

## The method, step by step

Use these steps for registration and F5 work. For F8 preparation and filing, follow the referral below.

1. Load `sg-gst-return` and read its scope, required facts, rates and source/read-date boundaries.
2. For registration use its retrospective/prospective tests and evidence; do not infer registration from a bank narration or headline turnover alone.
3. For an F5 return follow its sale/purchase classification, input conditions, blocked costs, customer belonging, reverse charge and exemption workflow, then the applicable F5 boxes and review steps.
4. Use the corresponding sections for InvoiceNow and F7 corrections. For F5 obligations, use the sections on filing, payment, GIRO, overdue returns and penalties. Historical examples and future phases keep their stated periods.
5. Preserve the original specialist referrals: groups/divisions, import suspension/deferment, customer accounting, margin/vehicle schemes, unresolved partial exemption, marketplace/redeliverer/OVR, uncertain international services, rate transitions, cancellation/F8, tourist refunds and suspected fraud. Never continue from a partial section when a relevant exception has not been read.
6. For token classification load `singapore-crypto-tax` as well. For an individual's income tax use `sg-income-tax`; for formation use `singapore-formation`. The GST method still controls GST answers.

The detailed guide contains the F5 return boxes, the boundary table, 8 worked cases and the completion checklist.

## When to refuse or refer

Final GST F8 preparation and filing are referrals. Check this point with one of our partner accountants.

If the detailed method cannot be retrieved, do not answer a figure, deadline, return box or filing procedure from this compatibility entry. Say which method is missing. Hold missing invoices, registration/period evidence, export/customer-belonging facts or unresolved source questions. Refuse false invoices, backdating, unsupported zero-rating or input claims and unauthorised filing/payment. Apply the detailed method's specialist refusals.

## Sources

| Source and scope read | Official URL | Read on |
|---|---|---|
| Read for the F5 return's box structure and why the detailed method, rather than this handoff, is necessary. | https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/completing-gst-returns | 2026-11-14 |
| Registration threshold: taxable turnover of more than S$1 million, retrospective or prospective. Read 4 December 2026. | https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-registration-deregistration/do-i-need-to-register-for-gst | 2026-12-04 |
| Current GST rate is 9%. The same page's historical table shows 8% through 31 December 2023. | https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/basics-of-gst/current-gst-rates | 2026-12-04 |
| IRAS cancellation effective date and final GST F8 | https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-registration-deregistration/cancelling-gst-registration | 2026-11-30 |

Not yet confirmed: a client-specific outcome remains subject to the facts and the current source gaps in `sg-gst-return`. This compatibility entry does not certify a rate, deadline, scheme approval or successful filing.
