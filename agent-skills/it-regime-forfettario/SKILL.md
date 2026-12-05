---
name: it-regime-forfettario
description: "Italy's regime forfettario (flat-rate regime) for individuals running a business or a profession, tax year 2026, under L. 190/2014 art. 1 commi 54-89. Covers the entry and stay conditions (EUR 85,000 revenue, EUR 20,000 staff costs, the employment-income bar raised to EUR 35,000 for 2025 and 2026, the comma 57 exclusions), the same-year exit above EUR 100,000, the full table of coefficienti di redditivita by ATECO group, the 15% substitute tax and the 5% start-up rate, deduction of INPS contributions, ordinary domestic VAT rules, statutory e-invoicing scope, the 35% INPS option, advance-payment boundaries, regime exit and penalties. Unverified invoice/stamp, contribution operations, form fields and future filing outcomes are explicitly not supplied. Trigger on: forfettario, forfetario, flat tax partita IVA, imposta sostitutiva 15%, 5% startup, coefficiente di redditivita, Quadro LM, superamento 100.000. Out of scope: regime ordinario (it-income-tax), employees (it-irpef-employees), INP"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/it-regime-forfettario"
  jurisdiction: "IT"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Italy: the regime forfettario (flat-rate regime), tax year 2026

The forfettario is the default regime for an individual with a VAT number whose business or professional receipts are small. Taxable income is not profit: it is receipts times a fixed coefficient for the activity, less the social contributions paid. One substitute tax at 15% (5% for qualifying start-ups) replaces IRPEF, the regional and municipal surcharges and IRAP. No VAT is charged on ordinary domestic sales; reverse-charge and exit obligations are below.

For 2026 this Guide applies L. 190/2014 art. 1, commi 54–89, with the amendments identified below. Income year 2026 remains the case year; the return is filed later. No future recodification wording, 2027 figures, final form fields or filing/payment timetable is supplied. The original future-law topic remains under Sources as non-usable history, not a rare referral.

**Scope boundary.** The supported statutory conditions and income method remain available. No prior-regime recognition/annualisation implementation, invoice XML/stamp result, reduced-INPS payment/pension-credit calculation, exit-invoice/withholding transition, ordinary IRAP exemption or VAT-adjustment implementation is supplied. Do not execute those withdrawn outputs from this Guide. Their original topics, figures and intake facts remain; ordinary missing proof is not a rare referral.

Related skills, not repeated here:
- `it-income-tax`: the regime ordinario for the self-employed, and what happens when this regime does not apply.
- `it-irpef-employees`: employment and pension income, which a forfettario may also have and which is taxed under IRPEF.
- `it-inps-contributions`: gestione separata rates and bases.
- `it-inps-artigiani-commercianti`: artigiani and commercianti rates, the minimale, the fixed instalments and how the 35% cut is worked out.
- `it-estimated-tax`: the acconti method within its actual applicable-year scope; it supplies no substitute-tax F24 code instruction.
- `italy-vat-return`: the regime ordinario VAT return, for the year after leaving.
- `italy-einvoice`: the FatturaPA file, SdI routing and stamp duty mechanics.

## Who this applies to

**In scope.** Individuals (persone fisiche) who run a business (impresa), including artigiani and commercianti, or practise an art or profession (lavoro autonomo). The regime is "natural": someone already in business who meets the conditions applies it without any election. The start-of-activity/AA9/12 declaration procedure, omission consequences and ordinary-opt-out formalities are not determined here; no fine or safe-entry result is supplied for them.

**Access-form boundary.** Preserve any actual AA9/12 filing/omission and ordinary-election facts. The former EUR 250–2,000 penalty output is withdrawn; its numbers remain non-usable history under Sources.

**Entry conditions, tested on the PREVIOUS year (comma 54).** Both must hold:
1. Revenue or fees, annualised, not above EUR 85,000. With several ATECO codes, add them all together (comma 55(b)). The statutory annualised amount is a condition; this Guide does not implement its prior-regime measurement or annualisation methodology.
2. Gross spending on the specified employees, collaborators and accessory work, including the statutory participation-profit payments to associates and TUIR art. 60 family-work costs, not above EUR 20,000.

**Prior-regime boundary.** No automatic migration result or cash/accrual instruction is supplied for a prior ordinary-regime year. Establish the applicable revenue definition and annualisation method before a real entry decision that depends on them.

