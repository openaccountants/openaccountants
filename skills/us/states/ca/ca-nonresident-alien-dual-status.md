---
name: ca-nonresident-alien-dual-status
description: The California return of a person who is a nonresident alien or dual-status alien for federal tax, tax year 2026. Federal status does not decide California status, which is its own residence test; a federal nonresident alien can be a full-year California resident taxed on worldwide income. Covers which California form to file (Form 540 or 540NR) after a federal Form 1040-NR or a dual-status return, why California taxes income from all sources and ignores the federal limit to U.S.-source and effectively connected income, why income a U.S. tax treaty exempts federally is taxable for California unless the treaty specifically excludes it for state purposes, the published 540NR filing-status bar after a federal 1040-NR and the separate joint-resident-election gateway, with the wider Form 540 head-of-household determination held, the ITIN, the nonresident group return for nonresident aliens with no SSN or ITIN (FTB Pub. 1067), a California filing requirement with no federal one, and the published outside-USA deadline pattern with actual 2027 special-date entitlement held. Trigger on "nonresident alien California tax", "1040-NR California", "dual-status California", "540NR nonresident alien", "H-1B California first year tax", "F-1 student California tax", "J-1 California tax", "tax treaty California", "does California follow tax treaties".
version: "1.1"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-03
domain: income-tax
type: situation-rules
---

# California return of a federal nonresident alien or dual-status filer (tax year 2026)

**Source and review history.** The original 3 December 2026 review by Raz Gasparyan and the protected reviewer fields are retained. The former labels “Source-cited, accountant-approved” and “Reviewed and approved” describe that earlier version, not a new attestation of this correction. The original source-read date is 3 December; the statement that the 2026 booklets were not yet published was made on that date. Their present availability has not been verified here. Completed 27 November residency/method proof and 11 December rate, deadline and bounded alien-status/foreign-income/group-return readings are identified below with their actual readers and dates. Final 2026 form fields and special-date outcomes remain held where not proved.

**Answer first.** California decides residence independently of federal alien status or visa type. A resident is someone present for other than a temporary or transitory purpose, **or domiciled in California while outside it for a temporary or transitory purpose**; a California resident remains resident during a temporary absence. Domicile alone is not the complete test. A federal nonresident alien can therefore be a full-year California resident filing **Form 540** on worldwide income. An independently established part-year resident or nonresident with a filing requirement uses **Form 540NR**: all-source income sets the effective rate, while the California taxable base depends on resident-period income and California-source income during nonresident periods. Foreign income omitted federally must be reconciled under California law. Treaty-excluded income is added back unless the treaty specifically exempts it for state purposes. The published 2025 540NR instructions bar head of household and joint status **after an actual federal Form 1040-NR**, while separately allowing the specified joint resident election. They do not prove every Form 540 or dual-status head-of-household outcome. Those broader classifications and final 2026 form details remain non-usable holds rather than assumptions.

## Scope and who this is for

For a foreign national living or working in California (H-1B, L-1, F-1, J-1, O-1, a green card holder in the year of arrival, or someone abroad with California income) and the adviser preparing their California return after the federal one.

Out of scope, and where it lives:

- The federal side: who is a nonresident alien, the dual-status year, Schedule NEC and the federal resident election: `us-form-1040-nr-nonresident-return`; day counts and the substantial presence test: `us-tax-residency`.
- The Form 540NR line method (Schedule CA (540NR) columns A to E, lines 31 to 39) and California residency for movers in general: `ca-residency-leaving-california`.
- The full-year resident Form 540: `ca-540-individual-return`. The 2026 brackets and credits: `ca-income-tax`.
- Wages, SDI and withholding: `ca-salary-tax-employee` and `ca-payroll`.
- Withholding on California-source payments to nonresident partners and others (Form 592): `ca-partnership-return-565-568`.

## Ask the client first

1. **Federal status for 2026:** nonresident alien all year (Form 1040-NR), resident alien all year (Form 1040), or dual-status (and which form is the return)? Did a married client make the federal election to treat a nonresident spouse as a resident?
2. **California dates:** when did you arrive in California, why (job, study, research), for how long, and with whom? Was there a home abroad you kept? The California residence date is a separate fact from the federal residency start date.
3. **All income for the whole year, from every country:** wages before arrival, rent from property abroad, foreign interest, dividends and gains.
4. **Treaty claims:** did the federal return exclude any income under a tax treaty (teacher, researcher or student articles, for example)? Which treaty and article?
5. **Identification:** SSN or ITIN? If neither, is the only California income from a business that offers a group return?
6. **Where were you on April 15, 2027?** Inside or outside the USA.

