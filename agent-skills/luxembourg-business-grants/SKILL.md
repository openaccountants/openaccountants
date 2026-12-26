---
name: luxembourg-business-grants
description: "Government support for small businesses in Luxembourg in 2026 and how a grant is treated for tax. Covers the start-up aid for first-time founders (aide à la primo-création, EUR 2,000 a month for six months), SME investment aid, aid for outside advice and national fairs, the de minimis aids for equipment (investissements divers), SME Packages, Fit 4 programmes and Fit 4 Start, training co-financing, apprenticeship aid, State loans (SNCI) and guarantees, the rule that the application comes before the first order, de minimis ceilings, repayment, and the effect of a grant on depreciation, the investment tax credit and VAT. Trigger on: Luxembourg grant, subsidy, aide à l'investissement, régime PME, aides de minimis, subvention en capital, SME Packages, Fit 4, cofinancement formation, Beihilfe, Investitionsbeihilfe, Erstgründung, KMU. Out of scope: computing income tax (luxembourg-income-tax), company tax (lu-corporate-tax), VAT returns (luxembourg-vat-return), payroll (luxembourg-payroll), "
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/luxembourg-business-grants"
  jurisdiction: "LU"
  tax_year: "2026"
  last_updated: "2026-12-11"
---

# Luxembourg business grants and their tax treatment (2026) v0.3

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

**Quick reference.** Tax year 2026. Currency: euro. Establish the chosen scheme first: the 2018 SME aid law requires a business permit and normally a written application before the defined start of works, with the replacement-aid exception below. Other programmes have their own population and procedures. The SME aid law was amended with effect from 15 September 2026; its figures below follow that version. The cited 2025 tax forms illustrate grant reductions to specified bases, not a complete income-recognition rule or a verified 2026 form map. An aid is granted by a ministerial decision within the yearly budget; meeting the conditions is not a right to payment.

**Required inputs.** The six facts under "Ask the client first". Without the application date, the order date and the size of the business, do not give an amount.

## Who this applies to

A business established in Luxembourg that holds a business permit under the law of 2 September 2011 and plans to start up, buy equipment, take outside advice, train staff or borrow. The general SME aid regime is the amended law of 9 August 2018 ([consolidated text from 15 September 2026](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html), art. 1). The minister in charge of SMEs grants the aid; in practice the Ministry of the Economy, Direction générale Aides d'État et financement aux entreprises. The law is written for micro, small and medium enterprises; a large enterprise can only get the advice aid of art. 5 (inside a project run under a Luxinnovation specification), the natural-disaster aid of art. 9 and the de minimis aids of art. 10(2)(a), (b), (c), (d) and (f) (art. 1(4)).

**Size classes** (law of 9 August 2018, art. 2, points 17 to 19; the business is counted together with linked and partner businesses as one "single economic entity"):

| Class | Staff | Annual turnover or balance sheet total |
|---|---|---|
| Micro | fewer than 10 | not above EUR 2 million |
| Small | fewer than 50 | not above EUR 10 million |
| Medium | fewer than 250 | turnover not above EUR 50 million, or balance sheet not above EUR 43 million |

**Who is out** (annex to the law of 9 August 2018, in force from 15 September 2026):

| Excluded from every aid in that law | Excluded, except for the new-technology aid of art. 10(2)(d) |
|---|---|
| Shopping centres; cable distributors; solariums; film production; show organisers; shops selling mainly tobacco or e-cigarettes; fuel retailers; property developers, building managers, estate agents; buildings that can serve as housing; and point 9, quoted here in French because its reading is not settled: "les professions libérales, hormis les architectes et les ingénieurs, les entreprises comptables, les experts comptables et de conseil, et les fiduciaires" | Transport auxiliaries; training centres; wellness centres; security firms; taxi and chauffeur-driven car hire firms |

A third list in the annex (paragraph 3) shuts out liberal professions, businesses whose activity runs under a State concession, and crèches from every aid except the natural-disaster aid of art. 9, and from that one unless accredited by their supervising ministry. Art. 10(2) applies the annex to the de minimis aids of letters (a) to (f); it does not name letter (g), the State business performance programmes. The law does not cover aid in fisheries and aquaculture or primary agricultural production (art. 3(2)(a) and (b)).

Also out: a business in difficulty (more than half of subscribed capital lost, insolvency proceedings, or unrepaid rescue aid; the lost-capital test does not apply to an SME less than three years old), with exceptions for natural-disaster aid, aid for young enterprises and the State business performance programmes; an employer convicted at least twice in four years for undeclared work or for employing people without residence rights, for three years from the judgment ([Guichet.lu, general conditions](https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/conditions-generales.html); law of 9 August 2018, art. 18(5)).

The **start-up aid** has its own, narrower rules: micro-enterprises newly created in the craft and commerce sectors only, with its own exclusion list ([law of 5 July 2023](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html), art. 1 and annex). A liberal profession is not in those two sectors.

This skill owns eligibility, amounts, timing and the tax effect of a grant. [luxembourg-income-tax](luxembourg-income-tax.md) owns the sole trader's profit and depreciation computation, [lu-corporate-tax](lu-corporate-tax.md) the company's tax, [luxembourg-vat-return](luxembourg-vat-return.md) VAT, [luxembourg-payroll](luxembourg-payroll.md) and [luxembourg-social-contributions](luxembourg-social-contributions.md) the cost of staff.

