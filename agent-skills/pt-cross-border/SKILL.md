---
name: pt-cross-border
description: "Portuguese cross-border tax for tax year 2026: tax residence under CIRS art. 16 (183 days, habitual home, split years from the first day of presence, leavers kept resident for the whole year, nationals moving to listed low-tax places); non-residents' Portuguese-source income (25% final withholding on salary, pensions and business income, 28% on capital income, 25% or 28% on rent, subject to qualifying 10% moderate-rent and lower-rate rules); the art. 17-A and 72(15) options to use resident bands; the tax representative; company residence and the IRC exit tax in five yearly instalments (CIRC art. 83 and 84); outbound withholding (25%, 28%, 35%) and EU directive exemptions; forms 21-RFI to 24-RFI; the A1 certificate. Trigger on: non-resident Portugal tax, moving to Portugal mid-year, leaving Portugal, artigo 17-A, representante fiscal, exit tax IRC, Modelo 21-RFI. Out of scope: pt-foreign-source-treaties, pt-nhr-ifici, pt-irs-employees-investment, pt-income-tax, portugal-crypto-tax, pt-c"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pt-cross-border"
  jurisdiction: "PT"
  tax_year: "2026"
  last_updated: "2026-12-28"
---

# Portugal: cross-border tax, residence, non-residents, arriving and leaving (tax year 2026)

This skill answers four questions. Is the person or company resident in Portugal for 2026, and from which day? How does Portugal tax a non-resident's Portuguese income? What does a company pay when it moves its seat or assets out? What must a Portuguese payer withhold when it pays abroad, and how is treaty relief claimed?

Sibling skills, which this one links to and does not repeat:

- `pt-foreign-source-treaties`: foreign income of a Portuguese resident, the foreign tax credit (CIRS art. 81) and Anexo J. Tax year 2026.
- `pt-nhr-ifici`: the old NHR regime and IFICI (20% rate), the activity lists, the registration steps. This skill only runs the IFICI entry test for a new arrival.
- `pt-irs-employees-investment`: the 2026 IRS bands, the specific deductions and the resident computation. The bands and deductions used here are the same as in that skill.
- `pt-income-tax`: self-employed income (Category B). Tax year 2025.
- `portugal-crypto-tax`: crypto, including the deemed sale of crypto on loss of residence (CIRS art. 10(25), numbered art. 10(22) before Decreto-Lei 97/2026 renumbered it).
- `pt-corporate-tax`: IRC rates, the participation exemption on dividends paid to EU and treaty parents (CIRC art. 14(3)), payments on account.
- `pt-transfer-pricing`: related-party pricing, including the exit values of assets moved abroad.

The law is the IRS Code (CIRS), the IRC Code (CIRC), the General Tax Law (LGT) and the Tax Offences Regime (RGIT). The Sources table gives the date each source was read. Points this skill does not settle are listed after it. For those: Check this point with one of our partner accountants.

## Who this applies to

**Individuals: the residence tests (CIRS art. 16(1) and (2)).** A person is resident for a year if, in that year, they:

- stayed in Portugal more than 183 days, consecutive or not, in any 12-month period starting or ending in that year; or
- stayed less, but had a home in Portugal on any day of that period, in conditions that suggest a present intention to keep and occupy it as their habitual residence; or
- on 31 December were crew of a ship or aircraft serving a Portuguese-resident entity; or
- held a public post abroad for the Portuguese State (including Members of the European Parliament, art. 16(13)).

A day of presence is any day, full or part, that includes a night spent in Portugal (art. 16(2)). Residence is tested for each spouse separately (art. 16(5)).

**Part-year residence (split year).** A person who meets the 183-day or home test becomes resident from the first day of their stay. The exception: if they were resident on any day of the previous year, they are resident from 1 January (art. 16(3)). Residence ends from the last day of presence, subject to the whole-year overrides in art. 16(14) and (16). For each part of the year, residents are taxed on worldwide income and non-residents only on Portuguese income (art. 15(1) to (3)). A person with two residence statuses in one year files one return for each, **without prejudice to the ordinary filing exemptions** (art. 57(6) and 58). Do not require a second return solely because there were two statuses.

**Leavers who stay resident for the whole year.** Two rules override the split:

- A person who leaves is resident for the whole year if they spent more than 183 days in Portugal that year and, after leaving, earned income in the same year that would have been subject to and not exempt from IRS had they stayed resident (art. 16(14)). This does not apply if they show that income is taxed by a similar income tax in another EU or EEA state (EEA only with exchange of information), with the required administrative cooperation, or in another state at a rate of at least 60% of the Portuguese rate (art. 16(15)).
- A person who becomes resident again in the year after the year they left is treated as resident for the whole of the year they left (art. 16(16)).

**Portuguese nationals moving to a listed low-tax place.** A Portuguese national who moves their tax residence to a country on the government's list of clearly more favourable regimes stays resident in the year of the move and the next four years, unless they prove a good reason, such as temporary work for a Portuguese employer (art. 16(6)). It stops once they become resident somewhere not on the list (art. 16(7)).

**Non-residents** are taxed only on income obtained in Portugal (art. 15(2)). Art. 18(1) lists it. The main items: work done in Portugal or paid by a Portuguese payer; directors' fees from Portuguese companies; royalties and technical assistance paid by Portuguese payers; business income of a Portuguese permanent establishment; services done or used in Portugal and paid by a Portuguese payer (not transport, telecoms or finance); income from and gains on Portuguese property; gains on shares of Portuguese companies, and on [other shares or similar rights deriving more than 50% of their value directly or indirectly from Portuguese property at any time in the previous 365 days](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_114_2017.pdf#page=81), excluding property used in an agricultural, industrial or commercial activity other than buying and selling property; pensions paid by Portuguese payers.