## The method, step by step

### Rates, bands and thresholds

| Item | Rule or figure | Source |
|---|---|---|
| Who is a California resident | Present in California for other than a temporary or transitory purpose, or domiciled in California and outside it for a temporary or transitory purpose; decided on facts and circumstances; the FTB test does not refer to federal alien status or visa type | [FTB Pub. 1031 (2025), sections E to H](https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf) |
| Presumption of residence | A person who spends more than nine months of the year in California is presumed a California resident; the presumption and how it is rebutted live in `ca-residency-leaving-california` | [FTB Pub. 1031 (2025), section H](https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf) |
| Students | Nonresidents coming to California to attend a California school do not automatically become residents; facts and circumstances decide | [FTB Pub. 1031 (2025), section E](https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf) |
| Income base | Adjusted gross income from all sources. "California does not have special rules limiting total AGI from all sources to U.S. source or effectively connected income of nonresident aliens" | [2025 Form 540NR booklet, Schedule CA (540NR) Part II instructions](https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf) |
| Foreign income of a nonresident alien | Foreign-source income: Schedule CA line 8z, column C; foreign-source losses: line 8z, column B | [FTB Pub. 1001 (2025)](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf); [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Tax treaties | Income a treaty exempts federally is taxable for California unless the treaty specifically excludes it for state purposes; treaty-excluded wages go back on line 1a to 1h, column C; a treaty exemption claimed on federal Schedule 1, line 8z goes on line 8z, column C as a positive number | [FTB Pub. 1001 (2025)](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf); [FTB Pub. 1031 (2025), section K](https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf) |
| Filing status after a federal 1040-NR | Not head of household or married/RDP filing jointly; use single, married/RDP filing separately or qualifying surviving spouse/RDP | [2025 Form 540NR booklet, filing status](https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf) |
| Joint return with a nonresident alien spouse | Where a nonresident alien is married to a U.S. citizen or resident, allowed if both spouses elect to treat the nonresident alien spouse as a resident for tax purposes | [2025 Form 540NR booklet, filing status](https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf) |
| Head of household | Published 540NR instructions bar it after an actual federal 1040-NR. Wider Form 540/dual-status eligibility is not proved here and is non-usable pending its governing conditions | [2025 Form 540 booklet, head of household requirements](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| ITIN | Entered in the SSN box; an ITIN always starts with 9 | [2025 Form 540NR booklet](https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf) |
| Group return | Use the complete conditional group screen in Step 4: full-year California nonresident, eligible individual and source/entity profile, annual election and authorization, 12.3%, no NRA deductions or credits other than withholding, and the additional 1% group-income rule where applicable. No-ID status alone does not qualify a person | [FTB Pub. 1067 (2025)](https://www.ftb.ca.gov/forms/2025/2025-1067-publication.pdf); [2025 Form 540NR booklet](https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf) |
| Outside the USA on April 15 | Published 2025-return rule gives 15 June 2026 file/pay and 15 December 2026 file-only extension, interest from the original due date and the prescribed annotation. Original 2027 extrapolation is retained as history below; actual 2026-return/2027 special-date entitlement is non-usable here | [Form FTB 3519 (2025)](https://www.ftb.ca.gov/forms/2025/2025-3519.pdf) |
| 2026 rates and credits | Schedule X: 9.3% band from $75,197, tax $3,310.88 at the start of it; exemption credit $158 (single); taxable income over $100,000 uses the schedules, not the tax table | [FTB 2026 Tax Rate Schedules](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf); [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html); all brackets in `ca-income-tax` |

### Step 1: settle California status separately from federal status

Work out federal status first (`us-tax-residency`), then California status from the Pub. 1031 facts: why the person came, how long they plan to stay, where the family and home are, and what ties remain abroad. Compare objective ties; neither a visa nor a federal election establishes a California residence date. Presence for more than nine months **in the aggregate** raises a rebuttable presumption; exact nine months is not that statutory trigger, and absence of the presumption is not proof of nonresidence. Four conditional combinations follow.

| Federal status | California status | California return |
|---|---|---|
| Nonresident alien all year (1040-NR) | Not a resident, but California-source income (wages for work in California) | Form 540NR, nonresident |
| Nonresident alien all year (1040-NR) | Resident all year (for example a researcher settled here with family) | Form 540 on worldwide income |
| Dual-status | Part-year residence only if the independent California facts establish an actual change during the year; arrival or federal dual status alone does not establish it | Form 540NR if that status and a filing requirement are established |
| Resident alien all year (1040) | Resident all year | Form 540, as for any resident |

### Step 2: rebuild income from all sources

Start from the federal return the person filed: Form 1040, or Form 1040-NR (the 540NR booklet tells filers to use the federal return they filed, including the 1040-NR). **Separate California return after a joint federal return:** when either published joint-federal/separate-California exception in Step 4 applies, enter in column A the amounts you would have reported on a **separate federal return**, and **attach a statement showing how the income and expenses were split between you and your spouse/RDP**. The joint federal totals are not the separate California starting amounts. Then, on Schedule CA (540) or Schedule CA (540NR):

1. **Add foreign-source income** the federal return left out (foreign wages before arrival, rent from a home abroad, foreign interest and gains) on line 8z, column C; foreign-source losses on line 8z, column B.
2. **Add back treaty-excluded income** unless the treaty specifically excludes it for state purposes. The original 3 December reading of Pub. 1031 records a Chinese researcher example with $15,000 of federally exempt teaching/research wages; that historical illustration is retained, but is not a fresh read of the U.S.-China treaty or proof of the actual taxpayer’s article, time limit or state coverage. Pub. 1001 supplies the general state-scope gateway. A wage addback uses the applicable wage line/column C; a federal Schedule 1 line 8z treaty exemption is a positive line 8z column C addition unless specifically California-exempt. Do not duplicate an amount already included.
3. **U.S.-source income that is not effectively connected** (reported federally on Schedule NEC, outside federal AGI) is still part of AGI from all sources for California, which does not limit AGI to U.S.-source or effectively connected income. Add it in column C; the FTB tells a nonresident alien to use columns B and C to include income from all sources, "even if you were not required to report it on your federal tax return".
4. **Make the ordinary California adjustments** applicable to the actual income and deduction (HSA, state tax refunds and the rest: `ca-540-individual-return`). In column B/C, a difference in tax law is required: do not subtract income merely because it was earned before California residence or outside California. Resident-period/California-source allocation is a separate column E step. No foreign tax credit, foreign-earned-income exclusion, community-property split or special foreign-plan result is awarded from a gross-income addback.

### Step 3: compute the tax

- **Full-year resident:** Form 540 on taxable income from all sources, at the 2026 rates (`ca-income-tax`).
- **Part-year or nonresident:** Form 540NR. Column D is the all-sources total (as if resident all year); column E holds income received while a resident plus California-source income while a nonresident. Tax on total taxable income sets the rate (line 36, four decimals), which applies to California taxable income (line 35). The ordinary published deduction percentage starts from California AGI over total AGI in Schedule CA (540NR) Part IV; actual special adjustments, deduction limitations and the operative worksheet must be established before applying it. Exemption proration is line 35 over line 19, **capped at 1.0000**, with dependency/AGI limits and credits excluded from that percentage considered separately. Line detail: `ca-residency-leaving-california`.
- **Deductions:** itemized deductions under California law follow the Schedule CA rules. Whether the California standard deduction is available to a federal nonresident alien is not settled in the sources read (see "Not yet confirmed" below); the cases here use itemized deductions for that reason.

### Step 4: filing status and identification

- **Actual federal return and election first.** The 2025 540NR instructions generally require the federal filing status. After an actual 1040-NR, use single, married/RDP filing separately or qualifying surviving spouse/RDP, whichever is legally applicable: not head of household or joint. Separately, a nonresident alien married to a U.S. citizen or resident may file jointly when both spouses/RDPs elect to treat the alien spouse/RDP as resident for tax purposes. An intended election or a federal dual-status label is not an implemented election or a California residence determination. RDP and no-federal-return branches have their own published rules; an actual qualifying status must be established.
- **Separate-return exception.** After a joint federal return, the published exception allows separate California returns when either spouse was an active U.S. Armed Forces/auxiliary member during the year, or a full-year nonresident with no California-source income. California-source community income can give both spouses California income and defeat the latter exception. Actual community-property classification/allocation remains held; do not assume the spouse abroad has none. Apply the separate-federal column A reconstruction and attach the income/expense-split statement described in Step 2.
- **Wider head of household.** The original Form 540 statement about being a nonresident alien at any time is historical source history. Its complete operative conditions are not retained in the admitted proof here. A Form 540 or dual-status head-of-household award is **non-usable** pending that legal determination; the narrower actual-1040-NR bar above is proved.
- **Issued identifier.** If the IRS issued an ITIN because the alien has no SSN, enter it in the SSN field. An ITIN is nine digits and starts with 9; that pattern does not establish issuance, eligibility or an application procedure. No personal identifier is requested or supplied here.

**Group-return screen: distinct from California residence and federal filing status.** Pub. 1067’s published 2025 terms require a qualified individual who is a **full-year California nonresident**, not a part-year or full-year California resident. The ordinary individual category includes the individual grantor of the specified disregarded grantor trust, not an ordinary entity, estate or separately taxable trust. Income from the participating business entity/corporation must be the individual’s only California-source income, **unless the other income is reported on another group return**. Other California-source losses alone do not disqualify an individual. Tiered entities cannot combine every entity and underlying individual into one group; each eligible tier files separately. The special NRA compensation/no-ID profile must be established independently rather than treating every federal NRA or foreign investor as eligible.

For taxable years beginning on or after 1 January 2021, the publication describes an electing NRA receiving California-source income from a taxpayer and an authorized business-entity agent reporting California service compensation. An NRA not eligible for, or not issued, an SSN/ITIN can be included or file individually without obtaining one under this published route. It does **not** make every resident alien, part-year resident, wage earner or unclassified foreign payment eligible. Unproved statutory population, sourcing or authorization facts remain a non-usable hold.

Before filing, each individual decides annually whether to participate. The entity makes its annual election by attaching completed, signed FTB 3864; its authorized general partner, member-manager, corporate officer or attorney-in-fact signs, and it maintains each individual’s authorizing power of attorney. The group is calendar-year; fiscal-entity allocation and the final current-year form/filing instructions must be established, not inferred from a 2025 field. Once filed, the election is irrevocable for that year: the group cannot add/remove an individual by amendment and the included individual cannot substitute a separate return. **Exception:** if later found ineligible, the individual must file separately reporting all California-source income.

For the qualifying **NRA** profile, the published terms impose 12.3% on California-source income, **no deductions and no credits other than withholding**. Do not import the partner/member deferred-compensation exception or activity credits from another group population. If total California taxable income is **more than $1 million**, the additional 1% applies to **entire California taxable income reported in the group**, not just the excess; aggregate income across multiple group returns for that threshold. The entity must determine the individual’s total and report/pay the applicable group tax. The ordinary individual-return excess-only 1% method is different. Actual amounts, withholding/payment credit, current-year permission and compliance are not awarded by this screen. Other group estimates, apportionment, fiscal periods, representation and notices remain separately governed.

## Boundary and exception table

| Situation | Rule | Source |
|---|---|---|
| Federal resident under the substantial presence test, but in California only briefly for a temporary purpose | Can be a California nonresident; tax only California-source income on Form 540NR | [FTB Pub. 1031](https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf) |
| F-1 or J-1 "exempt individual" filing 1040-NR for years, living in California | Facts and circumstances decide (the FTB test does not refer to visa type), and more than nine months in California raises the presumption of residence | [FTB Pub. 1031, sections E and H](https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf) |
| Resident of a foreign country working in California, no federal filing requirement | May still have a California filing requirement | [FTB Pub. 1031, section K](https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf) |
| Treaty that specifically excludes the income for state purposes | The income may be excluded for California too; read the treaty text, because a treaty limited to federal income taxes does not apply to California | [FTB Pub. 1001](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf) |
| Federal joint return with a spouse who was a California nonresident all year with no California-source income | May file separate California returns | [2025 Form 540NR booklet](https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf) |
| Alimony a nonresident alien received or paid and left off the federal return: agreement executed after 31 December 2018 through 31 December 2025, or executed on/before 31 December 2018 and modified after that date through 31 December 2025 with express application of the amendments | Received: include the omitted amount (published Schedule CA (540NR), Part II, Section B, line 2a, column C); paid: deduct the omitted qualifying amount on line 19a, column C. Actual qualifying payment/agreement/modification must be established | [FTB Pub. 1001](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf) |

**Post-2025 alimony agreement boundary.** Pub. 1001’s 2025 “What’s New” separately provides that, for taxable years beginning on/after 1 January 2025, payments under an agreement executed **after 31 December 2025**, or an agreement executed on/before that date and modified after it with express application of the amendments, are not included by the recipient or deducted by the payer; no federal/California adjustment is needed for that type. Do not extend the earlier-window NRA deduction/inclusion rule into this branch. Classification of an actual agreement, payment or later legal change remains required.

### Red flags to raise with the client

- A treaty-exempt wage line on the federal return with nothing added back on Schedule CA.
- A dual-status year where the California return reports only income after arrival in column D (column D must hold the whole year from all sources).
- A spouse abroad: community property may split income between spouses and change both returns (refer below).

## Worked cases

**Preserved original cases and output history: conditional mechanics, not filing results.** Both complete original cases and their machine blocks below are retained without changing inputs or expected outputs. The arithmetic is independently checked once in this backfill. The original federal-status conclusions, California arrival date, U.S.-China treaty statement and actual deduction/credit eligibility are not newly proved by those calculations. Priya’s actual California residence start requires its independent facts; Wei’s actual treaty scope/time limit and residence rebuttal require their legal/factual determinations. Final 2026 form/worksheet applicability is not verified here. Until those dependencies are established, neither final tax is a usable assessment or filing instruction. No missing premise is invented to preserve an output.

Both cases use 2026 Schedule X and the $158 single exemption credit; line numbers follow the 2025 forms. Both clients itemize, because whether a federal nonresident alien may take the California standard deduction is not confirmed; the itemized figures are given as facts. Their $6,000 of itemized deductions is more than the 2026 single standard deduction of $5,900, so the results are the same whatever the answer on the standard deduction. Federal tax is left out.

### Case 1: dual-status first year, H-1B arrival on June 1 (computation)

Priya, single, worked in India until May 2026 and earned the equivalent of $50,000 there. She moved to San Jose on June 1, 2026, her first day in the United States, for a multi-year H-1B job and earned $70,000 of California wages from June to December. Federally, 214 days in 2026 meet the substantial presence test, so she is a dual-status alien, resident from June 1 (`us-tax-residency`). For California she became a resident on arrival, because she came to stay indefinitely for the job. She has $6,000 of California itemized deductions.

- **Return:** Form 540NR, part-year resident, single.
- **Column D (all sources, as if resident all year):** $50,000 Indian salary (added on line 8z, column C) plus $70,000 = $120,000. Total taxable income (line 19): $120,000 minus $6,000 = $114,000.
- **Column E (while resident plus California source while nonresident):** $70,000. The Indian salary was earned while a nonresident, for work outside California, so it stays out.
- **Tax on total taxable income (line 31):** $3,310.88 plus 9.3% of ($114,000 minus $75,197) = $6,919.56, entered as $6,920.
- **California tax rate (line 36):** $6,920 / $114,000 = 0.0607.
- **Deduction percentage:** $70,000 / $120,000 = 0.5833; California deductions $6,000 x 0.5833 = $3,499.80; California taxable income (line 35) $70,000 minus $3,499.80 = $66,500.
- **Tax before credits (line 37):** $66,500 x 0.0607 = $4,036.55, entered as $4,037.
- **Exemption credit:** percentage $66,500 / $114,000 = 0.5833; $158 x 0.5833 = $92.16, entered as $92 (line 39).
- **California tax:** $4,037 minus $92 = **$3,945**. The Indian salary is not taxed, but it sets the rate (6.07%) that applies to her California income.

```oa-check
name: CA 2026 dual-status part-year resident, Form 540NR, single
inputs:
  foreign_salary_before_arrival: 50000
  ca_wages_after_arrival: 70000
  itemized_deductions: 6000
  exemption_credit: 158
steps:
  - total_agi: foreign_salary_before_arrival + ca_wages_after_arrival
  - total_taxable_income: total_agi - itemized_deductions
  - line_31_tax: round(round(3310.88 + (total_taxable_income - 75197) * 0.093, 2), 0)
  - ca_tax_rate: round(line_31_tax / total_taxable_income * 10000) / 10000
  - deduction_pct: round(ca_wages_after_arrival / total_agi * 10000) / 10000
  - ca_deductions: round(itemized_deductions * deduction_pct, 2)
  - ca_taxable_income: round(ca_wages_after_arrival - ca_deductions, 0)
  - line_37_tax: round(ca_taxable_income * ca_tax_rate, 0)
  - exemption_pct: round(ca_taxable_income / total_taxable_income * 10000) / 10000
  - prorated_credit: round(exemption_credit * exemption_pct, 2)
  - ca_tax: round(line_37_tax - prorated_credit, 0)
expected:
  total_agi: 120000
  total_taxable_income: 114000
  line_31_tax: 6920
  ca_tax_rate: 0.0607
  deduction_pct: 0.5833
  ca_deductions: 3499.8
  ca_taxable_income: 66500
  line_37_tax: 4037
  exemption_pct: 0.5833
  prorated_credit: 92.16
  ca_tax: 3945
```

### Case 2: visiting researcher on a treaty, California resident or not? (decision)

Wei, single, a researcher from China, came to a California university as a J-1 researcher in September 2025; as an exempt teacher or trainee in 2025 and 2026 he files federal Form 1040-NR for 2026 (`us-tax-residency`). In 2026 the university paid him $110,000, excluded on his federal return under the U.S.-China treaty (the federal claim is taken as given here). He also nets $30,000 of rent from an apartment in Shanghai. He has $6,000 of California itemized deductions. The wages are taxable by California either way: the treaty covers only federal taxes, and wages for work in California are California-source (Pub. 1031). The open question is his California residence. He was in California for all of 2026, more than nine months, so Pub. 1031 presumes him a resident; the nonresident branch below applies only if his facts rebut that presumption (rebuttal: `ca-residency-leaving-california`).

- **If he is not a California resident (Form 540NR, single):** column D $140,000 (wages added back on line 1a, column C; rent on line 8z, column C), total taxable income $134,000, line 31 tax $3,310.88 plus 9.3% of $58,803 = $8,779.56, entered as $8,780, rate 0.0655. Column E holds only the $110,000 of California wages; the Shanghai rent is not California-source. Deduction percentage 0.7857, California deductions $4,714.20, California taxable income $105,286, tax $6,896, less the prorated credit $124.14, entered as $124, = **$6,772**.
- **If he is a California resident (Form 540, single):** taxable income from all sources $134,000, tax $8,780 less $158 = **$8,622**.
- **What decides it:** residence brings the Shanghai rent into the California base. The difference is **$1,850**. Filing status is single either way: on Form 540NR because he filed a federal 1040-NR, and on Form 540 because California filing status usually follows the federal return. Residence is decided on the Pub. 1031 facts and the nine-month presumption, not on the visa or the federal return.

```oa-check
name: CA 2026 federal nonresident alien researcher, treaty wages, nonresident vs resident
inputs:
  ca_wages_treaty_exempt_federally: 110000
  foreign_rent: 30000
  itemized_deductions: 6000
  exemption_credit: 158
steps:
  - total_agi: ca_wages_treaty_exempt_federally + foreign_rent
  - total_taxable_income: total_agi - itemized_deductions
  - line_31_tax: round(round(3310.88 + (total_taxable_income - 75197) * 0.093, 2), 0)
  - ca_tax_rate: round(line_31_tax / total_taxable_income * 10000) / 10000
  - deduction_pct: round(ca_wages_treaty_exempt_federally / total_agi * 10000) / 10000
  - ca_deductions: round(itemized_deductions * deduction_pct, 2)
  - ca_taxable_income: round(ca_wages_treaty_exempt_federally - ca_deductions, 0)
  - line_37_tax: round(ca_taxable_income * ca_tax_rate, 0)
  - exemption_pct: round(ca_taxable_income / total_taxable_income * 10000) / 10000
  - prorated_credit: round(exemption_credit * exemption_pct, 2)
  - tax_if_nonresident: round(line_37_tax - prorated_credit, 0)
  - tax_if_resident: line_31_tax - exemption_credit
  - extra_tax_if_resident: tax_if_resident - tax_if_nonresident
expected:
  total_agi: 140000
  total_taxable_income: 134000
  line_31_tax: 8780
  ca_tax_rate: 0.0655
  deduction_pct: 0.7857
  ca_deductions: 4714.2
  ca_taxable_income: 105286
  line_37_tax: 6896
  exemption_pct: 0.7857
  prorated_credit: 124.14
  tax_if_nonresident: 6772
  tax_if_resident: 8622
  extra_tax_if_resident: 1850
```

## When to refuse or refer

- The California standard deduction for a federal nonresident alien who does not itemize: its legal eligibility is not confirmed, and section 17073.5’s recorded bot challenge remains stopped; no claim may be made from an assumed standard deduction. Wider Form 540/dual-status head-of-household conditions also remain a non-usable legal hold.
- A married client with a spouse abroad, or community property in either country: the split of community income changes both returns (FTB Pub. 1031, section M).
- A treaty whose text may cover state taxes, or a treaty tie-breaker claim: read the treaty itself.
- Foreign tax paid on the same income: the original Pub. 1031 history states no California foreign-tax credit or foreign-earned-income exclusion and distinguishes the other-state credit (section O). Those statements do not prove an actual foreign-tax credit, deduction, exclusion, special tax classification or all statutory exceptions here. Keep such an outcome non-usable until its governing conditions are proved; no automatic credit is netted against these cases.
- Equity compensation vesting across the move, foreign pensions and retirement plans (for example a Canadian RRSP, which Pub. 1001 treats separately), and foreign trusts.
- Expatriation, exit tax and FBAR: federal (`us-expatriation-exit-tax`, `us-fbar-fatca-reporting`).

## Filing and payment

1. **Federal first:** file Form 1040, 1040-NR or the dual-status return (`us-form-1040-nr-nonresident-return`); the California return starts from it.
2. **Ordinary calendar-year route:** completed statutory/CA540 proof supports 15 April 2027 file/pay and the automatic 15 October 2027 filing extension, which does not extend payment (`ca-deadlines-penalties-interest`). A federal 1040-NR label does not itself prove a different California date. This is not a claim that outside-USA is the only possible exception; disaster, military, other special or changed-date rules require their own applicability.
3. **Outside-USA route: current-year hold:** the complete admitted FTB page actually describes taxpayers living or traveling outside the U.S. on **15 April 2026**, filing/paying by **15 June 2026**, automatic filing-only extension to **15 December 2026**, interest from the original due date, and “Outside the USA on April 15, 2026” written at the top in red ink. It is a 2025-return rule. Original 3 December history extrapolated 15 April/15 June/15 December **2027** from that pattern; that extrapolation is preserved here as **non-usable history**, not verified 2026-return entitlement. Do not use the later 2027 date or annotation without the actual governing current-year rule. No new request of the stopped personal-due-dates or extension documents was made.
4. **Attach the federal return** where the California instructions require it, and the ITIN in the SSN box.
5. **Group return option:** apply the complete Step 4 population, all-income, election, power-of-attorney and calendar-year conditions first. Apply the NRA-specific deductions/credits and 12.3%/additional-1% methods only to the independently qualifying profile. A signed intention is not a filed election, authorized current-year filing or payment receipt.

## Completion checklist

- [ ] Federal status for 2026 and the federal residency start date recorded
- [ ] California residence decided on the Pub. 1031 facts, with the California arrival or departure date
- [ ] Form 540 or 540NR chosen from the status grid
- [ ] Foreign-source income added on line 8z, column C; treaty-excluded income added back unless the treaty specifically excludes it for state purposes
- [ ] Column D holds the whole year from all sources; column E only resident-period and California-source income
- [ ] Actual federal return/election and appropriate California filing status established; narrower 1040-NR bar distinguished from the unproved wider Form 540/dual-status head-of-household branch
- [ ] Deductions settled (itemized, or the standard deduction question referred)
- [ ] Ordinary 15 April 2027 obligation distinguished from any independently proved special date; original 2027 outside-USA extrapolation not used as a filing/payment entitlement

## Sources

| Source | URL | Read on |
|---|---|---|
| FTB, 2025 Form 540NR booklet. Read for "Before You Begin" (complete the federal Form 1040, 1040-SR or 1040-NR first), filing status (1040-NR filers may not use head of household or married/RDP filing jointly; joint return if both elect to treat the nonresident alien spouse as a resident; separate returns where a spouse was a nonresident all year with no California-source income), the ITIN in the SSN box, the nonresident alien group return, the Schedule CA (540NR) Part II note that California has no rules limiting AGI to U.S.-source or effectively connected income, the tax treaty and foreign income lines, and Part IV (deduction percentage) | https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf | 2026-12-03 |
| FTB, 2025 Form 540 booklet. Read for the head of household condition (not a nonresident alien at any time during the year), the Schedule CA (540) tax treaty line and the foreign income of nonresident aliens on line 8z | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-03 |
| FTB Pub. 1031 (2025), Guidelines for Determining Resident Status. Read for filing status (section D), residence, students and the safe harbor (section E), significance of residency (F), guidelines and temporary or transitory purpose with the nine-month presumption (G and H), residents of foreign countries with California income and the tax treaty example of a researcher from China (section K), domicile (section L), community income (section M), no foreign tax credit or foreign earned income exclusion, and the other state tax credit (section O) | https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf | 2026-12-03 |
| FTB Pub. 1001 (2025), Supplemental Guidelines to California Adjustments. Read for "Foreign income of nonresident aliens" (California requires AGI from all sources; line 8z, columns B and C), "Income exempted by U.S. tax treaties" (only if the treaty specifically excludes the income for state purposes) and alimony of nonresident aliens (agreements executed after 2018 and on or before 2025) | https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf | 2026-12-03 |
| FTB Pub. 1067 (2025), Guidelines for Filing a Group Form 540NR. Read for the nonresident alien group return, including members with no SSN or ITIN, the 12.3% rate, no individual deductions, the irrevocable election and the other-California-source exception | https://www.ftb.ca.gov/forms/2025/2025-1067-publication.pdf | 2026-12-03 |
| Form FTB 3519 (2025), Payment for Automatic Extension for Individuals. Read for "Taxpayers Residing or Traveling Outside the USA" (June 15, six-month extension to December 15, interest from April 15) | https://www.ftb.ca.gov/forms/2025/2025-3519.pdf | 2026-12-03 |
| FTB, 2026 California Tax Rate Schedules. Read for Schedule X (9.3% band from $75,197, $3,310.88) and the over-$100,000 rule | https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf | 2026-12-03 |
| FTB, Tax News October 2026, 2026 Indexing. Read for the 2026 exemption credit ($158 single) | https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html | 2026-12-03 |

| Additional or reused source | URL | Actual read date |
|---|---|---|
| Completed residency proof reuse: immutable private ca-residency-leaving-california.md, rows CADEP-02/03/06/12/22/24/26–30/47; actual prior CA writer native statutory/publication readings, not a new request | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17014 ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17016 ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17041 | 2026-11-27 |
| Bounded new 2025 540NR booklet read: ITIN, actual-1040-NR/election and separate-return conditions; B/C law differences and all-source reconciliation; only these assigned clauses, no containing Schedule CA (540) recovery | https://www.ftb.ca.gov/forms/2025/2025-540nr-booklet.pdf | 2026-12-11 |
| Bounded new Pub. 1001 read: foreign income/loss and treaty adjustment gateways, NRA alimony windows, complete post-2025 agreement/modification branch; edition remains 2025 | https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf | 2026-12-11 |
| Bounded new Pub. 1067 read: individual/full-year nonresident/source, election/POA/calendar-year conditions, special NRA/no-ID profile, no NRA deductions/credits except withholding, 12.3% and entire-group-income additional 1% | https://www.ftb.ca.gov/forms/2025/2025-1067-publication.pdf | 2026-12-11 |
| Completed deadline-writer context reused: outside-USA paragraph actually states 2025-return/2026 dates, interest and annotation, not the unverified 2027 special route | https://www.ftb.ca.gov/file/when-to-file/due-dates-personal.html | 2026-12-11 |

**Not yet confirmed: current-year forms, unresolved law and access history.** The original 3 December record said the 2026 Form 540, 540NR, publications and FTB 3519 were not then published; current availability is **not verified here**, and no 2026 form-field or outside-USA 2027 special-date certification is awarded. Line numbers above identify the published 2025 method. R&TC 17014 ordinary residence/temporary-absence conditions are now supported by the completed 27 November native donor proof, not a new statute request. The original R&TC 17073.5 bot-check record remains stopped; NRA standard-deduction eligibility is not settled. Complete wider Form 540/dual-status head-of-household law, federal status/election mechanics, actual U.S.-China treaty state scope and researcher time limit, special foreign/community-property/plan/credit rules, group statutory populations and actual 2026 filing procedures not proved by the bounded source contexts remain explicit non-usable holds. The original post-2025 alimony gap is narrowed by Pub. 1001’s complete agreement/modification branch, without deciding a client’s agreement.

The independently stopped 2025 Schedule CA (540) instructions and their containing Form 540 booklet pages 55–68 were not requested or recovered. The actual failed Schedule CA (540) unit is not treated as an automatic ban or successful read of the distinct Schedule CA (540NR) unit. The original Form 540 and Pub. 1031 source rows remain historical records, not blanket proof for unretained operative clauses. No denied, security-challenged or protected body, mirror, alternate format, consumer or browser retry was used in this backfill.

**Correction, 11 December 2026.** Restored the domicile/temporary-absence conjunction, removed automatic arrival-date and blanket filing-status inferences, separated all-source reconciliation from taxable-source allocation, supplied the complete bounded NRA group screen, and replaced unverified current-publication/outside-USA assertions with precise history and non-usable holds. Original case facts, output history, source history, human credit and protected reviewer fields are preserved.
