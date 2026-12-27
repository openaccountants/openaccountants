---
name: us-irs-notices-cp2000-and-letters
description: "Decide how to answer a US IRS CP2000 underreporting proposal (agree, partly agree or disagree) and what to do with an identity and return verification notice (CP5071, Letter 5071C, CP5071F). Reads the notice, matches each proposed item to the client's records, splits the items into agreed and disputed, and records the response due date printed on the notice, using the IRS ordinary 30-day guidance (60 days for a client living outside the United States) as a cross-check. Trigger on \"CP2000\", \"IRS says I underreported\", \"IRS matched a 1099\", \"Letter 5071C\", \"CP5071\", \"verify my identity IRS\", \"irs.gov/verifyreturn\". Bills, reminders, levy notices, math-error notices and penalties are handled in us-irs-collections-and-controversy. Federal only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-irs-notices-cp2000-and-letters"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# IRS CP2000 and identity verification letters: what to answer (US federal)

> **Source-cited draft.** Built from IRS Topic 652, the IRS pages "Understanding your CP2000 series notice", "Understanding your CP5071 series notice" and "Verify your return", read on 2026-11-13. No accountant has reviewed it. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** A CP2000 is a proposal, not a bill. Use the **response due date printed on the notice**. The IRS ordinary guidance is **30 days from the notice date** (60 days if the client lives outside the United States). Answer item by item: agree with the items the records support, disagree with the rest, with a signed statement and documents. A CP5071, Letter 5071C or CP5071F means the IRS is holding a return filed under the client's SSN or ITIN until the client verifies identity and the return; do it at irs.gov/verifyreturn or as the notice says. If the client did not file that return, say so in the verification: it may be identity theft.

This Guide is a companion to `us-irs-collections-and-controversy`, which owns the other notices (CP11 and other math-error notices, CP14, CP501, CP503, CP504, LT11), audits, collection, the penalty rates (failure to file, failure to pay, the minimum late-filing penalty, accuracy-related) and penalty relief (First Time Abate, reasonable cause, Form 843). Those figures are not restated here.

## Scope and who this is for

In scope: an individual (Form 1040 series) who has received a CP2000 (Automated Underreporter proposal) or a CP5071 series identity and return verification notice, and the practitioner answering it. Use the tax year shown on the actual notice and the return for that year; this procedural Guide’s 2026 label does not supply tax rates for an earlier year or determine the disputed tax amount.

| Topic | Guide |
| --- | --- |
| CP11, CP12 (math error), CP14 (first bill), CP501 and CP503 (reminders), CP504 (intent to levy), LT11 and CDP rights | `us-irs-collections-and-controversy` |
| Penalty rates, interest rate, First Time Abate, reasonable cause, Form 843 | `us-irs-collections-and-controversy` |
| The statutory notice of deficiency and its separate 90-day or qualifying 150-day Tax Court period | `us-irs-collections-and-controversy` |
| Recomputing the 1040 after an agreed change | `us-federal-income-tax-return-1040` |
| Underpayment of estimated tax | `us-quarterly-estimated-tax` |
| 1099-K and payment-processor mismatches | `us-1099-k-and-payment-processors` |

## Ask the client first

1. **The notice itself**, all pages: its number (top right, for example CP2000, CP5071, 5071C, CP5071F), its **date**, the tax year, the **printed response due date**, and any response form. Compare that date with the ordinary 30/60-day guidance, which runs from the notice date rather than receipt. Record any IRS-confirmed extension; do not infer one from a request.
2. **Where the client lives now.** The ordinary CP2000 guidance is 60 days outside the United States rather than 30; confirm the actual notice’s due date.
3. **The return as filed** for that year (or the processed amended return), with its schedules and the client's ledger.
4. **For each item the CP2000 lists:** the payer's form (W-2, 1098, 1099) and whether that amount is already somewhere on the return (for example a 1099-NEC already counted in Schedule C gross receipts, or a 1099-B whose basis was not reported to the IRS).
5. **Filing status.** For a joint agreement response, both spouses must sign. If disputing changes, follow the notice’s signature instructions and provide the signed explanation without signing an agreement to the disputed changes.
6. **For a CP5071 series notice:** did the client file a return for that year? Does the client have the prior-year return and the supporting forms (W-2, 1099, Schedule C, F)? Is the client under 18?
7. **Other items to report** for that year that the notice does not show (income, credits or expenses). If the CP2000 is correct and those items need reporting, the IRS directs Form 1040-X marked "CP2000" with the notice response; first establish each item’s actual treatment.
8. **A power of attorney** (Form 2848) if the practitioner will deal with the IRS on the client's behalf beyond this notice.

