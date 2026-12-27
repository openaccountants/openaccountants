---
name: italy-bookkeeping
description: "Use this skill whenever asked about bookkeeping, chart of accounts, Piano dei Conti, financial statements, P&L format, balance sheet layout, bank reconciliation, expense classification, asset capitalisation, or day-to-day accounting for an Italian entity. Trigger on phrases like \"piano dei conti\", \"chart of accounts Italy\", \"bilancio\", \"conto economico\", \"stato patrimoniale\", \"OIC principles\", \"Codice Civile accounting\", \"regime forfettario bookkeeping\", \"capitalise or expense Italy\", \"ammortamento\", \"depreciation Italy\", \"bank reconciliation Italy\", \"microimpresa\", \"bilancio abbreviato\", \"bookkeeping Italy\", or any question about recording transactions, classifying expenses, or preparing accounts under Italian law. Provides a working account map and supported Civil Code presentation rules; statutory-books compliance and unverified tax outcomes have explicit non-usable boundaries."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/italy-bookkeeping"
  jurisdiction: "IT"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Bookkeeping in Italy: books, registers, accounting basis, chart of accounts and Civil Code formats

A working account map, transaction reconciliation and Civil Code layouts for the stated Italian accounting population. The original tax-year 2026 scope and two worked cases remain. Statutory-books compliance, unverified company tax adjustments and specialist measurement cannot be determined from this Guide; the two original worksheets are arithmetic only, not usable regime or tax decisions.


Companion to `it-income-tax`, `italy-vat-return` and `italy-einvoice`.

## Scope

### Outcomes awaiting complete source proof

The working chart, document reconciliation and quoted Civil Code presentation/valuation rules remain usable within the actual reporting framework. This Guide does not determine the required statutory books/registers, their formalities or retention/destruction dates; simplified-regime entitlement or register elections; company expense, interest or depreciation deductions; or specialised revenue/deferred-tax measurement. Do not select a regime, certify a books checklist, post an unsupported measurement entry, calculate a final tax adjustment or destroy records from these withdrawn methods. Ordinary missing proof is not a rare referral.

Read the existing entity records and actual accounting/tax period. No universal calendar-year or twelve-month company-period determination is supplied. The original 2026 scope does not resolve a changed or non-calendar period. Retain the actual period without assuming a statutory answer.

Who is in: sole traders, partnerships, professionals and S.r.l./S.p.A. using the applicable methods stated below. For companies establish the actual IFRS duty/election under D.Lgs. 38/2005 articles 2, 2-bis, 3 and 4 before using the Civil Code/OIC chart. Being unlisted alone is insufficient. Listed companies, banks, insurers, consolidated/IFRS reporters, agriculture, non-profit bodies and special IVA schemes require their own applicable method.

Income tax: `it-income-tax` and `it-ires-corporate-tax`; VAT settlement: `italy-vat-return`; e-invoices: `italy-einvoice`; accounts/approval/audit triggers: `italy-financial-statements`. Routing is not proof of an entitlement or a substitute for the missing operative conditions.

### Quick reference

**Quick Reference table**

| Field | Value | Source |
| --- | --- |---|
| Accounting standards | Civil Code/OIC framework only after the actual IFRS duty/election test; article9-bis designates OIC as national issuer, rather than declaring every unlisted company in scope | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-02-28;38~art2!vig= |

Obtain the actual individual/entity accounting and tax period; no statutory period determination is supplied here. Preserve the existing evidence while retention, assessment-finality and electronic-storage conditions remain unresolved; this Guide supplies no disposal date. These are workflow boundaries, not legal period or retention instructions.

## Ask the client first

- Company, partnership, sole trader or professional?
- Revenue actually received last year, and is the main activity services or other?
- Forfettario, or an option for ordinary accounts (and when)?
- IVA registers with cash notes, or the registration-date option?
- Stock and depreciable assets held, with dates and costs?
- Companies: total assets, revenue and average staff for the last two years.

## The method, step by step

1. Identify the actual entity, period and reporting framework. Keep regime selection and statutory-books compliance unresolved where their full conditions are missing; the forfettario figures below are selected conditions, not a complete eligibility decision.
2. Inventory the actual books, invoices, contracts, bank exports, asset schedules and prior returns. Match each transaction to evidence and its real payer/recipient before using the suggested account map. The inventory is not a certified statutory checklist.
3. Reconcile invoices and payments. Separate proposed account classification from VAT liability, deduction and registration timing; no automatic sales-net-of-IVA journal or filing result is supplied here.
4. Apply only the quoted Civil Code accounting conditions and separately supported professional-income clauses below. Keep all withdrawn company-tax or specialised measurement amounts unresolved; an account number does not create a deduction.
5. Prepare the applicable Civil Code layouts and comparatives within their full statutory requirements. Route approval/filing questions to `italy-financial-statements`; establish actual register/retention duties before certifying compliance or disposing of records.

