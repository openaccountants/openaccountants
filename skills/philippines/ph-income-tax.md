---
name: ph-income-tax
description: Estimate 2026 Philippines income tax for self-employed individuals, sole proprietors and professionals, including those with employment income. Compare graduated rates using the Optional Standard Deduction (OSD) or itemized deductions with the 8% flat rate option. Check eligibility, quarterly elections, VAT threshold breaches, percentage tax, withholding credits and EOPT Act invoicing and payment rules. Use the calculations to prepare and reconcile BIR Forms 1701, 1701A, 1701Q and 2551Q.
version: "2.0"
jurisdiction: PH
tax_year: 2026
tax_year_notes: "Calendar year 2026 (1 January to 31 December 2026); graduated rates effective from 1 January 2023 onwards; EOPT Act (RA 11976) rules in force."
last_updated: 2026-12-12
depends_on: [income-tax-workflow-base]
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
---

# Philippines Individual Income Tax (Self-Employed and Professionals) v2.0

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Scope

Estimate Philippine income tax for a sole proprietor or individual professional for 1 January to 31 December 2026. Show amounts in Philippine pesos (PHP, ₱). Separate employment income if the individual also earns a salary.

Before the first quarterly election, check whether the taxpayer qualifies for 8%. Compare the 8% amount with **graduated income tax plus section 116 percentage tax**. After filing, follow the election and check whether the business has since exceeded the value-added tax (VAT) threshold.

The Bureau of Internal Revenue (BIR) administers the National Internal Revenue Code of 1997 (NIRC). The calculations use the TRAIN amendments (RA 10963) and the Ease of Paying Taxes Act (EOPT, RA 11976). Refer entity returns, non-resident alien assessments and detailed VAT computations separately.

## Ask the client first

1. **Who earned the income?** Confirm residence, citizenship, sole proprietorship or professional status, start date and whether both spouses run businesses. Identify any compensation or general professional partnership (GPP) share.
2. **How is the business registered?** Check the taxpayer identification number (TIN), revenue district office (RDO), Certificate of Registration (COR), tax types, size classification and VAT changes. Ask for Forms 1901 and 2303 if available.
3. **What was elected for 2026?** Check the initial Form 1701Q, any Form 2551Q and registration updates. Compare the rate and deduction boxes with any election recorded at registration.
4. **What did the business earn each month?** Obtain sales invoices, returns, allowances, discounts, billings, collections and other non-operating income. Identify the income tax accounting method and the month any threshold was crossed.
5. **Which costs can the taxpayer support?** Separate direct costs from operating expenses. Ask for purchase invoices, payroll, leases, asset and loan records, business-use calculations and evidence of any prior losses.
6. **What has already been paid or withheld?** Reconcile the prior annual return, quarterly returns, payment receipts, Forms 2307 and any employer Forms 2316 to the books, ledger, trial balance and bank statements.

## The method, step by step

### Rates, bands and thresholds

Use the schedule effective from 1 January 2023 under NIRC s. 24(A)(2)(a). Find the row for total taxable income. Add the fixed amount to the marginal tax on the excess above the lower limit.

| 2026 taxable income (PHP) | Graduated income tax amount (PHP) | Official source |
| --- | --- | --- |
| Up to 250,000 | 0% | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 250,000 to 400,000 | 15% of the excess over 250,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 400,000 to 800,000 | 22,500 + 20% of the excess over 400,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 800,000 to 2,000,000 | 102,500 + 25% of the excess over 800,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 2,000,000 to 8,000,000 | 402,500 + 30% of the excess over 2,000,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Over 8,000,000 | 2,202,500 + 35% of the excess over 8,000,000 | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |

| 2026 test | Amount or rate and conditions | Official source |
| --- | --- | --- |
| Ceiling for the 8% option | Annual gross sales or receipts plus other non-operating income must be at most ₱3,000,000. Check the exclusions below. | [RR 8-2018, p. 2](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Purely self-employed or professional, s. 24(A)(2)(b) | 8% of the combined amount above ₱250,000 | [RR 8-2018, pp. 1 to 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Mixed income, s. 24(A)(2)(c) | 8% of the full qualifying business amount if elected. Apply graduated rates to taxable compensation. | [RR 8-2018, p. 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Individual Optional Standard Deduction (OSD), s. 34(L) | 40% of gross sales or receipts after sales returns, allowances and discounts, before direct costs | [RR 16-2008, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf) and [Form 1701Q, Items 36 to 40](https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf) |
| Section 116 percentage tax | 3% of taxable gross sales for a qualifying non-VAT person within the ₱3,000,000 threshold using graduated rates | [Form 2551Q guidelines](https://efps.bir.gov.ph/efps-war/EFPSWeb_war/forms2018Version/2551Q/2551q_guidelines.html) and [RR 3-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf) |

### 1. Reconcile income and business tax records

For income tax, deduct sales returns, allowances and discounts from sales, fees or receipts. Call this amount **net sales** in the steps below. Keep other non-operating income separate. Reconcile income before creditable withholding to the invoices and withholding certificates.

For the individual OSD, use sales on the accrual basis or receipts on the cash basis, following the taxpayer's permitted income tax method. Keep the records supporting that amount. [RR 16-2008, pp. 1 and 3](https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf)

For VAT (Title IV) and percentage tax (Title V), EOPT uses **gross sales** for goods and services. Recognise service sales on billing under the accrual basis. Reconcile unpaid billings separately from cash collections. [RR 3-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf)

Use an **invoice** as the primary sales document. Keep books and issue invoices even when the deduction method does not require proof of actual expenses. [RR 7-2024, ss. 113, 235, 237 and 238](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%207-2024.pdf)

- An unused Official Receipt may serve as supplementary proof of payment if stamped to show it is invalid for an input tax claim. It cannot substantiate input VAT on its own.
- For stock converted under the 2024 transition, check that the old label was struck out, the invoice designation stamped and the stock reported to the BIR. Verify all required details, including quantity, unit cost and a description of the goods or services. Compliant converted stock may be used until exhausted.
- EOPT abolished the ₱500 annual registration fee. A COR that still shows the fee remains valid. Update other changed registration details. [RR 11-2024, s. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2024.pdf) and [RMC 55-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025.pdf)

### 2. Check eligibility and record the election

Test the annual ceiling using net sales plus other non-operating income. Track the cumulative amount each month. Exactly ₱3,000,000 is within the ceiling. [RR 3-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf) provides for adjustment of the VAT threshold every 3 years using the consumer price index (CPI) published by the Philippine Statistics Authority (PSA).

Exclude VAT registrants regardless of turnover, persons subject to a Title V percentage tax other than s. 116 and GPP partners in respect of their distributive shares. [RR 8-2018, p. 2](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

1. Elect 8% each year on the first-quarter percentage tax return (Form 2551Q) and/or first-quarter income tax return (Form 1701Q). For a new business or practice, use the initial quarter after commencement.
2. An existing non-VAT taxpayer choosing 8% files Form 1905 at the start of the year or before the percentage tax deadline to end-date the registered percentage tax obligation.
3. If the update is late, continue filing zero percentage tax returns with a notation that the taxpayer elected 8% for the year. Still signify 8% on the initial Form 1701Q. [RR 8-2018, p. 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)
4. Without a timely 8% election, use graduated rates. On initial Form 1701Q, select the rate at Item 16 and, for graduated rates, the deduction method at Item 16A.
5. Unless the taxpayer signifies OSD on that initial quarterly return, **itemized deductions are the default**. The rate and deduction elections are irrevocable for the taxable year. A breach of the ceiling automatically ends 8% eligibility. Verify missing returns before relying on either default. [RR 8-2018, pp. 2 and 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) and [Form 1701Q](https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf)

### 3. Compute income tax under the applicable method

**8% flat rate.** Add net sales and other non-operating income. For a purely self-employed individual, subtract ₱250,000 once from the cumulative amount and apply 8% to the positive balance. Claim no cost of sales, OSD or itemized expenses. The 8% replaces graduated tax on that business income and the s. 116 percentage tax.

For mixed income, apply 8% to the full qualifying business amount. The first ₱250,000 of taxable compensation already falls in the 0% graduated band. Even if compensation is below that amount, none of the unused band transfers to the business. Add the tax on compensation to the 8% income tax on the business. [RR 8-2018, pp. 2 and 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

**Graduated rates with OSD.** Multiply net sales by 40%. Subtract the OSD from net sales, then add taxable other non-operating income. Do not subtract cost of sales or services at any stage or include other income in the OSD base.

The corporate OSD uses up to 40% of gross income. That base does not apply to individuals. Non-resident aliens cannot claim OSD. [RR 16-2008, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf) and [RR 8-2018, p. 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

**Graduated rates with itemized deductions.** Subtract allowable cost of sales or services from net sales to find gross income from operations. Deduct eligible expenses and any allowable loss carry-over, then add taxable other income. Count each cost once.

Use NIRC s. 34(A) to (J) and [Form 1701, Part V, Schedules 3.A to 6](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf) to reconcile the following amounts.

- Match direct purchases and service costs to Schedule 3.A, Item 11. Reconcile payroll, rent, utilities and professional fees to supporting records. Exclude personal and family spending. Leave out any business share the taxpayer cannot support.
- Review ordinary expenses, interest, allowable taxes, losses, bad debts, depreciation, depletion of oil and gas wells and mines, charitable and other contributions, research and development and pension trusts. [RR 8-2018, p. 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)
- Obtain write-off records for bad debts and depreciation schedules for capital assets. Separate capital outlays from current expenses. Set aside income tax, interest on tax deficiencies, losses linked to exempt income, bribes and kickbacks. Keep these out of the estimate and refer disputed items for review.
- Reconcile ordinary deductions to Schedule 4, Item 18 and any special deductions to Schedule 5. Check the origin, prior use, expiry and available balance of each net operating loss carry-over (NOLCO) in Schedule 6 before taking the current claim to Schedule 3.A, Item 15.

**Interest expense.** Check that the taxpayer owes the business debt and the interest is legally due under written terms. Exclude interest on petroleum financing and any amount already capitalised. Check the following under [RMC 19-2024, pp. 2 to 4](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2019-2024.pdf).

- Reduce otherwise deductible business interest by **20% of interest income subjected to final tax** for the year under s. 34(B)(1). Leave other interest income out of the reduction.
- Disallow interest between related taxpayers specified in s. 36(B), under s. 34(B)(2)(b).
- For a cash-basis individual, deduct prepaid interest when the principal is paid. For a loan repaid in instalments, deduct only the interest corresponding to principal repaid that year.
- Keep borrowing fees and commissions separate from interest. Reconcile any interest capitalised on business property to the asset record to prevent a second deduction.

RR 4-2024 repealed s. 2.58.5 of RR 2-98, which imposed an additional withholding condition for deductibility. The payer must still withhold and remit tax where required. [RR 4-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20(final).pdf)

**Apply the graduated schedule.** For mixed income, combine taxable compensation with taxable business income before applying the bands once. Keep business deductions out of the compensation calculation. [RR 8-2018, pp. 3 and 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf)

### 4. Add business tax and check for a threshold breach

For a non-VAT taxpayer subject to s. 116 on graduated rates, calculate 3% of each quarter's taxable gross sales on Form 2551Q. Compare the sum of that tax and income tax with the 8% alternative before making the election. When comparing graduated methods, check whether documented deductions, including direct costs, exceed the OSD. A fixed expense percentage cannot decide the comparison with 8% across all income bands.

If gross sales or receipts plus other non-operating income exceed ₱3,000,000 during the year, record the breach month and follow [RR 8-2018, pp. 2 and 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf).

1. Recompute income tax at graduated rates for the **full taxable year**. Credit earlier quarterly income tax payments made at 8%.
2. Update the BIR registration immediately within the month following the breach.
3. Calculate 3% percentage tax on the covered sales and other non-operating income from 1 January or commencement through the end of the breach month. Reconcile any s. 116 tax already paid. Pay the balance in the immediately succeeding month or quarter, as applicable, to avoid a penalty on that catch-up payment.
4. VAT starts prospectively on the **first day of the month following the breach**. Check the applicable rate and any exemptions for each supply.

For example, assume the threshold is crossed in July and the supplies attract 12% VAT. Percentage tax covers sales through 31 July. Apply 12% VAT from 1 August. Both business tax returns may be needed for that quarter.

### 5. Reconcile the quarterly income tax

Use [Form 1701Q, Part V](https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf) for business or professional income. Use the 2023 onwards table for graduated rates. Do not restart the bands or claim another ₱250,000 reduction each quarter.

- **Schedule I, Items 36 to 46.** Enter net sales at 36. For itemized deductions use 37 for direct costs and 39 for other deductions. For OSD leave 37 unused and enter 40% of Item 36 at 40. Bring forward taxable income or loss at 42, add other income and calculate tax on Item 45 at 46.
- **Schedule II, Items 47 to 54.** Add net sales and non-operating income at 47 and 48. Carry the prior Item 51 into 50. Apply the reduction at 52 only for purely self-employed individuals. Multiply the positive balance at 53 by 8% for 54.
- **Schedule III, Items 55 to 63.** Reconcile prior excess credits, earlier quarterly payments, prior withholding and current Form 2307 credits. Subtract total credits at 62 from tax at 46 or 54. Carry the balance at 63 to Part III, Item 28.

## Boundary and exception table

| Situation | Treatment and applicable rates | Official source |
| --- | --- | --- |
| Salary and business income, even with one employer | Use Form 1701. Include compensation and employer withholding. The business election does not change the graduated treatment of compensation. | [Form 1701, Part V](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf) |
| Both spouses self-employed | Compute each spouse's tax separately and divide income equally if it cannot be attributed to either. File jointly unless impracticable, for example when registered in different RDOs. Then file separately. | [RR 8-2018, p. 1](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) and [RR 4-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20(final).pdf) |
| VAT registration despite low turnover | No 8% election whilst registered. Check eligibility to change registration after 3 preceding years within the threshold. A fall in turnover alone does not cancel VAT registration. | [RR 8-2018, pp. 2 and 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Voluntary VAT registration before an expected breach | VAT starts on the registration update date. Recompute under graduated rates, credit any 8% paid and settle any percentage tax through the change. | [RR 8-2018, p. 7](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Partner's GPP distributive share | Report the share of net income actually or constructively received. Exclude it from the 8% option and check that the GPP and partner have not both claimed OSD. | [RR 8-2018, pp. 2, 5 and 6](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Non-resident alien engaged in Philippine trade or business (NRA-ETB) | Refer for the individual rates applicable to Philippine taxable income. OSD is unavailable. | [RR 8-2018, pp. 3 and 5](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Non-resident alien not engaged in Philippine trade or business (NRA-NETB) | The general rate is 25% of gross Philippine-source income. Refer for source, treaty and special-rate review. | [RR 8-2018, p. 3](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |

## Worked cases

Compare all 3 methods on **₱2,400,000 of gross sales** in 2026. Both taxpayers are purely self-employed, eligible for 8% and non-VAT. They have no sales adjustments, compensation or other non-operating income. Billings equal collections. The estimates show annual liabilities before credits.

| Method | Income tax | Section 116 tax | Combined tax amount | Official basis |
| --- | ---: | ---: | ---: | --- |
| 8% flat rate | ₱172,000 | ₱0 | **₱172,000** | [RR 8-2018](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Graduated with 40% OSD | ₱262,500 | ₱72,000 | **₱334,500** | [Form 1701A](https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf) and [Form 2551Q](https://efps.bir.gov.ph/efps-war/EFPSWeb_war/forms2018Version/2551Q/2551q_guidelines.html) |
| Graduated with ₱1,800,000 itemized deductions | ₱62,500 | ₱72,000 | **₱134,500** | [Form 1701](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf) and [Form 2551Q](https://efps.bir.gov.ph/efps-war/EFPSWeb_war/forms2018Version/2551Q/2551q_guidelines.html) |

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
- **R-PH-3. Mixed income.** Obtain compensation, employer withholding and the initial business election before combining the results on Form 1701. Refer unresolved compensation or GPP allocations.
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
| Form 1701 or 1701A | Full year including Q4, due 15 April 2027. No separate Q4 Form 1701Q. | [RR 8-2018, p. 6, s. 51(C)(1)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |
| Form 2551Q, where applicable | File and pay within 25 days after the end of each taxable quarter, including Q4. | [Form 2551Q guidelines](https://efps.bir.gov.ph/efps-war/EFPSWeb_war/forms2018Version/2551Q/2551q_guidelines.html) |
| Optional second income tax instalment | If annual tax due exceeds ₱2,000, pay in 2 equal instalments, the first at filing and the second by 15 October 2027. | [RR 8-2018, pp. 6 and 7, s. 56(A)(2)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf) |

### Annual return and attachments

**Form 1701A** is only for individuals earning income purely from business or professional practice who used graduated rates with OSD or elected 8%. Select the rate at Item 19. [Form 1701A, Parts II and IV](https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf)

- For OSD, complete Part IV.A, Items 36 to 46. Subtract returns, allowances and discounts at 37 from sales at 36. Enter 40% of Item 38 at 39. Add other income after the deduction and calculate tax at 46.
- For 8%, complete Part IV.B, Items 47 to 56. Combine net sales and other non-operating income at 53. Enter the ₱250,000 reduction at 54 and tax at 56.
- Reconcile Part IV.C, Items 57 to 65, including prior credits, quarterly payments and Form 2307 withholding. Complete Part II, Items 20 to 30. Enter any second instalment at 23.

**Form 1701** is required for itemized deductions and for every mixed-income earner covered here. Select the rate and applicable deduction method at Items 21 and 21A. [Form 1701, Parts II and V to VII](https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf)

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
| Late filing or payment, including failure to pay a deficiency by the assessment deadline, medium or large | 25% surcharge on the amount due | [Form 2551Q guidelines, penalties](https://efps.bir.gov.ph/efps-war/EFPSWeb_war/forms2018Version/2551Q/2551q_guidelines.html) |
| Late filing or payment, including an overdue assessed deficiency, micro or small | 10% surcharge on the amount due. No amendment penalty if the original return was filed and paid on time. An audit deficiency attracts the surcharge if the audited return was late. | [RR 6-2024, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Wilful neglect to file or a false or fraudulent return, all sizes | 50% of the tax, or of the deficiency if payment preceded discovery of the falsity or fraud | [Form 2551Q guidelines](https://efps.bir.gov.ph/efps-war/EFPSWeb_war/forms2018Version/2551Q/2551q_guidelines.html) and [RR 6-2024, p. 1](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Substantial misstatement, micro or small | Unreported taxable sales or income exceeding 30% of the declared amount, or excess deductions exceeding 30% of actual deductions, constitute prima facie evidence of a false or fraudulent return. | [RR 6-2024, pp. 1 and 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Unpaid tax, medium or large | 12% per annum under s. 249, twice the 6% legal rate set by the Bangko Sentral ng Pilipinas (BSP) | [RR 21-2018](https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf) |
| Unpaid tax, micro or small | 6% per annum, equal to 50% of the s. 249 rate | [RR 6-2024, p. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Missing information return, list, record or required information, micro or small | ₱500 per failure on notice and demand, capped at ₱12,500 per calendar year | [RR 6-2024, p. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Non-fraud violations of ss. 113, 237 and 238, micro or small | A valid compromise in lieu of prosecution reduces the applicable RMO 7-2015 Annex A amount by 50%. | [RR 6-2024, p. 2](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf) |
| Carrying on business without s. 236 registration, general rule under s. 258 as amended by RA 12214, s. 24 | On conviction for each act or omission, a fine of ₱5,000 to ₱20,000 **and** imprisonment of 6 months to 2 years. Refer excise manufacturing cases separately. | [RMC 55-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025.pdf) |
| Failure to issue an invoice, s. 264(a) | A fine of ₱1,000 to ₱50,000 **and** imprisonment of 2 to 4 years | [RR 11-2024, p. 4](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2024.pdf) |

Issuing an unconverted Official Receipt instead of an invoice after 31 December 2024 counts as non-issuance. For manual or loose-leaf receipts the rule applied from 27 April 2024. For system-generated receipts, check any earlier conversion date and any approved extension of the transition deadline. [RR 11-2024, pp. 3 to 5](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2024.pdf)

Never charge deficiency and delinquency interest simultaneously. Deficiency interest runs from the prescribed payment date until full payment or issue of notice and demand, whichever comes first. Check the applicable payment deadline for delinquency interest and stop it on full payment. [RR 21-2018](https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf)

## Completion checklist

- [ ] Confirm the individual, period, registration, income sources and actual first-quarter elections.
- [ ] Reconcile invoices, billings, receipts, returns and other income. Document the threshold test by month.
- [ ] Check direct costs appear only under itemized deductions and only a purely self-employed taxpayer using 8% receives the single ₱250,000 reduction.
- [ ] Recompute cumulative income tax and any percentage tax. Reconcile VAT dates, withholding certificates and prior payments.
- [ ] Match the annual form, schedules, FS, balance and instalments to the books and statutory dates.
- [ ] Label the result as an estimate in PHP. Record unresolved facts and obtain qualified professional review before filing or acting.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| BIR Digest of RR 8-2018, pp. 1 to 3 and 5 to 7. TRAIN bands from 2023, 8% tests, mixed income, non-residents, deductions, FS, quarterly dates, instalments, Form 1905 and VAT transition | https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf | 2026-12-12 |
| BIR Digest of RR 16-2008, pp. 1 to 3. Section 34(L) OSD bases, direct costs, election, records and individual FS exemption | https://bir-cdn.bir.gov.ph/BIR/pdf/43181rr%2016-2008.pdf | 2026-12-12 |
| BIR Digest of RR 3-2024. Titles IV and V gross sales, billing, invoices and CPI adjustment of the VAT threshold | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf | 2026-12-12 |
| BIR Digest of RR 4-2024. Electronic filing, payment venues, spouses, repeal of wrong-venue penalty and withholding condition | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20(final).pdf | 2026-12-12 |
| BIR Digest of RR 6-2024, pp. 1 and 2. Micro and small taxpayer surcharges, fraud tests, interest, information failures and compromise amounts | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20(final).pdf | 2026-12-12 |
| BIR Digest of RR 7-2024. Sections 113, 235 to 238, 242 and 243 on records, registration and invoicing requirements | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%207-2024.pdf | 2026-12-12 |
| BIR RR 11-2024, ss. 2 and 3, pp. 1 to 5. COR validity, supplementary receipts, conversion, system deadlines, extensions and s. 264(a) penalties | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2024.pdf | 2026-12-12 |
| BIR Digest of RR 8-2024. Section 21(b) size bands, gross sales exclusions and notices of reclassification | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf | 2026-12-12 |
| BIR RMC 19-2024, pp. 1 to 4. Business interest, final tax adjustment, related parties, capitalisation and prepaid interest | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2019-2024.pdf | 2026-12-12 |
| BIR Digest of RR 21-2018. Section 249 legal rate, deficiency and delinquency interest periods | https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf | 2026-12-12 |
| BIR RMC 55-2025, pp. 1 and 2. CMEPA (RA 12214) s. 24, amended s. 258 registration offence, penalties and repeal of the annual fee | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025.pdf | 2026-12-12 |
| BIR Form 1701A, Item 19 and Parts II and IV. Pure business eligibility, OSD and 8% computations, credits and instalments | https://bir-cdn.bir.gov.ph/local/pdf/1701A%20Jan%202018%20v5%20with%20rates.pdf | 2026-12-12 |
| BIR Form 1701, Items 21 and 21A, Parts II and V to VII. Mixed income, direct costs, OSD, itemized schedules, NOLCO, credits and instalments | https://bir-cdn.bir.gov.ph/local/pdf/1701%20Jan%202018%20final%20with%20rates.pdf | 2026-12-12 |
| BIR Form 1701Q, Items 16 and 16A, Part V and Table 2. Initial choice, cumulative income, reduction, quarterly payments and Form 2307 | https://bir-cdn.bir.gov.ph/local/pdf/1701Q%20Jan%202018.pdf | 2026-12-12 |
| BIR Form 2551Q guidelines. Non-VAT eligibility, s. 116 rate, quarterly due date, 8% alternative and general surcharges | https://efps.bir.gov.ph/efps-war/EFPSWeb_war/forms2018Version/2551Q/2551q_guidelines.html | 2026-12-12 |

Not yet confirmed: Check the primary text of RR 10-2002 for the entertainment, amusement and recreation (EAR) ceiling percentages for sellers of goods and services, NIRC s. 250 for the general medium and large taxpayer information-return penalty and annual cap, and NIRC s. 255 for the criminal penalty text on failure to file an income tax return. RR 8-2018 confirms when VAT starts. Verify the rate for the actual supplies separately before using the July example.
