---
name: us-nonresident-withholding-1042-w-8
description: "Documented chapter 3 withholding and reporting on payments to foreign beneficial owners for 2026. Covers the individual and corporate statutory populations, W-8 documentation and validity, ordinary US-source income and rates, qualified ECI and portfolio-interest boundaries, scholarship rates, deposit timing and carryovers, and Forms 1042/1042-S filing and reconciliation. Does not determine undocumented-payee presumptions, entity or worker classification, treaty entitlement, portfolio qualification, FATCA execution, or contractual gross-ups. Trigger on \"Form 1042\", \"Form 1042-S\", \"W-8BEN\", \"W-8BEN-E\", \"foreign payee withholding\", \"chapter 3 withholding\", \"NRA withholding\". Federal only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-nonresident-withholding-1042-w-8"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# US withholding on payments to foreign persons: W-8 forms, Forms 1042 and 1042-S, 2026

> **Working draft.** Uses the selected IRS instructions and statutory provisions listed below. Apply the actual documented population and exceptions before calculating withholding; a form name, foreign address or registered-bond label does not itself establish an exemption.

**Answer first.** For an ordinary documented foreign beneficial owner receiving taxable US-source fixed or determinable annual or periodical income, chapter 3 withholding is generally **30% of taxable gross**, subject to its actual statutory exceptions and a properly established treaty reduction. Section 1441 covers nonresident individuals and foreign partnerships; section 1442 supplies the foreign-corporation rule. Qualifying noncompensatory scholarships have a separate **14%** branch. Establish source and documentation, apply the proper rule, deposit on time, and reconcile Forms 1042 and 1042-S. The general filing/furnishing date for 2026 payments is **15 March 2027**, with the applicable holiday rule. Required electronic Forms 1042-S for that filing season use IRIS.

## Scope and who this is for

In scope: ordinary direct payments to documented foreign beneficial owners, the applicable chapter 3 base/rate, actual ECI/portfolio-exemption boundaries, deposit timing, annual reconciliation, and ordinary filing/corrections. A withholding agent may be US or foreign and may remain an agent even where another person has withheld. The full tax is collected only once.

This method does not determine residence, employee status, entity classification, treaty entitlement or securities qualification. These are legal determinations, not facts created by checking a box. An unestablished gateway produces no exemption or payable calculation under this Guide.

| Original topic | Route / supplied boundary |
| --- | --- |
| FIRPTA/Form 8288 | `us-firpta-withholding-8288`; no real-property withholding computation here |
| Foreign person's own US return | `us-form-1040-nr-nonresident-return` |
| Foreign-owned US company/Form 5472 | `us-form-5472-foreign-owned-us`; no entity-classification election method here |
| US contractors/W-9/1099-NEC | `us-1099-nec-issuance`; actual US status does not remove other reporting/backup duties |
| Nonresident employee wages/W-2/941 | `us-form-941-940-payroll`; no worker-classification or wage computation here |
| US tax residence | `us-tax-residency`; foreign address alone is insufficient |
| FATCA/intermediaries/flow-through entities | System and documentation boundary only; no chapter 4/pooling/default-rate application supplied |
| Section 1446/foreign partners | Separate partnership regime; no ECTI or partnership-interest transfer calculation supplied |

## Ask the client first

1. Identify the actual payee, beneficial owner, legal/tax status and any intermediary, joint ownership or special entity status. Obtain the proper signed documentation and assess its reliability.
2. Record the payment's nature, source, taxable gross, dates and amounts. For services, establish actual performance locations and the appropriate allocation; do not decide worker classification here.
3. Record every 2026 payment to each recipient. Distinguish income type, applicable rate, account and reporting capacity where required.
4. Identify any claimed treaty article/rate, actual eligibility, required TIN and additional representations. For individual service exemptions, a W-8BEN is not the exemption form; this Guide does not implement Form 8233's effective-exemption procedure.
5. For ECI or portfolio claims, establish the applicable legal gateway. The conditional effects below do not determine eligibility from a label or certificate alone.
6. Obtain the payer's EIN, applicable filing/e-file obligations and approved electronic deposit arrangements. Determine actual outstanding liabilities and deposits before applying the carryover rules.

