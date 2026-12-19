---
name: germany-income-tax
description: "Use this skill to turn a German self-employed person's year of bank transactions into profit (Anlage EÜR) and the 2026 income tax, for a Freiberufler (Anlage S) or a sole trader (Anlage G) resident in Germany. Tax year 2026, with separately labelled historical 2025 cases. Covers sorting receipts and costs, the § 4(5) EStG limits (entertainment 70%, gifts EUR 50, home office EUR 6 a day up to EUR 1,260), cars, low-value assets (EUR 800), depreciation, § 7g, the § 19 UStG small-business limits (EUR 25,000 / 100,000), the 2026 tariff, solidarity surcharge, church tax, the § 35 trade tax credit, prepayments, deadlines and penalties. Trigger on: Einkommensteuer Selbständige, Anlage EÜR, Betriebsausgaben, Bewirtung, Arbeitszimmer, GWG, Vorauszahlungen, Gewerbesteuer Anrechnung, Freiberufler tax. Out of scope: employees (de-employee-income-tax), non-residents (de-non-resident-tax), trade tax computation (de-trade-tax), companies (de-corporate-tax), partnerships."
version: 3.0
jurisdiction: DE
tax_year: 2026
last_updated: 2026-11-30
category: international
depends_on:
  - income-tax-workflow-base
tier: 2
domain: income-tax
type: computation
---

# Germany: income tax for the self-employed, from bank statement to tax, tax year 2026

This Guide reconciles one self-employed person’s 2026 business records to the cash-basis profit statement (Einnahmen-Überschuss-Rechnung, EÜR) and the ordinary income-tax calculation. A bank description alone does not establish a deduction, VAT status or the final surcharge/church-tax base. Unknown inputs remain unresolved, not zero. It is for the 2026 return; the ordinary filing dates below depend on representation, demands and extensions.

See also, and do not repeat here:

- **de-einkommensteuer-freelancer**: the full method for Freiberufler and traders (EÜR or books, losses, the 30% and 25% flat expense rates for writers and teachers, 2025 figures for returns filed now).
- **de-trade-tax**: trade tax (Gewerbesteuer), add-backs, the municipal multiplier.
- **de-estimated-tax**: planning prepayments.
- **de-employee-income-tax**: wages, Werbungskosten, child allowances against Kindergeld, extraordinary burdens.
- **de-non-resident-tax**: a person who does not live in Germany but has German business income.
- **de-social-contributions**: contribution rates for the self-employed.
- **germany-bookkeeping** and **germany-vat-return**: records, asset pools and VAT returns.

## Who this applies to

