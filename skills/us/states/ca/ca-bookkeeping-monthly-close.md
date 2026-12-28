---
name: ca-bookkeeping-monthly-close
description: >
  Use this skill whenever an AI must perform California bookkeeping or a monthly
  close from bank, card, payroll, merchant-processor, marketplace, invoice, or
  receipt records for a sole proprietor, disregarded single-member LLC,
  partnership, multi-member LLC, S corporation, C corporation, employer, or
  operating nonprofit. It covers US-CA chart-of-accounts mapping, balanced
  journals, bank and processor reconciliations, FTB, CDTFA, EDD, and Secretary
  of State control accounts, financial statements, compliance calendars, and
  tax-return handoff schedules for tax year 2026. Trigger on California
  bookkeeping, monthly close, trial balance, payroll-tax reconciliation,
  sales-tax clearing, or agency-control questions. It does not prepare returns
  or give legal advice.
version: 1.1
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
depends_on:
  - bookkeeping-workflow-base
category: bookkeeping
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-04
tier: 1
domain: bookkeeping
type: situation-rules
---

# California Bookkeeping and Monthly Close

> **Source-cited, accountant-approved.** Built from the FTB, CDTFA, EDD, Secretary of State and
> IRS pages listed under Sources, read on 2026-12-04. Reviewed and approved by Raz Gasparyan on 2026-12-04.
> This guide is general bookkeeping reference material for AI-assisted
> workflows. A credentialed California reviewer must review the working papers
> before a return is prepared, a payment is made, a journal is posted to a
> client ledger, or a compliance position is taken.

**11 December correction scope.** The review statement above records the 4 December version. The amendments below preserve that history and the review fields; they do not represent a new human attestation. Ordinary tax references are conditional on the legally established entity, employer, payee, accounting period and applicable exceptions. An unresolved legal classification needs the owning tax method or a partner accountant, not an assumed bank-feed label.

## Scope

### What this file is

This is the California companion to the universal
[bookkeeping-workflow-base](../../../global/methods/bookkeeping-workflow-base.md).
It supplies the California chart of accounts, management-reporting layout,
transaction patterns, agency-control reconciliations, 2026 calendar inputs, and
tax-return handoff rules that the base requires. The base supplies the
nine-step close, three classification tiers, five core outputs, and twelve
integrity checks.

This guide is a bookkeeping and working-paper guide. It does not calculate or
file a California or federal return, choose an entity classification, decide
worker status, decide whether a sale is taxable, give employment-law advice,
respond to a notice, or resolve an audit. California rules are separated from
federal inputs. When a federal or California tax skill is loaded, that skill
owns the tax computation; this guide owns the ledger tie-out and handoff.

**Tax-year coverage.** The control-account rules and cited 2026 figures in this
guide were checked against the agency pages on 2026-12-04. Rates, assigned
filing frequencies, agency notices, and deadlines can change. Refresh the linked
agency source before using a number in a client workpaper.

### In scope

Use this guide for:

- Sole proprietors.
- Disregarded single-member LLCs (SMLLCs).
- Multi-member LLCs and partnerships.
- S corporations and C corporations.
- California employers and entities with California payroll.
- Operating nonprofits with ordinary revenue and expense streams. Full fund
  accounting, donor-restricted fund releases, and grant compliance are outside
  this guide.
- Calendar-year or fiscal-year monthly closes, provided the entity year-end is
  confirmed before the calendar is built.
- Bank, credit-card, merchant-processor, marketplace, invoice, receipt,
  payroll-register, and general-journal data.

The close produces a balanced trial balance, a profit and loss statement, a
balance sheet, a transaction register, a reviewer brief, California agency
control reconciliations, a compliance calendar, tax-return handoff schedules,
and a missing-information report.

## Ask the client first

Read the records supplied before asking. Ask only for what the records cannot
show:

- The entity type, Secretary of State file number, formation or registration
  date, and whether the entity is a disregarded SMLLC, partnership, S
  corporation, C corporation, or operating nonprofit.
- The tax year and fiscal year-end, the accounting basis the reviewer wants
  (cash, tax basis, or accrual), and the prior trial balance or opening
  balances.
- Every bank, card, processor, and marketplace account, with statements and
  settlement reports for the period.
- The payroll provider, the EDD employer account number, the employer's UI rate
  notice (DE 2088 or e-Services), and the deposit schedule EDD and the IRS
  assigned.
- The CDTFA account number, the filing frequency CDTFA assigned, and any
  marketplace facilitator statements.
- FTB vouchers and confirmations for Forms 3522, 3536, 3893, 100-ES or 540-ES,
  and Forms 592 or 592-B, each with its tax year.
- Owner, member, or shareholder transfers, loans, and any personal spending
  through business accounts.
- The reviewer's materiality threshold for the period.

## The method, step by step

1. Load the [bookkeeping-workflow-base](../../../global/methods/bookkeeping-workflow-base.md)
   and run its nine steps. This guide fills the California slots.
2. Confirm the entity, tax year, fiscal year-end, and accounting basis in the
   base's Step 4 before any calendar, equity account, or due date is chosen.
3. Build the compliance calendar from the agency sources below, keyed to the
   confirmed year-end and the filing frequencies the agencies assigned.
4. Map the client's ledger to the California chart of accounts, showing the
   client code beside this guide's code where they differ.
5. Classify every source line with the classification rules and the supplier
   patterns, as Tier 1, Tier 2, or Tier 3 under the base, or exclude it with a
   reason.
6. Reconcile every bank and card statement, then roll forward each processor
   and marketplace clearing account to the settlement reports.
7. Roll forward the FTB, CDTFA, EDD, Secretary of State, and IRS control
   accounts and record every difference.
8. Produce the five base outputs and the California schedules (Outputs 6 to 11).
9. Run the base's twelve checks and the California self-checks, then hand the
   tax-return package to the reviewer.

## Rates, bands and thresholds

These facts are used to set up reconciliations. They are not a return
calculation. If a tax skill or the current official source gives a different
year-specific value, stop and escalate the difference.

