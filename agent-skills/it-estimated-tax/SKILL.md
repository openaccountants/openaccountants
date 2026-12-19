---
name: it-estimated-tax
description: "Use this skill whenever asked about Italian estimated income tax advance payments (acconti IRPEF) for self-employed individuals, freelancers, or professionisti. Trigger on phrases like \"acconti IRPEF\", \"acconto imposta\", \"estimated tax Italy\", \"Italian advance tax\", \"primo acconto\", \"secondo acconto\", \"historical method\", \"forecast method\", \"metodo storico\", \"metodo previsionale\", \"F24 payment\", or any question about advance income tax obligations under the TUIR. Covers the two-instalment schedule (40% by Jun 30, 60% by Nov 30), the historical computation method, whole-euro return thresholds, penalties for shortfall, and limited F24 classification. Forecast amounts and supplementary payment procedures are not supplied. ALWAYS read this skill before touching any estimated tax work for Italy."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/it-estimated-tax"
  jurisdiction: "IT"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Italian income tax payments on account (acconti), 2026

Tax year **2026**. This skill calculates advances paid during 2026, credited against 2026 tax declared in 2027. **Redditi PF 2026** reports 2025 income and specifies **2026 advances**. Return-year and income-year references must not be interchanged. Outputs are working papers for a commercialista.

## Who this applies to

