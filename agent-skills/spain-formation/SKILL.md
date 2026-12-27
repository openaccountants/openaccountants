---
name: spain-formation
description: "Forming a company in Spain for tax year 2026, read from the Ley de Sociedades de Capital, Ley 14/2013, the Reglamento del Registro Mercantil, the Commercial Code, the tax and social security laws and AEAT pages. Covers entity types (autónomo, SL, SLU, SA), minimum capital (EUR 1 for an SL with the reserve and liability rules below EUR 3,000; EUR 60,000 for an SA, 25% paid), name reservation, the bank certificate, the notarial deed, the provisional NIF, registration times including the fast-track route, the 2026 company tax rates, the director's RETA registration, IAE, annual accounts, audit thresholds, deposit fines and foreign founders. Trigger on 'set up a company in Spain', 'SL formation', 'sociedad limitada', 'Registro Mercantil', 'Spanish company formation', 'register a business Spain', 'CIF Spain', 'autónomo societario', 'NIF', 'escritura de constitución'. For tax computations see es-corporate-tax, es-social-contributions and spain-tax-optimization."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/spain-formation"
  jurisdiction: "ES"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Spain Formation

## Scope

**Spain Company Formation Guide v2.1.** Forming a company in Spain in 2026: entity choice, capital, registration in the order the founder meets it, first-year compliance and foreign founders. Tax computations belong to `es-corporate-tax`, `es-social-contributions` and `spain-tax-optimization`. The company-law method covers Spain; the company-tax rates below are the State LIS rates, subject to the Basque and Navarra foral regimes (LIS art 2.2), residence and any applicable special rate. Do not select a tax regime merely from the place of incorporation.

### Quick reference

**Quick Reference table**

| Field | Value |
| --- | --- |
| Country | Spain (Kingdom of Spain) |
| Currency | EUR; share capital is stated in euros (LSC art 4) |
| Company registrar | Registro Mercantil (Provincial) + Registro Mercantil Central (name reservation) |
| Key legislation | Real Decreto Legislativo 1/2010 (Ley de Sociedades de Capital, LSC); Ley 18/2022 (Crea y Crece); Ley 14/2013 (emprendedores); Reglamento del Registro Mercantil (RD 1784/1996, RRM); Código de Comercio |
| Typical formation time | Separate statutory clocks, not an end-to-end promise: ordinary name certificate within 3 working days; ordinary registration within 15 days of the relevant presentation/restart. Standard CIRCE route: 6 working hours for names, 12 for the notary appointment and 6 for registration, each from its own statutory trigger (see Timeline). |
| Corporate tax rate | State LIS, periods starting in 2026: 25% general; qualifying micro entities 19% on the first EUR 50,000 and 21% on the rest; qualifying art 101 entities 23%; qualifying new economic activities 15% in the first positive-base period and the immediately following period. Apply the conditions below before quoting a rate (LIS art 29.1, DT 44.2). Detail: [es-corporate-tax](es-corporate-tax.md) |
| Guide version | 2.1 |

### Entity types compared

**Entity Types Comparison table**