**Companies.** A company is resident if its registered office (sede) or place of effective management (direção efetiva) is in Portugal (CIRC art. 2(3)). Residents pay IRC on worldwide income (CIRC art. 4(1)); non-residents only on Portuguese income, which is the income of a Portuguese permanent establishment plus the items in art. 4(3) (property, Portuguese shares, royalties, interest, directors' fees and services paid by Portuguese payers, subject to art. 4(4): costs attributable to a foreign permanent establishment can fall outside Portuguese source; wholly foreign services have a further exclusion, except the specified Portuguese-property, studies, projects, technical/management support, accounting, audit, consultancy, organisation and R&D connections. CIRS art. 18(3) incorporates this rule with adaptations.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Non-resident, salary and all business and professional income from Portuguese sources | 25% final withholding | 2026 | CIRS art. 71(4)(a): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx |
| Non-resident, pensions | 25% final withholding, on the pension less the art. 53 deduction | 2026 | CIRS art. 71(4)(c) and (8) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx |
| No withholding on monthly salary or services up to the minimum wage, single payer, written declaration | 25% only on the excess. Overtime pay has its own separate limit of the same amount, for pay from the first 100 hours of overtime; 25% applies to overtime pay above that limit or beyond those hours | 2026 | CIRS art. 71(5) to (7) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx |
| Nonresident with Portuguese employment, business or professional income (including isolated acts) or pensions outside the legal scope of withholding | 25% autonomous rate | 2026 | CIRS art. 72(6)(b): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Non-resident with a Portuguese permanent establishment | 25% autonomous rate on its income | 2026 | CIRS art. 72(6)(a) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Non-resident individual, capital income under art. 71(1)(a), including qualifying dividends and interest | 28% final withholding through the specified Portuguese payer/intermediary with organised accounts, subject to the special 25%/35% branches | 2026 | CIRS art. 71(1)(a) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx |
| Non-resident individual, rent from residential leases | Ordinary 25% autonomous rate; first test qualifying EBF art. 45-C 10% or a more favourable rate | 2026 | CIRS art. 72(2) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Residential leases for permanent housing of 5 to under 10 years / 10 to under 20 years / 20 years or more | 25% less 10 / 15 / 20 points, subject to the cap, contract and recapture conditions below; compare any more favourable EBF rate | 2026 | CIRS art. 72(3) to (5) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Non-resident individual, other rent (shops, offices) | 28% autonomous rate | 2026 | CIRS art. 72(1)(e) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Nonresident individual, residual income neither attributable to a Portuguese PE nor subject to final withholding | 28% autonomous rate | 2026 | CIRS art. 72(1)(b) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Non-resident individual, gain on shares, bonds and similar securities taxable in Portugal | Normally 28% on the positive balance of gains and losses, unless exempt under EBF art. 27. Different rules can apply to holdings under 365 days and to listed securities and open funds held over 2 years (see "The taxable base") | 2026 | CIRS art. 72(1)(c) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx and EBF art. 27 https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf-artigo-27-ordm-.aspx |
| Non-resident individual, gain on Portuguese property (not through a permanent establishment) | Normally 50% of the balance is included; art. 43(2)(a) includes 100% if non-repayable public support for purchase or works exceeded 30% of the IMI taxable value, the sale took place less than 10 years after the applicable event (purchase, signing the works acceptance declaration or paying the last supported expense), and no legal or regulatory burden or special regime restricts or conditions disposal. It is aggregated; the art. 68 rate is set on all income, foreign included. The old 28% rate of art. 72(1)(a) is repealed | 2026 | CIRS art. 43(2)(b), art. 22(3)(a) and (10): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs22.aspx |
| Capital income within the specified listed-state or unidentified-third-party branches | 35%, with the actual art. 71(17) / CIRC art. 87(4) population; identifying the beneficial owner restores the general rules where stated | 2026 | CIRS art. 71(17); CIRC art. 87(4)(h) and (i): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx |
| Non-resident company without a permanent establishment, general IRC rate | 25% | 2026 | CIRC art. 87(4) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx |
| IRC withholding, general rate / directors' fees | Defaults 25% / 21.5%; **definitive non-resident withholding uses the applicable art. 87 rate under art. 94(5)**, so 21.5% is not a general non-resident directors' rate | 2026 | CIRC art. 94(4) and (5): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc94.aspx |
| IRS withholding on Category F rent paid by a payer with or required to have organised accounts | Ordinary 25%; **10% for qualifying EBF art. 45-C(1) rent**, on gross payment/disposal (CIRS art. 101(1)(f), (4), (8)) | 2026 | CIRS art. 101(1)(e): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs101.aspx |
| Ordinary resident IRC general rate (exit components enter the actual company's tax computation, including applicable special rates and derramas) | 19% for periods starting in 2026; 18% for periods starting in 2027 and 17% for periods starting on or after 1 January 2028 | 2026 | CIRC art. 87(1) and Lei 64/2025 art. 3 (note on the AT page) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx |
| Art. 17-A option: Portuguese income as a share of worldwide income | At least 90% | 2026 | CIRS art. 17-A(1): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs17a.aspx |
| IRS bands used for the art. 17-A, art. 72(15) and art. 71(11) options | 12.20% to 48% (first band up to EUR 8,342; band 3 to 17,838 at 20.70%; band 6 to 43,090 at 34.60%) | 2026 | CIRS art. 68(1), wording of Decreto-Lei 212/2026 (effect from 1 January 2026): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx |
| Category A specific deduction | 8.54 × EUR 537.13 gives a derived EUR 4,587.09 per employee, capped at gross income. Use compulsory social protection and statutory health contributions instead if higher | 2026 | CIRS art. 25(1)(a) and (2) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs25.aspx and 2026 IAS, GOV.PT https://www.gov.pt/guias/apoio-a-familia/abono-de-familia |
| IFICI special rate on net Category A and B income from a qualifying activity | 20% for 10 consecutive years | 2026 | EBF art. 58-A(2): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf58a.aspx |
| IFICI look-back | Not resident in any of the 5 previous years | 2026 | EBF art. 58-A(1) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf58a.aspx |
| Leaver kept resident for the whole year | More than 183 days in the year, plus Portuguese-taxable income after leaving | 2026 | CIRS art. 16(14): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs16.aspx |
| Leaver test: foreign tax at least this share of the Portuguese tax (non-EU/EEA) | 60% | 2026 | CIRS art. 16(15)(b) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs16.aspx |
| National moving to a listed low-tax place | Resident in the year of the move and 4 more years | 2026 | CIRS art. 16(6) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs16.aspx |
| IRC exit tax, EU/EEA move | Pay in full, or in 5 equal yearly instalments with interest at the late-payment rate | 2026 | CIRC art. 83(2)(c) and (3): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc83.aspx |
| Bank guarantee if AT fears non-collection | Tax plus 25% | 2026 | CIRC art. 83(4) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc83.aspx |
| Parent-Subsidiary exemption on dividends to an EU, EEA or treaty parent | Holding at least 10%, held 1 year | 2026 | CIRC art. 14(3): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc14.aspx (detail in `pt-corporate-tax`) |
| Interest and Royalties Directive exemption | Direct holding of at least 25%, held 2 years without interruption | 2026 | CIRC art. 14(12) and (13)(b) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc14.aspx |
| Treaty relief form (21-RFI) validity | At most 1 year, ending earlier if the certified tax period ends first. For individuals, count from certification by the residence authority or issue of the document, as applicable. The directive interest and royalties form (MOD. 01-DJR) lasts at most 2 years per contract | 2026 | CIRC art. 98(3): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc98.aspx; CIRS art. 101-C(4) for individuals; AT instructions for form 21-RFI |
| A1 posting, EU rules | Up to 24 months; longer only by exception agreement | 2026 | GOV.PT, posting workers to EU countries: https://www.gov.pt/guias/destacamento-de-trabalhadores-para-paises-da-uniao-europeia; Your Europe: https://europa.eu/youreurope/business/human-resources/cross-border-posted-workers/posting-staff-abroad/index_en.htm |

## The taxable base

**Non-resident individuals: gross or net?** The 25% and 28% final withholding rates apply to gross income. Pensions are the exception: the art. 53 deduction comes off first (art. 71(8)). Rent is assessed on the net amount after the costs actually borne, paid and documented under art. 41: mandatory condominium charges and qualifying IMI/stamp tax are conditional; finance costs, depreciation, furnishings/comfort items and AIMI are excluded (see `pt-irs-employees-investment`). Rent withholding is on gross payments, not this net assessment base. Art. 78(5) generally restricts those personal tax credits to residents; art. 17-A(4) supplies the specified exception, not an unrestricted credit entitlement.

**Non-resident individuals: gains on shares and securities.** First check whether a treaty stops Portugal taxing the gain. Then check EBF art. 27(1): it exempts gains on shares and other securities made by a person with no domicile in Portugal and no Portuguese permanent establishment to which the gain belongs. For individuals, the exemption does not apply to:

- a person domiciled in a place on the government's list of clearly more favourable tax regimes (art. 27(3)(a));
- shares in a Portuguese-resident company whose assets are more than 50% property in Portugal, or in a holding company that controls Portuguese-resident companies of that kind (art. 27(3)(b));
- shares or similar rights in a foreign entity if, at any time in the previous 365 days, more than 50% of their value came directly or indirectly from property in Portugal. Property used in an agricultural, industrial or commercial activity other than buying and selling property does not count (art. 27(2)(d)).

If the gain is taxable in Portugal and not exempt, the normal rate is 28% on the positive balance of the year's gains and losses (CIRS art. 72(1)(c)). Two exceptions:

- **Held under 365 days.** The balance must be added to other income and taxed at the art. 68 bands if taxable income, including that balance, reaches the top band, which starts above EUR 86,634 and is 48% in 2026 (art. 72(14)). Art. 22(3)(a) keeps this rule for non-residents, and the rate is then set on all income, foreign included (art. 22(10)). The articles read do not say how a non-resident's taxable income is measured for the top-band test.
- **Listed securities and open funds held over 2 years.** Part of the balance is left out: 10% if held more than 2 and less than 5 years, 20% from 5 to less than 8 years, 30% from 8 years (art. 43(5), wording of Lei 31/2024). This does not cover balances under art. 43(3), the rule for unlisted micro and small companies, or art. 72(18)(b) and (c). See `pt-irs-employees-investment`.

Before applying either exception: Check this point with one of our partner accountants.

**Option 1: art. 17-A (resident rules, 90% test).** A resident of another EU or EEA state (with exchange of information) whose Portuguese income is at least 90% of their worldwide income for the year may opt to be taxed as an unmarried resident (art. 17-A(1)). Spouses who are not legally separated, or partners in an equivalent situation under article 14, can elect joint taxation if both are resident in a qualifying EU or EEA state with tax information exchange, the household's Portuguese income is at least 90% of its total, and both opt (art. 17-A(2)). How it works:

1. Compute taxable income under the normal rules, including the foreign income.
2. Find the art. 68 rate for that total.
3. Apply the statutory rates corresponding to that worldwide taxable income to the Portuguese income that a resident would aggregate (art. 17-A(3)). Do not simply apply the highest marginal band to all Portuguese income.
4. Apply art. 17-A(4)'s credits only up to the assessed tax, for the specified own/dependant and eligible ascendant or collateral expenses, including its EUR 475 income condition where relevant, and only if the residence state cannot take them into account.
5. Nonresident withholding continues subject to any applicable treaty or other binding international agreement. It counts as a payment on account for income included in aggregation (art. 17-A(5)).

The option is made in the Modelo 3, within the normal filing period, with proof of the conditions (art. 17-A(6)). AT may ask for documents, to be supplied within 30 days (art. 17-A(7)).

**Option 2: art. 72(15) and (16) (no 90% test).** A resident of another EU state or an EEA state with tax information exchange may opt to have the art. 72(1)(b) and (e) income and the art. 72(6) income taxed at the art. 68 rate that would apply to a resident, worked out on all their income, including foreign income. Art. 72(1)(e) is rent not covered by art. 72(2), that is non-residential rent. Art. 72(6) covers Portuguese permanent establishment income and, where legally outside withholding, Portuguese employment income, business and professional income including isolated acts, and pensions under article 71(4)(a) and (c). Art. 72(15) does not list art. 72(2), so residential rent cannot use this option; whether article 17-A permits aggregation of residential rent remains unconfirmed here.

**Option 3: refund under art. 71(11) to (13).** A resident of another EU state or an EEA state obliged to provide equivalent tax administrative cooperation who suffered final withholding on salary, directors' fees, royalties, business income, services, pensions or performers' fees (art. 18(1)(a) to (d), (f), (m) and (o)) may reclaim the excess of tax withheld and paid over the tax at the art. 68 bands on all their income. Up to the amount of the income, deduct documented costs necessary to earn it and related directly and exclusively to the Portuguese income, or the article 25 deduction for employment income (art. 71(12)). The request goes to AT within two years counted from the end of the calendar year after the year the income arose. AT refunds by the end of the third month after the month the full proof is presented, or pays interest (art. 71(13)). AT informs the state of residence (art. 71(16)).

**Which to use.** Compare complete permitted computations, including the actual source, category, net base, available exemptions/reductions and credits. A high marginal band or a small Portuguese amount alone does not determine the better route. As a first check on the same net income and before credits, the resident bands cost less only when the average art. 68 rate on worldwide taxable income is below the flat rate that actually applies to that income. That is 25% or 28%, but for housing rent it can be 10% (EBF art. 45-C) or a reduced long-lease rate of 15%, 10% or 5% before any further reduction (art. 72(3) to (5)). Settle the rent rate first: bands that beat 25% can still cost more than 10%. Example 1 retains a conditional comparison, not a confirmed election.

**Residential rent: check the 2026 amendment first.** EBF art. 45-C(1), added by DL 97/2026 with effect from 1 January 2026, sets 10% for income through 31 December 2029 from contracts exclusively for housing within the prescribed moderate monthly rent limit, unless a lower rate applies. The initial limit is 2.5 × the [2026 mainland minimum wage](https://files.diariodarepublica.pt/1s/2025/12/24900/0001400016.pdf) of EUR 920 (DL 139/2025 arts. 2 and 3) = EUR 2,300 (DL 97/2026 art. 2(2)(a)). Check for any later cap update. Count all consideration, including the specified linked furniture/equipment/accessory services and co-tenant amounts; for the annual test divide by the actual number of months elapsed in that year (DL 97/2026 art. 3). Do not invent twelve months from an annual rent figure. Art. 101(1)(f) also gives 10% withholding for qualifying Category F rent.

For permanent-housing long leases, the art. 72(3) reductions include two points for each equal-duration renewal, capped at ten renewal points. Art. 72(23) bars the reductions for post-2023 contracts above the specified local/typology limit by more than 50%; art. 72(24) provides an extra five-point reduction where a new qualifying contract's rent is at least five percent below the previous contract. Landlord-caused early termination requires regularisation based on actual elapsed duration plus interest (art. 72(20)). From 1 September 2026, references to the rent limits of the former rental support programme or of Portaria 176/2019 mean the maximum monthly rents of the new affordable-rent scheme, RSAA (DL 97/2026 arts. 14(b) and 18(1)). If the applicable contract/date/local-cap outcome is not established, do not claim a reduction: Check this point with one of our partner accountants.

**Arrivals: IFICI.** A person who becomes resident under art. 16(1) and (2), was not resident in any of the five previous years, and works in an activity in EBF art. 58-A(1) may be taxed at 20% on net Category A and B income from that activity for ten consecutive years, or may opt to aggregate (art. 58-A(2)). It is barred for anyone who benefits or has benefited from NHR, opted for the art. 12-A returning-resident regime, or used IFICI before (art. 58-A(10) and (12)). Income from jobs covered by article 22(2)(c) of the Investment Tax Code is excluded under EBF article 58-A(11). Establish the activity, qualification and company reference year. For letter (c)(ii), the Annex II main activity and at least 50% exports must relate to the year functions start or either of the preceding two years. Annual residence/activity and the fixed ten-year clock apply; late registration uses only the remaining period. The activity lists, qualifications, following-15-January application rule, company verification and AT checks are in `pt-nhr-ifici`; no final altered 2027 timetable is assumed.

**Companies leaving: the IRC exit tax (CIRC art. 83).** When a company with its seat or effective management in Portugal moves its residence abroad, the difference between the market value and the tax value of all its assets, whether or not shown in the accounts, is taxed in the period in which it ceases (art. 83(1)). The retained-Portuguese-PE exception requires effective attribution and contribution to its taxable profit **and the carry-over fiscal-value conditions of art. 74(3)** (art. 83(10)); art. 74(4)'s continuity rules also apply. Earlier tax losses are usable only under the applicable conditions, not as an automatic unrestricted deduction (art. 83(12)). The art. 73(10) anti-avoidance exclusion applies through art. 83(13). For a move to another EU state, or to an EEA state with a tax-recovery assistance agreement equivalent to Directive 2010/24/EU:

- the tax on the net gain may be paid in full with the return, or in five equal yearly instalments, starting in the period of the move (art. 83(2));
- instalments carry interest at the late-payment rate from the day after the normal payment deadline (art. 83(3));
- the option is made in the return for the period of cessation, with a form listing the assets; AT may ask for a bank guarantee of the tax plus 25% (art. 83(4));
- the first instalment is due by the cessation-return deadline: ordinarily the last day of the third month after cessation under CIRC art. 120(3), with its prior-return condition. Later instalments fall due by the last day of May, even if not a working day (art. 83(7)).

The instalments stop if the assets are sold, cease or leave the activity, or are moved outside the EU/qualifying-EEA collection-assistance perimeter: the tax on those assets is due by the end of May of the next year (art. 83(16)(a) and (b), (17)(a)). If that payment is missed, all the instalments fall due at once (art. 83(18)(a)). If the company subsequently moves outside the EU/qualifying-EEA collection-assistance perimeter, all remaining tax is due by the date of the move (art. 83(16)(c), (17)(b)). Insolvency or liquidation makes every instalment due (art. 83(16)(d), (19)). The art. 83(15) shareholding route is confined to the specified EU/qualifying-EEA residence transfer and requires all art. 51-C conditions at cessation; it is not an automatic exemption. The printed wording of art. 83(9) and the later-transfer triggers in (16)(c)/(17)(b) need particular care for a subsequent move within the EEA: continuation of an existing plan on such a move is not established here. Check this point with one of our partner accountants.

**Permanent establishments.** Art. 83 applies with the necessary adaptations when a non-resident company's Portuguese permanent establishment stops trading or its attributed assets are moved out of Portugal (CIRC art. 84(1)). The five-instalment option applies if the assets go to another EU or qualifying EEA state (art. 84(2)).

**Individuals leaving.** The specific crypto provision treats loss of residence as a sale of crypto (CIRS art. 10(25), numbered art. 10(22) before Decreto-Lei 97/2026; the income is the positive difference between departure market value and acquisition value including necessary acquisition expenses actually borne, art. 43(12); see `portugal-crypto-tax`).

A second rule covers gains you deferred earlier. If you were not taxed at the time on a share exchange, a merger or division, or the transfer of your whole business to a company in return for its shares (CIRS art. 38), that deferred gain is taxed in the year you stop being resident (art. 10-A(1)). For a share exchange, or a merger or division where you received shares, the gain is the market value of the shares received less the acquisition value of the old ones. For a merger or division without new shares, and for a business transferred to a company, it is the real value of the shares less the acquisition value the law gives them. If you leave within five years of transferring the business to the company, the gain can be treated as category B business income instead (arts. 10-A(2) and 38(3)).

If you move to another EU state, or to an EEA state bound to tax cooperation equivalent to the EU's, you can pay that tax in one of three ways (art. 10-A(3)):

- in full, with the return for the year;
- holding by holding, in the year after each one is sold, transferred or extinguished. If you choose this option, an official form is also due every year (art. 10-A(3)(b) and (6));
- in five equal yearly instalments, by the end of August of the year the return is filed and of each of the next four years (art. 10-A(8)).

The second and third options carry interest at the late-payment rate. Choose in the return for the year you left, and file the official form listing the shares by 31 August of the following year. AT may ask for a bank guarantee of the tax plus 25% if it has good reason to fear non-payment (art. 10-A(4) and (5)). Missing one instalment makes the rest due at once (art. 10-A(9)). If you later move outside the EU and the EEA states with exchange of information, the unpaid tax and interest fall due (art. 10-A(10)).

Articles 10 and 10-A contain no other charge triggered only by leaving. This skill did not search the rest of the code. For any other asset: Check this point with one of our partner accountants.

## Deadlines and filing

| What | When | Source |
|---|---|---|
| Tell AT about a change of residence status (arriving or leaving) | Within 60 days of the change | LGT art. 19(5): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt19.aspx |
| Modelo 3 for 2026 income (non-residents with Portuguese income not fully taxed by final withholding, art. 17-A elections, split-year returns) | 1 April to 30 June 2027 | CIRS art. 60(1): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs60.aspx |
| Split year | One return for each residence status, subject to the general filing exemptions in art. 58 | CIRS art. 57(6) |
| IFICI request for a 2026 arrival | Nominal general-rule deadline 15 January 2027; no altered future timetable assumed | Portaria 352/2024/1 art. 2(1), via `pt-nhr-ifici` |
| Withheld IRC paid to the State | By the 20th of the month after the deduction | CIRC art. 94(6) |
| Form 21-RFI and residence certificate received by the Portuguese withholding agent | By the deadline for paying over the tax that would have been withheld | CIRC art. 98(2) |
| Refund claim (forms 22-RFI to 24-RFI) where tax was withheld in full | Claim within 2 years of the end of the year of the taxable event unless the treaty allows longer. Include proof of residence and liability to income tax there for the period. AT has 1 year from submission of the claim and all required evidence. The clock stops during delays attributable to the claimant. Late refunds accrue interest at the compensatory rate | CIRC art. 98(7)–(10) and CIRS art. 101-C(7)–(10) for individuals; the longer treaty period is in the instructions on forms 22-RFI to 24-RFI |
| Art. 71(11) refund of excess withholding (EU/EEA individuals) | Within 2 years from the end of the year after the income arose | CIRS art. 71(13) |
| Individual leaving with a deferred share gain who chose to pay later | Form listing the shares by 31 August of the year after the move. Instalments by the end of August of the year the return is filed and of each of the next four years | CIRS art. 10-A(5) and (8): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs10a.aspx |
| IRC exit tax instalments | First by the cessation-return deadline; then by 31 May each year, even if not a working day | CIRC art. 83(7) |

For non-resident income reporting, CIRS art. 119(7), incorporated for IRC withholding by CIRC art. 128, sets the general Modelo 30 deadline at the end of the **second month** following the applicable payment, maturity (including presumed maturity), disposal, liquidation or quantification event. Use the actual statutory trigger, not automatically the remittance month.

**Treaty relief at source.** Use **21-RFI** to request full or partial relief. The Portuguese withholding agent must receive the completed form and certificate by the remittance deadline. For share dividends and interest on debt securities, give the form to the intermediary that holds the securities account. It forwards the form to the withholding agent. Obtain a certificate from the other state's competent authority confirming tax residence for the period and liability to income tax there (CIRC art. 98(2)(a) and CIRS art. 101-C(2)). The Portuguese withholding agent keeps the originals of the form and certificate (AT ruling 18800/2020, para. 4). An ordinary emailed copy does not establish that the withholding agent holds the original. Check any electronic original or exceptional procedure separately.

**Validity.** The 21-RFI expires at the earlier of the one-year limit and the end of the certified tax period. Under CIRC art. 98(4), a central bank or government agency domiciled in a treaty country supplies the proof once. Notify the payer immediately of any change affecting relief.

**Treaty refunds.** Send the appropriate form and residence evidence to AT's Direção de Serviços de Relações Internacionais. Use **22-RFI** for share dividends and interest on debt securities, **23-RFI** for royalties and other dividends and interest, and **24-RFI** for other income. The limit is two years from the end of the year of the taxable event (CIRC art. 98(7)). The forms allow longer where the treaty sets a longer period, so check the treaty.

**EU directives.** The Interest and Royalties Directive uses **01-DJR** for relief at source and **02-DJR** for a refund. For the Parent-Subsidiary exemption, give the payer proof before the distribution is made available. For the conditions in CIRC art. 14(3)(a) and (b), provide a declaration confirmed and authenticated by the parent's tax authority under art. 14(4). The treaty forms do not replace that declaration. A payer who pays income to non-residents reports it on Modelo 30 (AT forms page).

**Tax representative and the NIF.** Subject to the exceptions below, a non-resident with income subject to IRS, and a resident who leaves Portugal for more than six months, must appoint an individual or legal person resident or seated in Portugal (CIRS art. 130(1); LGT art. 19(6)). The appointment is made in the declaration that registers the tax number (NIF), or the start or change of activity, and must expressly record the representative's acceptance (CIRS art. 130(3)). It is optional for EU residents or qualifying EEA residents with equivalent administrative cooperation (art. 130(2); LGT art. 19(8)). Outside the EU and EEA it is also not needed if the person signs up for electronic notifications (the morada única digital, the Portal das Finanças notification service, or an electronic mailbox) (LGT art. 19(15)). The electronic-notification exception does not cover legal entities/equivalents ceasing activity. If a taxpayer resident outside the EU and EEA cancels that sign-up, the cancellation takes effect only once a tax representative has been appointed (LGT art. 19(16)). Where a representative is actually required and missing, the Codes restrict notices (while allowing access at the competent service), and LGT art. 19(7) makes exercise of the specified rights conditional on appointment. Do not impose those restrictions on an exempt person. Non-resident companies with Portuguese income and no permanent establishment have their own population, EU/qualifying-EEA exception and express-acceptance rules in CIRC art. 126.

**Social security for EU postings.** Check the A1 route before departure. For an employee sent from Portugal to another EU country for up to 24 months, the [employer requests the A1](https://www.gov.pt/guias/destacamento-de-trabalhadores-para-paises-da-uniao-europeia) through Segurança Social Direta. The decision, accepted or refused, arrives in the message box there. The posting conditions below come from [European Commission guidance](https://employment-social-affairs.ec.europa.eu/policies-and-activities/moving-working-europe/network-legal-experts-moves/z-social-security-coordination-faqs/z-social-security-coordination-faqs-p_en), sections 48.1, 50.2, 50.5 and 50.12, unless another source is named.

- **Nationality.** The EU rules extend to third-country nationals who legally reside in a Member State and are in an intra-EU situation. That extension does not apply in relations with Denmark, Liechtenstein, Iceland, Norway or Switzerland. It does not affect refugees, stateless persons or family members of EU nationals, who are covered in their own right. For a third-country national going to one of those countries: Check this point with one of our partner accountants.
- **Worker.** Coverage in the sending state is required before the posting. One month generally suffices. Ask for an individual assessment if coverage was shorter. The worker must not replace another posted person. A direct relationship with the sending employer must last throughout, and the work must be done on its behalf. Look at who is responsible for recruitment, contract, pay and dismissal, and who decides the nature of the work. Payment by the host alone does not rule out posting. Update the [work-accident insurance policy](https://www.gov.pt/guias/destacamento-de-trabalhadores-para-paises-da-uniao-europeia). A temporary employment agency needs an [IEFP licence](https://www.iefp.pt/cs/empresas-trabalho-temporario).
- **Employer.** The employer must ordinarily perform substantial activities in Portugal, beyond purely internal management. Turnover in Portugal of about 25% of the total may suffice as an indicator. A lower share calls for closer scrutiny. Other indicators include the registered office, where staff are recruited and where client contracts are concluded.
- **Self-employed.** The person must habitually carry out substantial activities in Portugal, before the posting. Two months of prior activity generally suffices, and a shorter period needs an individual assessment. They must stay able to resume the activity on return, and the work abroad must be similar.
- **Longer than 24 months.** The employer applies on form [RV1020-DGSS](https://www.gov.pt/guias/destacamento-de-trabalhadores-para-paises-da-uniao-europeia) with reasons and proof of work-accident insurance. The same form is used when another posting condition is not met, such as too little activity in Portugal. An extension is [not automatic](https://europa.eu/youreurope/business/human-resources/cross-border-posted-workers/posting-staff-abroad/index_en.htm). It needs the agreement of the authorities in both countries and must be [in the worker’s interest](https://europa.eu/youreurope/citizens/work/work-abroad/posted-workers/index_en.htm).
- **Work in several states.** This is a separate assessment. The request goes to the responsible body in the state of residence. In Portugal that is the Unidade de Coordenação Internacional, on [form RV1018](https://www.gov.pt/guias/destacamento-de-trabalhadores-para-paises-da-uniao-europeia). Do not assume remote work is an ordinary posting.
- **Posting into Portugal.** The A1 comes from the social security institution of the country [where the worker is insured](https://europa.eu/youreurope/business/human-resources/cross-border-posted-workers/posting-staff-abroad/index_en.htm).

In Segurança Social Direta, the employer uses the service named [Destacamento de trabalhadores](https://www.gov.pt/guias/destacamento-de-trabalhadores-para-paises-da-uniao-europeia). Official guides show it under different menus, so look for it by name. GOV.PT sends the remaining cases to form RV1018-DGSS. These steps come from GOV.PT, read on 28 December 2026, not from the text of Regulation 883/2004. Coverage, nationality, telework, bilateral-agreement and extension questions are not settled here: Check this point with one of our partner accountants. Rates remain in `pt-social-contributions` and `portugal-payroll`.

## Penalties and interest

- **Late or missing return:** basic fine of EUR 150 to EUR 3,750 (RGIT art. 116(1)), with the art. 116(3) exception where art. 58 dispenses the return; this is not an assessed fine. Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit116.aspx
- **Late tax-number update by an individual** (for example, not reporting a change of residence status and address): fine of EUR 75 to EUR 375 (RGIT art. 117(4)). Late start, change or cessation of activity declarations: EUR 300 to EUR 7,500 (art. 117(2)). Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit117.aspx
- **Payer withheld tax and did not pay it over:** fine from the amount due to twice that amount; if negligent, 15% to half the amount (RGIT art. 114(1) and (2)). The same statutory rules cover tax that should have been withheld and was not (art. 114(4)); apply the non-criminal condition, statutory maxima and corporate art. 26 rules where applicable. Do not treat the stated percentages as an automatic final bill. Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit114.aspx
- **Payer applied treaty or directive relief without the proof on time:** the payer owes all the tax that should have been withheld (CIRC art. 98(5)). It can escape that liability, but not the fine, by later producing the proof (art. 98(6)).
- **Waiver/reduction:** RGIT art. 29 has separate routes: the specified five-year record, or the cumulative no-effective-revenue-loss and remedied-failure route with its request/cure defence-period deadline. Failure to deliver tax always causes revenue loss for that provision. Do not assume a fine is payable or waived solely from the base range.
- **Exit tax instalment missed:** all remaining instalments fall due at once and AT starts enforcement (CIRC art. 83(8)).
- **Interest.** For compensatory interest, check attributable delay, the daily calculation period and the applicable limits under LGT art. 35. The legal rate is [4% a year](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/portaria_291_de_8_de_abril_de_2003_serie_i_b.pdf) (Portaria 291/2003, n.º 1). Ordinary late-payment interest under LGT art. 44 is [7.221% from 1 January 2026](https://files.diariodarepublica.pt/2s/2026/01/001000000/0010800108.pdf) (Aviso 18/2026/2). For tax due under a final court decision, twice the ordinary rate applies from the end of the voluntary execution period until payment. Use the rate for the actual period and do not assume a 2027 rate. Exit tax instalments carry late-payment interest under CIRC art. 83(3). See `pt-irs-employees-investment`.

## Cross-border points

- **Treaties come first for withholding.** No Portuguese withholding, or a reduced rate, applies where a treaty gives Portugal no taxing right or a limited one, but only if the 21-RFI and proof of residence and liability to income tax there for the period reach the Portuguese withholding agent in time (CIRC art. 98(1) and (2); CIRS art. 101-C(1) to (3) for individuals). Relief at source can also come from domestic law, such as the CIRC art. 14 directive exemptions (art. 98(1)).
- **Dividends to companies.** Exempt under CIRC art. 14(3) only with the full CIRC art. 14(3) conditions: a subject/not-exempt, non-transparent Portuguese payer; qualifying EU/EEA-cooperation/treaty-information-exchange recipient, subject and not exempt from the specified tax; treaty recipients' legal tax rate at least 60% of the Portuguese general rate; qualifying at-least-10% capital/voting holding uninterrupted for the preceding year; residence, proof and anti-abuse/RCBE conditions. Otherwise 25% (art. 87(4)), or 35% to a listed low-tax place (art. 87(4)(i)). See `pt-corporate-tax` for the full conditions and the anti-abuse rule.
- **Interest and royalties to EU associated companies.** Check that the payer is a Portuguese-resident commercial company, civil company in commercial form, cooperative or public enterprise, or the Portuguese PE of a company from another EU state. The beneficial owner must be a qualifying company in another EU state or an eligible PE there of an EU company. The recipient company must have a listed form, be liable without exemption to a prescribed profits tax and be resident in the EU without treaty residence outside it. A direct holding of at least 25% in either direction, or by a third company directly in each, must run uninterrupted for at least 2 years in each of these cases (CIRC art. 14(12) and (13)(b), Directive 2003/49/EC). Payments by a PE must be deductible costs of its activity. For a receiving PE, the underlying right must be connected to the activity and the income taxable in its attributable profits. Relief is barred if third-country residents directly or indirectly hold a majority of the recipient company's capital or voting rights, unless the ownership chain is shown to have no main purpose of reducing withholding (art. 14(15)(a)). For specially related parties under article 63(4), including common links to a third party, relief excludes the excess over the amount independent parties would have agreed (art. 14(15)(b)). For eligible Portuguese and Swiss companies or PEs, check article 15 of the EC–Switzerland agreement and the adapted requirements of CIRC article 14(13)–(15) before applying relief under article 14(16). The directive form lasts at most 2 years per contract, and the recipient must tell the payer immediately if the conditions stop being met (art. 98(3)(a)). Only a central bank or government agency in a treaty country gives the proof once, without renewal (art. 98(4)).
- **Individuals moving out** stay liable in Portugal on Portuguese-source income after leaving (art. 15(2)). Check art. 16(14) before treating the year as split.
- **Residents' foreign income:** `pt-foreign-source-treaties`.
- **Transfer of assets between a head office and a permanent establishment** is valued at arm's length: `pt-transfer-pricing`.

## Worked examples

### Example 1: non-resident landlord, 25% flat rate or the art. 17-A option

Claire lives in France and is tax resident there. In 2026 she lets her Lisbon flat under a 3-year residential lease for EUR 14,400 gross. She pays EUR 1,400 of IMI and condominium charges, so net Category F income is EUR 13,000. Her tenant is a private individual, so nothing is withheld. Her only other income is a French pension of EUR 1,000.

1. **The 90% arithmetic.** Portuguese income is 14,400 / (14,400 + 1,000) = 93.5% of her total. That exceeds 90%; on the stated net figures it is 13,000 / 14,000 = 92.86%, also above 90%. The gross/net interpretation is not resolved for borderline cases; the separate residential-aggregation condition below remains necessary.
2. **Ordinary-rate benchmark.** The original 25% × 13,000 = EUR 3,250.00 remains the art. 72(2) benchmark, assuming the EUR 1,400 satisfies art. 41. It is not necessarily Claire's applicable tax: qualifying EBF art. 45-C rent is 10% × 13,000 = EUR 1,300.00. The facts do not specify the actual months or all consideration needed to establish the moderate-rent test; do not invent them.
3. **Art. 17-A.** For illustration only, suppose Claire could aggregate this rent under articles 17-A and 72(2) and (13). This has not been established. Compare the ordinary 25% benchmark with the conditional 10% case before considering this hypothetical calculation. Taxable income includes foreign income. Her pension of EUR 1,000 is below EUR 4,587.09, so the art. 53 deduction removes all of it. Taxable income is EUR 13,000, all Portuguese. Tax = 12,587 x 13.212% + (13,000 - 12,587) x 20.70% = EUR 1,748.49.
4. **Result: conditional arithmetic only.** EUR 3,250.00 − EUR 1,748.49 = EUR 1,501.51 is the original benchmark difference, **not a confirmed election saving**. The art. 17-A/72 residential-aggregation interaction remains unestablished here, so do not make that election or promise this outcome from the illustration. If the actual 10% conditions are established, EUR 1,300.00 is EUR 448.49 below the illustrated EUR 1,748.49. Check this point with one of our partner accountants. The ordinary filing route is a Modelo 3 between 1 April and 30 June 2027 with Anexo F; any permitted election needs the required French-residence/worldwide-income proof. If she has health or other expenses that France does not allow, she may also claim the art. 78 deductions (art. 17-A(4)). French taxation of the rent is outside this Guide.

```oa-check
name: PT non-resident landlord, 25% flat vs art. 17-A resident bands, 2026
inputs:
  rent_gross: 14400
  rent_costs: 1400
  foreign_pension: 1000
  pension_deduction: 4587.09
  flat_rate: 0.25
  band2_top: 12587
  band2_avg: 0.13212
  band3_rate: 0.207
steps:
  - share_pt: rent_gross / (rent_gross + foreign_pension)
  - net_rent: rent_gross - rent_costs
  - flat_tax: net_rent * flat_rate
  - pension_taxable: max(foreign_pension - pension_deduction, 0)
  - taxable: net_rent + pension_taxable
  - tax_17a: round(band2_top * band2_avg + (taxable - band2_top) * band3_rate, 2)
  - saving: flat_tax - tax_17a
expected:
  share_pt: 0.9351
  net_rent: 13000
  flat_tax: 3250.00
  taxable: 13000
  tax_17a: 1748.49
  saving: 1501.51
tolerance: 0.01
```

### Example 2: arriving on 1 July 2026, split year and the IFICI test

Mark is British. He has never lived in Portugal. He arrives in Lisbon on 1 July 2026, signs a long lease on a flat that day, sleeps in Portugal every night to 31 December, and starts work as a software engineer for a Portuguese company on 1 July. The company's main business code is on the Portaria 352/2024/1 Annex II list and it exports more than 50% of its turnover. Mark holds a master's degree and has six years' experience. His Portuguese gross salary for July to December 2026, including the pro-rata holiday and Christmas subsidies, is EUR 42,000. His employee social security at 11% is EUR 4,620. His UK salary for January to June was EUR 40,000.

1. **Residence.** Days of presence in 2026 = 31 + 31 + 30 + 31 + 30 + 31 = 184, which is more than 183. He also has a habitual home from 1 July. He was not resident on any day of 2025, so he is resident from 1 July 2026, his first day of presence (art. 16(3)).
2. **Split year.** For 1 January to 30 June he is non-resident. **If the earlier UK salary has no Portuguese-source connection under art. 18**, it is outside Portuguese tax (art. 15(2) and (3)). From 1 July he is taxed on worldwide income. Art. 57(6) requires one return for each residence status, subject to the general filing exemptions. All his Portuguese-taxable 2026 income falls in the resident part.
3. **IFICI entry test.** He became resident under art. 16(1). He was not resident in 2021 to 2025. ICT specialists (CPP code 25) are an Annex I profession. He has a master's plus three or more years' experience. For the employer's letter (c)(ii) condition, verify that the stated export ratio relates to the year he starts or either of the preceding two years. Verify the prescribed level-8 or level-6-plus-three-documented-years qualification/equivalence; do not infer formal acceptance merely from the word master's. Check the NHR, article 12-A and prior IFICI bars and exclude pay for a job covered by Investment Tax Code article 22(2)(c). On those conditions he may be eligible under EBF art. 58-A(1)(c)(ii), with company verification and the remaining AT checks; no grant is assumed. He must register by 15 January 2027. If he registers late, IFICI starts only in the year he registers (art. 58-A(7)).
4. **Net Category A income.** Social security of EUR 4,620 is more than 8.54 × [EUR 537.13](https://www.gov.pt/guias/apoio-a-familia/abono-de-familia) = EUR 4,587.09, so the deduction is EUR 4,620 (art. 25(2)). Net income = 42,000 - 4,620 = EUR 37,380.
5. **IFICI tax:** 20% x 37,380 = EUR 7,476.00.
6. **General rates, for comparison:** 29,397 x 20.136% + (37,380 - 29,397) x 34.60% = 5,919.38 + 2,762.12 = EUR 8,681.50.
7. **Result.** For 2026 the conditional separate-taxation comparison gives EUR 8,681.50 − EUR 7,476.00 = EUR 1,205.50 before credits and other household elections. Eligibility and total household savings remain unconfirmed. The minimum-existence deduction does not apply on either route: his gross income is above 2.2 × 14 × [EUR 537.13](https://www.gov.pt/guias/apoio-a-familia/abono-de-familia) = EUR 16,543.60 (art. 70(4)(a)). He must tell AT about the change of status within 60 days (LGT art. 19(5)).

```oa-check
name: PT arrival 1 July 2026, 183-day count and IFICI 20% vs 2026 bands
inputs:
  pt_salary: 42000
  ss_rate: 0.11
  ias: 537.13
  ifici_rate: 0.20
  band5_top: 29397
  band5_avg: 0.20136
  band6_rate: 0.346
steps:
  - days_present: 31 + 31 + 30 + 31 + 30 + 31
  - over_183: days_present - 183
  - ss: pt_salary * ss_rate
  - specific_deduction: max(round(8.54 * ias, 2), ss)
  - net_a: pt_salary - specific_deduction
  - ifici_tax: net_a * ifici_rate
  - general_tax: round(band5_top * band5_avg, 2) + round((net_a - band5_top) * band6_rate, 2)
  - saving: general_tax - ifici_tax
expected:
  days_present: 184
  over_183: 1
  specific_deduction: 4620.00
  net_a: 37380.00
  ifici_tax: 7476.00
  general_tax: 8681.50
  saving: 1205.50
```

## Ask the client first

1. For each year in question: the exact dates in and out of Portugal (nights spent), and whether you had a home available in Portugal. (Residence and the first or last day of residence.)
2. Were you resident in Portugal on any day of the previous year, or in any of the last five years? Have you ever had NHR, IFICI or the art. 12-A regime? (Art. 16(3), IFICI eligibility.)
3. Where are you tax resident now, and do you hold a residence certificate from that country? Is it in the EU or EEA? (Treaty relief, the art. 17-A and 72(15) options, the need for a representative.)
4. List all your income for the year by type and country, Portuguese and foreign. (The 90% test and the band rate on worldwide income.)
5. If you are leaving: will you have Portuguese-taxable income after the day you leave, and do you plan to come back next year? Do you hold crypto, or shares from an earlier tax-deferred share exchange, merger, division or transfer of your business to a company? (Art. 16(14) and (16), 10(25) and 10-A.)
6. For a company: is the seat or effective management moving, which assets stay in a Portuguese permanent establishment, and where is the company going? (Exit tax and the five-instalment option.)

## Sources

The dates show when each source was read.

| Source | URL | Read on |
|---|---|---|
| CIRS art. 15, scope of IRS | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs15.aspx | 2026-12-01 |
| CIRS art. 16, residence | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs16.aspx | 2026-12-01 |
| CIRS art. 17-A, option for EU/EEA residents | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs17a.aspx | 2026-12-28 |
| CIRS art. 10, capital gains (crypto on loss of residence, n.º 25) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs10.aspx | 2026-12-24 |
| CIRS art. 10-A, deferred share gains on loss of residence | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs10a.aspx | 2026-12-24 |
| CIRS art. 38, transfer of a business to a company | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs38.aspx | 2026-12-24 |
| EBF art. 27, non-residents' gains on shares and securities | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf-artigo-27-ordm-.aspx | 2026-12-24 |
| CIRS art. 18, income obtained in Portugal | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs18.aspx | 2026-12-01 |
| CIRS art. 22, aggregation (non-residents' property gains, n.º 3(a) and 10) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs22.aspx | 2026-12-24 |
| CIRS art. 25, Category A deduction | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs25.aspx | 2026-12-01 |
| Lei 71/2018, p. 89, CIRS art. 43(2)(a) and (b), public support and inclusion | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_71_2018.pdf | 2026-12-20 |
| Lei 24-D/2022, pp. 92 and 96–97, CIRS art. 43, property balance and crypto exit | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_24_D_2022.pdf | 2026-12-20 |
| Lei 31/2024, art. 2, CIRS art. 43, securities and renumbering | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_31_2024.pdf | 2026-12-24 |
| Decreto-Lei 97/2026, p. 8, CIRS art. 43(12), crypto exit calculation | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/decreto-lei-97-2026.pdf | 2026-12-24 |
| AT Circular 20255/2023, para. 4, non-resident property gains from 2023 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/instrucoes_administrativas/Documents/Oficio_circulado_20255_2023.pdf | 2026-12-20 |
| Decreto-Lei 139/2025, arts. 2 and 3, mainland minimum wage from 1 January 2026 | https://files.diariodarepublica.pt/1s/2025/12/24900/0001400016.pdf | 2026-12-28 |
| GOV.PT, 2026 IAS | https://www.gov.pt/guias/apoio-a-familia/abono-de-familia | 2026-12-20 |
| LGT art. 35, compensatory interest | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt35.aspx | 2026-12-28 |
| LGT art. 44, late payment | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt44.aspx | 2026-12-28 |
| Portaria 291/2003, n.º 1, civil legal rate | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/portaria_291_de_8_de_abril_de_2003_serie_i_b.pdf | 2026-12-28 |
| Aviso 18/2026/2 of 2 January 2026, late-payment interest on public debts | https://files.diariodarepublica.pt/2s/2026/01/001000000/0010800108.pdf | 2026-12-28 |
| CIRS art. 53, pension deduction | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs53.aspx | 2026-12-01 |
| CIRS art. 57, returns (two residence statuses) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs57.aspx | 2026-12-01 |
| CIRS art. 60, filing period | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs60.aspx | 2026-12-28 |
| CIRS art. 68. Read for the 2026 bands in the wording of Decreto-Lei 212/2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx | 2026-12-24 |
| Decreto-Lei 212/2026 of 4 November 2026 (AT copy). Read for the new rates of bands 1 to 6 and their effect from 1 January 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto-Lei-212-2026.pdf | 2026-11-28 |
| CIRS art. 70, minimum existence | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs70.aspx | 2026-12-28 |
| CIRS art. 71, final withholding rates and refunds | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx | 2026-12-24 |
| CIRS art. 72, special rates | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx | 2026-12-24 |
| CIRS art. 101, withholding on other categories | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs101.aspx | 2026-12-01 |
| CIRS art. 101-C, treaty relief and refunds for non-resident individuals | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs101c.aspx | 2026-12-01 |
| CIRS art. 130, representatives | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs130.aspx | 2026-12-01 |
| CIRC art. 2, residence of entities | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc2.aspx | 2026-12-01 |
| CIRC art. 4, scope of IRC | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc4.aspx | 2026-12-01 |
| CIRC art. 14, directive exemptions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc14.aspx | 2026-12-28 |
| CIRC art. 83, transfer of residence (exit tax) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc83.aspx | 2026-12-24 |
| CIRC art. 84, permanent establishment ceasing or moving assets | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc84.aspx | 2026-12-28 |
| CIRC art. 87, rates (and Lei 64/2025 transition) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx | 2026-12-01 |
| CIRC art. 94, IRC withholding | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc94.aspx | 2026-12-28 |
| CIRC art. 98, relief and refunds for non-residents | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc98.aspx | 2026-12-24 |
| CIRC art. 126, representation of non-resident entities | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc126.aspx | 2026-12-01 |
| EBF art. 58-A, IFICI | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf58a.aspx | 2026-12-28 |
| LGT art. 19, tax domicile and representative | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt19.aspx | 2026-12-28 |
| RGIT art. 114, 116 and 117, fines | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit114.aspx | 2026-11-27 |
| AT form 21-RFI, relief at source, delivery and validity | https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/modelos_formularios/convencoes_dupla_trib_internacional/documents/rfi_21_uk.pdf | 2026-12-20 |
| AT form 22-RFI, refunds on share dividends and debt securities | https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/modelos_formularios/convencoes_dupla_trib_internacional/Documents/RFI_22_uk.pdf | 2026-12-28 |
| AT form 23-RFI, royalties and other dividends and interest | https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/modelos_formularios/convencoes_dupla_trib_internacional/Documents/RFI_23_uk.pdf | 2026-12-28 |
| AT form 24-RFI, other income | https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/modelos_formularios/convencoes_dupla_trib_internacional/Documents/RFI_24_uk.pdf | 2026-12-28 |
| AT ruling 18800/2020, para. 4, originals required for the Portuguese withholding agent | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/informacoes_vinculativas/DSRI/PIV_Modelo_21_RFI_validade.pdf | 2026-12-20 |
| Order 4727/2009, annexed forms 01-DJR and 02-DJR | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Despacho_4727_2009.pdf | 2026-12-20 |
| AT forms page, double taxation (Mod. 2-RFI, Modelo 30) | https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/modelos_formularios/convencoes_dupla_trib_internacional/Pages/dupla-tributacao-internacional.aspx | 2026-12-01 |
| IEFP, licensing temporary employment agencies | https://www.iefp.pt/cs/empresas-trabalho-temporario | 2026-12-28 |
| GOV.PT, posting workers to EU countries (A1 request, forms RV1018 and RV1020) | https://www.gov.pt/guias/destacamento-de-trabalhadores-para-paises-da-uniao-europeia | 2026-12-28 |
| European Commission, social security coordination FAQs, sections 48.1 and 50.2 to 50.12 | https://employment-social-affairs.ec.europa.eu/policies-and-activities/moving-working-europe/network-legal-experts-moves/z-social-security-coordination-faqs/z-social-security-coordination-faqs-p_en | 2026-12-28 |
| Your Europe, posting staff abroad (businesses) | https://europa.eu/youreurope/business/human-resources/cross-border-posted-workers/posting-staff-abroad/index_en.htm | 2026-12-28 |
| Your Europe, posted workers (citizens) | https://europa.eu/youreurope/citizens/work/work-abroad/posted-workers/index_en.htm | 2026-12-28 |

| DL 97/2026: 2026 EBF art. 45-C moderate-rent rate/withholding and application conditions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/decreto-lei-97-2026.pdf | 2026-12-01 |
| Portaria 352/2024/1: prescribed IFICI profession/qualification, company window and registration | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_352_2024_1.pdf | 2026-12-28 |
| CIRC arts. 73(10)/74(3–4), exit retained-PE continuity and anti-abuse | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc74.aspx | 2026-12-01 |
| CIRC art. 128 and CIRS art. 119(7), non-resident income reporting | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs119.aspx | 2026-12-01 |
| CIRC art. 120(3), cessation return deadline | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc120.aspx | 2026-11-27 |
| RGIT art. 26, corporate limits; art. 29, waiver routes | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit29.aspx | 2026-11-27 |

Not yet confirmed: do not put any of the following into a return as if it were settled.

- Art. 72(13) residential-rent aggregation within an art. 17-A election; the exact gross/net interpretation of the 90% test for borderline facts. Claire's original comparison remains conditional.
- How the top-band test of art. 72(14) measures the taxable income of a non-resident with a share gain on a holding under 365 days.
- Actual IFICI qualification equivalence, export reference year and grant for Mark; the numerical comparison does not establish approval.
- Any charge on an individual who leaves beyond the crypto rule (art. 10(25)) and the deferred share gains rule (art. 10-A).
- Actual foreign social-cover entitlement, nationality/telework/multi-state/extension conflicts and bilateral-agreement outcomes beyond the GOV.PT and EU guidance cited above. The text of Regulation 883/2004 was not read.
- For postings: any maximum total length once an exception is agreed, how a self-employed person files the request, what the work-accident insurance must cover abroad, how Portugal handles the A1 of a worker posted in, and the procedure for third-country nationals going to Denmark.
- The full current listed-state membership and any specific treaty rate, foreign filing or refund result; the general rules above do not establish an individual counterparty's status.
- Whether a given contract meets the local or updated moderate-rent limit, whether AT accepts an electronic original, and the 2027 forms, calendar and interest rates.

For each such outcome: Check this point with one of our partner accountants. General filing exemptions apply to split-status returns; no automatic second empty return is required. The general Modelo 30 deadline is stated above.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-28. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pt-cross-border` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pt-cross-border. If neither is available, confirm every figure against the official source pages cited above before relying on it.
