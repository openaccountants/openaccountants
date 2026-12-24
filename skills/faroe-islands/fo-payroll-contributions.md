---
name: fo-payroll-contributions
description: >
  Prepare 2026 Faroese payroll with separate tax, contribution, pension and
  holiday schedules. Classify A-income, check the employee and employer payer
  rules, and reconcile statutory health, parental, ALS, labour-market pension,
  occupational-disease and guarantee charges. Apply employee age, residence,
  foreign-coverage and FAS exceptions separately from employer liability. Check
  the annual ALS and pension limits, pension-tax withholding and final rates,
  holiday accruals, payslips, information reporting and invoice deadlines,
  including mid-year ALS procedure changes. Use for Faroese payroll, employer
  contributions, mandatory pension, social insurance, holiday pay and foreign
  workers. Includes proved employee-payment and car-mileage benefit adjustments and dated
  2026 pension rules. Other specified benefit transitions and operational cases
  remain open. Independent AI review accepted partial draft publication;
  professional attestation is pending.
version: 0.8
jurisdiction: FO
tax_year: 2026
last_updated: 2026-12-24
category: payroll
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
type: computation
---

# Faroe Islands payroll and mandatory contributions v0.8

> **Checked against the law.** Income year 2026; selected current statutes and authority guidance read 25 October 2026; benefit, dated pension and contribution provisions re-read 28 October 2026. This Guide prepares payroll working papers, with professional review pending.

## Who this applies to

Apply to payers of Faroese A-income, employees and self-employed persons where each named contribution applies. Wages, holiday pay, board fees, specified replacement benefits and employer cash gifts have A-income classification under Tax Act §60. A foreign payer, a statutory exception or non-cash benefit needs its own classification; §62 makes TAKS the decision-maker in doubt. The distinction is not settled by a payslip label. [Tax Act §§57, 60–62][tax]

Before paying A-income, route it through an authorised settlement institution under §63. Supply the payee's P-tal/temporary identification, name/address, earnings period and amount, and deliver the statutory written payslip information with each payment. Reconcile the institution's itemised tax withholding to the wage ledger. A tax computed from annual bands alone is not a substitute for the live cumulative withholding instruction. The provisional tax withheld can never be more than 50% of any single A-income payment. [Tax Act §§63–64][tax]

Income tax, statutory worker charges, employer charges, pension funding and holiday entitlement are separate. An employee-side age or foreign-coverage exception does not automatically exempt the employer. A pension contribution transferred by the employer is not necessarily an additional employer-funded benefit: establish the employment contract and statutory minimum separately. [Pension Act §§1–3][pension]; [AMEG Act §2][ameg]; [ALS Act §§7–9][als]; [Parental Act §§17–19][parental]

## Rates, bands and thresholds