| Feature | Autónomo (Sole Trader) | S.L. (Sociedad Limitada) | S.L.U. (Unipersonal) | S.A. (Sociedad Anónima) |
| --- | --- | --- | --- | --- |
| Legal personality | The individual trades personally | On registration | On registration | On registration |
| Liability | Personal liability, subject to any separately established protection | Members generally do not answer for company debts; exceptions below | Same, with sole-member publicity duties | Members generally do not answer for company debts; exceptions below |
| Min. founders | 1 | 1 (S.L.U.) or 2+ | 1 | 1 (S.A.U.) |
| Min. share capital | N/A | €1 (since Ley Crea y Crece 2022) | €1 | €60,000 |
| Recommended capital | N/A | €3,000 (avoids the special below-threshold rules) | €3,000 | €60,000 (at least 25% of each share's nominal value paid up) |
| Tax treatment | IRPF for an individual within its personal scope; non-resident taxation needs separate analysis | Impuesto sobre Sociedades for a Spanish-resident company | Same | Same |
| Admin burden | Individual business records and filings | Company records and filings | Company records plus sole-member publicity | Company records and filings; SA capital rules |
| Audit required | LSC company-audit exemption is not an individual-business rule | Ordinary exemption below; other triggers can require audit | Same | Same |

Members of an S.L. or S.A. generally are not personally liable for the company's debts _(LSC art 1.2-1.3)_. This does not erase the below-threshold liquidation liability, contribution liability, or personal responsibility for pre-registration acts (art 36; obtain advice before contracting for a company in formation). An autónomo acts personally; the ordinary civil rule exposes the debtor's present and future assets (Civil Code art 1911). Any specific asset protection requires its own advice.

A company with one member is a sociedad unipersonal (S.L.U. or S.A.U.) _(LSC art 12)_. Record the sole-member status and identity in the public deed and registry, and state that status on company documents, correspondence, orders and invoices (art 13). If acquired sole-member status remains unregistered for six months, art 14 makes that member personally, unlimitedly and jointly liable for debts contracted during the sole-member period; registration protects only later debts. Do not treat the one-member label as an automatic liability shield.

- **Recommended default entity** -- S.L. (Sociedad Limitada) with €3,000 capital for most commercial purposes.
- **Note on €1 capital** -- Since Ley 18/2022 (Crea y Crece), the minimum capital of an S.L. is €1. While capital is below €3,000: at least 20% of profit must go to the legal reserve until reserve plus capital reach €3,000; and if the company is wound up without enough assets to pay its debts, the members (socios) are jointly liable for the difference between €3,000 and the subscribed capital _(LSC art 4.1, as amended by Ley 18/2022 art 2.1)_. The old successive-formation regime of LSC art 4 bis was abolished by Ley 18/2022 art 2.2, so the rule is in art 4.1, not art 4 bis.
- **Ordinary legal reserve** -- Starting with €3,000 avoids the special art 4.1 rules, not every reserve: art 274 still sends 10% of annual profit to the legal reserve until it reaches at least 20% of share capital.
- **Audit thresholds** -- The ordinary art 263 exemption requires at least two of these on two consecutive year ends: assets not over €2,850,000; net turnover not over €5,700,000; average staff not over 50. It is lost after two consecutive years failing two conditions. In the first year after constitution, transformation or merger, two conditions at that year end suffice. Other legal audit duties remain: members holding at least 5% may request a registry-appointed audit within three months after year end (art 265.2); a registered voluntary appointment also matters for the deposit (art 279). Do not answer “no audit” from size alone.

## Ask the client first

- Which entity: autónomo, S.L., S.L.U. or S.A.? With how many founders, and who holds what share of the capital?
- How much capital, and is it cash or in kind? Below EUR 3,000 the reserve and liability rules apply; in-kind contributions carry founder liability.
- Will a director work for the company for pay and hold effective control (half the capital, or the presumptions in LGSS art 305.2.b)? Check all inclusion and applicable-social-security conditions below before assigning RETA or a cost.
- Are any founders or directors foreign, and do they already have an NIE or tax-assigned NIF?
- Will the company use standard bylaws (estatutos tipo) through CIRCE, for the fast track, or bespoke bylaws?
- Will it hire staff, rent premises or pay professionals from day one? Check whether the payments are actually subject to withholding before adding the relevant return.

## Rates, bands and thresholds

For formations and first periods in 2026. The original source-read date was 14 November 2026. Missing operative conditions were read on 30 November 2026; unchanged tax/social quotations were reused with their actual 28 October read dates and checked once for 2026 applicability. See Sources and the conditions following the table.

| Item | Figure | Condition | Source |
|---|---|---|---|
| S.L. minimum capital | EUR 1 | LSC art 4.1, as amended by Ley 18/2022 | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 |
| S.L. reserve and liability threshold | EUR 3 thousand ("tres mil euros", LSC art. 4) | While capital is below it: 20% of profit to the legal reserve until reserve plus capital reach EUR 3 thousand; members jointly liable on a short liquidation for EUR 3 thousand less capital (LSC art 4.1) | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 |
| S.A. minimum capital | EUR 60,000 | LSC art 4.2 | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 |
| S.A. minimum paid up at the deed | 25% (one quarter, the statutory “una cuarta parte”) of the nominal value of each share | LSC art 79; S.L. shares fully paid (art 78) | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 |
| Audit exemption | Total assets up to EUR 2.85 million ("dos millones ochocientos cincuenta mil euros"); net turnover up to EUR 5.7 million ("cinco millones setecientos mil euros"); average staff up to 50 | Two of three, on two consecutive year ends (LSC art 263) | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 |
| Fine for not depositing accounts | EUR 1,200 to EUR 60,000; up to EUR 300,000 per year of delay if the company or group has annual turnover above EUR 6,000,000 | LSC art 283.1, ICAC sanction proceedings; not an automatic fixed filing charge | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 |
| Corporate tax, general rate | 25% | LIS art 29.1 | https://www.boe.es/buscar/act.php?id=BOE-A-2014-12328 |
| Corporate tax, prior year turnover under EUR 1 million, periods starting in 2026 | 19% on the first EUR 50,000; 21% on the rest | LIS DT 44.2.a | https://www.boe.es/buscar/act.php?id=BOE-A-2014-12328 |
| Corporate tax, other small companies (art 101), periods starting in 2026 | 23% | LIS DT 44.2.b | https://www.boe.es/buscar/act.php?id=BOE-A-2014-12328 |
| Corporate tax, new company | 15% in the first period with positive base and the next | LIS art 29.1, economic activity, not a continuation | https://www.boe.es/buscar/act.php?id=BOE-A-2014-12328 |
| Autónomo societario minimum base, 2026 | EUR 1,424.40 a month | Group 7 minimum of the General regime, final-regularisation floor where the relevant categories total at least 90 days during the period being regularised; not a floor starting only on day 91 (LGSS art 308.1.a.4ª; Orden PJC/297/2026 arts 3 and 18.4) | https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724 ; https://www.boe.es/buscar/act.php?id=BOE-A-2026-7296 |
| RETA rates, 2026 | 28.30% common, 1.30% professional, 0.90% intergenerational equity (MEI), 0.90% cessation, 0.10% training: 31.50% in all (computed) | Ordinary full-coverage benchmark, not every person's effective bill; coverage/reduction exceptions must be checked. Orden PJC/297/2026 arts 18.2 and 37 | https://www.boe.es/buscar/act.php?id=BOE-A-2026-7296 |
| IAE exemption | First two tax periods of a genuinely new activity; qualifying companies with net turnover under EUR 1,000,000 | TRLRHL art 82.1.b-c: ownership continuity, reference-period and group conditions below | https://www.boe.es/buscar/act.php?id=BOE-A-2004-4214 |
| Name certificate | Up to 3 names; decided within 3 working days; reservation 6 months; certificate valid 3 months for the deed | RRM arts 410.1, 411.1, 412.1, 414.1 | https://www.boe.es/buscar/act.php?id=BOE-A-1996-17533 |
| Fast track (estatutos tipo, CIRCE) | Up to 5 names; 6 working hours from the name request; notary appointment within 12 working hours from starting electronic processing; registry within 6 working hours of electronic receipt of the required deed/NIF/exemption documents, during registry opening hours | Ley 14/2013 art 15.3 and 15.5 | https://www.boe.es/buscar/act.php?id=BOE-A-2013-10074 |
| Bank deposit certificate | Valid 2 months | LSC art 62.3 | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 |
| Provisional NIF | Assigned within 10 days | RGAT art 24.1 | https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984 |
| Registration of the deed | Within 15 days of the filing entry, with the statutory restart for withdrawal, correction of defects or registration of a pending prior title | Código de Comercio art 18.4 | https://www.boe.es/buscar/act.php?id=BOE-A-1885-6627 |
| Legalisation of books | Within 4 months of year end | Ley 14/2013 art 18.1 | https://www.boe.es/buscar/act.php?id=BOE-A-2013-10074 |

**Tax-rate conditions.** Apply the table only to the appropriate State LIS taxpayer. The micro limit uses prior-period net turnover, with annualisation and group aggregation under art 101.2–3; the EUR 50,000 first band is prorated by period days/365 for a short period (or the base if lower). The 23% route requires art 101 status: normally prior turnover below EUR 10 million, with its annualisation/group rules and conditional three-period continuation after crossing the limit; patrimonial entities are excluded. Other statutory special rates take priority. The 15% new-activity rate requires economic activity, excludes a linked predecessor's transferred activity and a prior-year individual activity where that individual owns more than 50%, excludes group membership and patrimonial entities, and applies to the first positive-base period and the immediately following period even if that next period is loss-making. Being newly incorporated alone does not establish eligibility. Detailed computations and the full special-regime tests belong to `es-corporate-tax`.

**IAE conditions.** The first-two-period exemption does not restart where the activity existed under another owner, including merger, split or a contributed business branch. The turnover exemption uses the statutory reference period, all activities and control-group totals; it is not simply this year's standalone receipts. Individuals are separately exempt under art 82.1.c. An exemption from the tax does not replace the census/registration checks.

## The method, step by step

#### Step 1: Reserve Company Name (Certificación Negativa de Denominación)

- **Reserve company name** -- Apply to the Registro Mercantil Central. An ordinary request may list up to three names (RRM art 410.1); the fast-track route allows up to five (Ley 14/2013 art 15.3.b). The Registrar decides within three working days (RRM art 411.1). The name is reserved for six months from the certificate (RRM art 412.1). The certificate itself is valid for three months to grant the deed; after that a new one is requested (RRM art 414.1).

#### Step 2: Open Bank Account and Deposit Capital

- **Open bank account and deposit capital** -- Open an account in the company's name and deposit the cash capital. The notary attaches the bank's deposit certificate to the deed; the certificate is valid for two months (LSC art 62.1, 62.3). For an S.L. the founders may instead declare in the deed that they are jointly liable to the company and its creditors for the reality of the cash contributions, and then no certificate is needed (LSC art 62.2).

#### Step 3: Draft Estatutos Sociales (Articles of Association)

- **Draft estatutos sociales** -- Include the art 23 matters: company name, objects, registered office, capital and numbered shares/participations and their rights, administration structure/number/term/remuneration where any, and the procedure for collective deliberation and decisions. Standard bylaws (estatutos tipo) in standard format can be used with the fast-track route (Ley 14/2013 art 15.1-15.2).

#### Step 4: Sign Escritura de Constitución Before Notary

- **Sign escritura de constitución before notary** -- All founders grant the deed personally or through a representative (LSC art 21). Prepare their tax identification, contribution evidence or the S.L. reality declaration, current name certificate, statutes and initial administrators' details (arts 22–23). Physical attendance is not universal: a cash-funded S.L. can use the fully online notarial procedure under arts 22 bis and 40 bis–quinquies; in-kind contributions cannot use it. The notary can require a physical appearance for documented identity/fraud or capacity/representation reasons, while the rest can remain online. Confirm the accepted identification/representation route before booking. Specific fees and document-acceptance arrangements remain on the non-usable holds below.

#### Step 5: Obtain NIF Provisional (Tax ID)

- **Obtain NIF provisional** -- Apply to AEAT with Modelo 036 before any business delivery, service, acquisition, receipt, payment or hiring, and in any case within one month of constitution (RGAT art 23). This may need to precede the bank/deed step: a duly signed agreement to form the entity and proof of the applicant's representation can support a provisional NIF before the deed (art 24.2; AEAT provisional-NIF instructions). AEAT's assignment period is 10 days, subject to verification and possible refusal for untrue data. Supply the deed, statutes and registration evidence for the final NIF within one month of registration; request it through a census modification with the pending documents (art 24.3–4). A documentation request and eventual revocation can follow non-compliance. In standard CIRCE processing the notary sends the request immediately; that is not a promise of immediate issue (Ley 14/2013 art 15.4.b). Use the current term NIF.

#### Step 6: File with Registro Mercantil Provincial

- **File with Registro Mercantil Provincial** -- Submit the escritura to the provincial mercantile registry. The ordinary maximum is 15 days from the presentation entry; withdrawal, correctible defects and a pending prior title restart the clock from return, correction or the prior registration (Código de Comercio art 18.4). The company gains legal personality on registration (LSC art 33). Company formation is exempt under the operaciones societarias rule (TRITPAJD art 45.I.B.11); the standard CIRCE registry receives proof of that exemption (Ley 14/2013 art 15.5). This does not establish every contribution's other tax consequences.

#### Step 7: Register for Taxes and Social Security

- **Register for taxes and social security** -- Modelo 036: register for Impuesto sobre Sociedades and IVA with AEAT. Autónomo societario: a director or manager who works for the company for pay, habitually, personally and directly, and has effective control of it (at least half the capital, or the presumptions below) must register in RETA (LGSS art 305.2.b). Register as employer with TGSS before activities requiring that registration, and arrange the applicable worker's affiliation/alta before services or own-account activity starts (RD 84/1996 arts 5, 27 and 32). A shareholding without the activity/control conditions does not by itself establish RETA.

### Capital requirements

**Capital Requirements table**

| Entity Type | Min. Share Capital | Min. Paid-Up | Payment Timing | In-Kind Contributions |
| --- | --- | --- | --- | --- |
| S.L. | €1 (legal min. since 2022) | 100% of subscribed capital (LSC art 78) | At constitution | Permitted. Founders are jointly liable for the reality and stated value of in-kind contributions (LSC art 73); the liability action has a five-year prescription period from the contribution (LSC art 75). Article 76 excludes the solidary liability for the members whose contributions undergo the SA valuation procedure; an informal valuation is insufficient. |
| S.L. (recommended) | €3,000 | 100% | At constitution | Permitted |
| S.A. | €60,000 (LSC art 4.2) | 25% of the nominal value of each share (€15,000 on €60,000) (LSC art 79) | At constitution | Permitted: registry-appointed independent expert report is the ordinary art 67 rule, subject to the defined art 69 exceptions and their valuation safeguards. Do not claim an exception without checking its facts |

### Costs

**Costs Breakdown table**

| Cost Component | Amount (EUR) | Notes |
| --- | --- | --- |
| Certificación negativa (name) | Registry fee | Registro Mercantil Central |
| Notary fees | Obtain an actual applicable fee quote | Amount/tariff application not established here |
| Registro Mercantil Provincial | Obtain an actual applicable fee quote | Registration of escritura; amount not established here |
| AEAT registration (NIF) | Modelo 036 | |
| ITP-AJD on formation | Exempt | Operaciones societarias exemption (Ley 14/2013 art 15.5) |
| Share capital deposit | €3,000 (recommended) | Minimum €1 |
| Gestoría / legal fees (optional) | Market price | Full formation service |

The euro fee estimates are non-usable holds below, not a formation budget. The recommended capital deposit is company funding, not a professional fee.

#### Annual Maintenance

**Annual Maintenance table**

| Item | Cost (EUR) |
| --- | --- |
| Autónomo societario (administrador) | Where the special category/90-day final-regularisation test applies, the floor is €1,424.40 a month (LGSS art 308.1.a.4ª; Orden PJC/297/2026 arts 3 and 18.4). At the ordinary full-coverage 31.50% benchmark that is €448.69 a month; only 12 covered months at that same rounded amount give €5,384.28. This is not a universal bill; see Case 2. Detail: [es-social-contributions](es-social-contributions.md) |
| Asesoría fiscal / gestoría | Market price |
| Registro Mercantil (cuentas anuales deposit) | Registry fee |
| Impuesto sobre Actividades Económicas (IAE) | Exempt in the first two periods of a genuinely new activity or under the qualifying turnover exemption below €1,000,000; apply the reference-period/group conditions above (TRLRHL art 82.1.b-c) |

### Post-formation compliance

**Post-Formation Compliance table**

| Obligation | Deadline | Authority |
| --- | --- | --- |
| Cuentas anuales (annual accounts) | Directors prepare them within 3 months of year end (LSC art 253.1); the general meeting approves them within the first 6 months (LSC art 164.1); deposit within 1 month of approval (LSC art 279.1) | Registro Mercantil |
| Impuesto sobre Sociedades (corporate tax) | Within 25 calendar days after the 6 months following period end; nominally 1–25 July for a calendar year (LIS art 124.1). Check the annual filing/payment calendar before acting | AEAT |
| IVA declarations | For a quarterly periodic filer, normally Modelo 303 in the first 20 calendar days of April, July and October and first 30 of January (RIVA art 71.4). Monthly filers include large-volume, monthly-refund and VAT-group cases under art 71.3; a VAT group uses its own forms. Exclusively exempt activities may have no periodic return. Modelo 390 is due in the first 30 days of the following January only where required, not for exonerated filers (art 71.1/7). Check the applicable calendar/payment method | AEAT |
| Retenciones (withholding returns) | For payments subject to withholding: Modelo 111 for relevant work/professional income; Modelo 115 for qualifying urban-property rent. Normally first 20 calendar days of April, July, October and January; monthly in the art 108.1 large-volume/acquisition cases and specified public-administration cases (RIRPF art 108.1). Renting or hiring alone does not prove a withholding liability | AEAT |
| Titularidad real (UBO) | The company must obtain, keep and update information on its beneficial owners (Ley 10/2010 art 4 bis.1) | Registro Mercantil / Registro de Titularidades Reales |
| Legalización de libros (book legalisation) | Electronically, within 4 months of year end (Ley 14/2013 art 18.1) | Registro Mercantil |

### Bank account opening

#### Documents Typically Required

- **Prepare and confirm the bank's requirements** -- The original checklist is the registered or unregistered deed, NIF, founders'/directors' identification, address and business-activity evidence. These are preparation prompts, not proof that every bank accepts the same documents or opens an account before registration. Banks must identify and take reasonable steps to verify the beneficial owner before the relationship (Ley 10/2010 art 4.1). The actual bank/document acceptance is a non-usable hold below.

#### Typical Timeline

- **Typical timeline for bank account opening** -- Set by each bank; see Not yet confirmed. The capital deposit certificate is valid for two months (LSC art 62.3).

#### Common Banks

Bank choice and the availability of a deposit certificate are provider-specific. Do not promise that every traditional or digital bank supplies an acceptable certificate. Confirm the selected bank/notary route or the statutory S.L. cash-reality declaration; see the non-usable hold below.

### Foreign founders

**Foreign Founder Considerations table**

| Question | Answer |
| --- | --- |
| Non-resident directors allowed? | The general LSC appointment rules do not require Spanish residence; apply arts 212–213 capacity, incompatibility and disqualification rules and obtain the tax identification. This does not decide the person's immigration, tax residence or applicable social-security regime |
| NIE for incorporation | A foreign individual's tax number (NIF) is the NIE. A foreigner without an NIE asks AEAT to assign an NIF before any operation with tax effects (RGAT art 20.1-20.2) |
| Physical presence required? | Ordinary personal/representative execution or, for an eligible cash-funded S.L., the fully online notarial route; the notary's documented identity/capacity exceptions can require attendance (LSC arts 21, 22 bis, 40 quinquies) |
| Apostille requirements | Documents in a foreign language need a sworn translation into Spanish (or the other official language of the province), and foreign public documents need an apostille or legalisation, unless a law or treaty exempts them (Ley 14/2013 art 15.3.a) |
| Autónomo obligation | A director with effective control of the company who works for it for pay registers in RETA (LGSS art 305.2.b), if Spanish social security applies to them |
| EU/non-EU differences | See Not yet confirmed |

**Effective control (LGSS art 305.2.b):** direct or indirect ownership of at least half the capital establishes control in all cases. Rebuttable presumptions apply where at least half is held by the cohabiting spouse and/or relatives by blood, affinity or adoption up to the second degree; personal ownership is at least one third; or personal ownership is at least one quarter with management functions. TGSS can prove control by other means outside those presumptions. Control alone does not replace the habitual, personal, direct and lucrative activity test.

### Timeline

**Timeline table**

| Step | Duration | Source |
| --- | --- | --- |
| Obtain NIE (if foreign founder) | See Not yet confirmed | |
| Name reservation (certificación negativa) | Within 3 working days (fast track: 6 working hours) | RRM art 411.1; Ley 14/2013 art 15.3.b |
| Draft estatutos and prepare documents | Founders' own time | |
| Open bank account and deposit capital | Set by the bank; certificate valid 2 months | LSC art 62.3 |
| Notary appointment (escritura) | Fast track: within 12 working hours of starting | Ley 14/2013 art 15.3.c |
| NIF provisional (AEAT) | Within 10 days | RGAT art 24.1 |
| Registro Mercantil registration | Ordinary 15-day clock with statutory restarts; standard CIRCE 6 working hours from complete electronic receipt during registry hours | Código de Comercio art 18.4; Ley 14/2013 art 15.5.a |
| Social security registration | Before starting work | [es-social-contributions](es-social-contributions.md) |

For the separate fully online S.L. route, LSC art 40 quater provides six working hours for standard coded deed/statutes and five working days otherwise, counted from the next day after presentation (or return of a withdrawn document), with the specified exceptional technical/complexity notification. These are distinct from the Ley 14/2013 CIRCE clocks. Obtain identification and confirm the chosen route early; no overall completion time is promised.

## Worked cases

### Case 1: EUR 1 capital or EUR 3,000? (a decision)

Two founders form an S.L. that makes a profit of EUR 10,000 in its first year. Using the block's initial capital-only gap and EUR 1 of capital, the minimum art 4.1 allocation is 20% of that profit, EUR 2,000. The target gap is EUR 2,999, leaving EUR 999 still to accumulate from future profits. No second-year profit is supplied, so completion in the next year or over two years cannot be promised. On a liquidation with insufficient assets to pay debts, members answer jointly for the EUR 2,999 difference. Paying EUR 3,000 at the deed avoids those two special art 4.1 rules; it does not remove the ordinary art 274 reserve (10% of profit until at least 20% of share capital). The choice is a funding decision, not a claim that EUR 3,000 is a fee or that all reserve duties disappear.

```oa-check
name: Spain 2026 S.L. EUR 1 capital legal reserve
inputs:
  capital: 1
  floor: 3000
  profit_year1: 10000
  reserve_rate: 0.20
steps:
  - gap: floor - capital
  - reserve_year1: min(profit_year1 * reserve_rate, gap)
  - reserve_still_needed: gap - reserve_year1
expected:
  gap: 2999
  reserve_year1: 2000
  reserve_still_needed: 999
```

### Case 2: the controlling director's RETA cost

A director with 60% of the capital works for the company for pay. That holding establishes control; RETA follows if the work is habitual, personal and direct and Spanish social security applies (LGSS art 305.2.b). Where the relevant categories total at least 90 days during the period being regularised, the final monthly base cannot be below EUR 1,424.40; the rule does not first start on day 91. The 2026 order permits retaining a 2025 provisional base during 2026, subject to final regularisation. The original arithmetic below is a floor benchmark: EUR 1,424.40 × 31.50%, rounded monthly, gives EUR 448.69, and 12 such covered months give EUR 5,384.28. The supplied facts do not establish twelve months, actual net income, coverage exceptions or reductions: do not present this as the director's final bill. Higher applicable income-based bases and individual coverage can change it; use `es-social-contributions` for that assessment.

```oa-check
name: Spain 2026 autonomo societario minimum RETA cost
inputs:
  base: 1424.40
  rate: 0.3150
steps:
  - monthly: round(base * rate, 2)
  - yearly: monthly * 12
expected:
  monthly: 448.69
  yearly: 5384.28
```

## When to refuse or refer

- **R-ES-F1 -- Capital of €1 without understanding consequences** -- €1 is the legal minimum since 2022, but below €3,000 at least 20% of profit goes to the legal reserve, and the members are jointly liable for up to €3,000 less the capital if the company is wound up short of assets (LSC art 4.1). Always advise on these constraints before proceeding.
- **R-ES-F2 -- Forgetting autónomo societario obligation** -- Check all the activity, control and applicable-regime conditions, not control alone. Where the special 90-day regularisation test applies, the final 2026 floor is €1,424.40; €448.69 at the full-coverage 31.50% benchmark is conditional, as in Case 2.
- **R-ES-F3 -- Not depositing annual accounts** -- The filing deadline and registry-closure trigger differ: under RRM art 378, closure can apply once a year has passed from year end without deposit of duly approved accounts, subject to its exceptions. LSC art 282 preserves listed registrations, including director departures, revocation of powers, dissolution/liquidators and judicial/administrative orders. Assess the actual closure exceptions rather than promising every filing is barred. ICAC proceedings can impose €1,200–€60,000, with an upper limit of €300,000 per delay year where the company or group has annual turnover above €6,000,000 (art 283).
- **R-ES-F4 -- Identification not ready before the deed** -- Check each foreign individual's NIE or AEAT-assigned NIF and the notary's identification/representation requirements early (RGAT arts 20–21). Do not insist on an NIE where the statutory tax-assigned NIF route is available, or promise immediate company-NIF issue.
- **R-ES-F5 -- Shell company request** -- This skill will not assist in forming a company without genuine economic substance. Spanish companies must obtain, keep and update their beneficial-owner information (Ley 10/2010 art 4 bis), and banks and notaries identify the beneficial owner before acting (art 4).

## Sources

| Source | What was read | URL | Read on |
| --- | --- | --- | --- |
| LSC, RDL 1/2010 | Read for arts 1, 4, 12–14, 19–23, 33, 36, 40 bis–quinquies, 62–63, 67, 69, 73, 75–76, 78–79, 164, 212–213, 253, 263, 265.2, 274, 279, 282–283: formation, online access, capital, reserves, audit, deposit and liability | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10544 | 2026-11-30 gap/condition reads; original record 2026-11-14 |
| Ley 14/2013 | Read for art 15 CIRCE document/clock triggers and foreign documents, and art 18 electronic books | https://www.boe.es/buscar/act.php?id=BOE-A-2013-10074 | 2026-11-30; original record 2026-11-14 |
| RRM, RD 1784/1996 | Read for arts 378 and 410–414: closure trigger/exceptions and separate name reservation/certificate periods | https://www.boe.es/buscar/act.php?id=BOE-A-1996-17533 | 2026-11-30; original record 2026-11-14 |
| Código de Comercio | Read for art 18.4 ordinary registration clock and restarts | https://www.boe.es/buscar/act.php?id=BOE-A-1885-6627 | 2026-11-30; original record 2026-11-14 |
| RGAT, RD 1065/2007 | Read for arts 20–24: foreign individuals' NIF, application before operations, provisional/final conditions | https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984 | 2026-11-30; original record 2026-11-14 |
| LIS, Ley 27/2014 | Read for arts 2, 7 and 124; reused actual arts 29/101/DT44 quotations for unchanged 2026 rate conditions | https://www.boe.es/buscar/act.php?id=BOE-A-2014-12328 | 2026-11-30 for 2/7/124; rates read 2026-10-28, applicability 2026-11-27 and 2026-11-30; original formation record 2026-11-14 |
| RIVA, RD 1624/1992 | Read for art 71.1/3/4/7 periodic filing scope, exceptions, monthly categories and annual-summary exemptions | https://www.boe.es/buscar/act.php?id=BOE-A-1992-28925 | 2026-11-30; original record 2026-11-14 |
| RIRPF, RD 439/2007 | Read for art 108.1 withholding periods and monthly exceptions | https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820 | 2026-11-30; original record 2026-11-14 |
| LGSS, RDL 8/2015 | Read for art 305.2.b effective control/activity; reused art 308.1.a.4ª exact final-floor/90-day quotation | https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724 | 2026-11-30 for 305; floor read 2026-10-28, applicability 2026-11-27 and 2026-11-30; original record 2026-11-14 |
| Orden PJC/297/2026 | Read for 2026 applicability; reused arts 3, 18 and 37 exact floor, provisional-base and ordinary component-rate quotations | https://www.boe.es/buscar/act.php?id=BOE-A-2026-7296 | 2026-10-28 actual quotations; applicability 2026-11-27 and 2026-11-30; original formation record 2026-11-14 |
| TRLRHL, RDL 2/2004 | Read for art 82.1.b-c IAE activity-continuity, reference-period and group conditions | https://www.boe.es/buscar/act.php?id=BOE-A-2004-4214 | 2026-11-30; original record 2026-11-14 |
| Ley 10/2010 | Read for arts 4 and 4 bis beneficial-owner identification and maintenance, not an annual-filing procedure | https://www.boe.es/buscar/act.php?id=BOE-A-2010-6737 | 2026-11-30; original record 2026-11-14 |
| TRITPAJD, RDL 1/1993 | Read for art 45.I.B.11 formation exemption | https://www.boe.es/buscar/act.php?id=BOE-A-1993-25359 | 2026-11-30 |
| Civil Code | Read for art 1911 ordinary personal debt liability | https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763 | 2026-11-30 |
| LIRPF, Ley 35/2006 | Read for arts 8 and 27 individual-tax scope and economic activity | https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764 | 2026-11-30 |
| RD 84/1996 | Read for arts 5, 27 and 32 employer inscription and prior affiliation/alta | https://www.boe.es/buscar/act.php?id=BOE-A-1996-4447 | 2026-11-30 |
| AEAT provisional NIF | Read for Modelo 036, signed formation agreement and representation | https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/guia-practica-cumplimentacion-modelo-censal-036/anexos/anexo-01-solicitud-nif-documentacion-aportar/modelos-utilizar-documentacion-aportar/personas-juridicas-entidades-sin-personalidad/nif-provisional.html | 2026-11-30 |
| AEAT Modelo 111 | Read for payment/withholding scope, including work and professional income | https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/guia-practica-cumplimentacion-modelo-censal-036/capitulo-09-retenciones-ingresos-cuenta/modelo-111.html | 2026-11-30 |
| AEAT Modelo 115 | Read for qualifying urban-property rent withholding scope | https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/guia-practica-cumplimentacion-modelo-censal-036/capitulo-09-retenciones-ingresos-cuenta/modelo-115.html | 2026-11-30 |
| AEAT 2026 VAT manual FAQ | Read for Modelo 303 scope, quarterly deadlines and conditional 390, not a conclusion that an SL qualifies for the simplified regime | https://www3.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-iva-2026/capitulo-07-fiscalidad-pymes-regimen-simplificado/cuestiones-frecuentes-planteadas-capitulo.html | 2026-11-30 |
| AEAT Modelo 390 filing period | Read for first 30 calendar days of the following January; the page's specific January 2026 date is not a new 2027 calendar | https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/iva/modelo-390-iva-declaracion-resumen-anual_/plazos-presentacion.html | 2026-11-30; original record 2026-11-14 |

**Not yet confirmed: non-usable holds. Do not quote these as fees, completion times or filing advice. Check this point with one of our partner accountants.**

- **Fees and commercial budget:** the historical figures remain unverified: name certificate €16–€22; notary €150–€600; registry €100–€400; gestoría €300–€1,200; asesoría €100–€300 per month; deposit of accounts €40–€80; total €270–€2,200. The applicable tariffs and provider quotes were not established here.
- **Practical completion times:** the old estimates (name 1–3 days, registry 5–15 working days, overall 1–3 weeks or 4–5 days fast track, NIE 1–6 weeks, bank 1–5 days digital or 1–3 weeks traditional) are not usable commitments. Only the conditional statutory clocks above are established.
- **Banks and documents:** the historical names Santander, BBVA, CaixaBank, Sabadell, Qonto and Revolut Business are not recommendations or proof of account/certificate availability. Provider-specific KYC, certificate acceptance, fees and opening arrangements need confirmation.
- **Foreign-person outcome:** EU/non-EU visa/work-permission differences and the actual cross-border social-security determination have not been established for a particular founder. Appointment or an NIE/NIF does not settle them.
- **UBO submission mechanics:** the duty to obtain, maintain and update ownership information is established; the particular annual registry/central-register filing procedure and the historical “at constitution and on any change” submission claim are not usable instructions here.

The old €370 monthly RETA estimate is superseded by the conditional 2026 calculation, not retained as a live rate. The old immediate-CIF claim is superseded by the NIF application/assignment rules above. The old universal physical-attendance/POA claim is replaced by the ordinary and online routes and the actual document exceptions.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute legal, tax, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional before acting upon.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `spain-formation` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/spain-formation. If neither is available, confirm every figure against the official source pages cited above before relying on it.