### Rates, bands and thresholds

| Item | Figure | Tax year | Source |
| --- | --- | --- | --- |
| Forfettario: prior-year revenue or fees, annualised, not above | EUR 85,000 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Forfettario substitute tax (start-up rate 5% for the first five years if the conditions are met) | 15% | 2026 | same |
| Professional's asset deductible in full, unit cost not above | EUR 516.40 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art54quinquies!vig=2026-11-27 |
| IRES rate | 24% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= |
| Micro company (art. 2435-ter): total assets / revenue / average staff, not above two of | EUR 220,000 / EUR 440,000 / 5 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435ter!vig= |
| Abbreviated accounts (art. 2435-bis): total assets / revenue / average staff, not above two of | EUR 5,500,000 / EUR 11,000,000 / 50 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435bis!vig= |

IRAP is not restated here: its rate and base are in `it-irap`.

### Recommended Chart of Accounts (Piano dei Conti)

OpenAccountants' own suggestion, not an official chart; checked against Civil Code art. 2424 and 2425.

#### Assets (1xxx): Stato Patrimoniale, Attivo

| Code | Account | CC Art. 2424 Reference |
| --- | --- | --- |
| 1000 | Immobilizzazioni immateriali | B.I |
| 1010 | Software (opere dell'ingegno) | B.I.3 |
| 1015 | Concessioni, licenze, marchi | B.I.4 |
| 1020 | Avviamento | B.I.5 |
| 1030 | Immateriali in corso | B.I.6 |
| 1110 | Terreni e fabbricati | B.II.1 |
| 1120 | Impianti e macchinari | B.II.2 |
| 1130 | Attrezzature industriali e commerciali | B.II.3 |
| 1140 | Macchine d'ufficio, computer, mobili, automezzi | B.II.4 |
| 1170 | Materiali in corso | B.II.5 |
| 1199 | Fondi ammortamento | Contra-asset |
| 1210 | Partecipazioni | B.III.1 |
| 1220 | Crediti immobilizzati, classified by intended durable use; show amounts due within next year separately | B.III.2 |
| 1310 | Materie prime | C.I.1 |
| 1320 | Prodotti finiti e merci | C.I.4 |
| 1400 | Crediti verso clienti | C.II.1 |
| 1410 | Crediti tributari | C.II.5-bis |
| 1420 | IVA a credito | C.II.5-bis |
| 1430 | Crediti verso altri | C.II.5-quater |
| 1440 | Ratei e risconti attivi | D |
| 1500 | Banca c/c and c/deposito | C.IV.1 |
| 1510 | Cassa | C.IV.3 |

#### Liabilities (2xxx): Stato Patrimoniale, Passivo

| Code | Account | CC Art. 2424 Reference |
| --- | --- | --- |
| 2000 | Fondi per rischi e oneri | B |
| 2010 | TFR | C |
| 2100 | Debiti verso banche | D.4 |
| 2200 | Debiti verso fornitori | D.7 |
| 2210 | Debiti tributari | D.12 |
| 2220 | IVA a debito | D.12 |
| 2230 | Debiti vs istituti previdenziali | D.13 |
| 2240 | Altri debiti | D.14 |
| 2250 | Acconti da clienti | D.6 |
| 2300 | Ratei e risconti passivi | E |

#### Equity (3xxx): Patrimonio Netto

| Code | Account | CC Art. 2424 Reference |
| --- | --- | --- |
| 3000 | Capitale sociale | A.I |
| 3010 | Riserva legale | A.IV |
| 3020 | Altre riserve | A.VI |
| 3100 | Utili (perdite) portati a nuovo | A.VIII |
| 3200 | Utile (perdita) dell'esercizio | A.IX |

#### Revenue (4xxx): Conto Economico, Valore della Produzione (A)

| Code | Account | CC Art. 2425 Reference |
| --- | --- | --- |
| 4000 | Ricavi delle vendite e delle prestazioni | A.1 |
| 4010 | Variazioni rimanenze prodotti | A.2/3 |
| 4020 | Incrementi immobilizzazioni per lavori interni | A.4 |
| 4100 | Altri ricavi e proventi | A.5 |
| 4110 | Contributi in conto esercizio | A.5 (shown separately) |

#### Cost of Production (5xxx): Conto Economico, Costi della Produzione (B)

| Code | Account | CC Art. 2425 Reference |
| --- | --- | --- |
| 5000 | Acquisti materie prime e merci | B.6 |
| 5100 | Servizi: consulenze, utenze, manutenzioni, assicurazioni, pubblicità, trasporti, telefono, spese bancarie (sub-accounts 5110 to 5180) | B.7 |
| 5200 | Godimento beni di terzi | B.8 |
| 5300 | Salari e stipendi | B.9.a |
| 5310 | Oneri sociali | B.9.b |
| 5320 | TFR dell'esercizio | B.9.c |
| 5400 | Ammortamento immateriali | B.10.a |
| 5410 | Ammortamento materiali | B.10.b |
| 5420 | Svalutazione crediti | B.10.d |
| 5500 | Variazione rimanenze materie prime | B.11 |
| 5600 | Accantonamenti per rischi | B.12 |
| 5700 | Altri accantonamenti | B.13 |
| 5800 | Oneri diversi di gestione | B.14 |

#### Financial Income/Expenses (6xxx): Conto Economico: C & D

| Code | Account | CC Art. 2425 Reference |
| --- | --- | --- |
| 6000 | Proventi da partecipazioni | C.15 |
| 6100 | Interessi attivi | C.16 |
| 6200 | Interessi passivi | C.17 |
| 6300 | Utili/perdite su cambi | C.17-bis |
| 6400 | Rivalutazioni | D.18 |
| 6500 | Svalutazioni | D.19 |

#### Tax (7xxx)

**IRES rate**

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= |  |
| IRES, standard rate | 24% | "con l'aliquota del 24 per cento" | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= |

**IRAP ordinary rate**

The ordinary basic IRAP figure is 3.9%, supported by the historical article16 wording plus L. 190/2014 article 1(22) repealing the 2014 reduction, read with current article16. It is not a universal client rate or a deferred-tax measurement instruction. No entity-specific region/sector/base calculation is supplied; see `it-irap`.

Sources read 1 December 2026: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art16!vig=2013-12-31 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig= (comma22) ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art16!vig= . The original 2025-instruction 3.9% figure is retained historically, not relied on as current proof.

**Tax chart of accounts**

| Code | Account | Notes |
| --- | --- | --- |
| 7000 | IRES dell'esercizio | Rate in the IRES table |
| 7010 | IRAP dell'esercizio | Account caption only; establish the actual entity/year/region/sector rate and base under `it-irap` before computing a charge |
| 7020 | Imposte differite e anticipate | Art. 2425 item 20 |
| 7030 | Acconti d'imposta | Credit against the tax liability |

### Revenue Recognition

**Revenue recognition scenarios**

| Scenario | Treatment |
| --- | --- |
| **Company accounts under the Civil Code framework** | Accruals basis (competenza); not a universal tax-income or register rule |
| **Regime forfettario** | No coefficient-income computation or record exemption is supplied here. Selected statutory rate/gate conditions below do not determine the complete regime method |
| **Regime ordinario** | The company Civil Code accrual principle is stated separately; no statutory books/double-entry duty is determined by this regime label alone |
| **Regime semplificato** | Full tax timing/components and interaction with asset registers are not supplied. Do not apply a receipts-minus-payments computation from this row |
| **Professionals** | Cash basis subject to TUIR54 and its explicit exceptions; remuneration received in the following period after payment by a withholding agent follows that agent's withholding-obligation period. Separately reconcile excluded legal payer-borne contributions and analytic expense/shared-premises reimbursements with their deduction restrictions; see `it-income-tax`. |
| **IVA on sales** | Suggested2220 is a liability account only after the actual VAT treatment is established. This Guide supplies no universal net-revenue/VAT posting or VAT registration deadline |
| **Advance payments** | Establish the contract and the applicable accounting/tax basis. An actual customer advance is mapped to D.6 acconti (suggested2250); it is not automatically an E risconto. Ratei/risconti require costs or income common to two or more periods whose amount varies with time (art.2424-bis). A professional's cash-tax timing is separately tested. |

#### Tax Regimes for Individuals/Small Businesses

Forfettario is not selected by the EUR 85,000 threshold alone. The prior year's specified staff costs must also not exceed EUR 20,000 gross; combine activities for the receipts test and apply the statutory special-regime, residence, property/vehicle-sale, entity-interest/control and current/recent-employer exclusions. For 2026 the specified prior employment/similar-income exclusion threshold is EUR 35,000, subject to the ceased-employment exception. Receipts above EUR 100,000 cause the stated same-year exit and IVA from the crossing operation; ordinary loss of conditions instead normally affects the next year. The 5% start-year-plus-four rate requires no relevant business/art/profession in the preceding three years, no mere continuation except compulsory practice, and the inherited business's prior receipts within the ceiling. Ordinary election binds for at least three years. These are selected proved conditions, not a complete regime, coefficient-income or books-exemption decision. Obtain the complete applicable method from `it-income-tax` before a real entitlement or income calculation.

**Forfettario**

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |  |
| Prior-year revenue or fees, annualised, not above | EUR 85,000 | "non superiori a 85.000 euro" | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 |
| Substitute tax | 15% | "nella misura del 15%" | same |
| Start-up rate, first five years, if conditions met | 5% | "ridotta al 5% per i primi cinque anni" | same |

**Simplified accounts limits**

The previous 500000 services / 800000 other figures remain only as numerical inputs to the original Case 1 worksheet. The complete population, revenue basis, mixed-activity, startup, election and continuation conditions were not established here. The prior automatic simplified/ordinary selection and statutory-books result are withdrawn. No statement that companies always keep a particular set of books is supplied by the incomplete article18 quotation.

### Expense Classification

Company expense classification is separate from tax deductibility. The former company percentage/cap tables and automatic deduction instructions are withdrawn. Their legacy figures remain only in the non-usable Case 2 worksheet and Sources notes.

| Expense Type | Suggested Code | Boundary |
| --- | --- | --- |
| Rent, utilities, fees, insurance, advertising, bank charges | 5200,5100 | Classify the evidenced transaction under the actual accounting basis; no automatic full tax deduction |
| Travel, accommodation, hotels, meals or employee trips | 5100 | No company deduction percentage, payment/place test or exception determination is supplied |
| Entertainment | 5800 | No company revenue-slice cap, eligibility, payment or deduction result is supplied |
| Telephone and electronic communications | 5170 | No company deduction share is supplied; the separately quoted professional rule is not an S.r.l. rule |
| Vehicle costs, fuel, agents or mixed staff use | 5100 | No company/agent share or purchase/lease/hire/fuel deduction result is supplied |
| Interest expense | 6200 | No net-interest/ROL definition, carry, exception or deduction computation is supplied |
| Fines and penalties | 5800 | The account caption does not establish deductibility or a universal nondeduction rule |
| Depreciation | 5400/5410 | Use the supported accounting useful-life conditions; no company tax coefficient, first-year or incentive result is supplied |

Professionals follow the separate actually quoted TUIR54/54-ter/54-quinquies scopes. For qualifying terminal equipment for public electronic communications, the quoted professional rule covers depreciation, leasing/hire and use/maintenance expenses at 80%; it does not classify every software or online charge as that equipment. Mixed-use professional movable assets other than the specified article164vehicles have the quoted 50% limitation. Those statements do not prove any company expense deduction. The full professional paragraphs and exclusions remain in the claims; see `it-income-tax` for the complete applicable computation.

### Asset vs Expense Thresholds

#### Capitalisation Rules

For Civil Code accounts, intended durable use determines immobilisation under 2424-bis. Article 2426(1) uses purchase/production cost, including the specified incidental/directly attributable costs; finite-life assets are systematically depreciated over remaining useful use under 2426(2). A low tax-expensing ceiling does not by itself authorise immediate accounting expense or replace the useful-life schedule. Keep the accounting and tax-basis registers separate; an unverified sector coefficient is not supplied by an account label.

**Capitalisation rules table**

| Rule | Treatment |
| --- | --- |
| **Small assets, businesses** | No company tax-expensing option or ceiling is supplied. The original 516.46 figure is non-usable history under Sources; accounting classification is separate |
| **Small assets, professionals** | Separate limit, table below |
| **Forfettario** | No coefficient-income/depreciation computation is established here |
| **Tax** | No company first-year depreciation result is supplied; the separate professional paragraph below has its own population and conditions |

**TUIR art. 54-quinquies**

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art54quinquies!vig=2026-11-27 |  |
| Professional qualifying instrumental asset: permitted full deduction in the period of acquisition expenditure, unit cost not above | EUR 516.40 | Excludes immovable property and the specified art/antique/collectible assets; separate mixed-use limitations still apply | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art54quinquies!vig=2026-11-27 |

#### Depreciation Rates (DM 31 December 1988: Coefficienti di Ammortamento)

No sector or asset-group coefficient is supplied. The ordinary company coefficient, tax starting date, first-year reduction, acceleration/repeal and special-incentive claims are withdrawn; do not produce a company tax schedule or deduction from them.

For the qualifying professional instrumental assets in the complete quoted 54-quinquies paragraph, annual deductions cannot exceed the applicable ministerial coefficients, halved for the first tax period; the source itself excludes immovable property and the specified art/antique/collectible assets. No actual coefficient is established here. Neither this professional rule nor a low-cost tax option replaces the Civil Code useful-life schedule. No super-ammortamento or post-2026 replacement-law outcome is provided.

### P&L Format (Conto Economico)

Art.2425 Codice Civile, for years starting from 1 January 2016 (D.Lgs.139/2015), costs by nature. This outline retains the main groupings, including derivatives, rather than substituting for all applicable statutory subheadings:

~~~
A) VALORE DELLA PRODUZIONE: items 1 to 5. Totale
B) COSTI DELLA PRODUZIONE: items 6 to 14 (9 personale a to e;
   10 ammortamenti e svalutazioni a to d). Totale