**Exclusions (comma 57).** The regime is closed to:
- (a) people using a special VAT regime or another flat-rate method of computing income;
- (b) non-residents, except residents of an EU or EEA state with adequate information exchange who earn at least 75% of their total income in Italy. This income-tax exception supplies no EU-SME VAT franchise or establishment outcome; those outcomes are withdrawn here;
- (c) people who sell, only or mainly, buildings, building land or new means of transport;
- (d) people who at the same time hold a stake in a partnership, professional association or family business, or who control, directly or indirectly, an S.r.l. or an associazione in partecipazione whose activity is directly or indirectly linked to their own. No disposal-date or control-testing administrative interpretation is supplied here;
- (d-bis) people who work mainly for a current employer, or one from the two previous tax years, or for parties linked to that employer. This does not apply to someone starting after the compulsory professional traineeship (pratica). No additional administrative prevalence-testing date is supplied here;
- (d-ter) people whose employment and similar income (TUIR arts. 49 and 50) in the previous year was above EUR 30,000. The actually quoted temporary provision raises the limit to EUR 35,000 for the regime years 2025 and 2026 (L. 207/2024 art.1, current completed quotation). These are the years of applying the regime; the statutory prior-year test therefore measures 2025 employment/similar income for 2026. No historical form-field reading is needed for that distinction. No 2027 threshold is determined here. The test does not apply if the job ended. No specific pension/new-job interpretation of that cessation caveat is supplied here.

**Mixed-contract exception.** INPS Circolare 14/2026 identifies L. 203/2024 art. 17 as an amendment to the exclusion conditions. The mixed-contract exception is not implemented here. Obtain the actual contract facts; no qualifying/nonqualifying outcome is supplied for that branch, and the ordinary rule must not be used to resolve it by default.

**Exclusion-timing boundary.** The original disposal/control/prevalence dates and pension/new-job interpretations are withdrawn as operative instructions. Retain the actual participation, control, activity, employment and cessation facts; the supported statutory exclusions remain, but these missing administrative branches have no supplied eligibility result.

**When the regime stops (comma 71).**
- A condition in comma 54 fails, or an exclusion in comma 57 applies: the regime ends from the FOLLOWING year.
- Receipts in the year go above EUR 100,000: the regime ends in the SAME year. See "Leaving the regime" below.

**Opting out.** A forfettario may choose ordinary IRPEF and VAT instead. The choice binds for at least three years and is communicated with the first annual return filed after it. After the minimum, it remains valid while the chosen ordinary treatment continues concretely (comma70); no specific form-field instruction is supplied.

**Not in scope.** Companies, partnerships and professional associations (see `it-ires-corporate-tax`, `it-irap`).

## Rates, bands and thresholds

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| Entry: previous-year revenue or fees, annualised, all ATECO codes together | not above EUR 85,000 | 2026 | L. 190/2014 art. 1 c. 54(a), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Entry: previous-year specified staff, collaborator, participation-profit and family-work costs | not above EUR 20,000 | 2026 | c. 54(b), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Same-year exit: receipts in the year above | EUR 100,000 | 2026 | c. 71, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Exclusion: previous-year employment income above (standing figure) | EUR 30,000 | standing | c. 57(d-ter), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| The same limit, regime years 2025 and 2026 (tested on 2024 and 2025 employment income) | EUR 35,000 | 2025, 2026 | Actual current temporary provision, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig=2026-11-27 |
| Nonresident EU/EEA adequate-information-exchange exception: share of total income produced in Italy | at least 75% | 2026 | c. 57(b), L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Substitute tax (replaces IRPEF, regional and municipal surcharges, IRAP) | 15% | 2026 | c. 64, L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Start-up rate, year activity starts and the next four | 5% | 2026 | c. 65, L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Statutory INPS option for the qualifying business population; not an actual payment/credit result | 35% | 2026 | c.77in the actual historical statutory annotation, https://www.gazzettaufficiale.it/eli/gu/2024/02/21/43/sg/pdf |
| 2025 new-business starter seeking the INPS cut for 2026; continuing beneficiaries distinguished below | 28 February 2026; no blanket annual renewal | 2026 | INPS 14/2026 section 8, https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/02/Circolare_15162/Allegati/16561_Circolare-numero-14-del-09-02-2026.pdf |

**Coefficienti di redditivita (L. 190/2014 allegato 4, as replaced by L. 145/2018 allegato 2).** Taxable income = receipts times the coefficient of the activity's ATECO 2007 group.

