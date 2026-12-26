---
name: se-social-contributions
description: "Use for Swedish social contributions of the self-employed in 2026: egenavgifter of 28.97% on active business income of a sole trader or a partner in a handelsbolag, and their components; 10.21% for those born 1938-1958 or on full pension or sickness compensation; särskild löneskatt of 24.26% on passive business; the 25% schablonavdrag and its NE or N3A reconciliation; the 7.5% special deduction and the explicitly uncomputed regional-deduction boundary; waiting-period sickness rates; the 7% allmän pensionsavgift, its ceiling and tax credit; payment through F-skatt and settlement in the final tax decision; penalties and interest. Also lists the employer rates (31.42%, 10.21% from 67, youth reduction, växa refund) a sole trader with staff needs. Trigger on: egenavgifter, särskild löneskatt, schablonavdrag, allmän pensionsavgift, karensdagar, enskild firma avgifter. Out of scope: sweden-payroll, se-income-tax, se-employee-income-tax, se-cross-border."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/se-social-contributions"
  jurisdiction: "SE"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Sweden: self-employed social contributions (egenavgifter)

This Guide computes the social contributions a self-employed person in Sweden pays for income year 2026: egenavgifter and allmän löneavgift on active business income, särskild löneskatt on passive business income, and the allmän pensionsavgift on earned income. It also covers the provisional deduction in the return and the next-year reconciliation. Income tax on the same profit is in [se-income-tax](se-income-tax.md). Running payroll for staff is in [sweden-payroll](sweden-payroll.md). Residence and foreign coverage are in [se-cross-border](se-cross-border.md).

## Who this applies to

- **Sole traders (enskild näringsidkare) with active business.** A natural person pays egenavgifter on the surplus of a business in which they have worked to a not insignificant extent (Socialavgiftslag (2000:980), SAL, 3 kap. 1 and 3 §§). Work-dependent activity such as consulting or a trade is active even at low hours. Holding and managing assets needs its own test of how much the person works in it.
- **Partners in a Swedish handelsbolag or kommanditbolag.** Each partner pays on their own tax-adjusted share. The provisional deduction is computed for each partner separately (Inkomstskattelag (1999:1229), IL, 16 kap. 31 §).
- **Passive business.** A person or estate with a surplus of passive business in Sweden pays särskild löneskatt of 24.26% instead of egenavgifter (Lag (1990:659) om särskild löneskatt på vissa förvärvsinkomster, SLF, 2 §). Passive business is still business income, not capital income.
- **Estates.** An estate after a person who died in 2026 or earlier pays 24.26% särskild löneskatt instead of egenavgifter and allmän löneavgift on active business income (SLF 2 §; Skatteverket table for 2026). No egenavgift base is set for a person who died during the year (SAL 3 kap. 12 § third paragraph).
- **F-skatt holders paid like employees.** Pay for work from a payer who does not owe employer contributions because the worker holds F-skatt is liable to egenavgifter (SAL 3 kap. 8 §). It is reported on schedule T1, not added to business income.
- **Hobby income** is not business and takes a different return route.
- **Employer side.** If the sole trader employs staff, employer contributions on their pay are a separate payroll calculation, listed below for reference and set out in full in [sweden-payroll](sweden-payroll.md). None of the employer reliefs changes the owner's own rate.

