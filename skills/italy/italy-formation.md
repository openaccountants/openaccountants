---
name: italy-formation
description: Use this skill whenever asked about forming, incorporating, or registering a company in Italy. Trigger on phrases like "set up a company in Italy", "SRL formation", "SRLS", "Camera di Commercio", "Italian company formation", "register a business Italy", "società a responsabilità limitata", "Registro delle Imprese", "partita IVA", "Italian notary", or any question about starting a business entity in Italy. Covers entity types (SRL, SRLS, SPA, SNC, SAS), registration process, capital requirements, costs, post-formation compliance, and bank account opening. ALWAYS read this skill before advising on Italian company formation. The cash-capital, deed and registry method is usable; deed-specific registration-tax classification and company IRAP filing deadlines are withheld outputs.
version: 2.2
jurisdiction: IT
tax_year: 2026
last_updated: 2026-12-03
drafted_by: OpenAccountants
approved_by: pending
depends_on:
  - company-formation-workflow-base
category: formation
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: formation
type: filing-howto
---

# Starting a business in Italy (ditta individuale, partnerships, S.r.l. and S.p.A.)

How to set up a business in Italy: which legal form to pick, the steps from the deed to the Registro delle Imprese, the capital that must be paid in, the VAT number (partita IVA), the ATECO activity code, the INPS and INAIL registrations, and the duties that start once the business exists. Figures here concern 2026 formation. A company's IRES period follows the financial/management year fixed by law or its deed; the calendar year is the statutory fallback where that period is not fixed or spans two or more years (TUIR art. 76). The formation articles were read in their text in force on 1 December 2026. Current chamber instructions support the books concession-tax amounts and payment routes. This is a formation method, not a complete tax-return or foreign-founder eligibility determination.

**Execution boundary.** Use the supported cash-capital, deed and registration method below. Deed-specific registration-tax classification and amounts, and the ordinary company IRAP filing deadline, are withdrawn from its executable outputs. Establish a separately supported tax calculation before paying the deed tax and a separately supported filing instruction for the actual company period before filing IRAP. No figure, exemption or deadline may be inferred from this Guide for those two purposes. The other ordinary outcomes explicitly withheld below (an all-in price, VAT/SdI execution, beneficial-owner filing, bank timing/provider selection, a foreign tax-ID application route and INAIL coverage) also require separate completed instructions before use.


Tax detail lives in other Guides: income tax for individuals and partners in `it-income-tax`, IRAP in `it-irap`, VAT returns in `italy-vat-return`, e-invoicing in `italy-einvoice`, and INPS contributions in `it-inps-contributions`. Where no official page prints a number, this Guide says so and gives none.

## Scope

This skill is the how-to for setting up a business in Italy in 2026: choosing the form (ditta individuale, S.n.c., S.a.s., S.r.l., S.r.l.s., S.p.A.), the deed and capital, registration with the Registro delle Imprese through ComUnica, the VAT number (partita IVA) and ATECO code, the INPS and INAIL registrations, the yearly concession tax on company books, and the first duties after formation.

Who is in: residents and non-residents setting up a sole trade, partnership or company in Italy. Who is out: regulated activities (banks, insurers, investment firms, professions with their own registers), cooperatives, branches of foreign companies beyond the basics, and any cost quote from a notary or chamber. Tax after formation is in `it-income-tax`, `it-ires-corporate-tax`, `it-irap`, `italy-vat-return`, `italy-einvoice` and `it-inps-contributions`.

### Quick reference

| Field | Value | Source |
| --- | --- |---|
| Company registrar | Registro delle Imprese, kept by the local Camera di Commercio | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2330!vig= |
| Key legislation | Civil Code (Codice civile): arts. 2291 and following (S.n.c.), 2313 and following (S.a.s.), 2325 and following (S.p.A.), 2462 to 2483 (S.r.l.), 2463-bis (S.r.l. semplificata); D.L. 1/2012 art. 3 (S.r.l. semplificata costs); D.P.R. 633/1972 art. 35 (VAT registration) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463bis!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;633~art35!vig=2026-06-30 |
| Statutory deed deposit; total formation time not established | The notary must file a company deed within ten days (art. 2330); this is not a completion-time guarantee | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2330!vig= |
| Taxes on an S.r.l. or S.p.A. | IRES and IRAP. The table below gives each rate. The taxes have different bases; do not combine the headline rates into one tax-on-profit rate | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= |
| Tax authority | Agenzia delle Entrate (codice fiscale, partita IVA, tax returns) | https://www.agenziaentrate.gov.it/portale/web/guest/schede/istanze/aa7_10/schedainfo-aa7_10 |

**Company taxes (for detail see `it-irap` and `it-income-tax`)**

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= |  |
| IRES, corporate income tax on taxable total net income, not unadjusted book profit (TUIR art. 77) | 24% | "con l'aliquota del 24 per cento" | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= |

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |  |
| IRAP, regional tax, ordinary rate on the net value of production. Regions may vary it, and some sectors pay a surcharge in 2026 (see `it-irap`) | 3.9% | "l'aliquota del 3,9 per cento" | https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |

