---
name: singapore-gst
description: "Route Singapore GST registration, F5 returns, input tax, reverse charge, InvoiceNow, corrections and penalties to sg-gst-return. Refer final GST F8 preparation and filing to a partner accountant."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/singapore-gst"
  jurisdiction: "SG"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Singapore GST method handoff v3.1

## Scope and who this is for

Load `sg-gst-return` for the GST work listed here. Refer final GST F8 preparation and filing before starting the workflow below.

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
| Read for the registration tests and documentary forecast boundaries routed above; no figures reproduced here. | https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-registration-deregistration/do-i-need-to-register-for-gst | 2026-11-14 |
| IRAS cancellation effective date and final GST F8 | https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-registration-deregistration/cancelling-gst-registration | 2026-11-30 |

Not yet confirmed: a client-specific outcome remains subject to the facts and the current source gaps in `sg-gst-return`. This compatibility entry does not certify a rate, deadline, scheme approval or successful filing.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `singapore-gst` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/singapore-gst. If neither is available, confirm every figure against the official source pages cited above before relying on it.