## The method, step by step

### Rates, bands and thresholds

| Item | Rate, amount or deadline | Conditions / source |
| --- | --- | --- |
| Ordinary taxable US-source FDAP | 30% of taxable gross | Actual 1441/1442 population and exceptions, not every foreign payment; [1441](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap3-subchapA-sec1441.htm), [1442](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap3-subchapA-sec1442.htm), [2026 Pub 515](https://www.irs.gov/pub/irs-pdf/p515.pdf) |
| Specified taxable noncompensatory scholarship | 14% | Full degree/nondegree/F/J/M/Q/grantor conditions below, not every scholarship; [1441](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap3-subchapA-sec1441.htm) / [Pub 515](https://www.irs.gov/pub/irs-pdf/p515.pdf) |
| Treaty reduction | No country rate supplied | Actual treaty entitlement, documentation and effective procedure required; [Pub 515](https://www.irs.gov/pub/irs-pdf/p515.pdf) / [W-8BEN instructions](https://www.irs.gov/pub/irs-pdf/iw8ben.pdf) |
| Deposit threshold at quarter-month end | At least USD 2000 undeposited | 3 business days; complete monthly/December carryover conditions below; [1042 instructions](https://www.irs.gov/pub/irs-pdf/i1042.pdf) |
| Monthly deposit threshold | At least USD 200 but less than USD 2000 | 15 days after month end, subject to the carryover/December rules; [1042 instructions](https://www.irs.gov/pub/irs-pdf/i1042.pdf) |
| General 2026 filing/furnishing date | 15 March 2027 | Separate return/recipient obligations and holiday rule; [2026 Form 1042-S instructions](https://www.irs.gov/pub/irs-pdf/i1042s.pdf) |

### 1. Associate the payment with reliable documentation

Use W-9 for an actual US person; W-8BEN for a foreign individual beneficial owner; W-8BEN-E for a foreign entity beneficial owner and its required chapter 4 status; W-8ECI only within its actual ECI scope; W-8EXP for its specified government/organization population; W-8IMY for an intermediary/flow-through arrangement with the required additional information. W-8IMY does not universally mean a simple stack of owners' forms: statements and pooling depend on the actual regime. W-8EXP does not itself prove tax exemption.

Obtain the appropriate documentation before payment and reliably associate the amount with it. An unsigned, incomplete, expired, inconsistent or otherwise unreliable form cannot support the claimed treatment. Actual knowledge and reason to know matter; a claim that contradicts relevant account information cannot simply be accepted. Joint payees require their own documentation; do not presume all are foreign.

W-8BEN normally runs from signature through the last day of the third succeeding calendar year, unless a change makes it incorrect; some forms remain valid indefinitely under the applicable conditions. A W-8BEN signed **10 June 2023** therefore ordinarily runs through **31 December 2026**, absent a relevant change, but determine the actual applicable validity rule before requiring a new form for **2027**. If a change makes information incorrect, notify the withholding agent, payer or FFI within 30 days and provide a new W-8BEN or other appropriate form. The instructions' new-form caution allows an exception to its 30-day requirement when the person is no longer an account holder of the requester that is an FFI and will receive no future payment with respect to the account.

The beneficial owner or legally authorized representative signs/dates the form; a proper POA is needed for an agent. A genuine electronic signature may be accepted with the required evidence; a typed name alone is not an electronic signature.

**No valid documentation:** the old universal “presume foreign and withhold 30%” instruction is withdrawn. Pub 515 requires the specific incorporated presumption rules. This Guide does not supply their complete branches or an undocumented-payee withholding or backup amount, zero or exemption. Resolve that legal analysis before using a rate; do not convert the unread branch into an assumed client fact.

### 2. Establish source and taxable gross

For ordinary services, source follows where the services were performed, not the contract location, payment location or payer residence. For mixed services, make an accurate allocation based on the facts and circumstances; a time allocation is usual, not universal. The ordinary time calculation is total compensation multiplied by US service days divided by total service days.

Under the general source summary, dividends depend on the corporation's source status, interest on payer residence, rents on property location, patent/copyright royalties on where the property is used, and natural-resource royalties on where the property is located. Apply the actual specific rule and any exceptions rather than using the payer's address for every income type. The ordinary fully foreign-source service fee to a documented foreign individual is not a US-source chapter 3 payment; no 1042-S is required for that ordinary foreign-source fee. This is not a presumption for an undocumented person or a special-source/other-regime result.

Withhold on taxable gross without ordinary deductions when the payment is made, credited or made available for the payee's benefit. Liability is not limited to cash transfers. The agent is liable for required tax; collection occurs once. If the payee actually satisfies its US tax liability, the agent may still owe withholding-related interest/penalties rather than the tax again.

A payer's agreement to bear tax raises a separate gross-up issue. **No contractual net-to-gross calculation is supplied here.** Establish the taxable gross under the applicable law before calculating an amount. The rule for reporting tax paid from the agent's own funds in 1042-S box 11 is not proof of that gross-up formula.

### 3. Apply only established exceptions or reductions

**ECI.** A W-8ECI must represent actual beneficial ownership, ECI and the required gross-income inclusion. The ordinary exemption does not cover individual personal services, partnership ECTI, US-real-property disposition income, or the specified foreign-corporation personal-service branch. The corporate exclusion concerns a corporation otherwise qualifying as a personal holding company, a contract for an individual’s services whom it has no right to designate, and the specified individual’s ownership of at least 25% of stock value during the tax year. Its legal status and full conditions must be established; this Guide supplies no exemption outcome for an unresolved case. Do not equate any W-8ECI with zero withholding. Reporting is a separate question, even when withholding is exempt.

**Portfolio interest.** Sections 1441(c)(9) and 1442 provide the effect of qualifying portfolio interest, subject to their knowledge/exception conditions. However, **this Guide does not determine portfolio qualification** from registered status, a foreign-parent label or a brief checklist. Obligation vintage, registration/documentation, contingent interest, ownership/attribution, bank-loan and related-CFC rules can matter. No eligibility or exemption is established by those labels alone, and no incomplete ownership/relationship test is supplied as a calculator. The original worked case expressly stipulates qualifying portfolio interest; that stipulated input is retained without certifying a real bond's eligibility.

**Bank deposit interest.** The ordinary chapter 3 exemption concerns interest not connected with a US business from deposits with persons carrying on a banking business; qualifying deposits or withdrawable accounts with federally or state-chartered and supervised savings institutions where the interest is or would be deductible; or amounts left with an insurer under an agreement to pay interest. It is not a universal reporting exemption or a chapter 4 determination. Actual 2026 Form 1042-S instructions direct the applicable deposit-interest reporting population to Rev. Proc. 2024-42 or a superseding procedure effective 1 January 2026. This Guide does not choose or certify that jurisdiction list, its supersession or a particular country's reporting outcome. Establish that separately before deciding reportability; no country facts are invented.

**Scholarships.** First distinguish noncompensatory scholarship/grant income from pay for services. For a degree candidate at the qualifying educational organization, amounts required by the grant conditions to be used for tuition/enrollment fees and required course fees/books/supplies/equipment are outside the taxable scholarship amount; the taxable nonqualified part paid to a nonresident temporarily present in F/J/M/Q status has the 14% branch; other immigration statuses have 30% withholding. For a nondegree recipient in F/J/M/Q status, 14% applies to a US-source study/training/research grant only when made by an organization described in section 501(c)(3) and exempt under 501(a), a foreign government, the United States or its instrumentality/agency, a state/possession/political subdivision or DC, or an international or qualifying binational/multinational Fulbright-Hays organization. Otherwise the taxable US-source grant has 30% withholding. The compensatory or alternate-wage procedures are not calculated here.

**Treaties.** A rate written on a form is not enough. Establish treaty residence/beneficial ownership, derivation and applicable LOB test for an entity, required TIN and reliable documentation, then the actual income article and conditions. W-8BEN Part II line 9 identifies the country; line 10 is for additional conditions, not every interest/dividend claim. Personal-service treaty exemptions use Form 8233 rather than W-8BEN. The old alternative “get 8233 before payment and pay without withholding” is withdrawn: its effective-exemption procedure is not supplied here. No zero result follows merely from receipt of that form.

### 4. Screen other systems before using chapter 3

Actual chapter 4 withholding on the same payment displaces chapter 3 withholding to that extent; do not charge two 30% amounts. A chapter 3 exemption need not be a chapter 4 exemption. The full FATCA status/payment/IGA procedure, generic passive-NFFE rate, intermediary pools, government/tax-exempt applications, special possessions-corporation treatment under 1442(c), and section 1446 calculations are not supplied. If one is implicated, no rate/exemption/payable result for that branch is provided here. This preserves the system boundary rather than turning ordinary uncertainty into a generic referral or assumed zero.

### 5. Deposit the liability on the complete timing rules

Keep liability separate from deposits and reconcile both. Quarter-monthly periods end on the **7th, 15th, 22nd and month-end**. For this rule a business day excludes Saturday, Sunday and District-of-Columbia legal holidays.

1. At least USD 2000 undeposited at a period end: deposit within 3 business days after that end.
2. At month-end, at least USD 200 but less than USD 2000 undeposited: normally deposit within 15 days. **After a USD 2000-or-more deposit in a month other than December, carry a month-end balance under USD 2000 to the next month.** After such a December deposit, remit a December-end balance under USD 2000 with Form 1042 by 15 March following year.
3. If total undeposited tax at year end is under USD 200, pay with Form 1042 or deposit the entire balance by 15 March following year.

Use electronic deposits through EFTPS or IRS Direct Pay, not a mailed tax deposit. The ordinary EFTPS cutoff is 8 p.m. Eastern the preceding day; the instructions also permit eligible business same-day EFTPS payments of USD 1 million or less submitted before 3 p.m. Eastern on a business day. Other payments follow the applicable earlier cutoff; a same-day wire requires the institution's arrangements/deadlines. Do not assume the bank or third-party cutoff equals the IRS cutoff.

### 6. Reconcile, file, furnish and retain

For 2026 payments, the general Forms 1042/1042-S filing and 1042-S recipient date is 15 March 2027; apply the actual Saturday/Sunday/legal-holiday rule. Report actual reportable US-source amounts even where an exemption or treaty means no withholding; apply the particular reporting exceptions. Qualified scholarship, certain short-term obligations and some historically targeted obligations have separate reporting boundaries. The Guide does not certify reportability from a withholding-exemption label alone.

Separate 1042-S forms by recipient, income type **and different tax rate**; a US financial institution or US branch of an FFI maintaining financial accounts within the US must also separate the same income type by each account. Do not pool ordinary direct recipients under intermediary rules. Reconcile the payments, liability, withheld tax and deposits on the applicable annual 1042 return. A valid W-8ECI does not automatically remove 1042-S reporting.

Electronic 1042-S filing is required for a filer required to file 10 or more information returns, a partnership with more than 100 partners, or a financial institution regardless of return count. Form 1042 has its own electronic-filing rule for financial institutions, 10-or-more information-return filers and partnerships with more than 100 partners. Required 2026 Forms 1042-S filed in 2027 use IRIS. Do not also paper-file the same e-filed forms. If paper is permitted, 1042-S goes with 1042-T.

A timely 7004 extends 1042 filing, not payment or furnishing recipient statements. 1042-S filing and recipient-statement extensions are separate; an extension of one is not an extension of the others.

Retain withholding certificates while their contents may be material to tax administration. Separately, retain filed 1042-S data, or the ability to reconstruct it, for at least 3 years after the reporting due date. This is not permission to discard still-material certificates after 3 years.

For an error on an already-filed 1042-S, correct it as soon as possible using the same unique form ID and required amendment sequence; furnish matching recipient corrections. Before IRS filing, correct the original rather than mark it amended. Correct 1042 as well if its reported information changes. Required electronic filers also e-file amendments; permitted paper amendments use 1042-T. No multi-year liability computation, penalty relief or refund entitlement is promised by this routine correction method.

## Worked cases

**Case 1, a foreign consultant's fee.** A US company pays a consultant resident abroad a **USD 40000** project fee. She supplies a valid W-8BEN, claims no treaty benefit, and worked **30 of 120 project days in the US**. The ordinary time calculation gives **USD 10000 US-source** and **USD 3000 at 30%**. That is a conditional calculation for the documented ordinary nonresident independent-personal-service branch, with no independently effective withholding agreement/final-payment/treaty override. This Guide does not establish worker classification or such an override. The entirely-abroad comparison gives zero chapter 3 withholding only within the ordinary documented foreign-source-service facts, not an undocumented-payee default.

The complete original block is unchanged. Its amounts are usable only within those stated legal conditions; its zero comparison does not certify a service exemption or new client facts.

```oa-check
name: Foreign consultant, fee split by days worked in the US (2026)
inputs:
  fee: 40000
  us_days: 30
  total_days: 120
steps:
  - us_source: fee * us_days / total_days
  - withholding_if_split: us_source * 0.30
  - withholding_if_all_abroad: 0
expected:
  us_source: 10000.00
  withholding_if_split: 3000.00
  withholding_if_all_abroad: 0
```

**Case 2, dividends and stipulated qualifying portfolio interest.** On **5 March 2026**, a US company pays a foreign shareholder with a valid W-8BEN and no treaty-rate claim **USD 20000 dividends** and **USD 8000 interest on registered bonds that qualifies as portfolio interest**. Keep that qualifying-interest input: the conditional chapter 3 arithmetic is **USD 6000 on dividends** and **zero on that qualifying interest**. The USD 6000 is undeposited at the end of the period ending **7 March**, so the stated threshold requires a deposit within 3 business days. No bond-qualification determination is made from the word “registered.”

**The original two 1042-S reporting outcome is conditional, not an established filing instruction:** the interest form is required only if the actual reporting rules, including short-term/registered-obligation exceptions, make it reportable. Bond maturity/issue-date facts are not supplied. The entire original numeric block below is unchanged; it computes withholding/threshold arithmetic and does not establish the reporting count, qualification, form codes or a client's completed filing.

```oa-check
name: Dividends and portfolio interest to a foreign individual (2026)
inputs:
  dividends: 20000
  portfolio_interest: 8000
steps:
  - tax_on_dividends: dividends * 0.30
  - tax_on_interest: portfolio_interest * 0
  - total_withheld: tax_on_dividends + tax_on_interest
  - over_quarter_monthly_rule: total_withheld - 2000
expected:
  tax_on_dividends: 6000.00
  tax_on_interest: 0
  total_withheld: 6000.00
  over_quarter_monthly_rule: 4000.00
```

## When to refuse or refer

These are specific no-output boundaries, not claims that ordinary gaps become rare referrals.

| Original code / issue | Boundary |
| --- | --- |
| R-NRW-CH4 | No FATCA status/IGA/NFFE execution rate or exemption supplied; no chapter 3 result until applicable system treatment is established |
| R-NRW-INTERMED | No QI/nonQI/flow-through pooling or allocation outcome supplied |
| R-NRW-GROSSUP | No net-to-gross or contract-tax-bearing outcome supplied |
| R-NRW-1446 | No partnership ECTI/interest-transfer computation supplied |
| R-NRW-PAST | No multi-year liability/relief result; the ordinary current-form correction method above does not settle historical laws or relief |
| Undocumented payee | No presumed foreign 30% or backup/zero amount supplied; incorporated legal analysis is still required |
| Foreign-parent loan | A parent label alone is not a complete ownership/attribution or portfolio-eligibility determination |
| Treaty country/rate unsupported | No treaty reduction applied; a statutory amount is calculated only after the actual source/population is established |
| Foreign service location incomplete | No wholly-abroad result or day allocation invented |
| Foreign dividend through broker | Tax is collected once, but actual withholding responsibility must be established; no automatic issuer/broker allocation supplied |

## Filing and payment

Use the full deposit/carryover rules and separate filing/furnishing duties above. Use the actual tax-year return and applicable electronic system. The 2025 Form 1042 instructions supply the general deposit rules referenced by 2026 Pub 515. They do not establish the particular box schema or filing endpoint of another tax-year return.

## Completion checklist

- Actual payee/status/beneficial owner and reliable current documentation established; no classification supplied by a label.
- Actual source/taxable gross and relevant exemption/rate conditions established; unknown-law branches produce no outcome under this Guide.
- Scholarship/ECI/personal-service restrictions applied; no automatic zero from W-8ECI/8233.
- Liability/deposits reconciled with all carry/December/year-end and electronic cutoff conditions.
- 1042-S reportability and recipient/type/rate/account separations checked before deciding form count.
- Actual e-file/paper, filing/furnishing/extension, certificate/data-retention and correction rules followed.

## Sources

The 13 November 2026 records are prior research records, not proof that every operative paragraph was then read. These entries identify the selected new readings and actual editions used for this revision. No whole-instrument modern-amendment-absence conclusion is claimed.

| Source / actual scope | URL | Read on / actual edition |
| --- | --- | --- |
| Pub 515: selected clauses on chapter 3 payer/document/source/ECI/portfolio/scholarship/other-system/deposit/reporting conditions | https://www.irs.gov/pub/irs-pdf/p515.pdf | 2026-12-03; for use in 2026, dated 10 March 2026 |
| W-8BEN: selected clauses on purpose/use/validity/change/TIN/treaty/signature/retention conditions | https://www.irs.gov/pub/irs-pdf/iw8ben.pdf | 2026-12-03; October 2021 revision |
| 1042: selected clauses on general filing/deposit/carry/year-end/electronic/reconciliation conditions, as 2026 Pub 515 references | https://www.irs.gov/pub/irs-pdf/i1042.pdf | 2026-12-03; actual 2025 edition |
| 1042-S: selected clauses on 2026 reportable/nonreportable populations, filing/furnishing/e-file/rate/account/correction conditions | https://www.irs.gov/pub/irs-pdf/i1042s.pdf | 2026-12-03; actual 2026 instructions, dated 10 November 2025 |
| 1441(a)–(g): full operative clauses, including individual/foreign-partnership population, rates and exceptions | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap3-subchapA-sec1441.htm | 2026-12-03 ; 2024 Code edition |
| 1442(a)–(c): full operative clauses on foreign-corporation population, incorporated exceptions and special populations | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap3-subchapA-sec1442.htm | 2026-12-03 ; 2024 Code edition |
| 1471(a)–(f): operative clauses used only for bounded chapter 4 system context, not a complete FATCA execution method | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap4-sec1471.htm | 2026-12-03 ; 2024 Code edition |

Not yet confirmed: complete undocumented-payee presumption implementation, service-8233 effective procedure, net-to-gross calculation, particular deposit-interest reporting-country list and complete securities qualification are not supplied. Their operative outcomes are withdrawn; this does not assert their legal absence or convert their unread conditions into client facts.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-nonresident-withholding-1042-w-8` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-nonresident-withholding-1042-w-8. If neither is available, confirm every figure against the official source pages cited above before relying on it.