| No. | Sector group | ATECO 2007 codes | Coefficient | Source |
|---|---|---|---|---|
| 1 | Food and beverage manufacturing | 10-11 | 40% | https://www.gazzettaufficiale.it/do/gazzetta/downloadPdf?dataPubblicazioneGazzetta=20250612&edizione=0&estensione=pdf&home=true&numeroGazzetta=134&numeroSupplemento=0&progressivo=0&tipoSerie=SG&tipoSupplemento=GU |
| 2 | Wholesale and retail trade | 45; 46.2 to 46.9; 47.1 to 47.7; 47.9 | 40% | same |
| 3 | Street trade in food and drink | 47.81 | 40% | same |
| 4 | Street trade in other goods | 47.82-47.89 | 54% | same |
| 5 | Construction and real estate | 41-42-43; 68 | 86% | same |
| 6 | Trade intermediaries (agents) | 46.1 | 62% | same |
| 7 | Accommodation and food service | 55-56 | 40% | same |
| 8 | Professional, scientific, technical, health, education, financial and insurance services | 64-65-66; 69-70-71-72-73-74-75; 85; 86-87-88 | 78% | same |
| 9 | Other economic activities | 01-02-03; 05-06-07-08-09; 12 to 33; 35; 36-37-38-39; 49-50-51-52-53; 58-59-60-61-62-63; 77-78-79-80-81-82; 84; 90-91-92-93; 94-95-96; 97-98; 99 | 67% | same |

Source: the complete printed annex table actually read on 1 December 2026 in the official GU publication of D.Lgs. 81/2025 (annex 4), linked above. Printed cells are the authority; the new ATECO label alone does not determine a coefficient.

**ATECO 2025.** Under D.Lgs. 81/2025 art. 1, until new coefficients based on ATECO 2025 are approved, income is computed with the allegato 4 coefficient for the activity's ATECO 2007 code (D.Lgs. 81/2025, art. 1, https://www.gazzettaufficiale.it/do/gazzetta/downloadPdf?dataPubblicazioneGazzetta=20250612&edizione=0&estensione=pdf&home=true&numeroGazzetta=134&numeroSupplemento=0&progressivo=0&tipoSerie=SG&tipoSupplemento=GU). The actual return-field/module allocation and code-conversion procedure are not supplied here. No historical LM label is an instruction for PF 2027.

## The taxable base

**Receipts, cash basis.** Revenue and fees count when received, for businesses as well as professionals (Fascicolo 3, Quadro LM). Costs are not deducted: the coefficient stands in for them.

**Computation (comma 64).**

No PF 2027 field/module, credit, withholding-credit, refund or final-box result is supplied. The statutory income computation below is separate from filing implementation:

1. Apply the established ATECO-group coefficient to that group's actual receipts and sum the resulting activity income.
2. Deduct compulsory social contributions actually paid, including family-helper contributions only under the quoted dependency/no-recharge conditions. Any eligible excess follows the separate TUIR article 10 rule, not a double deduction.
3. Apply prior pre-regime losses only where their ordinary statutory eligibility and vintage are actually established; no loss amount is invented.
4. Apply the established 15% or qualifying 5% rate to the resulting taxable income. Actual available payments/credits require their own entitlement and evidence; this Guide supplies no unproved credit or refundable result.

**Special receipts.** The former copyright, maternity and sports classification/percentage/threshold treatments are withdrawn. Obtain the receipt's actual nature; no taxable portion, limit treatment or form code is supplied. Original figures remain non-usable history under Sources.

**Property.** No blanket owned-property classification or property/activity outcome is supplied. Obtain the actual property, use, income and activity facts; classify them under their complete applicable rules separately.

**Forfettario income still counts** wherever another rule depends on income, for deductions, credits or benefits, including non-tax benefits (comma 75).

**Other income** (salary, rent, investments) needs its own applicable ordinary or substitute-tax treatment; it is not automatically included in the business/professional forfettario base. See `it-irpef-employees`.

**The 5% start-up rate (comma 65).** It applies for the tax year the activity starts and the four after it, if:
- (a) the person did not carry on an artistic, professional or business activity, alone, in a partnership or in a family business, in the three years before starting;
- (b) the new activity is in no way a mere continuation of earlier employment or self-employment. A compulsory professional traineeship does not count;
- (c) if the person takes over someone else's business, that business's receipts in the previous year were not above EUR 85,000.

No actual return module or field allocation for mixed-rate activities is supplied here; do not use the historical crosswalk as filing instructions.

