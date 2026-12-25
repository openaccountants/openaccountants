---
name: us-federal-deadlines-penalties-and-interest
description: >
  US federal filing and payment deadlines for tax year 2026 returns (filed in 2027), the late filing and late payment
  penalties under section 6651, the per partner and per shareholder penalties for late Forms 1065 and 1120-S, a summary
  of the individual and corporate estimated tax penalties, and IRS interest on unpaid tax and on penalties. Covers Forms
  1040, 1065, 1120-S, 1120 and 1041, extensions on Forms 4868 and 7004, the automatic two month extension for taxpayers
  abroad, weekend and holiday rules, disaster postponements, the 60 day minimum penalty, quarterly interest rates, and
  the relief routes (Automatic Exemption from Penalty, First Time Abate, reasonable cause, the individual 10% extension
  rule). Use for questions like "when is my return due", "what is the penalty for filing late", "how much interest do I
  owe the IRS", "does an extension give me more time to pay", "penalty for late S corp or partnership return",
  "first time abatement". Federal only.
jurisdiction: US
category: federal
domain: tax
type: situation-rules
tax_year: 2026
tier: 2
last_updated: 2026-12-14
version: "0.1"
---

# Federal filing deadlines, penalties and interest, tax year 2026 v0.1

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

**Tax year:** 2026 returns, required to be filed in 2027. Penalty dollar amounts are those for returns required to be filed in 2027 (Rev. Proc. 2025-32). Interest rates are the IRS quarterly rates published through the quarter beginning 1 January 2027.

**Answer first.** Every federal deadline question has three parts. Answer them in this order.

1. **When was it due?** Find the original due date. Then check whether a valid extension moved the *filing* date. An extension never moves the *payment* date.
2. **What penalties apply?** Late filing: 5% of the unpaid tax for each month or part month, up to 25%. Late payment: 0.5% a month, up to 25%. In a month with both, the filing penalty is reduced by the payment penalty. A return filed more than 60 days late has a minimum filing penalty of the lesser of USD 535 or 100% of the tax required to be shown (returns required to be filed in 2027). A late or incomplete Form 1065 or 1120-S also costs USD 260 per partner or shareholder per month, up to 12 months, even with no tax due.
3. **How much interest?** Interest runs on unpaid tax from the original due date to the payment date. It compounds daily, at the federal short-term rate plus 3 points, which was 8% for January to March 2027. Reasonable cause does not remove interest on tax.

Penalty relief routes: Automatic Exemption from Penalty (2025 and later returns), First Time Abate, reasonable cause and the statutory exceptions in Step 8. Route the request itself to `us-irs-collections-and-controversy`.

## Scope and who this is for

In scope: original and extended due dates, the section 6651 late filing and late payment penalties, the sections 6698 and 6699 entity return penalties, a summary of the estimated tax penalties, and interest. Returns covered: Forms 1040, 1065, 1120-S, 1120 and 1041 for calendar tax year 2026, plus 2027 estimated tax dates. Tax year 2025 amounts appear only where a late 2025 return still needs them.

Out of scope, and where it goes:

| Topic | Skill |
| --- | --- |
| Form 7004 mechanics, the section 7502 timely mailing rule, private delivery services, the corporate 90% presumption | `us-corporate-extension-form-7004-and-the` |
| Responding to a penalty notice, abatement requests, payment plans, offers, liens, levies | `us-irs-collections-and-controversy` |
| Computing the individual estimated tax penalty on Form 2210, annualized installments | `us-quarterly-estimated-tax` |
| Forms W-2 and 1099 deadlines and information return penalties | `us-1099-nec-issuance`, `us-form-941-940-payroll` |
| Payroll deposit deadlines and the failure to deposit penalty | `us-form-941-940-payroll` |
| Form 990 deadlines and penalties | `990-returns` |
| FBAR, Form 8938, Forms 5471 and 5472 penalties | `us-fbar-and-fatca-8938`, `us-form-5471-cfc-information`, `us-form-5472-foreign-owned-us` |
| Accuracy related and fraud penalties under sections 6662 and 6663 | `us-irs-collections-and-controversy` |
| State deadlines and penalties | the state's own skill |

## Ask the client first

