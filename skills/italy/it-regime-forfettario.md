---
name: it-regime-forfettario
description: "Italy's regime forfettario (flat-rate regime) for individuals running a business or a profession, tax year 2026, under L. 190/2014 art. 1 commi 54-89. Covers the entry and stay conditions (EUR 85,000 revenue, EUR 20,000 staff costs, the employment-income bar raised to EUR 35,000 for 2025 and 2026, the comma 57 exclusions), the same-year exit above EUR 100,000, the full table of coefficienti di redditivita by ATECO group, the 15% substitute tax and the 5% start-up rate, deduction of INPS contributions, no VAT and the invoice wording, e-invoicing, the EUR 2 stamp duty, the 35% INPS cut for artigiani and commercianti, acconti, Quadro LM, leaving the regime, and penalties. Trigger on: forfettario, forfetario, flat tax partita IVA, imposta sostitutiva 15%, 5% startup, coefficiente di redditivita, Quadro LM, superamento 100.000. Out of scope: regime ordinario (it-income-tax), employees (it-irpef-employees), INPS rates (it-inps-contributions for the gestione separata, it-inps-artigiani-commercianti for artigiani and commercianti), acconti method (it-estimated-tax), VAT returns (italy-vat-return), e-invoice XML (italy-einvoice)."
version: 0.5
jurisdiction: IT
tax_year: 2026
last_updated: 2026-12-01
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
type: situation-rules
---

# Italy: the regime forfettario (flat-rate regime), tax year 2026

The forfettario is the default regime for an individual with a VAT number whose business or professional receipts are small. Taxable income is not profit: it is receipts times a fixed coefficient for the activity, less the social contributions paid. One substitute tax at 15% (5% for qualifying start-ups) replaces IRPEF, the regional and municipal surcharges and IRAP. No VAT is charged on ordinary domestic sales; reverse-charge and exit obligations are below.

For 2026 this Guide applies L. 190/2014 art. 1, commi 54–89, with the amendments identified below. Income year 2026 remains the case year; the return is filed later. Historical notes identify D.Lgs. 117/2026 and a 2027 recodification, but this Guide does not establish its operative wording, future figures or final filing rules. Those 2027 outcomes are nonusable. Check this point with one of our partner accountants.

**Unverified operational outcomes.** The statutory eligibility and income computation below remain a calculation method. The ordinary XML/stamp-duty implementation, INPS operational application/payment instructions and the specified exit-invoice timing remain unproven here and are nonusable. The old amounts/templates are preserved for traceability, not certified execution instructions. Check this point with one of our partner accountants.

Related skills, not repeated here:
- `it-income-tax`: the regime ordinario for the self-employed, and what happens when this regime does not apply.
- `it-irpef-employees`: employment and pension income, which a forfettario may also have and which is taxed under IRPEF.
- `it-inps-contributions`: gestione separata rates and bases.
- `it-inps-artigiani-commercianti`: artigiani and commercianti rates, the minimale, the fixed instalments and how the 35% cut is worked out.
- `it-estimated-tax`: the acconti method and the F24 codes for the substitute tax.
- `italy-vat-return`: the regime ordinario VAT return, for the year after leaving.
- `italy-einvoice`: the FatturaPA file, SdI routing and stamp duty mechanics.

## Who this applies to

**In scope.** Individuals (persone fisiche) who run a business (impresa), including artigiani and commercianti, or practise an art or profession (lavoro autonomo). The regime is "natural": someone already in business who meets the conditions applies it without any election. Someone starting out says in the start-of-activity form (modello AA9/12) that they expect to meet the conditions. Leaving that out does not block the regime but carries a penalty of EUR 250 to 2,000 (Agenzia, "Modalita di accesso al regime").

**Access-form hold.** The AA9/12 omission/opt-out EUR 250–2,000 statements retained above and in the tables have no recovered exact competent quotation here; their penalty outcome is nonusable. Check this point with one of our partner accountants.

**Entry conditions, tested on the PREVIOUS year (comma 54).** Both must hold:
1. Revenue or fees, annualised, not above EUR 85,000. With several ATECO codes, add them all together (comma 55(b)). Count on the regime used that year: cash basis for professionals, accrual for an ordinary business (Redditi PF 2026, Fascicolo 3, Quadro LM, citing Circolare 32/E of 5 December 2023).
2. Gross spending on employees, collaborators and accessory work not above EUR 20,000.

**Prior-regime recognition source hold.** The exact cash/accrual and annualisation conditions for measuring a prior ordinary-regime year have not been established here. An actual transition-eligibility result depending on that recognition method is nonusable until those conditions are established. Check this point with one of our partner accountants.