**INPS for artigiani and commercianti (commi 76 to 84).** The statutory 35% option is established below. No minimale/maternity allocation, reduced payment amount, benefit interaction or pension-month/full-year credit result is supplied. The nominal option does not compute those outcomes.

 Forfettari who run a business may ask INPS to compute the artigiani or commercianti contributions on the forfettario income, cut by 35% (comma 77). For 2026, beneficiaries already in the fiscal and contribution regime in 2025 continue if the 2026 tax conditions remain and they have not expressly renounced it. A 2025 new-business starter seeking the benefit for 2026 must apply by 28 February 2026. A 2026 starter must communicate promptly after the registration decision. There is no blanket annual reapplication requirement (INPS Circolare 14/2026, section 8). A late application can take effect only from the following year with a renewed timely declaration and continued eligibility (comma 83). Under comma 82, the contribution regime ceases from the year after a comma 54 condition fails or a comma 57 exclusion occurs. Do not postpone that cessation by a further year after the tax regime ends. Returning to the ordinary contribution regime bars using the contribution cut again. The cut does not apply to professionals in the gestione separata. Contribution rates, the minimum income base and worked figures for the cut are in `it-inps-artigiani-commercianti`.

**VAT (commi 58 to 60).** A forfettario charges no VAT on domestic sales, deducts no input VAT, keeps no VAT registers and files no annual VAT return. They still number and keep purchase invoices and customs documents. For purchases of goods or services subject to reverse charge under DPR 633/1972 article 17, including intra-EU purchases, comma 58(e-bis) specifically requires payment by the **16th of the second month after each calendar quarter**. Paragraph 60 retains the duty to issue/integrate the invoice and its general following-month deadline for debtor operations; do not replace the specific reverse-charge-purchase deadline with that general sentence. Classify other debtor operations under their applicable rule. No unlimited-amount simplified-invoice implementation is supplied here. The authority's quarterly guidance matches comma 58(e-bis). Source: [Law 190/2014 art.1(58)(e-bis), (59) and (60), actual operative amendment/referenced text read 1 December 2026](https://www.gazzettaufficiale.it/do/gazzetta/downloadPdf?dataPubblicazioneGazzetta=20250612&edizione=0&estensione=pdf&home=true&numeroGazzetta=134&numeroSupplemento=0&progressivo=0&tipoSerie=SG&tipoSupplemento=GU).

**Invoice implementation boundary.** The old RF19/N2.2/causali/BolloVirtuale template and stamp-duty charging instruction are withdrawn. Do not generate an invoice, select a field/code, add stamp duty or determine its payment/exemption from this Guide. Obtain the applicable complete XML, invoice and stamp rules through `italy-einvoice` before execution. Original tokens and EUR 2 / 77.47 figures remain non-usable history under Sources. The separately proved statutory no-withholding declaration is not a certified invoice template.

**E-invoicing.** The general forfettario exemption was removed, with extension from 1 January 2024 to the remaining taxpayers. This is not a command to send every healthcare invoice through SdI: D.L. 119/2018 art. 10-bis, as amended by D.Lgs. 81/2025 art. 2, bars electronic invoicing under D.Lgs. 127/2015 art. 1(3) for specified Sistema tessera sanitaria invoices. Establish the healthcare document’s applicable rule first. Those with 2021 receipts above EUR 25,000 had to start on 1 July 2022 (D.L. 36/2022, art. 18(3)). File format, routing and the quarterly stamp-duty payment are in `italy-einvoice`. The statutory amendment, not an unverified older agency page, is relied on for this population.

**No bookkeeping, no withholding.** The quoted registration/bookkeeping exemption is subject to the retained-document obligations in comma 69, and does not establish non-tax-law book exemptions. No ISA/RS operational exemption or form-field result is supplied; this is separate from the quoted ISA-linked advance-payment population. They do not act as withholding agents, except on employee pay (D.P.R. 600/1973 arts. 23 and 24). The statutory information duty covers payee identity/tax code and amounts; no current RS field or module instruction is supplied.

## Deadlines and filing

**Advance payments not determined here.** This Guide supplies no forfettario advance eligibility decision, historical or forecast base, instalment split, minimum threshold, date, code or actual amount. Obtain the complete applicable-period payment assessment before execution. The original future worksheet below is arithmetic only; neither a regime label nor its figures establish the actual statutory population or payment result. Use `it-estimated-tax` only within its actual proved period and scope.

INPS application and continuation conditions for the stated 2026 population are set out above. No reduced-scheme minimale/maternity allocation, fixed-date payment schedule, pension credit or actual amount is supplied by the nominal 35% option.