F-skatt, FA-skatt and special A-skatt govern how tax is collected. The absence of F-skatt alone does not make business income free of contributions. With FA-skatt, keep employment withholding apart from business preliminary tax. A partner pays their own preliminary tax under the applicable personal decision; do not assume a sole-trader F-skatt registration or derive the payment solely from contributions.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Egenavgifter (SAL part) | 16.35% of the contribution base: sickness 3.64%, parental 2.00%, old-age pension 10.21%, survivor's pension 0.30%, labour market 0.10%, work injury 0.10% | 2026 | SAL 3 kap. 13 § (Lag 2025:1362); https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Allmän löneavgift on the egenavgift base | 12.62% (a tax, not an insurance charge) | 2026 | Lag (1994:1920) om allmän löneavgift 2-3 §§ (Lag 2025:1360); https://data.riksdagen.se/dokument/sfs-1994-1920.text |
| Full egenavgifter, active business, born 1959 or later, 7 waiting days | 28.97% (16.35% + 12.62%) | 2026 | SAL 3 kap. 13 §; Lag 1994:1920 3 §; https://www.skatteverket.se/egenavgifter; https://data.riksdagen.se/dokument/sfs-2000-980.text; https://data.riksdagen.se/dokument/sfs-1994-1920.text |
| Aged 67 at 1 January 2026 (born 1938-1958) | 10.21% old-age pension contribution only; no allmän löneavgift | 2026 | SAL 3 kap. 15 § (Lag 2022:889, in force 1 January 2026); Lag 1994:1920 2 § third paragraph; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Born 1959 or later with full old-age pension (income and premium pension) all of 2026, or full sickness or activity compensation for any part of 2026 | 10.21% | 2026 | SAL 3 kap. 16 §; Lag 1994:1920 2 §; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Born 1937 or earlier | 0% | 2026 | SAL transitional rules (2000:980) point 6; https://www.skatteverket.se/egenavgifter |
| Särskild löneskatt, passive business or estate | 24.26%, no age reduction | 2026 | SLF 2 §; https://data.riksdagen.se/dokument/sfs-1990-659.text |
| No egenavgifter or särskild löneskatt | Contribution base under SEK 1,000 | 2026 | SAL 3 kap. 14 §; SLF 2 § second paragraph; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Sickness rate by chosen waiting period, on income up to 10 price base amounts | 1 day 3.75%; 7 days 3.64%; 14 days 3.54%; 30 days 3.34%; 60 days 3.08%; 90 days 2.90%; 3.64% above 10 price base amounts | 2026 | SAL 3 kap. 17 §; https://www.skatteverket.se/egenavgifter |
| Computed 2026 ten-price-base-amount reference | SEK 59,200 × 10 = SEK 592,000; use the literal statutory/authority income gateway above | 2026 | https://www.skatteverket.se/egenavgifter; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Schablonavdrag (provisional deduction in the return) | Law: at most 25% of the base, at most 20% for passive business and estates. Skatteverket's 2026 active-business table: 25% born 1959 or later; 10% born 1938-1958 or on full pension or sickness compensation; 0% born 1937 or earlier | 2026 | IL 16 kap. 29-30 §§; https://www.skatteverket.se/egenavgifter |
| Special deduction (särskilt avdrag) | 7.5% of the business part of the base, at most SEK 15,000 a year; only if that part exceeds SEK 40,000; not if 67 at 1 January or paying only 10.21% under SAL 3 kap. 16 §; never below the 10.21% part | 2026 | Lag (2023:748) 3 § (Lag 2023:754, in force 1 January 2026); https://data.riksdagen.se/dokument/sfs-2023-748.text; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Regional deduction: separate uncomputed benefit | No regional eligibility, relief amount, allocation, combined-deduction result or claim execution is supplied here. All displayed own-contribution charges are before any regional deduction. | 2026 | Lag (2001:1170), including its incorporated EU conditions; https://data.riksdagen.se/dokument/sfs-2001-1170.text |
| Allmän pensionsavgift | 7% of earned income (employment and active business), each type rounded down to the nearest SEK 100 | 2026 | Lag (1994:1744) om allmän pensionsavgift 2-3 §§; https://data.riksdagen.se/dokument/sfs-1994-1744.text |
| Pension fee ceiling | Income above 8.07 income base amounts is ignored: SEK 673,038, so the fee is at most SEK 47,100; business income is cut first | 2026 | Lag 1994:1744 3 § third paragraph; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Pension fee floor: statutory fraction | No fee if earned income is under 42.3% of the applicable price base amount | 2026 | Lag 1994:1744 4 §; https://data.riksdagen.se/dokument/sfs-1994-1744.text |
| Computed 2026 pension-fee floor | SEK 59,200 × 42.3% = SEK 25,041.60; apply the statutory income-base rules | 2026 | https://data.riksdagen.se/dokument/sfs-1994-1744.text; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Tax credit for the pension fee | 100% of the fee, set against municipal and state income tax and property tax and fee; a self-employed person must have paid the fee in time | 2026 | IL 67 kap. 4 §; SFL 62 kap. 17 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text; https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Income base amount (inkomstbasbelopp) | SEK 83,400 | 2026 | Socialförsäkringsbalk (2010:110) 58 kap. 26-27 §§; Skatteverket belopp och procent 2026; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Price base amount (prisbasbelopp) | SEK 59,200 (higher amount SEK 60,500) | 2026 | Socialförsäkringsbalk 2 kap. 6-7 §§; Skatteverket belopp och procent 2026; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Employer contributions (staff of a sole trader) | 31.42% = 18.80% (sickness 3.55%, parental 2.00%, old-age pension 10.21%, survivor's 0.30%, labour market 2.64%, work injury 0.10%) + 12.62% allmän löneavgift | 2026 | SAL 2 kap. 26 §; Lag 1994:1920 1 and 3 §§; https://data.riksdagen.se/dokument/sfs-2000-980.text; https://data.riksdagen.se/dokument/sfs-1994-1920.text; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Employer: employee aged 67 at 1 January 2026 | 10.21%; 0% for employees born 1937 or earlier | 2026 | SAL 2 kap. 27 §; SAL transitional rules point 5; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Employer: youth reduction, age 18-22 at the start of each payment year (2026: born 2003-2007), pay from 1 April 2026 to 30 September 2027 | 20.81% on pay up to SEK 25,000 a calendar month; 31.42% above | 2026 | Lag (2026:100) 2 §; https://data.riksdagen.se/dokument/sfs-2026-100.text; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Employer: växa refund (first and second employee; qualifying sole traders included) | Ordinary new-hire rule: refund of all employer contributions except the 10.21% part, on pay up to SEK 35,000 a month, for the first 24 months; the grandfathered continuation and SEK 25,000 cap below qualify this reference; employment of at least three months and at least 20 hours a week; subject to the qualifying-business, group, worker-history, related-person and aid conditions; section 10 also bars reuse under this new law in another business, as well as the old växa rules and Lag 2021:423 | 2026 | Lag (2025:1334) 3, 7-8, 10 §§ and transition 3; https://data.riksdagen.se/dokument/sfs-2025-1334.text; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Employer: no contributions on small pay | Pay to one person under SEK 1,000 in the year | 2026 | SAL 2 kap. 14 §; https://data.riksdagen.se/dokument/sfs-2000-980.text |

