---
name: ie-return-assembly
description: "Use this skill last, to put together an Irish individual's income tax return for tax year 2026 from the work done in the other Ireland skills. It decides Form 11 or Form 12, lists the 2026 figures each part uses (rate bands EUR 44,000 single and EUR 53,000 married at 20%, then 40%; main credits EUR 2,000; USC bands to 8%; PRSI Class S at 4.2375%; CGT 33% or 31% by disposal date), adds income tax, USC and PRSI, takes off PAYE and preliminary tax, and sets out the pay and file dates (31 October 2027 for the 2026 Form 11), the late filing surcharge and interest. Trigger on: assemble Irish return, Form 11 2026, Form 12 2026, ROS pay and file, Statement of Liability, balance due Ireland. Out of scope: companies and CT1 (ie-corporation-tax), VAT (ie-vat-return), CAT (ie-cat)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ie-return-assembly"
  jurisdiction: "IE"
  tax_year: "2026"
  last_updated: "2026-12-01"
---

# Ireland: assembling the 2026 individual tax return (Form 11 and Form 12), v1.5

This skill is the last step for an individual's Irish return for tax year 2026. The tax year is the calendar year. The authority is the Revenue Commissioners. It does not redo the work of the other skills. It takes their results, checks that they fit together, adds them up, and produces a working paper, the amount to pay and the dates. It does not file anything: the taxpayer or their agent files on ROS or myAccount.

The detail lives in these Guides. Read the applicable outputs first and link to them. The summary figures below are cross-checks, not permission to skip their eligibility and base conditions. Reuse intake already captured; ask only for missing or contradictory information. Missing upstream results stay explicitly incomplete: never invent income, an identifier, relief, residence, business-use percentage or filing authority.

| Part of the return | Skill |
|---|---|
| Trading income, rates, bands, credits, Form 11 panels | [ie-income-tax-form11](ie-income-tax-form11.md) |
| PAYE workers with side income (Form 12), rental income (Case V), non-residents | [ie-paye-rental-nonresident](ie-paye-rental-nonresident.md) |
| Universal Social Charge | [ie-usc](ie-usc.md) |
| PRSI for the self-employed (Class S) | [ie-prsi-class-s](ie-prsi-class-s.md) |
| Capital gains tax | [ie-cgt](ie-cgt.md) |
| Preliminary tax | [ie-preliminary-tax](ie-preliminary-tax.md) |
| Non-domiciled individuals, remittance basis | [ie-non-dom](ie-non-dom.md) |
| Arriving, leaving, SARP, treaties | [ie-cross-border](ie-cross-border.md), [ie-foreign-tax-and-withholding](ie-foreign-tax-and-withholding.md) |
| Companies (CT1) | [ie-corporation-tax](ie-corporation-tax.md) |

## Who this applies to