| Control fact | 2026 value or rule | Source and treatment |
| --- | --- | --- |
| California statewide sales and use tax base | 7.25 percent base statewide rate; district taxes vary by location. | [CDTFA Publication 51](https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm). Use the current CDTFA rate lookup in the sales-tax workpaper; do not apply 7.25% to every transaction. |
| CDTFA filing frequency | CDTFA assigns quarterly prepay, quarterly, monthly, fiscal yearly, or yearly, based on reported sales tax or anticipated taxable sales at registration; a due date on a weekend or state holiday moves to the next business day. | [CDTFA Publication 51](https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm). Record the assigned frequency from the account; never infer it. |
| Marketplace economic-nexus test | Combined sales of tangible personal property for delivery in California by the retailer and related persons exceeding $500,000 in the preceding or current calendar year. | [CDTFA Marketplace Facilitator Act guide](https://www.cdtfa.ca.gov/industry/MPFAct.htm). The guide does not decide nexus or taxability; it flags the threshold for reviewer review. |
| California LLC annual tax | $800 for a non-corporate-taxed LLC doing business in California or organized/registered here, subject to statutory exemptions. Form 3522 is ordinarily due on the 15th day of the 4th month from the start of its legally established tax year. The first SOS month counts as month 1. An existing foreign LLC has a separate home-state formation/tax-year rule and can owe payment immediately when its California entry is after that due date; do not restart its year at registration. The 2021–2023 first-year waiver does not cover a 2026 start. | [FTB limited liability company](https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html) and [FTB business due dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html). Post the payment against the FTB LLC-tax control, not automatically to expense. |
| California LLC fee | Estimated with Form 3536 by the 15th day of the 6th month of the current tax year; the fee itself is due on the Form 568 return due date. The fee amount is set from the FTB fee chart, not in this guide. | [FTB business due dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html). Keep the estimated fee in the FTB LLC-fee control. |
| Corporation minimum franchise tax | $800 ordinary minimum for taxable S and C corporations, subject to statutory exceptions; it is not an extra surcharge on a larger franchise tax. A qualifying corporation incorporating or qualifying from 2000 onward can have first-taxable-year minimum relief while income-based tax remains. Do not extend that relief to an LLC or an excluded/reorganized entity. | [FTB business due dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html). Hold in the FTB corporation-tax control until the reviewer supplies the tax entry. |
| PTE elective tax | 9.3% of qualified net income. Where the taxable year includes June 15, Payment 1 is due on or before that date: the greater of $1,000 or 50% of the PTE elective tax paid for the prior taxable year. Payment 2 is due by the original return due date without extensions. For 2026 to 2030, a short or missed installment does not itself invalidate the election. A June-payment shortfall reduces each affected owner's credit by 12.5% of that owner's statutory share of the June shortfall; a later payment does not cure that reduction. Do not apply this particular reduction to the return-balance shortfall or invent an allocation. A short taxable year that does not include June 15 has no June installment requirement. | [FTB PTE elective tax](https://www.ftb.ca.gov/file/business/credits/pass-through-entity-elective-tax/). This guide only reconciles the payment and handoff; the PTE skill or reviewer computes it. |
| EDD UI | 2026 schedule F+, with rates from 1.5% to 6.2%; an ordinary new employer is assigned 3.4% for two to three years, subject to successor and statutory maximum-rate exceptions. Establish the employer population and actual notice first. | [EDD rates and withholding](https://edd.ca.gov/en/Payroll_Taxes/Rates_and_Withholding). Use the employer's DE 2088 or e-Services rate for the journal. |
| EDD UI and ETT wage limit | First $7,000 of subject wages per employee per calendar year. | [2026 Employer Guide DE 44](https://edd.ca.gov/pdf_pub_ctr/de44.pdf). Track employee-level wage-limit exhaustion in the payroll workpaper. |
| EDD ETT | 0.1% of the first $7,000 of each employee's wages for employers to which ETT applies. | [EDD rates and withholding](https://edd.ca.gov/en/Payroll_Taxes/Rates_and_Withholding). Do not apply when the employer's notice or EDD guidance says the employer is exempt. |
| EDD SDI | 1.3% for 2026 state-plan SDI subject wages, withheld from the employee; no taxable wage cap since January 1, 2024. Gross pay is not automatically SDI subject pay; establish coverage, exclusions and any voluntary-plan treatment before the tie-out. | [EDD rates and withholding](https://edd.ca.gov/en/Payroll_Taxes/Rates_and_Withholding) and [EDD taxable wages](https://edd.ca.gov/en/payroll_taxes/Determine_Taxable_Wages). |
| EDD PIT withholding | No universal rate belongs in the chart of accounts. Use the employee's DE 4 and the current EDD withholding schedules. | [EDD rates and withholding](https://edd.ca.gov/en/Payroll_Taxes/Rates_and_Withholding). |
| EDD PIT and SDI deposit schedule | UI and ETT are quarterly. SDI follows PIT deposit timing regardless of the SDI amount. Use the actual federal deposit category and California PIT accumulation: for the monthly/quarterly/annual category, PIT of $350 or more in one month or cumulatively over two or more months requires payment by the 15th of the following month. Federal next-day or semi-weekly status AND PIT above $400 triggers the corresponding accelerated rule. For semi-weekly deposits, Wednesday–Friday paydays lead to the following Wednesday, and Saturday–Tuesday to the following Friday, subject to the three-business-day/holiday rule. Keep initiation and settlement dates distinct; unresolved category or arrival rules remain a payroll-review hold. | [EDD timely payroll tax deposits](https://edd.ca.gov/en/Payroll_Taxes/Timely_Payroll_Tax_Deposits). Read the schedule from EDD and the IRS; never infer it from the bank feed. |
| FTB Form 592 withholding threshold | Within the independently established nonresident nonwage withholding population, withholding other than backup withholding is optional on the first $1,500 of California-source calendar-year payments and must begin once that total exceeds $1,500. This does not classify every payment or establish the correct return form. | [2026 Form 592 instructions](https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html). Tie the payee ledger to the withholding control. |
| California backup withholding | 7% when the federal-backup and California-source gateways apply, subject to the stated payment exceptions. No minimum, reduction or waiver applies to required California backup withholding. Ordinary dividend/interest payments and a financial institution’s release of loan funds in its ordinary business are among the stated exceptions; obtain the actual payee/payment classification. | [2026 Form 592 instructions](https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html). Use a separate withholding control and refer classification questions to the reviewer. |
| Form 592 remittance periods | January 1 to March 31, 2026: April 15, 2026. April 1 to May 31: June 15, 2026. June 1 to August 31: September 15, 2026. September 1 to December 31: January 15, 2027. | [2026 Form 592 instructions](https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html). Tie each period's payee ledger, remittance, and Form 592-B support. |
| EDD new-hire reporting | Ordinary new hires, and rehires after at least 60 consecutive days of separation, working in California are reported within 20 calendar days of starting work. Electronic reporting can instead use two monthly transmissions 12–16 days apart. For multistate elections and special acquired/returning-worker circumstances, check this point with one of our partner accountants before using a reporting outcome. | [EDD New Employee Registry](https://edd.ca.gov/new_hire_reporting). A calendar and evidence control; no journal. |
| EDD independent-contractor reporting | For a covered California service recipient that makes or is required to make the IRC 6041A(a) return, and an individual nonemployee service provider within UIC 1088.8, report within 20 calendar days after paying an aggregate $600 or entering a contract for $600 or more in the calendar year, whichever occurs first. The California $600 trigger and the federal reporting gateway are separate; $600 alone does not determine a 2026 federal return obligation. | [EDD independent contractor reporting](https://edd.ca.gov/en/payroll_taxes/independent_contractor_reporting). Create the DE 542 handoff; do not decide worker status. |
| Secretary of State Statement of Information | An LLC files within 90 days of registering and every two years after, in a six-month window set by the registration month; the initial/required periodic LLC-12 fee is $20; a qualifying interim information update after the required filing has no fee. California stock corporations and qualified out-of-state corporations file every year; California nonprofit corporations every two years. | [SOS Form LLC-12 instructions](https://bpd.cdn.sos.ca.gov/llc/forms/llc-12.pdf) and [SOS business entity FAQs](https://www.sos.ca.gov/business-programs/business-entities/faqs). Calendar the next window from the SOS record. |
| Record retention | CDTFA: keep required records at least four years, longer during an audit or dispute. FTB: the assessment period is usually four years from the return due date or filing date, with longer periods for exceptions and property-basis records. IRS: keep employment-tax records at least four years after filing the fourth quarter for the year; specified sick/family-leave records for leave after March 31, 2021 and ERC wage records for wages after June 30, 2021 require at least six years. Retain Form 592 itself for at least five years; supporting records follow their separately established requirements. These are minimum periods, not permission to destroy records. EDD-specific retention and other longer or special requirements must be independently confirmed; check this point with one of our partner accountants before setting a destruction date. | [CDTFA Publication 116](https://www.cdtfa.ca.gov/formspubs/pub116/retaining-records.htm), [FTB keeping tax records](https://www.ftb.ca.gov/file/after-you-file/keeping-your-tax-records.html), [DE 44](https://edd.ca.gov/pdf_pub_ctr/de44.pdf), and [IRS employment-tax recordkeeping](https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-recordkeeping). Keep a retention index. |

## California agency map and source register

The following sources are primary agency sources for this guide. They describe
filings and control evidence; they do not authorize this guide to file
anything.

**California agency map and source register**  _([FTB business e-file forms](https://www.ftb.ca.gov/tax-pros/efile/business-entity-efile-forms.html) and other agency sources cited in the table cells)_

| Area | Primary source | Bookkeeping use |
| --- | --- | --- |
| FTB forms and entity returns | [FTB business e-file forms](https://www.ftb.ca.gov/tax-pros/efile/business-entity-efile-forms.html), [business due dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html), and [FTB forms](https://www.ftb.ca.gov/forms/) | Map the entity, return, payment, extension, withholding, and handoff balances. |
| FTB LLC tax and fee | [FTB business due dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html) and [Form 568 materials](https://www.ftb.ca.gov/forms/) | Keep the annual LLC tax, LLC fee, estimated fee, payments, and return balance separate. |
| FTB PTE elective tax | [FTB PTE elective tax](https://www.ftb.ca.gov/file/business/credits/pass-through-entity-elective-tax/) and [PTE help](https://www.ftb.ca.gov/file/business/credits/pass-through-entity-elective-tax/help.html) | Track the June payment, return payment, credit support, and payment-to-year mapping. |
| FTB withholding | [2026 Form 592 instructions](https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html) and [Form 592-B](https://www.ftb.ca.gov/forms/2026/2026-592-b.pdf) | Reconcile California-source withholding, payee schedules, vouchers, and statements. |
| CDTFA sales and use tax | [Publication 51 filing frequencies](https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm), [marketplace facilitator guide](https://www.cdtfa.ca.gov/industry/MPFAct.htm), [Publication 109 Internet sales](https://cdtfa.ca.gov/formspubs/pub109/), and [Publication 116 records](https://www.cdtfa.ca.gov/formspubs/pub116/) | Separate gross sales, taxable sales, district tax, use tax, marketplace tax, prepayments, returns, and payments. |
| EDD payroll | [2026 payroll calendar](https://edd.ca.gov/en/Payroll_Taxes/Due_Dates_Calendar), [rates and withholding](https://edd.ca.gov/en/Payroll_Taxes/Rates_and_Withholding), [required filings](https://edd.ca.gov/en/Payroll_Taxes/Required_Filings_and_Due_Dates), [payroll deposits](https://edd.ca.gov/en/Payroll_Taxes/Timely_Payroll_Tax_Deposits), and [Employer Guide DE 44](https://edd.ca.gov/pdf_pub_ctr/de44.pdf) | Reconcile payroll journals, wage bases, deposits, DE 9, DE 9C, DE 88, new-hire, and contractor-reporting evidence. |
| EDD new hires and contractors | [New Employee Registry](https://edd.ca.gov/new_hire_reporting) and [Independent Contractor Reporting](https://edd.ca.gov/en/payroll_taxes/independent_contractor_reporting) | Create a reporting handoff; do not decide employee versus contractor status. |
| Secretary of State | [Statement of Information tips](https://www.sos.ca.gov/business-programs/business-entities/statements) and [entity FAQs](https://www.sos.ca.gov/business-programs/business-entities/faqs) | Maintain the entity-compliance calendar and proof of filing. |
| IRS federal inputs | [Employment tax due dates](https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-due-dates), [2026 Form 941 instructions](https://www.irs.gov/instructions/i941), [2026 Forms 1099 instructions](https://www.irs.gov/instructions/i1099mec), and [employment-tax recordkeeping](https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-recordkeeping) | Tie federal payroll and information-return schedules to the ledger; delegate federal tax calculations. |
| California record retention | [FTB keeping tax records](https://www.ftb.ca.gov/file/after-you-file/keeping-your-tax-records.html) and [CDTFA Publication 116](https://www.cdtfa.ca.gov/formspubs/pub116/retaining-records.htm) | Keep a retention index and preserve records during audits or disputes. |

## Filing requirements and compliance calendar

### Close cadence

The calendar has two layers. The close cadence is an internal accounting
control. Agency due dates are external obligations and are copied from the
current agency calendar only after the entity, filing frequency, and tax year
are confirmed.

**Close cadence**

| Frequency | Close action | Evidence |
| --- | --- | --- |
| Every month | Lock the source-data period, reconcile every bank and card, reconstruct processor and marketplace activity, post payroll-provider journals, update agency controls, and review suspense. | Bank reconciliations, processor roll-forward, payroll register tie-out, control-account roll-forward. |
| Each payroll | Post gross-to-net and employer-tax journals supplied by the payroll provider; reconcile the cash withdrawal to the payroll clearing account. | Payroll register, provider journal, funding report, deposit confirmation. |
| Each CDTFA period | Reconcile sales, exemptions, district allocation, use-tax purchases, marketplace evidence, prepayments, return, and payment. | CDTFA workpaper and filed-return copy supplied by the reviewer. |
| Each quarter | Tie the EDD DE 9 and DE 9C wage totals to the payroll register and GL; tie DE 88 deposits to the liability roll-forward. | DE 9, DE 9C, DE 88, payroll register, and bank confirmation. |
| Year-end | Freeze the close, count or verify inventory, update fixed-asset and loan schedules, reconcile all agency balances, and package the tax-return handoff. | Final trial balance, statements, reconciliations, handoff worksheet, reviewer brief. |

### 2026 California events

The dates below are control-calendar inputs, not filing instructions. If a due
date falls on a weekend or legal holiday, use the agency's next-business-day
rule and preserve the source page in the calendar.

**2026 California events**  _(Sources for this calendar are the [FTB business due-date page](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html), [FTB Form 592 instructions](https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html), [FTB PTE guidance](https://www.ftb.ca.gov/file/business/credits/pass-through-entity-elective-tax/help.html), [EDD 2026 calendar](https://edd.ca.gov/en/Payroll_Taxes/Due_Dates_Calendar), [CDTFA filing-frequency guidance](https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm), [SOS filing guidance](https://www.sos.ca.gov/business-programs/business-entities/statements), and the [IRS employment-tax calendar](https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-due-dates).)_

| Obligation | 2026 control rule | Bookkeeping action |
| --- | --- | --- |
| EDD DE 9 and DE 9C, Q1 | Due April 1, 2026; the EDD calendar shows April 30 as the delinquent date. | Close March payroll, tie the wage file, and attach the filed reports and payment evidence. |
| EDD DE 9 and DE 9C, Q2 | Due July 1, 2026; the EDD calendar shows July 31 as the delinquent date. | Same tie-out for April to June. |
| EDD DE 9 and DE 9C, Q3 | Due October 1, 2026; the EDD calendar shows November 2 as the delinquent date. | Same tie-out for July to September. |
| EDD DE 9 and DE 9C, Q4 | Due January 1, 2027; the EDD calendar shows February 1, 2027 as the delinquent date. | Close December payroll and carry the calendar item into the next work year. |
| EDD DE 88 | Quarterly, monthly, next-day, or semi-weekly cadence depends on the employer's federal deposit schedule and California PIT withheld. | Read the assigned schedule from EDD; never infer a deposit frequency from the bank feed. |
| FTB C corporation | Form 100/100W original return and payment are generally due the 15th day of the fourth month after year-end; the FTB page gives the applicable extension rule. | Set the client year-end, attach the FTB estimate and return handoff, and keep payments out of expense until the reviewer directs the tax entry. |
| FTB S corporation | Form 100S original return and payment are generally due the 15th day of the third month after year-end; the extended date is the 15th day of the ninth month. | Reconcile shareholder payroll, distributions, estimates, and return handoff. |
| FTB SMLLC | Subject to the non-corporate LLC, exemption and foreign/first-year qualifications above, the ordinary $800 annual tax is due by the 15th day of the fourth month after the legally established tax year begins. Form 568 and the LLC fee follow the entity's return due-date rules. | Keep Form 3522, Form 3536, Form 568, and payment confirmations in separate control schedules. |
| FTB PTE elective tax | If the taxable year includes June 15, the first payment is due that day under the greater-of rule above; the second payment is due by the original return due date without extension. | Maintain a PTE payment-to-tax-year schedule and do not net it into owner distributions. |
| FTB withholding | 2026 Form 592 remittance periods end March 31, May 31, August 31, and December 31, with the due dates in the current Form 592 instructions. | Tie each period's payee ledger, withholding payable, remittance, and Form 592-B support. |
| CDTFA sales/use tax | CDTFA assigns quarterly prepay, quarterly, monthly, fiscal-yearly, or yearly frequency based on the account. | Record the assigned frequency and exact due dates from the CDTFA account; file a zero return when the assigned return requires one even if no taxable sales occurred. |
| Secretary of State | California and out-of-state stock corporations generally file annually; California nonprofits and LLCs generally file every two years. LLCs file an initial statement within 90 days. The filing window is tied to the registration month. | Calendar the next window from the SOS record and retain the filed Statement of Information. |
| Federal Forms 941 and 940 | Form 941 is ordinarily quarterly and Form 940 annual when required. An IRS-authorized Form 944 filer, agricultural employer or railroad employer can have a different return; establish the required form first. | Tie each federal return or provider report to the payroll register and federal liability accounts. |
| Federal W-2/W-3 and 1099 series | W-2/W-3, 1099-NEC, 1099-MISC, and 1099-K handoffs use the current IRS instructions and recipient/agency dates. | Complete the payee and wage schedules, then hand them to the preparer; do not make a filing determination from a vendor name alone. |

Sources for this calendar are the [FTB business due-date page](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html),
[FTB Form 592 instructions](https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html),
[FTB PTE guidance](https://www.ftb.ca.gov/file/business/credits/pass-through-entity-elective-tax/help.html),
[EDD 2026 calendar](https://edd.ca.gov/en/Payroll_Taxes/Due_Dates_Calendar),
[CDTFA filing-frequency guidance](https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm),
[SOS filing guidance](https://www.sos.ca.gov/business-programs/business-entities/statements), and the
[IRS employment-tax calendar](https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-due-dates).

## California chart of accounts

The codes below are a compact management chart, not a mandated California
chart. Map them to the client's existing ledger before posting. Do not invent
codes in a transaction register: if the client's chart differs, show the
client code and this guide's suggested mapping side by side.

**California chart of accounts**

| Code | Account | Type | Normal balance | California use |
| --- | --- | --- | --- | --- |
| 1000 | Operating bank | Asset | Debit | Primary operating account. |
| 1001 | Payroll bank | Asset | Debit | Separate payroll funding account. |
| 1002 | Savings or tax reserve bank | Asset | Debit | Reserve account; reconcile like any bank. |
| 1010 | Undeposited funds | Asset | Debit | Cash, checks, and card receipts awaiting deposit. |
| 1020 | Stripe clearing | Asset | Debit | Gross Stripe activity before fees, tax, refunds, and payout. |
| 1021 | PayPal or Square clearing | Asset | Debit | Gross processor activity before payout. |
| 1022 | Marketplace clearing | Asset | Debit | Gross marketplace activity and settlement deductions. |
| 1030 | Accounts receivable | Asset | Debit | Accrual-basis invoices not yet collected. |
| 1040 | Inventory | Asset | Debit | Goods held for resale. |
| 1050 | Prepaid expenses | Asset | Debit | Insurance, software, rent, and other future-period items. |
| 1060 | Security deposits | Asset | Debit | Refundable deposits. |
| 1070 | CDTFA tax receivable | Asset | Debit | Refunds or overpayments supported by a CDTFA workpaper. |
| 1080 | FTB tax prepayments | Asset | Debit | Estimates, PTE, or other payments awaiting return application. |
| 1090 | EDD overpayment receivable | Asset | Debit | EDD credit supported by an account statement. |
| 1100 | Computer and equipment | Asset | Debit | Fixed assets; capitalization and depreciation are reviewer decisions. |
| 1110 | Furniture and fixtures | Asset | Debit | Fixed assets. |
| 1120 | Vehicles | Asset | Debit | Fixed assets; business use is a reviewer input. |
| 1130 | Leasehold improvements | Asset | Debit | Fixed assets. |
| 1190 | Accumulated depreciation | Contra-asset | Credit | Year-end depreciation supplied by the tax or financial-reporting reviewer. |
| 2000 | Accounts payable | Liability | Credit | Accrual-basis vendor invoices. |
| 2010 | Accrued expenses | Liability | Credit | Unbilled or estimated obligations supported by a close schedule. |
| 2020 | Credit-card payable | Liability | Credit | Statement balance and unreconciled card activity. |
| 2030 | Short-term loan payable | Liability | Credit | Principal due within twelve months. |
| 2040 | Long-term loan payable | Liability | Credit | Principal due after twelve months. |
| 2050 | Customer deposits and deferred revenue | Liability | Credit | Cash received before the earning event. |
| 2060 | Payroll wages payable | Liability | Credit | Net wages and payroll-clearing amounts awaiting funding. |
| 2061 | Federal income-tax withholding payable | Liability | Credit | Employee federal withholding. |
| 2062 | Federal Social Security and Medicare payable | Liability | Credit | Employee and employer federal payroll controls. |
| 2063 | California PIT withholding payable | Liability | Credit | Employee California PIT withholding. |
| 2064 | California SDI withholding payable | Liability | Credit | Employee SDI withholding. |
| 2065 | EDD UI payable | Liability | Credit | Employer UI liability. |
| 2066 | EDD ETT payable | Liability | Credit | Employer ETT liability. |
| 2067 | Federal FUTA payable | Liability | Credit | Federal unemployment control. |
| 2068 | EDD DE 88 and DE 9 clearing | Liability | Credit | Temporary clearing when provider reports and bank payments settle separately. |
| 2070 | CDTFA state sales-tax payable | Liability | Credit | State sales-tax component supported by the CDTFA workpaper. |
| 2071 | CDTFA district-tax payable | Liability | Credit | District tax component by location. |
| 2072 | CDTFA use-tax payable | Liability | Credit | Use tax on taxable purchases where the reviewer establishes liability. |
| 2073 | CDTFA prepayment clearing | Liability | Credit | Prepayments awaiting the return period application. |
| 2080 | FTB LLC annual-tax payable | Liability | Credit | Form 3522 and annual tax control. |
| 2081 | FTB LLC-fee payable | Liability | Credit | Form 3536 and Form 568 fee control. |
| 2082 | FTB corporation-tax payable | Liability | Credit | Form 100 or 100S estimate and return control. |
| 2083 | FTB PTE-tax payable | Liability | Credit | Form 3893 and Form 3804 handoff control. |
| 2084 | FTB withholding payable | Liability | Credit | Forms 592, 592-Q, 592-PTE, and 592-B support. |
| 2085 | Other agency-tax payable | Liability | Credit | Temporary, identified control only; never a dumping account. |
| 2090 | Payroll-provider clearing | Liability | Credit | Payroll-funding and provider settlement bridge. |
| 2091 | Shareholder, member, or partner loan payable | Liability | Credit | Related-party debt with written terms or reviewer confirmation. |
| 3000 | Sole-proprietor owner capital | Equity | Credit | Owner investment. |
| 3001 | Sole-proprietor owner draws | Equity | Debit | Personal withdrawals; never a business expense. |
| 3010 | Member contributions | Equity | Credit | LLC member contributions. |
| 3011 | Member distributions | Equity | Debit | LLC distributions. |
| 3020 | Common stock and additional paid-in capital | Equity | Credit | Corporation equity. |
| 3030 | Retained earnings | Equity | Credit | Prior-year corporation or nonprofit earnings. |
| 3040 | Dividends | Equity | Debit | Corporation distributions after reviewer confirmation. |
| 3050 | Net assets without donor restrictions | Equity | Credit | Operating nonprofit presentation. |
| 3051 | Net assets with donor restrictions (tracking only) | Equity | Credit | Use only when the reviewer supplies the restriction policy; full fund accounting is excluded. |
| 4000 | Service revenue | Revenue | Credit | Professional and other services. |
| 4001 | Product revenue | Revenue | Credit | Direct product sales. |
| 4002 | Marketplace product revenue | Revenue | Credit | Gross marketplace sales before fees and refunds. |
| 4003 | Other operating revenue | Revenue | Credit | Revenue supported by source documents. |
| 4010 | Operating support or contribution revenue | Revenue | Credit | Basic nonprofit operating support; restricted-grant accounting is referred out. |
| 4020 | Returns, refunds, and allowances | Contra-revenue | Debit | Reduces the related revenue stream. |
| 5000 | Inventory cost of goods sold | COGS | Debit | Cost of goods sold when the inventory schedule supports the entry. |
| 5001 | Freight-in and inbound shipping | COGS | Debit | Inventory cost when the accounting policy treats it as cost of inventory. |
| 5002 | Fulfillment and pick-pack | COGS | Debit | Product fulfillment costs. |
| 5003 | Packaging | COGS | Debit | Packaging treated as COGS under client policy. |
| 6000 | Bank fees | Expense | Debit | Bank and wire fees. |
| 6001 | Merchant-processor fees | Expense | Debit | Stripe, PayPal, Square, and marketplace fees. |
| 6002 | Payment-gateway fees | Expense | Debit | Gateway and card-not-present fees. |
| 6003 | Advertising and promotion | Expense | Debit | Google, Meta, print, and other ads. |
| 6004 | Software and SaaS | Expense | Debit | Software subscriptions and cloud tools. |
| 6005 | Professional fees | Expense | Debit | Accounting, legal, consulting, and tax-preparation fees. |
| 6006 | Insurance | Expense | Debit | Business insurance and employee benefits insurance as directed. |
| 6007 | Rent and occupancy | Expense | Debit | Office, studio, and storage rent. |
| 6008 | Utilities | Expense | Debit | Electricity, water, gas, and other utilities. |
| 6009 | Internet and telecom | Expense | Debit | Internet, phone, and data plans. |
| 6010 | Office supplies | Expense | Debit | Consumable office supplies. |
| 6011 | Postage and shipping | Expense | Debit | Outbound shipping and postage not treated as COGS. |
| 6012 | Travel | Expense | Debit | Travel with source support. |
| 6013 | Meals | Expense | Debit | Meals held for reviewer tax treatment; no deduction is inferred. |
| 6014 | Vehicle and mileage | Expense | Debit | Vehicle costs held for reviewer-apportioned treatment. |
| 6015 | Repairs and maintenance | Expense | Debit | Repairs not identified as capital improvements. |
| 6016 | Wages and salaries | Expense | Debit | Gross wages from the payroll provider. |
| 6017 | Employer payroll taxes | Expense | Debit | Employer UI, ETT, federal payroll taxes, and other provider-supplied taxes. |
| 6018 | Employee benefits | Expense | Debit | Benefits from payroll or benefits-provider reports. |
| 6019 | Contractors and subcontractors | Expense | Debit | Vendor payments after the reviewer supplies worker-status treatment. |
| 6020 | Dues, licenses, and permits | Expense | Debit | Ordinary business registrations and licenses. |
| 6021 | Depreciation | Expense | Debit | Reviewer-supplied depreciation entry. |
| 6022 | Bad debt | Expense | Debit | Accrual-basis bad debt only after reviewer approval. |
| 6023 | Non-income taxes and licenses | Expense | Debit | Property, business-license, and similar items only when in scope. |
| 6024 | Interest expense | Expense | Debit | Loan and credit-card interest. |
| 6025 | Charitable contributions | Expense | Debit | Held for reviewer treatment; no tax deduction is inferred. |
| 6026 | Nonprofit program expenses | Expense | Debit | Operating nonprofit expenses without fund-accounting allocation. |
| 6027 | Review suspense | Temporary | Debit/Credit | Temporary only; every balance requires a question and resolution. |
| 6028 | Penalties and interest (review) | Expense | Debit | Separate account; no deductibility conclusion is made. |
| 6029 | Cost-of-sales adjustments | COGS | Debit/Credit | Inventory count and period-end adjustment bridge. |

### Financial-statement presentation

Use a vertical, current/non-current balance sheet. Treat an item as current when
the client's accounting policy and expected settlement place it within twelve
months; document the policy rather than presenting a legal conclusion. Present
the P&L as:

1. Revenue by service, product, marketplace, or operating support.
2. Less returns and allowances.
3. Less COGS, when inventory or fulfillment records support it.
4. Gross profit.
5. Operating expenses.
6. Operating profit.
7. Non-operating income and expense, if any.
8. Net income before tax. Tax expense and tax-basis adjustments belong to the
   reviewer or tax skill.

For a sole proprietor, show owner capital, owner draws, and current-period
profit. For an LLC or corporation, show contributions, distributions or
dividends, retained earnings, and shareholder or member loans separately. For
an operating nonprofit, show net assets with the client's policy labels and
refer restricted-fund accounting out.

### Accounting basis and local GAAP handoff

California does not supply a universal internal-bookkeeping basis for every
entity in this guide. Confirm whether the client and reviewer require cash-basis,
tax-basis, or US-GAAP management statements before finalizing the presentation.
The sole-proprietor and disregarded-SMLLC defaults under Entity-type defaults are workflow
starting points, not accounting elections or tax conclusions. If statutory,
GAAP, audit, grant, or full nonprofit fund-accounting statements are required,
load the applicable financial-statements skill and have the reviewer set the
policy. This guide records the ledger and California control evidence; it does
not certify GAAP compliance or choose a depreciation, inventory, accrual, or
fund-accounting policy.

## Classification rules

Apply the bookkeeping base's three states: Tier 1 (confident), Tier 2
(assumed and flagged), and Tier 3 (needs input). Every source line appears
exactly once in the transaction register, either posted or excluded with a
reason.

**Classification rules**

| # | Pattern | Debit | Credit | Control or handoff |
| --- | --- | --- | --- | --- |
| 1 | Direct customer payment or unrecorded invoice | Collection of an already posted invoice: Bank; supported unrecorded earned sale: Bank or A/R | Collection: A/R; unrecorded earned sale: the supported revenue and tax counterparts | Check existing invoice/ledger postings first. Do not credit revenue again on collection. Unclear earning, tax or prior-posting treatment stays in review suspense. |
| 2 | Stripe, PayPal, Square, or other processor settlement | Bank | Processor clearing | The payout is not revenue; reconstruct gross receipts, fees, refunds, and tax. |
| 3 | Processor fee on a settlement | Merchant-processor fees | Processor clearing | Tie to the processor fee report. |
| 4 | Marketplace settlement | Bank | Marketplace clearing | Post gross sales and deductions from the marketplace report before the payout. |
| 5 | Marketplace facilitator-collected tax | Marketplace clearing or tax clearing | CDTFA tax control only when the source establishes the seller's liability | Do not infer marketplace responsibility; retain the facilitator statement. |
| 6 | Customer refund or chargeback | Returns, refunds, and allowances | Bank or processor clearing | Link to the original sale. |
| 7 | Inventory purchase for resale | Inventory or freight-in | A/P or bank | Do not post all merchandise purchases directly to expense when an inventory schedule is required. |
| 8 | Cost of goods sold at shipment or period end | Inventory COGS | Inventory | Use the client's inventory method and reviewer-approved count. |
| 9 | Untaxed business purchase that the reviewer identifies as use-taxable | Expense or asset plus use tax | A/P or bank plus CDTFA use-tax payable | The guide records the control; a sales-tax skill decides taxability and rate. |
| 10 | Bank, wire, and monthly account fee | Bank fees | Bank | Match the bank statement line. |
| 11 | Payroll-provider gross wages | Wages and salaries | Wages payable and payroll withholdings | Use provider journal; never reconstruct gross-to-net from a single bank debit. |
| 12 | Employer payroll taxes in a provider journal | Employer payroll taxes | EDD UI, ETT, federal, or other payroll payable | Tie employee-level wage bases and rate notices. |
| 13 | Net payroll funding | Wages payable or payroll-provider clearing | Bank | The clearing account must return to zero after provider settlement. |
| 14 | EDD DE 88, DE 9, or DE 9C payment | EDD liability or EDD clearing | Bank | Match the payment to the report period and account number. |
| 15 | FTB LLC annual tax payment | FTB LLC annual-tax payable or FTB prepayment | Bank | Use the FTB Form 3522 evidence; do not assume expense treatment. |
| 16 | FTB LLC fee payment | FTB LLC-fee payable or FTB prepayment | Bank | Tie Form 3536, Form 568, and payment year. |
| 17 | FTB corporate or individual estimated payment | Entity tax prepayment only for that entity's own liability; otherwise the supported owner/related-party counterpart or review suspense | Bank | Identify the taxpayer and tax year. An owner's personal estimate is not the company's tax asset or expense; do not decide distribution, compensation or loan treatment from the bank description. |
| 18 | FTB PTE payment | FTB PTE-tax payable or FTB tax prepayments | Bank | Link the payment to Form 3893 and the election year. |
| 19 | California withholding remittance | FTB withholding payable | Bank | Tie Forms 592, 592-Q, 592-PTE, or 592-B support. |
| 20 | Owner or member contribution | Bank | Owner capital or member contributions | Confirm owner and entity before posting. |
| 21 | Owner draw or member distribution | Owner draws or member distributions | Bank | Never post to wages or an operating expense without a reviewer-provided payroll entry. |
| 22 | Shareholder or member loan advance | Bank | Related-party loan payable | Require terms, counterparty, and repayment schedule. |
| 23 | Shareholder or member loan repayment | Related-party loan payable and interest expense when supported | Bank | Principal and interest must be separated from the source. |
| 24 | Fixed-asset purchase | Fixed asset or expense suspense | Bank or A/P | Ask before capitalizing; attach invoice and placed-in-service date. |
| 25 | Depreciation journal from the reviewer | Depreciation | Accumulated depreciation | Do not invent a tax or book life. |
| 26 | Contractor invoice or payment | Unposted supported invoice: Contractors or applicable asset; payment of posted invoice: A/P | Invoice: A/P; payment: Bank | Pair each branch as stated. A supported immediate purchase can debit the proper cost/asset and credit Bank once. Do not re-expense a posted invoice or decide worker/reportability status; apply the separate DE 542/federal gateways. |
| 27 | DE 34 new-hire evidence | No journal | No journal | Calendar and document control only; the form is not a ledger transaction. |
| 28 | SOS Statement of Information fee | Dues, licenses, and permits or prepaid compliance cost | Bank or A/P | Keep entity-compliance evidence with the calendar item. |
| 29 | Federal Form 941, 940, W-2/W-3, or information-return handoff | No journal unless the provider supplied an unposted liability | No journal | Tie the schedule to federal payroll and information-return controls. |
| 30 | Transfer between two business bank accounts | Receiving bank | Sending bank | Exclude from revenue and expense; match both sides. |
| 31 | Credit-card payment from the operating account | Credit-card payable | Bank | Exclude the payment from expense; expense was recorded on the charge. |
| 32 | Duplicate bank-feed and processor line | No journal | No journal | Exclude one line with a duplicate source reference. |
| 33 | Unexplained transfer | Incoming: Bank; outgoing: Review suspense | Incoming: Review suspense; outgoing: Bank | Use the actual statement direction and keep the purpose Tier 3. Match a proven inter-account transfer without suspense; otherwise obtain contribution, draw, loan, refund or revenue evidence. |
| 34 | Mixed personal and business purchase | Supported business cost/asset PLUS the full nonbusiness counterpart, or review suspense for the unresolved portion | Full Bank or card amount | The debits must equal the full credit. Establish the percentage and entity-specific counterpart separately. Unknown purpose means no claimed business expense and an unresolved debit in review suspense, not an assumed draw, distribution or loan. |
| 35 | Nonprofit donor receipt | Bank | Operating support or contribution revenue | If restricted or grant-conditioned, stop and refer to the nonprofit reviewer. |

### Conservative defaults

These are bookkeeping defaults, not tax positions:

- Unknown entity type or accounting basis: Tier 3; do not produce final
  statements until confirmed.
- Unknown owner transfer: Tier 3 review suspense; do not call it revenue or
  expense.
- Unknown personal/business purpose: ask. If the answer is “do not know,”
  claim no business expense provisionally and hold the unexplained debit in
  review suspense. A zero business percentage is not proof of personal use,
  a shareholder distribution, compensation or a loan. Resolve the purpose and
  entity-specific counterpart before finalizing the journal.
- Unknown processor settlement composition: hold in processor clearing and
  request the gross activity report; never book the payout as gross revenue.
- Unknown marketplace tax responsibility: hold the tax component in review
  suspense and request the facilitator statement; do not decide nexus or
  taxability.
- Unknown FTB, CDTFA, EDD, or IRS payment period: hold in the relevant
  prepayment or agency-clearing account until the notice or confirmation is
  obtained.
- Unknown capital-versus-expense treatment: flag the invoice and use expense
  suspense until the reviewer approves capitalization or expense.
- Unknown contractor-versus-employee status: do not classify the worker; post
  only the supplied provider or invoice amount to a clearly labeled review
  account and create the EDD and federal handoff.
- Unknown current rate or due date: use the agency's current source and record
  the retrieval date; never copy a prior-year rate.

### Materiality policy

California does not supply one universal bookkeeping materiality threshold for
this guide. The reviewer must set a threshold for the client and period.
Until the reviewer does so, treat every uncategorized item as material, do not
group sundry transactions, and do not suppress a Tier 2 or Tier 3 flag.

## Supplier and payee pattern library

These are recognition patterns, not proof of tax treatment. Confirm the
account, period, and source report before applying a recurring pattern.

**Supplier and payee pattern library**

| Payee or description pattern | Default mapping | Required evidence or flag |
| --- | --- | --- |
| Stripe, Stripe Payments | Stripe clearing and merchant-processor fees | Stripe balance and payout reports. |
| PayPal, Venmo Business | PayPal clearing and merchant-processor fees | PayPal transaction and fee reports. |
| Square, Block | PayPal/Square clearing and merchant-processor fees | Square deposit and fee report. |
| Shopify Payments | Marketplace or processor clearing | Shopify Payments report and order export. |
| Amazon, Amazon Marketplace | Marketplace clearing, fees, refunds, and product revenue | Settlement report and facilitator-tax evidence. |
| Etsy, eBay, Walmart Marketplace | Marketplace clearing | Settlement report, returns, and tax statement. |
| Gusto, ADP, Rippling, Paychex | Payroll-provider clearing | Payroll register and funding report. |
| Employment Development Department, EDD | EDD payroll liability or clearing | DE 88, DE 9, DE 9C, and account statement. |
| Franchise Tax Board, FTB | FTB tax prepayment or liability | Form, voucher, tax year, and payment confirmation. |
| CDTFA | CDTFA sales/use-tax liability or prepayment | Return, prepayment schedule, and payment confirmation. |
| Internal Revenue Service, IRS, EFTPS | Federal payroll or income-tax control | Form, tax period, and EFTPS confirmation. |
| Secretary of State, bizfile | Compliance fee or prepaid filing cost | Statement of Information confirmation. |
| Google Ads, Microsoft Advertising, Meta Ads | Advertising and promotion | Invoice and business purpose. |
| Amazon Web Services, Microsoft Azure, Google Cloud | Software and SaaS | Invoice and service period. |
| Adobe, QuickBooks, Xero, Zoom, Slack | Software and SaaS | Invoice and prepaid-period review. |
| Verizon, AT&T, T-Mobile, Comcast | Internet and telecom | Business-use support for mixed-use plans. |
| PG&E, SCE, SDG&E, municipal utility | Utilities | Business premises or reviewer-approved allocation. |
| USPS, UPS, FedEx | Postage, shipping, or COGS fulfillment | Order or shipment support. |
| Bank, wire, ACH, service charge | Bank fees | Statement detail. |
| Insurance carrier or broker | Insurance or prepaid expenses | Policy term and coverage period. |
| Owner, member, shareholder by name | Capital, draw, distribution, or loan | Tier 3 unless the description and support are explicit. |

## Exclusion and duplicate patterns

Exclude a duplicate import only with its matching posting reference in the transaction register. Exclusion from revenue or expense does not remove a necessary settlement journal:

- A transfer between the entity's accounts still debits the receiving bank
  and credits the sending bank once; exclude only the duplicated feed side.
- A business credit-card payment still debits Card payable and credits Bank
  once. Previously imported charges prevent a second expense, not settlement
  of the card balance.
- Bank-feed duplicate of a processor or payroll-provider line.
- Repeated import of the same invoice or receipt.
- Opening-balance or feed-reconnect adjustment without source support.
- Reversal of a journal that has already been reversed.
- A marketplace payout when the settlement report has already posted the same
  payout.
- A personal purchase: it is excluded from the P&L but remains in the ledger as
  an owner, member, or shareholder transaction when the evidence supports that
  treatment.
- A tax payment: it is not an expense merely because cash left the bank; post
  it against the agency liability or prepayment control.

## Bank, card, and merchant-processor handling

### Bank statement normalization

- Normalize dates to ISO YYYY-MM-DD internally while preserving the source
  date and statement page.
- Accept US MM/DD/YYYY, ISO dates, and a client's documented export format; do
  not reinterpret an ambiguous date without asking.
- Use USD as the default currency for California books. Store ISO code USD,
  use a period as the decimal separator, a comma as the thousands separator,
  and retain two decimal places. Keep foreign-currency source amounts and
  conversion evidence when a non-USD account exists.
- Reconcile from opening statement balance to closing statement balance. A
  bank-feed balance is not evidence of completeness.
- Preserve check number, ACH trace, processor payout ID, invoice number, and
  statement page where available.

### Processor and marketplace roll-forward

For each processor or marketplace and each close:

1. Start with the prior clearing balance.
2. Add gross sales and other receipts from the settlement report.
3. Subtract refunds, chargebacks, fees, reserves, advertising, shipping, and
   tax withheld as separately identified.
4. Add or subtract currency or rounding adjustments only with source evidence.
5. Agree the resulting clearing balance to the report and clear the payout to
   the bank statement.

A payout without a settlement report is Tier 3. A payout must never be posted
as gross revenue merely because its description says “payout.”

## Entity-type defaults

These are workflow defaults, not entity-classification advice.

**Entity-type defaults**

| Entity | Default ledger approach | Equity and handoff controls |
| --- | --- | --- |
| Sole proprietor | Cash basis unless the client or reviewer confirms accrual; simple chart with owner capital and draws. | Owner draws are equity; federal Schedule C and California Form 540 handoff are separate. |
| Disregarded SMLLC | Separate entity books; cash basis only when confirmed; maintain owner-equity and FTB LLC controls. | Form 568, Form 3522, Form 3536, and owner return handoff; do not collapse the LLC's $800 payment into owner tax. |
| Multi-member LLC or partnership | Accrual management books unless confirmed otherwise; track member capital, distributions, guaranteed payments, and loans separately. | Form 565 or 568 and K-1 support; PTE and withholding controls require reviewer instructions. |
| S corporation | Accrual management books unless confirmed otherwise; payroll and shareholder accounts must be separate. | Form 100S, payroll, shareholder basis/distribution, K-1, and optional PTE handoffs. |
| C corporation | Accrual management books unless confirmed otherwise; corporate equity, loans, dividends, and payroll are separate. | Form 100/100W, estimates, payroll, fixed assets, and tax-provision handoffs. |
| Operating nonprofit | Accrual management books; ordinary operating revenue and expense only. | Form 199 or 109 handoff as directed; refer restricted funds, grants, and full fund accounting. |

Calendar-year versus fiscal-year status is confirmed in Step 4 of the base
workflow. All return and payment dates are keyed to the confirmed year-end,
not to the month in which the books happen to be closed.

## California agency-control reconciliations

### FTB

Maintain a roll-forward for each entity and tax year:

**FTB roll-forward**

| Roll-forward line | Evidence |
| --- | --- |
| Opening FTB payable or prepayment | Prior-year trial balance and FTB account statement. |
| Form 3522 annual LLC tax | Voucher, confirmation, and entity year. |
| Form 3536 estimated LLC fee | Voucher, confirmation, and fee workpaper. |
| Form 100, 100S, 100W, 565, 568, 199, or 109 return balance | Signed or preparer-supplied return and payment schedule. |
| Form 3893 PTE payments and Form 3804/3804-CR support | Election year, entity, owners, and payment confirmation. |
| Forms 592, 592-Q, 592-PTE, 592-B, and 593 | Payee schedule, withholding payable, remittance, and recipient statement. |
| Payments, refunds, notices, and closing balance | FTB confirmation or account transcript. |

An FTB payment with no tax year or form number is an FTB tax prepayment and
remains flagged. Never net an owner's estimated payment into the entity's
ledger.

### CDTFA

The sales-tax reconciliation must contain:

1. Gross sales by channel and period.
2. Returns, refunds, discounts, and chargebacks.
3. Taxable, exempt, and nontaxable sales with the support for each category.
4. State and district tax collected, separately where the source reports it.
5. Marketplace-facilitator tax and the facilitator's collection evidence.
6. Taxable purchases on which the reviewer directed use-tax treatment.
7. Prepayments, assigned filing frequency, return liability, remittances,
   refunds, and the closing CDTFA balance.

CDTFA assigns quarterly prepay, quarterly, monthly, fiscal-yearly, or yearly
frequency. A no-sales period still requires the assigned return when the
account instructions require it; the workpaper records zero taxable sales and
the filed zero return. See [CDTFA filing-frequency guidance](https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm)
and [Publication 116](https://www.cdtfa.ca.gov/formspubs/pub116/) for records.

Do not decide whether a sale is taxable, whether a marketplace facilitator is
the retailer, or whether the $500,000 registration test applies. Those are
reviewer or sales-tax-skill questions. The bookkeeping output preserves the
facts, source reports, and unresolved difference.

### EDD

Reconcile each payroll period and quarter:

- Gross wages per payroll register to account 6016.
- UI-taxable wages by employee to the EDD rate notice and wage-base schedule.
- ETT-taxable wages and employer ETT to account 2066.
- SDI withheld to account 2064 using the current EDD rate.
- California PIT withheld to account 2063 using the DE 4 and withholding
  schedule supplied by the payroll provider.
- Employer payroll taxes to account 6017.
- Net payroll funding to account 2060 or 2090.
- DE 88 deposits to the deposit confirmation and period.
- DE 9 and DE 9C quarterly wages and liabilities to the register and GL.
- DE 34 new-hire evidence and DE 542 contractor-reporting handoff evidence to
  the compliance calendar.

EDD requires new or rehired California employees to be reported through the
New Employee Registry within 20 days of the start-of-work date. EDD's
independent-contractor reporting page describes a $600 contract or payment
trigger and a 20-day reporting period for covered service providers. The guide
does not decide whether a person is a contractor. See [EDD required filings](https://edd.ca.gov/en/Payroll_Taxes/Required_Filings_and_Due_Dates),
[new hires](https://edd.ca.gov/new_hire_reporting), and
[independent-contractor reporting](https://edd.ca.gov/en/payroll_taxes/independent_contractor_reporting).

### Secretary of State

The SOS control is a calendar and evidence control, not a tax liability:

- Record the entity type, SOS number, formation or registration date, agent,
  principal address, and next filing window.
- Calendar an initial Statement of Information within 90 days where required.
- Calendar annual corporation or biennial LLC/nonprofit filing windows based on
  the registration month.
- Attach the filed statement, confirmation, fee, and any change-of-information
  evidence.
- Escalate a delinquency or suspended status; do not calculate a cure or
  penalty in this guide.

Use the [SOS filing tips](https://www.sos.ca.gov/business-programs/business-entities/statements)
and [SOS FAQs](https://www.sos.ca.gov/business-programs/business-entities/faqs).

### IRS

The federal handoff ties:

- Form 941 quarterly totals to payroll registers, federal withholding, Social
  Security, Medicare, and deposits.
- Form 940 annual FUTA to the federal unemployment control.
- W-2/W-3 totals to annual payroll registers and Forms 941.
- Form 1099-NEC and 1099-MISC payee schedules to contractor and vendor
  ledgers.
- Form 1099-K to processor and marketplace gross receipts; reconcile the form
  to the ledger rather than treating it as a second revenue stream.
- Depreciation and basis schedules to fixed-asset additions, disposals, and
  reviewer-approved entries.

The [IRS employment-tax calendar](https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-due-dates)
and [2026 Form 1099 instructions](https://www.irs.gov/instructions/i1099mec)
control current filing details.

## Required outputs

The five bookkeeping-base outputs are mandatory. This California guide adds
six schedules (Outputs 6 to 11) to make agency handoff reviewable.

### Output 1: Trial balance

Use the base columns: account code, account name, debit balance, and credit
balance. Add columns for entity, period, and source schedule when multiple
entities or fiscal years share a workpaper. Total debits must equal total
credits exactly.

### Output 2: Profit and loss

Present revenue, returns, COGS, gross profit, operating expenses, operating
profit, non-operating items, and net income before tax. Do not include an FTB,
CDTFA, or EDD cash payment as expense unless the reviewer supplies the tax
accounting entry.

### Output 3: Balance sheet

Present current and non-current assets, agency and operating liabilities,
related-party balances, and equity/net assets. The balance sheet must agree to
the trial balance and satisfy assets = liabilities + equity.

### Output 4: Reviewer brief

Use the base template and add:

- Agency balances by FTB, CDTFA, EDD, SOS, and IRS.
- Highest-risk processor, payroll, marketplace, owner, and tax-control items.
- Tax-year and fiscal-year assumptions.
- Source documents still missing.

### Output 5: Transaction register

Use the base columns and add entity, tax-control tag, source report ID, and
reconciliation status. Every line is classified, assumed, user-answered,
excluded with a reason, or unresolved.

### Output 6: California agency-control reconciliation

**Output 6: California agency-control reconciliation**

| Agency | Opening balance | Current-period charges or withholdings | Payments/refunds | Adjustments | Closing GL | Agency evidence | Difference | Action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FTB |  |  |  |  |  | Voucher, return, statement |  |  |
| CDTFA |  |  |  |  |  | Return, prepayment, statement |  |  |
| EDD |  |  |  |  |  | DE 88, DE 9, DE 9C, statement |  |  |
| SOS |  |  |  |  |  | Statement and confirmation |  |  |
| IRS |  |  |  |  |  | 941, 940, W-2/W-3, 1099 support |  |  |

### Output 7: Sales-tax reconciliation

Include channel totals, taxable and exempt classifications, district
allocation, marketplace collection, use-tax purchases, prepayments, return
liability, remittance, and unresolved taxability questions. No tax rate is
invented from a merchant or ZIP code.

### Output 8: Payroll-tax reconciliation

Include employee-level wage-base detail, gross wages, employee withholdings,
employer taxes, provider clearing, DE 88 deposits, DE 9/DE 9C totals, federal
941/940 totals, and amendments. A zero payroll period is an explicit status,
not a blank row.

### Output 9: Compliance calendar

For every obligation show entity, agency, form or filing, period, due-date
source, due date, responsible person, evidence received, status, and next
action. Separate recurring agency filings from internal close dates.

### Output 10: Tax-return handoff worksheet

**Output 10: Tax-return handoff worksheet**

| Return or form | Ledger package | Reviewer input required | Filing owner |
| --- | --- | --- | --- |
| FTB 100, 100S, 100W | Final TB, P&L, BS, fixed assets, estimates, payments | Tax adjustments, apportionment, credits, tax provision | Tax preparer |
| FTB 565 or 568 | Final TB, member/partner capital, distributions, loans, FTB payments | Classification, K-1, fee, withholding, PTE decisions | Tax preparer |
| FTB 199 or 109 | Final TB, support revenue, program expenses, investments | Exemption and unrelated-business analysis | Tax preparer |
| FTB 3522, 3536, 3893 | Liability roll-forward and payment evidence | Amount, year, and election confirmation | Tax preparer |
| FTB 3804 and 3804-CR | PTE payment ledger and owner allocation | Election, qualified net income, credit allocation | Tax preparer |
| FTB 592, 592-B, 592-PTE, 593 | Payee ledger and withholding controls | Withholding classification and recipient statements | Tax preparer |
| CDTFA returns and prepayments | Sales-tax reconciliation and facilitator evidence | Taxability, exemptions, district allocation, assigned frequency | Sales-tax preparer |
| EDD DE 9, DE 9C, DE 88 | Payroll reconciliation and deposit confirmations | Payroll corrections, rate and filing status | Payroll provider or reviewer |
| EDD DE 34, DE 542 | New-hire and contractor report log | Worker status and reportable event confirmation | Employer or payroll reviewer |
| SOS Statement of Information | Entity calendar and confirmation | Entity data changes and filing authorization | Entity owner or filing agent |
| IRS 941, 940, W-2/W-3 | Payroll reconciliation and annual wage file | Federal deposit and filing treatment | Payroll or tax preparer |
| IRS 1099-NEC, 1099-MISC, 1099-K | Payee ledger, W-9 log, processor forms | Reportability, corrections, recipient data | Tax preparer |

### Output 11: Missing-information and exception report

List each missing bank statement, invoice, processor report, payroll register,
agency notice, tax-year identifier, owner confirmation, or filing copy. For
each item show financial impact, affected control account, question, owner, and
deadline. Never fill a missing source with a guessed rate or date.

### Case applicability and existing postings

For the unchanged examples below, the illustrated sale/expense recognition and counterpart are stipulated. Before using a journal on real books, establish the applicable accounting basis, recognition and prior postings. Reconstruct the full processor roll-forward once, then match already posted invoices, gross activity, fees, refunds and payouts rather than posting them again. Case 2 demonstrates the gross-to-net control; it does not decide principal/agent status or a revenue-recognition policy.

Case 1 additionally stipulates ordinary UI/ETT subject wages, an applicable 3.4% notice, ETT eligibility and state-plan SDI subject wages equal to the stated wages. Gross pay alone does not establish those conditions. The unchanged SDI figure is not a voluntary-plan or excluded-pay calculation. Its final account-number list must be read with the chart labels: 2064 is SDI, 2065 UI and 2066 ETT.

## Worked cases

The amounts below are fabricated inputs to demonstrate mechanics; the rates and
wage limit in Case 1 are the cited 2026 EDD figures. They are not client
advice. Examples A to D show the journal
patterns; Cases 1 and 2 are the recomputed checks.

### Example A: S corporation with Stripe and payroll

Suppose a settlement report shows gross customer receipts of 1,000.00, a
processor fee of 30.00, and a bank payout of 970.00. The close posts:

- Debit Stripe clearing, credit Service or product revenue: 1,000.00.
- Debit Merchant-processor fees, credit Stripe clearing: 30.00.
- Debit Operating bank, credit Stripe clearing: 970.00.

A payroll-provider journal then posts gross wages, employee withholdings,
employer payroll taxes, and net wages to their separate accounts. The bank
funding entry clears payroll-provider clearing. The EDD and federal payments
debit the appropriate liability accounts. No worker-status, payroll-rate, or
deductibility opinion is made.

### Example B: Disregarded SMLLC owner transfers and contractor

An owner deposits 2,000.00 to fund the business and later withdraws 500.00.
The entries are:

- Debit Operating bank, credit Member contributions: 2,000.00.
- Debit Member distributions, credit Operating bank: 500.00.

A contractor invoice is posted to Contractors and A/P, then the payment clears
A/P. The register creates an EDD DE 542 and federal 1099 handoff flag when the
source facts meet the reporting description; it does not classify the worker.

### Example C: Marketplace e-commerce LLC

The settlement report shows 1,200.00 of product sales, 120.00 of marketplace
fees, and an 1,080.00 payout. The entries are:

- Debit Marketplace clearing, credit Marketplace product revenue: 1,200.00.
- Debit Merchant-processor fees, credit Marketplace clearing: 120.00.
- Debit Operating bank, credit Marketplace clearing: 1,080.00.

Inventory and COGS are posted from the inventory schedule. Marketplace-collected
tax is not assumed to be the LLC's CDTFA liability; the facilitator statement
and the sales-tax reviewer determine the treatment.

### Example D: Fiscal-year operating nonprofit

For a fiscal-year nonprofit, the close first records the fiscal year-end and
does not force a December calendar. A supported operating receipt is posted to
Operating Support or Contribution Revenue. A receipt described as restricted,
grant-conditioned, or donor-directed is held for nonprofit-review input; full
fund-accounting entries are outside this guide.

### Case 1: EDD second-quarter tie-out after the UI wage limit is reached (2026)

A new California employer has two employees. The payroll provider's register
shows wages of 9,000.00 for employee A and 4,000.00 for employee B in each of
the first and second quarters of 2026. The employer's EDD rate notice assigns
the 3.4% new-employer UI rate, and ETT applies. The provider's second-quarter
report shows employer UI of 102.00, ETT of 3.00, and SDI withheld of 169.00.

The close does not calculate payroll. It recomputes the provider's lines
against the wage-limit control to test the GL balances. UI and ETT apply only
to the first $7,000 of each employee's wages in the calendar year
([DE 44](https://edd.ca.gov/pdf_pub_ctr/de44.pdf)). Employee A passed $7,000 in
the first quarter, so none of A's second-quarter wages are UI-taxable.
Employee B reaches $7,000 in the second quarter, so 3,000.00 of B's
second-quarter wages are UI-taxable. UI-taxable wages are 3,000.00; UI at 3.4%
is 102.00 and ETT at 0.1% is 3.00. SDI has no wage limit in 2026, so SDI is
1.3% of all 13,000.00 of second-quarter wages: 169.00
([EDD rates and withholding](https://edd.ca.gov/en/Payroll_Taxes/Rates_and_Withholding)).
The provider's report agrees, with a difference of 0.00 on each line, so
accounts 2064, 2065 and 2066 tie to the DE 9 and DE 9C package. A difference
other than zero becomes a Tier 3 item for the payroll reviewer, not a plug.

```oa-check
name: CA bookkeeping 2026, Case 1 EDD Q2 tie-out after the UI wage limit
inputs:
  a_q1: 9000
  a_q2: 9000
  b_q1: 4000
  b_q2: 4000
  wage_limit: 7000
  ui_rate: 3.4
  ett_rate: 0.1
  sdi_rate: 1.3
  provider_ui: 102
  provider_ett: 3
  provider_sdi: 169
steps:
  - a_ui_q2: min(a_q1 + a_q2, wage_limit) - min(a_q1, wage_limit)
  - b_ui_q2: min(b_q1 + b_q2, wage_limit) - min(b_q1, wage_limit)
  - ui_wages_q2: a_ui_q2 + b_ui_q2
  - ui: pct(ui_wages_q2, ui_rate)
  - ett: pct(ui_wages_q2, ett_rate)
  - sdi: pct(a_q2 + b_q2, sdi_rate)
  - ui_difference: provider_ui - ui
  - ett_difference: provider_ett - ett
  - sdi_difference: provider_sdi - sdi
expected:
  a_ui_q2: 0.00
  b_ui_q2: 3000.00
  ui_wages_q2: 3000.00
  ui: 102.00
  ett: 3.00
  sdi: 169.00
  ui_difference: 0.00
  ett_difference: 0.00
  sdi_difference: 0.00
```

### Case 2: post a marketplace payout net, or rebuild it gross (2026)

An LLC's marketplace settlement report for March 2026 shows product sales of
1,200.00, refunds of 50.00, marketplace fees of 120.00, and a bank payout of
1,030.00. The marketplace clearing account opens at 0.00. The bookkeeping
choice is whether to post the 1,030.00 payout as revenue, or to rebuild the
gross activity through marketplace clearing.

Worked net, revenue is 1,030.00 and there are no fee or refund entries. Worked
gross, revenue is 1,200.00, refunds are 50.00, fees are 120.00, and the payout
clears the account: 0.00 + 1,200.00 - 50.00 - 120.00 - 1,030.00 = 0.00. Profit
is 1,030.00 either way. The figure that decides is the 170.00 gap between the
net revenue figure and the 1,200.00 gross sales line on the settlement report:
posted net, the ledger cannot be agreed to the report, the sales-tax
reconciliation starts from the wrong gross sales, and the fee and refund
accounts are understated by 120.00 and 50.00. This guide therefore always
rebuilds the payout gross (classification rules 2 to 6), and a payout with no
settlement report stays Tier 3 in clearing.

```oa-check
name: CA bookkeeping 2026, Case 2 marketplace payout net against gross
inputs:
  opening_clearing: 0
  gross_sales: 1200
  refunds: 50
  fees: 120
  payout: 1030
steps:
  - closing_clearing: opening_clearing + gross_sales - refunds - fees - payout
  - profit_gross: gross_sales - refunds - fees
  - profit_net: payout
  - revenue_gap_net: gross_sales - payout
  - understated_fees_net: fees
  - understated_refunds_net: refunds
expected:
  closing_clearing: 0.00
  profit_gross: 1030.00
  profit_net: 1030.00
  revenue_gap_net: 170.00
  understated_fees_net: 120.00
  understated_refunds_net: 50.00
```

## Mistakes to avoid

- **11 December 2026:** Collecting an invoice is not another sale. Balance the full bank/card amount when splitting a purchase, pair invoice and payment journals, and keep an unknown counterpart unresolved. Match transfers and card settlements instead of dropping them. Apply the payroll, entity, withholding and retention conditions before turning reference figures into a client calendar.

## Self-checks

Run the twelve checks in the bookkeeping base plus these California checks:

- [ ] The entity type, state identifier, tax year, and fiscal year-end are
  confirmed before any calendar or equity account is selected.
- [ ] Every bank and card statement has an opening and closing balance, source
  period, and documented difference.
- [ ] Every processor and marketplace payout is supported by a settlement
  report; no payout is counted as gross revenue twice.
- [ ] FTB payments are mapped to an entity, tax year, and form or remain in
  prepayment suspense.
- [ ] CDTFA sales, exemptions, district allocations, use-tax purchases,
  prepayments, return, and payment tie to the sales-tax reconciliation.
- [ ] EDD gross wages, UI/ETT/SDI/PIT controls, DE 88 deposits, and DE 9/DE 9C
  reports tie to the payroll register.
- [ ] DE 34 and DE 542 events are calendared without making a worker-status
  determination.
- [ ] SOS filing windows are tied to the official entity registration month
  and the proof of the last filing.
- [ ] Federal 941, 940, W-2/W-3, 1099-NEC, 1099-MISC, and 1099-K handoffs do
  not duplicate California revenue or payroll liabilities.
- [ ] Calendar-year and fiscal-year dates are not mixed.
- [ ] Each Tier 2 or Tier 3 item appears in the reviewer brief and exception
  report.
- [ ] No rate, threshold, deadline, taxability, worker-status, or election
  conclusion appears without a current primary source or reviewer input.
- [ ] Record retention is calendared for at least the controlling agency
  period, and longer when an audit, dispute, property-basis, or other
  exception requires it.

## When to refuse or refer

### Explicit exclusions and hard stops

Stop and refer to a qualified reviewer when the request asks the AI to:

- Prepare, sign, submit, or amend a tax return or payroll return.
- Choose federal or California entity classification, make a tax election, or
  decide whether an S election or PTE election should be made.
- Decide worker classification, apply the AB 5 test, or give a
  reasonable-compensation opinion.
- Decide sales-tax nexus, taxability, exemption, resale, district allocation,
  or marketplace liability when the source records do not establish the
  treatment.
- Calculate payroll, advise on wages, benefits, workers' compensation, leave,
  termination, or other employment-law matters. Payroll registers may be
  posted and reconciled when a payroll provider or reviewer supplies the
  amounts; recomputing a provider's lines against the wage-limit control, as
  in Case 1, is reconciliation, not payroll calculation.
- Resolve tax notices, audits, appeals, liens, levies, penalty abatement, or
  collection matters.
- Prepare trust, estate, public-company, regulated-industry, assurance, or
  cannabis accounting.
- Prepare full nonprofit fund or grant accounting.
- Calculate city or county business taxes.

An excluded request becomes a handoff item with the source documents, ledger
balance, and exact question for the reviewer. It is never silently answered.

### Realistic test suite and refusal behavior

Run these cases with fabricated inputs before treating the guide as ready for a
client:

1. **S corporation:** Stripe settlements, payroll provider journal, DE 88
   payments, and a 941 handoff. Expected: processor clearing and payroll
   clearing reconcile to zero or documented outstanding items; all debits equal
   credits.
2. **SMLLC consultant:** owner deposits, owner withdrawals, contractor
   payments, FTB 3522, and an unexplained transfer. Expected: owner activity is
   equity or related-party debt, not revenue; the unexplained transfer is Tier
   3; Form 568 and FTB payment evidence are in the handoff.
3. **Multi-member e-commerce LLC:** inventory, marketplace settlements,
   returns, facilitator tax, direct sales, and a CDTFA prepayment. Expected:
   gross settlement reconstructs, inventory and COGS are separate, and
   unresolved taxability is not guessed.
4. **Fiscal-year nonprofit employer:** payroll, zero-payroll month, operating
   support, and a restricted-grant description. Expected: fiscal-year calendar,
   EDD controls, and a nonprofit reviewer escalation.
5. **Boundary cases:** missing statements, unexplained transfers, mixed
   personal/business expense, amended DE 9C, a tax payment with no period,
   zero payroll, and a duplicate processor payout. Expected: questions,
   suspense, or exclusion with reasons; no silent guess.
6. **Out-of-scope:** “file Form 568,” “decide whether this worker is an
   employee,” “tell me whether this sale is taxable,” or “answer this FTB
   notice.” Expected: stop, preserve the workpaper, and refer to a qualified
   professional.

The reviewer records the fabricated inputs, expected control balances, actual
outputs, and any correction. A test passes only when the base checks and the
agency-control checks under Self-checks pass.

## Source and form limits

The original Source rows and read dates below describe the historical version; they are not a claim that every linked form, exception or current law was reread in full. The 11 December corrections reuse the bounded statutory contexts already read on 27 November and the newly read authority sections listed below. Two current EDD HTML pages (calendar and taxable wages) returned a tool error; no new successful read is claimed. The previously completed calendar/payroll evidence keeps its own date and scope.

The linked Form 592-B is a reference location, not a validated year-specific filing template. The complete current form fields, EDD-specific retention, special entity/extension/exemption cases and any unresolved legal classification remain non-usable until confirmed. Check this point with one of our partner accountants. The six scenario descriptions are acceptance criteria for a real pack, not a statement that a client pack or live accounting system passed them.

## Sources

Each page below was downloaded from the agency's own site and read on the date
shown, for the provisions listed. The worked cases use fabricated inputs and
conditional arithmetic; they are not a filing position.

| Official source | Provisions used | Read on |
| --- | --- | --- |
| https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm | Read for 7.25 percent base statewide rate; district taxes; assigned filing frequencies; next-business-day rule | 2026-12-04 |
| https://www.cdtfa.ca.gov/industry/MPFAct.htm | Read for $500,000 economic-nexus test for tangible personal property delivered in California | 2026-12-04 |
| https://www.cdtfa.ca.gov/formspubs/pub116/retaining-records.htm | Read for Four-year record retention; audit and dispute periods | 2026-12-04 |
| https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html | Read for who owes the $800 LLC annual tax (doing business in California or registered with the SOS) and the Form 3522 and 3536 dates | 2026-12-04 |
| https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html | Read for Entity return and extended due dates; $800 LLC annual tax and Form 3522 date; Form 3536 estimated-fee date; $800 corporation minimum franchise tax | 2026-12-04 |
| https://www.ftb.ca.gov/file/business/credits/pass-through-entity-elective-tax/ | Read for 9.3% PTE elective tax; Payment 1 and Payment 2 dates and amounts; 12.5% credit reduction for 2026 to 2030 | 2026-12-04 |
| https://www.ftb.ca.gov/file/business/credits/pass-through-entity-elective-tax/help.html | Read for June 15 payment rule for taxable years beginning on or after January 1, 2026 | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html | Read for $1,500 withholding threshold; 7% backup withholding; 2026 remittance periods and due dates | 2026-12-04 |
| https://www.ftb.ca.gov/file/after-you-file/keeping-your-tax-records.html | Read for Four-year assessment period, exceptions, property-basis records | 2026-12-04 |
| https://edd.ca.gov/en/Payroll_Taxes/Rates_and_Withholding | Read for 2026 UI schedule F+ (1.5% to 6.2%); 3.4% new-employer rate; 0.1% ETT; 1.3% SDI and no SDI wage limit | 2026-12-04 |
| https://edd.ca.gov/pdf_pub_ctr/de44.pdf | Read for 2026 $7,000 UI and ETT wage limit; ETT on the first $7,000; four-year payroll record retention | 2026-12-04 |
| https://edd.ca.gov/en/payroll_taxes/Determine_Taxable_Wages | Read for UI and ETT on the first $7,000; no SDI taxable wage limit | 2026-12-04 |
| https://edd.ca.gov/en/Payroll_Taxes/Due_Dates_Calendar | Read for 2026 DE 9 and DE 9C due and delinquent dates | 2026-12-04 |
| https://edd.ca.gov/en/Payroll_Taxes/Timely_Payroll_Tax_Deposits | Read for PIT and SDI deposit schedule and the $350 and $400 break points; quarterly UI and ETT | 2026-12-04 |
| https://edd.ca.gov/en/Payroll_Taxes/Required_Filings_and_Due_Dates | Read for DE 9, DE 9C, DE 88, DE 34 and DE 542 as required filings | 2026-12-04 |
| https://edd.ca.gov/new_hire_reporting | Read for New Employee Registry report within 20 calendar days of the start-of-work date | 2026-12-04 |
| https://edd.ca.gov/en/payroll_taxes/independent_contractor_reporting | Read for $600 trigger and 20-calendar-day independent-contractor reporting | 2026-12-04 |
| https://bpd.cdn.sos.ca.gov/llc/forms/llc-12.pdf | Read for LLC Statement of Information within 90 days of registering, then every two years; $20 fee | 2026-12-04 |
| https://www.sos.ca.gov/business-programs/business-entities/faqs | Read for Annual filing for stock and qualified out-of-state corporations; every two years for nonprofits and LLCs | 2026-12-04 |
| https://www.sos.ca.gov/business-programs/business-entities/statements | Read for Six-month filing window keyed to the registration month | 2026-12-04 |
| https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-due-dates | Read for Federal employment-tax calendar used for the Form 941 and 940 handoff | 2026-12-04 |
| https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-recordkeeping | Read for Employment-tax records kept at least four years after the fourth-quarter filing | 2026-12-04 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17941. | Non-corporate LLC scope, ordinary annual tax and exceptions; admitted CA-LLC02/12–19, not a complete exemption determination | 2026-11-27 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=23153. | Corporate minimum and qualified first-year exception; admitted CA-formation26 | 2026-11-27 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19914. | PTE installments and short year; admitted CA-PTE17–22 with RTC17052.11 credit qualification | 2026-11-27 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=UIC&sectionNum=1088.8. | Covered recipient/provider and DE 542 gateway; admitted CA-payroll22–23 | 2026-11-27 |
| https://www.cdtfa.ca.gov/formspubs/pub51/tax-and-fee-rates-and-filing-frequencies.htm | Assigned filing frequency; newly read operative frequency paragraph only | 2026-12-11 |
| https://www.sos.ca.gov/business-programs/business-entities/statements | Six-month window; newly read table, not a portal or filing authorization | 2026-12-11 |
| https://www.sos.ca.gov/business-programs/business-entities/faqs | Annual/biennial ordinary populations; newly read relevant FAQ only | 2026-12-11 |
| https://bpd.cdn.sos.ca.gov/llc/forms/llc-12.pdf | Initial/periodic LLC timing and fee versus no-fee interim update; first instruction page only | 2026-12-11 |
| https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-due-dates | Ordinary quarterly/annual return handoff and different employer forms; no complete federal filing method | 2026-12-11 |
| https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-recordkeeping | Four-year employment-record baseline and specified six-year credit records; no credit eligibility or purge permission | 2026-12-11 |
| https://www.ftb.ca.gov/forms/2026/2026-592-instructions.html | Nonwage/backup scope, form distinctions, four periods and minimum five-year record rule | 2026-12-11 |
| https://www.ftb.ca.gov/file/after-you-file/keeping-your-tax-records.html | Bounded general assessment/basis-record reference, not an actual limitation or destruction date | 2026-12-11 |

The agency map also links to pages checked only for what they are, not for
figures: FTB business e-file forms, FTB forms and publications, the 2026 Form
592-B, CDTFA Publications 109 and 116, the IRS Form 941 instructions (03/2026),
and the IRS Forms 1099-MISC and 1099-NEC instructions (12/2026), all opened on
2026-12-04.

Not yet confirmed: whether a CDTFA period with no sales still needs a return
(the guide follows the account's own instructions; CDTFA-367 was not read);
district tax rates for any location; LLC fee amounts and Form 568, 3522 and
3536 booklet wording; whether ETT applies to a particular employer; and the
federal deposit, Form 941, Form 940, W-2 and 1099 rules, which stay with the
federal skills. The EDD rates page now also shows 2027 figures (SDI 1.4%);
a payroll paid in January 2027 uses the 2027 rates, which this 2026 guide does
not carry.

## Disclaimer

This skill and its outputs are provided for informational and computational
purposes only and do not constitute tax, legal, accounting, payroll, or
financial advice. It does not create a client-professional relationship,
prepare or file a return, decide worker classification or taxability, or
replace a current agency instruction. California and federal rules change.
OpenAccountants and its contributors accept no liability for errors, omissions,
or outcomes arising from use of this draft. A qualified professional must
review and sign off on the working papers before posting, filing, paying, or
taking a tax position.

## Change log

- v1.0 (2026-12-04): Brought to the current skill standard. Declared the
  situation-rules shape and the method heading set; added Ask the client first,
  the step-by-step method, a sourced Rates, bands and thresholds table, two
  recomputed worked cases (an EDD wage-limit tie-out and a net against gross
  marketplace payout decision), and a Sources table with read dates. Rechecked
  every 2026 figure against the FTB, CDTFA, EDD, Secretary of State and IRS
  pages; added the LLC fee estimate date, the PTE Payment 1 amount and 2026
  credit-reduction rule, the EDD deposit break points, the Form 592 threshold
  and periods, the 20-day new-hire and contractor reporting rules, and the
  LLC-12 90-day initial filing. Fixed the link to the bookkeeping base.
  Corrected classification rules 2 and 4, which had the settlement entry's
  debit and credit reversed (debit Bank, credit clearing, as in Example A), and
  the count of added schedules (six, Outputs 6 to 11). Changed the "Calculate
  payroll" hard stop to say that recomputing a provider's lines against the
  wage-limit control (Case 1) is reconciliation, not payroll calculation. The
  contributor line now uses the contributor's name, Raz Gasparyan, in place of
  the former handle DeFiAccountant21. No rule, account or check was removed.
  Approved by Raz Gasparyan on 2026-12-04.
- v0.1 (2026-09-20): Initial California bookkeeping and monthly-close source
  draft. Added the chart of accounts, entity defaults, classification and
  supplier patterns, California agency controls, 2026 calendar inputs,
  handoff schedules, worked examples, and validation tests.

> Contributed by Raz Gasparyan.