| Charge | Rate / boundary and payer | Tax year / official source |
|---|---|---|
| Health insurance | Eligible resident person aged at least 18: DKK 175/month plus 0.70% of taxable income | 2026; [Health Act §§1, 24](https://logir.fo/Logtingslog/178-fra-22-12-2009-um-almenna-heilsutrygd-sum-seinast-broytt-vid-logtingslog-nr-129-fra) |
| Parental contribution | 0.86% of the statutory A-income base, separately for liable recipient and payer | 2026; [Parental Act §§17–19](https://logir.fo/Logtingslog/48-fra-03-04-2001-um-barsilsskipan-sum-seinast-broytt-vid-logtingslog-nr-123-fra-22) |
| ALS unemployment | 0.6% of the statutory base, recipient and payer subject to their own rules | 2026; [ALS Act §§7–9](https://logir.fo/Logtingslog/113-fra-13-06-1997-um-arbeidsloysistrygging-og-arbeidsavising-sum-seinast-broytt-vid-logtingslog-nr-79); [Regulation 203/2020 §1](https://logir.fo/Kunngerd/203-fra-18-12-2020-um-ALSgjald) |
| Employee ALS annual base ceiling | DKK 650,000, giving DKK 3,900 at 0.6%; do not apply the insured-person cap to an employer automatically | 2026; [ALS Act §8(2)](https://logir.fo/Logtingslog/113-fra-13-06-1997-um-arbeidsloysistrygging-og-arbeidsavising-sum-seinast-broytt-vid-logtingslog-nr-79); [ALS 2026 notice](https://www.als.fo/fo/um-als/tidindi/als-gjaldid-laekkadi-1-januar-1) |
| Labour-market pension, AMEG | 3% of person's statutory taxable base; separate employer 3% of paid A-income | 2026; [AMEG Act §2](https://logir.fo/Logtingslog/39-fra-07-05-1991-um-arbeidsmarknadareftirlonargrunn-sum-seinast-broytt-vid-logtingslog-nr149-fra-20-desember); [Regulation 45/2024 §§1–3](https://logir.fo/Kunngerd/45-fra-21-05-2024-um-gjald-til-arbeidsmarknadareftirlonargrunn) |
| Mandatory individual pension | At least 12% of combined eligible A/B income; annual mandatory gross contribution capped at DKK 150,000 | 2026; [Pension Act §2(1), (4)](https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum) |
| Small mandatory-pension amounts | A-income contribution below DKK 30 / B-income contribution below DKK 500 not charged under the current rule; equality is not below | From 28 February 2026; [Act 23/2026 §1(6), §2](https://logir.fo/Logtingslog/23-fra-26-02-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin) and publication 27 February |
| Provisional pension contribution tax | 40%, settled separately from ordinary wage income tax | 2026; [Pension Act §12(2), annex 1](https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum) |
| Occupational-disease fund | Employer 0.05% of paid A-income; self-employed 0.05% of prior-year statutory taxable income | 2026; [Work Injury Act §79(2)–(3)](https://logir.fo/Logtingslog/67-fra-25-05-2009-um-trygging-moti-avleidingunum-av-arbeidsskada-sum-broytt-vid-logtingslog-nr) |
| Guarantee fund | Published operating rate 2 per thousand of paid A-income; statutory ceiling is also 2 per thousand, with specified foreign FAS exceptions | 2026; [TAKS employer table](https://www.taks.fo/fo/vinna/studul/almenn-gjoeld-hja-arbeidsgevarum); [Guarantee Act §7](https://logir.fo/Logtingslog/68-fra-09-06-1988-um-trygdargrunn-fyri-avreidingar-og-lonir-vm-sum-seinast-broytt-vid) |
| Ordinary holiday pay | 12% of eligible earned wages | 2026; [Holiday Act §§10, 12–13](https://logir.fo/Logtingslog/30-fra-07-04-1986-um-fritid-vid-lon-sum-seinast-broytt-vid-logtingslog-nr-56) |
| Monthly-paid holiday route | Paid leave plus 1.5% supplement on eligible prior-earning-year wages; statutory departures use §11(2) | 2026; [Holiday Act §§11–13](https://logir.fo/Logtingslog/30-fra-07-04-1986-um-fritid-vid-lon-sum-seinast-broytt-vid-logtingslog-nr-56) |

The pension annex's final contribution tax is **30%** where statutory annual income is above zero and at most **DKK 235,000**, then rises by **0.5 percentage point** for each successive **DKK 5,000** band, with upper endpoints included: above DKK 325,000 through DKK 330,000 is **39.5%**, above DKK 330,000 **40%**. This is a rate on the **whole contribution**, not marginal income bands. Excess provisional tax is returned to the pension account without interest under §12(2). Check the annex row against the final statutory income. [Pension Act §12 and annex 1][pension]

Employer broadcasting is a separate annual prior-year payroll-based invoice, not a percentage deducted from every worker. It applies to public bodies, self-owned institutions, municipal bodies and companies. [TAKS employer broadcasting][broadcast] and [Broadcasting Act §7(3)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai)

| Total payroll in the year before collection (DKK) | Yearly charge (DKK) | Official source |
|---|---:|---|
| Over 10,000,000 | 12,000 | [§7(3)(1)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) |
| 7,000,000 to 9,999,999.99 | 9,000 | [§7(3)(2)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) |
| 3,000,000 to 6,999,999.99 | 8,000 | [§7(3)(3)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) |
| 1,000,000 to 2,999,999.99 | 7,000 | [§7(3)(4)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) |
| 500,000 to 999,999.99 | 3,000 | [§7(3)(5)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) |
| 100,000 to 499,999.99 | 1,500 | [§7(3)(6)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) |
| Under 100,000 | None | [§7(3)(7)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) |

The law’s wording leaves out a payroll of exactly DKK 10,000,000. Check this point with one of our partner accountants.

**Personal broadcasting charge.** For a fully tax-liable individual the charge starts in the month after turning 24, subject to the temporary absence abroad for education exception. The pension-age amount starts in the month after reaching statutory pension age. For people reaching that age in 2026 or 2027, the relevant cohort was born from 1 July 1957 through 31 December 1962 and the age is 67 years and six months. For example, someone born on 12 July 1959 reaches that age on 12 January 2027 and changes band in February 2027. [Broadcasting Act §7(1)–(2)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) and [Social Pensions Act §4](https://logir.fo/Logtingslog/48-fra-10-05-1999-um-almannapensjonir-oa-sum-seinast-broytt-vid-logtingslog-nr-150-fra)

Each 1 January from 2025, including 1 January 2027, the two personal amounts rise by 2% over the last amount chargeable in the previous year. Round the annual amount to the nearest whole króna. This adjustment does not apply to the employer table. [Act 31/2024 §1(8) and §2(3)](https://logir.fo/Logtingslog/31-fra-10-05-2024-um-broyting-i-logtingslog-um-kringvarp)

Use the published monthly amounts for the applicable year. The [TAKS 2026 table](https://www.taks.fo/en/individuals/tax/taxation-in-the-faroe-islands) gives **DKK 176** before the pension-band switch and **DKK 72** afterwards. Use the statutory age above even where the table abbreviates it to 67. From **1 January 2027**, [TAKS lists DKK 180 and DKK 73 per month](https://www.taks.fo/fo/borgari/skattur/kringvarpsgjald) respectively. For the 12 July 1959 example, assuming continuous liability, that means DKK 176 in December 2026, DKK 180 in January 2027 and DKK 73 in February 2027. Do not index the published amounts again.

TAKS deducts the charge before payment of wages, student support or tax-free benefits through the tax system. A person receiving neither student support nor money through that system, such as a B-income-only worker, normally receives a monthly invoice. A student temporarily abroad for education who is billed because the register still shows a Faroese address should contact Kringvarp Føroya. It decides the exemption and informs TAKS. Reconcile deductions and invoices against the individual assessment. Keep the charge outside the selected payroll subtotal in example 1.

## The base

### Separate base and payer schedules

For every component record cash compensation, taxable non-cash benefits, A-income, ordinary taxable income, exclusions, age/residence/coverage evidence, cumulative annual base, rate, payer and settlement route. The Health and employee AMEG bases are statutory taxable income; employer AMEG uses paid A-income. ALS and parental contributions use their own inclusion/exclusion lists. Do not add all published percentages and apply the sum to gross wages. [Health Act §24][health]; [AMEG Act §2][ameg]; [ALS Act §§7–8][als]; [Parental Act §§17–18][parental]

Health liability is tied to residence/coverage under §§1, 24, not merely A-income. Under Regulation 76/2024, qualifying Nordic social-insurance payment and the statutory no-deduction condition can support an application for exemption. Keep foreign coverage/payment, work-country/employer and Faroese-work-share evidence. Partial-year relief distinguishes monthly fixed charges and the income earned during the exempt period; a blanket annual exemption is not inferred. If you stop paying health insurance contributions in the other Nordic country, tell **TAKS**. [Health Act §24(2)][health]; [Regulation 76/2024 §§1–4][healthreg]

**Health insurance change, 29 November 2026.** [Act 112 of 27 November 2026](https://logir.fo/Logtingslog/112-fra-27-11-2026-um-broyting-i-logtingslog-um-almenna-heilsutrygd-Heilsutrygdarlogin) moved collection and case handling of the health contribution to TAKS. It took effect the day after publication. The official page gives 28 November 2026 as the publication date. Giving TAKS wrong or misleading information, or withholding information that matters for an exemption, can lead to TAKS collecting the unpaid contribution and to a fine under Health Act §§26(2) and 28. The rate did not change. Regulation 76/2024 still tells people to send the exemption application and the notice of stopping to Heilsutrygd. The Act now names TAKS for the notice. It does not say where the application goes. Check this point with one of our partner accountants.

Employee AMEG ceases under the retirement-age rule, with Regulation 45/2024 §1(2) applying exemption from the start of the year the person reaches statutory pension age. A newcomer within three years of that age who has never previously had a Faroese home has a separate exception. Employer age does not exempt staff wages; employer liability remains on A-income under §2. Specified foreign FAS wages have their separate worker/employer exclusions. Nordic social-security coordination requires its actual application, not a generic EU assumption. [AMEG Act §2(2), (6)–(7)][ameg]; [Regulation §§1–3][amegreg]

ALS recipient liability starts at 16 and runs to statutory pension age. Payer liability has a different limb. Sections 7–8 address treaty-foreign social coverage, specified pension/adapted-work exemptions, benefit exclusions and foreign FAS categories. Temporary residence/work permits can support an application for up to one year at a time under §8(3), from receipt of the written application. Other exemptions also need a written application to ALS and run only from the day ALS receives it (§8a). They cover people receiving a pension under the Social Pensions Act, people in adapted work, and civil-service or similar pensions, maintenance and child support (§§7(2), 8(1)(5)). A widowed person on the middle early pension who supports a child under 18 stays liable. For a fully liable employee moving to the Faroes for a fixed-term job, [send ALS the application with a copy of the temporary residence and work permit](https://www.taks.fo/fo/borgari/bolkar/utlendingar-id-koma-til-foeroya-at-arbeida). This is separate from any pension exemption. Track the insured person's DKK 650,000 ceiling cumulatively across payers. Employer charges require their own base; do not transfer that personal limit to the employer. [ALS Act §§2, 7–9][als]

Parental recipient liability requires full Faroese tax liability, age at least 16 and below statutory pension age. The payer limb covers A-income paid in the Faroes, with §18's exclusions, including the specified pension/benefit and limited-tax-liability FAS income. Certain fully liable persons without a fixed Faroese home can apply for exemption from receipt of their application. Self-employed business income has a separate voluntary insurance route under §20, rather than automatically being the A-income charge. [Parental Act §§17–20][parental]

**Employer reimbursement during parental leave.** If the employer continues paying A-income, [check the employee’s entitlement](https://www.barsil.fo/fo/arbeidsgevarar/treytirnar-fyri-at-faa-barsilspening) before booking any reimbursement. The employee must have a permanent home and full tax liability in the Faroes, have received A-income in the year before leave and care for the child during the claim period. State institutions generally have to appoint a substitute, with an exception for apprentices. Where a substitute is required, reimbursement covers only the period actually worked by the substitute. Check the pay separately.

[Barsil’s 2026 calculation](https://www.barsil.fo/fo/arbeidsgevarar/utgjaldsupphaeddin) uses average monthly A-income in the preceding year. The employer cannot receive more than the employee’s entitlement or **DKK 31,923 per month**. Keep holiday pay, paid leave and the holiday supplement out of that reimbursement. Check the separate statutory-charge conditions before adding any employer charges. [Tell Barsil](https://www.barsil.fo/fo/arbeidsgevarar/frabodanarskylda) about changes affecting the payment, including pay changes, termination or work during leave. Incorrect or missing information can lead to recovery.

The occupational-disease contribution does not replace required work-injury insurance. Work Injury Act §79 distinguishes paid A-income for employers from prior-year taxable income for the self-employed. The wage-guarantee Act's foreign FAS exclusions and government-benefit payer exception must also be checked. [Work Injury Act §79][injury]; [Guarantee Act §7][guarantee]

### Mandatory pension and contribution tax

Pension Act §1 covers a fully tax-liable person below statutory pension age, subject to civil-service-pension, qualifying student-foreign-income and other express exceptions. Section 3 excludes listed pensions, support/insurance amounts and qualifying foreign-pension/NAV situations. Section 17 separately addresses persons born before 1 January 1954 and the approved legacy Danish-provider transition. Do not replace those tests with a blanket “all adults pay 12%”. [Pension Act §§1–3, 17][pension]

Compute eligible combined A/B income, the statutory minimum, qualifying contributions already made and the DKK 150,000 annual mandatory ceiling. A contract can fund or require more. The employer must transfer pension with salary through TAKS's withholding system; incompatible transfers can be rejected. B-income has its own payment/part-year rules. Eligible paid contributions have ordinary income deduction/exclusion under §12(3)–(4), while pension contribution tax is withheld under §12(2). Keep gross pension, contribution tax, credited savings and any insurance allocation separate. [Pension Act §§2, 12][pension]

The ordinary minimum on eligible combined A-income and B-income rose from 11% in 2025 to **12% on 1 January 2026**. The enacted schedule keeps it at **12% in 2027**. Check the exemptions and payment rules in force on the event date. [Pension Act §2(1)][pension] and [payment Regulation 60/2021 §1][pensionreg]

For gross contributions above **DKK 150,000** in a year, check whether the agreement allows the provider to repay the excess. The provider handles the saver's application and can pay only after TAKS approves it. TAKS must receive the application by 1 June of the following year, so **1 June 2027** for 2026 contributions. Keep this application separate from any departure refund. [Pension Act §2(3)–(4)][pension]

**Opening a pension account.** A person covered by the Pension Act with no pension arrangement must open a pension account on starting work or on receiving income that carries pension contributions. If none is open within three months of receiving that income, TAKS can open one with an approved provider for them. [Pension Act §1(8)][pension]

| Period | Ordinary contribution / exemption method | Own official source |
|---|---|---|
| 1 January–27 February 2026 | The prior small-contribution rule excludes amounts **below DKK 30**, including B-income under the then §2(10). An A-income transfer of DKK 249 produces DKK 29.88 and is below that limit; DKK 250 produces DKK 30 and is not below. A temporary-job arrival could apply to TAKS for exemption for one or more periods, at most **60 months in total**. Use the actual approval and covered income; an intended short stay alone is insufficient. | [Act 78/2020 §1(2)](https://logir.fo/Logtingslog/78-fra-07-06-2020-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin-og-logtingslog-um-skatt); [Regulation 60/2021 §§1–3](https://logir.fo/Kunngerd/60-fra-05-05-2021-um-rindan-av-eftirlon-og-eftirlonarskatti); [original Pension Act §1(5)](https://logir.fo/GetFile/getpdf.aspx?objType=File&objId=12289) |
| From 28 February 2026 | Act 23/2026 changes the B-income small-contribution limit to **below DKK 500** while retaining **below DKK 30** for A-income. It replaces §1(5)'s temporary-job exemption with a departure-refund provision for a person whose aggregate Faroese stay was at most **60 months**; the new refund is not a payroll exemption. The person must have moved away. If a previous §1(5) recipient returns to work in the Faroes, the **ten-year** wait for another refund runs from the subsequent move away under §1(6). Keep an existing exemption crossing this date separate from a new application. | [Act 23/2026 §1(2), (3), (6), §2, published 27 February](https://logir.fo/Logtingslog/23-fra-26-02-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin) |
| Foreign-plan income, 1 January–27 February 2026 | Former §3(18) excludes qualifying foreign-employer income with NAV payments or a foreign pension arrangement TAKS regards as satisfactory. For the foreign-plan branch, original Regulation 52/2023 requires at least **75% for continuing payouts**, employer certification of the compulsory contractual plan, inability to choose a Faroese provider, and the application/evidence below. That original text contains no numeric 12% funding floor. Other income remains subject to the ordinary rules. | [Act 35/2021 §1(2)](https://logir.fo/Logtingslog/35-fra-26-03-2021-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin); [original Regulation 52/2023 §§1–4](https://logir.fo/GetFile/getpdf.aspx?objType=File&objId=38060) |
| Foreign-plan income, 28 February–24 August 2026 | New §3(17) additionally requires contributions, alone or together with Faroese contributions, at the level in §2(1), **12% in 2026**. Apply this statutory condition alongside the continuing-payout and approval/evidence conditions; the unchanged regulation does not postpone the Act. | [Act 23/2026 §1(12), §2](https://logir.fo/Logtingslog/23-fra-26-02-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin); [original Regulation 52/2023 §§1–3](https://logir.fo/GetFile/getpdf.aspx?objType=File&objId=38060) |
| Foreign-plan income, from 25 August 2026 | Regulation 72/2026 expressly requires the **75%** continuing-payout test plus foreign contributions of at least **12% of foreign income**, or foreign/Faroese contributions together of at least **12% of total income**. Keep other income in the combined reconciliation. | [Regulation 72/2026 §§1–2, published 24 August](https://logir.fo/Kunngerd/72-fra-20-08-2026-um-broyting-i-kunngerd-um-undantak-eftir-eftirlonarlogini-fyri-personar-sum); [current Regulation 52/2023 §1](https://logir.fo/Kunngerd/52-fra-19-04-2023-um-undantak-eftir-eftirlonarlogini-fyri-personar-sum-arbeida-hja-utlendskum-arbeidsgevara) |

**Fixed-term work.** For an ordinary fully liable worker, keep contributing during employment. [TAKS lists the departure request](https://www.taks.fo/en/individuals/moving-to-the-faroes-for-work/moving-to-the-faroes-for-work) as “Request for a refund of pension contributions”. Check the current form and requirements before applying. Do not treat departure as automatic approval or apply the excess-contribution deadline to it.

**Foreign-plan application.** Where the employee cannot choose a Faroese provider and the contract requires the specified foreign plan, submit the application to TAKS by **1 May following the contribution year**. For 2026 contributions that is Saturday **1 May 2027**. Plan for receipt before the weekend. No extension is assumed. The employer or provider can apply for several employees of the same employer under the same conditions. [Regulation 52/2023 §§1–3][foreign2023]

[TAKS asks for one application unless the employer changes](https://www.taks.fo/fo/borgari/eftirloen/eftirloen-hja-uttanlandsarbeidandi). Reapply on a change. Each worker remains responsible for the information. Include the employer’s confirmation, pension contract and policy copy for each person. Although the checklist also mentions employment contracts as evidence, retain the employer certification required by §2(2). Include the provider’s prior-year statement showing contributions and balance details as requested. If unavailable for a first application, confirm the missing evidence with TAKS. Send the electronic annual statement with the return under [§2(3)][foreign2023] even when no new application is due. Keep checking the funding tests above.

Two separate claimant illustrations each assume no other income and isolate foreign employment income of **DKK 30,000** and a compulsory foreign contribution of **DKK 2,700**, with 75% continuing payouts, all other conditions satisfied and actual TAKS acceptance. For a January event the selected pre-amendment provisions do not impose the later numeric funding floor. For a March event, DKK 2,700 alone is below the DKK 3,600 statutory minimum; **DKK 900** of qualifying Faroese contribution brings the combined funding to 12%. This is a contribution reconciliation, not permission to assume approval or use another income's contribution twice. [Regulation 52/2023 §§1–3][foreign2023]; [Act 35/2021][pension2021]; [Act 23/2026][pensionfeb]

For an ordinary B-income-only person subject to contribution duty for part of 2026, §2(5) expressly reduces the annual mandatory contribution by **days without duty / 365**. First identify the actual duty dates and eligible annual B-income. With DKK 100,000 eligible B-income and 73 days without duty, DKK 12,000 × (365 − 73) / 365 gives **DKK 9,600**, before existing qualifying contributions and the applicable small-amount/cap checks. This statutory fraction does not establish a benefit-valuation or other scheme's fraction. The current ordinary B-income payment date is **1 November following the year**, so pay by **1 November 2027** for 2026 income. A pre-28-February assessment versus later settlement of a B-income obligation needs its actual assessment history; do not manufacture a monthly B-income test or apply the new DKK 500 limit retroactively by assumption. [Pension Act §2(5)–(6), (10)][pension]

**Early pension.** From **13 October 2026**, [Act 86/2026][pensionoct], published 12 October, adds a route under [Pension Act §9(2)–(4)][pension]. Check both an early or disability pension award and the early pension age threshold. TAKS confirms that payouts can begin after Almannaverkið approves the application. Notify TAKS through the provider at least two months before payouts begin, including the method, timing, bank and account number.

Section 9(3) applies the ordinary split in [§9(4)][pension] to these early payouts. Measure it on the value of the savings on the payout date:

- at least 45% as a benefit for life;
- at most 55% in instalments over an agreed period of at least 10 years;
- at most 15% as a single lump sum.

All parts start at the same time (§9(9)). Payouts go through the TAKS withholding system free of tax and contributions (§9(8)). The choice binds from the payout date, but TAKS can allow a larger lifelong part (§9(5)). These rules change the split:

- The lifelong benefit can never be required to exceed 40% of a worker’s gross wage under the agreement between Føroya Arbeiðarafelag and Føroya Arbeiðsgevarafelag. The amount above that can move to instalments if the pension contract allows it (§9(6)).
- If savings with all Faroese providers together are below DKK 400,000 at the pension age under §9(4), up to DKK 60,000 can be paid as a lump sum and the rest at up to DKK 2,500 a month (§10(2)).
- If the saver did not give the provider the account details in time and gives no other instruction, the split is 15% lump sum, 45% for life and the rest in instalments (§9(13)–(14)).
- A medically confirmed illness that shortens life expectancy has its own early payout rule (§9(7)).

As an illustration, savings of DKK 1,000,000 give at least DKK 450,000 for life, at most DKK 550,000 in instalments and at most DKK 150,000 as a lump sum. The parts must add up to DKK 1,000,000. Confirm the start date and any exception with the provider.

For someone born on 12 July 1962, pension age is 67½ on 12 January 2030. The three-year application window for the early public pension opens on **12 January 2027**. The applicant must meet the §8 conditions. The date alone establishes neither eligibility nor a private payout date. [Social Pensions Act §§4, 5a, 8](https://logir.fo/Logtingslog/48-fra-10-05-1999-um-almannapensjonir-oa-sum-seinast-broytt-vid-logtingslog-nr-150-fra)

The rate stays at 12% for those still liable. Once a person receives pension payouts under the Pension Act, they cannot keep saving under it from wages. State pension recipients cannot contribute under the Act either. Under the rule effective 28 February 2026, outstanding mandatory contributions lapse at statutory pension age or death. Check earlier balances separately and keep unpaid tax distinct. [Pension Act §§1(4), (7), 2(11)][pension] and [Act 23/2026 §1(7), §2][pensionfeb]

### Holiday pay and benefits

The ordinary earning year is 1 April–31 March, unless an agreed calendar year applies; full qualifying service gives 30 statutory days, proportionate for shorter service. Distinguish the 2 May–1 May leave year and the statutory continuous-leave period. Apply the correct cash-holiday-pay or paid-leave/supplement route. Wages paid during leave, holiday pay itself and holiday supplement are excluded from the statutory holiday calculation by §12; a collective agreement can give better terms. Taxable wage benefits enter under §13, with official valuation or the higher agreed value as specified. [Holiday Act §§1–13][holiday]

On monthly-paid departure, §11(2) requires holiday pay for outstanding entitlement using the statutory route; do not simply pay both 12% and 1.5% on the same basis. Current §20a places the holiday-pay account administration with TAKS through an approved settlement institution. The older linked Regulation 14/1987 still describes the former fund/accounts and cannot override the later statute abolishing that fund. Current operational details need the checks in Sources. [Holiday Act §§10–13, 20a–21][holiday]

**Holiday pay earned from 1 April 2026 to 31 March 2027.** For hourly workers on this ordinary cycle, remit 12% of eligible wages each payday through an approved settlement institution. The [TAKS employer instructions](https://www.taks.fo/fo/vinna/studul/fritidarloen) give 31 March as the final transfer date. Keep the payday obligation under [§10][holiday] even when the annual cut-off is months away.

- Check the employee’s union before selecting the account in those instructions. For members of the nurses’ association listed by TAKS, use the separate account and January–December earning year. For others, distinguish transfers with A-income from those without it, such as a payment for accumulated leave.
- For monthly employees taking paid leave, the employer pays the 1.5% supplement directly, usually with April pay. Calculate it on eligible earnings for the preceding earning year. Keep it out of the holiday pay account.
- For the ordinary hourly cycle, [TAKS lists 2 May](https://www.taks.fo/en/individuals/support-schemes/holiday-allowance) for payment to the worker and rules out advances. In 2027 this falls on a Sunday. Confirm bank timing before promising a credit date. In Borgaragluggin, match the amount, employer and receiving account. For an account change, use Basic information → Contact information. The usual cut-off is two weeks before payment.

**Time limits for claims.** The right to holiday pay, wages during leave or the holiday supplement lapses if the worker does not notify the employer of the claim before **1 April in the leave year** when the leave is to be taken. A claim for holiday pay not notified to TAKS within **five years** of the day it became available also lapses. Lapsed amounts go to the national treasury. [Holiday Act §§17–18][holiday]

### Ordinary benefit valuation

Tax Act §25 includes money's-worth benefits, subject to §29's express exemptions. Establish the actual benefit, private availability, coverage period, employer/employee funding and exemption evidence separately from cash wages. TAKS publishes these **2026** annual values, VAT included; meals have a daily value. Do not use a 2025 column or one flat percentage of car cost. [Tax Act §§25, 29][tax]; [TAKS annual valuations, 2026 column][values]

| Benefit | Published 2026 value in DKK | Official source |
|---|---|---|
| Free housing | 1,644 per square metre annually | [TAKS 2026 housing row](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Free electricity | 12,400 annually | [TAKS 2026 electricity row](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Free heat, oil/district heating | 31,500 annually | [TAKS 2026 heat row](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Free heat, electric/geothermal/other energy | 14,700 annually | [TAKS 2026 heat row](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Free meals | 47 / 61 / 81 per day for one / two / three meals | [TAKS 2026 meal rows](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Electric passenger car, including plug-in hybrid | 56,800 up to 1,300 kg; 65,900 at 1,301–1,500 kg; 79,700 at 1,501–1,700 kg; 86,000 from 1,701 kg | [TAKS 2026 electric-car rows](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Other passenger car, including non-plug-in hybrid | 62,400 up to 1,100 kg; 71,900 at 1,101–1,300 kg; 86,300 at 1,301–1,500 kg; 96,800 from 1,501 kg | [TAKS 2026 other-car rows](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Taxi up to ten persons | 23,000 annually | [TAKS 2026 taxi row](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |
| Van/other vehicle | 60% of the corresponding electric/non-electric passenger-car value | [TAKS 2026 van row](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) |

The schedule supplies annual standard values. Apply these separate **TAKS administrative valuation methods**, using the current annual column with VLS D's benefit guidance:

- **Proved employee payment:** reduce the relevant benefit value by the amount the employee proves was paid **to the employer for use of the employer's asset**, with a floor of **zero**. Record the asset, actual payment and proof. A payroll deduction or employee expense is not automatically that payment. Thus a full-year DKK 56,800 car benefit with DKK 5,000 proved qualifying payment gives **DKK 51,800**; payment of DKK 60,000 gives **zero**, not a negative benefit.
- **Proved lower private car use:** VLS D states that the standard car value corresponds to **10,000 private kilometres annually**. If actual private use is proved or substantiated below that figure, reduce proportionately, with a clear private/business mileage split. With a DKK 56,800 annual car value, use `56,800 × proved private km / 10,000` within this below-10,000-km route. A worker provided that car only from July through December, with a complete log proving **4,000 private km** over the year and no employee payment, has **DKK 22,720** under this route. Six months alone does not establish DKK 28,400: this example uses proved mileage, not a six-twelfths or 365-day convention. Missing logs do not establish zero private use. This source does not supply an above-standard-mileage uplift or the ordering of combined mileage and employee-payment adjustments.

[VLS D, Fríir ágóðar and Koyribók][vlsd]; [TAKS 2026 car values][values]

Check that the employer owns the computer, telephone and related equipment and provides them for work before excluding private use. For travel, establish where the worker has a home. In both cases below TAKS requires the benefit on top of wages. A salary deduction fails that test. [Tax Act §29(20), (22), (27)–(28)][tax] and [TAKS employer guidance][benefits]

- **No home in the Faroes.** Free travel and housing for temporary work there require an aggregate stay of **less than 180 days in twelve months**, counting interrupted stays. Exactly 180 days fails this test.
- **Home in the Faroes.** Section 29(27) covers travel between that home and a workplace abroad. Check accommodation separately.

Hold calendar-only part-year adjustments for housing, electricity and heat, and the ordering of combined car mileage and employee payments. Reconcile noncash items to payroll and the employee statement. Check whether each item enters withholding separately.

**An employee’s own car.** Keep expense reimbursements separate from pay. For ordinary private employment, check actual business kilometres against a monthly statement kept in the employer’s books. TAKS allows DKK 3.20 per business kilometre tax-free. Put the excess through withholding as A-income. At DKK 4 per kilometre for 100 documented business kilometres, DKK 320 of DKK 400 is exempt and DKK 80 is A-income. The employer-car valuation above uses a different calculation. [Tax Act §29(7)][tax], [TAKS employer guidance, Koyring][benefits] and [VLS D, own car][vlsd]

A flat monthly allowance and payments for commuting are A-income. For a public institution’s fixed own-car payment for official duties, require Finance Ministry approval for that employee and year before excluding it. Where §29b sports remuneration applies, do not also exempt §29(7) payments for the same activity. Check the overseas business travel exception separately. [VLS D, Fastar samsýningar][vlsd] and [Tax Act §29b(2)][tax]

**Employer gifts.** Cash is taxable at any amount. For a noncash gift on a special occasion outside the service-anniversary rules, check the purchase price including VAT. Below DKK 1,500 both TAKS sources support exemption. Above it, VLS D taxes the whole amount. **Hold exactly DKK 1,500** because [VLS D, Gáva frá arbeiðsgevara][vlsd] includes the boundary while [TAKS employer guidance, Gáva][benefits] requires a lower cost. Check service anniversaries separately.

**Business trips within the Faroes.** Check for a fixed job, fixed pay and a regular daily workplace in the Faroes. Keep a separate settlement for each trip in the employer’s accounts. When actual expenses are reimbursed against receipts, any extra day or overnight allowance is A-income. An overnight allowance does not qualify for exemption when the employer provides accommodation. **Hold the domestic overnight limit** until the applicable schedule is confirmed. [VLS D, domestic travel][vlsd] gives DKK 650 against a receipt and [TAKS employer guidance, Tænastuferð][benefits] gives DKK 1,100. Neither figure is cleared for payroll here. Check foreign trips separately using the current circular identified in [TAKS employer guidance][benefits]. Do not apply this domestic rule to them.

**Closing the 2026 payroll year.** Use 2026 benefit values for 2026 items reported in 2027. The ordinary reporting date is **31 January 2027**, a Sunday. Plan to file beforehand unless TAKS confirms another date. Follow the [TAKS benefit instructions][benefits] for benefits and tax-free employee payments. Use Vinnugluggin. If special circumstances prevent its use, obtain the applicable year’s form “Fráboðan um fríar ágóðar og skattafríar veitingar til starvsfólk”. When filing a return, the worker reports the corresponding items. [Tax Act §118][tax]

- **Who reports.** For A-income paid in the prior year, report each worker’s total, earning period, name, personal number, address, municipality of residence and any further required identification. Include reportable benefits. Where the principal lacks Faroese legal domicile and a representative domiciled there handles payment, the representative has the reporting and reconciliation duties under §118(1)–(3). Give each worker a copy of the information filed about them under §118(6).
- **Accounts.** Check covered creative remuneration and rights payments under §118(1)(c) separately. Report totals. If accounts must accompany the return, identify the ledger entries and reconcile them to the annual accounts. A partafelag using a non-calendar accounting year must also provide the allocation of booked pay across calendar-year portions. Use approved forms and check whether any specific relaxation leaves the accounting duties in place. [Section 118(2), (7)–(8)][tax]
- **Authority summary.** Under [§118(9)][tax], the reporting party can omit the corresponding report only after receiving the assessment authority’s overview and satisfying itself that the information used is correct and sufficient. Reconcile missing benefits before relying on it. Keep withholding and the worker’s own return separate. Intentional or grossly negligent failure to provide required information can attract a fine under §141(1)(3). Refer aggravated cases.
- **Early request.** If the reporting party stops business, the authority may require §118(1) and (2) information before ten days have elapsed from its request. If the worker’s Faroese tax liability ends, the same request period applies to §118(1) information only. Record the request date. [Section 118(5)][tax]

## Deadlines and filing

| Obligation | Rule | Official source |
|---|---|---|
| A-income settlement/payslip | Before payment, use authorised settlement; provide statutory information and employee notice each payment | [Tax Act §63](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) |
| Employer AMEG invoice | Within 20 days after TAKS sends the invoice; alternative authorised debit route | [Regulation 45/2024 §2](https://logir.fo/Kunngerd/45-fra-21-05-2024-um-gjald-til-arbeidsmarknadareftirlonargrunn) |
| ALS invoice, 1 January–23 July 2026 | Previous §3: within seven days after invoice sent, with the DKK 100 invoice administration fee | [Pre-change regulation reproduced by ALS](https://www.als.fo/um-als/kunngerdir); [Regulation 69/2026 §§1–2](https://logir.fo/Kunngerd/69-fra-21-07-2026-um-broyting-i-kunngerd-um-ALSgjald) |
| ALS invoice, from 24 July 2026 | Current month plus seven working days after the invoice is sent, under the new §3(3)(2); DKK 100 per invoice | [Regulation 69/2026 §1(3), §2; publication 23 July](https://logir.fo/Kunngerd/69-fra-21-07-2026-um-broyting-i-kunngerd-um-ALSgjald); [current §3](https://logir.fo/Kunngerd/203-fra-18-12-2020-um-ALSgjald) |
| Parental contribution | Due when the liable person pays/receives A-income; settled before payout | [Parental Act §19](https://logir.fo/Logtingslog/48-fra-03-04-2001-um-barsilsskipan-sum-seinast-broytt-vid-logtingslog-nr-123-fra-22) |
| A-income pension | Transfer pension with salary through withholding system | [Pension Act §2(2)](https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum) |
| B-income pension | By 1 November following the income year under the current rule; apply part-year reduction where required | [Pension Act §2(5)–(6)](https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum) |
| Health Nordic exemption | Application by 1 May following the year; supporting evidence by the end of that following year | [Regulation 76/2024 §2](https://logir.fo/Kunngerd/76-fra-26-06-2024-um-undantoku-fyri-gjaldsskyldu-av-heilsutrygdargjaldi) |
| Notice that health payment in another Nordic country has stopped | Tell TAKS. The Act sets no number of days | [Health Act §24(2)](https://logir.fo/Logtingslog/178-fra-22-12-2009-um-almenna-heilsutrygd-sum-seinast-broytt-vid-logtingslog-nr-129-fra) |
| Annual wage/benefit information | Normally by 31 January following the year. Check early requests and the authority summary above | [Tax Act §118](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) |
| Holiday pay | Earned holiday pay is due with wages; remit through the current authorised TAKS route | [Holiday Act §§10, 20a](https://logir.fo/Logtingslog/30-fra-07-04-1986-um-fritid-vid-lon-sum-seinast-broytt-vid-logtingslog-nr-56) |

Keep the actual invoice/withholding dates and receipts; the AMEG and ALS invoice periods are different. Reconcile annual A-income, pensions, contributions, deductions, employer expense and the general ledger, including changes and leavers. Bookkeeping Act §§9–15 requires traceable corrections and safe records for five years from financial-year end, including after closure/management change. This is a retention duty, not permission to delete other records. [Bookkeeping Act][books]

## Penalties and interest

| Failure | Statutory consequence | Official source |
|---|---|---|
| Tax withholding/remittance or information failure | Tax Act §135 supplies 0.7% per commenced month for the stated late tax liabilities; intentional/grossly negligent failures have §§139–141 sanctions, with no invented fixed fine | [Tax Act §§129, 135, 139–141](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) |
| ALS late contribution | 1% per commenced month; statutory recovery applies | [ALS Act §9(3)](https://logir.fo/Logtingslog/113-fra-13-06-1997-um-arbeidsloysistrygging-og-arbeidsavising-sum-seinast-broytt-vid-logtingslog-nr-79) |
| Employer AMEG late contribution | 0.7% per commenced month, including booked interest as specified | [AMEG Act §2(4)](https://logir.fo/Logtingslog/39-fra-07-05-1991-um-arbeidsmarknadareftirlonargrunn-sum-seinast-broytt-vid-logtingslog-nr149-fra-20-desember) |
| Health late contribution | 0.7% per commenced month, including booked interest as specified; incorrect exemption can be recovered | [Health Act §§24(4), 26](https://logir.fo/Logtingslog/178-fra-22-12-2009-um-almenna-heilsutrygd-sum-seinast-broytt-vid-logtingslog-nr-129-fra) |
| Occupational-disease late contribution | 0.7% per commenced month including booked interest as specified | [Work Injury Act §79(4)](https://logir.fo/Logtingslog/67-fra-25-05-2009-um-trygging-moti-avleidingunum-av-arbeidsskada-sum-broytt-vid-logtingslog-nr) |
| Guarantee-fund late contribution | 0.7% per commenced month from due date, with statutory fine liability for specified failure to pay/provide information | [Guarantee Act §§7(4), 11](https://logir.fo/Logtingslog/68-fra-09-06-1988-um-trygdargrunn-fyri-avreidingar-og-lonir-vm-sum-seinast-broytt-vid) |
| Late holiday pay | 1.5% per commenced month from the due date | [Holiday Act §16](https://logir.fo/Logtingslog/30-fra-07-04-1986-um-fritid-vid-lon-sum-seinast-broytt-vid-logtingslog-nr-56) |
| Unjustified failure to pay holiday amounts / prohibited waiver | Fine; legal-person liability as specified | [Holiday Act §22](https://logir.fo/Logtingslog/30-fra-07-04-1986-um-fritid-vid-lon-sum-seinast-broytt-vid-logtingslog-nr-56) |

Pension Act §16's DKK 20,000 daily provisions concern the specified provider reporting/administrative breaches, not a universal employee or employer late-pension fine. Unpaid pension/tax has the separate recovery provisions in §§2, 12. Assess the actual liable party and breach before applying any penalty. [Pension Act §§2, 6, 12, 16][pension]

## Cross-border points

Keep work-country, residence, treaty social-security coverage, FAS/bareboat status, payer, contract and exemption decisions together. Tax residence does not settle every social contribution. ALS's treaty-foreign coverage exception, Health's application regime, AMEG's FAS exceptions and mandatory pension's full-liability/foreign-plan conditions differ. A foreign or temporary worker is not automatically outside all schemes. [ALS Act §§7–8][als]; [Health Act §24][health]; [AMEG Act §2][ameg]; [Pension Act §§1–3][pension]

Foreign-employer non-A wages can fall within ALS §2's domestic-work or Nordic-coverage routes. Ordinary wage income tax and foreign-tax/treaty relief remain in the personal/cross-border Guides; do not substitute the contribution percentage for the income-tax result. [ALS Act §2][als]; [Tax Act §§1–2, 60–66][tax]

## Two worked examples that recompute

### 1. Ordinary salary and employer-funded pension

Assume a fully liable 30-year-old resident with no exemption. A normal non-leave month's A-income and each statutory taxable-income base used here are independently established at DKK 30,000. The contract adds an employer-funded gross pension of DKK 3,600, outside that cash wage; assume the pension follows the 12% minimum and 40% provisional pension-tax route. Worker Health is DKK 385, AMEG DKK 900, parental DKK 258 and ALS DKK 180, totalling DKK 1,723. Employer AMEG/parental/ALS/occupational-disease/guarantee charges total DKK 1,413. Pension tax is DKK 1,440, leaving DKK 2,160 credited before any permitted insurance allocation. The statutory 1.5% holiday-supplement accrual on this eligible salary is DKK 450. Selected labour expense is DKK 35,463. This excludes wage income tax, broadcasting, other insurance and any later charges on holiday payouts; it is not a full net-pay calculation. [Health §24][health]; [AMEG §2][ameg]; [Parental §19][parental]; [ALS regulation §1][alsreg]; [Work Injury §79][injury]; [TAKS guarantee rate][employer]; [Pension §§2, 12][pension]; [Holiday §§11–12][holiday]

```oa-check
name: Faroese salary component bases and separate employer pension
inputs:
  base: 30000
  employer_funded_pension: 3600
steps:
  health: 175 + base * 0.007
  worker_ameg: base * 0.03
  worker_parental: base * 0.0086
  worker_als: base * 0.006
  worker_selected_charges: health + worker_ameg + worker_parental + worker_als
  employer_ameg: base * 0.03
  employer_parental: base * 0.0086
  employer_als: base * 0.006
  employer_injury: base * 0.0005
  employer_guarantee: base * 0.002
  employer_charges: employer_ameg + employer_parental + employer_als + employer_injury + employer_guarantee
  provisional_pension_tax: employer_funded_pension * 0.40
  pension_credited: employer_funded_pension - provisional_pension_tax
  holiday_accrual: base * 0.015
  selected_labour_expense: base + employer_funded_pension + employer_charges + holiday_accrual
expected:
  health: 385
  worker_selected_charges: 1723
  employer_charges: 1413
  provisional_pension_tax: 1440
  pension_credited: 2160
  holiday_accrual: 450
  selected_labour_expense: 35463
```

### 2. Annual limits belong to different schemes

Assume a fully eligible worker's annual ALS income is DKK 700,000 and no other payer has used the limit. Employee ALS is 0.6% of DKK 650,000, or DKK 3,900. The employer's independently established liable wage base is DKK 700,000, giving DKK 4,200; the personal cap is not duplicated for the employer. Separately, assume an individual's eligible annual pension base is DKK 1,500,000 and no contribution has yet been credited. Twelve percent is DKK 180,000, but the mandatory gross ceiling is DKK 150,000. If paid at a verified 40% final pension-tax rate, tax is DKK 60,000 and credited pension DKK 90,000 before insurance allocation. The DKK 30,000 excess of the uncapped calculation over the gross minimum is outside the statutory minimum, not an automatically permitted unpaid contractual contribution. The ALS and pension tests are independent. No total net pay is claimed.

**Separate insurance check.** Under the [after-tax wording effective 28 February 2026][pensionfeb], assume an eligible 2027 annual base exactly at the threshold, DKK 150,000 ÷ 12% = DKK 1,250,000. The minimum is DKK 150,000. At an independently established final pension tax rate of 40%, DKK 90,000 remains. The provider checks the annual limit under [§2(1), (4), (8)][pension]. At most one third of DKK 90,000 can go to personal insurance. That is DKK 30,000, leaving at least DKK 60,000 in savings. Confirm the insurance basis separately for above-threshold or split-period cases. [ALS Act §8(2)][als]; [ALS regulation §1][alsreg]; [Pension Act §2(4), §12 and annex 1][pension]

```oa-check
name: Faroese personal ALS ceiling and separate annual pension ceiling
inputs:
  worker_als_income: 700000
  employer_als_base: 700000
  als_ceiling: 650000
  als_rate: 0.006
  pension_base: 1500000
  pension_rate: 0.12
  mandatory_pension_cap: 150000
steps:
  worker_als: min(worker_als_income, als_ceiling) * als_rate
  employer_als: employer_als_base * als_rate
  unbounded_pension: pension_base * pension_rate
  mandatory_pension: min(unbounded_pension, mandatory_pension_cap)
  outside_mandatory_minimum: unbounded_pension - mandatory_pension
  pension_tax: mandatory_pension * 0.40
  pension_credited: mandatory_pension - pension_tax
expected:
  worker_als: 3900
  employer_als: 4200
  unbounded_pension: 180000
  mandatory_pension: 150000
  outside_mandatory_minimum: 30000
  pension_tax: 60000
  pension_credited: 90000
```

## Ask the client first

- What are the employee's date of birth, residence/full-liability dates, work countries and social-coverage or FAS evidence?
- What are gross pay, benefits, A/B classification and the contract's pension/holiday funding terms?
- Which contribution bases, annual totals and other payers affect caps, and what pension payments already exist?
- What exemptions, foreign-pension approvals, temporary permits or provider decisions apply, with dates?
- What payments, leaver/leave events and invoice-send dates fall before or after the 2026 changes?
- What withholding statements, payslips, account records, annual information filings and receipts support reconciliation?

## Sources

| Source | Provisions / purpose | Read on |
|---|---|---|
| [Health Act][health] | §§24, 26 and 28 as amended by Act 112/2026 | 2026-12-24 |
| [Act 112/2026](https://logir.fo/Logtingslog/112-fra-27-11-2026-um-broyting-i-logtingslog-um-almenna-heilsutrygd-Heilsutrygdarlogin) | §§1–2, change to TAKS, commencement and publication date | 2026-12-24 |
| [Regulation 76/2024][healthreg] | §2, still names Heilsutrygd | 2026-12-24 |
| [Pension Act][pension] | §§1(8), 9(2)–(14) and 10(2), account duty and payout split | 2026-12-24 |
| [Broadcasting Act §7(3)](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) | Employer table | 2026-12-24 |
| [Holiday Act][holiday], [ALS Act][als] and [Tax Act][tax] | Holiday Act §§17–18, ALS Act §§7(2), 8(1)(5) and 8a, Tax Act §64 | 2026-12-24 |
| [TAKS for temporary workers](https://www.taks.fo/fo/borgari/bolkar/utlendingar-id-koma-til-foeroya-at-arbeida) | ALS permit evidence | 2026-12-20 |
| [Barsil eligibility](https://www.barsil.fo/fo/arbeidsgevarar/treytirnar-fyri-at-faa-barsilspening) | Employer claims and public institutions | 2026-12-20 |
| [Barsil calculation](https://www.barsil.fo/fo/arbeidsgevarar/utgjaldsupphaeddin) | Monthly cap and holiday exclusions | 2026-12-20 |
| [Barsil notification](https://www.barsil.fo/fo/arbeidsgevarar/frabodanarskylda) | Changes and recovery | 2026-12-20 |
| [Pension Act][pension] | Retained statutory text, §2(1) and (3)–(6), contribution schedule, excess refunds and B-income deadline | 2026-12-19 |
| [Tax Act][tax] and [TAKS][benefits] | §29 travel, §118 annual reporting, §141 noncompliance and employer instructions | 2026-12-21 |
| [Current Tax Act](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) | §§25, 29, 57, 60–66, 118, 135, 139–141; classification, settlement, payslip, information and sanctions | 2026-10-25 |
| [Pension Act](https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum) | §§1–3, 6, 12, 16–17, annex 1; liability, base, funding, tax, limits | 2026-10-25 |
| [Act 23/2026](https://logir.fo/Logtingslog/23-fra-26-02-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin) | §§1–2; February changes and publication/effect | 2026-10-25 |
| [Act 86/2026](https://logir.fo/Logtingslog/86-fra-09-10-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin) | §§1–2; October payout changes and publication/effect | 2026-10-25 |
| [Regulation 72/2026](https://logir.fo/Kunngerd/72-fra-20-08-2026-um-broyting-i-kunngerd-um-undantak-eftir-eftirlonarlogini-fyri-personar-sum) | §§1–2; August foreign-pension condition and publication/effect | 2026-10-25 |
| [AMEG Act](https://logir.fo/Logtingslog/39-fra-07-05-1991-um-arbeidsmarknadareftirlonargrunn-sum-seinast-broytt-vid-logtingslog-nr149-fra-20-desember) | §2; separate employee/employer contributions and exceptions | 2026-10-25 |
| [Regulation 45/2024](https://logir.fo/Kunngerd/45-fra-21-05-2024-um-gjald-til-arbeidsmarknadareftirlonargrunn) | §§1–5; pension-age year, FAS, invoice, assessment | 2026-10-25 |
| [Health Act](https://logir.fo/Logtingslog/178-fra-22-12-2009-um-almenna-heilsutrygd-sum-seinast-broytt-vid-logtingslog-nr-129-fra) | §§1, 24–26; coverage, rate, exemption and interest | 2026-10-25 |
| [Regulation 76/2024](https://logir.fo/Kunngerd/76-fra-26-06-2024-um-undantoku-fyri-gjaldsskyldu-av-heilsutrygdargjaldi) | §§1–4; Nordic exemption, dates and partial-year method | 2026-10-25 |
| [ALS Act](https://logir.fo/Logtingslog/113-fra-13-06-1997-um-arbeidsloysistrygging-og-arbeidsavising-sum-seinast-broytt-vid-logtingslog-nr-79) | §§2, 7–9; bases, persons, exclusions, cap and interest | 2026-10-25 |
| [Current ALS regulation 203/2020](https://logir.fo/Kunngerd/203-fra-18-12-2020-um-ALSgjald) | §§1–3; rate and current invoice route | 2026-10-25 |
| [Regulation 69/2026](https://logir.fo/Kunngerd/69-fra-21-07-2026-um-broyting-i-kunngerd-um-ALSgjald) | §§1–2; July procedure change, publication/effect | 2026-10-25 |
| [ALS pre-change regulation reproduction](https://www.als.fo/um-als/kunngerdir) | Previous seven-day invoice text, compared with enacted amendment | 2026-10-25 |
| [ALS 2026 rate/cap notice](https://www.als.fo/fo/um-als/tidindi/als-gjaldid-laekkadi-1-januar-1) | Cross-check personal DKK 3,900 ceiling | 2026-10-25 |
| [Parental Act](https://logir.fo/Logtingslog/48-fra-03-04-2001-um-barsilsskipan-sum-seinast-broytt-vid-logtingslog-nr-123-fra-22) | §§17–20; persons, base, rate and collection | 2026-10-25 |
| [Work Injury Act](https://logir.fo/Logtingslog/67-fra-25-05-2009-um-trygging-moti-avleidingunum-av-arbeidsskada-sum-broytt-vid-logtingslog-nr) | §79; employer/self-employed bases and rate | 2026-10-25 |
| [Guarantee Act](https://logir.fo/Logtingslog/68-fra-09-06-1988-um-trygdargrunn-fyri-avreidingar-og-lonir-vm-sum-seinast-broytt-vid) | §§7, 11; ceiling, exclusions, collection and sanction | 2026-10-25 |
| [Holiday Act](https://logir.fo/Logtingslog/30-fra-07-04-1986-um-fritid-vid-lon-sum-seinast-broytt-vid-logtingslog-nr-56) | §§1–13, 16, 20a–22; entitlement, bases, late-payment interest and current administration | 2026-10-25 |
| [Bookkeeping Act](https://logir.fo/Logtingslog/23-fra-20-03-2018-um-bokhald) | §§9–15; traceability and retention | 2026-10-25 |
| [TAKS 2026 employer table](https://www.taks.fo/fo/vinna/studul/almenn-gjoeld-hja-arbeidsgevarum) | Published employer rates, including operating guarantee rate | 2026-10-25 |
| [TAKS annual valuations](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks) | Actual 2026 column; ordinary housing, utilities, meals and vehicle values | 2026-10-25 |
| [Tax Act §§29(7), 29b][tax], [VLS D][vlsd] and [employer guidance][benefits] | Read retained 28 October 2026 originals for mileage, special-occasion gifts and trip settlements. Conflicting limits held | 2026-12-22 |
| [TAKS employer-benefits reporting](https://www.taks.fo/fo/vinna/skattur/friir-agodar-og-skattafriar-veitingar-til-starvsfolk) | Annual employer/employee reporting and exceptional paper route | 2026-10-25 |
| [TAKS amount table](https://www.taks.fo/en/individuals/tax/taxation-in-the-faroe-islands) | 2026 personal charges and statutory age footnote | 2026-12-20 |
| [TAKS personal broadcasting](https://www.taks.fo/fo/borgari/skattur/kringvarpsgjald) | 2027 monthly amounts, payment channels and student invoices | 2026-12-20 |
| [Broadcasting Act §7](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) | Personal liability, switch and indexation, paragraphs 1–4 | 2026-12-20 |
| [Broadcasting Act](https://logir.fo/Logtingslog/61-fra-16-05-2006-um-kringvarp-sum-broytt-vid-logtingslog-nr-48-fra-26-mai) | §7 personal charge and age transitions | 2026-12-19 |
| [Act 31/2024](https://logir.fo/Logtingslog/31-fra-10-05-2024-um-broyting-i-logtingslog-um-kringvarp) | Indexation and commencement | 2026-12-19 |
| [Social Pensions Act](https://logir.fo/Logtingslog/48-fra-10-05-1999-um-almannapensjonir-oa-sum-seinast-broytt-vid-logtingslog-nr-150-fra) | §4 pension-age cohort applicable to 2026 and 2027 transitions | 2026-12-19 |
| [TAKS employer broadcasting](https://www.taks.fo/fo/vinna/skattur/kringvarpsgjald) | Separate annual prior-year payroll invoice | 2026-10-25 |
| [TAKS VLS D](https://www.taks.fo/fo/log/vegleidingarskriv-vls-2015/d-skattskyldug-inntoeka-hja-loentakararum) | Fríir ágóðar / Koyribók: proved payment, zero floor and private-mileage method; current-hosted administrative guidance, not a new 2026 enactment | 2026-10-28 |
| [Original Pension Act](https://logir.fo/GetFile/getpdf.aspx?objType=File&objId=12289); [Acts 78/2020 and 35/2021](https://logir.fo/Logtingslog/78-fra-07-06-2020-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin-og-logtingslog-um-skatt) [pension2021]; [Regulation 60/2021](https://logir.fo/Kunngerd/60-fra-05-05-2021-um-rindan-av-eftirlon-og-eftirlonarskatti) | Selected earlier operative provisions, not the superseded original rate table | 2026-10-28 |
| [Original and current Regulation 52/2023](https://logir.fo/GetFile/getpdf.aspx?objType=File&objId=38060) [foreign2023] | §§1–4 and actual 2023 gazette; February statutory overlay and August amendment read separately | 2026-10-28 |
| [Current contribution laws, 2026 values and employer guidance](https://www.taks.fo/fo/vinna/studul/almenn-gjoeld-hja-arbeidsgevarum) | Rate/payer, selected base, penalty and deadline provisions re-read; full rule/figure receipts in the research ledger | 2026-10-28 |

Not yet confirmed. Check this point with one of our partner accountants. The open points are: calendar-only part-year annual housing/electricity/heat valuation, combined car-mileage/employee-payment ordering and full exemption execution; treatment after 28 February of an already approved temporary-stay exemption and the assessment/settlement cutover for old B-income small-payment obligations; guarantee-fund operative regulation and exact invoice calendar, parental/occupational-disease invoice implementation, exceptional holiday transfers, bank timing and full benefit reconciliation, unusual contribution-base/rounding cases and zero-income pension-tax annex treatment. Differences from the published personal charges, individual exemptions beyond the rules above and full special-worker/foreign-coverage procedures require their own review. Those are real gaps; payroll/social-contribution domains remain partial. Independent whole-pack AI review accepted the earlier material for partial tier-2 draft publication on 25 October 2026. Professional attestation remains pending.

[tax]: https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt
[pension]: https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum
[pensionfeb]: https://logir.fo/Logtingslog/23-fra-26-02-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin
[pensionoct]: https://logir.fo/Logtingslog/86-fra-09-10-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin
[foreignaug]: https://logir.fo/Kunngerd/72-fra-20-08-2026-um-broyting-i-kunngerd-um-undantak-eftir-eftirlonarlogini-fyri-personar-sum
[ameg]: https://logir.fo/Logtingslog/39-fra-07-05-1991-um-arbeidsmarknadareftirlonargrunn-sum-seinast-broytt-vid-logtingslog-nr149-fra-20-desember
[amegreg]: https://logir.fo/Kunngerd/45-fra-21-05-2024-um-gjald-til-arbeidsmarknadareftirlonargrunn
[health]: https://logir.fo/Logtingslog/178-fra-22-12-2009-um-almenna-heilsutrygd-sum-seinast-broytt-vid-logtingslog-nr-129-fra
[healthreg]: https://logir.fo/Kunngerd/76-fra-26-06-2024-um-undantoku-fyri-gjaldsskyldu-av-heilsutrygdargjaldi
[als]: https://logir.fo/Logtingslog/113-fra-13-06-1997-um-arbeidsloysistrygging-og-arbeidsavising-sum-seinast-broytt-vid-logtingslog-nr-79
[alsreg]: https://logir.fo/Kunngerd/203-fra-18-12-2020-um-ALSgjald
[alsjuly]: https://logir.fo/Kunngerd/69-fra-21-07-2026-um-broyting-i-kunngerd-um-ALSgjald
[alsold]: https://www.als.fo/um-als/kunngerdir
[alsnotice]: https://www.als.fo/fo/um-als/tidindi/als-gjaldid-laekkadi-1-januar-1
[parental]: https://logir.fo/Logtingslog/48-fra-03-04-2001-um-barsilsskipan-sum-seinast-broytt-vid-logtingslog-nr-123-fra-22
[injury]: https://logir.fo/Logtingslog/67-fra-25-05-2009-um-trygging-moti-avleidingunum-av-arbeidsskada-sum-broytt-vid-logtingslog-nr
[guarantee]: https://logir.fo/Logtingslog/68-fra-09-06-1988-um-trygdargrunn-fyri-avreidingar-og-lonir-vm-sum-seinast-broytt-vid
[holiday]: https://logir.fo/Logtingslog/30-fra-07-04-1986-um-fritid-vid-lon-sum-seinast-broytt-vid-logtingslog-nr-56
[books]: https://logir.fo/Logtingslog/23-fra-20-03-2018-um-bokhald
[employer]: https://www.taks.fo/fo/vinna/studul/almenn-gjoeld-hja-arbeidsgevarum
[broadcast]: https://www.taks.fo/fo/vinna/skattur/kringvarpsgjald
[values]: https://www.taks.fo/fo/borgari/gjoeld-og-agodar/arligar-virdisasetingar-hja-taks
[benefits]: https://www.taks.fo/fo/vinna/skattur/friir-agodar-og-skattafriar-veitingar-til-starvsfolk

[vlsd]: https://www.taks.fo/fo/log/vegleidingarskriv-vls-2015/d-skattskyldug-inntoeka-hja-loentakararum
[pensionoriginal]: https://logir.fo/GetFile/getpdf.aspx?objType=File&objId=12289
[pension2020]: https://logir.fo/Logtingslog/78-fra-07-06-2020-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin-og-logtingslog-um-skatt
[pension2021]: https://logir.fo/Logtingslog/35-fra-26-03-2021-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin
[pensionreg]: https://logir.fo/Kunngerd/60-fra-05-05-2021-um-rindan-av-eftirlon-og-eftirlonarskatti
[foreignoriginal]: https://logir.fo/GetFile/getpdf.aspx?objType=File&objId=38060
[foreign2023]: https://logir.fo/Kunngerd/52-fra-19-04-2023-um-undantak-eftir-eftirlonarlogini-fyri-personar-sum-arbeida-hja-utlendskum-arbeidsgevara