For youth relief, test age 18 to under 23 at the beginning of each payment year; the 2027 cohort is not fixed by the 2026 birth-year list. Växa is an application-based refund after reporting, not an automatic reduction of all first hires. For the ordinary new-hire branch, employment must begin after 30 April 2024 and the business must meet the staffing-history test from 1 January 2024 or its later start. Transition 3 preserves an employer’s qualifying old-law entitlement held on 31 December 2025 for the same employee for the remaining consecutive period, up to 24 months in total across the old and new rules. For an employee hired before 1 May 2024, that continuation covers pay up to SEK 25,000 per calendar month. Check the exclusions, relevant de minimis rules and any earlier use in another business. Apply electronically for each calendar month within one year after that month. Actual worker and aid eligibility is not established by this reference table; use [sweden-payroll](sweden-payroll.md) before claiming it.

The 2026 components of egenavgifter changed from 2025 (parental 2.60% to 2.00%, survivor's 0.60% to 0.30%, work injury 0.20% to 0.10%, allmän löneavgift 11.62% to 12.62%), but the total stays 28.97%. From 1 January 2026 the age for the 10.21% rate is 67 at the start of the year, not 66. Someone born 1959 turns 67 during 2026 and remains on the full age-based route for that year, unless the separately stated full-pension or sickness/activity-compensation exception applies.

## The taxable base

**Start point.** The contribution base is the sum of the person's liable net incomes in the final tax decision, plus other liable net income computed as if earned by a Swedish resident (SAL 3 kap. 12 §). For a sole trader use the final liable surplus after the provisional deduction and all remaining applicable adjustments and exclusions; do not assume R42 minus R43 is always the final NE box R47. Start from the tax-adjusted business result, not revenue, withdrawals or the bank balance, and keep a bridge from the accounts through every tax adjustment.

**Excluded from the base.**
- Sickness and rehabilitation benefit (SAL 3 kap. 10 §). In N3A it goes in box 29.
- Business receipts on which the payer owes employer contributions (SAL 3 kap. 11 §). Deduct that income less its costs. Where costs cannot be matched, split them in proportion to the two kinds of receipts. Report the excluded income and costs at point 10.5 of Inkomstdeklaration 1.
- Pay for work under SEK 1,000 in the year from one payer, but only for income that is not business income (SAL 3 kap. 9 §).

**Grouping.** The individual's sole-trader activities are normally one business; independently carried-on activities outside the EEA form a separate business (IL 14 kap. 12 §). Partnership shares are handled separately. Classify the activity and reconcile the proper business before applying the loss rule.

**Losses.** A deficit in one business does not reduce a surplus in another business for contribution purposes (SAL 3 kap. 12 § second paragraph). A loss never produces negative contributions. Treat loss carry-forward in the income tax computation, not here.

**The SEK 1,000 floor.** If the final base is under SEK 1,000, no egenavgifter are due. At SEK 1,000 or more the whole base is charged (SAL 3 kap. 14 §). The same floor applies to särskild löneskatt.

**Schablonavdrag, the provisional deduction.** Egenavgifter are deductible in the business (IL 16 kap. 29 §), but the year's figure is not known until the final tax decision. So the return deducts an estimate:
1. NE box R40: add back last year's allowed schablonavdrag.
2. NE box R41: deduct the egenavgifter actually charged for last year (from last year's final tax notice).
3. NE box R42: surplus before this year's deduction.
4. NE box R43: this year's schablonavdrag. Its base is R42 less sickness benefit and less income counted as employment under SFB 59 kap. 8-13 §§, except income covered by the exceptions in 59 kap. 23 or 25 § (IL 16 kap. 30 §). Resolve that classification before using the deduction base. Use 25% at the full rate, 10% where only 10.21% is due, 20% for passive business.

The schablonavdrag is a return adjustment, not a bookkeeping expense. Keep the before-deduction base and the final base as two separate numbers. Do the reconciliation in the return for the year after the business stops too. If a reassessment changes a year's schablonavdrag, change its reversal in R40 of the next return. If a reassessment changes the charged egenavgifter, adjust R41 in the return for the year the decision was made.

**Partners (N3A schedule).** Use the agreed tax-adjusted share, not the partnership's whole profit. Box 25 adds back last year's deduction (box 28 last year). Box 26 deducts last year's charged egenavgifter. If the person has several businesses, split the single charged amount across them in proportion to last year's results; do not deduct it twice. Box 27 totals boxes 20 to 26; a surplus there supports this year's schablonavdrag in box 28. Box 30 goes to point 10.1 (active) or 10.3 (passive) of Inkomstdeklaration 1.

**Rate route.** For the 7-day route the gross charge is base × 28.97%. With another waiting period, split the sickness part at SEK 592,000 and add the other components (25.33% in total). Seven waiting days apply if no alternative was notified. An insured person with other gainful-work income who pays egenavgift can notify Försäkringskassan of a choice of 1, 14, 30, 60 or 90 days. Shortening requires notice equal to the reduction in waiting days; the notice rule also covers a change from the default seven days to one day. The change takes effect after that notice expires and cannot be applied to an illness that began before it took effect. Obtain the actual notification and effective dates rather than treating a request as an immediate change. This is the SFB 27 kap. 27 a and 29–31 §§ route, with the replacement 31 § effective from 1 January 2025 under SFS 2024:1269. [SFB](https://data.riksdagen.se/dokument/sfs-2010-110.text), [amendment and application](https://svenskforfattningssamling.se/sites/default/files/sfs/2024-12/SFS2024-1269.pdf).

**Special deduction (Lag 2023:748 3 §).** Deduct 7.5% of the business part of the base, at most SEK 15,000, from egenavgifter first, then allmän löneavgift. Conditions: the business part of the base is over SEK 40,000 (exactly SEK 40,000 gives nothing); the person was under 67 at 1 January; and they are not on the 10.21%-only route under SAL 3 kap. 16 §. The total may not fall below the 10.21% old-age pension part. Never for passive income. Skatteverket applies it automatically. There is no first-years-of-business condition.

**Regional deduction (Lag 2001:1170): not computed here.** The national Act provides a separate benefit, but its incorporated EU aid, sector and cumulation conditions are not established by this Guide. This Guide supplies neither eligibility nor a relief amount, partnership allocation, combined regional/special-deduction calculation or return-form claim instruction. Keep the establishment address, NACE code, other aid and related owner/staff claims for a separate complete assessment. The contribution results here are before any regional deduction; they do not establish that a person is ineligible. Establish the complete applicable regional method before claiming that benefit.

**Allmän pensionsavgift base.** Build this separately from the egenavgift base. For the ordinary current-law route, the fee is 7% of employment income and other gainful-work income under SFB 59 kap., where the person is liable to income tax on it. Active business is included, with the incorporated conditions in 59 kap. 15-21 §§; replacement benefits can also count, although excluded from egenavgifter. Apply the SFB chapter 59 category definitions and exclusions, including its per-source SEK 1,000 exclusions; do not assume every business receipt or benefit is pension-fee income. Passive business is not active business income. The fee does not apply below 42.3% of the price base amount or to the specified income-related sickness/activity compensation. For employment income, deduct work expenses net of reimbursement only to the extent they exceed SEK 5,000. Do not treat an egenavgift calculation as proof of this separate fee base. Round each income type down to the nearest SEK 100. Ignore total income above SEK 673,038, cutting business income first. Round the fee to the nearest SEK 100, with SEK 50 rounded down (Lag 1994:1744 3 §). Skatteverket sets the base in the final tax decision (SFL 56 kap. 3 § 5). Keep the separate pension-fee credit apart from the business-fee deduction. IL 2 kap. 26 § extends the egenavgift provisions to SLF 2 § and allmän löneavgift 2 §; that category rule does not turn the separate pension-fee credit into another business deduction. The pension-fee credit requires the owner's fee to be paid within the SFL 62 kap. 17 § period (IL 67 kap. 4 §). The credit cannot exceed the available municipal and state income tax plus property tax and fee, in the statutory credit order. People born 1937 or earlier have a preserved older pension-fee provision whose outcome is not established here: Check this point with one of our partner accountants. This separate fee question does not change the established zero egenavgift rate for that cohort.

## Deadlines and filing

| Step | Date for income year 2026 | Source |
|---|---|---|
| Preliminary tax decision (F-skatt or special A-skatt) for the year | By 20 January 2026 for an existing liability; if liability arises later, as soon as possible. Nothing is debited under SEK 2,400 | SFL 55 kap. 2 § |
| Default preliminary tax | 110% of the last final tax (105% if that final tax was below the originally debited preliminary tax), but not below the latest debited preliminary tax; a decision based on available information follows its own rules | SFL 55 kap. 3 § |
| Monthly F-skatt payments | Equal amounts from February 2026 to January 2027; due the 12th, but the 17th in January and August (12 August if the VAT taxable base, excluding intra-EU acquisitions and imports, is estimated above SEK 40 million) | SFL 62 kap. 4 § |
| New business deferral | First payment pushed back three months on request; not if the decision comes after the year ends, the business was taken over, the person already runs a business, or special reasons argue against it | SFL 62 kap. 7 § |
| Seasonal business | Payments only in the months the business runs, on request | SFL 62 kap. 6 § |
| Preliminary income declaration when final tax will exceed debited tax | Mandatory when the gap is significant (Skatteverket: about 30% and at least one price base amount) or the financial year changed without permission; within 14 days; not needed in the last month of the year. Can be filed until six months after the year ends | SFL 28 kap. 4-5 §§; Skatteverket preliminärskatt page |
| Extra payment to avoid cost interest on a shortfall above SEK 30,000 | On the tax account by 12 February 2027 | SFL 65 kap. 4 and 6 §§ |
| Inkomstdeklaration 1 with NE or N3A | Due 2 May 2027, a Sunday, so a return filed on Monday 3 May 2027 is on time | SFL 32 kap. 1 §; Lag (1930:173) om beräkning av lagstadgad tid 2 § |
| Final tax decision | Fixes egenavgifter, allmän löneavgift, särskild löneskatt and the allmän pensionsavgift base | SFL 56 kap. 3 § point 5 and 6 § points 2, 4, 6 |
| Payment of tax still owed | The first statutory due date after 90 days from the ordinary final tax decision; use the actual notice. Reassessments and separately decided charges can have a different 30-day rule | SFL 62 kap. 8 § |
| Pension fee counted as paid | Credited proportionally to preliminary tax paid. Later payments before the end of June in the second following year can count; if the fees were decided outside a final-tax decision, use payments before the end of the fourth month after the decision month instead. Fees unpaid within the applicable period are not taken | SFL 62 kap. 17 § |

A business declaration-helper may apply for an extension for an individual or estate; SFL 36 kap. 3 § requires it subject to the prior-mismanaged-extension exception, with a maximum of 15 June. This does not itself grant an extension or establish a future agent calendar. Ordinary special-reason extensions under 36 kap. 2 § normally stop at 31 May, except for exceptional reasons. Use the actual extension decision.

Pay what the preliminary tax decision says, not an amount derived from the estimated egenavgifter alone: the decision also covers income tax. Keep paying under the current decision until a new one arrives.

## Penalties and interest

For both late-return fees and incorrect-information surcharges, Skatteverket must grant full or partial relief if charging the full special fee would be unfair (SFL 51 kap. 1 §). This general relief is separate from each charge’s specific exceptions.

- **Late return (förseningsavgift).** SEK 1,250 for an individual's income return. A second fee is charged if the return is still missing three months after the due date, and a third after a further two months (SFL 48 kap. 1, 6-7 §§). An individual resident abroad or steadily staying abroad on the due date who files by 31 May has the statutory fee exception (48 kap. 3 §).
- **Incorrect information (skattetillägg).** 40% of the income tax that would have been lost (SFL 49 kap. 11 § with 56 kap. 3 § 1); 10% where the error is only one of timing (49 kap. 13 §). There is no skattetillägg on egenavgifter, on the self-employed allmän löneavgift or on the allmän pensionsavgift: SFL treats them as avgifter (2 kap. 2 §), and 49 kap. 3 § charges skattetillägg only on employer contributions under SAL 2 kap., the employer allmän löneavgift and the kommunal fastighetsavgift. There is none on särskild löneskatt on passive business either (49 kap. 2 §). Where a chargeable incorrect statement affects ordinary income tax, the 40% rule concerns that tax, not these owner contributions. It is not an automatic penalty on every adjustment: apply the definition of incorrect information, the matching-information, own-initiative-correction and insignificant-tax exceptions, and the full or partial unfairness relief (49 kap. 4-5, 10 §§; 51 kap. 1 §).
- **Cost interest (kostnadsränta).** The authority's rates read on 2 December 2026 are basränta 2.5% and high cost interest 17.5%, effective from 1 December 2024; they may change during the year. Ordinary final tax owed carries interest at the then-applicable basränta from 13 February 2027. On up to SEK 30,000 there is no interest from 13 February to 3 May 2027 (SFL 65 kap. 4 and 6 §§). Late payment after a due date carries basränta plus 15 points until the specified debt-enforcement registration, then basränta (65 kap. 13 §). Do not assume the current numerical rates remain unchanged in 2027. Cost interest is not deductible.
- **Unpaid pension fee.** A fee not paid in time is not taken out, but the tax credit is lost (IL 67 kap. 4 §; SFL 62 kap. 17 §).

## Cross-border points

- Egenavgifter are due on liable income from work in Sweden, and on work abroad only while the person is covered by Swedish social insurance under EU/EEA rules or a social security agreement (SAL 3 kap. 2 §). EU law and agreements override the Act (SAL 1 kap. 3 §).
- Tax residence alone does not decide coverage. Before charging Swedish rates for work outside Sweden, or before leaving income out, establish the applicable social-insurance system and obtain the relevant decision or certificate, including A1 where applicable, with its dates and covered activities. Keep foreign-covered income separate. Do not treat an unconfirmed claim of foreign coverage as an exemption.
- Where the person is covered in Sweden, income earned abroad still enters the base, computed as if earned by a Swedish resident (SAL 3 kap. 12 § point 2).
- An independent business carried on outside the EEA is passive for income-tax classification (IL 2 kap. 23 §). That classification alone does not establish an egenavgift exemption: Swedish-insured proprietors can owe egenavgifter on foreign business income. Apply the SAL coverage, actual-work and foreign-base rules separately. Särskild löneskatt under SLF 2 § reaches passive business "här i landet" (in Sweden) only; do not substitute that territorial exclusion for the social-insurance test.
- Residence, SINK and treaty points are in [se-cross-border](se-cross-border.md).

## Worked examples

These are conditional ordinary Swedish-coverage calculations using the stated rate route, with no additional base exclusions or fee-base adjustments. The supplied profit is not evidence that these eligibility conditions, timely payment or creditable tax have been established. Every contribution result shown is before any regional deduction, whose eligibility and amount this Guide does not determine.

**Example 1: ordinary sole trader.** Born 1985, active business, 7 waiting days, no other income, no regional relief. Surplus before this year's deduction (R42) SEK 400,000. Schablonavdrag 25% = SEK 100,000, so the contribution base (R47) is SEK 300,000. Gross egenavgifter 300,000 × 28.97% = SEK 86,910. The business base is above SEK 40,000, so the special deduction is the lower of 7.5% × 300,000 = SEK 22,500 and SEK 15,000: SEK 15,000. Egenavgifter are SEK 71,910, above the 10.21% floor of SEK 30,630. Allmän pensionsavgift 7% × 300,000 = SEK 21,000. A full credit requires timely payment and enough creditable tax; those conditions must be established separately. Next year R40 adds back 100,000 and R41 deducts 71,910, a net SEK 28,090 added to the 2027 result.

```oa-check
name: Sweden sole trader, R42 SEK 400,000, born 1985 (2026)
inputs:
  r42: 400000
steps:
  - schablon: r42 * 0.25
  - base: r42 - schablon
  - gross: base * 0.2897
  - relief: min(base * 0.075, 15000)
  - floor_pension: base * 0.1021
  - egenavgifter: max(gross - relief, floor_pension)
  - fee_income: min(floor(base / 100) * 100, 673038)
  - pension_fee: ceil(fee_income * 0.07 / 100 - 0.5) * 100
  - next_year_net_addback: schablon - egenavgifter
expected:
  base: 300000.00
  gross: 86910.00
  relief: 15000.00
  egenavgifter: 71910.00
  pension_fee: 21000.00
  next_year_net_addback: 28090.00
```

**Example 2: 30 waiting days and the pension fee ceiling.** Born 1980, active business, 30 waiting days chosen for the whole of 2026, no other income. R42 SEK 1,000,000. Schablonavdrag 25% = SEK 250,000; base SEK 750,000. Sickness part: 592,000 × 3.34% = SEK 19,772.80, plus (750,000 − 592,000) × 3.64% = SEK 5,751.20, total SEK 25,524. Other components 25.33% × 750,000 = SEK 189,975. Gross SEK 215,499. The special deduction is capped at SEK 15,000, giving SEK 200,499 before any separately established regional relief. The pension fee ignores income above 8.07 × 83,400 = SEK 673,038: 7% of that is SEK 47,112.66, rounded to SEK 47,100.

```oa-check
name: Sweden sole trader, 30 waiting days, R42 SEK 1,000,000 (2026)
inputs:
  r42: 1000000
  pbb: 59200
  ibb: 83400
steps:
  - base: r42 - r42 * 0.25
  - sick_limit: 10 * pbb
  - sickness: min(base, sick_limit) * 0.0334 + max(base - sick_limit, 0) * 0.0364
  - other: base * 0.2533
  - gross: sickness + other
  - egenavgifter: max(gross - min(base * 0.075, 15000), base * 0.1021)
  - ceiling: 8.07 * ibb
  - fee_income: min(floor(base / 100) * 100, ceiling)
  - pension_fee: ceil(fee_income * 0.07 / 100 - 0.5) * 100
expected:
  base: 750000.00
  sickness: 25524.00
  gross: 215499.00
  egenavgifter: 200499.00
  ceiling: 673038.00
  pension_fee: 47100.00
```

The worked amounts and the following boundary amounts are unrounded calculation illustrations; use the final assessment and any applicable rounding for the amount actually charged.

Boundary checks from the law: a base of SEK 999 gives no egenavgifter, and SEK 1,000 gives SEK 289.70. A base of exactly SEK 40,000 gets no special deduction (SEK 11,588 gross); at SEK 40,100 the deduction is SEK 3,007.50. A passive owner born 1956 with a base of SEK 100,000 pays SEK 24,260 särskild löneskatt, with no age rate and no special deduction. A person born 1958 with an active base of SEK 180,000 pays SEK 18,378 and gets no special deduction.


### Preserved earlier 2026 input checks

These retain the pre-revision facts and calculation outputs. They are conditional worksheets, not findings that a client meets the coverage, full-component, pension or relief tests. Unless specified, the ordinary active-business examples assume Swedish coverage, seven waiting days and no regional relief; figures are before assessment rounding.

| Earlier check and retained input | Conditional result |
|---|---|
| Born 1985; active; profit before provisional deduction SEK 200,000 | Deduction 50,000; base 150,000; gross 43,455; special deduction 11,250; combined charge 32,205 |
| Special-deduction boundary: bases 40,000 and 40,100 | At 40,000: gross 11,588, no deduction. At 40,100: gross 11,616.97, deduction 3,007.50, remainder 8,609.47 |
| Contribution boundary: bases 999 and 1,000 | No charge at 999; unrounded 289.70 at 1,000 |
| Born 1958; active; profit before deduction 200,000 | 10% provisional deduction 20,000; base 180,000; pension-only charge 18,378; no special deduction |
| Passive business in Sweden; profit before deduction 200,000 | 20% provisional deduction 40,000; base 160,000; särskild löneskatt 38,816 |
| Whole-year 30-day choice; established base 600,000 | Sickness 592,000 × 3.34% + 8,000 × 3.64% = 20,064; other components 151,980; gross 172,044; special deduction 15,000; remainder 157,044 before regional relief |
| Partnership: prior allowed deduction 50,000; allocated assessed charge 32,205 | Reverse 50,000, deduct 32,205: net upward adjustment 17,795. Allocate a multi-business charge before using this result |
| Passive owner born 1956; base 100,000 | Särskild löneskatt 24,260; no active-business age rate or special deduction |
| Sole-trader loss 30,000 plus a separate partnership surplus or salary | No negative contributions and no reduction of the separate partnership contribution base. Employment payroll remains separate |

## Ask the client first

1. Year of birth, and whether they had full old-age pension all of 2026 or full sickness or activity compensation at any time in 2026 (sets 28.97% or 10.21%, and the schablonavdrag).
2. Is each business active or passive, and is any income a handelsbolag share? (Sets egenavgifter or 24.26%, and NE or N3A.)
3. The chosen waiting period, notification date, expiry of any shortening notice and actual effective date; for an existing illness, when it began (changes the sickness rate up to SEK 592,000).
4. Last year's allowed schablonavdrag and the egenavgifter charged in last year's final tax notice (R40 and R41, or boxes 25 and 26).
5. Any receipts on which the payer paid employer contributions, any sickness benefit, any work abroad and its coverage certificate (all change the base).
6. A fixed establishment in the support area, its NACE code and other de minimis aid received; retain these for a separate regional-benefit assessment, which this Guide does not perform.

Working paper output: income year; classification and coverage evidence; base before and after the schablonavdrag; rate route and waiting period; R40/R41 or box 25/26 reconciliation; exclusions; gross components; each deduction computed here with its floor and cap; egenavgifter before the uncomputed regional benefit; allmän pensionsavgift and credit; preliminary tax and due dates; return due date; open items. Do not compute a Swedish charge while foreign coverage or benefit status is unresolved. If the tax-adjusted result cannot be reconciled, settle the income tax working paper first. Keep any regional eligibility, relief amount, allocation and claim execution as a separate uncomputed item, not a zero entitlement or a deduction awarded by this working paper.

## Sources

The source table preserves the earlier recorded dates. Selected statutory clauses and authority passages were read on 2 December 2026. The waiting-period clauses in SFB 27 kap. and the application of SFS 2024:1269 were read on 5 December 2026; the current statutory change/notice rules govern that branch. The regional benefit is not computed here, and the national-law reference does not establish its incorporated EU eligibility conditions.

| Source | URL | Earlier recorded read date |
|---|---|---|
| Socialavgiftslag (2000:980), 1 kap. 3 §, 2 kap. 14, 26-27 §§, 3 kap. 1-17 §§, transitional rules points 5-6 and 2025:1362 | https://data.riksdagen.se/dokument/sfs-2000-980.text | 2026-10-24 |
| Lag (1994:1920) om allmän löneavgift, 1-3 and 6 §§ | https://data.riksdagen.se/dokument/sfs-1994-1920.text | 2026-10-24 |
| Lag (1990:659) om särskild löneskatt på vissa förvärvsinkomster, 2 § | https://data.riksdagen.se/dokument/sfs-1990-659.text | 2026-10-24 |
| Lag (2023:748) om särskilt avdrag vid beräkning av egenavgifter och allmän löneavgift, 3 § and transitional rules 2023:754 | https://data.riksdagen.se/dokument/sfs-2023-748.text | 2026-10-24 |
| Lag (2001:1170) om särskilda avdrag i vissa fall vid avgiftsberäkningen, 2, 4, 5, 6, 6 a, 6 b §§ | https://data.riksdagen.se/dokument/sfs-2001-1170.text | 2026-10-24 |
| Lag (1994:1744) om allmän pensionsavgift, 2-5 §§ | https://data.riksdagen.se/dokument/sfs-1994-1744.text | 2026-10-24 |
| Socialförsäkringsbalk (2010:110): selected 59 kap. fee-income definitions/conditions; 27 kap. 27 a and 29–31 §§ waiting-period rules | https://data.riksdagen.se/dokument/sfs-2010-110.text | 2026-10-24 recorded; selected 59 kap. 2026-12-02; selected 27 kap. 2026-12-05 |
| SFS 2024:1269: replacement of SFB 27 kap. 31 § and complete commencement/transition; effective 1 January 2025 | https://svenskforfattningssamling.se/sites/default/files/sfs/2024-12/SFS2024-1269.pdf | 2026-12-05 |
| Inkomstskattelag (1999:1229), 16 kap. 29-31 §§, 67 kap. 4 § | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-10-24 |
| Skatteförfarandelag (2011:1244), 2 kap. 2 §, 28 kap. 4-5 §§, 32 kap. 1 §, 48 kap. 1-7 §§, 49 kap. 2-3, 11, 13 §§, 55 kap. 2-3 §§, 56 kap. 3, 6, 8 §§, 62 kap. 4-8, 17 §§, 65 kap. 3-6, 13 §§ | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-10-24 |
| Lag (2026:100) om tillfälligt sänkta arbetsgivaravgifter för unga, 2 § and transitional rules | https://data.riksdagen.se/dokument/sfs-2026-100.text | 2026-10-24 |
| Lag (2025:1334) om återbetalning av vissa avgifter till växa-företag, 3, 7-8, 10 §§ | https://data.riksdagen.se/dokument/sfs-2025-1334.text | 2026-10-24 |
| Skatteverket, Belopp och procent 2026: complete employer contribution table, birth-cohort paragraphs and temporary youth payment-period scope | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-12-05 employer/youth scope; earlier pension/PBB/IBB/PGI scopes remain dated 2026-12-02 |
| Skatteverket, egenavgifter och särskild löneskatt (applicable 2026 table, components, waiting periods, NE reconciliation and ordinary special deduction; regional eligibility and claim execution are not adopted here) | https://www.skatteverket.se/egenavgifter | 2026-10-24 |
| Skatteverket, belopp och procent inkomstår 2026 (income and price base amounts, pension fee max SEK 47,100, ceiling SEK 673,038) | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-10-24 |
| Skatteverket, fyll i N3A-bilagan (boxes 25-30) | https://www.skatteverket.se/foretag/inkomstdeklaration/deklarerasomdelagareihandelsbolag/fyllain3abilagan.4.2fb39afe18dabf1e4d251d9.html | 2026-10-24 |
| Skatteverket, preliminärskatt för företag och föreningar (significant difference, six-month limit) | https://www.skatteverket.se/foretag/skatterochavdrag/skattekontobetalaochfatillbaka/preliminarskattforforetagochforeningar.4.233f91f71260075abe8800010616.html | 2026-10-24 |
| Skatteverket, ränta på skattekontot (basränta 2.5%, high rate 17.5%) | https://www.skatteverket.se/rantapaskattekontot | 2026-10-24 |

Completed scoped reads, 2 December 2026: SAL 1 kap. 1-10 §§, 2 kap. 1-27 §§ and 3 kap. 1-17 §§ with the necessary age/component transitions; levy 1-3 and 6 §§; SLF 2-3 §§; special-deduction law 1-3 §§ and transitions; regional law 1-7 §§, the full annex and 2025:1338 transition; the complete applicable 2026 egenavgifter tables and waiting, provisional-deduction and reconciliation guidance; N3A boxes 25-30; the native preliminary-tax and classification passages; and matching complete IL, SFL, pension and SFB clauses supplied by the related Guides. The pension-fee base relies on SFL 56 kap. 3 §, not a newly read pension-law 5 §. The sickness-rate and 10% provisional-deduction figures are the authority's express 2026 guidance, not invented statutory percentages. Agent extension is the statutory maximum subject to decision, not a confirmed future filing calendar.

Classification guidance: https://www.skatteverket.se/foretag/drivaforetag/foretagsformer/enskildnaringsverksamhet/inkomstavnaringsverksamhet.4.361dc8c15312eff6fd2b612.html (selected passages read 2026-12-02). Statutory agent extensions: SFL 36 kap. 1-3 §§ (read 2026-12-02).

Not yet confirmed: the incorporated EU eligibility, sector and cumulation rules for a regional award, and the preserved older pension-fee provision for those born 1937 or earlier. The entire regional eligibility, amount, allocation, combined-deduction and claim-execution method is not supplied here; the ordinary contribution calculations do not award that benefit or establish ineligibility. For the separately scoped older pension-fee provision: Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `se-social-contributions` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/se-social-contributions. If neither is available, confirm every figure against the official source pages cited above before relying on it.