No PF 2027 field, online-filing window, payment date/channel, extension, instalment plan or tax code is supplied for 2026 income. The original historical 15 April / 31 October, 30 June / 30 November and 0.40% data are preserved only under Sources as non-usable history. 31 October 2027 is Sunday; that calendar observation does not establish a legal extension. Obtain final applicable rules before filing or paying; ordinary future-source gaps are not a rare referral.

## Penalties and interest

The base sanctions below describe the pre-2027 rules for violations from 1 September 2024; they are not final penalties for a return due in 2027. Applicable reductions, aggravations and corrective-return conditions must be applied before giving a bill. The quoted no-tax omission range may be increased up to double for a person legally required to keep accounting records; no such client status is assumed. No later-code or final 2027 penalty result is supplied.

| Breach | Penalty | Source |
|---|---|---|
| Return not filed | 120% ("centoventi per cento", in words on the page) of the tax due, minimum EUR 250; EUR 250 to 1,000 if no tax is due | D.Lgs. 471/1997 art. 1(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art1!vig=2026-11-27 |
| Income or tax understated | 70% of the extra tax, minimum EUR 150 | D.Lgs. 471/1997 art. 1(2), same URL |
| Tax paid late or not paid | 25% of the unpaid amount; halved if paid within 90 days; within 15 days, a further cut of one fifteenth per day of delay | D.Lgs. 471/1997 art. 13(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-11-27 |
| False statement of the comma 54, 57 or 65 conditions, where the income assessed is more than 10% above the income declared | the minimum and maximum penalties of D.Lgs. 471/1997 go up by 10% | L. 190/2014 art. 1 c. 74 |
| Final assessment establishes failure of a comma 54 condition or a comma 57 exclusion | the regime ends from the year after; failure of a 5% condition alone does not establish this separate regime-exit trigger | c. 74 |

**Conditions before using the base sanctions.** Under the pre-2027 rules, an omitted return filed after 90 days but within the assessment term and before formal knowledge of controls has the special 75% rule; it is not the ordinary 120% case and the over-90-day omission reduction is unavailable. For inaccuracy, fraud requires the statutory increase ("aumentata dalla metà al doppio"); no aggravated penalty amount is calculated here; specified no-fraud small differences (both below 3% and EUR 30,000) or a timing error meeting the statutory already-taxed-positive-component condition reduce it by one-third. For that timing branch, the positive component must already have contributed to income in the assessment year or an earlier year; a generic wrong-year label is insufficient. A qualifying pre-control integrative return uses 50%, or EUR 150 without tax; no Treasury loss has its separate EUR 250 rule. Actual eligibility for these alternatives must be established, not inferred from a bank date.

Interest on late payment and voluntary correction (ravvedimento operoso) follow the general rules. They are not set out here.

No shorter assessment period. Comma 74 used to cut the Agenzia's assessment period by one year for a forfettario whose receipts were all e-invoiced. D.Lgs. 148/2026, art. 21(1), removed that sentence with effect from tax year 2026, so 2026 income has the ordinary assessment period. The old assessment-reduction sentence is not relied on as current law.

## Cross-border points

- **Non-residents.** The nonresident exception requires residence in an EU or EEA state that assures adequate information exchange, and at least75%of total income produced in Italy (comma57(b)); the other regime conditions still apply. No EU-SME VAT franchise or establishment result follows from this income-tax exception; no such VAT outcome is supplied.
- **Selling abroad.** Intra-EU supplies of goods follow D.L. 331/1993 art. 41(2-bis). Services to or from non-residents follow D.P.R. 633/1972 arts. 7-ter and following. Imports and exports follow the general rules, but a forfettario cannot buy VAT-free as a habitual exporter (comma 58). Reverse-charge VAT on purchases covered by comma 58(e-bis), including intra-EU purchases, is self-charged and paid by the 16th of the second month after each calendar quarter. The general comma 60 following-month sentence does not replace that specific rule. The actual foreign-transaction reporting duty and its exceptions are not established here. Determine that separate obligation before transmitting data; routing to `italy-einvoice` does not itself establish a transmission duty.
- **Moving to Italy.** Someone using the impatriati regime must check whether it can be combined with the forfettario before choosing: see `it-impatriati`. This combination is nonusable here until its conditions are established. Check this point with one of our partner accountants.
- **Foreign tax credits.** No credit of foreign tax against substitute tax is supplied by this Guide or its historic LM40 reference. Obtain actual foreign-tax/income evidence and the complete entitlement rule before any credit. Treaty questions route to `it-cross-border`; no default credit or refund is inferred.

## Leaving the regime

**Over EUR 85,000 but not over EUR 100,000 in 2026.** Under the quoted 2026 rule, that threshold alone does not end the regime in the same year; the ordinary following-year cessation rule is separate. This does not certify the actual 2027 regime under unread future provisions; no automatic 1 January 2027 result is supplied here.

**Over EUR 100,000 during 2026** (comma 71). The regime ceases in the same year, so the ordinary income-tax method applies to that year rather than only the excess. The quoted statute makes VAT due starting with the operations that cause the threshold to be exceeded. This does not establish the unproved payment-date/previously-issued invoice, debit-note, later/earlier invoice, register, input-VAT or withholding transition mechanics. Those operative instructions and the ordinary-individual IRAP-zero conclusion are withdrawn; do not execute them from this Guide.

**After leaving, or in the first ordinary year:**
- Receipts already taxed under the forfettario are not taxed again; relevant previously untaxed income is brought in under comma 72. Regime-period expenses are not deducted later. Apply the actual transition facts, not an assumed duplication.
- Comma61 refers to a deduction adjustment in the first ordinary-year VAT return. The stock/unused-service/capital-good populations, five-/ten-year limits and full implementation are not supplied; no actual adjustment or recovery amount is established.
- The statutory INPS option-ending/ordinary-regime consequences above remain within their quoted scope, not a reduced-payment or pension calculation.
- An ordinary-regime option has the quoted at-least-three-year binding period. No future 2027/2028 code outcome is certified here.

## Worked examples

### Example 1: freelance consultant at 15%

Giulia is a management consultant (ATECO 70.22, group 8, coefficient 78%), resident in Italy and in her eighth year of activity, so the 5% rate is over. In 2025 her fees were EUR 58,000, she had no employment income and no staff. These facts illustrate the numerical conditions but do not establish every exclusion or any missing prior-regime measurement condition. The computation assumes the complete actual gate has separately been established.

In 2026 she receives EUR 60,000 in fees. She pays EUR 9,000 into the INPS gestione separata during 2026 (her 2025 balance and 2026 acconti). Fees x 78% = EUR 46,800. Less the EUR 9,000 contributions = EUR 37,800. Substitute tax at 15% = EUR 5,670. For that qualifying activity component the substitute tax replaces IRPEF, surcharges and IRAP. No VAT result for an unclassified transaction is inferred. Her clients withheld nothing; the illustrated EUR 5,670 is before actually available acconti/credits, not a certified return balance or payment instruction. The original 2027 advance block is preserved solely as non-usable arithmetic: the assumed EUR 5,670 divided into two gives EUR 2,835. It establishes no advance eligibility, base, share, threshold or amount, and no alternative split is supplied for Giulia. Her actual 2027 payments and the originally stated 30 June/30 November dates are outside the usable scope. Do not execute a payment from this block.

```oa-check
name: Forfettario consultant, coefficient 78%, EUR 60,000 fees, 15% (2026)
inputs:
  fees: 60000
  coefficient: 0.78
  inps_paid: 9000
  rate: 0.15
steps:
  - gross_income: fees * coefficient
  - net_income: gross_income - inps_paid
  - substitute_tax: net_income * rate
  - acconto_2027: substitute_tax * 1
  - instalment_each: acconto_2027 / 2
expected:
  gross_income: 46800
  net_income: 37800
  substitute_tax: 5670
  instalment_each: 2835
```

### Example 2: start-up at 5% that crosses EUR 100,000 in October

Marco started as a freelance software developer (ATECO 62.01, group 9, coefficient 67%) in March 2024, with no activity in the three years before and no link to a former employer. 2026 is his third year. His 2025 fees were EUR 80,000. The 5% worksheet assumes all remaining startup and entry/exclusion conditions were separately established; those fees alone do not prove that gate.

In 2026 he receives EUR 96,000 by 30 September. On 20 October he is paid EUR 9,000 on an invoice issued in September without VAT. That takes him to EUR 105,000. In November and December he invoices and is paid a further EUR 6,000. Total 2026 receipts are EUR 111,000. He paid EUR 14,000 to the gestione separata in 2026, and his actual deductible business costs were EUR 12,000.

**Example 2 VAT boundary.** The EUR 3,300 output is retained only as the original non-usable arithmetic worksheet. The EUR 9,000 September-invoice/October-payment and EUR 6,000 later-receipt facts remain unchanged. No debit note, actual VAT charge, earlier-invoice treatment, register start, withholding transition, input-VAT recovery or ordinary IRAP-zero outcome is supplied.

**What changes (income-tax method and original conditional VAT worksheet):**
1. **VAT.** The original assumed 22% applied to 9000 + 6000 gives 3300 arithmetically. It is not a proved VAT liability, rate/population determination, debit-note instruction or recovery result. The full block preserves this original arithmetic only.
2. **Income tax.** The whole of 2026 moves to the regime ordinario. The following ordinary-income comparison assumes that the professional cash-income method in TUIR art. 54 applies. The occupation and ATECO label do not establish that classification; no business/accrual or transition base is determined here. On that express assumption, using the stipulated deductible EUR 12,000 costs, the EUR 111,000 receipts give EUR 99,000. With the EUR 14,000 paid contributions eligible under TUIR art. 10 and not already deducted elsewhere, the illustrated taxable amount is EUR 85,000. This is the supplied-income worksheet, not an assertion that all personal tax facts are complete. Gross IRPEF at the 2026 bands (23% to EUR 28,000, 33% to EUR 50,000, 43% above) = EUR 28,750. His income is above EUR 50,000, so the self-employed detrazione in TUIR art. 13(5) is nil. Regional and municipal surcharges come on top (`it-income-tax`). No ordinary-individual IRAP exemption or actual IRAP amount is established here; see `it-irap` within its actual scope.
3. **Compared with staying in.** Had he stayed in the regime, the tax would have been (111,000 x 67% - 14,000) x 5% = EUR 3,018.50. Crossing EUR 100,000 costs him the start-up rate for the whole year, not only on the receipts above the limit.
4. **2027.** His original 2026 receipts exceed the quoted 85,000 comparison. That arithmetic does not certify actual 2027/2028 eligibility, ordinary-regime or re-entry consequences under an unread future code; no such result is supplied.

```oa-check
name: Forfettario start-up at 5% crossing EUR 100,000 mid-year (2026)
inputs:
  receipts_to_sept: 96000
  crossing_receipt: 9000
  later_receipts: 6000
  inps_paid: 14000
  actual_costs: 12000
  coefficient: 0.67
  startup_rate: 0.05
  vat_rate: 0.22
steps:
  - total_receipts: receipts_to_sept + crossing_receipt + later_receipts
  - crossed: total_receipts - 100000
  - vat_due: (crossing_receipt + later_receipts) * vat_rate
  - ordinary_taxable: total_receipts - actual_costs - inps_paid
  - band_23: min(ordinary_taxable, 28000) * 0.23
  - band_33: (min(ordinary_taxable, 50000) - 28000) * 0.33
  - band_43: max(ordinary_taxable - 50000, 0) * 0.43
  - gross_irpef: band_23 + band_33 + band_43
  - forfettario_tax_if_stayed: (total_receipts * coefficient - inps_paid) * startup_rate
expected:
  total_receipts: 111000
  vat_due: 3300
  ordinary_taxable: 85000
  gross_irpef: 28750
  forfettario_tax_if_stayed: 3018.50
```

IRPEF bands: TUIR art. 11(1) as amended by L. 199/2025 (https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-11-27). Detrazione: TUIR art. 13(5) (https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art13!vig=2026-11-27). The block's original 22% premise is not a service-rate or exit-VAT determination. Establish the actual transaction/population through `italy-vat-return`; no 3300 liability follows from the numeric block.

## Ask the client first

Use the existing records first; ask only for facts that are missing.

1. What were the actual revenue or fees in 2025, all activities together, the actual activity start/end dates and prior regime, and the receipts so far in 2026? Retain the source amounts and records; this Guide does not implement a missing prior-regime annualisation method. (The statutory EUR85,000and EUR100,000conditions remain.)
2. Which activities do you carry on, under which ATECO codes? (Coefficient group; several rows if the groups differ.)
3. Did you have a salary or pension in 2025, how much, and has that job ended? Is most of your work for a current or recent employer, and is there a mixed-contract arrangement? Retain any pension/new-job/cessation facts without resolving the withdrawn interpretation. (Exclusions d-bis and d-ter.)
4. Do you hold any stake in a partnership, professional association or family business, or control an S.r.l.? (Exclusion d.)
5. When did you start, and did you do any self-employed or business work in the three years before? Is this a continuation of a former job? (5% rate.)
6. Are you a business enrolled with INPS as artigiano or commerciante, and have you applied for the 35% cut? How much INPS did you actually pay in 2026? (Deduction and contributions.)
7. Preserve any special receipt/property, foreign-tax, invoice/payment/exit, stock/capital-good, stamp, form or benefit evidence needed by the withdrawn branches. Obtaining the facts does not itself establish a legal result.

## Sources

No source was requested on 3 December. Completed 27 November canonical quotations are reused within their actual scope and precede the later recorded Law 190 loading error. Actual 1 December independent GU/INPS scopes remain their own bounded evidence. None is a claim that the failed AdE/MEF/INPS35/Normattiva units or unread future bodies were recovered.

| Source and actual scope | URL | Read on |
|---|---|---|
| L190/2014art1 selected current eligibility/rate/exit clauses, completed before the later loading error | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 | 2026-11-27 |
| L207/2024art1 actual temporary 2025/2026 employment threshold quotation | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig=2026-11-27 | 2026-11-27 |
| GU annotation: only the relevant actually read Law 190 paragraphs; historical baseline qualified by later completed amendments | https://www.gazzettaufficiale.it/eli/gu/2024/02/21/43/sg/pdf | 2026-12-01 |
| D.Lgs.81/2025 actual arts1/2/6 and complete annex4: coefficients, specified VAT purchase deadline and healthcare e-invoice scope | https://www.gazzettaufficiale.it/do/gazzetta/downloadPdf?dataPubblicazioneGazzetta=20250612&edizione=0&estensione=pdf&home=true&numeroGazzetta=134&numeroSupplemento=0&progressivo=0&tipoSerie=SG&tipoSupplemento=GU | 2026-12-01 |
| D.Lgs148/2026art21: removal of assessment-period reduction from2026 | https://www.gazzettaufficiale.it/eli/gu/2026/08/11/185/so/30/sg/pdf | 2026-12-01 |
| DL36/2022art18(2)/(3): actual e-invoice extension population/dates | https://www.gazzettaufficiale.it/eli/gu/2022/04/30/100/sg/pdf | 2026-12-01 |
| INPS 14/2026 section 8: actual 2026 continuation/application/renunciation conditions only, not the unread 2016 circular | https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/02/Circolare_15162/Allegati/16561_Circolare-numero-14-del-09-02-2026.pdf | 2026-12-01 |
| TUIR54: actual ordinary professional income and withholding-year bridge; no invented case facts | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art54!vig=2026-11-27 | 2026-11-27 |
| TUIR10/11/13actual contribution deduction,2026bands and relief clauses | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art10!vig=2026-11-27 and https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-11-27 and https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art13!vig=2026-11-27 | 2026-11-27 |
| Completed advance-payment population/split/first-instalment rule; not a 2027 schedule | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-11-27 and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2019-10-26;124~art58!vig=2026-11-27 | 2026-11-27 |
| Actual pre-2027 omission/inaccuracy/payment sanction clauses from completed canonical research, not a final 2027 bill | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art1!vig=2026-11-27 and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-11-27 | 2026-11-27 |

Not yet confirmed, and not usable: actual advance execution; ordinary business/accrual classification and base; prior-regime revenue/annualisation implementation; AA9/opt-out fine; disposal/control/prevalence/pension/new-job interpretations; mixed-contract eligibility; special-receipt/property classification; reduced-INPS payments/benefit/pension credits; XML/RS/ISA/unlimited simplified-invoice implementation; stamp charge/payment/exemptions; exit invoice/VAT/withholding/ordinaryIRAP mechanics; actual VAT adjustments; foreign-tax credit; finalPF2027fields/modules/dates and future recodification outcomes. The supported statutory conditions do not supply those withdrawn results.

Non-usable history, not instructions: AA9/opt-out EUR250–2000; stamp EUR2/77.47/BolloVirtuale,RF19,N2.2and prior causali; copyright75%/60%and under35,maternity threshold notes and sports15000; prior LM21columns3/4,LM22–27including columns1/2/4/5/7,LM34–41/45–47/49,RS/RRand split modules;15April/31October,30June/30November/0.40%and31October2027Sunday; five-/ten-year VAT-adjustment references. Actual2027payment/filing or future-law consequences are not supplied. Historical source locators, dates and failed-request metadata remain privately preserved; no alternative recovery was made.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `it-regime-forfettario` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/it-regime-forfettario. If neither is available, confirm every figure against the official source pages cited above before relying on it.