Ordinary commercial S.n.c. and S.a.s. are also within IRAP, subject to statutory exclusions such as the agricultural categories, under art. 3(1)(b) of D.Lgs. 446/1997 (https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art3!vig=2026-06-30). Individuals, including a ditta individuale, have not paid IRAP since 2022 (L. 234/2021 art. 1 comma 8, quoted in note 70 on the same Normattiva page; see `it-irap`).

## Ask the client first

- Will you run the business alone, with partners, or with investors, and do you need limited liability?
- How much capital can you put in, and in cash or in assets?
- Are all founders natural persons? (An S.r.l.s. allows only natural persons.)
- What will the business do? (This sets the ATECO code, whether the Registro delle Imprese is needed, and the INPS fund.)
- For an individual: what were last year's revenue, qualifying staff costs and employment income, and do any regime exclusions apply? (These help establish forfettario eligibility; turnover alone does not decide it.)
- Are you resident in Italy, and do you already have a codice fiscale?

## The method, step by step

1. Pick the legal form with the client's answers below, using the comparison in section "Entity Types Comparison" and the capital rules of Civil Code arts. 2463, 2463-bis, 2464, 2327 and 2342 (https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463bis!vig=).
2. For a company or partnership, arrange the required public deed or authenticated partnership deed with the notary; qualifying S.r.l./S.r.l.s. founders may use the video-deed route described below. Pay the capital as art. 2464 (S.r.l.) or art. 2342 (S.p.A.) requires, and check the notary files it within ten days under art. 2330 (https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2330!vig=). For an S.n.c. or S.a.s., file within thirty days under art. 2296 (https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2296!vig=).
3. File the start-of-activity declaration within thirty days under D.P.R. 633/1972 art. 35 (https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art35!vig=): through ComUnica if the business goes in the Registro delle Imprese, with form AA7/10 for entities (https://www.agenziaentrate.gov.it/portale/web/guest/schede/istanze/aa7_10/schedainfo-aa7_10) or AA9/12 for individuals (https://www.agenziaentrate.gov.it/portale/schede/istanze/aa9_11-apertura-variazione-chiusura-pf/scheda-informativa-aa9_11). State the 2025 ATECO code (https://www.agenziaentrate.gov.it/portale/documents/20143/8410900/RISOLUZIONE+ATECO+2025/05fdbeda-c727-bf26-ecab-a2e6c1080753) and establish the individual's actual forfettario eligibility; completing a form does not create eligibility.
4. For an S.r.l. or S.p.A., pay the first-year concession tax on the books before the VAT declaration, then by 16 March each year (https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24verstassareg/comequando).
5. Confirm the INPS fund for each owner or director and hand over to `it-inps-contributions`, `it-income-tax`, `it-irap`, `italy-vat-return` and `italy-einvoice`.

### Rates, bands and thresholds

| Item | Figure | Tax year | Source |
| --- | --- | --- | --- |
| S.r.l. standard minimum capital | EUR 10,000 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463bis!vig= |
| S.r.l.s. (and reduced-capital S.r.l.) capital: at least, and below EUR 10,000, paid in full in cash | EUR 1 | 2026 | same |
| S.r.l.: share of cash contributions paid to the directors at the deed (all of it for a single founder) | 25% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2464!vig= |
| Notary files a company deed with the Registro delle Imprese within | 10 days | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2330!vig= |
| VAT start-of-activity declaration within | 30 days of starting | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art35!vig=2026-06-30 |
| Concession tax on company books, capital not above EUR 516,456.90 | EUR 309.87 a year | 2026 | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24verstassareg/f24-tassa-ccgg |
| Concession tax on company books, capital above EUR 516,456.90 | EUR 516.46 a year | 2026 | same |
| Concession tax for later years: paid by | 16 March each year | 2026 | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24verstassareg/comequando |
| Forfettario for a new sole trader: previous-year revenue or fees not above | EUR 85,000 | 2026 | https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/infogen-regime-forfetario-le-regole-2020- |
| IRES on a company's income | 24% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= |

S.p.A. minimum capital is printed in words in art. 2327 ("cinquantamila euro"); see "Capital Requirements" below. This Guide gives no all-in notary/chamber/registration-tax/diritto-annuale quote; identify the actual 2026 chamber and filing before pricing it.

### Entity Types Comparison

The capital amounts are in the linked tables of section "Capital Requirements".

| Feature | Ditta Individuale (Sole Trader) | S.r.l. (Standard) | S.r.l.s. (Simplified) | S.n.c. / S.a.s. (Partnerships) | S.p.A. (Joint-stock Company) |
| --- | --- | --- | --- | --- | --- |
| Legal personality | No separate company created | Yes, from registration (art. 2331, applied to the S.r.l. by art. 2463) | Yes, as for the S.r.l. | No personality acquired on registration; see the chamber's partnership explanation | Yes, from registration (art. 2331) |
| Liability | Unlimited | Generally limited; see single-member and pre-registration exceptions below | Same S.r.l. exceptions | S.n.c.: joint and unlimited for all partners. S.a.s.: joint and unlimited for accomandatari; accomandanti limited subject to the exceptions below | Generally limited; see single-member and pre-registration exceptions below |
| Min. founders | 1 | 1 | 1, natural persons only (art. 2463-bis) | 2 | 1 |
| Min. share capital | Not applicable: no company shares | Standard minimum (diecimila euro); a reduced capital of at least one euro is allowed (art. 2463) | At least one euro and below the standard S.r.l. minimum | None | cinquantamila euro (art. 2327) |
| Paid in at the ordinary deed (video exception in Step 4) | No company deed | At least a quarter of cash contributions, paid to the directors; the whole amount if there is a single founder or a reduced capital | Everything, in cash, to the directors | As agreed in the partnership deed, not a universal nil contribution | At least a quarter of cash contributions, into a bank; the whole amount if there is a single founder |
| Governance flexibility | Not applicable | High (customisable statuto) | Low: the standard-model clauses cannot be changed | Low | Medium |
| Tax treatment | IRPEF on the owner (`it-income-tax`); forfettario possible (section "Registration Process", Step 6) | IRES and IRAP | IRES and IRAP | Income allocated to partners independently of distribution, under each partner's applicable tax regime; ordinary IRAP on the partnership | IRES and IRAP |
| Notary required | No | Yes (public deed) | Yes, but no notary fees are due (D.L. 1/2012 art. 3) | Yes in practice: the deed must be a public deed or carry signatures authenticated by a notary (art. 2296) | Yes |
| Admin burden | Low | High | Medium | Low to medium | Very high |

**Liability conditions.** Limited liability is not unconditional. Under arts. 2462 and 2325, the sole member can be personally liable on company insolvency for obligations arising during sole ownership if contributions or required sole-member publicity are deficient. Under art. 2331, those acting for a company before registration, and the specified authorising founders, can be jointly and unlimitedly liable. In an S.a.s., an accomandante who consents to their name in the business name, or unlawfully participates in management, can incur unlimited liability (arts. 2314 and 2320).

**Planning judgment, not a statutory ranking.** The governance/admin labels above are a comparison for discussing needs, not legal restrictions or guaranteed costs.

**Recommended default:** standard S.r.l. for most commercial purposes. S.r.l.s. for small businesses owned by individuals who accept the fixed model statuto. A single individual starting small often begins as a ditta individuale.

### Registration Process

The steps below are for an S.r.l. A ditta individuale skips Steps 2 to 5: it registers with one Comunicazione Unica (Step 6).

#### Step 1: Choose Company Name (Denominazione Sociale)

- **Company name requirements.** The name must contain the words "società a responsabilità limitata" (art. 2463). An S.r.l.s. must contain "società a responsabilità limitata semplificata" (art. 2463-bis). Check the proposed name with the notary and registry; this Guide does not promise that a registry search clears every third-party name or trade-mark right.

#### Step 2: Draft Atto Costitutivo and Statuto

- **Atto costitutivo and statuto requirements.** The atto costitutivo (deed of incorporation) must be a public deed and state, among other things, the capital subscribed and paid in (art. 2463). An S.r.l.s. must use the standard model set by decree of the Ministry of Justice, and its clauses cannot be changed (art. 2463-bis). A standard S.r.l. can customise its statuto.

#### Step 3: Notary Appointment

- **Notary appointment requirements.** Both S.r.l. and S.r.l.s. need a notary. For an S.r.l.s. the deed and registration are exempt from stamp duty and registry fees (diritti di segreteria), and no notary fees are due (D.L. 1/2012 art. 3(3)). The notary checks identity, capacity and that the capital has been paid.

#### Step 4: Deposit Share Capital

- **Deposit share capital requirements.** S.r.l.: at least a quarter of the cash contributions ("almeno il venticinque per cento") and any share premium are paid to the directors named in the deed, not into a bank. A single founder pays the whole amount (art. 2464). Article 2464 mentions replacement by an insurance policy or bank guarantee meeting the characteristics set by the implementing decree. This Guide has not established an available compliant instrument; do not replace the ordinary cash payment on that basis. Check this point with one of our partner accountants. Reduced-capital S.r.l. and S.r.l.s.: cash only, paid in full to the directors. S.p.A.: at least a quarter of cash contributions is paid into a bank, the whole amount for a single founder (art. 2342). The amounts are in section "Capital Requirements". For an Italian-seat S.r.l. or S.r.l.s. using the D.Lgs. 183/2021 art. 2 video-deed route, cash contributions are instead transferred to the notary's dedicated account. The notary uses the statutory identification/signature platform and can require physical attendance if identity or capacity is doubtful.

#### Step 5: Register with Registro delle Imprese

- **Registration with Registro delle Imprese.** The notary files the deed with the Registro delle Imprese within ten days ("entro dieci giorni", art. 2330, applied to the S.r.l. by art. 2463). The company acquires legal personality from registration (art. 2331), not simply from the appointment or deed. The ComUnica receipt supports starting activity only where all legal prerequisites exist; it does not waive required activity permits. For an S.n.c. or S.a.s. the directors file the deed within thirty days (art. 2296). The registration-tax (imposta di registro), chamber-fee and stamp-duty treatment must be separately determined for the actual deed and contributions; this Guide gives no executable registration-tax classification or amount. The S.r.l.s. exemption below is not a blanket exemption from every formation charge. Obtain the notary's itemised deed-specific calculation before payment; do not infer an amount or exemption from the S.r.l.s. stamp/registry-fee rule.

#### Step 6: Obtain PEC and Codice Fiscale / Partita IVA

- **PEC and Codice Fiscale / Partita IVA.** Anyone starting a business, trade or profession must declare it to the Agenzia delle Entrate within thirty days, and receives a partita IVA that does not change until the activity ends (D.P.R. 633/1972 art. 35). Companies use form AA7/10; individuals use form AA9/12. Anyone who must be entered in the Registro delle Imprese or the REA (companies, partnerships, a ditta individuale in trade or crafts) files through the Comunicazione Unica (ComUnica), which reaches the Registro delle Imprese, the Agenzia delle Entrate, INPS and INAIL in one filing. A professional who need not be in the Registro delle Imprese files form AA9/12 directly with the Agenzia.
- **ATECO code.** The filing states the activity by its ATECO code. The 2025 classification replaced the 2007 one and has been used in filings with the Agenzia since 1 April 2025 (Agenzia resolution 24/E of 8 April 2025). The code matters later, but do not mechanically apply a 2025 code to an older tax-coefficient table: the retained statutory forfettario Annex 4 uses ATECO 2007 categories, so establish the applicable classification/raccordo in `it-income-tax`. IRAP category and regional treatment also need their own tax analysis.
- **Forfettario for a ditta individuale.** The regime applies to eligible individuals under L. 190/2014; it is not obtained simply by ticking an opt-in box in AA9/12/ComUnica. Alongside annualised receipts of at most EUR 85,000, check the qualifying staff-cost ceiling, all exclusions and the prior-employment-income rule. The 5% rate requires no relevant business/professional activity in the preceding three years, no mere continuation (apart from compulsory practice), and the statutory predecessor-receipts condition where taking over a business. Its period is the year of commencement and the following four years. Reused completed primary proof is in `it-income-tax`; this table is not a complete eligibility decision.
- **PEC / digital domicile.** Company digital domicile must be recorded with the Registro delle Imprese; a missing domicile suspends the registration application (D.L. 185/2008 art. 16(6)–(6-bis)). The duty extends to individual businesses registering for the first time and, for corporate businesses, the sole director, delegated director or, in their absence, board chair. The specified director's domicile must differ from the company's and is communicated on appointment or renewal (D.L. 179/2012 art. 5(1)). Do not assume one company PEC covers the director.

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/infogen-regime-forfetario-le-regole-2020- |  |
| Forfettario: previous-year revenue or fees, annualised, must not be above | EUR 85,000 | "non superiori a 85.000 euro" | https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/infogen-regime-forfetario-le-regole-2020- |
| Forfettario substitute tax, in place of IRPEF and its surcharges | 15% | "nella misura del 15%" | same |
| Forfettario start-up rate, first five years, if the conditions are met | 5% | "L'imposta sostitutiva è ridotta al 5% per i primi cinque anni di attività" | same |

#### Step 7: INPS and INAIL Registration

- **INPS and INAIL Registration.** ComUnica also carries the INPS and INAIL registrations. ComUnica can carry the relevant business INPS/INAIL applications, but does not make every owner, director or worker automatically insurable in the same fund. Establish the activity, working role, cassa and existing cover first; ordinary professional and director GS conditions are addressed in `it-inps-contributions`, and Art/com conditions in `it-inps-artigiani-commercianti`. The activity-specific INAIL coverage and rate outcome is withheld. ComUnica routing does not establish insurance cover; complete the separate activity/worker coverage assessment before an INAIL filing.

#### Step 8: Tassa di Concessione Governativa

- **Tassa di Concessione Governativa.** S.p.A., S.r.l. and S.a.p.a. pay a yearly government concession tax for the numbering and stamping of their books. It depends on the capital on 1 January of the year paid. The first year is paid by postal slip (c/c 6007) before the VAT start-of-activity declaration; later years by F24 with tax code 7085 by 16 March. Partnerships and individuals do not pay this annual company flat charge; this is not an exemption from all per-book concession taxes or stamp duty.

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24verstassareg/f24-tassa-ccgg |  |
| Yearly tax if capital is not above EUR 516,456.90 | EUR 309.87 | "309,87 euro, se l’ammontare del capitale o del fondo di dotazione non supera" | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24verstassareg/f24-tassa-ccgg |
| Capital limit | EUR 516,456.90 | "516.456,90 euro" | same |
| Yearly tax if capital is above the limit | EUR 516.46 | "516,46 euro, se il capitale sociale o il fondo di dotazione supera tale importo" | same |

### Capital Requirements

The standard S.r.l. minimum is printed in words in art. 2463 ("diecimila euro") and in digits in art. 2463-bis, which is why the table uses that article.

| Entity Type | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463bis!vig= |  |
| S.r.l. standard minimum capital (art. 2463, secondo comma, numero 4, as referred to in art. 2463-bis) | EUR 10,000 | "inferiore all'importo di 10.000 euro previsto all'articolo 2463" | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463bis!vig= |
| S.r.l.s. minimum capital; it must also be below EUR 10,000, subscribed and paid in full at formation, in cash, to the directors | EUR 1 | "pari almeno ad 1 euro" | same |

| Entity Type | Min. Share Capital | Min. Paid-Up | Payment Timing | In-Kind Contributions |
| --- | --- | --- | --- | --- |
| S.r.l. (several founders) | diecimila euro (art. 2463) | A quarter of cash contributions plus the whole share premium, to the directors (art. 2464) | At the deed | Permitted, if the deed allows; those quotas are paid in full at subscription (art. 2464) |
| S.r.l. (single founder) | diecimila euro | The whole cash contribution (art. 2464) | At the deed | Permitted |
| S.r.l. with reduced capital | At least one euro, below diecimila euro (art. 2463) | All of it, in cash, to the directors | At the deed | Not permitted: cash only |
| S.r.l.s. | At least one euro, below diecimila euro (art. 2463-bis) | All of it, in cash, to the directors | At the deed | Not permitted: cash only |
| S.p.A. | cinquantamila euro (art. 2327) | A quarter of cash contributions into a bank; the whole amount for a single founder (art. 2342) | At the deed | Permitted; those shares are paid in full at subscription; services cannot be contributed (art. 2342) |

A reduced-capital S.r.l. must set aside at least one fifth of each year's net profit as a legal reserve until reserve and capital together reach diecimila euro (art. 2463). If an S.r.l. or S.p.A. comes to have a single member, amounts still unpaid must be paid within ninety days (arts. 2464 and 2342).

### Costs Breakdown

This Guide gives no verified all-in notary/chamber/registration-tax/stamp-duty/PEC price quote. The legacy unsupported price estimates are not usable. The amount depends on the deed, contribution type, chamber and service. Current competent chamber pages are usable sources; there is no restriction here to an old source list. What official pages do settle:

- S.r.l.s.: no notary fees, and no stamp duty or registry fees on the deed and registration (D.L. 1/2012 art. 3(3): https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2012-01-24;1~art3!vig=). The exemption does not name registration tax (imposta di registro); Step 5 therefore keeps the deed's registration-tax classification and amount outside this executable method.
- S.r.l. and S.p.A.: the yearly concession tax in the table in section "Registration Process", Step 8.
- Ask the notary for a written quote covering fees, registration tax, stamp duty and chamber fees.

#### Annual Maintenance

| Item | Cost |
| --- | --- |
| Diritto annuale (Camera di Commercio) | Depends on the chamber, entity, turnover and applicable increases; use its current schedule |
| Tassa concessione governativa (S.r.l., S.p.A.) | See the table in section "Registration Process", Step 8 |
| Commercialista (accountant) fees | Market price; no official figure |
| Bilancio deposit (annual accounts filing) | Use the competent chamber's current filing schedule |

### Post-Formation Compliance

| Obligation | Deadline | Authority |
| --- | --- | --- |
| Bilancio (annual accounts) | Approved by the shareholders within 120 days of the year end, or up to 180 days where the statuto allows it for the reasons in art. 2364; filed within 30 days of approval (art. 2435) | Registro delle Imprese |
| IRES return (Modello Redditi SC) | Current art. 2(2) gives IRES the last day of the tenth month after period-end; 31 October is the unadjusted calendar-year reference, not a verified final 2027 filing date; apply the actual period and any applicable non-working-day extension before filing. | Agenzia delle Entrate / D.P.R. 322/1998 |
| Ordinary company IRAP return | **Deadline withheld.** This Guide supplies no executable company IRAP filing date or deadline formula. Establish the applicable return instruction for the actual company period before filing; the IRES row and a cross-reference to `it-irap` do not establish this separate result. | Separate supported company IRAP filing instruction required |
| IVA settlements and annual return | Standalone VAT execution/timetable withheld here. Use a separately completed instruction in `italy-vat-return` for the actual taxpayer and period; a cross-reference supplies no filing result by itself. | Agenzia delle Entrate |
| E-invoices | Standalone SdI execution withheld here. Use the actual applicable instruction and exceptions in `italy-einvoice`; no universal every-invoice duty is supplied by this formation method. | Agenzia delle Entrate |
| Diritto annuale | New registration: pay with the application or within 30 days of transmission. For existing entries follow the first income-tax-advance calendar, including applicable 2026 extensions; confirm the competent chamber's schedule | Camera di Commercio; current Emilia 2026 instructions |
| Titolare effettivo (beneficial owner register) | Filing result withheld. The original 30-day-change note is historical and non-usable; no current submission, suspension/restart conclusion or deadline is supplied. Complete the actual register-status and filing instruction before submitting. | Camera di Commercio |
| Shareholding / libro soci updates | For S.r.l., the former mandatory libro soci entry was abolished: use Registro delle Imprese publicity under art. 2470, including the 30-day deposit rule for the authenticated transfer and sole-member changes. S.p.A. book/transfer execution and alternative transfer routes need a separate check | Registro delle Imprese / notary |
| Concession tax on books | 16 March each year (section "Registration Process", Step 8) | Agenzia delle Entrate |

### Bank Account Opening

#### Documents Typically Required

- **Documents required for bank account (planning checklist, not a universal bank rule).** Visura camerale (Chamber of Commerce extract); atto costitutivo and statuto; ID and codice fiscale of all directors and shareholders; PEC address; description of the business.

#### Typical Timeline

- **Bank account opening timeline.** The legacy 1 to 3 week estimate is unverified and not usable for a promised completion date. The ordinary S.p.A. cash contribution must be deposited with a bank at subscription; this is not a promise of an operational company current account before registration. Ordinary S.r.l. capital goes to the directors; the video-deed exception uses the notary account. Neither rule establishes a bank opening time.

#### Common Banks

- **Common banks.** The original illustrative list was Intesa Sanpaolo, UniCredit, BNL (BNP Paribas), Banca Sella, Qonto and Finom. Their current entity eligibility, products, prices and opening times have not been established; this is not a current recommendation or availability claim. The names are historical labels only: no current eligibility, availability, price or provider recommendation is supplied. Obtain actual bank terms before choosing a service.

### Foreign Founder Considerations

| Question | Answer |
| --- | --- |
| Non-resident directors allowed? | The original blanket eligibility answer is not usable without the individual's nationality/status and capacity check; obtain the required identifying tax data through the authorised channel |
| Physical presence required? | Physical presence is not universally required: qualifying cash-only Italian-seat S.r.l./S.r.l.s. deeds can use statutory videoconference. Eligibility and a particular foreign power of attorney still require the notary's check |
| Apostille requirements | Not every foreign document necessarily needs an apostille or the same translation procedure. The original blanket answer is not usable; treaty, origin, document and notary requirements must be established |
| Foreign ownership restrictions | The original blanket 'none' is not usable: establish the founder's applicable nationality/reciprocity/treaty, residence and sector conditions separately |
| Codice fiscale for foreigners | Ordinary application route withheld. The original consulate/AdE note is historical and unverified; no channel, document list or completed submission procedure is supplied |

The particular founder's nationality/status, reciprocity/treaty eligibility and foreign-document or power-of-attorney formalities remain specific specialist questions. The statutory video-deed exception does not settle those facts. Check this point with one of our partner accountants. The ordinary foreign tax-ID application procedure is separately withdrawn: the historical consulate/AdE note supplies no usable application instruction.

### Common Mistakes and Refusals

- **R-IT-F1: Choosing S.r.l.s. for a growing business.** The S.r.l.s. has a fixed model statuto whose clauses cannot be changed, and its capital at formation must be below the standard minimum (section "Capital Requirements"). Its mandatory standard-model clauses cannot be derogated from; this does not establish a blanket ban on every additional clause or investor. Discuss the intended governance and any later transformation with the notary. A standard S.r.l. can also have a reduced capital of at least one euro.  _(R-IT-F1)_
- **R-IT-F2: Failing to set up PEC.** Supply the company's digital domicile for registration and the separate domicile required for the specified director role; a missing company domicile suspends the application.  _(R-IT-F2)_
- **R-IT-F3: Ignoring tassa concessione governativa.** The yearly concession tax on company books (section "Registration Process", Step 8) is often missed. It is due regardless of turnover.  _(R-IT-F3)_
- **R-IT-F4: Single-shareholder S.r.l. with only a quarter paid up.** With one founder, art. 2464 requires the whole cash contribution at formation. The quarter minimum applies only when there are several founders.  _(R-IT-F4)_
- **R-IT-F5: In-kind contributions in S.r.l.s.** The S.r.l.s. (and the reduced-capital S.r.l.) take cash only. Use a standard S.r.l. with full capital if non-cash contributions are needed.  _(R-IT-F5)_
- **R-IT-F6: Paying S.r.l. capital into a bank and waiting for release.** Since 2013 S.r.l. capital is paid to the directors named in the deed (art. 2464). The ordinary bank-deposit rule applies to the S.p.A. (art. 2342); the qualifying video-deed route uses the notary's dedicated account.  _(R-IT-F6)_

### Timeline

The estimated durations/cumulative days below are retained historical inputs, not usable service promises, commencement permissions or guaranteed completion dates. Only the statutory filing limits are supported here, including the notary's ten-day filing limit (art. 2330: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2330!vig=) and the thirty-day VAT declaration limit (art. 35).

The historical duration/cumulative-day table is preserved under Sources: Not yet confirmed. It supplies no operational completion deadline.

## Worked cases

### Case 1: two founders form an S.r.l. with EUR 10,000 capital

Facts. Two founders, each subscribing EUR 5,000 in cash, form Epsilon S.r.l. before a notary on 2 March 2026. Capital EUR 10,000, not above EUR 516,456.90.

Steps and figures. Under the ordinary art. 2464 route, at least 25% of the cash contributions goes to the directors named in the deed: EUR 2,500. That recipient is conditional on this route: a qualifying video deed instead uses the statutory notary account; the original facts do not establish that alternative. The notary files the deed with the Registro delle Imprese within 10 days, by 12 March 2026 (art. 2330). The company files the VAT start-of-activity declaration through ComUnica within 30 days of starting (D.P.R. 633/1972 art. 35), and before that declaration pays the first-year concession tax on its books, EUR 309.87, by postal c/c 6007. F24 code 7085 is the route for later years, not the new-formation payment in this case. The original 2027 illustration uses EUR 309.87 and 16 March only conditionally on the applicable future rule and capital band remaining the same; it is not a newly verified 2027 fee or calendar. Had a single founder subscribed, the whole EUR 10,000 would be paid at the deed.

```oa-check
name: Italy 2026, S.r.l. formation, capital paid at deed and concession tax
inputs:
  capital: 10000
  paid_share: 0.25
  ccgg_small: 309.87
  ccgg_limit: 516456.90
steps:
  - paid_at_deed: capital * paid_share
  - still_to_call: capital - paid_at_deed
  - headroom_under_limit: ccgg_limit - capital
  - ccgg_first_year: ccgg_small
expected:
  paid_at_deed: 2500.00
  still_to_call: 7500.00
  headroom_under_limit: 506456.90
  ccgg_first_year: 309.87
```

### Two tax checks kept from the earlier version

An S.r.l. with taxable income of EUR 100,000 pays IRES at 24%: EUR 24,000 (TUIR art. 77). IRAP is worked separately in `it-irap`.

```oa-check
name: S.r.l., taxable income EUR 100,000, IRES at 24%
inputs:
  taxable_income: 100000
  ires_rate_pct: 24
steps:
  - ires: taxable_income * ires_rate_pct / 100
expected:
  ires: 24000.00
```

A new forfettario sole trader with taxable income of EUR 30,000 compares the 5% start-up rate with the 15% rate. If the start-up conditions are met, the tax is EUR 1,500, not EUR 4,500.

```oa-check
name: Forfettario, taxable income EUR 30,000, 5% against 15%
inputs:
  taxable_income: 30000
steps:
  - startup_tax: taxable_income * 5 / 100
  - standard_tax: taxable_income * 15 / 100
  - saving: standard_tax - startup_tax
expected:
  startup_tax: 1500.00
  standard_tax: 4500.00
  saving: 3000.00
```

## When to refuse or refer

- Regulated activities (banking, insurance, investment services, professions with their own registers and funds): Check this point with one of our partner accountants.
- Contributions in kind, valuations and reports on assets contributed: Check this point with one of our partner accountants. The required notarial/valuation execution is outside the ordinary cash-formation method.
- For any all-in cost quote, obtain an itemised notary/chamber calculation. The deed-specific registration-tax classification and amount are withheld outputs: obtain a separately supported deed-specific tax calculation before payment.
- Apply the supported company/director digital-domicile duties above. The ordinary beneficial-owner filing result is withdrawn; complete the actual register-status and submission instruction separately before filing.
- A foreign parent setting up a branch or subsidiary, or a founder moving to Italy, needs specific tax-residence/permanent-establishment analysis. Check this point with one of our partner accountants.

## Sources

The original 14 November source index is preserved as history, not treated as recovered proof. Actual new 1 December primary reads and reused completed quotations are identified in the claims ledger. Stopped AdE/Notariato routes were not retried. The supplementary current sources below support the corrections.

| Supplementary current source | URL | Read on |
| --- | --- | --- |
| Current Civil formation/capital/liability articles (selected operative text actually read) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2291!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2296!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2313!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2325!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2327!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2330!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2331!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2342!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2462!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2464!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463bis!vig=2026-12-01 | 2026-12-01 |
| Current supplementary partnership/shareholding/books and IRES-period provisions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2247!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2314!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2315!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2320!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2328!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2470!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2478!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2740!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art76!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art5!vig=2026-12-01 | 2026-12-01 |
| S.r.l.s. fee exemption, only D.L.1/2012 art.3(3) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2012-01-24;1~art3!vig=2026-12-01 | 2026-12-01 |
| Qualifying S.r.l./S.r.l.s. video deeds | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2021-11-08;183~art2!vig=2026-12-01 | 2026-12-01 |
| ComUnica and VAT-start declaration | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2007-01-31;7~art9!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art35!vig=2026-12-01<br>https://www.registroimprese.it/comunicazione-unica-d-impresa | 2026-12-01 |
| Company and specified-director digital domicile | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2008-11-29;185~art16!vig=2026-12-01<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2012-10-18;179~art5!vig=2026-12-01 | 2026-12-01 |
| Current official chamber books-tax amounts, first-year postal and later-year F24 route | https://www.pd.camcom.it/it/gestisci-impresa/bollatura-e-vidimazione-di-libri-sociali-e-registri | 2026-12-01 |
| Form categories AA7/10 and AA9/12, official chamber filing instructions | https://www.to.camcom.it/sites/default/files/registro-imprese/A.CODICI%20ATECO%20KO%20AE%20E%20VISURA_ATTIVITA%27%20OK.pdf | 2026-12-01 |
| ATECO 2025 implementation | https://www.istat.it/comunicato-stampa/nuova-classificazione-ateco-2025-da-aprile-adottata-operativamente-per-le-finalita-statistiche/ | 2026-12-01 |
| Diritto annuale: current 2026 chamber instructions; local amounts not generalized | https://www.emilia.camcom.it/gestire-limpresa/diritto-annuale/diritto-annuale-2026 | 2026-12-01 |
| Ordinary IRES rate and IRAP legislative dependency (completed 1 December reads reused) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig=<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art16!vig=<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=<br>https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art16!vig=2013-12-31 | 2026-12-01 |
| Forfettario statutory conditions and rates, completed research reused | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 | 2026-11-27 |
| Partnership legal personality, official chamber explanation | https://www.aa.camcom.it/servizi-le-imprese/registri-albi-e-ruoli/registro-imprese/societa-di-persone | 2026-12-01 |

| Source | URL | Read on |
| --- | --- | --- |
| Civil Code arts. 2296, 2327, 2330, 2331, 2342, 2364, 2435, 2463, 2463-bis, 2464. Read for the forms, the deed, capital and payment rules (arts 2296, 2327, 2330, 2331, 2342, 2463, 2464) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463!vig= | 2026-11-14 |
| Civil Code art. 2464. Read for the provisions named (Civil Code art. 2464) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2464!vig= | 2026-11-14 |
| D.L. 1/2012 art. 3. Read for the S.r.l.s. fee and stamp duty exemption | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2012-01-24;1~art3!vig= | 2026-11-14 |
| D.P.R. 633/1972 art. 35. Read for the 30-day start-of-activity declaration | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art35!vig= | 2026-11-14 |
| D.P.R. 322/1998 art. 2. Read for return deadlines | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1998-07-22;322~art2!vig=2026-06-30 | 2026-11-14 |
| TUIR art. 77. Read for the 24% IRES rate | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= | 2026-11-14 |
| D.Lgs. 446/1997 art. 3. Read for IRAP for partnerships | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art3!vig=2026-06-30 | 2026-11-14 |
| Agenzia delle Entrate, IRAP 2026 instructions. Read for the 3.9% ordinary IRAP rate | https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 | 2026-11-14 |
| Agenzia delle Entrate, concession tax on company books. Read for the EUR 309.87 and EUR 516.46 amounts and the EUR 516,456.90 capital limit | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24verstassareg/f24-tassa-ccgg | 2026-11-14 |
| Agenzia delle Entrate, forfettario rules. Read for the EUR 85,000 limit and the 15% and 5% rates | https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/infogen-regime-forfetario-le-regole-2020- | 2026-11-14 |
| Agenzia delle Entrate, form AA9/12. Read for the individual start-of-activity form | https://www.agenziaentrate.gov.it/portale/schede/istanze/aa9_11-apertura-variazione-chiusura-pf/scheda-informativa-aa9_11 | 2026-11-14 |
| Agenzia delle Entrate, resolution 24/E of 2025 on ATECO. Read for the 2025 ATECO codes in use from 1 April 2025 | https://www.agenziaentrate.gov.it/portale/documents/20143/8410900/RISOLUZIONE+ATECO+2025/05fdbeda-c727-bf26-ecab-a2e6c1080753 | 2026-11-14 |
| Agenzia delle Entrate, how and when to pay the concession tax. Read for the EUR 309.87 and EUR 516.46 amounts and the EUR 516,456.90 capital limit | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24verstassareg/comequando | 2026-11-14 |
| Civil Code art. 2330. Read for the 10-day filing by the notary | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2330!vig= | 2026-11-14 |
| Civil Code art. 2463-bis. Read for the EUR 10,000 and EUR 1 capital rules | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2463bis!vig= | 2026-11-14 |
| Agenzia, form AA7/10. Read for the company start-of-activity form | https://www.agenziaentrate.gov.it/portale/web/guest/schede/istanze/aa7_10/schedainfo-aa7_10 | 2026-11-14 |

Not yet confirmed: particular compliant guarantee replacement, actual foreign-founder nationality/reciprocity/treaty eligibility and foreign-document formalities, specialist asset valuation, regulated activities and branch/permanent-establishment execution. These specific specialist outcomes remain non-usable. Check this point with one of our partner accountants.

Withdrawn ordinary outcomes: an all-in price; the original formation/bank service-time estimates and provider-selection result; standalone VAT/SdI execution; beneficial-owner filing/status/deadline; the ordinary foreign tax-ID application procedure; and activity-specific INAIL coverage/rates. Final 2027 fees/forms/calendars also are not established. No executable price, service promise, filing instruction, coverage conclusion or provider recommendation is supplied for these branches. Use separately completed instructions for the actual entity, activity and period before executing; the historical inputs below remain scenario data only.

Withdrawn ordinary outputs: deed-specific registration-tax classification/amount and the ordinary company IRAP filing deadline. No payment amount, tax-exemption decision or company IRAP return date is supplied for these branches. Their topics remain here for separate completion; no accountant-referral label establishes either missing result.

Historical timing table, retained solely as unverified original estimates (not usable):

| Step | Duration | Cumulative |
| --- | --- | --- |
| Name check and document preparation | 2 to 5 days | Day 2 to 5 |
| Capital paid (to the directors for an S.r.l.; to a bank for an S.p.A.) | At the deed | Day 3 to 10 |
| Notary appointment and deed | 1 to 5 days | Day 3 to 10 |
| Notary files with Registro delle Imprese | Within ten days of the deed (law) | Day 5 to 20 |
| Registration complete | 3 to 7 days | Day 8 to 27 |
| Partita IVA and codice fiscale (via ComUnica) | 1 to 3 days; declaration due within thirty days of starting | Day 9 to 30 |
| INPS and INAIL registration | With ComUnica | Day 9 to 30 |
| Bank account fully operational | 1 to 3 weeks | Day 16 to 50 |
| **Ready to trade** | Unverified legacy estimate only; legal prerequisites and actual registrations control | **About 2 to 5 weeks (not usable as a promise or trading permission)** |

## Disclaimer

This Guide and its outputs are provided for informational and computational purposes only and do not constitute legal, tax, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this Guide. All outputs must be reviewed and signed off by a qualified professional before acting upon.

The most up-to-date version of this Guide is maintained at openaccountants.com.

> Contributed by OpenAccountants.