## The method, step by step

### Rates, bands and thresholds

| Item | Rule | Tax year | Source |
| --- | --- | --- | --- |
| Ordinary CP2000 response guidance; the actual notice due date controls | 30 days from the date of the notice | Any notice received in 2026 | [Topic 652](https://www.irs.gov/taxtopics/tc652) |
| Ordinary CP2000 guidance, client outside the United States; the actual notice due date controls | 60 days from the date of the notice | Any notice received in 2026 | [Topic 652](https://www.irs.gov/taxtopics/tc652) |
| Interest shown on a CP2000 | From the return due date (regardless of extensions) to 30 days from the notice date; it keeps running until paid | Any | [Topic 652](https://www.irs.gov/taxtopics/tc652) |
| Joint agreement response signatures; disagreement uses a signed explanation | Both spouses sign an agreement response. Do not sign the agreement portion for disputed changes | Any | [Topic 652](https://www.irs.gov/taxtopics/tc652) |
| CP5071 series status-check and processing guidance, not a guaranteed refund date | Wait 2 to 3 weeks after using the verification service to check refund status; processing may take up to 9 weeks after verification | Any | [Verify your return](https://www.irs.gov/identity-theft-fraud-scams/verify-your-return) |

### Step 1: identify the notice

- **CP2000** (and the CP2000 series): the Automated Underreporter compared the client's return with information returns (W-2, 1098, 1099) and found a difference. It proposes changes to income, payments, credits or deductions. It can lead to more tax or to a refund. It is not a bill and not an assessment. [Topic 652](https://www.irs.gov/taxtopics/tc652)
- **CP5071, 5071C, CP5071F**: a Form 1040 series return was filed under the client's SSN or ITIN and the IRS needs the client to verify identity and the return before it continues processing. [Understanding your CP5071 series notice](https://www.irs.gov/individuals/understanding-your-cp5071-series-notice)
- Anything else (CP11, CP14, CP501, CP503, CP504, LT11): go to `us-irs-collections-and-controversy`.

### Step 2 (CP2000): match every proposed item

Put each item on the notice in a row: payer, form, amount reported by the payer, where (if anywhere) it is on the return, and the evidence. Each row ends in one of three answers:

| Finding | Answer for that item |
| --- | --- |
| The amount is missing from the return and the form is right | Agree to that item only after reconciling its tax treatment and the proposed change |
| The amount is already on the return under another line or name (for example 1099-NEC in Schedule C gross receipts) | Disagree, show where it is |
| The form is wrong (wrong recipient, duplicate, wrong amount) | Dispute the error with records and ask the payer to correct genuinely incorrect information; do not wait past the response deadline for a correction |
| Sales proceeds are right but 1099-B basis was not reported or is wrong | Reconcile proceeds, the actual basis and the gain already reported; dispute only the resulting incorrect adjustment and supply records. An omitted basis is not by itself proof that the payer’s form is wrong or that no gain is taxable |

### Step 3 (CP2000): the decision, agree in full, partly or not at all

- **Agree in full** when every row is "Agree" and the client has nothing else to report for that year. Complete, sign and date the response form if included and send the required response by the printed due date. If there is no response form, follow the notice’s instructions. No amended return is needed merely for the agreed CP2000 changes. [Understanding your CP2000 series notice](https://www.irs.gov/individuals/understanding-your-cp2000-series-notice)
- **Partly agree or disagree** when any row is "Disagree". Mark the appropriate box if a response form is included; do not sign an agreement to the disputed changes. Send a signed statement explaining why, with the documents for each disputed row. If there is no response form, follow the notice’s instructions. [Topic 652](https://www.irs.gov/taxtopics/tc652)
- **The CP2000 is correct, but there are other items to report** (income, a deduction or credit): send Form 1040-X with "CP2000" written on top, with the response form. [Understanding your CP2000 series notice](https://www.irs.gov/individuals/understanding-your-cp2000-series-notice)
- **Disputed proposal with additional deductions or expenses:** Publication 5181 directs you to provide that information and the required forms or schedules for a revised notice. Do not automatically apply the correct-notice Form 1040-X instruction to every disputed proposal. Establish the substantive treatment from the records and seek notice-specific instructions if unclear; an unknown tax result is not usable. Check this point with one of our partner accountants.
- **Paying.** IRS Topic 652 says paying the proposed amount within 30 days stops additional interest and possibly additional penalties. This payment guidance is separate from the 60-day response guidance for a person abroad; it is not a requirement to agree to an incorrect proposal. A client who agrees but cannot pay may ask for a payment plan; the response form must still be signed and returned by the due date. Payment plans: `us-irs-collections-and-controversy`. [Topic 652](https://www.irs.gov/taxtopics/tc652)
- **Never agree to an item to make the notice go away.** Agreeing to income already reported taxes it twice.

### Step 4 (CP2000): send and track

Reply by the IRS Document Upload Tool, by fax to the number for the service centre shown on the notice, or by mail to the address on the notice. Keep proof of the date sent. If there is no reply, Topic 652 says the IRS will send a statutory notice of deficiency; the CP2000 series page also warns of another notice and a bill if the discrepancy remains unresolved. A deficiency notice creates separate court rights and timing: route it immediately to `us-irs-collections-and-controversy`, rather than treating further CP2000 correspondence as protecting the court deadline. For CP2000 identity theft, the CP2000 series page specifically directs a reply with Form 14039; do not extend the CP5071 verified-return exception to a CP2000 case. Also check the prior years: if the same item was left off before, amend those years. [Understanding your CP2000 series notice](https://www.irs.gov/individuals/understanding-your-cp2000-series-notice)

### Step 5 (CP5071 series): verify identity and the return

1. Use the online service at irs.gov/verifyreturn if the notice offers it; it works only for a CP5071 series notice or Letter 5447C. The client signs in or creates an IRS account and answers questions about the return. Creating an account alone does not complete return verification; the IRS says a newly created account may require signing in again to finish. [Verify your return](https://www.irs.gov/identity-theft-fraud-scams/verify-your-return)
2. Have to hand: the notice, the return for the year on the notice, the prior-year return if filed, and the supporting forms. [Understanding your CP5071 series notice](https://www.irs.gov/individuals/understanding-your-cp5071-series-notice)
3. If the client did not file the return, use the service, when available for the notice, to tell the IRS. Someone may have tried to file with the client’s details; the notice alone does not establish confirmed identity theft.
4. If the client cannot verify online, or is under 18, follow the notice instructions or call the number on it. That number is for verification only; it may not answer refund or other account questions.
5. If the client verifies the return, Form 14039 (Identity Theft Affidavit) is not needed unless the IRS asks for it. For a return the client did not file, report that fact and follow the verification instructions; do not infer the result from the notice alone. Suggest an Identity Protection PIN to help protect future filings.

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| CP2000 item already reported elsewhere on the return | Disagree for that item; show the line and the ledger |
| CP2000 includes a 1099-B with no basis reported | Reconcile proceeds and actual basis; dispute an incorrect gain adjustment with records, without assuming zero taxable gain or requiring correction of a correctly prepared payer form |
| CP2000 proposes a refund | Review it and take the action requested by the notice; agree if right and respond when required |
| More time needed to answer a CP2000 | The IRS permits an extension request through a reply option. Request before the printed due date and confirm the result; the request itself does not establish a granted extension |
| CP2000 answered, then a statutory notice of deficiency arrives | A separate period generally runs from mailing: 90 days, or 150 days if the notice is addressed to a person outside the United States, subject to the statutory last-day and printed-date protections. Route urgently to `us-irs-collections-and-controversy`; a CP2000 reply is not a Tax Court petition |
| CP5071 series notice and the client filed no return | Verify and report it as not filed; possible identity theft |
| CP5071 series notice and the client did file | Verify so processing can continue; up to 9 weeks is return-processing guidance, not a promised refund date |
| Suspicious payment demand, including gift cards, crypto or a forced immediate wire | Do not pay or disclose information through the suspicious contact. Verify independently through IRS.gov or an official IRS contact. Gift cards are never accepted for tax bills; a wire transfer by itself does not prove fraud because the IRS accepts legitimate same-day wires |

### Defaults when a fact is missing

| Missing fact | Default |
| --- | --- |
| Notice date unclear | No usable deadline until the complete notice and printed due date are obtained or confirmed with the IRS. Escalate promptly. Check this point with one of our partner accountants. |
| Where the client lives | Do not assume residence or invent a deadline; use the notice’s printed due date and establish the residence facts for the ordinary 30/60-day cross-check. Check this point with one of our partner accountants. |
| Whether an item is already on the return | Do not agree to it until the return and ledger have been read |

### Red flags to raise with the client

| Flag | Why |
| --- | --- |
| The same item missing in earlier years | The IRS may check those years; amend them |
| A CP2000 the client ignored and a later bill | Interest has kept running; the deficiency route may already have started |
| A CP5071 series notice when the client has not filed yet | Possible unauthorized filing; tell the IRS the client did not file through the notice’s verification route, without treating identity theft as already confirmed |

## Worked cases

**Case 1, the decision: agree in full or partly agree.** The client's 2025 CP2000 proposes adding USD 9,200 of income: a 1099-NEC of USD 8,000 and a 1099-INT of USD 1,200. The ledger shows the USD 8,000 is in Schedule C gross receipts. The USD 1,200 of interest is not on the return. For this illustration, assume it is taxable for the notice’s year and correctly proposed, and that the USD 8,000 was properly reported as the records show.

Agreeing in full would accept USD 9,200 of extra income, USD 8,000 of it already taxed. Partly agreeing accepts USD 1,200 and disputes USD 8,000, about 13.04% of the proposed income change agreed. Decision: use the response form’s appropriate box for disagreement with part of the proposal, explain the agreed and disputed amounts, and attach a signed statement, the Schedule C, the ledger report and bank entries for the USD 8,000. Agreeing in full would only be right if the 1099-NEC amount were missing from Schedule C too.

```oa-check
name: CP2000 decision, agree in full or partly agree
inputs:
  proposed_nec: 8000
  proposed_int: 1200
  nec_already_reported: 8000
  int_already_reported: 0
steps:
  - proposed_total: proposed_nec + proposed_int
  - disputed: min(nec_already_reported, proposed_nec) + min(int_already_reported, proposed_int)
  - agreed: proposed_total - disputed
  - agreed_share: round(agreed / proposed_total, 4)
  - double_counted_if_full_agree: disputed
expected:
  proposed_total: 9200
  disputed: 8000
  agreed: 1200
  agreed_share: 0.1304
  double_counted_if_full_agree: 8000
```

**Case 2, the response date, client in the United States and abroad.** A CP2000 is dated 14 September 2026, day 257 of 2026. Assume its printed due dates match the ordinary 30/60-day guidance and no extension applies; this is a calendar illustration, not a substitute for reading the actual notice. A client in the United States has 30 days: day 287, 14 October 2026 (September ends on day 273). A client living outside the United States has 60 days: day 317, 13 November 2026 (October ends on day 304).

```oa-check
name: CP2000 response date by residence (notice dated 14 Sep 2026)
inputs:
  notice_day: 257
  days_us: 30
  days_abroad: 60
  end_september: 273
  end_october: 304
steps:
  - due_day_us: notice_day + days_us
  - due_day_abroad: notice_day + days_abroad
  - due_date_us_october_day: due_day_us - end_september
  - due_date_abroad_november_day: due_day_abroad - end_october
expected:
  due_day_us: 287
  due_day_abroad: 317
  due_date_us_october_day: 14
  due_date_abroad_november_day: 13
```

## When to refuse or refer

The following specialist or unverified outcomes are not usable from this Guide alone. Check this point with one of our partner accountants.

| Code | Situation | Action |
| --- | --- | --- |
| R-NOT-DEFICIENCY | A statutory notice of deficiency has been issued | Refer to `us-irs-collections-and-controversy`; Tax Court timing applies |
| R-NOT-FRAUD | The CP2000 suggests omitted income the client hid on purpose | Obtain urgent tax-attorney advice before substantive statements while protecting the response deadline |
| R-NOT-BUSINESS | The notice is for a business return (Form 1120, 1065, 941) | Out of scope; refer |
| R-NOT-IDTHEFT | Identity theft confirmed and returns filed for several years | Refer for specialist review of the Identity Theft Victim Assistance route; Taxpayer Advocate Service help may be available, but eligibility is not established by this notice |
| R-NOT-SCAM | A suspicious demand for payment by gift card, crypto or forced immediate wire, or a purported notice received only by text or email | Refuse payment or disclosure through the suspicious contact; verify independently. Certain genuine notices appear in an IRS online account, but absence there does not prove a notice is false |

## Filing and payment

| Step | Where | When |
| --- | --- | --- |
| Required CP2000 response, signed as instructed (both spouses for a joint agreement; signed explanation for disagreement) | IRS Document Upload Tool, fax to the service centre on the notice, or mail to the address on the notice | By the printed response due date; ordinary IRS guidance is 30 days from the notice date, or 60 days abroad |
| Form 1040-X marked "CP2000" (when the notice is correct and other items need reporting) | With the response form | Same date |
| Payment of an agreed amount | An official IRS payment method, or the payment address listed for the issuing service centre in IRS CP2000 guidance; do not assume the response mailing address is the payment address | Within 30 days to stop further interest |
| CP5071 series verification | irs.gov/verifyreturn, or as the notice instructs | As soon as the notice arrives; the return is held until then |

## Completion checklist

- [ ] Notice number, date and tax year recorded; printed due date checked against ordinary 30/60-day guidance; any extension confirmed.
- [ ] Every CP2000 item matched to the return and the client's records.
- [ ] Required response prepared; joint agreement signed by both spouses, or disagreement explained in a signed statement without signing agreement to the disputed changes.
- [ ] Signed statement and documents for each disputed item.
- [ ] Where the CP2000 is correct and other items need reporting, Form 1040-X marked "CP2000" submitted with the response.
- [ ] Prior years checked for the same omission.
- [ ] For a CP5071 series notice: verified online or by phone; told the IRS if the return was not the client's; IP PIN suggested.
- [ ] Proof of sending kept.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| IRS Topic 652, Notice of underreported income, CP2000. Read for the Automated Underreporter, "isn't a bill", 30 days or 60 days outside the United States, interest to 30 days from the notice date, both spouses' signatures, signed statement on disagreement. | https://www.irs.gov/taxtopics/tc652 | 2026-11-13 |
| IRS, Understanding your CP2000 series notice. Read for reply methods (upload, fax, mail), no amended return when agreeing with nothing else to report, Form 1040-X marked "CP2000", checking prior years. | https://www.irs.gov/individuals/understanding-your-cp2000-series-notice | 2026-11-13 |
| IRS, Understanding your CP5071 series notice. Read for the series (CP5071, 5071C, CP5071F), why it is sent, documents to have, the verification-only phone line, Form 14039 not needed after verifying. | https://www.irs.gov/individuals/understanding-your-cp5071-series-notice | 2026-11-13 |
| IRS, Verify your return. Read for use only with a CP5071 series notice or Letter 5447C, under-18 rule, 2 to 3 weeks and up to 9 weeks refund timing. | https://www.irs.gov/identity-theft-fraud-scams/verify-your-return | 2026-11-13 |
| Additional source check: CP2000 response/extension/representation/identity-theft instructions; CP5071 verification and processing conditions | https://www.irs.gov/taxtopics/tc652 ; https://www.irs.gov/individuals/understanding-your-cp2000-series-notice ; https://www.irs.gov/individuals/understanding-your-cp5071-series-notice ; https://www.irs.gov/identity-theft-fraud-scams/verify-your-return | 2026-11-30 |
| Publication 5181, relevant response/payer-correction and disagreement passages; current web instructions control the correct-notice Form 1040-X route | https://www.irs.gov/pub/irs-pdf/p5181.pdf | 2026-11-30 |
| Reused primary statute for the separate deficiency-notice period, with all last-day/printed-date conditions | https://uscode.house.gov/us/usc/t26/s6213/ | 2026-11-27 |
| IRS notice authentication, gift-card/immediate-payment scam warning, and legitimate wire-payment distinction | https://www.irs.gov/individuals/understanding-your-irs-notice-or-letter ; https://www.irs.gov/newsroom/dont-let-grinchy-scammers-ruin-holiday-gift-card-giving ; https://www.irs.gov/payments/pay-taxes-by-same-day-wire | 2026-11-30 |

Not yet confirmed: the taxpayer’s actual notice date, printed due date, extension approval, authenticity, disputed tax treatment or verification result without the notice and supporting records. Those outcomes are not usable from this Guide alone. The IRS pages read do not establish a universal numeric CP5071 response deadline; follow that notice’s instructions. Separate Letters 4883C and 5747C remain outside scope. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-irs-notices-cp2000-and-letters` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-irs-notices-cp2000-and-letters. If neither is available, confirm every figure against the official source pages cited above before relying on it.