**Exclusions (comma 57).** The regime is closed to:
- (a) people using a special VAT regime or another flat-rate method of computing income;
- (b) non-residents, except residents of an EU or EEA state with adequate information exchange who earn at least 75% of their total income in Italy. For VAT, do not infer treatment from income-tax residence eligibility; the EU SME franchise and establishment conditions require their own verification. That cross-border VAT outcome is nonusable here. Check this point with one of our partner accountants.;
- (c) people who sell, only or mainly, buildings, building land or new means of transport;
- (d) people who at the same time hold a stake in a partnership, professional association or family business, or who control, directly or indirectly, an S.r.l. or an associazione in partecipazione whose activity is directly or indirectly linked to their own. A partnership stake must be disposed of by the end of the previous year. The S.r.l. test is run in the year itself and, if failed, ends the regime from the next year (Fascicolo 3, citing Circolare 9/E of 10 April 2019);
- (d-bis) people who work mainly for a current employer, or one from the two previous tax years, or for parties linked to that employer. This does not apply to someone starting after the compulsory professional traineeship (pratica). Prevalence is tested at the end of each year and bites the next year;
- (d-ter) people whose employment and similar income (TUIR arts. 49 and 50) in the previous year was above EUR 30,000. For the regime years 2025 and 2026 the limit is EUR 35,000 (L. 207/2024, art. 1, c. 12, as amended by L. 199/2025, art. 1, c. 27). "2025 and 2026" are the years the regime is applied, not the years tested: the law raises the comma 57(d-ter) limit for those years, and the Redditi PF 2026 instructions (Fascicolo 3, Quadro LM, for 2025 income) apply EUR 35,000 to someone entering the regime in 2025, which tests 2024 income. So for 2026, employment income received in 2025 must not exceed EUR 35,000. For 2027, the EUR 30,000 limit applies to 2026 employment income unless a new law raises it. The test does not apply if the job ended. The Agenzia adds that it still applies if, in the year the job ended, the person had pension income or income from another job (Agenzia, "Che cos'e").

**Mixed-contract exception.** INPS Circolare 14/2026 identifies L. 203/2024 art. 17 as an amendment to the exclusion conditions. The mixed-contract exception has not been established here; do not automatically apply the ordinary recent-employer exclusion to an unverified mixed-contract case. Its eligibility outcome is nonusable. Check this point with one of our partner accountants.

**Specific exclusion-timing hold.** The original partnership-disposal/S.r.l./employer-prevalence timing and ceased-job/pension/new-job guidance above requires its precise operative conditions. Do not treat those unestablished administrative interpretations as usable eligibility outcomes; the statutory comma 57 exclusions still apply. Check this point with one of our partner accountants.

**When the regime stops (comma 71).**
- A condition in comma 54 fails, or an exclusion in comma 57 applies: the regime ends from the FOLLOWING year.
- Receipts in the year go above EUR 100,000: the regime ends in the SAME year. See "Leaving the regime" below.

**Opting out.** A forfettario may choose ordinary IRPEF and VAT instead. The choice binds for at least three years (comma 70) and is shown in the annual VAT return.

**Not in scope.** Companies, partnerships and professional associations (see `it-ires-corporate-tax`, `it-irap`).

## Rates, bands and thresholds

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| Entry: previous-year revenue or fees, annualised, all ATECO codes together | not above EUR 85,000 | 2026 | L. 190/2014 art. 1 c. 54(a), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| Entry: previous-year gross staff and collaborator costs | not above EUR 20,000 | 2026 | c. 54(b), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| Same-year exit: receipts in the year above | EUR 100,000 | 2026 | c. 71, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| Exclusion: previous-year employment income above (standing figure) | EUR 30,000 | standing | c. 57(d-ter), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| The same limit, regime years 2025 and 2026 (tested on 2024 and 2025 employment income) | EUR 35,000 | 2025, 2026 | L. 207/2024 art. 1 c. 12, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1 ; extended to 2026 by L. 199/2025 art. 1 c. 27, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-12-30;199~art1 |
| Non-resident EU/EEA: share of total income earned in Italy | at least 75% | 2026 | c. 57(b), L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| Substitute tax (replaces IRPEF, regional and municipal surcharges, IRAP) | 15% | 2026 | c. 64, L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| Start-up rate, year activity starts and the next four | 5% | 2026 | c. 65, L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| INPS cut for artigiani and commercianti who opt in | 35% off the contributions due | 2026 | c. 77, L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| 2025 new-business starter seeking the INPS cut for 2026; continuing beneficiaries distinguished below | 28 February 2026; no blanket annual renewal | 2026 | c. 83, L. 190/2014: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 |
| Stamp duty on an invoice without VAT above EUR 77.47 | EUR 2 per invoice | 2026 | Agenzia, stamp duty on e-invoices (June 2026), https://www.agenziaentrate.gov.it/portale/documents/d/guest/l-imposta_di_bollo_sulle_fatture_elettronichegiugno2026 |
| Penalty: start-up form silent on the regime, or opt-out not shown in the VAT return | EUR 250 to 2,000 | 2026 | Agenzia, https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/modalita-di-accesso-al-regime |