- **In scope.** An individual with a residence or habitual abode in Germany, taxed on worldwide income (§ 1(1) EStG), who earns profit from self-employed work (§ 18 EStG, Anlage S) or a trade (§ 15 EStG, Anlage G), and works out profit by the cash method (§ 4(3) EStG). Single or jointly assessed with a spouse.
- **Freiberufler or trade.** Only a trade pays trade tax and gets the § 35 credit. The named professions in § 18(1) no. 1 EStG (doctors, lawyers, engineers, architects, tax advisers, journalists, translators and similar) and scientific, artistic, writing and teaching work are Freiberufler. A trade must be independent, sustainable, profit-seeking participation in general economic activity and not farming/forestry, a liberal profession or other self-employed work (§ 15(2) EStG). Professional staff require the freelancer’s own expertise, leadership and responsibility; a job title alone is insufficient. Unclear cases: refer (see de-einkommensteuer-freelancer).
- **Cash method or books.** First check duties under other laws (§ 140 AO), including commercial-law requirements, and any voluntary books/regular accounts. EÜR requires neither a statutory duty to keep books/regular accounts nor voluntary books/regular accounts (§ 4(3) EStG); it is not automatic for every Freiberufler. For commercial businesses, § 141 AO also tests turnover strictly over EUR 800,000 or trade profit strictly over EUR 80,000; the ordinary duty begins in the financial year following the authority’s notice. Succession and other special cases require separate assessment. Books are out of scope here.
- **Who must file.** Check the actual statutory filing duty and any Finanzamt demand; a nil tax estimate does not cancel a demand or loss-related filing requirement. Without wage-taxed employment income, § 56 EStDV tests the Gesamtbetrag der Einkünfte against the year’s basic allowance, with the qualifying joint-spouse conditions for the doubled amount. Business returns generally use electronic transmission, subject to the § 46(2) nos. 2–8 exception and application-based hardship relief under § 25(4); electronic EÜR has its own § 60(4) EStDV rule. Unsettled duty/exception cases are non-usable pending review. Check this point with one of our partner accountants.
- **Out of scope.** Companies (GmbH, UG): de-corporate-tax. Partnerships (GbR, OHG, KG, PartG), whose profit is fixed at partnership level. Non-residents with German business income: de-non-resident-tax. Selling or closing the business, extraordinary income (§ 34 EStG), retained profits (§ 34a EStG), foreign income and treaties.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Tariff zone 1, basic allowance (Grundfreibetrag) | Taxable income EUR 0 to 12,348: no tax | 2026 | https://www.gesetze-im-internet.de/estg/__32a.html |
| Tariff zone 2 | EUR 12,349 to 17,799: (914.51 × y + 1,400) × y, y = (x − 12,348) / 10,000 | 2026 | https://www.gesetze-im-internet.de/estg/__32a.html · [BMF 2026, tariff 34 b](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Broschueren_Bestellservice/datensammlung-zur-steuerpolitik-2026.pdf?__blob=publicationFile&channel=MSN&v=8) |
| Tariff zone 3 | EUR 17,800 to 69,878: (173.10 × z + 2,397) × z + 1,034.87, z = (x − 17,799) / 10,000 | 2026 | https://www.gesetze-im-internet.de/estg/__32a.html · [BMF 2026, tariff 34 c](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Broschueren_Bestellservice/datensammlung-zur-steuerpolitik-2026.pdf?__blob=publicationFile&channel=MSN&v=8) |
| Tariff zone 4 (42%) | EUR 69,879 to 277,825: 0.42 × x − 11,135.63 | 2026 | Same |
| Tariff zone 5 (45%) | From EUR 277,826: 0.45 × x − 19,470.38 | 2026 | Same |
| Rounding | Taxable income x and the tax are both rounded down to whole euros | 2026 | Same, § 32a(1) sentences 1 and 6 |
| Splitting (joint assessment) | Qualifying § 26/26b joint assessment: twice the tax on half joint taxable income; registered-partner rules apply, marital status alone is insufficient | 2026 | Same, § 32a(5) |
| Solidarity surcharge | 5.5% of the base. Base: the income tax recomputed with the child allowances of § 32(6) EStG in every case, even where Kindergeld was kept instead (§ 3(2) SolzG). Nothing is due while the base, less any flat-rate tax on capital income under § 32d(3) and (4) EStG, is at most EUR 20,350, or EUR 40,700 where the splitting tariff applies (§ 32a(5) and (6) EStG, which includes the widow's year). Above that, the surcharge is at most 11.9% of the amount by which that reduced base exceeds the limit. The flat-rate § 32d(3)/(4) tax always carries the full 5.5%. Fractions of a cent are dropped. The 2026 limits apply from assessment year 2026 (§ 6(27) SolzG); 2025 used EUR 19,950 / 39,900 | 2026 | https://www.gesetze-im-internet.de/solzg_1995/__3.html , https://www.gesetze-im-internet.de/solzg_1995/__4.html , https://www.gesetze-im-internet.de/solzg_1995/__6.html; https://usth.bundesfinanzministerium.de/lsth/2025/B-Anhaenge/Anhang-27/I/inhalt.html (historical 2025) · [BMF 2026, table 2.11](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Broschueren_Bestellservice/datensammlung-zur-steuerpolitik-2026.pdf?__blob=publicationFile&channel=MSN&v=8) |
| Church tax (members only) | 8% or 9% of income tax, by state. Base: the income tax recomputed with the child allowances in every case (§ 51a(2) sentence 1 EStG), with taxable income increased by the amounts tax-free under § 3 no. 40 and reduced by the amounts not deductible under § 3c(2) (partial-income method; sentence 2), and ignoring the § 35 trade tax credit (sentence 3). The rate is set by each church's resolution, not by federal law (obtain the actual year’s church/state resolution and notice); which states use 8% and which 9% is not confirmed here. Not covered: couples where only one spouse belongs or the spouses belong to different churches (tax split by income ratio, or the special Kirchgeld), the cap on church tax (Kappung) and state rounding. | 2026 | https://www.gesetze-im-internet.de/estg/__51a.html; BMF booklet "Steuern von A bis Z" (Stand January 2025): "je nach Bundesland 8 oder 9 Prozent" |
| Trade tax credit (§ 35) | 4.0 × trade tax base amount (Messbetrag), capped at the tax on trade income and at the trade tax actually payable | 2026 | https://www.gesetze-im-internet.de/estg/__35.html |
| Trade tax allowance, base rate | EUR 24,500 off trade income (rounded down to EUR 100); base rate 3.5% | 2026 | https://www.gesetze-im-internet.de/gewstg/__11.html |
| Trade tax multiplier floor | 200% for 2026; 280% from 2027 | 2026 | https://www.bundesfinanzministerium.de/Content/DE/Glossareintraege/G/gewerbesteuer.html?view=renderHelp; https://www.gesetze-im-internet.de/gewstg/__36.html (§ 36(5b) names Art. 7, not Art. 8; first applied for 2027) |
| Trade tax itself | Not a business expense | 2026 | https://www.gesetze-im-internet.de/estg/__4.html (§ 4(5b)) |
| Small business (Kleinunternehmer) | Domestic eligible entrepreneur, no effective waiver: prior-year counted turnover not over EUR 25,000 and current-year not over EUR 100,000; startup uses EUR 25,000 in the start year. The crossing receipt is taxable; check counted turnover and effective status, not EÜR receipts alone | 2026 | https://www.gesetze-im-internet.de/ustg_1980/__19.html |
| Business entertainment (Bewirtung) | 70% of reasonable, evidenced business-contact cost, with the required written/restaurant proof and separate records; input VAT is assessed separately | 2026 | https://www.gesetze-im-internet.de/estg/__4.html (§ 4(5) no. 2) |
| Gifts to non-employees | Annual per-recipient cost cliff EUR 50; separate recording required. No deduction above it; establish VAT cost measurement before applying the test | 2026 | Same, § 4(5) no. 1 |
| Home office day rate (Tagespauschale) | EUR 6 per qualifying day, max EUR 1,260 across all activities: predominantly at home and no outside first workplace visited. Permanent absence of another workplace has a statutory exception; no double claim with the room/accommodation exclusions | 2026 | Same, § 4(5) no. 6c |
| Home office room that is the centre of all work | Actual qualifying room/furnishing cost or EUR 1,260 annual option; reduce by one twelfth for each full nonqualifying month, keep separate records and do not also claim the day rate | 2026 | Same, § 4(5) no. 6b |
| Home to own premises | EUR 0.38 per full km one way, per day; cap EUR 4,500 unless a car is used. Higher evidenced public-transport costs may replace the annual distance allowance without that cap | 2026 | https://www.gesetze-im-internet.de/estg/__9.html (§ 9(1) sentence 3 no. 4), applied by § 4(5) no. 6 EStG |
| Meals on business trips | Domestic qualifying absence: EUR 28 for 24 hours; EUR 14 arrival/departure linked to an overnight, or more than 8 hours without overnight. Apply the repeated-site, interruption, provided-meal and tax-free-reimbursement restrictions below; foreign travel has separate country rates | 2026 | Same, § 9(4a), applied by § 4(5) no. 5 EStG |
| Business trips in a private car | EUR 0.30 per km, or the actual cost share | 2026 | BMF, 2026 Anlage EÜR instructions, line 72 (URL in Sources), https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Einkommensteuer/2026-09-01-anlage-EUER-2026.pdf?__blob=publicationFile&v=2 |
| Business car, private use | 1% of the statutory domestic gross list price per month for qualifying ordinary cars used more than 50% for business, or documented logbook/actual valuation; asset classification, total-cost cap and commuting adjustment must also be established | 2026 | https://www.gesetze-im-internet.de/estg/__6.html (§ 6(1) no. 4) |
| Low-value asset (GWG) | Optional immediate deduction for depreciable, movable, independently usable fixed assets: eligibility cost less contained VAT at most EUR 800; expense basis includes irrecoverable VAT. Over EUR 250 requires the register unless equivalent records appear in the books; technical dependence can exclude an item | 2026 | Same, § 6(2) |
| Pool (Sammelposten), instead | Same asset gates, eligibility cost less contained VAT over EUR 250 up to EUR 1,000; uniform annual pool election, one fifth in formation year and four following years; a disposal does not reduce the pool | 2026 | Same, § 6(2a) |
| Computer hardware and software | Defined qualifying hardware/software may use a one-year life under the BMF letter of 22 February 2022: ordinary depreciation starts at acquisition/completion, inventory records remain, and full acquisition-year deduction is tolerated. Not an automatic write-off of every electronic device | 2026 | BMF, 2026 Anlage EÜR instructions, line 34, citing the BMF letter of 22 February 2022, https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Einkommensteuer/2026-09-01-anlage-EUER-2026.pdf?__blob=publicationFile&v=2 |
| Declining balance | Optional declining balance for depreciable movable fixed assets acquired/produced 1 July 2025 to 31 December 2027: up to 3 × straight-line rate, max 30% of remaining book value; first-year month rule and method restrictions apply | 2026 | https://www.gesetze-im-internet.de/estg/__7.html (§ 7(2)) |
| Electric vehicles bought 1 July 2025 to 31 December 2027 | Eligible statutory electric vehicles in fixed assets: 75% acquisition year, then 10%, 5%, 5%, 3%, 2%; no special depreciation may have been claimed for the asset; the ordinary first-year month reduction does not apply | 2026 | Same, § 7(2a) |
| Investment deduction (§ 7g) | Up to 50% of expected eligible depreciable movable fixed-asset cost; profit before IAB/add-backs at most EUR 200,000 and a separate outstanding-IAB cap EUR 200,000 per business; electronic totals/hardship and letting or exclusive/almost-exclusive qualifying domestic use through the end of the following financial year must be established | 2026 | https://www.gesetze-im-internet.de/estg/__7g.html |
| § 7g special depreciation | Up to 40% in total over the purchase/production year and four following years for eligible movable depreciable fixed assets; prior-year profit ceiling and letting/qualifying domestic use in the acquisition and following year are conditions, with reversal on failure | 2026 | Same, § 7g(5) |
| Pension contributions | Qualifying basis-retirement contributions: 100% within the shared 2026 cap EUR 30,826 (EUR 61,652 qualifying joint assessment), with employer-share adjustments and statutory cap reductions. Product/provider/certification conditions remain; a gross transfer is not the deductible amount | 2026 | https://www.gesetze-im-internet.de/estg/__10.html (§ 10(3)); ceiling https://www.gesetze-im-internet.de/svbezgrv_2026/__4.html; contribution rate https://www.gesetze-im-internet.de/rvbeitrsbek_2026/BJNR1230A0025.html (ceil(EUR 124,800 × 24.7%) = EUR 30,826) · [BMF 2026, table 2.10](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Broschueren_Bestellservice/datensammlung-zur-steuerpolitik-2026.pdf?__blob=publicationFile&channel=MSN&v=8) |
| Health, care and other insurance | Other-insurance cap EUR 2,800, or EUR 1,900 under the statutory health-cover/subsidy gate; joint caps add individual amounts. Qualifying basic health/mandatory care can exceed it and then displace other insurance; statutory health giving sick-pay entitlement is reduced by 4%. Reconcile certificates, subsidies, refunds and payment timing | 2026 | Same, § 10(1) no. 3 and § 10(4) |
| Special expenses lump sum | EUR 36 (EUR 72 qualifying joint), only the § 10c categories including qualifying church tax/donations; higher proved covered costs replace it, while qualifying insurance is separate | 2026 | https://www.gesetze-im-internet.de/estg/__10c.html |
| Prepayments | 10 March, 10 June, 10 September, 10 December; set only if at least EUR 400 a year and EUR 100 a date | 2026 | https://www.gesetze-im-internet.de/estg/__37.html |

## The taxable base

**Step 1: profit (Anlage EÜR).** Receipts when received, costs when paid (§ 11 EStG). Apply the recurring-payment economic-year exception and asset/depreciation overrides, not bank date alone. Prepaid use rights for more than five years are spread under § 11, subject to its market-discount exception. Precise year-end due-date/timing disputes remain non-usable until resolved. Check this point with one of our partner accountants.

| On the bank statement | Treatment |
|---|---|
| Client payments, fees (Honorar), platform payouts (Stripe, PayPal) | Receipts. Normal VAT scheme: the VAT collected is also a receipt and VAT paid to the tax office an expense. Kleinunternehmer: the gross amount |
| Rent for business premises, office supplies, software, advertising, bank fees, adviser fees, chamber dues, business liability insurance | Deduct only the evidenced business cost under the applicable timing, VAT, asset and specific restriction rules; a merchant or bank label is insufficient |
| Restaurant with a client (Bewirtung) | 70% of the reasonable cost. Needs a receipt naming place, date, guests and reason, with the till receipt. Do not infer full input-VAT recovery from the entertainment percentage; validate the VAT claim separately |
| Gifts to clients | In full if the year's gifts to that person cost EUR 50 or less; above that, nothing at all. Record each recipient |
| Rent of the home, home office | Apply the day/room conditions above; no annual-cap default without qualifying days and no automatic deduction of household rent |
| Fuel, car costs | Depends on the car method; see below. No method confirmed: deduct nothing yet |
| Laptop, phone, furniture | Establish asset type, independent usability, tax cost and method first. The EUR 800 GWG and pool choices have the conditions above; a dependent printer is not automatically a GWG. Qualifying computer policy is a separate method |
| Own personal health, care and pension cover | Assess under Step 2, not as an automatic business expense. Separate staff-related payments or levies and identify what a Krankenkasse/DRV/KSK transfer actually pays |
| Income tax, surcharge, church tax, prepayments | Never a business expense (§ 12 no. 3 EStG). Qualifying church tax actually paid, net of refunds, is assessed in Step 2; the capital-tax-related exception must be checked (§ 10(1) no. 4 EStG) |
| Trade tax (Gewerbesteuer) | Never deductible (§ 4(5b) EStG). Records that call it an expense are wrong for any year since 2008 |
| Fines and penalties | German/EU administrative fines and related costs fall under § 4(5) no. 8, with its disgorgement exception; do not universalise this to every foreign fine or criminal judgment. An unresolved fine/correction case is non-usable: check this point with one of our partner accountants |
| Transfers between own accounts, loan principal, private withdrawals | Leave out of ordinary cash receipts/expenses, but record withdrawals and deposits separately. Business-loan interest is subject to § 4(4a) EStG, also under EÜR: overwithdrawals are withdrawals exceeding profit plus deposits. The statutory add-back is 6% of current plus prior overwithdrawals less prior underwithdrawals, capped at the year's interest less EUR 2,050. Profit for this test excludes the add-back itself. Interest on fixed-asset acquisition/production loans is unaffected. The complete multi-year balance and mixed-debt allocation method is not set out here; a final unresolved interest add-back is non-usable. Check this point with one of our partner accountants |
| Wages, rent received, interest, dividends | Classify the source first: private wages/rent/capital generally use their own topics, but business-attributed income must not be excluded merely because it is interest, rent or a dividend (§ 20(8), § 21(3) EStG) |
| Cash withdrawals | Ask what the cash paid for. Retain the entry, obtain evidence and mark the tax classification unresolved |

**Cars.** For a qualifying ordinary car used more than 50% for business, establish the business-asset and valuation conditions: eligible costs are recorded and private use is added back at 1% of the gross list price per month (§ 6(1) no. 4 EStG), or by logbook. A private car used for business trips: EUR 0.30 per km or the actual cost share. Home-to-premises travel uses the commuting allowance and, for a business car, the additional adjustment below. Electric and hybrid cars have special rules: refer.

**Business-car commuting adjustment, ordinary combustion car.** In addition to the separate private-use add-back, § 4(5) no. 6 EStG disallows `max(0, D − A)` for travel between home and the business premises. Under the list-price method, `D = 0.0003 × domestic list price at first registration × full one-way kilometres × calendar months`. `A` is the statutory commuting allowance: for this ordinary car case, `EUR 0.38 × full one-way kilometres × actual commuting days`, applying the § 9(1) no. 4 distance and benefit-reduction conditions. When private use is valued under § 6(1) no. 4 sentence 1 or 3, including the logbook method, use the actual documented costs of these commuting trips as `D` instead. Electric/hybrid reductions and family-home trips need their separate rules.

For a stipulated ordinary car with a EUR 40,000 list price, 20 full km, 12 months and 200 commuting days, `D = 2,880`, `A = 1,520`, and the extra nondeductible amount is EUR 1,360. With actual/logbook commuting costs of EUR 1,000 the extra amount is zero; with EUR 2,000 it is EUR 480. These are conditional arithmetic checks, separate from the private-use add-back. Before using them as tax adjustments, establish the statutory method, total vehicle costs and the BMF cost-cap interaction; the inputs alone do not prove those facts. An unresolved final car result is non-usable. Check this point with one of our partner accountants.

**Travel conditions.** The domestic meal amounts are subject to § 9(4a), incorporated by § 4(5) no. 5: the ordinary repeated-site limit is three months, restarted after an interruption of at least four weeks. Check provided meals and tax-free reimbursement before computing a deductible amount; foreign rates, double-household and unusual travel cases need their own evidence. No meal amount is established from a restaurant merchant alone.

**Asset and IAB follow-through.** Record acquisition/production, use date, cost/VAT basis, asset eligibility and method. Check the separate outstanding-IAB cap across the current and three preceding financial years. A § 7g deduction also needs the statutory later add-back, cost-basis reduction and reversal tests: unused deductions not added back by the end of the third following financial year are reversed; a purchase alone is not the completed add-back. Nonqualifying use can reverse relief. Unsettled mixed use, partnership attribution, late claims or cessation outcomes are non-usable until checked. Check this point with one of our partner accountants.

**Phone and internet.** Deduct the business share shown by records. The employee flat rate from the wage tax guidelines is not a rule for the self-employed.

**Mixed and unknown items.** Keep the transaction and supporting records; no final deduction is usable until business purpose/share, VAT and timing are established. Client confirmation supplies facts, not legal eligibility.

**Step 2: from profit to taxable income** (§ 2 EStG). Profit plus any other income = total income. Less special expenses: established qualifying pension contributions within the adjusted cap; qualifying certified basic health/mandatory care after subsidy/refund/sick-pay adjustments; other insurance only within its remaining cap; qualifying paid church tax/donations or the EUR 36 category-specific lump sum, without double counting. Less extraordinary burdens. Child allowances reduce taxable income only where the § 31 EStG comparison with Kindergeld favours them (see de-employee-income-tax); they always reduce the base for the surcharge and church tax (§ 3(2) SolzG, § 51a(2) EStG). Round down to whole euros.

**Step 3: tax.** Apply the tariff (or splitting). For a trader, subtract the § 35 credit: the lowest of 4.0 × Messbetrag, the tax that falls on qualifying positive trade income (qualifying positive trade income / all positive income × the statutorily reduced tariff tax, with the foreign-tax and other-reduction ordering in § 35), and the trade tax actually payable. Unused credit is lost. Then the surcharge on the tax after the credit, recomputed with child allowances, and church tax on the tax before the credit, also recomputed with child allowances (§ 3(2) SolzG, § 51a(2) EStG). Any flat-rate tax on capital income (§ 32d EStG) is left out of the surcharge-free test and carries 5.5% in full (§ 3(3), § 4 SolzG). Subtract prepayments paid.

**Losses.** Preserve loss amounts and years; do not automatically offset every loss against all income. The § 10d carry-back/waiver/cap/order and carry-forward rules, separate loss determinations and restricted loss categories require their actual conditions. A loss outcome not established by the applicable method is non-usable; see de-einkommensteuer-freelancer. Check this point with one of our partner accountants.

## Deadlines and filing

| Step | Rule |
|---|---|
| Register the business | Record actual start, trade/professional status, licensing and tax-questionnaire correspondence. Do not treat the one-month § 138 notification topic as a universal permission to start any trade. An unresolved registration obligation is non-usable; check this point with one of our partner accountants |
| Forms | Main form, Anlage S or G, Anlage EÜR with Anlage AVEÜR (one set per business), Anlage Vorsorgeaufwand, Anlage Sonderausgaben. Check the actual year’s issued forms and electronic/hardship rules (§ 25(4) EStG, § 60(4) EStDV); names are document topics, not proof of unverified 2026 main-form/S/G line mappings |
| Own return | Seven months after year end (§ 149(2) AO): 31 July 2027 is a Saturday, so Monday 2 August 2027 (§ 108(3) AO) |
| Prepared by a tax adviser | Last day of February of the second year after (§ 149(3) AO): Tuesday 29 February 2028. The office can call for an earlier return with four months’ notice, not shorter than the ordinary deadline; actual demands, extensions and local holidays control (§ 149(4) AO) |
| Balance due | Ordinary balance one month after assessment notice; already due but unpaid prepayments are payable immediately (§ 36(4) EStG) |
| Prepayments | 10 March, 10 June, 10 September, 10 December, set by notice from the last assessed tax. In the ordinary case the office can adjust them until 15 months after year end. A scheduled-date increase needs at least EUR 100; a retrospective § 37(4) increase amends the last prepayment, needs at least EUR 5,000 and is due one month after the notice. Special base exclusions and statutory timing exceptions require the actual assessment (§ 37(3) to (5) EStG) |

## Penalties and interest

- **Late-filing surcharge (§ 152 AO).** Discretionary where filing is late, but no surcharge if delay is credibly excusable; representatives’ fault is attributed. Must be set if the return is not in within 14 months after year end (for 2026: after 29 February 2028), subject to the statutory exceptions for extension, nil/negative tax or tax not exceeding assessed prepayments and creditable withholding; an earlier lawful demand can also trigger mandatory treatment. A first demand issued after the deadline has a special month-count rule where the person could previously assume no return was required. Amount: 0.25% per started month of the tax less prepayments and tax withheld, at least EUR 25 per started month, at most EUR 25,000, rounded down to euros (§ 152(5) and (10) AO).
- **Interest (§ 233a AO).** Ordinary assessment interest starts 15 months after year end (1 April 2028 for 2026), ends when assessment takes effect, and uses full months at 0.15% (1.8% a year), with the base rounded down to a multiple of EUR 50. The statutory difference deducts creditable withholding and prepayments assessed before the interest period. Advance assessments are excluded; refunds are limited to refundable amounts and cannot earn interest before payment. Farming, retrospective events/loss carry-backs and amendments have separate rules and are non-usable here until established.
- **Late payment (§ 240 AO).** 1% per started month on the overdue amount rounded down to EUR 50. Applies to assessed/declared overdue tax, including prepayments, not ancillary tax charges. Check the three-day grace rule and payment-method exceptions before imposing an amount.
- **Wrong returns.** Suspected evasion (§ 370 AO) requires specialist review; do not determine culpability from a bank entry. Reckless understatement is an administrative offence with a fine of up to EUR 50,000 (§ 378 AO). The § 378 correction/payment conditions can prevent a fine; do not classify culpability or give an unconditional penalty estimate. This outcome is non-usable without specialist review. Check this point with one of our partner accountants.

## Cross-border points

- **Non-residents.** Establish residence, statutory elections/exceptions and German-source classification before computing tax. Retain German permanent-establishment and work-location facts (§ 49 EStG); use de-non-resident-tax. An unresolved final classification is non-usable. Check this point with one of our partner accountants.
- **Foreign clients.** Keep foreign-client fees in the resident’s income reconciliation; a foreign customer alone does not establish an exemption. Establish classification and any actual treaty/foreign-tax relief before a final outcome. VAT on cross-border services: germany-vat-return.
- **Foreign tax, foreign establishment, moving in or out.** Foreign-tax relief requires the correct residence, treaty and income-category assessment (§ 34c EStG); a resident must not be treated as a non-resident merely because a foreign tax was paid. If a treaty exempts profit of a foreign establishment, test progression separately under § 32b EStG, including its statutory exceptions; exemption does not itself establish progression. Refer for that treaty and progression assessment. Departure with shares: leaving-germany-exit-tax.
- **§ 7g abroad.** Apply the statutory letting or qualifying domestic-business-use branches, duration and reversal tests (§ 7g(1) EStG); do not infer an award or automatic denial merely from a foreign connection. An unresolved cross-border application is non-usable. Check this point with one of our partner accountants.

## Worked examples

### Example 1: Freiberufler designer, single, normal VAT scheme

Anna is a self-employed designer in Hamburg, single, no church, normal VAT scheme. 2026 fees net of VAT: EUR 72,000. Ordinary costs (software, studio share, insurance, adviser): EUR 9,000. A client dinner: EUR 400 net. A gift to one client: EUR 80. 140 days worked mainly at home without going to the studio, no separate room. All VAT she collected in 2026 she also paid over in 2026, so VAT nets to nil in the EÜR. A laptop for EUR 1,800 net. Basic health and care cover per the insurer's certificate (already net of the 4% cut): EUR 7,200. Private pension (Rürup) EUR 3,000. Prepayments paid: EUR 10,000. (Invented case.)

For this illustration, stipulate evidenced reasonable business entertainment with separate records, qualifying day-rate conditions across activities, eligible BMF-defined computer acquired/used and inventoried in 2026, and qualifying certified deductible insurance/pension amounts after all adjustments. The stated nil VAT effect covers all relevant VAT cash entries, not merely fees net of output VAT. No children, other income/base changes or other covered lump-sum expenses are assumed.

- Dinner: 70% of 400 = EUR 280. Gift: over EUR 50, so EUR 0. Home office: 140 × 6 = EUR 840. Laptop: one-year life, EUR 1,800.
- Profit: 72,000 − 9,000 − 280 − 0 − 840 − 1,800 = EUR 60,080.
- Taxable income: 60,080 − 7,200 − 3,000 − 36 = EUR 49,844. Zone 3.
- Tax: z = 3.2045; (173.10 × 3.2045 + 2,397) × 3.2045 + 1,034.87 = 10,493.59, rounded down EUR 10,493. Below EUR 20,350: no surcharge.
- Balance: 10,493 − 10,000 = EUR 493 to pay one month after the notice.

```oa-check
name: DE Freiberufler 2026, single, profit from EÜR items, zone 3
inputs:
  fees: 72000
  ordinary_costs: 9000
  dinner: 400
  gift: 80
  home_days: 140
  laptop: 1800
  basic_cover: 7200
  pension: 3000
  prepaid: 10000
steps:
  - dinner_deductible: dinner * 0.70
  - gift_deductible: 0
  - home_office: min(home_days * 6, 1260)
  - profit: fees - ordinary_costs - dinner_deductible - gift_deductible - home_office - laptop
  - taxable: floor(profit - basic_cover - pension - 36)
  - z: (taxable - 17799) / 10000
  - tax: floor((173.10 * z + 2397) * z + 1034.87)
  - balance: tax - prepaid
expected:
  profit: 60080
  taxable: 49844
  tax: 10493
  balance: 493
```

`gift_deductible` is 0 because the EUR 80 gift is over the EUR 50 limit, so none of it counts.

### Example 2: sole trader with the trade tax credit capped, church member

Bernd runs an online shop in a town with a trade tax multiplier of 360%. 2026 profit EUR 95,000, his only income; no trade tax add-backs. Single, church member at 9%. Special expenses: basic health and care cover EUR 9,000, pension EUR 6,000. 2026 is his first year of trading, so no church tax or prepayments were paid in it and the EUR 36 lump sum applies. (Invented case; the multiplier is an input, each town sets its own.)

For this illustration, stipulate established adjusted trade income, independently established qualifying personal deductions of the given amounts, no children/other income/reductions or capital-tax component, and no paid covered special expenses replacing the EUR 36 lump sum. The 9% church rate remains an assumed input, not a verified state/church assessment.

- Trade tax: 95,000 − 24,500 = 70,500 × 3.5% = Messbetrag EUR 2,467.50; × 360% = EUR 8,883. Not deductible, so profit stays EUR 95,000.
- Taxable income: 95,000 − 9,000 − 6,000 − 36 = EUR 79,964. Zone 4: 0.42 × 79,964 − 11,135.63 = 22,449.25, so EUR 22,449.
- Credit: 4 × 2,467.50 = 9,870. Cap on trade share: all income is trade, so EUR 22,449. Cap on trade tax payable: EUR 8,883. The lowest is EUR 8,883; the other EUR 987 is lost.
- Income tax: 22,449 − 8,883 = EUR 13,566. Below EUR 20,350: no surcharge.
- Church arithmetic at the stipulated 9% and simple § 51a base: 9% × 22,449 = EUR 2,020.41. This final church amount is non-usable until the actual church/year/state rate, base adjustments and rounding are established. Check this point with one of our partner accountants.

```oa-check
name: DE sole trader 2026, § 35 credit capped by trade tax payable, church tax base
inputs:
  profit: 95000
  hebesatz: 3.60
  basic_cover: 9000
  pension: 6000
steps:
  - trade_income: floor(profit / 100) * 100
  - messbetrag: (trade_income - 24500) * 0.035
  - trade_tax: messbetrag * hebesatz
  - taxable: floor(profit - basic_cover - pension - 36)
  - tariff_tax: floor(0.42 * taxable - 11135.63)
  - credit: min(4 * messbetrag, tariff_tax, trade_tax)
  - income_tax: tariff_tax - credit
  - church_tax: tariff_tax * 0.09
expected:
  messbetrag: 2467.50
  trade_tax: 8883
  taxable: 79964
  tariff_tax: 22449
  credit: 8883
  income_tax: 13566
  church_tax: 2020.41
```

In `credit`, the second term is the tax on trade income: here trade income is all the income, so the share is the whole tariff tax.

## Historical cases retained at their original years

The following cases came from this Guide’s earlier 2025 versions. They do not use the 2026 tariff. Figures described as deductions are conditional on qualifying evidence; an original payment or profit is not silently replaced by taxable income.

### Original 2025 calculation tests

- **Single Freiberufler:** revenue EUR 60,000, business costs EUR 12,000, no other income; insurance/pension EUR 8,000 (basic health EUR 5,000 and pension EUR 3,000), donations EUR 500, prepayments EUR 5,000, no church. If those given deductions are established and there are no further base adjustments, profit is EUR 48,000 and taxable income EUR 39,500. The actual covered donations replace the EUR 36 lump sum. The 2025 zone-3 formula gives EUR 7,161 tariff tax, ordinary Soli zero on the stipulated qualifying base, and EUR 2,161 after the given prepayments. The old approximate EUR 8,687/EUR 3,687 outputs are replaced.
- **Joint trader:** revenue EUR 120,000, costs EUR 30,000, spouse income zero, qualifying joint assessment, insurance EUR 12,000 and covered special expenses EUR 1,000; no church or prepayments, first year. Conditional profit EUR 90,000, taxable income EUR 77,000. Halve to EUR 38,500: the 2025 formula gives EUR 6,845 after flooring; double to EUR 13,690 **before § 35**. The municipal trade assessment and final credit remain missing, so the final balance is non-usable. Do not retain the old approximate EUR 16,134 as tariff tax. Check this point with one of our partner accountants.
- **GWG:** chair EUR 700 net bought March 2025, desk EUR 250 net and printer EUR 350 net. If otherwise qualifying, chair plus desk give EUR 950 under the immediate-deduction election. Exactly EUR 250 does not trigger the over-EUR-250 separate-register rule. The printer’s independent usability must be established; EUR 1,300 is only a conditional total if all three assets qualify, not an automatic result from their prices.
- **Entertainment:** EUR 1,000 net with proper business-entertainment evidence gives EUR 700 deductible/EUR 300 excluded only where reasonableness and separate recording are also established. The old specific EÜR line 49 mapping is not reused as current-year form proof. The later EUR 500 claimed-cost test gives EUR 350/EUR 150 only if EUR 500 is the established eligible income-tax cost base, rather than an unreconciled gross payment with recoverable VAT.
- **Soli mitigation:** the original single-person 2025 input is income tax EUR 20,200. If this is also the verified relevant Soli base, with no separate capital-tax component, the 2025 EUR 19,950 exemption gives min(5.5% × EUR 20,200, 11.9% × EUR 250) = EUR 29.75. Do not substitute the 2026 EUR 20,350 limit into this historical case.
- **Bavarian church case:** single, church member, 2025 income-tax input EUR 15,000. The original 8% assumption gives EUR 1,200 arithmetically, but neither Bavaria alone nor an income-tax amount proves the church/year/base/rounding. The final church amount is non-usable pending those facts. Any special-expense deduction concerns qualifying tax actually paid net of refunds, not merely an amount calculated as due. Check this point with one of our partner accountants.
- **Computer:** MacBook Pro EUR 3,200 net acquired October 2025. The original EUR 2,500 net laptop acquired July 2025 and the later EUR 2,500 test are also preserved in their 2025 context. For eligible BMF-defined business hardware, the one-year policy and full acquisition-year tolerance can produce EUR 3,200 or EUR 2,500 depreciation respectively; inventory, acquisition/completion, tax cost and business-use conditions remain. This is not GWG treatment.
- **Home work:** 200 days in 2025, living room, no dedicated room. If all 200 days meet the statutory day conditions and no incompatible claim exists, 200 × EUR 6 = EUR 1,200, below EUR 1,260 (equivalent to 210 qualifying days). A home-working assertion alone does not establish every condition.
- **Later profit-only test:** revenue EUR 60,000 and costs EUR 15,000 give profit EUR 45,000. Personal deductions/other bases are not given: final income tax is non-usable until they are established. Do not apply the tariff directly to profit as though it were taxable income. Check this point with one of our partner accountants.
- **Later personal-cover/gift/KU tests:** personal TK cover EUR 5,400 is routed to the certified special-expense assessment, not an automatic business deduction or fully deductible gross-premium award; the EUR 80 annual-cost gift fails the EUR 50 cliff. A EUR 1,000 invoice is a EUR 1,000 receipt under stipulated valid Kleinunternehmer status, not proof of that status; irrecoverable VAT does not make every purchase an allowable immediate expense.

### Other original edge cases and topic destinations

- **2025 KU receipts EUR 50,000:** only under established valid exemption and no charged VAT is the full EUR 50,000 the stated receipt. Turnover of EUR 50,000 alone cannot prove eligibility; retain the original amount and establish prior turnover, start date and any waiver. Unresolved status is non-usable. Check this point with one of our partner accountants.
- **Dinner EUR 300:** a till receipt without the required guest/business-purpose record does not establish an allowable entertainment deduction. Obtain the required evidence; no automatic 70% award.
- **Gift EUR 60 net:** conditional on this being the correct annual recipient-cost measurement, the EUR 50 cliff excludes the whole EUR 60, rather than only EUR 10.
- **Desk EUR 600 net and chair EUR 900 net in one year:** with the asset gates established, the immediate-GWG election can cover EUR 600 but not EUR 900; normal depreciation of the chair requires its actual useful life. A coherent pool election can instead put both eligible assets in the five-year pool: EUR 1,500 / 5 = EUR 300 each year. The original assumed 13-year furniture life is not independently established here; its resulting amount is non-usable. Check this point with one of our partner accountants.
- **2025 Soli base EUR 20,500, single:** if the given income tax is also the qualifying surcharge base without a separate capital-tax component, min(EUR 1,127.50, 11.9% × EUR 550) = EUR 65.45. This distinct original case is retained alongside the EUR 20,200 case.
- **Church tax EUR 3,000 paid during 2025:** retain the payment; reconcile qualifying tax, refunds and the capital-tax exception before a special-expense deduction. It is not a business expense.
- **First-year 2025 prepayment estimate EUR 80,000:** preserve the notice and estimated-income input; compare actual contracts, receipts and deductions before requesting adjustment. EUR 80,000 is not a proved taxable base or a fixed liability.
- **Mixed activities:** the IT consultant also selling hardware and the freelance designer also running an online shop remain classification/allocation cases. Do not apply partnership contamination under § 15(3) automatically to a sole individual. Separate activities, expenses, EÜR/form packages and trade-credit treatment require established facts. An unresolved classification or allocation is non-usable. Check this point with one of our partner accountants.
- **Other original deduction topics:** mixed phone/internet, foreign/EU SaaS and reverse charge, training, donations, school fees, private adviser costs, depreciation lives for phones/furniture/cars/printers/buildings and record retention/GoBD remain topics for the relevant evidence and method. The former blanket 20%/EUR 20-per-month phone allowance, three-month log shortcut, useful-life table, 20% donation ceiling, 30%/EUR 5,000 school-fee award and generic 10-/8-year retention table are not established outcomes here. Their individual eligibility/amount or retention obligation is non-usable until the applicable provision, asset/document class and year are established; see de-einkommensteuer-freelancer and germany-bookkeeping. Check this point with one of our partner accountants.

Keep the working-paper topics: reconcile every bank entry to receipts or expenses, ordinary VAT received/refunded/paid separately, business-purpose evidence, asset inventory and depreciation, private transfers/withdrawals, personal deductions, trade tax/credit, tariff/surcharges, paid advances and assessment balance. Preserve the original 2025 paper’s cost categories (goods/subcontractors, premises, home work, business insurance, vehicles/travel, entertainment, advertising, office administration, telecommunications, training, advisers, depreciation, bank fees and other costs); a worksheet category does not itself establish deductibility. Keep unresolved items visible rather than assigning a zero entitlement. Electronic bank formats, debit/credit signs, payee descriptions and statement reconciliation remain intake aids, not tax authority.

The [official BMF 2025 § 32a text](https://lsth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/IV-Tarif-31-34b/Paragraf-32a/inhalt.html) uses z = (x − 17,443) / 10,000 and (176.64 × z + 2,397) × z + 1,015.13 for the historical zone-3 amounts above. The [official 2025 Soli text](https://usth.bundesfinanzministerium.de/lsth/2025/B-Anhaenge/Anhang-27/I/inhalt.html) supplies its own EUR 19,950/EUR 39,900 limits.

### Original six 2025 bank inputs

Descriptions identify candidates, not final tax conclusions. Preserve and reconcile every entry.

1. `15.03.2025 ; KUNDENUEBERWEISUNG STUDIO KREBS GMBH ; CREDIT ; Honorar Maerz 2025 ; +4,500.00 ; EUR`: confirm invoice, activity and VAT status. Under the original conditional 19% gross-invoice assumption, EUR 4,500 splits to EUR 3,781.51 net and EUR 718.49 VAT; both are receipt components under the ordinary EÜR VAT cash method. Valid KU status instead gives the stated EUR 4,500 receipt without charged VAT. The counterparty name does not establish Freiberufler status.
2. `22.04.2025 ; RESTAURANT GOLDENER HIRSCH ; DEBIT ; Bewirtung Kundentreffen ; -180.00 ; EUR`: the old EUR 126/EUR 54 split assumes EUR 180 is the eligible income-tax cost base. If an evidenced 19% invoice instead establishes EUR 151.26 net/EUR 28.74 VAT and that VAT is fully recoverable, the net-cost split is EUR 105.88/EUR 45.38 at displayed cents; VAT cash entries are separate. A merchant label proves neither business entertainment nor full input recovery. The actual deduction/VAT outcome is non-usable until the receipt, recording and recovery conditions are established. Check this point with one of our partner accountants.
3. `01.01.2025 ; VERMIETER MUELLER ; DEBIT ; Miete inkl. Nebenkosten ; -850.00 ; EUR`: retain the monthly EUR 850 rent; it proves neither qualifying days nor a qualifying room. The old default annual EUR 1,260 deduction is withdrawn. Record days, room/use facts and any incompatible accommodation claim; unresolved deduction is non-usable. Check this point with one of our partner accountants.
4. `10.05.2025 ; ARAL TANKSTELLE BERLIN ; DEBIT ; Diesel ; -85.00 ; EUR`: retain EUR 85. Obtain asset/private-use, journey and VAT records. No final deduction from a fuel label, and no silent application of the 2026 commuting rate to this 2025 entry. The actual amount remains non-usable until the method is established. Check this point with one of our partner accountants.
5. `03.06.2025 ; ADOBE SYSTEMS ; DEBIT ; Creative Cloud Jahresabo ; -713.88 ; EUR`: retain EUR 713.88 and the stated annual-subscription purpose. Verify the contract, business share, VAT and payment/timing; a subscription is not an automatic GWG because its price is below EUR 800. An unresolved final deduction is non-usable. Check this point with one of our partner accountants.
6. `15.01.2025 ; TECHNIKER KRANKENKASSE ; DEBIT ; Krankenversicherung Jan 2025 ; -450.00 ; EUR`: retain EUR 450 and reconcile the insurer certificate, cover, subsidies/refunds and paid period. Personal basic-cover relief is assessed separately from business profit; do not certify the full gross payment as deductible from its label.

## Ask the client first

Read and reconcile the available records before asking these grouped questions; do not ask for facts already established.

1. What exactly is the work, and is a trade registered? This decides Anlage S or G, trade tax and the § 35 credit.
2. VAT status: turnover in 2025 and expected in 2026, and whether the small-business rule is used. Check the effective exemption/waiver, startup and crossing rules; low turnover alone does not end a binding waiver. Reconcile VAT cash entries separately from the income-tax cost base.
3. Home office: days worked mainly at home, and whether a separate room is the centre of all work.
4. Car: business asset or private, business-use share, logbook or 1% method, domestic list price at first registration, months used, full one-way distance, actual commuting days and attributable actual costs if using actual/logbook valuation.
5. Health and pension cover: statutory, private or Künstlersozialkasse, and the insurer's annual certificates.
6. Married and assessed jointly? Church member, and in which state?

## Sources

| Source | URL | Read on |
|---|---|---|
| BMF Datensammlung zur Steuerpolitik 2026, tariff formulas 34 b–c, tables 2.10–2.11 and table 3.5 note 4 | https://www.bundesfinanzministerium.de/Content/DE/Downloads/Broschueren_Bestellservice/datensammlung-zur-steuerpolitik-2026.pdf?__blob=publicationFile&channel=MSN&v=8 | 2026-12-19 |
| EStG § 2 (order from income to taxable income) | https://www.gesetze-im-internet.de/estg/__2.html | 2026-10-23 |
| EStG § 4 (§ 4(5) limits, home office, trade tax not deductible) | https://www.gesetze-im-internet.de/estg/__4.html | 2026-10-23 |
| EStG § 6 (EUR 800, pool, 1% car rule) | https://www.gesetze-im-internet.de/estg/__6.html | 2026-10-23 |
| EStG § 7 (declining balance 30%, electric vehicles) | https://www.gesetze-im-internet.de/estg/__7.html | 2026-10-23 |
| EStG § 7g (investment deduction) | https://www.gesetze-im-internet.de/estg/__7g.html | 2026-10-23 |
| EStG § 9 (EUR 0.38 per km, meal rates) | https://www.gesetze-im-internet.de/estg/__9.html | 2026-10-23 |
| EStG § 10 (special expenses, caps) | https://www.gesetze-im-internet.de/estg/__10.html | 2026-10-23 |
| EStG § 10c (lump sum EUR 36) | https://www.gesetze-im-internet.de/estg/__10c.html | 2026-10-23 |
| EStG § 10d (losses) | https://www.gesetze-im-internet.de/estg/__10d.html | 2026-10-23 |
| EStG § 11 (cash basis, ten-day rule) | https://www.gesetze-im-internet.de/estg/__11.html | 2026-10-23 |
| EStG § 12 (personal taxes not deductible) | https://www.gesetze-im-internet.de/estg/__12.html | 2026-10-23 |
| EStG §§ 15, 18 (trade, self-employed work) | https://www.gesetze-im-internet.de/estg/__18.html | 2026-10-23 |
| EStG § 25 (electronic filing) | https://www.gesetze-im-internet.de/estg/__25.html | 2026-10-23 |
| EStG § 32a (2026 tariff) | https://www.gesetze-im-internet.de/estg/__32a.html | 2026-10-23 |
| EStG § 35 (trade tax credit) | https://www.gesetze-im-internet.de/estg/__35.html | 2026-10-23 |
| EStG § 36 (payment of balance) | https://www.gesetze-im-internet.de/estg/__36.html | 2026-10-23 |
| EStG § 37 (prepayments) | https://www.gesetze-im-internet.de/estg/__37.html | 2026-10-23 |
| EStG § 51a (church tax base) | https://www.gesetze-im-internet.de/estg/__51a.html | 2026-10-23 |
| EStDV §§ 56, 60 (duty to file, EÜR electronically) | https://www.gesetze-im-internet.de/estdv_1955/__56.html | 2026-10-23 |
| GewStG § 11 (EUR 24,500, 3.5%) | https://www.gesetze-im-internet.de/gewstg/__11.html | 2026-10-23 |
| GewStG §§ 16, 36 (multiplier floor 280% only from 2027) | https://www.gesetze-im-internet.de/gewstg/__36.html; https://www.bundesfinanzministerium.de/Content/DE/Glossareintraege/G/gewerbesteuer.html?view=renderHelp | 2026-10-23 |
| GewStG § 36(5b), Act of 29 June 2026, Art. 7 (transition first applies in 2027); BMF express floor summary | https://www.gesetze-im-internet.de/gewstg/__36.html; https://www.bundesfinanzministerium.de/Content/DE/Glossareintraege/G/gewerbesteuer.html?view=renderHelp | Statute read 2026-11-30; completed BMF transition proof reused from 2026-11-27 |
| UStG § 19 (EUR 25,000 / 100,000) | https://www.gesetze-im-internet.de/ustg_1980/__19.html | 2026-10-23 |
| SolzG §§ 3, 4 (EUR 20,350 / 40,700, 5.5%, 11.9%) | https://www.gesetze-im-internet.de/solzg_1995/__3.html; https://www.gesetze-im-internet.de/solzg_1995/__4.html | 2026-10-23 |
| AO §§ 108, 138, 141, 149 (deadlines, registration, books) | https://www.gesetze-im-internet.de/ao_1977/__149.html | 2026-10-23 |
| AO § 152 (late-filing surcharge) | https://www.gesetze-im-internet.de/ao_1977/__152.html | 2026-10-23 |
| AO §§ 233a, 238 (interest 0.15% a month) | https://www.gesetze-im-internet.de/ao_1977/__233a.html; https://www.gesetze-im-internet.de/ao_1977/__238.html | 2026-10-23 |
| AO § 240 (late payment 1%) | https://www.gesetze-im-internet.de/ao_1977/__240.html | 2026-10-23 |
| AO §§ 370, 378 (evasion, reckless understatement, fine up to EUR 50,000) | https://www.gesetze-im-internet.de/ao_1977/__378.html | 2026-10-23 |
| EStG § 49 (German income of non-residents) | https://www.gesetze-im-internet.de/estg/__49.html | 2026-10-23 |
| SVBezGrV 2026 § 4 (miners' pension ceiling EUR 124,800) | https://www.gesetze-im-internet.de/svbezgrv_2026/__4.html | 2026-10-23 |
| BMF, Anlage EÜR 2026 form and instructions (letter of 1 September 2026) | https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Einkommensteuer/2026-09-01-anlage-EUER-2026.pdf?__blob=publicationFile&v=2 | 2026-10-23 |
| BMF booklet "Steuern von A bis Z" (Stand January 2025; church tax 8 or 9%) | https://www.bundesfinanzministerium.de/Content/DE/Downloads/Broschueren_Bestellservice/steuern-von-a-z.pdf?__blob=publicationFile&v=9 | 2026-10-23 |
| EStG § 4(5) nos. 5–6 (business-car commuting adjustment and meal incorporation), selected operative clauses read | https://www.gesetze-im-internet.de/estg/__4.html | 2026-10-29 |
| EStG § 9(1) no. 4 and (4a) (distance allowance and qualifying meal branches), selected clauses read | https://www.gesetze-im-internet.de/estg/__9.html | 2026-10-29 |

Not yet confirmed: individual state/church rates and rounding, mixed-faith/Kirchgeld/cap outcomes; unverified 2026 main-form/Anlage S/G line mappings; unresolved actual filing, loss, registration, cross-border, vehicle cost-cap or specialist § 7g outcomes. These are non-usable until established; no claim is made about whether a form has since been issued. Check this point with one of our partner accountants. The computer policy and 2026 private-car rate have actual official-source proof; their eligibility conditions still apply.

Proof provenance: completed unchanged primary-law reads dated 26–27 November 2026 are reused after checking year and conditions. New direct official-source passages read on 30 November 2026 cover the historical 2025 tariff/Soli provisions, § 52 application dates for gifts/home-work/GWG, the federal church base, overwithdrawal interest, electric-vehicle depreciation, commuting/meal conditions and § 378’s correction exception. The BMF 2025 church overview and the relevant 2026 EÜR instructions were also actually read, not inferred from their URLs. Earlier dates in the source log describe the original Guide; the private claim ledger records the actual reused/fresh provenance.