## Rates, bands and thresholds

Each row is a ceiling ("the aid intensity does not exceed"), not a promise. "Before start" means the application is filed before the start of works as defined under "Deadlines and filing".

### Start-up aid for first-time founders (aide à la primo-création d'entreprise)

| Item | 2026 figure and conditions | Source |
|---|---|---|
| Amount | EUR 2,000 a month for at most six months; at most EUR 12,000 per single undertaking. One flat capital grant per single undertaking. | Law of 5 July 2023, art. 5: https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html |
| Who | A micro-enterprise in craft or commerce that has held its business permit for six months at most. If it is linked to other businesses as a single undertaking, each of them must be newly created too. A business with both an excluded and an eligible activity can get the aid for the eligible one only if the activities or their costs are kept apart (art. 2). | Law of 5 July 2023, arts. 1, 2 and 3(4): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html |
| Each founder (the sole trader, or every partner) | Has not held a business permit, in own name or as partner, in the last ten years, and has not run a business abroad in that time; holds no more than 25% of another company; receives no old-age or invalidity pension, salary or other professional income, unemployment benefit, social inclusion income or other replacement income, in Luxembourg or abroad. | Law of 5 July 2023, art. 3(4)(a) to (c): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html |
| Two further conditions | The manager has followed a business management course run or recognised by the professional chamber (a university degree in business management or a master craftsman's certificate replaces it); the business has its own premises that are not used as housing. | Law of 5 July 2023, art. 4: https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html |
| Decision | Within one month of a complete application; no decision in that time counts as acceptance. | Law of 5 July 2023, art. 7: https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html |
| Observed 2026 scheme context | The original 4 December read found the application service online and the 2026 amendment referring to the 2023 law. This is dated evidence, not proof that a particular application is accepted, paid or within its time limit today. | https://guichet.public.lu/fr/entreprises/financement-aides/primo-creation-entreprise/aide-primo-creation-entreprise.html |

### General SME aids (law of 9 August 2018, as amended from 15 September 2026)

| Aid | Ceiling and conditions | Source |
|---|---|---|
| Investment aid (art. 4) | 20% of eligible costs for micro and small enterprises, 10% for medium. For setting up an establishment, extending one, diversifying into new products, or a fundamental change of the production process, or buying the assets of an establishment that has closed or would have closed. Replacement investment is not eligible here. For an accommodation establishment, the estimated wage cost over two years of jobs created by the project also counts, if the jobs are created within three years of completion, are a net increase and are kept at least three years (art. 4(2)(b)). Before start. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Aid for advisory services (art. 5) | 50% of the cost of outside advisers for micro, small and medium enterprises. One-off projects only: not a continuous or periodic activity, and not ordinary running costs such as tax, financial or legal advice or advertising. Training costs are not eligible. Before start. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| National fairs (art. 6) | 50% of the cost of renting, setting up and running a stand, for micro, small and medium enterprises. Before start. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Minimum aid (art. 1(3)) | No aid below EUR 1,000 gross for a micro or small enterprise, or below EUR 5,000 for a medium or large one. The State business performance programmes are exempt from this floor. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| What counts as equipment (art. 2, points 1 and 2) | Machines and equipment for business use only, worth EUR 750 or more per item, not for rental. Vehicles and rolling-stock accessories, skips, containers and bimodal equipment are out. Intangible assets: business use only, EUR 750 or more per item. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Form (art. 11) | Capital grant, recoverable advance, guarantee or interest subsidy; a loan is also possible for arts. 4, 5, 6 and 10(2)(a). | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |

The same law also has aid for the cooperation costs of European territorial cooperation projects (art. 7), aid for young enterprises (art. 8) and aid to repair damage from natural disasters (art. 9). They are not covered in this skill.

### De minimis aids for miscellaneous investments (law of 9 August 2018, art. 10)

These are granted under EU Regulation 2023/2831 and count towards the de minimis ceiling.

| Category (art. 10(2)) | Micro and small | Medium | Large | Conditions | Source |
|---|---|---|---|---|---|
| (a) Modernising tangible assets | 20% | 10% | 10% | Before start. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| (b) Replacing tangible assets | 20% | 10% | 10% | The one aid that may be asked for after the purchase: at most two applications per calendar year per business, each for an investment of at most EUR 100,000, filed at the latest one year after the expense was paid. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| (c) Food hygiene assets; (d) assets for adopting new technology that improves processes, products, services or customer relations | 30% | 20% | 20% | Before start. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| (e) First investment of a newly created business, as defined in the law of 5 July 2023 | 30% | none | none | Before start. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| (f) Tangible assets that improve environmental and climate impact | 50% | 40% | 30% | Investment above EUR 25,000; aid at most EUR 50,000 per project; certified by an approved independent expert; no fossil-fuel assets, photovoltaic installations or charging points. Before start. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| (g) State business performance programmes | 70% | 70% | none | Project between EUR 3,000 and EUR 25,000 excluding VAT. One application per programme in three calendar years; two for a programme with an environmental impact or one that puts a digital tool in place. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |

### SME Packages and Fit 4

| Scheme | Amount and conditions | Source |
|---|---|---|
| SME Packages: Digital, AI, Cybersecurity, Service, Sustainability | Grant of 70% of eligible costs for a project between EUR 3,000 and EUR 25,000 excluding VAT. For an SME with a business permit from the Ministry of the Economy and its registered office in Luxembourg. A pre-analysis is compulsory: House of Entrepreneurship (Chamber of Commerce), eHandwierk (Chambre des Métiers) for craft businesses, House of Sustainability for the Sustainability package, Luxembourg House of Cybersecurity for the Cybersecurity package. The business picks its own provider. The grant is paid after the package is in place and the provider's final invoice is paid. Pages last changed 11 March 2025; the same range and rate are in art. 10(2)(g) and 10(3)(e) of the law from 15 September 2026. | https://guichet.public.lu/fr/entreprises/financement-aides/regime-sme-packages/soutien-pme/sme-packages-digital.html |
| Fit 4 AI, Cybersecurity, Digital, Performance (diagnosis by a consultant) | Capital grant of at most 70% of the consultant's fee for a small enterprise, 60% medium, 50% large. | https://guichet.public.lu/fr/entreprises/financement-aides/regime-fit-4/fit-4-programmes.html |
| Fit 4 Sustainability | At most 80% small, 70% medium, 60% large. | https://guichet.public.lu/fr/entreprises/financement-aides/regime-fit-4/fit-4-programmes.html |
| Fit 4, all programmes | Aid per project above EUR 1,000 and at most EUR 100,000. Business permit in force, registered office in Luxembourg, an economic activity as main activity. The consultant must be on the Luxinnovation list for that programme. Only the consultant's fee counts; travel and side costs do not. The application goes in through Luxinnovation before any binding commitment: the quote must not be signed first. Decision within two months of a complete file; mission done within six months. De minimis aid (legal basis: Regulation 2023/2831 and the law of 20 December 2019). Carrying out the recommendations is not covered. Page last changed 12 October 2026. | https://guichet.public.lu/fr/entreprises/financement-aides/regime-fit-4/fit-4-programmes.html |
| Fit 4 Start (accelerator for digital, health and space technology start-ups) | Grant of up to EUR 150,000 without equity, in three parts: EUR 50,000, EUR 80,000, EUR 20,000, each with conditions. Selection by call and jury; a company, if already formed, is at most five years old at the opening of the call and is a small enterprise; team of at least two. Page last changed 15 January 2026. | https://guichet.public.lu/fr/entreprises/financement-aides/regime-fit-4/fit-4-start.html |

### Training and apprenticeship

| Scheme | Amount and conditions | Source |
|---|---|---|
| Co-financing of in-company training | For a private-sector business legally established in Luxembourg and mainly active there. 15%, taxable, of the yearly amount invested in training employees who are affiliated to Luxembourg social security and hold an employment contract. 35% for the salary cost of participants who, at the start of the plan, have no recognised diploma and under ten years' service, or are over 45. The investment counted is capped at 20% of payroll for 1 to 9 employees, 3% for 10 to 249, 2% above 249, with the headcount taken at 31 December of the year before. EUR 500 towards the cost of preparing the file. Training that the law makes compulsory for a regulated profession is not eligible. Consultant fees are not eligible. Granted by the Ministry of Education; the file goes to INFPC, whose own page, updated 30 October 2026, gives the same rates, caps and deadline. | https://guichet.public.lu/fr/entreprises/financement-aides/aides-emploi-recrutement-formation/formation-professionnelle-continue/fpc-entreprise.html and https://www.lifelong-learning.lu/entreprises/aides-formation-entreprise/cofinancement-de-la-formation/fr |
| Apprenticeship promotion aid | 27% of the gross apprenticeship allowance paid to an apprentice on a DAP, TRF or DT track, 40% for a CCP apprentice, plus refund of the employer's social charges on the allowance. The business must be authorised to train apprentices. Paid by the Employment Fund; request through ADEM. Guichet page last changed 1 February 2022; its deadline example covers the 2025/2026 apprenticeship year. | https://guichet.public.lu/fr/entreprises/financement-aides/aides-emploi-recrutement-formation/formation-professionnelle-continue/aides-primes-promotion-apprentissage.html |

### De minimis ceilings

| Rule | Figure | Source |
|---|---|---|
| EU ceiling | EUR 300,000 of de minimis aid per single undertaking, per Member State, over three years, counted on a rolling basis. Applies until 31 December 2030. This is the ceiling the SME aid law sets for the art. 10 aids (art. 17(4)), and the one Guichet.lu states for them (page of 15 September 2026). | Regulation (EU) 2023/2831, art. 3(2), recital 11 (rolling basis) and art. 8: https://publications.europa.eu/resource/cellar/75417f3b-9aec-11ee-b164-01aa75ed71a1.0010.03/DOC_1 |
| Luxembourg de minimis law of 2019, retained text | The cited text gives EUR 200,000 per single undertaking over three fiscal years (EUR 100,000 for road freight for hire), and the 2023 start-up law refers to it. Its interaction with the EU rolling three-year regime above is not settled here. Do not select a ceiling or issue an actual headroom/cumulation clearance by choosing the lower number alone. | Law of 20 December 2019, art. 3(1); law of 5 July 2023, art. 8: https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/12/20/a877/jo/fr/html/eli-etat-leg-loi-2019-12-20-a877-jo-fr-html.html |
| Single undertaking | Businesses linked by a majority of voting rights, the right to appoint most of the board, a dominant influence by contract or articles, or control by shareholder agreement count as one. | Law of 20 December 2019, art. 2(2): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/12/20/a877/jo/fr/html/eli-etat-leg-loi-2019-12-20-a877-jo-fr-html.html |
| Declaration | Every de minimis application carries a sworn statement of other de minimis aid received. | Law of 9 August 2018, art. 15(3)(n): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |

### State loans and guarantees

| Body | What the official page says today | Source |
|---|---|---|
| SNCI (Société Nationale de Crédit et d'Investissement) | Public development bank set up by the law of 2 August 1977. Four credit programmes: proStart (new business), proDevelop (modernisation or expansion), proInnovate, proTransfer (takeover). For a business with a business permit or another legal authorisation. It never finances 100% of a project and co-finances with commercial banks; loans run 5 to 15 years at fixed rates, with no file fees or commissions; about 95% of loans are applied for through an approved commercial bank. No amounts or rates are given here: see "Not yet confirmed". | https://www.snci.lu/comment-soumettre-votre-demande/ |
| Mutualité des P.M.E. | Cooperative that stands surety for investment loans and issues guarantees for SMEs. Guichet page last changed 30 March 2026. | https://guichet.public.lu/fr/entreprises/organismes/organismes_entreprises/mutualite-pme.html |

## The base

**Aid base.** The percentage applies to eligible costs only. Aid intensity is "the gross amount of the aid expressed as a percentage of eligible costs, before tax or other charges" (law of 9 August 2018, art. 2, point 14). For the investment aid the assets must be used only in the aided establishment, be depreciable, be bought at market terms from an unrelated third party and stay in the business's balance sheet for at least three years (art. 4(4)). SME Packages amounts are stated excluding VAT.

**Cumulation.** Aid on different identifiable costs can be added. Aid on the same costs can be added only up to the highest intensity or amount that applies. The art. 10 de minimis aids can be added to other de minimis aid, even past an intensity, as long as everything is de minimis and stays under the EU ceiling (law of 9 August 2018, art. 17).

**Income tax: a grant for an asset.** The grant comes off the cost. On form 113 (depreciable assets, annex to the income tax return) column 6 is the price without VAT, column 7 "Subventions reçues", and column 8, the value to depreciate, is column 6 minus column 7 ([ACD form 113, 2025 edition](https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/113fd-2025.pdf)). This supports the stated depreciation-base reduction in that form. It does not by itself establish whether, when or how the grant is separately recognised as income, deferred or taxed. Establish the applicable asset, tax-cost and recognition rules before a real tax computation; unresolved recognition blocks the final result.

**Investment tax credit (LIR art. 152bis).** The base of the credit is reduced in the same way: "Le prix d'acquisition, le prix de revient et les dépenses d'exploitation sont réduits à due concurrence des subventions éventuellement accordées" ([ACD form 800, 2025 edition](https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/800f-25-100.pdf), notes 1 and 3). This skill gives only the effect of a grant on the base. Neither [lu-corporate-tax](lu-corporate-tax.md) nor [luxembourg-income-tax](luxembourg-income-tax.md) computes the credit today, so take its rates and conditions from form 800 and LIR art. 152bis, or refer.

**Buildings outside a business.** For a building that is not part of business net assets (a let building), a subsidy granted for buying it reduces its acquisition price, the base for depreciation ([Circulaire L.I.R. n° 106/2 of 30 May 2022](https://impotsdirects.public.lu/dam-assets/fr/legislation/legi22/lir-106-2-du-3052022.pdf)).

**Income tax: a grant not tied to an asset.** The training co-financing is described by the State as taxable ("15 % imposables"). For the start-up aid, SME Packages, Fit 4 and the advice aid, no ACD text was found that says in which year the grant is income. Do not state a rule; see "Not yet confirmed".

**VAT.** The taxable amount of a supply includes public subsidies only when they are "directement liées à la livraison de biens ou à la prestation de services et allouées à titre de rémunération complémentaire" ([VAT law, coordinated text at 1 January 2026](https://pfi.public.lu/dam-assets/pdf/legislation/tva/loi/loi-tva-2026-01-01.pdf), art. 29(d)). The aids in this skill are paid to the business towards its own costs. Whether a given grant is linked to the price of a supply the business makes is a question of fact; if the client's grant is paid per unit sold or per service delivered, refer it. Input VAT on the aided purchase follows the normal rules in [luxembourg-vat-return](luxembourg-vat-return.md).

## Deadlines and filing

1. **Check the chosen regime, permit and size class.** The 2018 SME and 2023 start-up routes require their stated permit; do not extend that requirement to every training, loan or other programme. Count the relevant linked businesses and establish the legal size classification.
2. **File before the start of works.** An aid has an incentive effect only if a written application was filed before the start of works (law of 9 August 2018, art. 15(3)). "Start of works" is the start of construction, or "le premier engagement juridiquement contraignant de commande d'équipement ou tout autre engagement rendant l'investissement irréversible", whichever comes first. Buying land and preparatory work such as permits and feasibility studies do not count (art. 2, point 7). Test the actual legal commitment: a quote, order or deposit triggers this test only where it is the first legally binding equipment order or another commitment making the investment irreversible; do not decide from the document or payment label alone. The one exception is the replacement aid of art. 10(2)(b).
3. **Where.** General SME aids and the start-up aid: online assistant on MyGuichet.lu, professional space, with a LuxTrust product or an electronic identity card. Fit 4: through Luxinnovation, with a mandate. SME Packages: after the compulsory pre-analysis. Training co-financing: on paper by registered post to INFPC, with an Excel copy on CD or USB key.
4. **Minimum file information, not an exhaustive substitute for art. 15(3).** Supply ALL applicable statutory information: business name and description; the current dated organisation chart signed by the legal representatives, showing structure, size and ownership up to beneficial owners; closed accounts for the applicant's last two financial years and, where applicable, the single economic entity's; bank details; project description and start/end dates; operating arrangements and economic potential; location; total and eligible costs; operating benefits and costs where applicable; a financing plan with the necessary own funds; aid form and required public financing amount; pertinent project qualities, specific features and incentive-effect material; and the applicable sworn de minimis statement. Article 15(4), under penalty of inadmissibility, requires proof of bank acceptance of the loan for the named arts. 4, 5, 6, 8 and 10(2)(a), including eligible costs, financing plan, amount, interest rate, term and gross grant equivalent. The paragraph does not state a loan-form-only qualification: do not narrow it to applications choosing loan-form aid. If the proposed file has no bank loan, its admissibility under a legally established alternative remains unproved here; do not promise acceptance. https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html The business lets the minister check with the ACD, the AED and the CCSS that taxes and contributions are paid, or attaches their certificates (art. 15(5)). A request for more information must be answered within three months, which can be extended by three months on a reasoned request, or the application is declared inadmissible (art. 15(6)).
5. **Decision.** Receipt acknowledged within 15 days. Reasoned decision within three months of the complete file, which can be extended by three months; no decision in time counts as tacit approval (art. 16bis). An aid above EUR 100,000 needs the opinion of an advisory commission first (art. 16). Unpaid tax or social debts can make the minister hold the aid until they are paid or a payment plan is accepted (art. 16(4)).
6. **Payment.** The grant is paid after the investment or expense is complete; part payments are possible (art. 12). The payment claim goes through MyGuichet.lu within 12 months of the project end date set in the decision, or the right lapses; one extension of at most 12 months on a reasoned written request made before the time runs out (art. 14).

| Other dates | Rule | Source |
|---|---|---|
| Start-up aid | The statutory newly-created-business definition says the permit has been held for six months at most. The exact application-versus-decision date test remains unresolved here: do not infer timely eligibility solely from the current permit age. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html |
| Replacement aid, art. 10(2)(b) | At the latest one year after the expense was paid. | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Training co-financing | The plan covers the calendar year. The file must reach INFPC within five months of the year end, 31 May at the latest. No extension. | https://guichet.public.lu/fr/entreprises/financement-aides/aides-emploi-recrutement-formation/formation-professionnelle-continue/fpc-entreprise.html |
| Apprenticeship aid | Before 1 July of the year after the end of the apprenticeship year (September to August). | https://guichet.public.lu/fr/entreprises/financement-aides/aides-emploi-recrutement-formation/formation-professionnelle-continue/aides-primes-promotion-apprentissage.html |

## Penalties and interest

| Event | Consequence | Source |
|---|---|---|
| Selling the aided movable asset within five years of the grant, or before the end of its normal depreciation period; not using it, or no longer using it, as agreed | Full or partial repayment. Not lost if the minister approved the change beforehand and it results from force majeure or circumstances outside the business's control. | Law of 9 August 2018, art. 18(1) and (2): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Aided building | The same, within 30 years of the grant. | Law of 9 August 2018, art. 18(1): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Decision based on inaccurate or incomplete information, or commitments not kept | The aid is lost. | Law of 9 August 2018, art. 18(6): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Repayment | The aid paid plus legal interest, within three months of the ministerial decision unless it sets another time. | Law of 9 August 2018, art. 18(4): https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Stopping the business voluntarily within five years of the decision | Tell the ministers at once; they may ask for full or partial repayment. | Law of 9 August 2018, art. 19: https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html |
| Knowingly inaccurate or incomplete information | Penalties of article 496 of the Criminal Code: Guichet.lu gives imprisonment of four months to five years and a fine of EUR 251 to EUR 30,000. | Law of 9 August 2018, art. 20: https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/conditions-generales.html |
| Start-up aid | Repay with legal interest within three months if a condition turns out not to be met, or if the sole trader's business is transferred, or more than 50% of the company's shares are sold, within one year of the decision. | Law of 5 July 2023, art. 10: https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html |
| Other de minimis aid under the 2019 law (Fit 4) | Repay if the project is dropped, or sold or no longer used as agreed within three years of full payment of the grant. | Law of 20 December 2019, art. 9: https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/12/20/a877/jo/fr/html/eli-etat-leg-loi-2019-12-20-a877-jo-fr-html.html |
| Training co-financing | Exclusion for up to ten years and repayment for inaccurate or incomplete information or repeated use of the same vouchers. | https://guichet.public.lu/fr/entreprises/financement-aides/aides-emploi-recrutement-formation/formation-professionnelle-continue/fpc-entreprise.html |

The aid-repayment provisions do not themselves establish the resulting tax-year, income reversal or asset-base adjustment. Do not automatically increase cost or reverse tax on repayment; hold the affected tax computation and check this point with one of our partner accountants.

## Cross-border points

- **Where the business is.** The SME aid law covers businesses regularly established in Luxembourg that invest on Luxembourg territory (law of 9 August 2018, arts. 1(1) and 3(1)). SME Packages and Fit 4 ask for the registered office in Luxembourg.
- **Foreign groups.** Size and the de minimis ceiling are tested on the whole single economic entity, including foreign parents and sister companies. The EU ceiling is per Member State.
- **Founders with a past abroad.** For the start-up aid, a business run abroad in the last ten years, more than 25% of a foreign company, or a foreign salary, pension or benefit rules the founder out. The file needs a criminal record extract from each State of residence in the last ten years and an income certificate from the country of the last income (law of 5 July 2023, art. 6).
- **Exports.** Aid for activities linked to exporting to other countries (aid tied to the quantities exported, or paying for a distribution network or other running costs of exporting), and aid tied to using national rather than imported products, is excluded (law of 9 August 2018, art. 3(2)(d) and (e); [Guichet.lu, general conditions](https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/conditions-generales.html)).
- **Cross-border workers in training.** The co-financing counts only employees affiliated to Luxembourg social security.

## Two worked examples that recompute

These are stipulated comparisons, not grant decisions: assume the relevant eligible-cost/rate facts for the arithmetic. In particular, the lower-ceiling calculation in Example 1 is not an actual de minimis clearance while the governing ceiling and cumulation regime remain unresolved; the 2025 Form 113 reference does not validate any 2026 box. No filing, timely application, approval or payment is established by either example.

### Example 1: first-time founder, start-up aid and a first investment

A baker opens her first business as a sole trader in rented premises. She has held her permit for two months, has no other income and has done the chamber's management course. She plans to buy an oven for EUR 15,000 excluding VAT and has not ordered it yet.

Start-up aid: EUR 2,000 × 6 = EUR 12,000, the cap. First investment of a newly created business, art. 10(2)(e): 30% × 15,000 = EUR 4,500, above the EUR 1,000 floor, if she applies before ordering. Both are de minimis: total EUR 16,500, which leaves EUR 183,500 under the lower of the two ceilings, the EUR 200,000 of the Luxembourg law. For tax, the oven goes on form 113 at 15,000 − 4,500 = EUR 10,500. The year in which the EUR 12,000 is income is not confirmed; flag it.

```oa-check
name: Start-up aid plus first investment of a newly created micro-enterprise
inputs:
  monthly_aid: 2000
  months: 6
  startup_cap: 12000
  oven_cost: 15000
  first_investment_rate: 0.30
  lu_de_minimis_ceiling: 200000
steps:
  startup_aid: min(monthly_aid * months, startup_cap)
  investment_aid: oven_cost * first_investment_rate
  de_minimis_total: startup_aid + investment_aid
  ceiling_left: lu_de_minimis_ceiling - de_minimis_total
  depreciation_base: oven_cost - investment_aid
expected:
  startup_aid: 12000
  investment_aid: 4500
  de_minimis_total: 16500
  ceiling_left: 183500
  depreciation_base: 10500
```

### Example 2 (decision): apply before ordering, or claim afterwards

**Assumptions for this illustration:** no construction or other start of works occurred before the events described. An order in either route is the first legally binding equipment order within art. 2, point 7, not a non-binding enquiry or a payment label alone. These are stipulated case facts, not a finding about any real application.

A small carpentry company wants a EUR 20,000 computer-controlled cutting machine that replaces an old saw and brings a new technology into its process.

Route A, apply first under art. 10(2)(d), new technology: 30% × 20,000 = EUR 6,000. It must file before any order.

Route B, it has already ordered. The new-technology aid is gone. Only the replacement aid of art. 10(2)(b) is left, and only because the machine replaces an asset: 20% × 20,000 = EUR 4,000, within one year of paying, and it uses one of the two applications allowed that calendar year.

On the stipulated eligible-cost comparison, Route A has EUR 2,000 more aid; commercial costs of delay have not been estimated. The edge: the same company replaces a EUR 4,000 sander afterwards. 20% × 4,000 = EUR 800, below the EUR 1,000 floor, so no aid at all.

```oa-check
name: New-technology aid before ordering versus replacement aid afterwards, small enterprise
inputs:
  machine_cost: 20000
  new_technology_rate: 0.30
  replacement_rate: 0.20
  sander_cost: 4000
  minimum_aid: 1000
steps:
  route_a_aid: machine_cost * new_technology_rate
  route_b_aid: machine_cost * replacement_rate
  cost_of_ordering_first: route_a_aid - route_b_aid
  sander_aid_computed: sander_cost * replacement_rate
  sander_shortfall_to_minimum: minimum_aid - sander_aid_computed
expected:
  route_a_aid: 6000
  route_b_aid: 4000
  cost_of_ordering_first: 2000
  sander_aid_computed: 800
  sander_shortfall_to_minimum: 200
```

## Ask the client first

1. **Permit and activity.** Is there a business permit, since when, and for which activity: commerce, craft, or a liberal profession? Is the activity on an exclusion list?
2. **Timing.** Has anything been signed, ordered or paid for the project? On what date? When was, or will, the application be filed, and was it before or after 15 September 2026?
3. **Size and links.** Staff, turnover, balance sheet total, and every linked or partner business, in Luxembourg and abroad.
4. **The project.** New establishment, extension, replacement, new technology, advice, a fair, training, a diagnosis by a consultant? Cost excluding VAT, per item.
5. **Other aid.** Every de minimis aid received in the last three years and any other State aid on the same costs.
6. **For the start-up aid only.** Each founder's permits and businesses in the last ten years, other shareholdings, any salary, pension or benefit, the management course, and premises that are not the home.

## Mistakes to avoid

- **11 December 2026:** Apply each scheme's actual population and start-of-works conditions. Article 15(4) must not be narrowed to loan-form applications without authority; a grant-base reduction is not a complete grant-income rule, and a numerical lower-ceiling comparison is not de minimis clearance.

## Sources

Original Source reads: 2026-12-04; only the named parts were read. Additional retained statutory context was inspected on 11 December as stated below, without a new fetch. The 2025 Forms 113 and 800 were read; actual 2026 editions/field mapping remain unverified here, with no current publication-absence claim.

| Source | URL | Read on |
|---|---|---|
| Law of 9 August 2018 on aid for micro, small, medium and large enterprises, consolidated text applicable from 15 September 2026: arts. 1 to 6, 10 to 21, 24, annex | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/08/09/a882/consolide/20260915/fr/html/eli-etat-leg-loi-2018-08-09-a882-consolide-20260915-fr-html.html | 2026-12-04 |
| Law of 22 July 2026 amending the law of 9 August 2018 (Mémorial A 459): amending articles and annex; entry into force 15 September 2026 per Legilux data | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2026/07/22/a459/jo/fr/html/eli-etat-leg-loi-2026-07-22-a459-jo-fr-html.html | 2026-12-04 |
| Law of 5 July 2023 on aid for first-time business creation (Mémorial A 360): whole text and annex; Legilux data shows no amending act | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/07/05/a360/jo/fr/html/eli-etat-leg-loi-2023-07-05-a360-jo-fr-html.html | 2026-12-04 |
| Law of 20 December 2019 setting up a de minimis aid scheme (Mémorial A 877): whole text; Legilux data shows no amending act | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/12/20/a877/jo/fr/html/eli-etat-leg-loi-2019-12-20-a877-jo-fr-html.html | 2026-12-04 |
| Regulation (EU) 2023/2831 on de minimis aid, EU Publications Office copy: recitals 3 and 11, arts. 2, 3 and 8 | https://publications.europa.eu/resource/cellar/75417f3b-9aec-11ee-b164-01aa75ed71a1.0010.03/DOC_1 | 2026-12-04 |
| Guichet.lu, SME aid regime, general conditions (page last changed 15.09.2026). Read for exclusions, businesses in difficulty, export aid, criminal penalties | https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/conditions-generales.html | 2026-12-04 |
| Guichet.lu, investment aid (15.09.2026). Read for who applies, eligible costs, rates, how to apply and the payment claim | https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/aide-investissement.html | 2026-12-04 |
| Guichet.lu, aid for advisory services (15.09.2026). Read for eligible services and the 50% rate | https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/aide-service-conseil.html | 2026-12-04 |
| Guichet.lu, aid for taking part in a national fair (15.09.2026). Read for eligible costs | https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/aide-premiere-participation-foire-nationale.html | 2026-12-04 |
| Guichet.lu, aid for miscellaneous investments (15.09.2026). Read for categories a) to g), rates and the de minimis ceiling | https://guichet.public.lu/fr/entreprises/financement-aides/regime-pme/aides-generales-pme/aide-investissements-divers.html | 2026-12-04 |
| Guichet.lu, aid for first-time business creation (10.01.2025). Read for conditions, amount, documents and the online application | https://guichet.public.lu/fr/entreprises/financement-aides/primo-creation-entreprise/aide-primo-creation-entreprise.html | 2026-12-04 |
| Guichet.lu, SME Packages Digital (11.03.2025). Read for who applies, the pre-analysis, the EUR 3,000 to 25,000 range and the 70% grant; the AI, Cybersecurity, Service and Sustainability pages were read too | https://guichet.public.lu/fr/entreprises/financement-aides/regime-sme-packages/soutien-pme/sme-packages-digital.html | 2026-12-04 |
| Guichet.lu, Fit 4 programmes (12.10.2026). Read for conditions, rates by size, limits per project, steps and legal basis | https://guichet.public.lu/fr/entreprises/financement-aides/regime-fit-4/fit-4-programmes.html | 2026-12-04 |
| Guichet.lu, Fit 4 Start (15.01.2026). Read for eligibility and the EUR 150,000 grant in three parts | https://guichet.public.lu/fr/entreprises/financement-aides/regime-fit-4/fit-4-start.html | 2026-12-04 |
| Guichet.lu, co-financing of in-company training (09.01.2019). Read for rates, payroll caps, the 31 May deadline and sanctions | https://guichet.public.lu/fr/entreprises/financement-aides/aides-emploi-recrutement-formation/formation-professionnelle-continue/fpc-entreprise.html | 2026-12-04 |
| INFPC (public body for continuing training), State aid for in-company training, page updated 30.10.2026: same rates, caps and 31 May deadline, read to check the scheme is open in 2026 | https://www.lifelong-learning.lu/entreprises/aides-formation-entreprise/cofinancement-de-la-formation/fr | 2026-12-04 |
| Guichet.lu, apprenticeship promotion aid (01.02.2022). Read for rates, the deadline and its 2025/2026 example | https://guichet.public.lu/fr/entreprises/financement-aides/aides-emploi-recrutement-formation/formation-professionnelle-continue/aides-primes-promotion-apprentissage.html | 2026-12-04 |
| SNCI (public development bank). Read for how to apply, general criteria and the four credit programmes; its home page carries 2026 news | https://www.snci.lu/comment-soumettre-votre-demande/ | 2026-12-04 |
| Guichet.lu, Mutualité des P.M.E. (30.03.2026). Read for what the body does | https://guichet.public.lu/fr/entreprises/organismes/organismes_entreprises/mutualite-pme.html | 2026-12-04 |
| ACD, form 113 (depreciable assets), 2025 edition: columns 6 to 8 and note 1 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/113fd-2025.pdf | 2026-12-04 |
| ACD, form 800 (investment tax credit), 2025 edition: notes 1 and 3 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/800f-25-100.pdf | 2026-12-04 |
| ACD, Circulaire L.I.R. n° 106/2 of 30 May 2022: paragraph on a subsidy for buying a building | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi22/lir-106-2-du-3052022.pdf | 2026-12-04 |
| AED, VAT law, coordinated text at 1 January 2026: arts. 28 and 29 | https://pfi.public.lu/dam-assets/pdf/legislation/tva/loi/loi-tva-2026-01-01.pdf | 2026-12-04 |

Topic outline adapted from the Luxembourg skills by BravoLisa (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/; text rewritten and every figure re-read from the official sources above). Tax and accounting knowledge: BravoLisa - https://bravolisa.lu

## Unverified legal and procedural outcomes

Not yet confirmed (non-usable):

- **Grant income.** The income-tax treatment and recognition year of start-up, SME Packages, Fit 4 and advice grants not tied to an asset remain unproved. Training support being described as taxable does not settle those other grants. Check this point with one of our partner accountants.
- **Capital-grant accounting and tax.** Deferred-income booking, tax release timing, and any separate income recognition beyond the stated base reductions remain unproved. Do not infer a complete treatment from Form 113. Check this point with one of our partner accountants.
- **VAT scope.** No blanket outside-VAT conclusion is established. Determine the actual legal price/supply link under arts. 28 and 29; a subsidy label or own-cost reimbursement alone is insufficient. Check this point with one of our partner accountants.
- **Exclusion-list point 9.** The precise eligibility of consultants/accounting firms holding a commercial permit remains unresolved; do not approve them from a permit label or the quoted exception alone. Obtain the competent Ministry determination. Check this point with one of our partner accountants.
- **De minimis regime.** The controlling ceiling, periods, counted aid and interaction of the 2019/start-up references with Regulation 2023/2831 remain unresolved where identified above; no automatic lower-number clearance. Check this point with one of our partner accountants.
- **Transition.** Applications before 15 September 2026 decided afterwards need the applicable transition rule. No absence of a transition rule is certified from the prior search. Check this point with one of our partner accountants.
- **Start-up six-month test.** The exact assessment date for the maximum permit age is unproved; do not choose application date or decision date by assumption. Check this point with one of our partner accountants.
- **SME Packages without employees.** Actual programme acceptance of a sole trader without staff is unproved. The absence of a printed employee minimum is not proof of acceptance. Check this point with one of our partner accountants.
- **SME Packages statutory programme link.** Matching rates/ranges alone do not prove that a particular package falls within art. 10(2)(g). Establish the actual statutory/programme route before claiming its exceptions. Check this point with one of our partner accountants.
- **SME Packages RSE.** The EUR 5,000 amount on the page dated 26 April 2023 is historical context, not a verified current award. Check this point with one of our partner accountants.
- **SNCI amounts.** Actual programme shares, amounts and rates are unproved; do not mix the older Guichet product names with the four programmes on the cited SNCI pages. Check this point with one of our partner accountants.
- **Jobseeker employment aid.** The actual applicable-year continuation/rates/procedure for the older-jobseeker contribution refund and hiring credit are unproved; old page dates alone neither prove an opening nor establish repeal. Check this point with one of our partner accountants.
- **Other finance and jobseeker support.** Mutualité de Cautionnement, Microlux and ADEM business-creation support were not read; do not invent a current offer or terms. Check this point with one of our partner accountants.
- **Payment-claim period conflict.** The Guichet five-year miscellaneous-investment reference versus art. 14's 12 months is unresolved. Do not choose the longer period or promise a late claim is admissible. Check this point with one of our partner accountants.
- **Exclusion-list conflict.** Do not use the older Guichet list to override the applicable amended-law annex; unresolved classifications block the affected aid route. Check this point with one of our partner accountants.
- **Actual-year forms.** The actual 2026 Forms 113 and 800/fields are unverified. Keep the 2025 illustrations distinct and hold any unsupported actual-year transfer. Check this point with one of our partner accountants.
- **Apprenticeship period.** The cited rate page has a 2025/2026 example, but a general 2026 or later-period rate/eligibility award is not established from that example. Establish the actual training year and applicable rule first. Check this point with one of our partner accountants.
- **Tax effect of repayment.** Aid-recovery rules do not prove the tax-year, income or asset-base adjustment on repayment. No automatic reversal is awarded. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-11. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `luxembourg-business-grants` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/luxembourg-business-grants. If neither is available, confirm every figure against the official source pages cited above before relying on it.