**Coefficienti di redditivita (L. 190/2014 allegato 4, as replaced by L. 145/2018 allegato 2).** Taxable income = receipts times the coefficient of the activity's ATECO 2007 group.

| No. | Sector group | ATECO 2007 codes | Coefficient | Source |
|---|---|---|---|---|
| 1 | Food and beverage manufacturing | 10-11 | 40% | https://www.agenziaentrate.gov.it/portale/documents/20143/241208/allegato+4.pdf/d69be7fc-b18a-3c73-bd2e-b0f3c1970218 |
| 2 | Wholesale and retail trade | 45; 46.2 to 46.9; 47.1 to 47.7; 47.9 | 40% | same |
| 3 | Street trade in food and drink | 47.81 | 40% | same |
| 4 | Street trade in other goods | 47.82-47.89 | 54% | same |
| 5 | Construction and real estate | 41-42-43; 68 | 86% | same |
| 6 | Trade intermediaries (agents) | 46.1 | 62% | same |
| 7 | Accommodation and food service | 55-56 | 40% | same |
| 8 | Professional, scientific, technical, health, education, financial and insurance services | 64-65-66; 69-70-71-72-73-74-75; 85; 86-87-88 | 78% | same |
| 9 | Other economic activities | 01-02-03; 05-06-07-08-09; 12 to 33; 35; 36-37-38-39; 49-50-51-52-53; 58-59-60-61-62-63; 77-78-79-80-81-82; 84; 90-91-92-93; 94-95-96; 97-98; 99 | 67% | same |