1. **Return and year:** which form, the entity's tax year end, and whether it is a short year.
2. **Dates:** when any extension was filed and how, when the return was filed (or that it is still unfiled), and the date and amount of every payment, including withholding, estimates and extension payments. Totals alone are not enough.
3. **Tax figures:** total tax shown, or required to be shown, on the return, and the credits claimed.
4. **Owners:** for Forms 1065 and 1120-S, the number of persons who were partners or shareholders at any time during the year.
5. **Location:** whether the taxpayer's address is in a federally declared disaster area, and for an individual, whether their tax home and abode were outside the United States and Puerto Rico on the due date.
6. **History and notices:** any IRS notice (date, amounts, whether it is a notice of intent to levy), any installment agreement in effect, and the filing and penalty history for the prior three years.

## The method, step by step

### Step 1. Fix the due date

| Return (calendar year 2026) | Original due date | Extended due date | Source |
| --- | --- | --- | --- |
| Form 1065, partnership | Monday 15 March 2027 | Wednesday 15 September 2027 (Form 7004, 6 months) | [26 U.S.C. 6072(b)](https://uscode.house.gov/us/usc/t26/s6072/); [Instructions for Form 7004](https://www.irs.gov/instructions/i7004) |
| Form 1120-S, S corporation | Monday 15 March 2027 | Wednesday 15 September 2027 (Form 7004, 6 months) | same |
| Form 1040, individual | Thursday 15 April 2027 | Friday 15 October 2027 (Form 4868, 6 months) | [26 U.S.C. 6072(a)](https://uscode.house.gov/us/usc/t26/s6072/); [IRS Topic 304](https://www.irs.gov/taxtopics/tc304) |
| Form 1040, US citizen or resident whose tax home and abode are outside the United States and Puerto Rico, or on qualifying military duty abroad | Tuesday 15 June 2027, automatic, to file and pay; a statement goes with the return; interest runs from 15 April | Friday 15 October 2027 (Form 4868 box checked by 15 June) | [Treas. Reg. 1.6081-5(a)(5), (a)(6), (b)](https://www.ecfr.gov/current/title-26/section-1.6081-5); [IRS Topic 301](https://www.irs.gov/taxtopics/tc301) |
| Form 1120, C corporation | Thursday 15 April 2027 | Friday 15 October 2027 (Form 7004, 6 months) | [26 U.S.C. 6072(a)](https://uscode.house.gov/us/usc/t26/s6072/); [Instructions for Form 7004](https://www.irs.gov/instructions/i7004) |
| Form 1041, estate or trust | Thursday 15 April 2027 | Thursday 30 September 2027 (Form 7004, 5 and a half months) | [Instructions for Form 7004](https://www.irs.gov/instructions/i7004) |

| Estimated tax installment | Due date | Source |
| --- | --- | --- |
| Individuals, fourth installment for 2026 | Friday 15 January 2027 | [26 U.S.C. 6654(c)(2)](https://uscode.house.gov/us/usc/t26/s6654/) |
| Individuals, 2027 installments 1 to 3 | Thursday 15 April, Tuesday 15 June, Wednesday 15 September 2027 | same |
| Individuals, fourth installment for 2027 | Tuesday 18 January 2028: 15 January 2028 is a Saturday and 17 January is Martin Luther King Jr. Day, a District of Columbia legal holiday | same; [26 U.S.C. 7503](https://uscode.house.gov/us/usc/t26/s7503/) |
| Calendar year corporations, 2027 installments | 15 April, 15 June, 15 September and 15 December 2027 | [26 U.S.C. 6655(c)](https://uscode.house.gov/us/usc/t26/s6655/) |

Rules that move a date:

1. **Weekends and holidays.** A deadline on a Saturday, Sunday or legal holiday moves to the next day that is none of these. "Legal holiday" means a District of Columbia legal holiday, and for some filings a statewide holiday where the IRS office is. [26 U.S.C. 7503](https://uscode.house.gov/us/usc/t26/s7503/)
2. **Disaster postponements.** For a taxpayer affected by a federally declared disaster, the IRS may specify a period of up to one year that is disregarded for deciding timeliness and for interest, penalties and additions to tax. Check the IRS disaster relief list for the taxpayer's county before computing anything. [26 U.S.C. 7508A(a)](https://uscode.house.gov/us/usc/t26/s7508A/); [IRS tax relief in disaster situations](https://www.irs.gov/newsroom/tax-relief-in-disaster-situations)
3. **Fiscal years.** Forms 1065 and 1120-S: 15th day of the 3rd month after year end. Forms 1040 and 1120: 15th day of the 4th month. A C corporation with a June 30 year end gets a 6 month extension for tax years beginning in 2026 (7 months only for years beginning before 2026); use `us-corporate-extension-form-7004-and-the` for its dates. [26 U.S.C. 6072](https://uscode.house.gov/us/usc/t26/s6072/); [Instructions for Form 7004](https://www.irs.gov/instructions/i7004)
4. **Mailed returns and payments.** Use the postmark rules in `us-corporate-extension-form-7004-and-the`.

**AUDIT FLASH POINT:** Forms 4868 and 7004 extend the time to *file* only. Tax not paid by the original due date bears interest and, unless an exception applies, the late payment penalty. [IRS Topic 304](https://www.irs.gov/taxtopics/tc304); [Instructions for Form 7004](https://www.irs.gov/instructions/i7004)

### Step 2. Test the extension

1. **Individuals, Form 4868.** It must be filed (or an extension payment made and designated) by the regular due date and must show a properly estimated tax liability. A payment with the form is optional for the extension itself. [IRS Topic 304](https://www.irs.gov/taxtopics/tc304); [IRS, citizens and residents abroad, 6 month extension](https://www.irs.gov/individuals/international-taxpayers/us-citizens-and-resident-aliens-abroad-automatic-6-month-extension-of-time-to-file)
2. **Individual 10% rule.** During an automatic extension, reasonable cause for the late payment penalty is presumed if the balance unpaid at the regular due date is no more than 10% of the tax shown on the return, and that balance is remitted with the return, filed by the extended date. Interest is still due. [Treas. Reg. 301.6651-1(c)(3)](https://www.ecfr.gov/current/title-26/section-301.6651-1)
3. **Corporations, Form 7004.** The extension's validity and the corporate penalty presumption depend on the estimate and payment; use `us-corporate-extension-form-7004-and-the`.
4. **Late extension.** An extension requested after the regular due date gives no extension. Count lateness from the original date. [IRS Topic 304](https://www.irs.gov/taxtopics/tc304)

### Step 3. Identify which penalties apply

| Situation | Penalty | Base | Source |
| --- | --- | --- | --- |
| Return filed late | Failure to file, 6651(a)(1) | Tax required to be shown, less tax paid and credits claimable by the payment due date | [26 U.S.C. 6651(a)(1), (b)(1)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Tax shown on the return paid late | Failure to pay, 6651(a)(2) | Unpaid tax shown on the return | same |
| Additional tax assessed and not paid after notice and demand | Failure to pay, 6651(a)(3) | The assessed amount, if not paid within 21 calendar days of notice and demand (10 business days if USD 100,000 or more) | same |
| Form 1065 late, or filed without the required information | 6698 | Persons who were partners during any part of the year, per month, up to 12 months | [26 U.S.C. 6698](https://uscode.house.gov/us/usc/t26/s6698/) |
| Form 1120-S late, or filed without the required information | 6699 | Persons who were shareholders during any part of the year, per month, up to 12 months | [26 U.S.C. 6699](https://uscode.house.gov/us/usc/t26/s6699/) |
| Estimated tax underpaid | 6654 (individuals), 6655 (corporations) | Each underpaid installment, for the period it was short | [26 U.S.C. 6654](https://uscode.house.gov/us/usc/t26/s6654/); [26 U.S.C. 6655](https://uscode.house.gov/us/usc/t26/s6655/) |

### Step 4. Compute late filing and late payment

1. **Count months.** Where the due date is not the last day of a month, each month runs to the same date in the next month, and any fraction counts as a full month. A return due 15 April and filed 10 June is two months late (16 April to 15 May, then 16 May to 10 June). [Treas. Reg. 301.6651-1(b)](https://www.ecfr.gov/current/title-26/section-301.6651-1)
2. **Failure to file:** 5% of the net amount due for each month or fraction, up to 25%. [26 U.S.C. 6651(a)(1)](https://uscode.house.gov/us/usc/t26/s6651/)
3. **Failure to pay:** 0.5% of the unpaid tax for each month or fraction, up to 25%. Recompute the base after each payment. [26 U.S.C. 6651(a)(2)](https://uscode.house.gov/us/usc/t26/s6651/)
4. **Overlap:** for any month where both apply, the failure to file amount is reduced by the failure to pay amount, so the ordinary rates become 4.5% plus 0.5%. [26 U.S.C. 6651(c)(1)](https://uscode.house.gov/us/usc/t26/s6651/)
5. **Minimum, more than 60 days late:** for an income tax return filed more than 60 days late (counting extensions), the failure to file penalty is at least the lesser of USD 535 or 100% of the tax required to be shown, for returns required to be filed in 2027. Returns due in 2026 use USD 525. The minimum does not apply when the failure is due to reasonable cause. [Rev. Proc. 2025-32, section 4.52](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf); [IRS failure to file penalty](https://www.irs.gov/payments/failure-to-file-penalty)
6. **Changed rates.** An individual who filed on time (including extensions) pays 0.25% a month instead of 0.5% for months an installment agreement is in effect. The payment penalty rises to 1% a month starting after the earlier of 10 days after a notice of intent to levy, or a notice and demand for immediate payment. A fraudulent failure to file is 15% a month, up to 75%. [26 U.S.C. 6651(d), (f), (h)](https://uscode.house.gov/us/usc/t26/s6651/)
7. **No balance due:** with no unpaid tax, the 6651 penalties are zero. The 6698 and 6699 penalties still apply to Forms 1065 and 1120-S.

### Step 5. Partnership and S corporation returns

The monthly penalty is USD 260 times the number of persons who were partners (or shareholders) during any part of the taxable year, for each month or fraction the failure continues, up to 12 months. It applies to a late return and to a return that fails to show the required information. Reasonable cause removes it. USD 260 is the inflation adjusted amount for returns required to be filed in 2027; the statute's base is USD 195. [26 U.S.C. 6698(a), (b)](https://uscode.house.gov/us/usc/t26/s6698/); [26 U.S.C. 6699(a), (b)](https://uscode.house.gov/us/usc/t26/s6699/); [Rev. Proc. 2025-32, sections 4.55 and 4.56](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf)

### Step 6. Estimated tax penalties (summary)

1. **Individuals, section 6654.** No penalty if the tax shown, less withholding, is under USD 1,000, or if the prior year was a 12 month year with no tax liability and the person was a US citizen or resident all that year. Otherwise the required annual payment is the lesser of 90% of the current year's tax or 100% of the prior year's tax. The prior year route needs a 12 month prior year and a filed return. It becomes 110% if prior year AGI exceeded USD 150,000 (USD 75,000 married filing separately). Farmers and fishermen use 66 2/3% instead of 90%. Waivers exist for casualty or disaster, and for retirement after 62 or disability with reasonable cause. Compute on Form 2210 with `us-quarterly-estimated-tax`. [26 U.S.C. 6654(d), (e), (i)](https://uscode.house.gov/us/usc/t26/s6654/)
2. **Corporations, section 6655.** No penalty if the tax is under USD 500. The required annual payment is the lesser of 100% of current year tax or 100% of prior year tax. The prior year route needs a 12 month year and a filed return showing a liability. It is not available to a large corporation, one with taxable income of USD 1,000,000 or more in any of the 3 preceding years, except as section 6655(d)(2)(B) allows for the first installment. Compute on Form 2220. [26 U.S.C. 6655(d), (f), (g)](https://uscode.house.gov/us/usc/t26/s6655/)
3. **No daily compounding.** Sections 6654 and 6655 are figured without daily compounding. [26 U.S.C. 6622(b)](https://uscode.house.gov/us/usc/t26/s6622/)

### Step 7. Interest

1. **Start and end.** Interest runs from the last date prescribed for payment, determined without regard to any extension of time for payment or installment agreement, to the date paid. [26 U.S.C. 6601(a), (b)(1)](https://uscode.house.gov/us/usc/t26/s6601/)
2. **Rate.** Underpayment rate: the federal short-term rate plus 3 percentage points, set each quarter, compounded daily. [26 U.S.C. 6621(a)(2)](https://uscode.house.gov/us/usc/t26/s6621/); [26 U.S.C. 6622(a)](https://uscode.house.gov/us/usc/t26/s6622/)
3. **Interest on penalties.** Interest on the 6651(a)(1) failure to file penalty and on the accuracy related penalties in part II of subchapter A of chapter 68 runs from the return due date *including* extensions. Interest on other penalties, including failure to pay, runs only if the penalty is not paid within 21 calendar days of notice and demand (10 business days if USD 100,000 or more), and then from the notice and demand date. [26 U.S.C. 6601(e)(2)](https://uscode.house.gov/us/usc/t26/s6601/)
4. **Large corporate underpayments.** For a C corporation underpayment over USD 100,000 for a period, the add on is 5 points instead of 3, from the 30th day after the earlier of the first letter of proposed deficiency allowing an Appeals review or the deficiency notice. [26 U.S.C. 6621(c)](https://uscode.house.gov/us/usc/t26/s6621/)
5. **Relief.** When a penalty is reduced or removed, the IRS reduces or removes the interest on it. Interest on the tax itself is still owed. [IRS administrative penalty relief](https://www.irs.gov/payments/administrative-penalty-relief)

### Step 8. Relief

| Route | What it covers | Action | Source |
| --- | --- | --- | --- |
| Automatic Exemption from Penalty (AEP) | Failure to file, failure to pay and failure to deposit, for 2025 and later tax year returns and 2026 and later quarterly returns. Returns listed: Forms 1040, 1065, 1120, 940, 941, 943, 944, 945 and CT-1. The same return type must have been filed on time for the prior 3 years (or 12 quarters), with no penalty assessed other than estimated tax (or one later abated for reasonable cause or IRS error). Businesses must not have had failure to deposit waived 4 or more times in the prior 3 years, and the penalty must not be for avoiding EFTPS | None. The IRS applies it and sends a notice. The IRS says the failure to pay penalty does not accrue on unpaid tax under AEP | [IRS administrative penalty relief](https://www.irs.gov/payments/administrative-penalty-relief) |
| First Time Abate (FTA) | The same three penalties, with a clean 3 year history, where AEP does not apply | Call the number on the notice, or send a written statement or Form 843. Under FTA the failure to pay penalty can keep accruing until the tax is paid | same |
| Not eligible for AEP | Event based or one time filers, the daily delinquency penalty, information returns that depend on another filing | Test FTA or reasonable cause | same |
| Reasonable cause | Any 6651, 6698 or 6699 penalty, on documented facts | Route to `us-irs-collections-and-controversy` | [26 U.S.C. 6651(a)](https://uscode.house.gov/us/usc/t26/s6651/); [26 U.S.C. 6698(a)](https://uscode.house.gov/us/usc/t26/s6698/) |
| Statutory exceptions | The individual 10% extension rule (Step 2) and the 6654(e) exceptions and waivers (Step 6) | Apply them in the computation | [Treas. Reg. 301.6651-1(c)(3)](https://www.ecfr.gov/current/title-26/section-301.6651-1); [26 U.S.C. 6654(e)](https://uscode.house.gov/us/usc/t26/s6654/) |

### Rates, bands and thresholds

| Item | Amount | Applies to | Source |
| --- | --- | --- | --- |
| Failure to file | 5% a month or fraction, maximum 25% | All years | [26 U.S.C. 6651(a)(1)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Failure to pay | 0.5% a month or fraction, maximum 25% | All years | [26 U.S.C. 6651(a)(2)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Both in one month | Failure to file reduced by failure to pay (4.5% plus 0.5%) | All years | [26 U.S.C. 6651(c)(1)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Minimum failure to file, income tax return more than 60 days late | Lesser of USD 535 or 100% of tax required to be shown | Returns required to be filed in 2027 | [Rev. Proc. 2025-32, section 4.52](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Same minimum | Lesser of USD 525 or 100% of the underpayment | Returns due after 31 December 2025 (the IRS page lists no separate 2027 amount yet) | [IRS failure to file penalty](https://www.irs.gov/payments/failure-to-file-penalty) |
| Form 1065 or 1120-S late or incomplete | USD 260 per partner or shareholder per month, maximum 12 months | Returns required to be filed in 2027 | [Rev. Proc. 2025-32, sections 4.55 and 4.56](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Failure to pay during an installment agreement | 0.25% a month, individual who filed on time | All years | [26 U.S.C. 6651(h)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Failure to pay after notice of intent to levy | 1% a month | All years | [26 U.S.C. 6651(d)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Fraudulent failure to file | 15% a month, maximum 75% | All years | [26 U.S.C. 6651(f)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Underpayment interest, 2026 | 7% (January to March), 6% (April to June), 7% (July to September), 7% (October to December) | Calendar 2026 | [IRS quarterly interest rates](https://www.irs.gov/payments/quarterly-interest-rates) |
| Large corporate underpayment interest, 2026 | 9%, 8%, 9%, 9% by quarter | Calendar 2026, C corporation underpayments over USD 100,000 | same |
| Underpayment interest, January to March 2027 | 8% | First quarter 2027 | [IR-2026-144](https://www.irs.gov/newsroom/interest-rates-increase-for-the-first-quarter-of-2027) |
| Large corporate underpayment interest, January to March 2027 | 10% | First quarter 2027 | same |
| Overpayment interest, January to March 2027 | 8% (7% corporations; 5.5% on the part of a corporate overpayment over USD 10,000) | First quarter 2027 | same |
| Individual estimated tax, no penalty | Tax shown less withholding under USD 1,000 | All years | [26 U.S.C. 6654(e)(1)](https://uscode.house.gov/us/usc/t26/s6654/) |
| Individual safe harbor, higher income | 110% of prior year tax if prior year AGI over USD 150,000 (USD 75,000 married filing separately) | All years | [26 U.S.C. 6654(d)(1)(C)](https://uscode.house.gov/us/usc/t26/s6654/) |
| Corporate estimated tax, no penalty | Tax under USD 500 | All years | [26 U.S.C. 6655(f)](https://uscode.house.gov/us/usc/t26/s6655/) |
| Large corporation | Taxable income of USD 1,000,000 or more in any of the 3 preceding years | All years | [26 U.S.C. 6655(g)(2)](https://uscode.house.gov/us/usc/t26/s6655/) |

The USD 535, USD 525 and USD 260 amounts are inflation adjusted and depend on the year the return is required to be filed, not the tax year label. Check the new revenue procedure before using them for another filing year.

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Return filed exactly 60 days late | The minimum does not apply; it needs more than 60 days |
| Return late but all tax paid on time | No 6651 penalty. Forms 1065 and 1120-S still carry the 6698 or 6699 penalty |
| Refund return filed late | No 6651 penalty. Check the refund claim period before promising the refund |
| Form 4868 filed, 92.5% of the tax paid by 15 April, balance remitted with the return by 15 October | Late payment penalty presumed excused; interest on the balance still due. [Treas. Reg. 301.6651-1(c)(3)](https://www.ecfr.gov/current/title-26/section-301.6651-1) |
| Form 4868 filed, 85% paid by 15 April | No presumption: late payment penalty on the unpaid balance from 15 April; no late filing penalty if filed by 15 October. [Treas. Reg. 301.6651-1(c)(3)](https://www.ecfr.gov/current/title-26/section-301.6651-1) |
| Taxpayer abroad on 15 April | Automatic extension to 15 June to file and pay, with a statement attached; interest from 15 April |
| Address in a disaster area | Apply the IRS postponement first; it changes timeliness, penalties and interest |
| Extension requested after the due date | No extension; count from the original date |

### Defaults when a fact is missing

| Missing fact | Default, and flag it |
| --- | --- |
| Exact payment dates | Do not compute. Ask for an IRS account transcript, which shows posted dates |
| Whether an extension was filed | Treat as none, flag it, and check the transcript |
| Number of partners or shareholders | Ask. Count everyone who held an interest during any part of the year |
| Interest rate for a quarter not yet published | Do not estimate. Compute through the last published quarter and hold the rest |
| Prior three year history | Do not promise AEP or FTA. Get the transcripts |

### Red flags to raise with the client

| Flag | Why it matters |
| --- | --- |
| "I filed an extension, so I pay in October" | Interest and the late payment penalty run from the original due date |
| Return held back because the client cannot pay | The filing penalty is ten times the monthly payment penalty. File on time and pay what is possible |
| Partnership or S corporation with no income filed late | The per owner penalty applies with zero tax and grows each month |
| Notice of intent to levy received | The payment penalty rate rises to 1%. Route to `us-irs-collections-and-controversy` at once. [26 U.S.C. 6651(d)](https://uscode.house.gov/us/usc/t26/s6651/) |
| Skipped estimates in a high income year | The 110% prior year rule applies above USD 150,000 prior year AGI. [26 U.S.C. 6654(d)(1)(C)](https://uscode.house.gov/us/usc/t26/s6654/) |

## Worked cases

These cases are fictional and show arithmetic before any relief.

**Case 1, late individual return, tax year 2025.** The return was due Wednesday 15 April 2026. Tax shown is USD 9,500 and withholding is USD 8,000, leaving USD 1,500 unpaid. There was no extension. The return was filed and USD 1,500 paid on Friday 14 August 2026.

1. Months late: 16 April to 15 May, 16 May to 15 June, 16 June to 15 July, 16 July to 14 August. Four months.
2. Failure to pay: USD 1,500 × 0.5% × 4 = USD 30.
3. Failure to file by rate: USD 1,500 × 4.5% × 4 = USD 270. The return was 121 days late, so the minimum applies. A 2025 return is due in 2026, so the minimum is the lesser of USD 525 and USD 1,500: USD 525. Failure to file is USD 525.
4. Penalties before relief: USD 555.
5. Interest on the USD 1,500: 76 days at 6% (15 April to 30 June 2026) and 45 days at 7% (to 14 August 2026), compounded daily on a 365 day year, about USD 32.02. The IRS's own factor tables may differ by cents. Interest on the USD 525 penalty runs separately from 15 April 2026.
6. Relief check: this is a 2025 Form 1040, so if the 2022 to 2024 returns were filed on time with no penalties, AEP removes the USD 555 automatically and the interest on it.

```oa-check
name: Late 2025 individual return, penalties before relief
inputs:
  unpaid: 1500
  months: 4
  minimum_2026: 525
steps:
  - ftp: unpaid * 0.005 * months
  - ftf_rate_based: min(unpaid * 0.045 * months, unpaid * 0.25)
  - ftf: max(ftf_rate_based, min(minimum_2026, unpaid))
  - total: ftp + ftf
expected:
  ftp: 30.00
  ftf_rate_based: 270.00
  ftf: 525.00
  total: 555.00
```

**Case 2, late S corporation return, and the decision to extend.** A calendar year S corporation had three shareholders during 2026 and owes no tax. Option A: no Form 7004; the return is filed Monday 10 May 2027, two months after 15 March (16 March to 15 April, then 16 April to 10 May). Penalty: USD 260 × 3 × 2 = USD 1,560. Option B: Form 7004 filed by 15 March and the return filed by 15 September 2027. Penalty: zero. The figure that decides it is the number of shareholders times USD 260 for each month: a timely Form 7004 is always worth filing when the return may be late. The IRS relief page lists Form 1120 for AEP and does not name Form 1120-S, so test FTA or reasonable cause for Option A.

```oa-check
name: S corporation, no extension against a timely Form 7004
inputs:
  per_person_month: 260
  shareholders: 3
  months_late_without_extension: 2
  months_late_with_extension: 0
steps:
  - penalty_without_extension: per_person_month * shareholders * min(months_late_without_extension, 12)
  - penalty_with_extension: per_person_month * shareholders * min(months_late_with_extension, 12)
  - saving: penalty_without_extension - penalty_with_extension
expected:
  penalty_without_extension: 1560.00
  penalty_with_extension: 0.00
  saving: 1560.00
```

**Case 3, individual extension and the 10% rule, tax year 2026.** Tax shown is USD 20,000. By 15 April 2027 the taxpayer paid USD 18,500 through withholding, estimates and an extension payment, and Form 4868 was filed on time. The return and the USD 1,500 balance go in on Wednesday 1 September 2027. No late filing penalty: the return is within the extension. The balance is 7.5% of the tax shown, no more than 10%, and is remitted with the return, so the late payment penalty is presumed excused. Interest on USD 1,500 runs from 15 April to 1 September 2027; hold the figure until the IRS publishes the April to September 2027 rates.

```oa-check
name: Form 4868 ten percent presumption test
inputs:
  tax_shown: 20000
  paid_by_due_date: 18500
steps:
  - balance: tax_shown - paid_by_due_date
  - balance_share: balance / tax_shown
expected:
  balance: 1500.00
  balance_share: 0.075
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-DPI-NOTICE | Client has a penalty notice and wants it removed | Compute here, then route the request to `us-irs-collections-and-controversy` |
| R-DPI-LEVY | Notice of intent to levy, lien, or passport certification | Refer at once to `us-irs-collections-and-controversy`; deadlines run from the notice |
| R-DPI-FRAUD | Signs of intentional nonfiling or fraud | Stop and refer to a tax attorney. Check this point with one of our partner accountants |
| R-DPI-RATE | Interest for a quarter whose rate is not published | Do not estimate; hold the figure |
| R-DPI-OTHER | Information returns, payroll deposits, FBAR, international forms, state penalties | Use the skills in the scope table |

## Filing and payment

| Action | Channel | Deadline |
| --- | --- | --- |
| Individual extension | Form 4868 by e-file or paper, or an electronic payment designated as an extension payment | Regular due date of the return |
| Business extension | Form 7004 | Regular due date of the return |
| Pay the balance | IRS Direct Pay, EFTPS, debit or credit card, or with the e-filed return | Regular due date, whatever the extension |
| Statement for the automatic extension abroad | Attach to the return | With the return |

Sources: [IRS Topic 304](https://www.irs.gov/taxtopics/tc304); [Instructions for Form 7004](https://www.irs.gov/instructions/i7004); [Treas. Reg. 1.6081-5(b)](https://www.ecfr.gov/current/title-26/section-1.6081-5).

## Completion checklist

- [ ] Original due date fixed, with the weekend, holiday and disaster postponement checks done.
- [ ] Extension validity tested; for a corporation, the estimate and payment conditions checked.
- [ ] Payment dates and amounts taken from the transcript.
- [ ] Months counted, including part months.
- [ ] Overlap reduction and the 60 day minimum applied with the amount for the filing year.
- [ ] 6698 or 6699 checked for Forms 1065 and 1120-S.
- [ ] Interest computed only through published quarters.
- [ ] AEP, FTA, the 10% extension rule and reasonable cause considered before a final figure.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Rev. Proc. 2025-32, sections 4.52 (USD 535, returns required to be filed in 2027), 4.55 and 4.56 (USD 260) | https://www.irs.gov/pub/irs-drop/rp-25-32.pdf | 2026-12-14 |
| 26 U.S.C. 6651, subsections (a), (b)(1), (c)(1), (d), (f), (h) | https://uscode.house.gov/us/usc/t26/s6651/ | 2026-12-14 |
| 26 U.S.C. 6654, subsections (c)(2), (d)(1), (e), (i) | https://uscode.house.gov/us/usc/t26/s6654/ | 2026-12-14 |
| 26 U.S.C. 6655, subsections (c), (d), (f), (g)(2) | https://uscode.house.gov/us/usc/t26/s6655/ | 2026-12-14 |
| 26 U.S.C. 6601, subsections (a), (b)(1), (e)(2) | https://uscode.house.gov/us/usc/t26/s6601/ | 2026-12-14 |
| 26 U.S.C. 6621, subsections (a)(2), (c) | https://uscode.house.gov/us/usc/t26/s6621/ | 2026-12-14 |
| 26 U.S.C. 6622, subsections (a), (b) | https://uscode.house.gov/us/usc/t26/s6622/ | 2026-12-14 |
| 26 U.S.C. 6698, subsections (a), (b), (e) | https://uscode.house.gov/us/usc/t26/s6698/ | 2026-12-14 |
| 26 U.S.C. 6699, subsections (a), (b) | https://uscode.house.gov/us/usc/t26/s6699/ | 2026-12-14 |
| 26 U.S.C. 6072, subsections (a), (b), (c) | https://uscode.house.gov/us/usc/t26/s6072/ | 2026-12-14 |
| 26 U.S.C. 7503, weekend and holiday rule, definition of legal holiday | https://uscode.house.gov/us/usc/t26/s7503/ | 2026-12-14 |
| 26 U.S.C. 7508A, subsections (a) and (e) | https://uscode.house.gov/us/usc/t26/s7508A/ | 2026-12-14 |
| Treas. Reg. 301.6651-1, paragraphs (b) and (c)(3) | https://www.ecfr.gov/current/title-26/section-301.6651-1 | 2026-12-14 |
| Treas. Reg. 1.6081-5, paragraphs (a)(5), (a)(6), (b) to (e) | https://www.ecfr.gov/current/title-26/section-1.6081-5 | 2026-12-14 |
| Instructions for Form 7004, maximum extension period and payment warning | https://www.irs.gov/instructions/i7004 | 2026-12-14 |
| IRS Topic 304, extensions of time to file (the passages on how to request and that it is not an extension to pay) | https://www.irs.gov/taxtopics/tc304 | 2026-12-14 |
| IRS Topic 301, the passage on the automatic 2 month extension abroad | https://www.irs.gov/taxtopics/tc301 | 2026-12-14 |
| IRS, citizens and residents abroad, 6 month extension (the passage on a properly estimated liability) | https://www.irs.gov/individuals/international-taxpayers/us-citizens-and-resident-aliens-abroad-automatic-6-month-extension-of-time-to-file | 2026-12-14 |
| IRS failure to file penalty page, minimum penalty table | https://www.irs.gov/payments/failure-to-file-penalty | 2026-12-14 |
| IRS quarterly interest rates page, 2026 rates | https://www.irs.gov/payments/quarterly-interest-rates | 2026-12-14 |
| IR-2026-144, rates for the quarter beginning 1 January 2027 | https://www.irs.gov/newsroom/interest-rates-increase-for-the-first-quarter-of-2027 | 2026-12-14 |
| IRS administrative penalty relief, FTA and AEP | https://www.irs.gov/payments/administrative-penalty-relief | 2026-12-14 |
| IRS tax relief in disaster situations, index of current postponements | https://www.irs.gov/newsroom/tax-relief-in-disaster-situations | 2026-12-14 |

Not yet confirmed: whether AEP covers Form 1120-S (the IRS page lists Forms 1040, 1065 and 1120); the IRS small partnership relief under Rev. Proc. 84-35 and IRM 20.1.2 (not read, so left out of the guidance); Treas. Reg. 1.6081-4 (the eCFR page did not open; the Form 4868 rules above rest on IRS Topic 304 and the IRS abroad extension page); the IRS failure to file page did not yet list the USD 535 amount for returns due in 2027, so Rev. Proc. 2025-32 is followed; underpayment rates for April 2027 onward are not yet published.