Italian resident individuals paying their own IRPEF or forfettario substitute-tax advances, including self-employed professionals. Cedolare secca, IRAP for entities and INPS gestione separata are separately identified below. A bank debit labelled F24 alone does not identify a tax or a deduction. The historical return-field rules come from [Redditi PF 2026 RN62](https://www.agenziaentrate.gov.it/portale/documents/d/guest/pf1_istruzioni_2026_agg-28-05-2026); the payment-law sources below establish the stated timing and population conditions.

Obtain the previous return's RN34 **Differenza**, or an already-established RN61 column 4 for an applicable special case; for forfettario obtain the previous substitute tax instead. Also obtain regime/ISA status, withholdings, expected current-year income if forecasting, rents and pension fund, and F24 history. Without the historical base, do not invent an advance. This Guide does not calculate an RN61 recomputation or a lower forecast payment, even if projections are supplied.

This computation excludes non-resident payment procedures, foreign-tax-credit timing and detailed regional/municipal addizionali (R-IT-ET-1 to 3). No regime-transition base, first-year-after-transition result or regional/municipal addizionale amount/form instruction is supplied here; those separate assessments must be established before payment.

## Rates, bands and thresholds

| Rule | Value | Note (verbatim) | Period | Official source |
| --- | --- | --- | --- | --- |
| No historical IRPEF advance when the whole-euro RN34 or established RN61 column 4 is below | EUR 52 | "è inferiore ad euro 52,00 l'acconto non è dovuto" | 2026 | [Completed PF1 RN62 scope](https://www.agenziaentrate.gov.it/portale/documents/d/guest/pf1_istruzioni_2026_agg-28-05-2026) |
| Historical advance when the field is at least 52: use the field itself | 100% | "l'acconto è dovuto in misura pari all'importo indicato nel campo" | 2026 | [Completed PF1 RN62 scope](https://www.agenziaentrate.gov.it/portale/documents/d/guest/pf1_istruzioni_2026_agg-28-05-2026) |
| Single payment if the calculated first instalment does not exceed | EUR 103 | "salvo che il versamento da effettuare alla scadenza della prima rata non superi euro 103" | 2026 | [DPR435 article 17(3)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01) |
| Ordinary first share, with the preceding-year balance; remainder in November | 40%; remainder 60% computed as 100% - 40% | "Il quaranta per cento dell'acconto dovuto è versato alla scadenza della prima rata e il residuo importo alla scadenza della seconda." | 2026 | [DPR435 article 17(3)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01) |
| Qualifying statutory population below: equal halves, subject to the same 103 first-payment test | 50% / 50%; single when total≤EUR206 | "in due rate ciascuna nella misura del 50 per cento";206×50%=103 | 2026 | [DL124 article 58](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2019-10-26;124~art58!vig=2026-12-01), [DPR435 article 17(3)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01) |

**Apply the actual taxpayer population before choosing the shares or dates.** DL124/2019 article 58 applies 50/50 to the population in DL34/2019 article 12-quinquies(3)–(4): an economic activity with an approved ISA and receipts/fees not above its approved ceiling, including the specified participants in qualifying entities. The statutory gate concerns the activity and ceiling; the forfettario label alone does not establish it. Law 190/2014 article 1(64) incorporates IRPEF payment provisions for substitute tax. The 206 control is derived from the first-instalment 103 limit at 50%:206 ×50%=103, so 206 is still a single payment. For IRPEF use the actual whole-euro RN34/RN61 fields and the first-instalment 103 test; do not manufacture an unrounded return field from a decimal overview threshold. [DL124 article 58](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2019-10-26;124~art58!vig=2026-12-01), [DL34 article 12-quinquies](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2019-04-30;34~art12quinquies!vig=2026-12-01), [DPR435 article 17](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01).

**Ordinary deferral and late interest**

| Item | Rate and conditions | Period | Official source |
| --- | --- | --- | --- |
| Ordinary balance/first-payment deferral | 0.40% for payment within 30 days after the ordinary deadline; separate specific 2026 extension below | 2026 | [DPR435 article 17(2)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01) |
| Legal interest for voluntary correction | 1.60% a year from 1 January 2026, calculated daily; not an instalment-interest rate | 2026 only | [DM10 December 2025 article 1](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticoloDefault/originario?atto.dataPubblicazioneGazzetta=2025-12-13&atto.codiceRedazionale=25A06705&atto.tipoProvvedimento=DECRETO) |

No monthly interest rate/schedule or credit-offset permission is supplied by this Guide.

## The base

### Historical and forecast methods

- **Historical method formula.**acconto = RN34 (or RN61 column 4), split as in the tables. Use equal halves only after the statutory activity/ceiling/participation gate above is established.
- **Casi particolari (rigo RN61).** Use a supplied RN61 column 4 only after its applicability and recomputation have been established from the actual return assessment. This Guide does not identify or calculate the special-case replacement base.
- **First year of activity.** A missing prior return does not prove a zero base. Apply the quoted whole-euro minimum only to an established prior reference amount; no following-year balance date is supplied here.

### Forecast method

- **Forecast method formula.** No lower forecast-payment amount or safe harbour is supplied here. RN62 supplies this separate reporting instruction: its figures remain historical even when a lower amount was paid. Do not treat that reporting instruction as authority to reduce a payment.
- **Forecast method risk.** If the forecast leaves an advance shortfall, the unpaid advance is subject to the late-payment rules. The penalty is "venticinque per cento" (twenty-five per cent) of each amount not paid, halved if paid within ninety days, and reduced further up to fifteen days late (D.Lgs. 471/1997 art. 13(1), Penalties and interest). No forecast eligibility or amount follows from that penalty rule.

### Regime forfettario

- **Regime forfettario computation.** Base = last year's substitute tax, NOT IRPEF. Apply the incorporated IRPEF payment rules and establish the actual 50/50 population above before using two equal instalments and its 206 single-payment control. Apply the 2026 extension below where its activity/ceiling conditions are met. If the taxpayer does not establish that population, do not infer 50/50 from the regime name or use this equal-halves worksheet. No outside-gate payment result is supplied here. The substitute tax and application of IRPEF payment provisions are set by [Law 190 article 1(64), completed official annotated quotation](https://www.gazzettaufficiale.it/eli/gu/2024/02/21/43/sg/pdf).

### Other advances kept separate

- **Cedolare secca (rigo LC2).** Separate tax; this Guide supplies no LC2 base, threshold, shares, forecast, instalment or payment-code instruction. Do not copy the IRPEF worksheet into this assessment.
- **IRAP.** Determine liability, population and historical base separately in `it-irap`; no individual exemption or advance amount is concluded here. If liability/base are established, DPR435 article 17 supports the ordinary first-payment/balance timing and 40/60 shares; DL124 article 58 supplies equal halves only for its qualifying population. For corporate IRAP, the ordinary balance/first advance is due by the last day of the sixth month after year end; special statutory late-accounts-approval cases use the month after approval, or the month after the statutory approval deadline if not approved. A non-calendar-year second advance uses the last day of the eleventh month. These timing rules do not establish liability, minimum or amount. [DPR435 article 17](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01).
- **INPS gestione separata, artigiani and commercianti.** Separate contribution assessment: `it-inps-contributions` and `it-inps-artigiani-commercianti`. Preserve the 2025 income/2026 contribution reference question in intake, but no contribution percentage, massimale, advance amount, due date or payment causale is supplied here.

Use the confirmed regime, not the bank description, to select the base. An F24 tax advance is a payment towards the taxpayer's liability; classification is a working-paper convention, not evidence that the amount is a deductible business expense.

## Deadlines and filing

Ordinary **2026** dates are **30 June** for balance/first advance, **30 July** if using the 30-day **0.40%** deferral, and **30 November** for the second/single advance. These dates are working days in 2026. Check any taxpayer-specific extension before payment. The ordinary deferral does not move the second advance ([DPR435 article 17](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01)).

**Specific 2026 ISA extension:** DL63/2026 article 1-sexies(1)–(2), inserted on conversion, moves the covered 30 June 2026 income-tax/IRAP/VAT payments to **20 July 2026 without surcharge**, or to the thirtieth day after 20 July with **0.80%**. The 1–20 August rule makes that latter payment **20 August 2026**. It covers the approved-ISA activity/ceiling population, including the stated excluded-ISA/minimi/forfettario and qualifying participant cases. Establish those conditions from the taxpayer's actual activity/receipts/participation; it is not every taxpayer's deadline. The statute says **no refund of amounts already paid**. Do not apply the ordinary 30 July/0.40% choice to a payment using this extension, or move the November advance. The ordinary non-ISA worked example below remains on its stated dates. [Current enacted DL63 article 1-sexies](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2026-04-30;63~art1sexies!vig=2026-12-01), [DL223 article 37(11-bis)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2006-07-04;223~art37!vig=2026-11-27).

### Deferral and monthly instalments

- **Maggiorazione for deferral.** Balance and primo acconto may be paid within the 30 days after 30 June, that is by 30 July, adding the surcharge in the Rates, bands and thresholds tables first (D.P.R. 435/2001 art. 17(2)). The secondo acconto cannot be deferred this way. After the deadline, ravvedimento operoso applies (Voluntary regularisation). Deadlines falling on a Saturday or holiday move to the next working day.

### Rateizzazione (monthly instalments)

D.Lgs 241/1997 article 20 allows equal monthly instalments of the covered balance/advance taxes and INPS contributions, with statutory interest accruing from the due month; it excludes the December VAT advance and sums under DPR600 title III. It requires completion by 16 December of the declaration year and payments by the 16 th of each month. DL223 article 37(11-bis) allows covered dates from 1–20 August to 20 August without surcharge. These are general statutory controls, not a payment-ready schedule. [Article 20](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art20!vig=2026-12-01), [August rule](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2006-07-04;223~art37!vig=2026-11-27).

This Guide supplies no first/second-advance monthly-plan eligibility decision, operational interest rate/proration or instalment-interest code. Do not construct or transmit a plan from it. It makes no conclusion about the unconfirmed 2027 successor collection provisions.

### F24 codes and payment

### Codici tributo

**Codici tributo table**: retained PF2026 scope

| Code | Description |
| --- | --- |
| 4001 | IRPEF: saldo |
| 4033 | IRPEF: primo acconto |
| 4034 | IRPEF: secondo acconto or single payment |

[Completed PF2026 code-table scope](https://www.agenziaentrate.gov.it/portale/documents/d/guest/pf1_istruzioni_2026_agg-28-05-2026). No supplementary substitute-tax, cedolare, INPS or interest code/section/field instruction is supplied here.

### Filing steps

- **Filing steps.** VAT-number holders must use electronic payment, including through intermediaries, under DL223 article 37(49). Keep the actual F24 receipt and reference year; this Guide does not provide a complete field-by-field submission procedure. [Article 37(49)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2006-07-04;223~art37!vig=2026-12-01).

### Compensazione (offsetting)

- **Compensazione rules.** No credit-offset permission, threshold or waiting-period outcome is supplied here. Establish the particular credit, available balance, filing/visto requirements and restrictions in the separate credit assessment before reducing a payment.

### Bank-line classification aids

The following are **unverified bookkeeping cues, not legal due-date rules or proof of payment**. Confirm the actual tax, reference year, amount and receipt. Every date window is candidate-only: require the actual taxpayer cohort, receipt and independently established due date. A date or generic F24/agency label identifies neither a tax nor an advance. Preserve the legacy matching patterns only as cues:

Pre-classifier for bank lines. Confirm each match with the F24 receipt.

### F24 IRPEF advance debits

**F24 IRPEF advance debits**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| F24, MODELLO F24, PAGAMENTO F24 | Tax unknown; inspect receipt | Generic payment wording identifies no tax |
| AGENZIA ENTRATE, AG ENTRATE | Tax unknown; inspect receipt | Agency name identifies no tax or advance |
| ACCONTO IRPEF, PRIMO ACCONTO, SECONDO ACCONTO | Candidate advance; inspect receipt | Wording alone does not establish tax, year or amount |
| Tax code 4033 | Primo acconto IRPEF only if confirmed on the actual receipt | Code list in F24 codes and payment |
| Tax code 4034 | Secondo or single acconto IRPEF only if confirmed on the actual receipt | Confirm reference year and amount |
| Tax code 1790 | Unverified supplementary-code cue | No payment allocation supplied |
| Tax code 1791 | Unverified supplementary-code cue | No payment allocation supplied |
| Tax code 1840 or 1841 | Unverified supplementary-code cue | No payment allocation supplied |
| INPS section, causale PXX or P10 | Separate contribution assessment required | No causale/population allocation supplied |

### Timing-based identification

**Timing-based identification**

| Debit date range | Candidate to investigate | Required evidence |
| --- | --- | --- |
| 25 June to 5 July | Candidate balance/first advance only | Actual taxpayer cohort, receipt and independently established due date |
| 25 July to 5 August | Candidate first advance/deferral only | Actual taxpayer cohort, receipt and independently established due date; no surcharge inferred |
| 16th of each month, July to December (20 August in August) | Candidate monthly payment only | Actual taxpayer cohort, receipt and independently established due date; this Guide supplies no payment-ready schedule |
| 25 November to 5 December | Candidate second/single advance only | Actual taxpayer cohort, receipt and independently established due date |

### Related but NOT IRPEF acconti

**Related but NOT IRPEF acconti**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| IVA, tax code 6099, LIQUIDAZIONE IVA | Hold for receipt classification | No code-based tax conclusion |
| INPS, CONTRIBUTI PREVIDENZIALI | EXCLUDE | Social security contribution |
| tax code 1001, RITENUTE LAVORO | Hold for receipt classification | No code-based tax conclusion |
| IMU, TASI, TARI | EXCLUDE | Property and municipal taxes |
| SALDO IRPEF, tax code 4001 | Flag for reviewer | Balance for last year, not an acconto |
| Tax code 1668 | Hold for receipt classification | No interest-code instruction supplied |
| RAVVEDIMENTO | Flag for reviewer | Voluntary regularisation payment |
| ADDIZIONALE REGIONALE, ADDIZIONALE COMUNALE | EXCLUDE | Separate from IRPEF acconti |

## Penalties and interest

### Sanzione for insufficient/omitted acconti

**Sanzione table**

| Violation | Base penalty (D.Lgs. 471/1997 art. 13(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-11-27) |
| --- | --- |
| Omitted acconto | venticinque per cento (twenty-five per cent) of the unpaid amount |
| Insufficient acconto | The same, on the shortfall |
| Paid within ninety days | Half of that |
| Paid within fifteen days | One fifteenth of the halved penalty for each day late |

D.Lgs. 471/1997 art. 13 and D.Lgs. 472/1997 art. 13 are shown on Normattiva as in force until 31 December 2026. The testo unico delle sanzioni tributarie (D.Lgs. 173/2024) applies from 1 January 2027 (its art. 102: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2024-11-05;173:1~art102!vig=2026-12-01). For a late 2026 payment regularised in 2027, check which text applies.

### Ravvedimento operoso (voluntary regularisation)

The penalty is reduced if the client pays of their own accord (D.Lgs. 472/1997 art. 13(1): https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;472~art13!vig=2026-11-27). For taxes run by the Agenzia delle Entrate, such as IRPEF, an audit already under way does not bar this; only the notification of an assessment, or of a notice of amounts due after the checks of the return, does (art. 13(1-ter)). No post-notice or later-audit-stage reduction is supplied here. The statute states the reductions as fractions of the minimum penalty:

**Ravvedimento operoso table**

| Timing | Reduced penalty |
| --- | --- |
| Unpaid tax or acconto paid within thirty days | One tenth of the minimum (letter a) |
| Within ninety days | One ninth (letter a-bis) |
| Within the deadline for the return of the year of the violation | One eighth (letter b) |
| After that deadline | One seventh (letter b-bis) |

- **Legal interest rate.** Legal-rate interest runs daily on the late tax. The rate for 2026 is **1.60% a year from 1 January 2026**, set by DM 10 December 2025 art.1. Split interest at each year's applicable rate if the delay crosses year end; do not assume this rate for 2027.

### Ravvedimento formula

- **Ravvedimento formula.** amount_due = unpaid_tax + (unpaid_tax x base penalty x reduction fraction) + interest, where interest = unpaid_tax x (legal_rate / 365) x days_late. Penalty and interest go on their own F24 lines.

## Cross-border points

Foreign-source income and foreign-tax-credit timing, non-resident methods of paying, and a move into/out of Italy need the dedicated residence and cross-border analysis (`it-cross-border`, `it-income-tax`). This skill does not conclude that residents and non-residents have the same payment procedure. Do not classify an overseas tax payment as Italian acconto from its bank text.

## Two worked examples that recompute

### Example 1: ordinary historical advance

Assume RN34 is **EUR 6,000**, there is no RN61 recomputation, no ISA/forfettario status and no taxpayer-specific extension. The advance is 100% of the base: **EUR 6,000**. The 40% first share is **EUR 2,400**, due 30 June 2026; the 60% remainder is **EUR 3,600**, due 30 November 2026. If the first share is instead deferred to 30 July, its 0.40% surcharge is **EUR 9.60**, giving **EUR 2,409.60**. The second share/date does not change.

```oa-check
name: Italy ordinary 2026 advance and optional July deferral
inputs:
  historical_net_tax: 6000
steps:
  total_advance: historical_net_tax * 1
  first_advance: total_advance * 0.40
  second_advance: total_advance - first_advance
  july_surcharge: first_advance * 0.004
  deferred_first: first_advance + july_surcharge
expected:
  total_advance: 6000
  first_advance: 2400
  second_advance: 3600
  july_surcharge: 9.60
  deferred_first: 2409.60
```

### Example 2: reduced late-payment penalty, paid inside 2026

Assume a second advance of **EUR 3,600** due 30 November 2026 is paid **18 days late**, on 18 December 2026. Assume the taxpayer qualifies for voluntary correction before any barring notice. The ordinary 25% penalty is halved within 90 days, then reduced to one tenth for payment within 30 days: **EUR 45**. Legal interest at 1.60% for 18/365 days is **EUR 2.84**, rounded to cents. Total tax, penalty and interest is **EUR 3,647.84**, on the appropriate separate F24 lines. This is voluntary correction of an overdue amount, not the optional timely July deferral.

```oa-check
name: Italy second advance paid 18 days late during 2026
inputs:
  unpaid_advance: 3600
  days_late: 18
steps:
  reduced_penalty: unpaid_advance * 0.25 / 2 / 10
  legal_interest: round(unpaid_advance * 0.016 * days_late / 365, 2)
  total_payment: unpaid_advance + reduced_penalty + legal_interest
expected:
  reduced_penalty: 45
  legal_interest: 2.84
  total_payment: 3647.84
```

### Preserved qualitative scenarios

Examples use shares; the rates and thresholds are in Rates, bands and thresholds.

#### Legacy scenario 1: Standard two-instalment (historical method)

**Example 1 table**

| Instalment | Due date | Share | Amount |
| --- | --- | --- | --- |
| Primo acconto | 30 June 2026 | First share, Rates, bands and thresholds | Last year's RN34 x first share |
| Secondo acconto | 30 November 2026 | Second share, Rates, bands and thresholds | Last year's RN34 x second share |
| **Total** |  | **The whole of RN34** | **Last year's RN34** |

Applies when RN34 is at or above the two-instalment threshold.

#### Legacy scenario 2: Single instalment (below EUR 257.52)

The original below-EUR257.52 scenario uses an actual whole-euro RN34 above the minimum. Apply the first-instalment 103 test; when it does not exceed 103, pay the whole historical amount by 30 November 2026.

#### Legacy scenario 3: Below minimum threshold

RN34 below the minimum in Rates, bands and thresholds: no acconto.

#### Legacy scenario 4: Regime forfettario

This equal-halves scenario requires the demonstrated statutory activity/ceiling population above. Its 2026 first-payment date is corrected for the specific extension;30 June remains the ordinary reference date, not this qualifying taxpayer's deadline.

**Example 4 table**

| Instalment | Due date | Codice tributo | Amount |
| --- | --- | --- | --- |
| Primo acconto | 20 July 2026 under the qualifying 2026 extension | Not supplied | Half of last year's substitute tax |
| Secondo acconto | 30 November 2026 | Not supplied | The other half |

For the demonstrated 50/50 population, pay equal halves; at or below its 206 single-payment threshold (Rates, bands and thresholds), all by 30 November; payment-code instructions require a separate completed assessment.

#### Legacy scenario 5: Primo acconto deferral

**Input:** the client cannot pay by 30 June 2026 and pays by 30 July 2026.

**Computation:** balance and primo acconto each increased by the Deferral and monthly instalments surcharge. The secondo acconto date does not move.

#### Legacy scenario 6: Bank statement classification

**Input line:** `30.06.2026 ; F24 TELEMATICO AGENZIA ENTRATE ; DEBIT ; COD.4033 ; ANNO:2026`

**Classification:** primo acconto IRPEF for 2026 in this working paper, subject to the actual F24 receipt. Do not infer deductible business expenditure from that bank description.

### Preserved scenario checks

#### Scenario check 1: Standard two-instalment

Input: last year's RN34 at or above the two-instalment threshold; not ISA. Expected: first share of RN34 by 30 June, the rest by 30 November; total = RN34.

#### Scenario check 2: Single instalment

Input: last year's RN34 above the minimum, below the two-instalment threshold. Expected: the whole RN34 by 30 November.

#### Scenario check 3: Below minimum

Input: last year's RN34 below the minimum. Expected: no acconti.

#### Scenario check 4: Forfettario

Input: last year's substitute tax above the equal-halves single-payment threshold. Establish the statutory activity/ceiling population first. Expected for that qualifying 2026 case: half by 20 July, half by 30 November; no payment-code instruction; do not infer eligibility merely from the forfettario name.

#### Scenario check 5: Deferral with maggiorazione

Input: primo acconto paid by 30 July. Expected: primo acconto increased by the Deferral and monthly instalments surcharge; secondo acconto still 30 November.

#### Scenario check 6: First year

Input: first year of activity, no prior return. A missing prior return does not establish zero prior tax. Expected: no historical acconto only after confirming that the actual prior reference tax is below the applicable minimum; other prior income or an omitted return must first be checked. Do not invent a zero base.

#### Scenario check 7: Ravvedimento (30-day late)

Input: secondo acconto paid 25 days late, before any audit. Expected: penalty = base penalty (Penalties and interest, halved because within ninety days) x one tenth (Voluntary regularisation), plus legal interest for 25 days.

## Ask the client first

- What was your net tax in last year's return (rigo RN34), and did any of the RN61 special cases apply?
- Are you in the forfettario or the ordinary regime, and did that change this year?
- Is your activity subject to the ISA reliability indices?
- Do you expect this year's income or deductions to be very different from last year's?
- Do you let property under cedolare secca, and which INPS fund do you pay into?
- Were any of this year's dates already missed?

### Review gates and exceptions

The following outcomes are **not supplied and must not be used to prepare or transmit a payment**: an RN61 special-case recomputation; a lower forecast amount; a monthly eligibility/interest schedule; an IRAP liability/base/minimum; cedolareLC2 or INPS advance calculations; supplementary F24 codes/fields; credit-offset permission; or a 2027 successor collection-law result. Use only the independently proved historical method and dates within their stated population.

Nonresident payment mechanics, foreign-credit timing and moves belong to the separate cross-border assessment. Regime-transition bases, detailed addizionali, extra taxpayer-specific extensions and post-notice/later-audit-stage reductions are also outside this method. No result or extra payment time is granted for those topics. Do not extend the 2026 legal-interest rate into 2027 or calculate a cross-year regularisation without the actual applicable rules and rates.

Retain the original case facts and obtain the missing assessment; a missing prior return is never a zero-tax assumption. The bank patterns above are intake cues only, including their unverified supplementary codes. They do not authorise allocation, deduction, offset or payment.

### Self-checks

Before delivering output, verify:

- [ ] Last year's RN34 (or RN61 column 4) or forfettario substitute tax confirmed
- [ ] Correct threshold applied (minimum, two-instalment threshold, ISA and forfettario threshold)
- [ ] Statutory ISA activity/ceiling population and relevant participation established: general shares or equal halves;2026 extension checked
- [ ] Historical method identified; no lower forecast result supplied
- [ ] Actual receipt supports the quoted IRPEF4001/4033/4034 classification; no supplementary-code instruction inferred
- [ ] Penalty and ravvedimento rules current for the date of the violation
- [ ] Proved deferral surcharge applied where relevant; no monthly schedule or interest amount inferred
- [ ] No credit offset authorised by this Guide
- [ ] Due dates confirmed with weekend and holiday adjustments
- [ ] Output labelled as estimated until commercialista confirms

## Sources

Dates below are completed bounded source-read dates, reused for the stated clauses; they do not certify every provision or future version of an instrument. The 2026 method uses completed 27 November return/penalty/interest quotations and 1 December statutory payment/population readings. The 3 December changes withdraw unproved outcomes; no new source reading occurred.

| Source and completed scope | Official URL | Date read |
| --- | --- | --- |
| PF2026 RN34/RN61/RN62 whole-euro historical gate/disclosure and 4001/4033/4034 table | https://www.agenziaentrate.gov.it/portale/documents/d/guest/pf1_istruzioni_2026_agg-28-05-2026 | 2026-11-27 |
| DPR435/2001 article 17: ordinary timing/shares/deferral/corporateIRAP timing | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01 | 2026-12-01 |
| DL124 article 58 and referenced DL34 article 12-quinquies(3)–(4): qualifying equal-halves population | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2019-10-26;124~art58!vig=2026-12-01 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2019-04-30;34~art12quinquies!vig=2026-12-01 | 2026-12-01 |
| Current DL63 article 1-sexies(1)–(2): qualifying 2026 extension/no refund | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2026-04-30;63~art1sexies!vig=2026-12-01 | 2026-12-01 |
| D.Lgs 241 article 20: general equal-monthly/interest/16 th/16 December provisions, not a complete operational plan | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art20!vig=2026-12-01 | 2026-12-01 |
| DL223 article 37(11-bis): August rule; (49): electronic-payment duty | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2006-07-04;223~art37!vig=2026-11-27 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2006-07-04;223~art37!vig=2026-12-01 | 2026-11-27;2026-12-01 |
| Law 190 article 1(64), official annotated statutory IRPEF-versamento incorporation sentence | https://www.gazzettaufficiale.it/eli/gu/2024/02/21/43/sg/pdf | 2026-12-01 |
| D.Lgs 471 article 13 and 472 article 13: completed penalty/reduction/notice/daily-interest scope | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-11-27 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;472~art13!vig=2026-11-27 | 2026-11-27 |
| DM10 December 2025 article 1:2026 legal interest | https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticoloDefault/originario?atto.dataPubblicazioneGazzetta=2025-12-13&atto.codiceRedazionale=25A06705&atto.tipoProvvedimento=DECRETO | 2026-11-27 |
| D.Lgs 173 article 102: sanction-code application date only | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2024-11-05;173:1~art102!vig=2026-12-01 | 2026-12-01 |

All six legacy prose scenarios, seven qualitative checks and both complete executable cases retain their original financial inputs and years. Unsupported operational outcomes are withdrawn at the relevant decision points above; their topics remain explicit boundaries.

**Not yet confirmed:** the withdrawn RN61/forecast/instalment/offset/supplementary-tax and procedure outcomes are not supplied by this Guide. Neither a 2027 rate or successor payment-law result nor any taxpayer-specific exception outside the quoted scope may be inferred.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `it-estimated-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/it-estimated-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