Source: the Gazzetta Ufficiale page of L. 145/2018 allegato 2, published by the Agenzia (https://www.agenziaentrate.gov.it/portale/documents/20143/241208/allegato+4.pdf/d69be7fc-b18a-3c73-bd2e-b0f3c1970218), and the same table in the Redditi PF 2026 instructions, Fascicolo 3, Quadro LM.

**ATECO 2025.** Under D.Lgs. 81/2025 art. 1, until new coefficients based on ATECO 2025 are approved, income is computed with the allegato 4 coefficient for the activity's ATECO 2007 code (D.Lgs. 81/2025, art. 1, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-06-12;81~art1!vig=2026-10-22). Quadro LM asks for both: the ATECO 2025 code in LM21 column 4, and the ATECO 2007 code and its coefficient in LM22 columns 1 and 2. To match a 2025 code to its 2007 code, the Agenzia points to ISTAT's conversion page.

## The taxable base

**Receipts, cash basis.** Revenue and fees count when received, for businesses as well as professionals (Fascicolo 3, Quadro LM). Costs are not deducted: the coefficient stands in for them.

**Computation (comma 64).** The LM row numbers retained below are historical PF 2026 references for 2025 income, not certified PF 2027 fields for this Guide’s 2026 income. Actual 2026-income return fields, module allocation and credit boxes remain nonusable until the final instructions are established. Check this point with one of our partner accountants.

**Statutory computation, with the historical row crosswalk:**
1. For each sector group: receipts x coefficient (LM22 to LM27, column 5). Activities in one group share one row, under the main activity's code. Activities in different groups each get their own row.
2. Gross income = the sum of the rows (LM34, column 3).
3. Less compulsory social contributions PAID in the year (LM35). This includes contributions paid for dependent family helpers in an impresa familiare, and for other family helpers where the owner did not recharge them. Any excess over the forfettario income is deducted from total IRPEF income under TUIR art. 10 (LM49).
4. Net income (LM36).
5. Less losses brought forward from before the regime, under the ordinary TUIR rules (comma 68; LM37).
6. Income subject to substitute tax (LM38) x 15% or 5% = substitute tax (LM39).
7. Reconcile only credits, withholding and acconti actually available and evidenced for the applicable return; the historical LM40/LM41/LM45/LM46/LM47 references do not establish eligibility or a refundable amount. An unestablished credit, consorzio withholding or final-box result is nonusable. Check this point with one of our partner accountants.

**Special receipts.** Copyright fees linked to the activity go in column 4 and count at 75%, or 60% if the person is under 35 (Fascicolo 3, citing TUIR art. 54-octies). Maternity allowances count in the base but not toward the EUR 85,000 and EUR 100,000 limits (code 1 in column 7). Amateur sports fees are tax-free up to EUR 15,000 but count in full toward the limits (code 2).

**Special-receipt hold.** The copyright 75%/60%, maternity and sports EUR 15,000 positions and their threshold treatment above are historical notes, not usable filing positions here until their operative conditions and applicable form are established. Check this point with one of our partner accountants.

**Property.** Classification of property income and its connection with an activity must be established separately. The former blanket statement that every property owned by a forfettario is outside the regime is not a usable classification. A property outcome is nonusable here until its conditions are established. Check this point with one of our partner accountants.

**Forfettario income still counts** wherever another rule depends on income, for deductions, credits or benefits, including non-tax benefits (comma 75).

**Other income** (salary, rent, investments) needs its own applicable ordinary or substitute-tax treatment; it is not automatically included in the business/professional forfettario base. See `it-irpef-employees`.

**The 5% start-up rate (comma 65).** It applies for the tax year the activity starts and the four after it, if:
- (a) the person did not carry on an artistic, professional or business activity, alone, in a partnership or in a family business, in the three years before starting;
- (b) the new activity is in no way a mere continuation of earlier employment or self-employment. A compulsory professional traineeship does not count;
- (c) if the person takes over someone else's business, that business's receipts in the previous year were not above EUR 85,000.

The historical PF 2026 crosswalk records LM21 column 3; it is not a certified PF 2027 field. If one year's income has to be split between a "new" activity at 5% and a second activity at 15%, Quadro LM is filled in twice (two modules).

**INPS for artigiani and commercianti (commi 76 to 84).** The statutory 35% option is established below. The minimale/maternity allocation and reduced-scheme payment amounts remain unverified and nonusable here; do not infer a full pension-year credit from the 35% label. Check this point with one of our partner accountants.

 Forfettari who run a business may ask INPS to compute the artigiani or commercianti contributions on the forfettario income, cut by 35% (comma 77). For 2026, beneficiaries already in the fiscal and contribution regime in 2025 continue if the 2026 tax conditions remain and they have not expressly renounced it. A 2025 new-business starter seeking the benefit for 2026 must apply by 28 February 2026. A 2026 starter must communicate promptly after the registration decision. There is no blanket annual reapplication requirement (INPS Circolare 14/2026, section 8). A late application can take effect only from the following year with a renewed timely declaration and continued eligibility (comma 83). The cut ends from the year after the regime ends, and once someone is back on the ordinary INPS regime they can never use the cut again (comma 82). The cut does not apply to professionals in the gestione separata. Contribution rates, the minimum income base and worked figures for the cut are in `it-inps-artigiani-commercianti`.

**VAT (commi 58 to 60).** A forfettario charges no VAT on domestic sales, deducts no input VAT, keeps no VAT registers and files no annual VAT return. They still number and keep purchase invoices and customs documents. For purchases of goods or services subject to reverse charge under DPR 633/1972 article 17, including intra-EU purchases, comma 58(e-bis) specifically requires payment by the **16th of the second month after each calendar quarter**. Paragraph 60 retains the duty to issue/integrate the invoice and its general following-month deadline for debtor operations; do not replace the specific reverse-charge-purchase deadline with that general sentence. Classify other debtor operations under their applicable rule. The original note says a simplified invoice may be issued whatever the amount (comma 59); the current operational scope of this extension has not been established here and is included in the invoice source hold. The authority's quarterly guidance matches comma 58(e-bis). Source: [Law 190/2014 art.1(58)(e-bis), (59) and (60), current text read 29 October 2026](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-29).

**Invoice wording — source hold.** The original template below (RF19, N2.2, causali and BolloVirtuale) is retained for traceability, but its actual XML/wording/stamp-duty output is nonusable pending the competent instructions. It is not a verified invoice generator. Check this point with one of our partner accountants.

Historical template:
- Tax regime field: "Regime forfettario (art.1, c.54-89, L. 190/2014)" (RF19).
- Each line: VAT rate "0%", nature "Non soggette - altri casi" (N2.2).
- Causale: "Operazione effettuata in regime forfettario ai sensi dell'articolo 1, commi da 54 a 89, della Legge n. 190/2014 e successive modificazioni".
- A professional adds a second causale: "Operazione non soggetta a ritenuta alla fonte a titolo di acconto ai sensi dell'articolo 1, comma 67, Legge n. 190 del 2014 e successive modificazioni". Clients do not withhold tax from forfettario fees (comma 67).
- For an invoice over EUR 77.47 without VAT, add EUR 2 stamp duty (BolloVirtuale "SI"), included in the invoice total.

**E-invoicing.** The general forfettario exemption was removed, with extension from 1 January 2024 to the remaining taxpayers. This is not a command to send every healthcare invoice through SdI: D.L. 119/2018 art. 10-bis, as amended by D.Lgs. 81/2025 art. 2, bars electronic invoicing under D.Lgs. 127/2015 art. 1(3) for specified Sistema tessera sanitaria invoices. Establish the healthcare document’s applicable rule first. Those with 2021 receipts above EUR 25,000 had to start on 1 July 2022 (D.L. 36/2022, art. 18(3)). File format, routing and the quarterly stamp-duty payment are in `italy-einvoice`. The Agenzia's "Semplificazioni e adempimenti" page still contains an older line saying forfettari need not e-invoice. The law and the same page's own list of duties say they must.

**No bookkeeping, no withholding.** Forfettari keep no accounting books (comma 69) and the original text records an ISA reliability-index exemption. That index-duty interpretation is included in the unverified operational scope here and is nonusable until established; it must not be confused with the separate ISA-linked advance-payment population. They do not act as withholding agents, except on employee pay (D.P.R. 600/1973 arts. 23 and 24). They report in the return, in Quadro RS, the payees from whom they withheld nothing.

## Deadlines and filing

| What | When | Source |
|---|---|---|
| Return: Modello Redditi PF, Quadro LM section III (plus RS information, and RR for INPS), filed online | 15 April to 31 October of the year after (historical statutory window only; final 2026-income/PF 2027 deadline is nonusable here) | D.P.R. 322/1998 art. 2(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1998-07-22;322~art2!vig=2026-10-22 |
| Balance (saldo) for 2026 and first acconto for 2027 | Historical IRPEF pattern: 30 June, or within the next 30 days with a 0.40% surcharge; actual 2027 dates not certified | Agenzia, "Come si paga l'Irpef", https://www.agenziaentrate.gov.it/portale/come-si-paga-l-irpef ; comma 64 applies the IRPEF payment rules |
| Acconti: apply the actual ISA-linked population rule, not the forfettario label alone | The qualifying population pays 50%/50%; its first-instalment ceiling EUR 103 means total not above EUR 206 is single November payment. Otherwise the general split is 40%/60% | same Agenzia page |
| Acconto base | 100% of the previous year's tax, or of the lower tax expected | same Agenzia page |
| INPS artigiani and commercianti contributions under the cut | contribution on the minimale (cut by 35%) and maternity on the four fixed INPS dates; the part above the minimale with the income tax balance and acconti | comma 79; INPS Circolare 35/2016; see `it-inps-artigiani-commercianti` |
| New application for the INPS cut, distinguished from continuation | 28 February 2026 for the specified 2025 starters; 2026 starters communicate promptly after registration | comma 83 |
| Payment channel | F24 | Agenzia payment page |

The forecast method, the minimum below which no acconto is due, the instalment plan and the F24 tax codes for the substitute tax are in `it-estimated-tax`. Do not repeat them from memory.

**2027 caveat.** The final PF 2027 fields and filing/payment rules for 2026 income have not been established here. Do not treat 31 October 2027 as a final filing deadline: it is a Sunday; the applicable extension and new-code rules need their actual source. The historical 30 June/30 November payment pattern is not a certified 2027 schedule. These actual filing/payment outputs and 2027 regime figures are nonusable. Check this point with one of our partner accountants.

## Penalties and interest

The base sanctions below describe the pre-2027 rules for violations from 1 September 2024; they are not final penalties for a return due in 2027. Applicable reductions, aggravations and corrective-return conditions must be applied before giving a bill. Unverified later-code outcomes are nonusable. Check this point with one of our partner accountants.

| Breach | Penalty | Source |
|---|---|---|
| Return not filed | 120% ("centoventi per cento", in words on the page) of the tax due, minimum EUR 250; EUR 250 to 1,000 if no tax is due | D.Lgs. 471/1997 art. 1(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art1!vig=2026-10-22 |
| Income or tax understated | 70% of the extra tax, minimum EUR 150 | D.Lgs. 471/1997 art. 1(2), same URL |
| Tax paid late or not paid | 25% of the unpaid amount; halved if paid within 90 days; within 15 days, a further cut of one fifteenth per day of delay | D.Lgs. 471/1997 art. 13(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-10-22 |
| False statement of the comma 54, 57 or 65 conditions, where the income assessed is more than 10% above the income declared | the minimum and maximum penalties of D.Lgs. 471/1997 go up by 10% | L. 190/2014 art. 1 c. 74 |
| Final assessment establishes failure of a comma 54 condition or a comma 57 exclusion | the regime ends from the year after; failure of a 5% condition alone does not establish this separate regime-exit trigger | c. 74 |
| Start-up form silent on the regime; opt-out not shown in the VAT return | EUR 250 to 2,000 | Agenzia, "Modalita di accesso al regime" |

**Conditions before using the base sanctions.** Under the pre-2027 rules, an omitted return filed after 90 days but within the assessment term and before formal knowledge of controls has the special 75% rule; it is not the ordinary 120% case and the over-90-day omission reduction is unavailable. For inaccuracy, fraud increases the base from one-half to double; specified no-fraud small differences (both below 3% and EUR 30,000) or qualifying timing errors reduce it by one-third. A qualifying pre-control integrative return uses 50%, or EUR 150 without tax; no Treasury loss has its separate EUR 250 rule. Actual eligibility for these alternatives must be established, not inferred from a bank date.

Interest on late payment and voluntary correction (ravvedimento operoso) follow the general rules. They are not set out here.

No shorter assessment period. Comma 74 used to cut the Agenzia's assessment period by one year for a forfettario whose receipts were all e-invoiced. D.Lgs. 148/2026, art. 21(1), removed that sentence with effect from tax year 2026, so 2026 income has the ordinary assessment period. The Agenzia's "Semplificazioni e adempimenti" page still describes the old reduction; the law governs.

## Cross-border points

- **Non-residents.** Only EU or EEA residents who earn at least 75% of their total income in Italy can use the regime (comma 57(b)). The EU SME franchise and actual establishment conditions require separate verification; no automatic VAT result follows from this income-tax exception. The unverified VAT outcome is nonusable. Check this point with one of our partner accountants.
- **Selling abroad.** Intra-EU supplies of goods follow D.L. 331/1993 art. 41(2-bis). Services to or from non-residents follow D.P.R. 633/1972 arts. 7-ter and following. Imports and exports follow the general rules, but a forfettario cannot buy VAT-free as a habitual exporter (comma 58). Reverse-charge VAT on purchases covered by comma 58(e-bis), including intra-EU purchases, is self-charged and paid by the 16th of the second month after each calendar quarter. The general comma 60 following-month sentence does not replace that specific rule. Cross-border invoice data go to the SdI (`italy-einvoice`).
- **Moving to Italy.** Someone using the impatriati regime must check whether it can be combined with the forfettario before choosing: see `it-impatriati`. This combination is nonusable here until its conditions are established. Check this point with one of our partner accountants.
- **Foreign tax credits.** A historic LM40 reference does not establish an entitlement to credit foreign tax against substitute tax. This special outcome is nonusable until its actual statutory and return conditions are established. Check this point with one of our partner accountants. Treaty points remain in `it-cross-border`.

## Leaving the regime

**Over EUR 85,000 but not over EUR 100,000 in 2026.** The 2026 income stays under the forfettario. The regime ordinario applies from 1 January 2027.

**Over EUR 100,000 during 2026** (comma 71; Agenzia, "Conseguenze della fuoriuscita"; Circolare 32/E of 5 December 2023, cited in Fascicolo 3):
- **VAT** is due from the invoice whose payment takes receipts over EUR 100,000, and on every invoice after it. If that invoice was issued earlier without VAT, the seller adds the VAT with a debit note. Invoices issued without VAT before that payment are not corrected. VAT registers start from that point.
- **Income tax** is computed under the regime ordinario for the WHOLE year, from 1 January. Ordinary records must be set up. The year's income is taxed under progressive IRPEF and the surcharges (`it-income-tax`).
- **Withholding.** For a professional, the client withholds tax from the fee whose payment crosses the limit and from later fees, not from earlier ones. The professional becomes a withholding agent on payments made after crossing.

**After leaving, or in the first ordinary year:**
- Receipts already taxed under the forfettario are not taxed again, and income that was not yet taxed is caught later (comma 72). Costs incurred during the regime are not deductible later.
- Input VAT on stock, unused services and capital goods (5 years; 10 for buildings) is adjusted in one go in the first ordinary VAT return (comma 61; Agenzia, "Conseguenze della fuoriuscita").
- The INPS cut for artigiani and commercianti is lost for good (comma 82).
- If they opted out, they stay in the ordinary regime for at least three years (comma 70).

**VAT-adjustment source hold.** The exact stock, unused-service, capital-good and five-/ten-year adjustment conditions have not been established here. The original transition reference is preserved, but an actual VAT adjustment amount or entitlement is nonusable. Check this point with one of our partner accountants.

## Worked examples

### Example 1: freelance consultant at 15%

Giulia is a management consultant (ATECO 70.22, group 8, coefficient 78%), resident in Italy and in her eighth year of activity, so the 5% rate is over. In 2025 her fees were EUR 58,000, she had no employment income and no staff. She meets the entry test for 2026.

In 2026 she receives EUR 60,000 in fees. She pays EUR 9,000 into the INPS gestione separata during 2026 (her 2025 balance and 2026 acconti). Fees x 78% = EUR 46,800. Less the EUR 9,000 contributions = EUR 37,800. Substitute tax at 15% = EUR 5,670. No IRPEF, no surcharges, no IRAP, no VAT. Her clients withheld nothing, so all EUR 5,670 is paid through the return, less any acconti already paid for 2026. The original 2027 advance worksheet assumes the historical 100% base and a qualifying 50%/50% ISA-linked population: EUR 5,670 gives two amounts of EUR 2,835. The financial inputs do not establish that population. Under the general 40%/60% pattern the same base gives EUR 2,268 and EUR 3,402. Her actual 2027 instalments and the originally stated 30 June/30 November dates are nonusable until the population and 2027 rules are established. Check this point with one of our partner accountants.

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

Marco started as a freelance software developer (ATECO 62.01, group 9, coefficient 67%) in March 2024, with no activity in the three years before and no link to a former employer. 2026 is his third year, so he would pay 5%. His 2025 fees were EUR 80,000, so he entered 2026 in the regime.

In 2026 he receives EUR 96,000 by 30 September. On 20 October he is paid EUR 9,000 on an invoice issued in September without VAT. That takes him to EUR 105,000. In November and December he invoices and is paid a further EUR 6,000. Total 2026 receipts are EUR 111,000. He paid EUR 14,000 to the gestione separata in 2026, and his actual deductible business costs were EUR 12,000.

**Example 2 VAT source hold.** The original EUR 3,300 worksheet below preserves the EUR 9,000 September-invoice/October-payment and EUR 6,000 later-receipts facts. The specific debit-note timing, treatment of earlier invoices, withholding transition, input-VAT recovery and ordinary IRAP exclusion on this exit have not been independently established from the cited guidance here. Their actual invoice/payment outputs are nonusable; the numeric block alone does not settle them. Check this point with one of our partner accountants.

**What changes (income-tax method and original conditional VAT worksheet):**
1. **VAT.** He issues a debit note adding VAT at 22% on the EUR 9,000 invoice, charges VAT on the EUR 6,000 that follows, and opens VAT registers. Output VAT = EUR 3,300. He now recovers input VAT on costs from that point; this example leaves input VAT aside.
2. **Income tax.** The whole of 2026 moves to the regime ordinario. His professional income is EUR 111,000 received less EUR 12,000 costs = EUR 99,000. Less the EUR 14,000 INPS (TUIR art. 10) = EUR 85,000 taxable. Gross IRPEF at the 2026 bands (23% to EUR 28,000, 33% to EUR 50,000, 43% above) = EUR 28,750. His income is above EUR 50,000, so the self-employed detrazione in TUIR art. 13(5) is nil. Regional and municipal surcharges come on top (`it-income-tax`). As an individual he owes no IRAP (`it-irap`).
3. **Compared with staying in.** Had he stayed in the regime, the tax would have been (111,000 x 67% - 14,000) x 5% = EUR 3,018.50. Crossing EUR 100,000 costs him the start-up rate for the whole year, not only on the receipts above the limit.
4. **2027.** He is in the regime ordinario. His 2026 receipts are above EUR 85,000, so the 2026-law previous-year test would bar return in 2027. Actual 2027/2028 eligibility under the new code remains nonusable here until its applicable conditions are established. Check this point with one of our partner accountants.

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

IRPEF bands: TUIR art. 11(1) as amended by L. 199/2025 (https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-10-22). Detrazione: TUIR art. 13(5) (https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art13!vig=2026-10-22). The 22% VAT rate is the standard rate. Check the rate for the actual service in `italy-vat-return`.

## Ask the client first

Use the existing records first; ask only for facts that are missing.

1. What were your revenue or fees in 2025 (annualised if you started mid-year), all activities together, and how much have you received so far in 2026? (Entry test, the EUR 85,000 and EUR 100,000 limits.)
2. Which activities do you carry on, under which ATECO codes? (Coefficient group; several rows if the groups differ.)
3. Did you have a salary or pension in 2025, how much, and has that job ended? Is most of your work for a current or recent employer? (Exclusions d-bis and d-ter.)
4. Do you hold any stake in a partnership, professional association or family business, or control an S.r.l.? (Exclusion d.)
5. When did you start, and did you do any self-employed or business work in the three years before? Is this a continuation of a former job? (5% rate.)
6. Are you a business enrolled with INPS as artigiano or commerciante, and have you applied for the 35% cut? How much INPS did you actually pay in 2026? (Deduction and contributions.)

## Sources

| Source | URL | Read on |
|---|---|---|
| L. 190/2014, art. 1, commi 54-89, as in force 22 October 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-22 | 2026-10-22 |
| L. 190/2014, art. 1, as in force 2 January 2027 (commi 54-89 repealed by D.Lgs. 117/2026) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2027-01-02 | 2026-10-22 |
| L. 207/2024, art. 1, c. 12 (EUR 35,000 employment-income limit) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1 | 2026-10-22 |
| L. 199/2025, art. 1, c. 27 (extends to 2026 the employment-income limit of L. 207/2024 art. 1 c. 12) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-12-30;199~art1 | 2026-10-22 |
| D.Lgs. 81/2025, art. 1 (ATECO 2007 coefficients continue) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-06-12;81~art1!vig=2026-10-22 | 2026-10-22 |
| D.Lgs. 117/2026, index (Capo XXI "Regime forfetario", from art. 232) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-06-19;117 | 2026-10-22 |
| L. 145/2018 allegato 2 (coefficient table), Agenzia copy | https://www.agenziaentrate.gov.it/portale/documents/20143/241208/allegato+4.pdf/d69be7fc-b18a-3c73-bd2e-b0f3c1970218 | 2026-10-22 |
| Agenzia, Redditi PF 2026 instructions, Fascicolo 3 (Quadro LM), updated 13 May 2026 | https://www.agenziaentrate.gov.it/portale/documents/d/guest/pf3_istruzioni_2026_agg-13-05-2026 | 2026-10-22 |
| Agenzia, Regime forfetario: Che cos'e (updated 21 July 2026) | https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/infogen-regime-forfetario-le-regole-2020- | 2026-10-22 |
| Agenzia, Modalita di accesso al regime | https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/modalita-di-accesso-al-regime | 2026-10-22 |
| Agenzia, Semplificazioni e adempimenti | https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/semplificazioni-e-adempimenti | 2026-10-22 |
| Agenzia, Conseguenze della fuoriuscita | https://www.agenziaentrate.gov.it/portale/conseguenze-della-fuoriuscita | 2026-10-22 |
| Agenzia, Fattura elettronica per i forfettari | https://www.agenziaentrate.gov.it/portale/fattura-elettronica-per-i-forfettari | 2026-10-22 |
| Agenzia, stamp duty on e-invoices (June 2026) | https://www.agenziaentrate.gov.it/portale/documents/d/guest/l-imposta_di_bollo_sulle_fatture_elettronichegiugno2026 | 2026-10-22 |
| D.Lgs. 148/2026, art. 21 (removes the one-year cut to the assessment period from tax year 2026) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-08-07;148~art21 | 2026-10-22 |
| D.L. 36/2022, art. 18 (e-invoicing for forfettari) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2022-04-30;36~art18!vig=2026-10-22 | 2026-10-22 |
| Agenzia, Come si paga l'Irpef (updated 12 March 2026) | https://www.agenziaentrate.gov.it/portale/come-si-paga-l-irpef | 2026-10-22 |
| D.P.R. 322/1998, art. 2 (filing dates) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1998-07-22;322~art2!vig=2026-10-22 | 2026-10-22 |
| D.Lgs. 471/1997, art. 1 (return penalties) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art1!vig=2026-10-22 | 2026-10-22 |
| D.Lgs. 471/1997, art. 13 (late payment) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-10-22 | 2026-10-22 |
| TUIR, D.P.R. 917/1986, art. 11 (2026 IRPEF bands) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-10-22 | 2026-10-22 |
| TUIR, art. 13 (detrazioni) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art13!vig=2026-10-22 | 2026-10-22 |
| Agenzia, IRPEF rates (updated 13 January 2026; 2026 middle rate in its note) | https://www.agenziaentrate.gov.it/portale/imposta-sul-reddito-delle-persone-fisiche-irpef-/aliquote-e-calcolo-dell-irpef | 2026-10-22 |
| INPS Circolare n. 35 of 19 February 2016 (forfettari: 35% cut on the minimale and above, maternity on the fixed dates) | https://www.inps.it/bussola/VisualizzaDoc.aspx?sVirtualURL=%2FCircolari%2FCircolare+numero+35+del+19-02-2016.htm | 2026-10-23 |
| Law190/2014 art.1(58)(e-bis), (59)–(60), reverse-charge purchases and debtor-operation duties | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-10-29 | 2026-10-29 |

| Official GU annotation of Law 190/2014 commi 54–89 (historical statutory baseline, read only relevant paragraphs; later amendments and reused 27 November evidence control) | https://www.gazzettaufficiale.it/eli/gu/2024/02/21/43/sg/pdf | 2026-12-01 |
| D.Lgs. 81/2025 art. 1 / annex 4 and art. 6 / healthcare art. 2, actual operative amendment and referenced text | https://www.gazzettaufficiale.it/do/gazzetta/downloadPdf?dataPubblicazioneGazzetta=20250612&edizione=0&estensione=pdf&home=true&numeroGazzetta=134&numeroSupplemento=0&progressivo=0&tipoSerie=SG&tipoSupplemento=GU | 2026-12-01 |
| D.Lgs. 148/2026 art. 21, assessment-period reduction removed from 2026 | https://www.gazzettaufficiale.it/eli/gu/2026/08/11/185/so/30/sg/pdf | 2026-12-01 |
| D.L. 36/2022 art. 18(2)–(3), general e-invoicing extension | https://www.gazzettaufficiale.it/eli/gu/2022/04/30/100/sg/pdf | 2026-12-01 |

| INPS Circolare 14/2026, section 8: continuation, new application and renunciation | https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/02/Circolare_15162/Allegati/16561_Circolare-numero-14-del-09-02-2026.pdf | 2026-12-01 |

Not yet confirmed: (1) no Agenzia circular or FAQ read states in terms which employment-income year the EUR 35,000 limit tests; the reading above rests on the law text and the Fascicolo 3 instructions; (2) the text of D.Lgs. 117/2026 Capo XXI (Normattiva did not return the article text), so whether the 2027 regime keeps the same figures; (3) the 2027 filing and payment dates under the new consolidated codes; (4) whether the impatriati regime can be combined with the forfettario. In addition, the operational source holds and specific nonusable outcomes above remain unresolved; none is silently marked verified.
