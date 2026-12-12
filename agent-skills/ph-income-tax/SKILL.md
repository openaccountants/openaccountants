---
name: ph-income-tax
description: "Estimate 2026 Philippine income tax for self-employed individuals, sole proprietors and professionals, including those with employment income. Compare the 8% option with graduated rates using the Optional Standard Deduction (OSD) or itemized deductions. Check elections, compulsory VAT registration, percentage tax, withholding credits and EOPT invoicing and payment rules. Choose BIR Form 1701, 1701A or 1701-MS and reconcile Forms 1701Q and 2551Q."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ph-income-tax"
  jurisdiction: "PH"
  tax_year: "2026"
  last_updated: "2026-12-12"
---

# Philippines Individual Income Tax (Self-Employed and Professionals) v2.0

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Scope

Estimate Philippine income tax for a sole proprietor or individual professional for 1 January to 31 December 2026. Show amounts in Philippine pesos (PHP, ₱). Separate employment income if the individual also earns a salary.

Check the calendar-year 8% ceiling and the rolling VAT registration tests before the first quarterly election and each month thereafter. For eligible taxpayers, compare 8% with **graduated income tax plus any section 116 percentage tax**. Choose Form 1701, 1701A or 1701-MS according to taxpayer size, activities, tax regime and filing channel.

The Bureau of Internal Revenue (BIR) administers the National Internal Revenue Code of 1997 (NIRC). The calculations use the TRAIN amendments (RA 10963) and the Ease of Paying Taxes Act (EOPT, RA 11976). Refer entity returns, non-resident alien assessments and detailed VAT computations separately.

## Ask the client first

1. **Who earned the income?** Confirm residence, citizenship, sole proprietorship or professional status, start date and whether both spouses run businesses. Identify any compensation or general professional partnership (GPP) share.
2. **How is the business registered?** Check the taxpayer identification number (TIN), revenue district office (RDO), Certificate of Registration (COR), tax types, size classification and VAT changes. Ask for Forms 1901 and 2303 if available.
3. **What was elected for 2026?** Check the initial Form 1701Q, any Form 2551Q and any Form 1905. Compare the rate and deduction boxes with the registration record and check whether the BIR has end-dated Form 2551Q.
4. **What did the business earn each month?** Obtain invoices, returns, allowances, discounts, billings, collections and other non-operating income. Confirm the income tax accounting method. Separate exempt sales and obtain actual sales for the past 12 months and evidence supporting forecasts for the next 12 months.
5. **Which costs can the taxpayer support?** Separate direct costs from operating expenses. Ask for purchase invoices, payroll, leases, asset and loan records, business-use calculations and evidence of any prior losses.
6. **What has already been paid or withheld?** Reconcile the prior annual return, quarterly returns, payment receipts, Forms 2307 and any employer Forms 2316 to the books, ledger, trial balance and bank statements.

## The method, step by step

### Rates, bands and thresholds

Use the schedule effective from 1 January 2023 under NIRC s. 24(A)(2)(a). Find the row for total taxable income. Add the fixed amount to the marginal tax on the excess above the lower limit.

| 2026 taxable income (PHP) | Graduated income tax amount (PHP) | Official source |
| --- | --- | --- |
| Up to 250,000 | 0% | [Form 1701Q, Table 2](https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf) |
| Over 250,000 to 400,000 | 15% of the excess over 250,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 400,000 to 800,000 | 22,500 + 20% of the excess over 400,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 800,000 to 2,000,000 | 102,500 + 25% of the excess over 800,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 2,000,000 to 8,000,000 | 402,500 + 30% of the excess over 2,000,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 8,000,000 | 2,202,500 + 35% of the excess over 8,000,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |

| 2026 test | Amount or rate and conditions | Official source |
| --- | --- | --- |
| Ceiling for the 8% option | Gross sales or receipts plus other non-operating income must not exceed ₱3,000,000 in the calendar year. Check the exclusions below. | [RR 8-2018, p. 2](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Purely self-employed or professional, s. 24(A)(2)(b) | 8% of the combined amount above ₱250,000 | [RR 8-2018, pp. 1 to 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Mixed income, s. 24(A)(2)(c) | 8% of the full qualifying business amount if elected. Apply graduated rates to taxable compensation. | [RR 8-2018, p. 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Individual Optional Standard Deduction (OSD), s. 34(L) | 40% of gross sales or receipts after sales returns, allowances and discounts, before direct costs | [RR 16-2008, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf) and [Form 1701Q, Items 36 to 40](https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf) |
| Section 116 percentage tax | 3% of taxable gross sales for a qualifying non-VAT person within the ₱3,000,000 threshold using graduated rates | [Form 2551Q Guide](https://bir-cdn.bir.gov.ph/local/pdf/2551Q_%20Jan%202018%20Guide.pdf) |

### 1. Reconcile income and business tax records

For income tax, deduct sales returns, allowances and discounts from sales, fees or receipts. Call this amount **net sales** in the steps below. Keep other non-operating income separate. Reconcile income before creditable withholding to the invoices and withholding certificates.

For the individual OSD, use sales on the accrual basis or receipts on the cash basis, following the taxpayer's permitted income tax method. Keep the records supporting that amount. [RR 16-2008, pp. 1 and 3](https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf)

For VAT (Title IV) and percentage tax (Title V), EOPT uses **gross sales** for goods and services. Recognise service sales on billing under the accrual basis. Reconcile unpaid billings separately from cash collections. [RR 3-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf)

Use an **invoice** as the primary sales document. Keep books and issue invoices even when the deduction method does not require proof of actual expenses. [RR 7-2024, ss. 113, 235, 237 and 238](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%207-2024.pdf)

- An unused Official Receipt may serve as supplementary proof of payment if stamped to show it is invalid for an input tax claim. It cannot substantiate input VAT on its own. [RR 11-2024, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf)
- From 27 April 2024, a manual or loose-leaf Official Receipt must be converted to serve as an invoice. Check that the old label was struck out, the invoice designation stamped and the stock reported to the BIR. Verify all required details, including quantity, unit cost and a description of the goods or services. Compliant converted stock may be used until exhausted. [RR 11-2024, pp. 1 and 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf)
- The BIR could extend the system reconfiguration deadline of 31 December 2024 by at most 6 months. Even the longest extension expired on 30 June 2025. None permits an Official Receipt in place of an invoice in 2026. [RR 11-2024, p. 3](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf)
- EOPT abolished the ₱500 annual registration fee. A COR that still shows the fee remains valid. Update other changed registration details. [RR 11-2024, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf) and [RMC 55-2025 Digest, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025%20Digest.pdf)

### 2. Check eligibility and record the election

**Calendar-year 8% ceiling.** Track gross sales or receipts plus other non-operating income from 1 January or commencement. The total must not exceed ₱3,000,000 for the calendar year. Exactly ₱3,000,000 is within the ceiling. [RR 8-2018, p. 2](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

**Compulsory VAT registration.** Exclude sales exempt under NIRC s. 109(A) to (CC). Count other non-operating income only if it represents non-exempt sales. Under [NIRC s. 236(F)(1), RMC 126-2024 Digest, p. 9](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf), registration is compulsory if either condition applies.

- Non-exempt gross sales exceeded ₱3,000,000 over the **past 12 months**.
- There are **reasonable grounds to believe** non-exempt gross sales will exceed ₱3,000,000 over the **next 12 months**.

VAT registration can therefore be compulsory before calendar-year sales reach ₱3,000,000. [RR 3-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf) provides for adjustment of the VAT threshold every 3 years using the consumer price index (CPI) published by the Philippine Statistics Authority (PSA).

**Exclusions.** The following taxpayers cannot elect 8% under [RMO 23-2018, s. II(5), p. 2](https://bir-cdn.bir.gov.ph/local/pdf/RMO%20NO.23-2018.pdf).

- Individuals earning only compensation.
- VAT-registered taxpayers regardless of turnover.
- Taxpayers exempt from VAT or other percentage taxes whose gross sales or receipts plus other non-operating income exceed ₱3,000,000 in the calendar year.
- Taxpayers subject to a Title V percentage tax other than s. 116.
- Partners of a GPP.
- Individuals enjoying an income tax exemption, including registered Barangay Micro Business Enterprises (BMBEs) under RA 9178.

**Elect 8% each year.** Follow [RMO 23-2018, ss. II(7), II(9)(c), II(13) and II(14), pp. 3 and 4](https://bir-cdn.bir.gov.ph/local/pdf/RMO%20NO.23-2018.pdf).

- **New business or practice.** Select 8% on Form 1901 at registration and/or the initial Form 1701Q, or on the initial quarter's Form 2551Q and/or Form 1701Q after commencement.
- **Existing non-VAT individual taxpayers.** Select 8% directly on the first-quarter Form 2551Q and/or first-quarter Form 1701Q. Form 1905 is optional. If using it, file at the start of the year to end-date Form 2551Q and select 8% on the initial Form 1701Q.

**Quarterly Form 2551Q.** A qualified taxpayer who has elected 8% and end-dated Form 2551Q need not file it quarterly. Continue filing zero Form 2551Q returns only if the taxpayer cannot update registration in time to end-date percentage tax. In that case, note the 8% election on each zero return and select 8% on the initial Form 1701Q. [RR 8-2018, p. 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

Without a timely 8% election, use graduated rates. On the initial Form 1701Q, select the rate at Item 16 and, for graduated rates, the deduction method at Item 16A.

Unless the taxpayer signifies OSD on that initial quarterly return, **itemized deductions are the default**. The rate and deduction elections are irrevocable for the taxable year. A breach of the ceiling automatically ends 8% eligibility. Verify missing returns before relying on either default. [RR 8-2018, pp. 2 and 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) and [Form 1701Q](https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf)

### 3. Compute income tax under the applicable method

**8% flat rate.** Add net sales and other non-operating income. For a purely self-employed individual, subtract ₱250,000 once from the cumulative amount and apply 8% to the positive balance. Claim no cost of sales, OSD or itemized expenses. The 8% replaces graduated tax on that business income and the s. 116 percentage tax.

For mixed income, apply 8% to the full qualifying business amount. The first ₱250,000 of taxable compensation already falls in the 0% graduated band. Even if compensation is below that amount, none of the unused band transfers to the business. Add the tax on compensation to the 8% income tax on the business. [RR 8-2018, pp. 2 and 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

**Graduated rates with OSD.** Multiply net sales by 40%. Subtract the OSD from net sales, then add taxable other non-operating income. Do not subtract cost of sales or services at any stage or include other income in the OSD base.

The corporate OSD uses up to 40% of gross income. That base does not apply to individuals. Non-resident aliens cannot claim OSD. [RR 16-2008, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf) and [RR 8-2018, p. 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

**Graduated rates with itemized deductions.** Subtract allowable cost of sales or services from net sales to find gross income from operations. Deduct eligible expenses and any allowable loss carry-over, then add taxable other income. Count each cost once.

Use NIRC s. 34(A) to (J) and [Form 1701, Part V, Schedules 3.A to 6](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf) to reconcile the following amounts.

- Match direct purchases and service costs to Schedule 3.A, Item 11. Reconcile payroll, rent, utilities and professional fees to supporting records. Exclude personal and family spending. Leave out any business share the taxpayer cannot support.
- Review ordinary expenses, interest, allowable taxes, losses, bad debts, depreciation, depletion of oil and gas wells and mines, charitable and other contributions, research and development and pension trusts. [RR 8-2018, p. 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)
- Obtain write-off records for bad debts and depreciation schedules for capital assets. Separate capital outlays from current expenses. Exclude income tax principal, tax penalties, losses linked to exempt income, bribes and kickbacks. Refer disputed items for review.
- Treat interest on unpaid business-related taxes separately. Refer any claim to deduct that interest for verification against RR 13-2000. Check this point with one of our partner accountants.
- Reconcile ordinary deductions to Schedule 4, Item 18 and any special deductions to Schedule 5. Check the origin, prior use, expiry and available balance of each net operating loss carry-over (NOLCO) in Schedule 6 before taking the current claim to Schedule 3.A, Item 15.

**Interest on business loans.** Check that the taxpayer owes the business debt and the interest is legally due under written terms. Exclude interest on petroleum financing and any amount already capitalised. Check the following under [RMC 19-2024, pp. 2 to 4](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2019-2024.pdf).

- Reduce otherwise deductible business interest by **20% of interest income subjected to final tax** for the year under s. 34(B)(1). Leave other interest income out of the reduction.
- Disallow interest between related taxpayers specified in s. 36(B), under s. 34(B)(2)(b).
- For a cash-basis individual, deduct prepaid interest when the principal is paid. For a loan repaid in instalments, deduct only the interest corresponding to principal repaid that year.
- Keep borrowing fees and commissions separate from interest. Reconcile any interest capitalised on business property to the asset record to prevent a second deduction.

From 1 January 2024, failure to withhold tax is no longer a ground to disallow business interest or other claimed expenses. RR 4-2024 repealed the additional deductibility condition in s. 2.58.5 of RR 2-98. The payer must still withhold and remit tax where required. [RR 4-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20(final).pdf) and [RMC 5-2025 Digest, p. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%205-2025%20Digest.pdf)

**Apply the graduated schedule.** For mixed income, combine taxable compensation with taxable business income before applying the bands once. Keep business deductions out of the compensation calculation. [RR 8-2018, pp. 3 and 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

### 4. Add business tax and check for a threshold breach

For a non-VAT taxpayer subject to s. 116 on graduated rates, calculate 3% of each quarter's taxable gross sales on Form 2551Q. Compare the sum of that tax and income tax with the 8% alternative before making the election. When comparing graduated methods, check whether documented deductions, including direct costs, exceed the OSD. A fixed expense percentage cannot decide the comparison with 8% across all income bands.

If a valid 8% elector's gross sales or receipts plus other non-operating income exceed ₱3,000,000 in the calendar year, recompute income tax at graduated rates for the **full taxable year**. Credit earlier quarterly income tax payments made at 8%. [RR 8-2018, p. 2](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

Test VAT registration separately under [NIRC s. 236(F)(1), RMC 126-2024 Digest, p. 9](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf).

- If only the calendar-year ceiling is exceeded, check s. 116 tax on taxable sales from 1 January or commencement. The income tax breach alone does not trigger VAT.
- If either 12-month test requires earlier VAT registration, register without waiting for a calendar-year breach. VAT registrants cannot use 8%. Refer the effective date and treatment of earlier 8% payments under R-PH-2.

For a valid 8% elector who unexpectedly crosses the VAT threshold mid-year with no earlier trigger, follow [RR 8-2018, p. 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf).

1. Record the breach month and update the BIR registration immediately within the following month.
2. Calculate 3% on sales and other non-operating income subject to s. 116 from 1 January or commencement through the end of the breach month. Credit any s. 116 tax already paid. Penalty relief applies only to catch-up payments made on time in the immediately following month or quarter, as applicable. It does not cover previously overdue quarterly liabilities.
3. Apply VAT prospectively to taxable supplies from the **first day of the month following the breach**. Check the rate and any exemptions for each supply.

For example, if a valid 8% elector unexpectedly crosses the threshold in July, percentage tax covers sales through 31 July and VAT applies to taxable supplies from 1 August at the applicable rate. Both business tax returns may be needed for that quarter.

### 5. Reconcile the quarterly income tax

Use [Form 1701Q, Part V](https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf) for business or professional income. Use the 2023 onwards table for graduated rates. Do not restart the bands or claim another ₱250,000 reduction each quarter.

- **Schedule I, Items 36 to 46.** Enter net sales at 36. For itemized deductions use 37 for direct costs and 39 for other deductions. For OSD leave 37 unused and enter 40% of Item 36 at 40. Bring forward taxable income or loss at 42, add other income and calculate tax on Item 45 at 46.
- **Schedule II, Items 47 to 54.** Add net sales and non-operating income at 47 and 48. Carry the prior Item 51 into 50. Apply the reduction at 52 only for purely self-employed individuals. Multiply the positive balance at 53 by 8% for 54.
- **Schedule III, Items 55 to 63.** Reconcile prior excess credits, earlier quarterly payments, prior withholding and current Form 2307 credits. Subtract total credits at 62 from tax at 46 or 54. Carry the balance at 63 to Part III, Item 28.

## Boundary and exception table

| Situation | Treatment and applicable rates | Official source |
| --- | --- | --- |
| Salary and business income, even with one employer | Use Form 1701 or, for eligible micro or small taxpayers, Form 1701-MS if available. Include compensation and employer withholding. Graduated rates still apply to compensation. | [Form 1701, Part V](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf) and [Form 1701-MS Guide, pp. 1 and 2](https://bir-cdn.bir.gov.ph/BIR/pdf/1701-MS%20Guide%20August%202024%20ENCS_Final.pdf) |
| Both spouses self-employed | Compute each spouse's tax separately and divide income equally if it cannot be attributed to either. File jointly unless impracticable, for example when registered in different RDOs. Then file separately. | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) and [RR 4-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20(final).pdf) |
| VAT registration despite low turnover | No 8% election whilst registered. Check eligibility to change registration after 3 preceding years within the threshold. A fall in turnover alone does not cancel VAT registration. | [RR 8-2018, pp. 2 and 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Compulsory VAT registration before a calendar-year breach | Register if non-exempt gross sales exceeded the threshold in the past 12 months under s. 236(F)(1)(a) or there are reasonable grounds to believe they will exceed it in the next 12 months under s. 236(F)(1)(b). | [RMC 126-2024 Digest, p. 9](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf) |
| Voluntary VAT registration before a possible breach | Registration is voluntary only if neither compulsory test applies. VAT starts on the registration update date. Recompute under graduated rates, credit any 8% paid and settle percentage tax through the change. | [RR 8-2018, p. 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| GPP partner | Report the share of net GPP income actually or constructively received. Partners cannot apply 8% to that share or claim any further deduction against it, even if the GPP used itemized deductions. The GPP and its partners cannot both claim OSD. RMO 23-2018 excludes GPP partners, so refer any claim to use 8% on separate non-GPP practice income. Check this point with one of our partner accountants. | [RR 8-2018, pp. 5 and 6](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) and [RMO 23-2018, s. II(5)(e), p. 2](https://bir-cdn.bir.gov.ph/local/pdf/RMO%20NO.23-2018.pdf) |
| Non-resident alien engaged in Philippine trade or business (NRA-ETB) | Refer for the individual rates applicable to Philippine taxable income. OSD is unavailable. | [RR 8-2018, pp. 3 and 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Non-resident alien not engaged in Philippine trade or business (NRA-NETB) | The general rate is 25% of gross Philippine-source income. Refer for source, treaty and special-rate review. | [RR 8-2018, p. 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |

## Worked cases

Compare all 3 methods on **₱2,400,000 of gross sales** in 2026. Both taxpayers are purely self-employed, eligible for 8% and non-VAT. They have no sales adjustments, compensation or other non-operating income. Billings equal collections. The estimates show annual liabilities before credits.

| Method | Income tax | Section 116 tax | Combined tax amount | Official basis |
| --- | ---: | ---: | ---: | --- |
| 8% flat rate | ₱172,000 | ₱0 | **₱172,000** | [RR 8-2018](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Graduated with 40% OSD | ₱262,500 | ₱72,000 | **₱334,500** | [Form 1701A](https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf) and [Form 2551Q Guide](https://bir-cdn.bir.gov.ph/local/pdf/2551Q_%20Jan%202018%20Guide.pdf) |
| Graduated with ₱1,800,000 itemized deductions | ₱62,500 | ₱72,000 | **₱134,500** | [Form 1701](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf) and [Form 2551Q Guide](https://bir-cdn.bir.gov.ph/local/pdf/2551Q_%20Jan%202018%20Guide.pdf) |

### Case 1. Freelance designer choosing between 8% and OSD

**Example 1. 8% flat rate.** A freelance graphic designer with no employees elected 8% on Q1 Form 1701Q. Income tax is (₱2,400,000 − ₱250,000) × 8% = **₱172,000**. No expenses are deducted and no 3% percentage tax is due.

**Example 2. Graduated with OSD.** Had the designer elected OSD, the deduction would have been ₱2,400,000 × 40% = ₱960,000. Taxable income would have been ₱2,400,000 − ₱960,000 = ₱1,440,000.

Income tax would have been ₱102,500 + (₱1,440,000 − ₱800,000) × 25% = ₱102,500 + ₱160,000 = ₱262,500. Percentage tax would add ₱2,400,000 × 3% = ₱72,000, bringing the total to **₱334,500**. The 8% election saves **₱162,500** compared with OSD.

```oa-check
name: Designer choosing 8% or graduated rates with OSD
inputs:
  sales: 2400000
  other_income: 0
steps:
  - flat_tax: max(0, sales + other_income - 250000) * 0.08
  - osd: sales * 0.40
  - taxable: sales - osd + other_income
  - income_tax: 102500 + (taxable - 800000) * 0.25
  - percentage_tax: sales * 0.03
  - graduated_total: income_tax + percentage_tax
  - saving: graduated_total - flat_tax
expected:
  flat_tax: 172000
  osd: 960000
  taxable: 1440000
  income_tax: 262500
  percentage_tax: 72000
  graduated_total: 334500
  saving: 162500
```

### Case 2. Consultant choosing between itemized deductions and 8%

**Example 3. Graduated with itemized deductions.** A consultant has ₱1,800,000 of documented allowable business expenses. This is the entire deduction used in the comparison. Taxable income is ₱2,400,000 − ₱1,800,000 = ₱600,000.

Income tax is ₱22,500 + (₱600,000 − ₱400,000) × 20% = ₱22,500 + ₱40,000 = ₱62,500. Adding ₱72,000 of percentage tax gives **₱134,500**. The alternative 8% calculation gives ₱172,000, so itemized deductions save **₱37,500**.

At these sales, the methods break even when graduated income tax reaches ₱172,000 − ₱72,000 = ₱100,000. That corresponds to ₱787,500 of taxable income and ₱1,612,500 of deductions. The consultant's 75% expense ratio exceeds the break-even ratio of about 67.19% for these facts.

For the instalment illustration, assume all ₱62,500 of income tax remains payable on Form 1701. It exceeds ₱2,000. The consultant can pay ₱31,250 at filing on 15 April 2027 and ₱31,250 by 15 October 2027. The percentage tax has its own quarterly deadlines.

```oa-check
name: Consultant choosing itemized deductions or 8%
inputs:
  sales: 2400000
  expenses: 1800000
steps:
  - taxable: sales - expenses
  - income_tax: 22500 + (taxable - 400000) * 0.20
  - percentage_tax: sales * 0.03
  - graduated_total: income_tax + percentage_tax
  - flat_tax: (sales - 250000) * 0.08
  - saving: flat_tax - graduated_total
  - expense_percent: expenses / sales * 100
  - equal_tax: flat_tax - percentage_tax
  - equal_income: 400000 + (equal_tax - 22500) / 0.20
  - equal_expenses: sales - equal_income
  - break_even_percent: equal_expenses / sales * 100
  - instalment: income_tax / 2
expected:
  taxable: 600000
  income_tax: 62500
  percentage_tax: 72000
  graduated_total: 134500
  flat_tax: 172000
  saving: 37500
  expense_percent: 75
  equal_tax: 100000
  equal_income: 787500
  equal_expenses: 1612500
  break_even_percent: 67.1875
  instalment: 31250
```

## When to refuse or refer

- **R-PH-1. Entity return.** Refer a corporation (including Form 1702 enquiries), partnership, estate or trust for its own return. Do not use this calculation for the entity.
- **R-PH-2. VAT or other business tax.** Refuse an 8% calculation for a VAT registrant or an excluded activity. Reconcile the income tax separately and refer VAT returns (including Form 2550Q), disputed registration dates and input tax claims.
- **R-PH-3. Mixed income.** Obtain compensation, employer withholding and the initial business election before combining the results on Form 1701 or, if eligible and available, Form 1701-MS. Refer unresolved compensation or GPP allocations.
- **R-PH-4. Residence or source.** Refer a non-resident alien, unclear residence, foreign-source receipts, treaty claims or a proposed foreign tax credit for specialist review.
- Stop before giving a filing figure if sales, registration, the election or credit records conflict. Show separate estimates with stated assumptions until the taxpayer supplies the missing evidence. Refer suspected fraud or criminal exposure for legal advice.

## Filing and payment

### Returns and statutory dates

File the quarterly and annual income tax returns regardless of the amount of business sales. Check current BIR advisories for non-working days, extensions and any applicable electronic filing schedule before fixing the actual payment date.

| Return or payment | Period, deadline and any threshold | Official source |
| --- | --- | --- |
| Form 1701Q, Q1 | January to March 2026, due 15 May 2026 | [RR 8-2018, p. 6, s. 74(A)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Form 1701Q, Q2 | April to June 2026, due 15 August 2026 | [RR 8-2018, p. 6, s. 74(A)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Form 1701Q, Q3 | July to September 2026, due 15 November 2026 | [RR 8-2018, p. 6, s. 74(A)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Form 1701, 1701A or 1701-MS | Full year including Q4, due 15 April 2027. No separate Q4 Form 1701Q. | [RR 8-2018, p. 6, s. 51(C)(1)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) and [Form 1701-MS Guide, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/1701-MS%20Guide%20August%202024%20ENCS_Final.pdf) |
| Form 2551Q, where applicable | File and pay within 25 days after the end of each taxable quarter, including Q4. | [Form 2551Q Guide](https://bir-cdn.bir.gov.ph/local/pdf/2551Q_%20Jan%202018%20Guide.pdf) |
| Optional second income tax instalment | If annual tax due exceeds ₱2,000, pay in 2 equal instalments, the first at filing and the second by 15 October 2027. | [RR 8-2018, pp. 6 and 7, s. 56(A)(2)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |

### Annual return and attachments

**Form 1701** is required for 2 or more business activities or multiple business tax regimes or rates. Medium and large taxpayers must use Form 1701 unless they qualify for Form 1701A. They cannot use Form 1701-MS. [Form 1701-MS Guide, p. 1, Item 12](https://bir-cdn.bir.gov.ph/BIR/pdf/1701-MS%20Guide%20August%202024%20ENCS_Final.pdf), [Form 1701A, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf) and [RR 8-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf)

**Form 1701-MS** is a simplified 2-page annual income tax return for individuals classified as micro or small (annual gross sales below ₱20,000,000) with one business activity under a single business income tax regime. Mixed-income earners qualify on the same terms. The form covers graduated rates with itemized deductions or OSD and the 8% option. Check whether the BIR currently supports the form on the taxpayer's filing channel (eFPS or eBIRForms) before choosing Form 1701-MS over Form 1701.

On Form 1701-MS, report compensation in Part IV.A, business income in Part IV.B1 for graduated rates or Part IV.B2 for 8% and credits and payments in Part V. [Form 1701-MS Guide (August 2024), pp. 1 and 2](https://bir-cdn.bir.gov.ph/BIR/pdf/1701-MS%20Guide%20August%202024%20ENCS_Final.pdf)

**Form 1701A** is only for individuals earning income purely from business or professional practice who used graduated rates with OSD or elected 8%. Select the rate at Item 19. [Form 1701A, Parts II and IV](https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf)

- For OSD, complete Part IV.A, Items 36 to 46. Subtract returns, allowances and discounts at 37 from sales at 36. Enter 40% of Item 38 at 39. Add other income after the deduction and calculate tax at 46.
- For 8%, complete Part IV.B, Items 47 to 56. Combine net sales and other non-operating income at 53. Enter the ₱250,000 reduction at 54 and tax at 56.
- Reconcile Part IV.C, Items 57 to 65, including prior credits, quarterly payments and Form 2307 withholding. Complete Part II, Items 20 to 30. Enter any second instalment at 23.

**Form 1701** is also available to individuals claiming itemized deductions and to mixed-income earners. Select the rate and applicable deduction method at Items 21 and 21A. [Form 1701, Parts II and V to VII](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf)

- For mixed income, enter compensation and withholding in Part V, Schedule 1. Deduct exempt compensation in Schedule 2 to get taxable compensation at Item 6. For graduated rates, complete Schedule 3.A, Items 8 to 25. Item 11 applies only to itemized deductions. With OSD, Item 17 is 40% of Item 10. Combine taxable compensation and business income at 24 and calculate tax at 25.
- For mixed income with 8%, complete Schedule 3.B, Items 26 to 32. Leave Item 29 unused. Add compensation tax at Item 7 to the 8% income tax at Item 31 for the total at 32.
- Carry Part VI, Item 5 and Part VII, Item 10 to Part II, Items 22 and 23. Include documented quarterly payments, Form 2307 credits and Form 2316 compensation withholding once each. Enter any second instalment at Item 25.

**Financial statements (FS).** Individuals using 8% or OSD need not attach FS. Graduated filers using itemized deductions must attach FS even below the VAT threshold. RR 8-2018, p. 2 requires audited FS when gross sales or receipts plus other non-operating income exceed ₱3,000,000. For OSD above the threshold, check the specific attachment exemption on p. 5 before omitting audited FS. [RR 8-2018, pp. 2 and 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) and [RR 16-2008, p. 3](https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf)

### File and pay

File electronically on an available BIR platform. Check access to eFPS or eBIRForms for the return. If electronic platforms are unavailable, check the BIR advisory allowing manual filing. Pay electronically or, after filing, manually at any authorised bank (AAB) or revenue collection officer (RCO). EOPT repealed the 25% wrong-venue surcharge under NIRC s. 248. [RR 4-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20(final).pdf)

Follow the forms' whole-peso instructions. Drop fractions below 50 centavos and round 50 centavos or more up to the next peso. Reconcile tax due, credits and the unpaid balance before scheduling an instalment. The deferred portion cannot exceed half the annual tax due or the remaining balance. [Form 1701, Item 25](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf) and [Form 1701A, Item 23](https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf)

If an instalment is missed, the entire unpaid tax becomes due with delinquency penalties reckoned from the original payment date. Keep the filing acknowledgements and payment receipts with the final reconciliation. [RR 8-2018, pp. 6 and 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

### Taxpayer size and penalties

Check the BIR classification or reclassification notice before applying the reductions under EOPT s. 45. Under NIRC s. 21(b), use annual business gross sales net of VAT, without other deductions. Exclude compensation, passive income and exempt income under s. 32(B). New registrants start with their registration declaration until reclassified.

| Class | Annual business gross sales threshold (PHP) | Official source |
| --- | --- | --- |
| Micro | Below 3,000,000 | [RR 8-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |
| Small | 3,000,000 to below 20,000,000 | [RR 8-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |
| Medium | 20,000,000 to below 1,000,000,000 | [RR 8-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |
| Large | 1,000,000,000 or more | [RR 8-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |

At exactly ₱3,000,000 of business sales a taxpayer falls in the small band. That amount alone does not breach the 8% ceiling. Include other non-operating income when testing the election.

| Event and taxpayer | Rate or penalty | Official source |
| --- | --- | --- |
| Late filing or payment, including failure to pay a deficiency by the assessment deadline, medium or large | 25% surcharge on the amount due | [Form 2551Q Guide, penalties](https://bir-cdn.bir.gov.ph/local/pdf/2551Q_%20Jan%202018%20Guide.pdf) |
| Late filing or payment, including an overdue assessed deficiency, micro or small | 10% surcharge on the amount due. No amendment penalty if the original return was filed and paid on time. An audit deficiency attracts the surcharge if the audited return was late. | [RR 6-2024, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Wilful neglect to file or a false or fraudulent return, all sizes | 50% of the tax, or of the deficiency if payment preceded discovery of the falsity or fraud | [Form 2551Q Guide](https://bir-cdn.bir.gov.ph/local/pdf/2551Q_%20Jan%202018%20Guide.pdf) and [RR 6-2024, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Substantial misstatement, micro or small | Unreported taxable sales or income exceeding 30% of the declared amount, or excess deductions exceeding 30% of actual deductions, constitute prima facie evidence of a false or fraudulent return. | [RR 6-2024, pp. 1 and 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Unpaid tax, medium or large | 12% per annum under s. 249, twice the 6% legal rate set by the Bangko Sentral ng Pilipinas (BSP) | [RR 21-2018](https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf) |
| Unpaid tax, micro or small | 6% per annum, equal to 50% of the s. 249 rate | [RR 6-2024, p. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Missing information return, list, record or required information, micro or small | ₱500 per failure on notice and demand, capped at ₱12,500 per calendar year | [RR 6-2024, p. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Non-fraud violations of ss. 113, 237 and 238, micro or small | A valid compromise in lieu of prosecution reduces the applicable RMO 7-2015 Annex A amount by 50%. | [RR 6-2024, p. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Carrying on business without s. 236 registration, general rule under s. 258 as amended by RA 12214, s. 24 | On conviction for each act or omission, a fine of ₱5,000 to ₱20,000 **and** imprisonment of 6 months to 2 years. Refer excise manufacturing cases separately. | [RMC 55-2025 Digest, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025%20Digest.pdf) |
| Failure to issue an invoice, s. 264(a) | A fine of ₱1,000 to ₱50,000 **and** imprisonment of 2 to 4 years | [RR 11-2024, p. 3](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf) |

An unconverted manual or loose-leaf Official Receipt issued in place of an invoice counts as non-issuance from 27 April 2024. For system-generated receipts, the transition ended on reconfiguration or 31 December 2024, whichever came first. Approved extensions for reconfiguration ran for at most 6 months from 31 December 2024 and expired by 30 June 2025. None allows Official Receipts in place of invoices in 2026. [RR 11-2024, pp. 2 and 3](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf)

Never charge deficiency and delinquency interest simultaneously. Deficiency interest runs from the prescribed payment date until full payment or issue of notice and demand, whichever comes first. Check the applicable payment deadline for delinquency interest and stop it on full payment. [RR 21-2018](https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf)

## Completion checklist

- [ ] Confirm the individual, period, registration, income sources and actual first-quarter elections.
- [ ] Reconcile invoices, billings, receipts, returns and other income. Document the calendar-year 8% ceiling and both rolling VAT tests each month.
- [ ] Check direct costs appear only under itemized deductions and only a purely self-employed taxpayer using 8% receives the single ₱250,000 reduction.
- [ ] Recompute cumulative income tax and any percentage tax. Reconcile VAT dates, withholding certificates and prior payments.
- [ ] Match the annual form, schedules, FS, balance and instalments to the books and statutory dates.
- [ ] Label the result as an estimate in PHP. Record unresolved facts and obtain qualified professional review before filing or acting.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| BIR Digest of RR 8-2018, pp. 1 to 3 and 5 to 7. TRAIN bands from 2023, 8% tests, mixed income, non-residents, deductions, FS, quarterly dates, instalments, Form 1905 and VAT transition | https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf | 2026-12-12 |
| BIR RMO 23-2018, pp. 2 to 4, ss. II(5), II(7), II(9)(c), II(13) and II(14). Exclusions, election routes and Form 2551Q filing and registration | https://bir-cdn.bir.gov.ph/local/pdf/RMO%20NO.23-2018.pdf | 2026-12-12 |
| BIR Digest of RR 16-2008, pp. 1 to 3. Section 34(L) OSD bases, direct costs, election, records and individual FS exemption | https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf | 2026-12-12 |
| BIR Digest of RR 3-2024. Titles IV and V gross sales, billing, invoices and CPI adjustment of the VAT threshold | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf | 2026-12-12 |
| BIR Digest of RR 4-2024. Electronic filing, payment venues, spouses, repeal of wrong-venue penalty and withholding condition | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20(final).pdf | 2026-12-12 |
| BIR Digest of RR 6-2024, pp. 1 and 2. Micro and small taxpayer surcharges, fraud tests, interest, information failures and compromise amounts | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf | 2026-12-12 |
| BIR Digest of RR 7-2024. Sections 113, 235 to 238, 242 and 243 on records, registration and invoicing requirements | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%207-2024.pdf | 2026-12-12 |
| BIR Digest of RR 11-2024. COR and unused Official Receipts (p. 1), conversion and 27 April 2024 rule (p. 2), system deadlines, extensions and s. 264(a) penalties (p. 3) | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf | 2026-12-12 |
| BIR Digest of RR 8-2024. Section 21(b) size bands, gross sales exclusions and notices of reclassification | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf | 2026-12-12 |
| BIR RMC 19-2024, pp. 1 to 4. Business interest, final tax adjustment, related parties, capitalisation and prepaid interest | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2019-2024.pdf | 2026-12-12 |
| BIR RMC 126-2024 Digest, p. 9. NIRC s. 236(F)(1) compulsory VAT registration, exempt sales and both 12-month tests | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf | 2026-12-12 |
| BIR RMC 5-2025 Digest, p. 2. Business interest deductions from 1 January 2024 and continuing withholding and remittance duties | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%205-2025%20Digest.pdf | 2026-12-12 |
| BIR Digest of RR 21-2018. Section 249 legal rate, deficiency and delinquency interest periods | https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf | 2026-12-12 |
| BIR RMC 55-2025 Digest, p. 1. CMEPA (RA 12214) s. 24, amended s. 258 registration offence, penalties and repeal of the annual fee | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025%20Digest.pdf | 2026-12-12 |
| BIR Form 1701A, Item 19 and Parts II and IV. Pure business eligibility, OSD and 8% computations, credits and instalments | https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf | 2026-12-12 |
| BIR Form 1701, Items 21 and 21A, Parts II and V to VII. Mixed income, direct costs, OSD, itemized schedules, NOLCO, credits and instalments | https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf | 2026-12-12 |
| BIR Form 1701-MS Guide (August 2024), pp. 1 and 2. Micro and small taxpayers, mixed income, Item 12 exclusions, Part IV computations and Part V credits | https://bir-cdn.bir.gov.ph/BIR/pdf/1701-MS%20Guide%20August%202024%20ENCS_Final.pdf | 2026-12-12 |
| BIR Form 1701Q, Items 16 and 16A, Part V and Table 2. Initial choice, cumulative income, reduction, quarterly payments and Form 2307 | https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf | 2026-12-12 |
| BIR Form 2551Q Guide. Non-VAT eligibility, s. 116 rate, quarterly due date, 8% alternative and general surcharges | https://bir-cdn.bir.gov.ph/local/pdf/2551Q_%20Jan%202018%20Guide.pdf | 2026-12-12 |

Not yet confirmed: Do not apply the entertainment, amusement and recreation (EAR) ceiling percentages for goods or services until verified against RR 10-2002. Do not quantify the information-return penalty or annual cap for medium and large taxpayers under NIRC s. 250 or criminal exposure under NIRC s. 255 until verified against the primary texts. Check this point with one of our partner accountants. Refer suspected wilful non-filing separately for legal advice. Lateness alone does not establish criminal liability.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-12. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ph-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ph-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