Differenza tra valore e costi della produzione (A - B)
C) PROVENTI E ONERI FINANZIARI: 15, 16, 17, 17-bis
D) RETTIFICHE DI VALORE DI ATTIVITA E PASSIVITA FINANZIARIE:
   18 rivalutazioni, 19 svalutazioni (each with d strumenti derivati)
Risultato prima delle imposte (A - B +/- C +/- D)
20 imposte sul reddito dell'esercizio, correnti, differite e anticipate
21 utile (perdite) dell'esercizio
~~~

### Balance Sheet Format (Stato Patrimoniale)

Art.2424 Codice Civile, main headings only. Retain every applicable statutory subheading and maturity split; durable-use classification is distinct from whether a receivable is due within or beyond next year. Prior comparatives are required, with non-comparability adjustments/explanations; do not net unrelated balances (art.2423-ter):

~~~
ATTIVO: A crediti verso soci; B immobilizzazioni (I immateriali,
  II materiali, III finanziarie); C attivo circolante (I rimanenze,
  II crediti, III attivita finanziarie, IV disponibilita liquide);
  D ratei e risconti
PASSIVO: A patrimonio netto (I capitale, II sovrapprezzo, III rivalutazione,
  IV legale, V statutarie, VI altre riserve, VII copertura flussi,
  VIII utili portati a nuovo, IX utile dell'esercizio, X azioni proprie);
  B fondi rischi e oneri; C TFR; D debiti; E ratei e risconti
~~~

### Bank Reconciliation Patterns

#### Italian Bank Statement Formats

**Bank statement formats table** (retained export-discovery prompts; no guarantee that a named bank currently supplies each format)

| Bank | Format | Key Fields |
| --- | --- | --- |
| Intesa Sanpaolo, Banco BPM, BPER Banca | CBI, CSV | Data operazione, Descrizione, Importo |
| UniCredit | CBI, CSV, MT940 | Data contabile, Causale, Dare, Avere |
| Poste Italiane, Revolut, N26 | PDF, CSV | Date, description, amount |

#### Common Italian Transaction Descriptions

**Transaction descriptions table**

Descriptions are evidence-discovery clues, not sufficient posting instructions. Match the actual invoice, contract, repayment schedule and entity before proposing an entry.

| Pattern | Likely Classification |
| --- | --- |
| BONIFICO / BON | Transfer description only; establish whether it is income, expense, financing or another balance-sheet movement |
| ADDEBITO SDD / RID | Direct debit: utility, insurance |
| POS / CARTA | Card: check merchant |
| F24 / DELEGA UNICA | Reconcile each tax/contribution/code component to its actual liability or expense; do not exclude every F24 from P&L or book an already accrued expense twice. |
| INPS / CONTRIBUTI | Identify employer liability/expense versus personal or owner contribution; do not automatically post every INPS payment to payroll5310. |
| CANONE / AFFITTO | Obtain the contract; proposed rent caption5200 only if the underlying transaction supports it |
| RATA MUTUO | Reconcile the actual repayment schedule and fees; proposed principal2100 and interest6200 only for the evidenced components |
| GIROCONTO | Prove both sides are the same entity's own accounts before treating it as an internal transfer with no income/expense. |

#### Fatturazione Elettronica (E-Invoicing)

Who must e-invoice through the SdI, and from when, forfettari included, is in `italy-einvoice`. Match bank lines to the SdI XML invoices.

### Micro-Entity / Small Business Simplifications

#### Codice Civile Size Thresholds (updated by D.Lgs. 125/2024)

Use the current statutory EUR 5.5m/EUR 11m/50 and EUR 220,000/EUR 440,000/5 values for the ordinary 2026 test. Do not run competing old and new 2026 tests merely because of the sustainability timetable in D.Lgs.125/2024 article 17. The precise first-application/comparative reconstruction for a disputed earlier year remains outside this established 2026 answer: Check this point with one of our partner accountants.

**Art. 2435-ter (micro)**

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435ter!vig= |  |
| Total assets | EUR 220,000 | "220.000 euro" | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435ter!vig= |
| Revenue | EUR 440,000 | "440.000 euro" | same |
| Average employees | 5 | "5 unità" | same |

**Art. 2435-bis (abbreviated)**

| What | Value | Note | Source |
| --- | --- | --- |---|
| Source | all figures below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435bis!vig= |  |
| Total assets | EUR 5,500,000 | "5.500.000 euro" | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435bis!vig= |
| Revenue | EUR 11,000,000 | "11.000.000 euro" | same |
| Average employees | 50 | "50 unità" | same |

**Size thresholds table**

| Criterion | Microimpresa | Bilancio abbreviato | Bilancio ordinario |
| --- | --- | --- | --- |
| Total assets | Up to EUR 220,000 | Up to EUR 5,500,000 | Above EUR 5,500,000 |
| Revenue | Up to EUR 440,000 | Up to EUR 11,000,000 | Above EUR 11,000,000 |
| Average employees | Up to 5 | Up to 50 | Above 50 |

- **Two-of-three criteria rule**: in the first year, or subsequently for two consecutive years, do not exceed at least two limits. Equality does not exceed a limit; crossing one criterion alone does not force ordinary accounts. The table's ordinary column is a criterion comparison, not a standalone classification. Abbreviated eligibility requires no securities issued on a regulated market. Exit is after the second consecutive year exceeding two limits. Investment entities and financial holding companies cannot use the micro simplifications and face the specified grouping exceptions.

#### Simplifications by Size

**Simplifications by size table**

| Requirement | Microimpresa | Bilancio abbreviato | Bilancio ordinario |
| --- | --- | --- | --- |
| Stato patrimoniale, conto economico | Abbreviated | Abbreviated | Full |
| Nota integrativa | Exempt only with art.2427(1) points9 and16 information at the foot of the balance sheet | Reduced statutory disclosures, including retained supplementary requirements | Full |
| Relazione sulla gestione | Exempt only with art.2428 points3 and4 information at the foot of the balance sheet | Exempt only if art.2428 points3 and4 are in the nota integrativa | Required |
| Rendiconto finanziario | Exempt | Exempt | Required |

#### Individual Tax Regimes

**Individual tax regimes table**

| Regime topic | What remains to establish before a compliance decision |
| --- | --- |
| Forfettario | Complete entitlement, coefficient-income and income-tax/VAT/non-tax record exemptions and residual duties |
| Semplificato | Complete population/revenue/election conditions and register contents, timing and substitution rules |
| Ordinario | Actual statutory-book population and required books, registers and formalities |
| Professional | The tax-income cash clauses do not establish chronological registers, their contents or asset-entry deadlines |

These are unresolved evidence tasks, not supplied statutory duties or exemptions. Do not certify any regime's bookkeeping compliance from this matrix.

### Interaction with Tax Guides

**Interaction with tax Guides table**

| Tax Guide | How Bookkeeping Connects |
| --- | --- |
| **`it-income-tax`** | Professionals and forfettari |
| **IRES (companies)** | Reconcile the accounting result to the complete tax method. Deduction restrictions and timing differences must be distinguished; they are not all permanent differences. Do not automatically recognise a deferred-tax asset or liability from this table. |
| **`italy-vat-return`** | Reconcile proposed 1420/2220 balances to the actual applicable VAT method; the account labels do not establish liability, deduction or reporting timing |
| **`it-irap`** | Preserve the A-B reconciliation, then apply the actual entity-specific statutory base adjustments; A-B alone is not a universal IRAP computation. |
| **`it-inps-contributions`** | Separate actual employer payroll expense/liability from owner or self-employed payments; do not post the latter automatically to 5310 |

### Books, registers and retention

This section preserves every original compliance topic as an evidence inventory. The legal checklist and deadlines previously stated here are withdrawn. Do not certify compliance, grant or deny a deduction because of a purported register duty, or authorise destruction using this Guide.

- **Ordinary accounts/company books:** obtain the actual entity/population and complete requirements for the journal, inventory, VAT, auxiliary, stock, depreciable-asset and company books. No mandatory list is supplied here.
- **Inventory:** obtain actual opening/year-end preparation, closing-statement and signature conditions. No signature deadline is supplied.
- **Depreciable asset register:** establish required fields, entry date, substitution exceptions and interaction with the actual income regime. No register-based deduction determination is supplied.
- **Simplified accounts:** establish chronological receipts/payments, unpaid-invoice handling, any VAT-register substitution and registration/payment or ordinary-election options. No option term, continuation or startup result is supplied.
- **Professionals:** establish chronological register contents, gross/net/withholding and counterparty information, and asset-entry requirements separately from the quoted tax-income cash rule.
- **Forfettari:** establish actual income-tax, VAT and non-tax record exemptions/residual duties, purchase-invoice/customs numbering and preservation. No blanket “no books” exemption is supplied.
- **IVA registers:** establish invoice ordering, sales/purchase entry periods, deduction interaction and electronic preservation under the actual regime. Invoice issuance, deduction and register deadlines are different questions; none is determined here.
- **Form, entry timing and retention:** establish numbering, chronology, retention start/extension, assessment finality, permitted reproduction and electronic-storage conditions. The old sixty-day, ten-year and return-linked figures are non-usable history in Sources. Preserve evidence pending that determination; no disposal date or safe-compliance result is supplied.

## Worked cases

### Case 1 (decision): simplified or ordinary accounts for 2026?

Facts. Two clients start 2026. Bianchi, a sole trader running an IT services business, received EUR 480,000 of revenue in 2025. Rossi & C. s.n.c., a partnership selling furniture, received EUR 820,000 in 2025. Neither has opted for ordinary accounts.

Non-usable original comparison worksheet. The 500000 services / 800000 other and 85000 figures are retained as original numerical premises, not a complete regime entitlement or books obligation. The worksheet gives 20000 headroom for Bianchi, minus 20000 for Rossi and 395000 above the retained 85000 comparison for services. Zero headroom is numerically within an assumed limit. It does not decide simplified versus ordinary accounts, a 1 January 2026 change, receipts/payments registers, journal/inventory duties, or a full forfettario result. Those original legal conclusions are withdrawn until the complete population, revenue, activity and election conditions are established.

```oa-check
name: Italy 2026, simplified accounts test for a services and a trading business
inputs:
  revenue_services: 480000
  revenue_trading: 820000
  limit_services: 500000
  limit_other: 800000
  limit_forfettario: 85000
steps:
  - headroom_services: limit_services - revenue_services
  - headroom_trading: limit_other - revenue_trading
  - forfettario_gap_services: revenue_services - limit_forfettario
expected:
  headroom_services: 20000.00
  headroom_trading: -20000.00
  forfettario_gap_services: 395000.00
```

### Case 2: year-end tax adjustments from the books

Facts. Alfa S.r.l. has 2026 revenue of EUR 2,000,000. Its books show entertainment EUR 40,000 (paid by bank transfer), fuel and running costs for a car not used only for the business EUR 10,000, hotels and meals EUR 4,000 and telephone EUR 1,500.

Non-usable original arithmetic worksheet. The original revenue, expenditure, payment fact, year and all numerical premises below remain unchanged. The retained 1.5% / 20% / 75% / 80% and 10 million premises are not established company deduction rules here. They produce an assumed 30000 entertainment cap, 10000 entertainment add-back, 8000 car add-back, 1000 hotel/meal add-back and 300 telephone add-back: 19300 in total and 4632 when multiplied by the supported nominal 24% IRES figure. None is supplied as Alfa's deductible amount, actual adjustment, extra liability or journal entry. No fuel-card, hotel-location/payment, business-purpose, vehicle population or other missing client fact is invented. The company eligibility, exception, cap and timing conditions must be established before any tax use.

```oa-check
name: Italy 2026, year-end add-backs for entertainment, car, hotels and phone
inputs:
  revenue: 2000000
  entertainment: 40000
  car_costs: 10000
  hotels_meals: 4000
  phone: 1500
  ires_rate: 0.24
steps:
  - ent_cap: min(revenue, 10000000) * 0.015
  - ent_addback: max(entertainment - ent_cap, 0)
  - car_addback: car_costs - car_costs * 0.20
  - hotel_addback: hotels_meals - hotels_meals * 0.75
  - phone_addback: phone - phone * 0.80
  - total_addback: ent_addback + car_addback + hotel_addback + phone_addback
  - extra_ires: total_addback * ires_rate
expected:
  ent_cap: 30000.00
  ent_addback: 10000.00
  car_addback: 8000.00
  total_addback: 19300.00
  extra_ires: 4632.00
```

## When to refuse or refer

Listed/regulated companies, consolidated/IFRS reporting, agriculture, non-profit bodies and special IVA schemes need their own applicable method. Actual tax-audit/dispute execution, disputed pre-2026 transition reconstruction and specialist accounting transactions: Check this point with one of our partner accountants. No alternative result is supplied here.

Ordinary missing/destroyed books, sector coefficients, company deductions and routine specialised-measurement quote gaps are not treated as rare referrals. Preserve the existing evidence and identify the missing operative conditions; no compliance, replacement-books, deduction or measurement result is supplied. Audit appointment/approval questions route to `italy-financial-statements` within its actual proved scope.

## Sources

Only the completed quoted scope below is relied on. Actual tax-source reads are27November2026; Civil/framework/rate reads are1December2026. This3Decemberrevision made no source request. The old 14 November index and fragments do not establish a current complete article.

| Source and relied scope | URL | Read on |
| --- | --- | --- |
| Civil Code2423/2423-bis/2423-ter: presentation, principles, comparatives | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2423!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2423bis!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2423ter!vig= | 2026-12-01 |
| Civil Code2424/2425: full layouts underlying suggested captions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2424!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2425!vig= | 2026-12-01 |
| Civil Code2424-bis/2426: durable use, cost and finite-life depreciation; no missing OIC measurement method inferred | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2424bis!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2426!vig= | 2026-12-01 |
| Civil Code2435-bis/ter: ordinary2026size tests and conditional simplifications | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435bis!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2435ter!vig= | 2026-12-01 |
| D.Lgs38/2005articles2,2-bis,3,4,9-bis: actual framework population/options and OIC role | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-02-28;38~art2!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-02-28;38~art2bis!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-02-28;38~art3!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-02-28;38~art4!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-02-28;38~art9bis!vig= | 2026-12-01 |
| D.Lgs125/2024art16: replaced size limits;139/2015art12:2016commencement | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2024-09-06;125~art16!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2015-08-18;139~art12!vig= | 2026-12-01 |
| L190/2014art1 selected forfettario conditions/rates/exits; L207/2024art1 temporary2026employment threshold | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190~art1!vig=2026-11-27 and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig=2026-11-27 | 2026-11-27 |
| TUIR54/54-ter: professional cash/withholding-year bridge, exclusions and deduction restriction | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art54!vig=2026-11-27 and https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art54ter!vig=2026-11-27 | 2026-11-27 |
| TUIR54-quinquies: qualifying professional asset/communications conditions, not company deductions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art54quinquies!vig=2026-11-27 | 2026-11-27 |
| TUIR77: ordinary basic IRES rate, not actual tax liability/deferred tax | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art77!vig= | 2026-12-01 |

Not yet confirmed, and not usable: full company-period and statutory-books rules; simplified-regime population/revenue/election/timing; forfettario coefficient-income and record exemption/residual duties; sales-VAT posting/registration; company expense, interest and depreciation deductions; specialised recognition/measurement; and retention, reproduction, assessment-finality and electronic-storage conditions. No compliance determination, final tax adjustment, tax journal or record-destruction date is supplied for these withdrawn outcomes. Frozen units and original URLs remain privately recorded; none is followed through another route.

Original numerical premises preserved only as non-usable history:500000/800000simplified comparisons; company low-cost516.46; company telephone80%; hotels/meals75%; entertainment1.5%/0.6%/0.4%across10million/50million slices; vehicle20%/80%/70%; net-interest30%ROL; company first-year half-coefficient; and register/signature/retention figures three months, three years, fifteenth day, sixty days and ten years. These are not supplied operative rules. The two complete original executable blocks below their case facts remain arithmetic-only. No unavailable sector coefficient, future replacement law or absence of a legally mandated account chart is inferred. The chart is an OA working suggestion only.

## Disclaimer

This Guide and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this Guide. All outputs must be reviewed and signed off by a qualified professional (such as a commercialista or revisore legale) before filing or acting upon.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `italy-bookkeeping` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/italy-bookkeeping. If neither is available, confirm every figure against the official source pages cited above before relying on it.