- **Individuals filing for tax year 2026.** Self-employed people, proprietary directors, landlords, and employees or pensioners with income or gains that PAYE has not dealt with.
- **Form 11 or Form 12.** A self-assessment registration or return notice must be resolved, rather than ignored because the balance is nil. For PAYE side income, the non-chargeable route requires taxable non-PAYE income no more than EUR 5,000 and gross non-PAYE income no more than EUR 30,000, with the income actually taken into account in PAYE credits/rate band or fully taxed at source under the DIRT rule. Merely requesting coding is not proof that it was applied. Above either limit, or without the applicable collection condition, use the Form 11 gateway. The statutory director/jointly assessed spouse or civil-partner exception must also be checked, including the effectively dormant-company exception; a proprietary director controls directly or indirectly more than 15% of ordinary share capital. Nil taxable profits after allowances or reliefs do not automatically remove chargeability. For this gateway, the cited guidance excludes social welfare payments/pensions and legally enforceable maintenance from non-PAYE income ([Revenue: do you need to submit a tax return?](https://www.revenue.ie/en/jobs-and-pensions/end-of-year-process/need-to-submit-a-tax-return.aspx)). Detail: [ie-paye-rental-nonresident](ie-paye-rental-nonresident.md).
- **Capital gains.** A PAYE worker with a gain reports it on the paper Form 12 or on Form CG1; CGT cannot be reported on the online eForm 12. A Form 11 filer reports it on Form 11 ([Revenue: when and how do you pay and file CGT](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx)).
- **Out of scope here.** Companies (CT1: [ie-corporation-tax](ie-corporation-tax.md)), VAT returns ([ie-vat-return](ie-vat-return.md)), gift and inheritance tax ([ie-cat](ie-cat.md)), trusts and estates (Form 1). Refer those.

## Rates, bands and thresholds

The figures the assembled return uses for 2026. Each upstream skill has the full table and the conditions.

| Item | Amount | Tax year | Source |
|---|---|---|---|
| Standard rate band, single or widowed, no qualifying child | EUR 44,000 at 20%, balance at 40% | 2026 | [Revenue: tax rates, bands and reliefs](https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx) |
| Standard rate band, single with Single Person Child Carer Credit | EUR 48,000 at 20%, balance at 40% | 2026 | same |
| Standard rate band, married or civil partners, one income | EUR 53,000 at 20%, balance at 40% | 2026 | same |
| Standard rate band, married or civil partners, two incomes | EUR 53,000 plus the lower of EUR 35,000 or the lower earner's income; increase cannot be transferred between spouses/civil partners | 2026 | same |
| Single Person credit / Married Person or Civil Partner credit | EUR 2,000 / EUR 4,000 | 2026 | same |
| Employee (PAYE) credit / Earned Income credit (maximum) | EUR 2,000 each, subject to qualifying income/exclusions and the person's shared EUR 2,000 cap | 2026 | same |
| USC: first EUR 12,012 / next EUR 16,688 / next EUR 41,344 / balance | 0.5% / 2% / 3% / 8% | 2026 | [Revenue: USC standard rates](https://www.revenue.ie/en/jobs-and-pensions/usc/standard-rates-thresholds.aspx) |
| USC exemption limit (aggregate income test; exempt receipts and separate USC base still matter) | EUR 13,000 inclusive; above it the whole chargeable base, not only the excess | 2026 | [Revenue: USC](https://www.revenue.ie/en/jobs-and-pensions/usc/index.aspx) |
| USC surcharge on an individual's relevant non-PAYE income over EUR 100,000 | Additional 3% on the excess; do not pool spouses | 2026 | [Revenue: other USC rates](https://www.revenue.ie/en/jobs-and-pensions/usc/other-rates.aspx) |
| PRSI Class S, rate on 2026 income returned through self-assessment | 4.2375%, minimum EUR 650 | 2026 | [DSP: Class S rates](https://www.gov.ie/en/department-of-social-protection/publications/prsi-class-s-rates/) |
| PRSI Class S, weekly rate (directors paying through PAYE) | 4.20% to 30 September 2026; 4.35% from 1 October 2026 | 2026 | same |
| CGT, most gains | 33% on disposals to 6 October 2026; 31% from 7 October 2026 (operative-status qualification below); development land 33% | 2026 | [Revenue: how to calculate CGT](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx) |
| CGT personal exemption | EUR 1,270 | 2026 | [Revenue: what is exempt from CGT](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/what-is-exempt-from-cgt.aspx) |
| PAYE side-income gateway | Taxable EUR 5,000 or less and gross EUR 30,000 or less, plus collection and director conditions above | 2026 | [Revenue: do you need to submit a tax return?](https://www.revenue.ie/en/jobs-and-pensions/end-of-year-process/need-to-submit-a-tax-return.aspx) |
| Preliminary tax: lowest applicable safe harbour | 90% of actual current-year liability, 100% of the previous year, or conditional 105% of the pre-preceding year under the qualifying direct-debit scheme, excluding a nil comparator | 2026 and 2027 | [Revenue: preliminary tax](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx) |

The 31% CGT rate had statutory effect under Financial Resolution No. 3, not merely a Budget announcement. Revenue's rate page, read on 1 December, states that most gains changed to 31% from 7 October 2026; development land remains 33%. The completed legislative check is dated 27 November and does not establish a later Act's status. For a later filing dependent on a replacement Act or cessation, establish the operative provision under [ie-cgt](ie-cgt.md). Cessation has several statutory triggers, including the corresponding Act and four-month rule, with amended Second Reading/recess and dissolution conditions; it does not automatically establish a retrospective 33% liability. Check this point with one of our partner accountants. In a year with gains at 33% and 31%, the EUR 1,270 exemption comes off the 33% gains first (section 601(3), [section 601](https://www.irishstatutebook.ie/eli/1997/act/39/section/601/enacted/en/html)). The table applies the established 2026 rules; it does not treat announcements for later years as enacted 2026 amendments. The annual exemption is personal, cannot be transferred, is for individuals rather than companies/trusts, and is unavailable where section 598 or 599 relief is allowed.

## The taxable base

Build the working paper in this order. Each line comes from the skill named.

1. **Income by source.** Trading profit (Case I and II) after adjustments and capital allowances ([ie-income-tax-form11](ie-income-tax-form11.md)); employment income and PAYE deducted from the year-end employment detail summary; net rent (Case V) and other non-PAYE income ([ie-paye-rental-nonresident](ie-paye-rental-nonresident.md)); foreign income ([ie-non-dom](ie-non-dom.md) for the remittance basis, [ie-foreign-tax-and-withholding](ie-foreign-tax-and-withholding.md) for credits).
2. **Income tax.** Apply the band for the person's status at 20% and the balance at 40%, then subtract credits. Credits reduce tax; they are not deductions from income. Floor income tax at zero: unused personal, Employee or Earned Income credits do not create a cash refund or carry forward. The Earned Income credit is the lower of EUR 2,000 or 20% of earned income, and with the Employee credit cannot exceed EUR 2,000 in total for that person. Rental/interest income does not itself earn this credit; apply the Employee credit's proprietary-director/related-employer exclusions ([Revenue: Earned Income Credit](https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/income-and-employment/earned-income-credit/index.aspx)).
3. **USC.** On total income, a different base from income tax. Use [ie-usc](ie-usc.md) for exempt income, reduced rates and the surcharge. Qualifying active-business allowances/losses have their own rules; passive lessor allowances and pension deductions cannot simply be copied from the income-tax base.
4. **PRSI.** Class S on reckonable self-employed income of EUR 5,000 or more ("Self-employed contributors with annual income of €5,000 or over pay Class S PRSI", [DSP SW14](https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf); detail in [ie-prsi-class-s](ie-prsi-class-s.md)). Confirm the actual age, contribution class, coverage and reckonable base first; EUR 5,000 alone does not prove Class S liability. PRSI uses its own base after qualifying capital allowances and before pension relief. Self-employed company directors can pay Class S through PAYE: reconcile that record and never assess the same contribution twice. Employees' PRSI on pay is already deducted through payroll.
5. **Capital gains.** A separate computation with its own payment dates ([ie-cgt](ie-cgt.md)). It goes on the same Form 11 or paper Form 12, but the CGT is paid on the CGT dates, not with the income tax balance.
6. **Credits for tax paid.** Reconcile income tax, USC and applicable PRSI separately before adding them. Bring PAYE, USC, payroll Class S, PSWT and any other legally available source credits into the correct component once, using the actual statement/certificate; do not offset a deduction against two components. Then deduct preliminary tax allocated to 2026 to obtain the 2026 balance. Keep CGT and next-year preliminary tax separate. An overpayment of actual tax paid is different from unused non-refundable credits; do not infer a refund merely from a negative unrestricted credit total.
7. **Preliminary tax for the next year.** Chargeable persons establish preliminary tax for 2027 with the 2026 balance, including any valid nil prior-year treatment and joint-assessment/special-relief adjustments; do not assume everyone must pay 90% in a first year ([ie-preliminary-tax](ie-preliminary-tax.md)).

Checks before the paper goes to review: the trading turnover agrees with the VAT returns for the year, allowing for timing and exempt sales; the PAYE figures agree with the employment detail summary in myAccount; and every credit claimed has its certificate or statement. The old EUR 1 flag and EUR 100 escalation were working-paper controls, not legal tolerances: investigate every unexplained difference, documenting genuine rounding. Flag differences above EUR 1; treat above EUR 100 as unresolved input before finalisation. Do not equate VAT3 tax boxes with RTD net sales or total turnover. Reconcile amounts on their actual bases, allowing for VAT, reverse charges, timing, exempt sales and corrections.

## Deadlines and filing

| What | Date | Source |
|---|---|---|
| File the 2026 Form 11, pay the 2026 balance and 2027 preliminary tax | 31 October 2027 | [Revenue: pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx) |
| ROS pay and file extension for the 2026 return | No 2027 extension is used or assumed here. The historical 2025-return extension was 18 November 2026, only where the 2025 Form 11, 2025 balance and 2026 preliminary payment all went through ROS | [eBrief 034/26](https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx) |
| Preliminary tax for 2026 (already due) | 31 October 2026; historical 18 November 2026 extension only with all the qualifying ROS pay-and-file conditions above | [Revenue: pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx) |
| Form 12 for 2026 | Revenue's PAYE-return submission window is within four years after the end of the relevant year. In myAccount, use the year-specific Request route to complete the PAYE return; the Statement of Liability follows completion, approximately five working days later. This does not postpone an existing filing notice, Form 11 or CGT deadline | [Revenue: PAYE Income Tax Return](https://www.revenue.ie/en/jobs-and-pensions/end-of-year-process/paye-income-tax-return.aspx) |
| CGT on disposals 1 January to 30 November 2026 | Pay by 15 December 2026 | [Revenue: CGT pay and file](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx) |
| CGT on disposals 1 to 31 December 2026 | Pay by 31 January 2027 | same |
| CGT return for 2026 disposals | 31 October 2027 | same |

Most people filing Form 11 must do so through ROS ([Revenue: do you need to submit a tax return?](https://www.revenue.ie/en/jobs-and-pensions/end-of-year-process/need-to-submit-a-tax-return.aspx)). Keep the ROS acknowledgement.

The published 2025-return guide documents the following procedure; check the actual year-specific form before filing a 2026 return in 2027 ([Revenue, Guide to Completing 2025 Pay and File Self-Assessment Returns, pages 7 to 11](https://www.revenue.ie/en/self-assessment-and-self-employment/documents/guide-pay-file.pdf); no unpublished 2026 form or future portal interface is represented as checked):

- **Registering.** A taxpayer filing their own return registers for ROS in three steps: apply for a ROS Access Number (RAN), apply for a digital certificate using the RAN, then download and save the certificate with a login password.
- **Agents.** An agent files through ROS under its TAIN and must have the client linked on the TAIN Services page. Linking a new client can take 2 to 3 working days, so do it before the deadline week.
- **Paying and submitting.** ROS lists ROS Debit Instruction, online banking and debit/credit card; Revenue accepts Visa/Mastercard for the card channel. Filing and payment are separate obligations: a return may be e-filed early with a chosen payment date up to the filing date. Do not infer settlement from a prepared mandate, saved offline form or filed return. Upload any completed offline file, complete the Statement of Net Liabilities, then sign and submit with the ROS password. Retain the acknowledgement and separate payment confirmation/allocation. myAccount and an authorised monthly direct-debit scheme are distinct routes; choosing a bank debit does not itself qualify for the 105% safe harbour. The unresolved direct-debit scheme-condition conflict is not decided here: do not rely on 105% or deemed payment timing without establishing the actual qualifying conditions. Check this point with one of our partner accountants. Amend a ROS return in ROS; contact Revenue about a paper-return amendment.
- **Attachments.** Do not send supporting documents with the return unless Revenue asks. Keep them for six years for an assurance check or audit.

## Penalties and interest

| Item | Amount | Source |
|---|---|---|
| Return filed less than two months after the deadline | Surcharge of 5% of the tax due, up to EUR 12,695 | [Revenue: pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx) |
| Return filed more than two months after the deadline | Surcharge of 10% of the tax due, up to EUR 63,485 | same |
| Return filed exactly two months after the deadline | Check this point with one of our partner accountants. | Exact-boundary treatment is not certified here. |
| Local Property Tax obligations not met | A 10% surcharge can apply to the final liability, even if the return is on time | same |
| Late payment of income tax or CGT | Interest of 0.0219% per day | [Revenue: guidelines for charging interest on late payment](https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/guidelines-for-charging-interest-on-late-payment.pdf) |

The surcharge is for late filing and can apply even where the tax is paid. Use the statutory surcharge base and permitted source-tax reductions, with the director-specific restriction on PAYE deductions; do not calculate it merely on the balance after preliminary tax. The published Form 11 Panel P calculates its surcharge before deducting preliminary tax from combined Income Tax, USC and PRSI. If LPT is subsequently brought up to date, the surcharge is capped at the LPT liability involved; check the actual missing return/payment/agreed-arrangement conditions. Revenue charges interest where preliminary tax is underpaid, for each day or part of a day past the deadline ([Revenue: preliminary tax](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx); detail in [ie-preliminary-tax](ie-preliminary-tax.md)).

## Cross-border points

- **Non-residents** with Irish income: what is taxed, the section 1032 credits and the 75% test are in [ie-paye-rental-nonresident](ie-paye-rental-nonresident.md). A tenant paying rent directly to the non-resident generally deducts/remits standard-rate withholding (currently 20%). A collection agent can instead deduct/remit 20% and submit Rental Notifications under the compliant-agent route; then the tenant does not also deduct. The agent's alternative section 1034 chargeable route must be distinguished. The landlord still files its own annual Form 11 or CT1 as appropriate, including all its income; reconcile notifications/allocated credits after the necessary tax registration. NLWT is not the final liability and there is no interim refund under this procedure: an excess is addressed through the annual return. Use the actual collection arrangement, not a second automatic tenant deduction ([Revenue TDM 45-01-04A](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-45/45-01-04a.pdf)).
- **Arriving or leaving in 2026**: residence, split-year treatment for employment income and SARP are in [ie-cross-border](ie-cross-border.md). Assemble the return only after that skill fixes residence for 2026.
- **Not domiciled in Ireland**: foreign income and foreign gains on the remittance basis ([ie-non-dom](ie-non-dom.md)). Establish eligibility and source first: Irish-source income and Irish employment duties do not become exempt because the individual is non-domiciled. The remittance rules apply only within their legal scope, and receipts of property, money/value, credit and deemed or indirect remittances cannot be reduced to bank transfers alone.
- **Foreign tax paid**: the credit and treaty rates are in [ie-foreign-tax-and-withholding](ie-foreign-tax-and-withholding.md). Reconcile the foreign tax statement and source-specific relief computation. If evidence is missing, mark the credit and affected net balance provisional and obtain the evidence; do not present either a permanent denial or an invented credit as settled. Treaty allocation and any USC relief need their own computation.

Treaty tie-breakers, dual-resident years, disputed credit allocation and missing remittance facts are nonusable unresolved outcomes here. Check this point with one of our partner accountants.

## Working paper, reviewer brief and taxpayer action list

Produce the package already requested from the intake and upstream results. Continue draft reconciliation when a line is missing, but mark the affected computation and deliverable incomplete. Never label the package ready to file while a material figure, identification or operative rule is unresolved. Review is a professional working-paper control; this Guide does not claim that a particular professional body must sign every return as a statutory filing condition.

| Working-paper schedule | Inputs and reconciliation |
|---|---|
| Cover and identifiers | Taxpayer, PPSN/TRN, year, status/assessment basis, spouse/civil-partner details where relevant, dependants, tax registrations, agent authority and current ROS certificate. Company CRO/TRN and accounting period belong to the separate company package. Keep confidential identifiers in the authorised working file. |
| Accounts and adjustments | Turnover, accounts profit, add-backs, evidence-based private use, capital-allowance pools/balancing items and loss memorandum from the income-tax computation. Distinguish current claims, carry-forwards and elections; no guessed 50% business-use default. |
| Income by source | Employment/BIK, trade, each rental property, interest/dividends, foreign income and CGT disposals, with gross amounts, deductions, source taxes and upstream references. Do not treat every foreign receipt as Case III or treat DIRT as a universal exemption from all charges. |
| Reliefs and credits | Personal/Employee/Earned Income eligibility, pensions and any investment relief (EII/SCI or other claimed relief), with certificates, actual contribution/subscription dates and the applicable claim deadline. Missing evidence is a provisional line, not an invented relief or permanent rejection. |
| USC and PRSI | Separate bases, each person's rates/exemptions, contribution classification and amounts already dealt with through PAYE. Passive landlord capital allowances do not reduce USC merely because they reduce income-tax rental profit. |
| Withholding and final assessment | Reconcile PAYE, USC, payroll Class S, PSWT, DIRT and foreign-tax relief to their legally correct components and records; show combined liability, preliminary payments and balance/overpayment without double credits. |
| CGT | Asset/contract/disposal dates, proceeds, allowable costs/losses, relief, exemption allocation, rate buckets, separate payment dates and return fields, including no-tax disposals that still require a return. |
| Cross-check summary | Bookkeeping versus income/VAT bases, payroll statements, source credits, component totals, preliminary-tax comparator and bank allocation. List each difference, resolution, source and remaining hold. |
| Payment schedule | Separate tax head and period, amount, safe-harbour basis if applicable, deadline, payment channel/reference, settlement status and filing acknowledgement. Filing alone does not establish payment. |

The reviewer brief names the return/year, component computations and schedules, evidence and legislative positions, preliminary-tax calculation, amounts paid/balance, unresolved inputs, referrals and remaining filing actions. Include any VAT/payroll reconciliation, business-use, pension, investment-relief, related-party and cross-border flags actually relevant to the taxpayer. Keep missing upstream work visible instead of inventing a conservative numerical default.

The taxpayer action list names each evidence item still needed, authorisation/registration/certificate work, amount and period to pay, actual deadline, return to submit, and acknowledgement/settlement to retain. Ask only for information not already in the intake. Unresolved identification or certificate access prevents final submission, not preparation of the available draft.

Where files are requested, retain the original three-part output: a master workbook, reviewer brief and taxpayer action list. Use the actual taxpayer and year in filenames; the older [taxpayer_slug]_2025_ie_master.xlsx template remains a 2025 template, not a 2026 case. Workbook tabs cover identifiers, individual panels, allowances, losses, USC/PRSI, preliminary tax, CGT, applicable VAT/payroll reconciliations, cross-checks and payment schedule. Check live formulas, totals and missing references. Do not silently call a partial output complete or hard-code a platform-specific output directory.

## Earlier package topics and separate returns

The earlier 2025 capstone also assembled company, VAT, payroll and CAT packages. These topics remain in the handoff, with explicit destinations; their liabilities are not folded into the individual's income-tax balance.

| Earlier topic | Destination and output to retain |
|---|---|
| CT1 trading/passive income, add-backs, allowances and losses; group/consortium relief and gains | [ie-corporation-tax](ie-corporation-tax.md): company computation, accounting period, source schedules and tax reconciliation. Company gains do not use an individual's annual exemption. |
| Close-company participators, investment/service-company surcharge and distributions | The company Guide's status and surcharge schedules; never assume either close or non-close status merely to finish the package. |
| R&D credit, startup relief, iXBRL, CFC/hybrids, interest limitation and Pillar Two | Company Guide for its supported methods and conditions, with [ie-transfer-pricing](ie-transfer-pricing.md) for related-party documentation. Retain the research narrative, expenditure schedule, financial statements/tagging and regime-scope/election questions. No generic historical R&D rate, blanket iXBRL exemption, transfer-pricing turnover threshold or assumed Pillar Two exclusion is used here. |
| Company preliminary/final tax, company return and CRO B1 | Company Guide and [ie-formation](ie-formation.md). Keep CRO annual return separate from tax filing. The original calendar-2025 company example retains its 31 December 2025 period end and ordinary electronic CT1/balance date of 23 September 2026; this is not a general rule for short periods, winding up or every period-end day. The old 23 November 2025 preliminary illustration needs the company's actual small/large/first-period conditions before use. |
| VAT3, RTD, VIES, postponed accounting and registration/planning | [ie-vat-return](ie-vat-return.md): return periods, net-sales/purchases schedules, VAT amounts and reconciliations. RTD uses values exclusive of VAT; do not make it equal the sum of VAT3 tax boxes. RTD's ordinary ROS date is the 23rd of the month after the accounting period ends, not invariably the final VAT3 deadline. The original December-2025/January-2026 reference remains historical. |
| Employer PAYE/USC/PRSI, BIK and payroll corrections | [ie-payroll](ie-payroll.md): actual payroll submissions/statements and each person's deductions. Old P30/P60 labels are historical; reconcile the appropriate modern records rather than treating an employer payment as a second employee credit. |
| Gifts/inheritances and IT38 | [ie-cat](ie-cat.md): valuation date, prior benefits, relationship, relief and actual CAT payment/filing pathway. No automatic “31 October after valuation” or ROS-extension rule is imported into an individual's return. |
| Pensions, investment relief, capital allowances, losses and future-year planning | The income-tax Guide's supported claim limits and elections; carry forward the evidence and pool/loss memorandum. Do not repeat the older unconfirmed standard-fund schedule, a blanket January direct-debit deadline, or unverified future Budget figures. |
| Non-dom, split year, SARP/FED, treaty residence and social-security coverage | Applicable [ie-non-dom](ie-non-dom.md), [ie-cross-border](ie-cross-border.md), [ie-foreign-tax-and-withholding](ie-foreign-tax-and-withholding.md) and [ie-prsi-cross-border](ie-prsi-cross-border.md) outputs. Unresolved residence, attribution or coverage stays flagged. |
| Trusts/estates, stamp duty, customs/excise, VRT, DWT reclaims, LPT assessment, MAP/APA and financial vehicles | Outside this individual assembly method. Retain the exact topic and missing specialist determination in the reviewer brief: Section 110, IREF, REIT, ICAV/AIF, detailed Pillar Two/GIR/elections and transfer-pricing disputes are not inferred from ordinary-return figures. Check this point with one of our partner accountants. |

For a historical 2025 individual package, the statutory pay-and-file date was 31 October 2026, with the qualifying ROS extension to 18 November 2026 for the 2025 Form 11/balance and 2026 preliminary tax. Those dates are past at this read and must not be relabelled the 2026 return deadline. Historical 2025 CGT payment dates remain 15 December 2025 for January–November disposals and 31 January 2026 for December disposals; the ordinary CGT return date was 31 October 2026. A prior unresolved filing/payment needs its actual compliance position, not a newly invented extension.

The specific unverified outcomes above are nonusable until resolved. They do not prevent preparation of the supported ordinary individual computation. Check this point with one of our partner accountants.

## Worked examples

### Example 1: sole trader, Form 11 for 2026

Aoife is single, resident and Irish domiciled, with no children. Her adjusted trading profit for 2026 is EUR 60,000. She has no other income. She paid EUR 14,000 preliminary tax for 2026 on 31 October 2026.

This preserves the original ordinary-rate calculation and inputs. It is conditional on the upstream Class S coverage/base and ordinary USC eligibility used by the example; her age or insurance status is not supplied and is not invented.

- Income tax: EUR 44,000 at 20% is EUR 8,800. EUR 16,000 at 40% is EUR 6,400. Gross EUR 15,200, less the Single Person credit EUR 2,000 and the Earned Income credit EUR 2,000: EUR 11,200.
- USC: EUR 12,012 at 0.5% is EUR 60.06. EUR 16,688 at 2% is EUR 333.76. The rest, EUR 31,300, at 3% is EUR 939.00. Total EUR 1,332.82.
- PRSI Class S at 4.2375%: EUR 2,542.50. That is above the EUR 650 minimum.
- Total for 2026: EUR 15,075.32. Less preliminary tax paid, EUR 14,000: balance EUR 1,075.32, due with the Form 11 by 31 October 2027.
- Preliminary tax for 2027 is due the same day. On the 100% test it is EUR 15,075.32.

```oa-check
name: Single sole trader, profit EUR 60,000, Form 11 for 2026
inputs:
  profit: 60000
  band: 44000
  credits: 4000
  prelim_paid: 14000
steps:
  - income_tax: band * 0.20 + (profit - band) * 0.40 - credits
  - usc: 12012 * 0.005 + 16688 * 0.02 + (profit - 12012 - 16688) * 0.03
  - prsi: profit * 0.042375
  - total: income_tax + usc + prsi
  - balance: total - prelim_paid
expected:
  income_tax: 11200.00
  usc: 1332.82
  prsi: 2542.50
  total: 15075.32
  balance: 1075.32
```

### Example 2: employee with share sales either side of 7 October 2026

Ciarán is a PAYE employee. Payroll has dealt with his salary in full. He sold listed shares twice in 2026: on 15 September, a gain of EUR 6,000, and on 10 November, a gain of EUR 10,000. He has no losses. He has no other non-PAYE income. That fact alone does not settle chargeability: check the director, return-notice and PAYE gateway above. If he is not otherwise required to file Form 11, the CGT return can be paper Form 12 or Form CG1; otherwise use Form 11.

- The September gain is before 7 October 2026, so 33% applies. The November gain is after, so 31% applies ([ie-cgt](ie-cgt.md)).
- The EUR 1,270 exemption comes off the 33% gain: where gains are taxed at more than one rate, section 601(3) gives the exemption against the gains at the higher rate first ([section 601](https://www.irishstatutebook.ie/eli/1997/act/39/section/601/enacted/en/html)).
- CGT: (EUR 6,000 less EUR 1,270) at 33% is EUR 1,560.90. EUR 10,000 at 31% is EUR 3,100.00. Total EUR 4,660.90.
- Both disposals are in the 1 January to 30 November period, so the whole EUR 4,660.90 is due by 15 December 2026.
- He reports the gains by 31 October 2027: paper Form 12/Form CG1 if not otherwise a Form 11 filer, or Form 11 if chargeable. The online eForm 12 cannot report CGT. Filing is required even if relief or losses eliminate the tax.
- Retained 33% counterfactual: EUR 10,000 × 33% = EUR 3,300.00. This is arithmetic only, not a rule that later cessation automatically retrospectively taxes his November disposal at 33%. The actual operative-status dependency is set out above.

```oa-check
name: Two 2026 share gains either side of 7 October 2026, exemption against the 33% gain (section 601(3))
inputs:
  gain_before: 6000
  gain_after: 10000
  exemption: 1270
steps:
  - cgt_33: (gain_before - exemption) * 0.33
  - cgt_31: gain_after * 0.31
  - total_cgt: cgt_33 + cgt_31
  - cgt_after_if_lapsed: gain_after * 0.33
expected:
  cgt_33: 1560.90
  cgt_31: 3100.00
  total_cgt: 4660.90
  cgt_after_if_lapsed: 3300.00
```

## Ask the client first

- Were you resident in Ireland for all of 2026, and are you Irish domiciled? This decides which income is taxed and which skills apply.
- Confirm the director/shareholding and jointly assessed spouse/civil-partner facts, dormant-company exception, existing self-assessment registration and any return notice.
- Reuse the recorded non-PAYE gross/net amounts, source exclusions and actual PAYE coding/DIRT treatment; apply both EUR 5,000/EUR 30,000 limits with the director exceptions, not the thresholds in isolation.
- Are you single, married or in a civil partnership, and are you assessed jointly? This sets the rate band and credits.
- Did you sell or give away any asset in 2026, and on what contract date? The date sets the CGT rate and payment date.
- How much preliminary tax did you pay for 2026, and how much PAYE, USC and withholding tax was deducted?

## Sources

| Source | URL | Read on |
|---|---|---|
| Revenue, tax rates, bands and reliefs (2026 bands and credits) | https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx | 2026-10-23 |
| Revenue, USC standard rates and thresholds 2026 | https://www.revenue.ie/en/jobs-and-pensions/usc/standard-rates-thresholds.aspx | 2026-10-23 |
| Revenue, USC overview (EUR 13,000 exemption limit) | https://www.revenue.ie/en/jobs-and-pensions/usc/index.aspx | 2026-10-23 |
| Revenue, other USC rates (3% surcharge) | https://www.revenue.ie/en/jobs-and-pensions/usc/other-rates.aspx | 2026-10-23 |
| Department of Social Protection, PRSI Class S rates | https://www.gov.ie/en/department-of-social-protection/publications/prsi-class-s-rates/ | 2026-10-23 |
| Revenue, how to calculate CGT (31%, 33%, development land) | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx | 2026-12-01 |
| Dáil Éireann debate, 6 October 2026, Financial Resolution No. 3 | https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-10-06/debate/mul@/main.xml | 2026-10-23 |
| Revenue, what is exempt from CGT (EUR 1,270) | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/what-is-exempt-from-cgt.aspx | 2026-10-23 |
| Revenue, when and how do you pay and file CGT | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx | 2026-10-23 |
| Revenue, do you need to submit a tax return? (Form 11 and Form 12) | https://www.revenue.ie/en/jobs-and-pensions/end-of-year-process/need-to-submit-a-tax-return.aspx | 2026-10-23 |
| Revenue, PAYE Income Tax Return (four-year limit) | https://www.revenue.ie/en/jobs-and-pensions/end-of-year-process/paye-income-tax-return.aspx | 2026-12-01 |
| Revenue, pay and file (31 October, extension, surcharges) | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx | 2026-10-23 |
| Revenue, preliminary tax | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx | 2026-10-23 |
| Revenue, eBrief 034/26 (ROS extension to 18 November 2026) | https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx | 2026-10-23 |
| Revenue, guidelines for charging interest on late payment | https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/guidelines-for-charging-interest-on-late-payment.pdf | 2026-10-23 |
| Revenue, Earned Income Credit | https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/income-and-employment/earned-income-credit/index.aspx | 2026-10-23 |
| Revenue, Guide to Completing 2025 Pay and File Self-Assessment Returns (ROS registration, payment methods, six-year retention) | https://www.revenue.ie/en/self-assessment-and-self-employment/documents/guide-pay-file.pdf | 2026-12-01 |
| Taxes Consolidation Act 1997, section 601 as enacted (exemption against the higher-rate gains first, subsection (3)) | https://www.irishstatutebook.ie/eli/1997/act/39/section/601/enacted/en/html | 2026-10-23 |
| Department of Social Protection, SW14 (January 2026): Class S from EUR 5,000 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf | 2026-10-23 |
| TCA Part41A guidance and PAYE/non-PAYE chargeability | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part41a.pdf | 2026-11-27 |
| FA2014s86 PAYE-side-income collection conditions | https://www.irishstatutebook.ie/eli/2014/act/37/section/86/enacted/en/html | 2026-11-27 |
| FA2015s13 side-income threshold | https://www.irishstatutebook.ie/eli/2015/act/52/section/13/enacted/en/html | 2026-11-27 |
| Revenue TDM42-04-13 chargeability and nil-profit conditions | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-42/42-04-13.pdf | 2026-11-27 |
| FA2024s3 income-tax bands and main credits | https://www.irishstatutebook.ie/eli/2024/act/43/section/3/enacted/en/html | 2026-11-27 |
| FA2025s2 USC2026 rate table | https://www.irishstatutebook.ie/eli/2025/act/18/section/2/enacted/en/html | 2026-11-27 |
| Revenue Part18D USC base and exemption guidance | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part18d.pdf | 2026-11-27 |
| Revenue PRSI self-assessment base | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/prsi-need-pay.aspx | 2026-11-27 |
| FA2012Schedule4 specified-return/preliminary-tax rules | https://www.irishstatutebook.ie/eli/2012/act/9/schedule/4/enacted/en/html | 2026-12-01 (completed preliminary-tax clauses reused) |
| TCA1084 statutory surcharge and director conditions | https://www.irishstatutebook.ie/eli/1997/act/39/section/1084/enacted/en/html | 2026-11-27 |
| Revenue remittance-basis/foreign-employment conditions | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf | 2026-12-01 (completed non-dom clauses reused) |
| Revenue NLWT tenant/collection-agent and annual-return conditions | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-45/45-01-04a.pdf | 2026-12-01 (completed rental clauses reused) |
| Revenue Part45 compliant collection-agent/tenant conditions | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part45.pdf | 2026-12-01 (completed rental clauses reused) |
| Revenue RTD net values and accounting-period deadline | https://www.revenue.ie/en/tax-professionals/tdm/value-added-tax/part09-obligations-accountable-persons/return/VAT-RTD-S76.pdf | 2026-11-26 |

Not yet confirmed: a future 2027 ROS extension or unpublished year-specific form procedure; a fresh 1 December Bill 98/Finance (No. 2) Act status; disputed remittance, foreign-credit, non-resident collection and refund entitlement in an individual case. These specific outcomes are not usable as settled advice. Check this point with one of our partner accountants. The earlier PAYE/PSWT-only refund proposition is not reinstated: non-refundable personal credits and repayment of actual tax paid are separate issues.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-01. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ie-return-assembly` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ie-return-assembly. If neither is available, confirm every figure against the official source pages cited above before relying on it.
