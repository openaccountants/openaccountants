---
name: nl-30-percent-ruling
description: "Netherlands 30% ruling (expat scheme, expatregeling) for employees recruited or seconded from abroad, tax year 2026: who qualifies (150 km rule, PhD and returning-employee exceptions, the 2026 salary norms of EUR 48,013 and EUR 36,497), the 30% tax-free allowance for 2026 and the cut to 27% from 1 January 2027 written into the law, the transitional rule that keeps 30% for rulings applied by the last pay period of 2023, the WNT cap (EUR 262,000, so EUR 78,600 a year), the 4-month application window, the 5-year term and earlier-stay reductions, the annual choice against actual costs, penalties and interest, and the end of partial non-resident status after the 2026 return. Trigger on: \"Netherlands 30% ruling\", \"30 percent ruling\", \"30 procent regeling\", \"30%-regeling\", \"expat scheme\", \"expatregeling\", \"extraterritorial costs\", \"Holland expat tax ruling\", \"Netherlands inbound worker tax\", \"30% allowance Netherlands\", \"Dutch expat regime\", \"Netherlands tax ruling expatriate\", \"partial non-resident Netherlands\", \"tax-free allowance for expats\". Out of scope: general payroll (nl-payroll-tax), box 1 to 3 income tax (nl-income-tax), residence and treaties (nl-cross-border, nl-double-tax-relief), employees sent abroad from the Netherlands."
version: 1.4
jurisdiction: NL
tax_year: 2026
last_updated: 2026-12-08
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: cross-border
type: situation-rules
---

# Netherlands: the 30% ruling (expatregeling) for incoming employees

## Scope

This Guide covers the Dutch 30% ruling for employees who come to work in the Netherlands. Since 2025 the Belastingdienst calls it the **expatregeling** (Expat Scheme); before that it was the 30%-regeling. It covers: ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf))

- who qualifies: recruited or seconded from abroad, the 150-kilometre rule, and specific expertise shown through the salary norm;
- the salary norms for 2026, with the 2025 and 2024 figures and the higher norms announced for 2027;
- how much can be paid tax-free: up to 30% of the wage including the allowance through 2026, falling to 27% from 2027, with transitional rules ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf));
- the 2024 phased reduction (30%, 20%, 10%) and why it no longer applies ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf));
- the cap based on the WNT norm (the "Balkenende" cap);
- the application, the 4-month window, the length of the decision and when it ends;
- the end of the partial non-resident taxpayer option (partiële buitenlandse belastingplicht).

Tax year: 2026 (calendar year). Figures are for 2026 unless labelled with another year. The 2025 return section is retained for outstanding or amended returns; it does not extend a filing deadline.

It does not cover employees sent abroad from the Netherlands (a separate version of the scheme with its own day-count test, uitgezonden werknemers), the general payroll process (nl-payroll-tax for running payroll and the work-cost scheme), the employee's box 1 to 3 income tax (nl-income-tax) or residence and treaty questions for people who live abroad (nl-cross-border, nl-double-tax-relief).

**Legal basis.** The scheme lets an employer pay part of the wage of an incoming employee as a tax-free allowance for extraterritorial costs (the extra costs of a temporary stay outside the home country) without proof of the actual costs; the law calls this the bewijsregel. It sits in [Wet op de loonbelasting 1964 (Wet LB) art. 31a(2)(e) and (8)](https://wetten.overheid.nl/BWBR0002471/2026-01-01/0) and [Uitvoeringsbesluit loonbelasting 1965 (UB LB) art. 10e to 10ej](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0). The definition of an incoming employee (ingekomen werknemer) is UB LB art. 10e(2)(b); the salary norm is art. 10eb; the term is art. 10ec; the change-of-employer rules are art. 10ed and 10ej; earlier-stay reductions are art. 10ef to 10eh; the application and decision are art. 10ei.

Main sources: the [Handboek Loonheffingen 2026, section 19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf) (the Belastingdienst's employer manual, March 2026 version) and the Belastingdienst page [Can I apply for the Expat Scheme (30% facility)?](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility). The employer must designate the qualifying allowance as targeted-exempt final-levy wage in payroll and retain the joint decision and eligibility evidence.

The sources, with what was read on each, are in the Sources section at the end.

## Ask the client first

- **Employment.** Is the person employed by the Dutch employer (or by a foreign group company with the Dutch company running the payroll)? The scheme is only for employees ([Handboek §19.4.1](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)). Self-employed people do not qualify.
- **First working day in the Netherlands**, and where the person lived, month by month, in the 24 months before it (for the 150-kilometre rule).
- **Earlier periods in the Netherlands**: any work or stay in the Netherlands in the last 25 years, including study, PhD research and earlier 30% rulings. These shorten the 5-year term ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- **Expected taxable wage for each year**, not counting the tax-free allowance, and age (under 30 or not) with the highest degree and where it was obtained.
- **Whether the person is a scientific researcher** at a designated institution or a doctor in specialist training (no salary norm).
- **When the ruling was first applied** in payroll: by the last pay period of 2022, by the last pay period of 2023, during 2024, or from 2025. This decides the percentage from 2027, the salary norm, the cap and the partial non-resident option.
- **Existing decision (beschikking)**: its start and end dates, the date the application was filed, and whether the person changed employer during it (old employment end, new contract formation and new work start dates).
- **What the employer actually pays**: the agreed allowance, any reimbursement of actual costs, housing, school fees and moving costs.
- **For the income tax return**: whether the person lives in the Netherlands, has a fiscal partner who also has the ruling, and holds foreign investments or a substantial shareholding (for the partial non-resident question).

## The method, step by step

1. **Check that the person is an "incoming employee".** They must be recruited from another country, or seconded from another country, to work in the Netherlands for the employer ([Handboek §19.4.1](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf); [UB LB art. 10e(2)(b)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)). Residents of Aruba, Curaçao, Sint Maarten and the BES islands can also qualify. Someone who came to the Netherlands for another reason, for example to flee a war, is not an incoming employee ([Handboek §19.4.9](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
2. **Apply the 150-kilometre rule.** In the 24 months before the first working day in the Netherlands, the person must have lived **more than 16 months** at a distance of **more than 150 km** from the Dutch border (excluding the territorial sea and exclusive economic zone; distance as the crow flies, per the [Belastingdienst page](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility)). Exactly 16 months is not enough. People from Belgium and Luxembourg never meet it; people from northern France, large parts of Germany and a small part of the United Kingdom often do not. Two exceptions exist (returning earlier expats, [UB LB art. 10e(4)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0), and recent PhD graduates, [UB LB art. 10e(3)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)), set out in the boundary table below.
3. **Apply the expertise test (salary norm).** The person must have a specific expertise that is scarce or not available on the Dutch labour market ([UB LB art. 10eb](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)). This is shown by a taxable annual wage, **not counting the tax-free allowance**, that is **more than** the norm for the year (figures below). A lower norm applies to people under 30 with a Dutch academic master's degree or an equivalent foreign degree. Scientific researchers at designated institutions and doctors in specialist training have no salary norm. In rare sectors where almost everyone earns above the norm (the Handboek gives professional footballers as the example), the Belastingdienst can also test scarcity, looking at education, relevant experience (more than 2.5 years in a similar role counts) and pay in the home country.
4. **Apply for the decision (beschikking).** Employer and employee complete the application form "Verzoek Loonheffingen expatregeling" together. The Belastingdienst says it decides within 8 weeks. If the application is made **within 4 months** of the start of work, the decision applies from the first working day. If it is made later, there is no retroactive effect: in the Handboek example (work starts 1 February 2026, application 15 June 2026) the decision starts on 1 July 2026, and until then only proven actual extraterritorial costs can be reimbursed tax-free ([Handboek §19.4.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)). In the law: a late request takes effect from the first day of the month after the month of the request, and the 5-year term is reduced by the months lost ([UB LB art. 10ei(2) and 10eg](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)).
5. **Work out the term.** The decision runs for at most 5 years from the first working day (since 1 January 2019; before that it could be 8 years), ending at the latest on the last day of the pay period after the one in which employment ends ([UB LB art. 10ec(1)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)). The Belastingdienst deducts earlier periods of stay or work in the Netherlands in the 25 years before arrival, ignoring short stays, and also periods that began more than 25 years before arrival but ended less than 25 years before it (see the boundary table). Reductions are rounded up to whole months ([UB LB art. 10ef and 10eh](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)). The last possible date is on the decision.
6. **Choose each year between the ruling and actual costs.** For as long as the decision runs, the employer must choose, for the first pay period of each calendar year in which extraterritorial costs are reimbursed, either to apply the ruling or to reimburse the proven actual extraterritorial costs. The choice holds for the whole year. In the first 4 months from the start of employment, where the application is timely the employer may choose per pay period; from the first pay period after those 4 months the choice holds for the rest of the year ([Handboek §19.4.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf); [Wet LB art. 31a(17) and (18)](https://wetten.overheid.nl/BWBR0002471/2026-01-01/0)).
7. **Compute the maximum tax-free allowance.** Up to the percentage for the year (30% through 2026) of the wage **including** the allowance, which is the same as 30/70 of the wage excluding it. For this calculation, use wage from current employment for which payroll tax returns are filed, so far as the employee has no right to double tax relief on it, plus the allowance itself ([UB LB art. 10ea(1)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)); do not automatically include payments classified as wage from former employment. Then check two limits: the wage excluding the allowance must stay above the salary norm, and the base is capped at the WNT norm (pro rata for part years). Anything paid above the maximum is taxable wage, unless the employer designates it as final-levy wage under the werkkostenregeling where that is customary ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
8. **Test the salary norm every year.** If the annual wage (converted to a full-year figure when employment starts or ends during the year) does not exceed the applicable norm, the ruling lapses **back to 1 January of that year** and earlier payroll returns must be corrected. In the law, the term ends when the employee no longer has the specific expertise ([UB LB art. 10ee](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)); the Handboek applies that from 1 January of the year of failure. It does not come back merely because the wage later rises again. For parental, pregnancy, birth, additional birth, foster-care or adoption leave, use the wage the employee would have enjoyed without that leave when testing the norm. Check the documented prior-agreement exception below before concluding a failure is irreversible.
9. **Watch the end date.** The ruling ends at the latest on the end date in the decision. When employment ends, it can be applied up to the last day of the pay period after the one in which the last working day falls, and only to wage enjoyed for tax purposes on or before the decision end date. Do not substitute the period to which a late payment relates for its fiscal enjoyment date: a bonus paid after the end date gets no allowance even if it relates to an earlier period ([Handboek §19.4.1](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf), knowledge group position KG:041:2023:6). It cannot be used during a period in which the employee is suspended, put on non-active status or released from work on full pay, except in the first pay period after the pay period in which the inactivity starts.
10. **Payroll reporting.** The allowance is exempt from wage tax and from employee insurance premiums: where the employee is insured in the Netherlands, no employee insurance premiums are due on the targeted-exempt allowance ([Handboek §19.4.8](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)). The employee's annual statement (jaaropgaaf) already shows the wage after the allowance, and that is the figure for the income tax return ([Belastingdienst page](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility)).

The employer is not obliged to pay the maximum allowance: document the agreed amount and payroll designation before calculating. [Employer agreement](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility).

### Rates, bands and thresholds

Tax year 2026 unless the row says otherwise. The detail and conditions follow in the sub-sections below.

| Item | Figure | Condition | Source |
|---|---|---|---|
| Salary norm 2026, general | Taxable wage more than EUR 48,013 a year, excluding the allowance | Not for designated scientific researchers or doctors in specialist training | https://wetten.overheid.nl/BWBR0002489/2026-01-01/0 |
| Salary norm 2026, under 30 with a qualifying master's | More than EUR 36,497 | Until the month after the month the person turns 30 | same |
| Salary norm 2025, general and under 30 | EUR 46,660 and EUR 35,468 | 2025 payroll and returns | https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility |
| Salary norm 2024, general and under 30 | EUR 46,107 and EUR 35,048 | Historical 2024 amounts; handbook-described 2027 grandfathering is on hold below | same |
| Salary norm 2027, announced, before indexation | EUR 51,899 and EUR 39,450 | Not final, see Not yet confirmed | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf |
| Maximum allowance 2025 and 2026 | 30% of the wage including the allowance | All incoming employees | https://wetten.overheid.nl/BWBR0002471/2026-01-01/0 |
| Maximum allowance from 1 January 2027 | 27% | Unless first applied by the last pay period of 2023 (stays 30%) | https://wetten.overheid.nl/BWBR0002471/2027-01-01/0 |
| Cap on the base 2026 (WNT norm) | EUR 262,000, so at most EUR 78,600 tax-free for a full year | Pro rata for a part year | https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility |
| 150-kilometre rule | More than 16 of the 24 months before the first working day, more than 150 km from the Dutch border | Exceptions for PhD and some returning employees | same |
| Decision time | Within 8 weeks | Belastingdienst service aim | same |
| Application window | Within 4 months of the first working day for effect from that day | Later applications start later, no retroactive effect | https://wetten.overheid.nl/BWBR0002489/2026-01-01/0 |
| Maximum term | 5 years, less earlier stays or work in the Netherlands in the last 25 years | Rulings since 2019 | same |
| Contract formation after old employment ends | At most 3 months | Joint request by employee and new employer | same |
| Employer housing, actual-cost route | Only costs above 18% of current wage are extraterritorial | Only where actual costs are reimbursed instead of the ruling | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf |
| Relocation costs, separate exemption | EUR 7,750 plus qualifying household-moving costs; temporary storage separately conditional | Move linked to the employment | same |
| Payroll return penalty (verzuim) | Up to EUR 1,675 | Late, missing or wrong payroll return | https://wetten.overheid.nl/BWBR0002320/2026-01-01/0 |
| Late or short payment penalty | Up to EUR 6,709 | Payroll tax not paid on time | same |
| Belastingrente, all taxes except VPB and benefits | 5% from 1 January 2026 (6.5% in 2025) | Interest on a payroll additional assessment | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente |

#### Salary norm (taxable annual wage must be more than this, excluding the allowance)

Source: [UB LB art. 10eb(1) and (2), version 1 January 2026](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0) for 2026; [Belastingdienst, Can I apply for the Expat Scheme](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility) for 2024 to 2026; [Handboek Loonheffingen 2026 §19.4.1](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf) for 2027. The exemption from the norm for scientific researchers at designated institutions and doctors in specialist training is [UB LB art. 10eb(3)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0).

| Year ([Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility)) | General norm | Under 30 with a qualifying master's degree |
| --- | --- | --- |
| 2024 | €46,107 | €35,048 |
| 2025 | €46,660 | €35,468 |
| 2026 | €48,013 | €36,497 |
| 2027 (announced, before indexation) | €51,899 | €39,450 |

- **2027 salary parameters are on hold.** The March 2026 Handboek announces €51,899 and €39,450, expressly subject to further indexation. The consultation draft instead contains €52,521 and €39,923 before the further adjustment. These are retained as dated announcement/draft figures, **not usable payroll norms**. No final operative 2027 decree and indexed salary table was established in this proof. Check this point with one of our partner accountants.
- **Salary-norm grandfathering:** the Handboek says a decision valid in 2024 and applied by the last pay period of 2024 retains the old annually indexed norm for its term. That guidance is recorded, but the enacted 2027 provision and final indexed amount for this cohort were not established here. Do not choose a 2027 salary norm from this Guide. Check this point with one of our partner accountants.
- The lower norm applies only while the person is under 30. From the month after the month in which they turn 30 the general norm applies.

#### Maximum percentage

Source: [Handboek Loonheffingen 2026 §19.4 and §19.4.3](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf); [Wet LB art. 31a(8), version 1 January 2026](https://wetten.overheid.nl/BWBR0002471/2026-01-01/0) (30%); [Wet LB art. 31a(8), version 1 January 2027](https://wetten.overheid.nl/BWBR0002471/2027-01-01/0) (27%).

| When the ruling was first applied ([Handboek 2026](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)) | 2025 and 2026 | From 2027 |
| --- | --- | --- |
| By 31 December 2023 (last pay period of 2023) | 30% | 30% for the rest of the term |
| During 2024 | 30% | 27% |
| From 1 January 2025 | 30% | 27% |

- Through 2026 the maximum for all incoming employees is 30% of the wage including the allowance. The Handboek says: "Tot en met 2026 is dat 30%." ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf))
- From 1 January 2027 the maximum falls to 27% "gedurende de hele (resterende) periode van 60 maanden", unless the transitional rule applies ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- **Transitional rule for 30%:** the ruling was applied by the last pay period of 2023, and the employee has not become a new incoming employee after a break after 31 December 2023. A qualifying continuation under UB LB art. 10ed, with the new contract formed within 3 months after the old employment ends and a joint request, is not a new incoming start ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- **The 2024 phasing is gone.** The 2024 law cut the maximum to 30% for the first 20 months, 20% for the next 20 months and 10% for the last 20 months. That was largely reversed from 2025 and replaced by the flat 27% from 2027. Do not apply 30/20/10 to any year from 2025 ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- **Operative law controls the subordinate text.** Belastingplan 2025 art. VIII(E)(2) replaced the phased percentages in Wet LB art. 31a(8) with flat 30%, effective from 2025; art. X(D)(2) changes 30% to 27% from 1 January 2027. The dated 2026 UB LB art. 10ea still displays the phased wording. Apply the higher Act's flat 30% in 2026, consistent with the Handboek; a consultation draft is not authority to change an enacted rule. The pre-2024 cohort is protected by [Belastingplan 2024 art. XXXVIIA](https://zoek.officielebekendmakingen.nl/stb-2023-499.html), subject to its interruption condition.

#### Cap on the base (WNT norm, the "Balkenende" cap)

Source: [Handboek Loonheffingen 2026 §19.4.3](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf); [Belastingdienst page](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility).

- From 2024, the allowance is calculated on at most the norm in the Wet normering topinkomens (WNT). For 2026 that is **€262,000**, so the maximum tax-free allowance for a full year is **€78,600** (30% of €262,000) ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- The WNT norm is indexed every year. For a part year the maximum is reduced pro rata (see Case 5). If the employee changes employer during the year, the norm is split between employers by the number of pay periods the ruling is applied at each ([Handboek §19.4.3](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf), knowledge group position KG:041:2025:5). The cap itself is in [Wet LB art. 31a(8)](https://wetten.overheid.nl/BWBR0002471/2026-01-01/0).
- **Transitional rule for the cap:** where the ruling was applied in the last pay period of 2022 (and there was no new start after a break after 31 December 2022), the cap was delayed until 1 January 2026. From 2026 the cap applies to everyone.
- **2027 cap:** [Wet LB art. 31a(8), operative 1 January 2027](https://wetten.overheid.nl/BWBR0002471/2027-01-01/0), expressly caps the allowance at 27% of the WNT maximum. [Stcrt. 2026, 29611, arts. I and III](https://zoek.officielebekendmakingen.nl/stcrt-2026-29611.html) sets that maximum at **€273,000 from 1 January 2027**. Derived full-year cap: **€73,710** for the 27% cohort. Belastingplan 2024 art. XXXVIIA preserves the old percentage for the uninterrupted pre-2024 cohort, but its interaction with the operative 2027 cap was not established here. **Do not use €73,710 as that cohort’s cap or infer a 30% cap from this paragraph.** Check this point with one of our partner accountants. Pro-rate a part year; the cap does not override the salary test or remaining decision term.

#### Other figures

- Term: at most 5 years (since 2019) ([UB LB art. 10ec(1)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)). Earlier periods in the Netherlands in the 25 years before arrival are deducted.
- Application window for effect from the first working day: 4 months ([UB LB art. 10ei(2)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)).
- For continuation, the new employment contract must be formed no more than 3 months after the old employment ends ([UB LB art. 10ed(1)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)).
- Housing provided by the employer: only employment-related (first) housing costs above 18% of the wage from current employment count as extraterritorial costs ([Handboek §19.4.5](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)). This matters only if the employer reimburses actual costs instead of using the ruling.
- Tax-free on top of the ruling, as separate targeted exemptions ([Handboek §19.4.8](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf); [UB LB art. 10ea(1)(b)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0) for school fees): (a) relocation costs, up to **€7,750** plus the actual cost of moving household goods and temporary storage, where the move is sufficiently linked to employment: the handbook safe harbour requires a move within 2 years of the new job/transfer, an old home at least 25 km from work and at least a 60% reduction in that distance. Other facts need their own employment-link assessment ([Handboek §22.1.5](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)); (b) the cost of an orientation visit by the employee to the business in the Netherlands; (c) fees for primary or secondary international schooling (foreign curriculum, mainly for children of seconded employees), limited to invoiced educational tariffs; transport is included, board and lodging are excluded (UB LB art. 10e(8)).
- What counts as extraterritorial cost when actual costs are reimbursed instead of the ruling ([Handboek §19.4.5](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)): cost-of-living differences (not for periods of work or stay in the Netherlands, see the boundary table), an orientation trip, permits and visas, medical checks, double housing, first housing above 18% of wage, storage, home leave, language courses, the extra cost of having the tax return prepared, A1 certificate applications and international school fees. Extra living expenses and private calls home for a stay in the Netherlands are excluded by law ([Wet LB art. 31a(2)(e)](https://wetten.overheid.nl/BWBR0002471/2026-01-01/0)).
- Belastingrente (tax interest) on a payroll additional assessment: **5%** from 1 January 2026 ([Belastingdienst, percentages belastingrente](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente)).

## Boundaries and exceptions

Sources: [Handboek Loonheffingen 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf) and the [Belastingdienst page](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility).

| Situation ([Handboek 2026](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)) | Result | Watch out |
| --- | --- | --- |
| Lived exactly 16 of the 24 months more than 150 km from the border | Fails: it must be more than 16 months | Count months of residence, not of work |
| Lived in Belgium or Luxembourg | Fails the 150 km rule | Unless the returning-expat or qualifying PhD exception applies |
| Returning expat: earlier Dutch work period started at most 5 years ago, the 150 km rule was met before that earlier period, and there was a decision then (or the conditions were plausibly met) | 150 km rule does not apply | The earlier period still shortens the new term |
| PhD graduate starting work within 1 year of the doctorate, who lived more than 16 of the 24 months before the PhD more than 150 km from the border | Treated as an incoming employee even though they lived in or near the Netherlands during the PhD | Two extra situations also count, and in both the ruling starts only when the doctorate is obtained: (a) the PhD research was in the Netherlands and the person also had a Dutch employment alongside it ("Hij deed promotieonderzoek in Nederland en had naast zijn promotieonderzoek een dienstbetrekking in Nederland"); (b) the employer gave a contract before the doctorate and obtaining it was a condition of hiring |
| Taxable wage exactly equal to the norm | Fails: it must be more than the norm | Pay the allowance only to the extent the wage excluding it stays above the norm (Case 3) |
| Under-30 master's graduate turns 30 during the year | General norm from the month after the 30th birthday | The master's degree must be academic (NVAO accreditation, or Nuffic equivalence for a foreign degree) |
| Wage falls below the norm in a year | Ruling lapses back to 1 January of that year; correct earlier returns | It does not revive later. Protected leave may alter the tested wage. Prior-agreement exception (KG:204:2023:21) is not usable here: do not decide its availability. Check this point with one of our partner accountants. |
| Earlier stays in the Netherlands in the 25 years before arrival | Deducted from the 5-year term | Not counted: up to 20 working days a year, up to 6 weeks a year for holidays or family visits, and once a single period of up to 3 consecutive months ([UB LB art. 10ef(3) and (4)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)) |
| Earlier Dutch stay or work that began more than 25 years before arrival and ended less than 25 years before it | Also deducted from the 5-year term | The Handboek counts "periodes van verblijf of werk in Nederland die meer dan 25 jaar voor de datum van aankomst in Nederland zijn begonnen en minder dan 25 jaar voor de datum van aankomst in Nederland zijn geëindigd" |
| Work or stay abroad during a continuous recruited Dutch employment | UB LB art. 10ef(5) treats the entire continuous recruited-employment period as Dutch employment for the reduction | Do not reset the term merely because some days were abroad. Disputed employment continuity: do not calculate a remaining term. Check this point with one of our partner accountants. |
| Change of employer within a connected group of withholding agents | Decision stays valid if the conditions are still met | No new application needed ([UB LB art. 10ej](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)) |
| Change to an unrelated employer | Ruling can continue if the new employment contract is formed no more than 3 months after the old employment ends; qualification must be tested again | New employer and employee must apply together within 4 months of starting ([UB LB art. 10ed](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)) |
| Transfer of undertaking (article 7:662 Civil Code) | Employee moves by law; no new decision needed | Handboek §19.4.1, Let op 5 |
| Application filed more than 4 months after the first working day | Decision applies from the first day of the month after the month of the request, with no retroactive effect | The 5-year term is reduced by the months lost ([UB LB art. 10ei(2) and 10eg](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)) |
| Wage with a right to double tax relief | Left out of the base for the allowance | [UB LB art. 10ea(1)(a)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0); see nl-double-tax-relief |
| Bonus or other wage paid after the end date in the decision | No allowance, even if it relates to an earlier period | Fiscal enjoyment date governs (Handboek §19.4.1, KG:041:2023:6) |
| Decision turns out to be wrong | The inspector can withdraw or revise it, normally for future pay periods only | For past periods only in cases of bad faith or a visible error by the inspector ([UB LB art. 10ei(4) and (5)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)) |
| Employee suspended, put on non-active status or released from work on full pay | Ruling not available during the inactivity | Except in the first pay period after the pay period in which inactivity starts (Handboek §19.4.1, Let op 3) |
| Employer pays more than the maximum | Excess is taxable wage | Can be designated as final-levy wage under the werkkostenregeling if customary |
| Employer uses the ruling and also reimburses actual extraterritorial costs | The extra reimbursement is taxable wage | Qualifying international school fees, qualifying relocation costs (up to €7,750 plus moving household goods, Handboek §22.1.5) and an employee familiarisation visit to the business can be paid tax-free on top (Handboek §19.4.8) |
| Employer reimburses actual costs instead, from 2026 | Extra cost of living (including gas, water, electricity) and private calls home can no longer be reimbursed tax-free for incoming employees | They can still be designated under the werkkostenregeling if customary. The exclusion, including a stay in the Netherlands while working in another country, is in [Wet LB art. 31a(2)(e)](https://wetten.overheid.nl/BWBR0002471/2026-01-01/0). The Belastingdienst English page still lists extra costs of living ("gas, water and electricity") and "additional (non-business) call charges" as extraterritorial costs; it is out of date on this point and the Act governs, consistent with Handboek §19.4.5 Let op 4 |
| Items not qualifying as extraterritorial costs merely because of an overseas move | Expat or foreign-service allowances, bonuses, capital losses, buying and selling a home, tax equalisation | Do not claim this targeted exemption; classify any payment under the ordinary wage/WKR rules |
| Came to the Netherlands for another reason, such as fleeing war, rather than being recruited or seconded from abroad | That arrival does not satisfy the incoming-recruitment condition | Assess actual recruitment and residence facts; do not refuse solely because of refugee status. A disputed later recruitment is on hold. Check this point with one of our partner accountants. |
| Ruling applied by the last pay period of 2023 | 30% for the whole term, including after 2027 | Lost if the employee becomes a new incoming employee after a break |

## Partial non-resident taxpayer status: ending

Sources: [Handboek Loonheffingen 2026 §19.4.7](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf); [Belastingdienst page, "What is partial foreign tax liability?"](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility).

- **What it was.** An employee living in the Netherlands with the ruling could choose, in the income tax return, to be treated as a non-resident taxpayer for box 2 (substantial interests) and box 3 (savings and investments). In practice this took most foreign shareholdings and foreign savings and investments out of Dutch tax, which could be a large benefit for people with foreign portfolios. Box 1 (including the salary) stayed taxed as for a resident.
- **Abolished from 1 January 2025.** From the 2025 return nobody can choose it, except under the transitional rule below. That includes people whose ruling was first applied during 2024. The Handboek: "Dat betekent dat de werknemer vanaf 1 januari 2025 niet meer kan kiezen voor partiële belastingplicht."
- **Transitional rule to 31 December 2026.** The choice remains available up to and including the 2026 income tax return if the ruling was applied in the last pay period of 2023 and the employee has not become a new incoming employee after a break after 31 December 2023. A qualifying continuation under UB LB art. 10ed, including timely formation of the new contract and a joint request, is not a new incoming start. The Belastingdienst page puts it as: "If you used the Expat Scheme before 2024, you can still use the partial foreign tax liability until your tax return 2026 due to transitional law."
- **From the 2027 tax year nobody has it.** Ordinary resident box 2 and box 3 rules then apply, subject to their asset definitions, exemptions and treaties; no individual foreign-asset tax amount is established here. Clients with large foreign holdings should plan for this now.
- **Start and partners.** The status can apply from 1 January of the year of choice, but not before the first day the ruling applies. A fiscal partner can join in a joint return, but can choose partial non-resident status only if that partner independently satisfies the ruling and transitional conditions too.
- **Employer side.** Simplified arrangements that let an employer settle an employee's income tax through payroll (under the applicable arrangement) stopped in 2025 for residents who can no longer choose partial non-resident status. For employees still covered by the transitional rule they can be used until 2027.

The ruling itself (the tax-free allowance) is not affected by this. Only the box 2 and box 3 choice ends.

## After the ruling ends

When the decision expires, or the ruling lapses, the tax-free allowance stops and the full wage is taxed through payroll. Ending the ruling does not itself determine residence. For a Dutch resident, ordinary resident income-tax rules apply; do not infer that every foreign asset is taxable without checking the box, exemptions and treaty. Actual foreign-asset or treaty computations are on hold here. Check this point with one of our partner accountants. The allowance cannot be replaced by reimbursing actual extraterritorial costs tax-free beyond 5 years either: the Handboek says actual costs can be reimbursed tax-free for at most 5 years. Budget for the drop in net pay in the first month after the end date.

### Midyear expiry and fiscal-partner income: keep the questions separate

For an employee otherwise entitled to the transitional partial non-resident election, do not extend that election beyond the ruling's applicable term merely because it was available on 1 January. In its final judgment of 15 November 2024, the Supreme Court upheld the treatment of a ruling ending during the year: the foreign and resident box 3 treatment apply to the relevant parts of that year. The case concerned 2016; its time-apportionment result does not supply a complete 2026 asset valuation, actual-return or foreign-tax-credit calculation. Establish the actual decision end date, valid election and current-year box rules before computing an amount. The existing final abolition after 2026 remains unchanged. [Supreme Court, 3.1–3.2.1 and decision](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:HR:2024:1658), [underlying judgment, quoted UBIB article 11 and reasons 11–12](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:GHAMS:2023:1536).

Check the tax year before using a later partner-allocation interpretation. Belastingdienst's KG:202:2025:21 expressly says its new position on allocation of common income and the joint savings/investment base will not be applied through tax year 2026, because it differs from earlier broadly applied practice. It therefore has no application to a partial non-resident taxpayer before that transitional status ends. Do not apply the page's substantive new answer to a 2025 or 2026 return while omitting that notice, or infer a particular earlier-practice allocation outcome from the notice alone. This timing qualification neither extends the ruling nor gives a partner their own partial non-resident election. [Belastingdienst, notice and transitional scope](https://kennisgroepen.belastingdienst.nl/publicaties/kg202202521-toerekening-gemeenschappelijke-inkomensbestanddelen-aan-partieel-buitenlandse-belastingplichtige/).

A joint return does not itself establish which foreign income is within Dutch taxation or how a foreign withholding-tax credit belongs between the partners. Determine each person's status, the box, the joint-income/base allocation and the applicable credit rule separately. The current operative joint-credit allocation rule and its interaction with midyear expiry have not been established for calculation here: do not choose an owner-only, equal-split, free-credit-shifting or full-refund result from the payroll ruling alone. Keep the unsupported allocation/credit amount uncalculated and obtain the missing official rule and actual withholding evidence. Check this point with one of our partner accountants.

## The 2025 income tax return (being filed now)

- The 2025 salary norm was €46,660 (under 30 with a master's: €35,468), and the maximum for all incoming employees was 30% ([Belastingdienst page](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility); [Handboek §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- Enter the wage from the employer's 2025 annual statement: the allowance has already been left out.
- Partial non-resident status can be chosen on the 2025 return only by someone within the transitional rule (ruling applied in the last pay period of 2023, no new start after a break).
- The WNT cap applied in 2025 to everyone except employees within the 2022 transitional rule, for whom it started in 2026.

## Worked cases

Cases 1 to 5 follow the examples in the [Handboek Loonheffingen 2026 §19.4.3](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf). All employees meet the other conditions and have a valid decision.

### Case 1: standard 2026 calculation

Wage including the allowance: €70,000 for all of 2026. Maximum tax-free allowance: 30% × €70,000 = **€21,000**. Taxable wage: €49,000. That is €987 above the €48,013 norm, and the full-year cap of €78,600 does not bite ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).

```oa-check
name: Full year 2026, wage including allowance EUR 70,000
inputs:
  wage_incl: 70000
  norm: 48013
  cap_full_year: 78600
steps:
  - allowance: min(wage_incl * 0.30, cap_full_year)
  - taxable: wage_incl - allowance
  - margin_over_norm: taxable - norm
expected:
  allowance: 21000.00
  taxable: 49000.00
  margin_over_norm: 987.00
```

### Case 2: starting from the wage excluding the allowance

Wage excluding the allowance: €50,000. Maximum allowance: 30/70 × €50,000 = **€21,428** (the Handboek states this whole-euro example). The wage including the allowance is then €71,428 ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).

### Case 3: close to the salary norm

Wage including the allowance: €50,000 in 2026. The wage excluding the allowance must stay above €48,013. €50,000 − €48,013 = €1,987. But the wage must be **more than** the norm, so the Handboek gives a maximum allowance of **€1,986**. Assume a full year with no protected-leave adjustment or documented prior-agreement correction exception. The full 30% (€15,000) would push the taxable wage down to €35,000 (below the norm) and the ruling would lapse for the whole year ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).

### Case 4: high earner, full year 2026

Wage including the allowance: €300,000 for all of 2026. 30% × €300,000 = €90,000. But the base is capped at the WNT norm of €262,000. Maximum allowance: 30% × €262,000 = **€78,600**. The rest of the agreed allowance, if any, is taxable wage ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).

### Case 5: part-year cap

Work in the Netherlands starts on 17 June 2026, with 10 working days left in June. Wage including the allowance from 17 June to 31 December 2026: €150,000 ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).

- Step 1: 30% × €150,000 = €45,000 ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- Step 2: scale the WNT norm to the period. The Handboek counts a month as 65/3 days and a year as 260 days, so the period is 10 + 6 × 65/3 = 140 days. Scaled norm: €262,000 × 140/260 = €141,076.92. That is less than the actual wage ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- Step 3: maximum allowance 30% × €141,076.92 = **€42,324** (rounded up to whole euros, as in the Handboek) ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)). The remaining €107,676 is taxable wage, far above the norm on a full-year basis.

```oa-check
name: Part-year 2026 start on 17 June, WNT cap pro rated
inputs:
  wage_incl: 150000
  wnt_norm: 262000
  days_june: 10
  full_months: 6
steps:
  - uncapped: wage_incl * 0.30
  - days: days_june + full_months * 65 / 3
  - scaled_norm: wnt_norm * days / 260
  - cap: ceil(scaled_norm * 0.30)
  - allowance: min(uncapped, cap)
  - taxable: wage_incl - allowance
expected:
  days: 140.00
  scaled_norm: 141076.92
  cap: 42324.00
  allowance: 42324.00
  taxable: 107676.00
```

Case 2 and Case 5 deliberately reproduce the handbook’s stated whole-euro rounding. Case 3 likewise reproduces its whole-euro allowance; any cents-based payroll calculation must still leave taxable wage strictly above the norm.

The Handboek §19.4.3 permits spreading the annual maximum over pay periods or optimising with a year-end calculation. Detailed application beyond that statement, including disputed corrections under KG:041:2024:13 or KG:041:2024:22, is not established here. Check this point with one of our partner accountants.

### Case 6: ruling started in 2025, looking ahead to 2027

A ruling was first applied in March 2025. In 2026 the maximum is 30%. From 1 January 2027 the maximum is 27%. With a wage including the allowance of €70,000 in 2027, the maximum allowance is 27% × €70,000 = **€18,900**, provided the wage excluding the allowance (€51,100) is above the 2027 norm. The Handboek announces €51,899 before a further indexation, so do not use it as a final 2027 payroll parameter. €51,100 is below the announced €51,899. This is conditional arithmetic only: **€18,900 is not an established tax-free entitlement**, and no final 2027 salary norm or cohort treatment is supplied. Do not run 2027 payroll from this example. Check this point with one of our partner accountants. Source: [Handboek §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf).

### Case 7: ruling applied in December 2023

The ruling was applied in the December 2023 payroll and the employee has stayed with the same employer. In 2027 the maximum is still 30% (€21,000 on a €70,000 wage including the allowance), the Handboek describes retention of the old indexed salary norm (the actual 2027 norm remains on hold above), and the employee may choose partial non-resident status on the 2025 and 2026 returns but not for 2027. The €21,000 is conditional on passing the operative 2027 salary norm and remaining eligible, not a final payroll entitlement ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).

### Case 8: late application

Work starts on 1 February 2026 and the application is filed on 15 June 2026, after the 4-month window. The decision starts on 1 July 2026. From February to June the employer can only reimburse proven actual extraterritorial costs tax-free. From 1 July the employer chooses between the ruling and actual costs for the rest of 2026 ([Handboek §19.4.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)). The 5-year term is reduced by the five months lost ([UB LB art. 10eg](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)). Had it been filed on time (for example, work starting 1 July 2026 and application on 1 October 2026), the decision would have started on 1 July 2026.

### Case 9: failing the annual test

An employee aged 35 has taxable wage excluding the allowance of €47,500 for 2026, below the €48,013 norm. Assume no protected-leave adjustment or documented prior-agreement correction exception applies. The ruling lapses back to 1 January 2026: the allowances paid in 2026 become taxable wage and the 2026 payroll returns must be corrected. A pay rise in 2027 does not bring the ruling back: "Voldoet de werknemer later wel weer aan de inkomensnorm, dan mag u de expatregeling niet meer toepassen" ([Handboek §19.4.1](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).

### Case 13: wage exactly equal to the norm

An employee aged 35 has tested annual taxable wage excluding the allowance of exactly €48,013 in 2026. Assume no protected-leave adjustment or documented agreement exception applies. Equality fails the requirement to earn **more than** €48,013: apply the salary-failure correction process above, rather than treating equality as sufficient. [Handboek §19.4.1](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf).

### Historical case: original 2025 €100,000 illustration

Preserved from the original Guide: gross remuneration including the allowance €100,000; stipulated 30% allowance €30,000; remaining taxable wage €70,000. Those are arithmetic outputs only, conditional on eligibility, salary norm, cap and a valid decision for 2025. The original calculation applied 49.5% to all €70,000 to obtain €34,650 and called 34.65% an effective rate. **That is not a Dutch tax computation:** a marginal top rate cannot be applied to every euro of the salary. No tax payable or effective rate is established by this case. Check this point with one of our partner accountants.

## When to refuse or refer

- **Applying to the Belastingdienst for a new decision, or disputing one**: the facts on residence history and expertise decide it. Prepare the file, but refer contested cases (objection and appeal) to a Dutch tax adviser.
- **Scarcity test cases** (sectors where nearly everyone earns above the norm): do not decide the outcome here. Check this point with one of our partner accountants.
- **Earlier stays in the Netherlands** that are not clear-cut (study, part-year residence, the other than the handbook-confirmed combination of the one-off 3-month exception and the annual 6-week exception): refer, or ask the Belastingdienst.
- **Change of employer outside the group**, gaps close to 3 months, or intra-group secondments where the employee stays on a foreign payroll: refer (the Handboek points to the BelastingTelefoon on these).
- **Agreements that might keep the ruling alive after a salary-norm failure** (KG:204:2023:21): do not decide the outcome here. Check this point with one of our partner accountants.
- **Partial non-resident status** for large foreign portfolios or substantial shareholdings, and planning for its end after 2026: do not calculate the outcome here. Check this point with one of our partner accountants. The box 2 and box 3 effects depend on the assets and on treaties.
- **Employees who live abroad** and commute, work in several countries, or need an A1 certificate: refer, and see nl-cross-border and nl-double-tax-relief. Wage with a right to double tax relief is left out of the base ([UB LB art. 10ea(1)(a)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)). This Guide assumes the employee lives in the Netherlands.
- **Specific holds:** final 2027 salary norms, enacted salary-norm grandfathering and the pre-2024 cohort’s 2027 cap; prior-agreement salary correction; disputed continuity, foreign payroll/secondment and individual foreign-asset/treaty outcomes; detailed correction-message and year-end knowledge-group applications. Do not calculate or promise these outcomes from this Guide. Check this point with one of our partner accountants.

- **Employees sent abroad from the Netherlands** (the outbound version of the scheme): outside this Guide.
- **Refuse** to present the 2024 phasing (30/20/10) as current law, to promise the 2027 salary norms before the final figures are published, or to treat a wage exactly equal to the norm as passing.

## Filing and payment

Sources: [Handboek Loonheffingen 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf); [Belastingdienst page](https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility).

- **Application:** form "Verzoek Loonheffingen expatregeling" (the version for the year), completed by employer and employee together, **within 4 months** of the first working day for effect from that day. The Belastingdienst aims to decide within 8 weeks. A new employer outside the group must also apply within 4 months of the employee starting there.
- **Payroll:** the tax-free allowance is reported in the normal payroll tax return (aangifte loonheffingen), with the same administrative obligations as for other employees. The return is due within the term the inspector sets, at least one month after the end of the period ([AWR art. 10(2)](https://wetten.overheid.nl/BWBR0002320/2026-01-01/0)); payment is due within one month of the end of the period ([AWR art. 19(1)](https://wetten.overheid.nl/BWBR0002320/2026-01-01/0)). The employer must record other reimbursements paid alongside the ruling, because actual extraterritorial costs cannot also be paid tax-free.
- **Penalties and interest:** a late, missing, incorrect or incomplete payroll return can attract an administrative penalty with a statutory ceiling of €1,675 ([AWR art. 67b(2)](https://wetten.overheid.nl/BWBR0002320/2026-01-01/0)); late or short payment has a statutory ceiling of €6,709 ([AWR art. 67c(1)](https://wetten.overheid.nl/BWBR0002320/2026-01-01/0)); intentional or grossly negligent short payment (for example an allowance paid knowing the employee fails the norm) up to 100% of the tax not paid ([AWR art. 67f](https://wetten.overheid.nl/BWBR0002320/2026-01-01/0)). Belastingrente generally runs on a payroll additional assessment set after the end of the year, subject to AWR art. 30h exceptions, including a request made within 3 months after year end ([AWR art. 30h](https://wetten.overheid.nl/BWBR0002320/2026-01-01/0)), at 5% from 1 January 2026 ([Belastingdienst rate table](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente)).
- **Decision withdrawn or revised:** the inspector can withdraw or revise a wrong decision, normally for future pay periods only, and for past periods in cases of bad faith or a visible error by the inspector ([UB LB art. 10ei(4) and (5)](https://wetten.overheid.nl/BWBR0002489/2026-01-01/0)).
- **Annual choice:** made for the first pay period of each calendar year in which extraterritorial costs are reimbursed (ruling or actual costs) and holds for the year.
- **Corrections:** if the salary norm is failed, correct the earlier returns for that year. For the payroll correction process and deadlines see the Netherlands payroll Guide.
- **Income tax return:** the employee reports the wage on the annual statement. Partial non-resident status, where still available, is chosen in the return (2025 and 2026 returns only, and only under the transitional rule).

## Completion checklist

- [ ] Employee is employed and was recruited or seconded from abroad (actual recruitment/secondment established; refugee status alone is not the test).
- [ ] 150 km rule checked month by month: more than 16 of the 24 months before the first working day, or an exception documented.
- [ ] Salary norm for the year checked on wage excluding the allowance: more than €48,013 (2026), or more than €36,497 if under 30 with a qualifying master's; researcher or specialist-trainee exemption documented ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- [ ] Date the ruling was first applied recorded (2022, 2023, 2024 or from 2025) to fix the percentage from 2027, the salary norm, the cap and the partial non-resident option.
- [ ] Application timing checked: within 4 months for effect from the first working day, or the later non-retroactive start on the decision recorded; decision received and end date diarised.
- [ ] Term reduced for earlier stays in the Netherlands, as stated on the decision.
- [ ] Annual choice between the ruling and actual costs made for the first pay period of the year in which extraterritorial costs are reimbursed.
- [ ] Allowance no more than 30% of the wage including it (2026), no more than 30% of €262,000 (€78,600) for a full year, pro rata for a part year ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- [ ] Salary norm re-tested for the full year; returns corrected if it was failed.
- [ ] No actual extraterritorial costs paid tax-free on top of the ruling (qualifying school fees, relocation costs and an employee familiarisation visit to the business excepted).
- [ ] For 2027 payroll: percentage/cohort and published €273,000 WNT checked; **do not finalise payroll until the operative salary norm and its transition are established** ([Handboek 2026 §19.4](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf)).
- [ ] Employee told whether partial non-resident status is available for the 2025 and 2026 returns and that it ends after 2026.

## Mistakes to avoid

- 8 December 2026: do not extend a midyear-ending partial non-resident election to year end or apply KG:202:2025:21 to 2025/2026 while omitting its explicit non-application notice. Joint-income and foreign-credit computations still need their own proven allocation rules.

## Sources

| Source | URL | Read on |
|---|---|---|
| Wet op de loonbelasting 1964, art. 31a (version 1 January 2026) | https://wetten.overheid.nl/BWBR0002471/2026-01-01/0 | 2026-11-30, read for the 30% maximum and the WNT cap in art. 31a(8) |
| Wet op de loonbelasting 1964, art. 31a (version 1 January 2027) | https://wetten.overheid.nl/BWBR0002471/2027-01-01/0 | 2026-11-30, read for the 27% maximum from 2027 |
| Uitvoeringsbesluit loonbelasting 1965, art. 10e to 10ej (version 1 January 2026) | https://wetten.overheid.nl/BWBR0002489/2026-01-01/0 | 2026-11-30, read for the EUR 48,013 and EUR 36,497 norms, the 150 km wording, the 5-year term, the 3-month gap and the 4-month application window |
| Algemene wet inzake rijksbelastingen, art. 10, 67b, 67c (version 1 January 2026) | https://wetten.overheid.nl/BWBR0002320/2026-01-01/0 | 2026-11-30, read for the EUR 1,675 and EUR 6,709 penalty maxima |
| Belastingplan 2025, Stb. 2024, 434 | https://zoek.officielebekendmakingen.nl/stb-2024-434.html | 2026-11-30, read for the change of 30% to 27% in Wet LB art. 31a(8) and (9) |
| Consultation draft Fiscaal verzamelbesluit 2026, art. II parts B to D (not operative authority) | https://www.internetconsultatie.nl/fiscaalverzamelbesluit/document/15293 | 2026-11-30, read for the draft 2027 norms EUR 52,521 and EUR 39,923 (draft only) |
| Belastingdienst, Handboek Loonheffingen 2026 (March 2026), sections 19.4 and 22.1.5 | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf | 2026-11-30, read for the 30% through 2026, the transitional rules, EUR 262,000 and EUR 78,600, the announced 2027 norms, 18% housing and EUR 7,750 relocation |
| Belastingdienst, Can I apply for the Expat Scheme (30% facility)? | https://www.belastingdienst.nl/wps/wcm/connect/en/individuals/content/coming-to-work-in-the-netherlands-30-percent-facility | 2026-11-30, read for the 2024 to 2026 norms, the 150 km and 16-month test, the 8-week decision time and the EUR 78,600 maximum |
| Belastingplan 2024, arts. II(0A), XIIA and XXXVIIA | https://zoek.officielebekendmakingen.nl/stb-2023-499.html | 2026-11-30, read for abolition and grandfathering |
| WNT 2027 indexation, arts. I and III | https://zoek.officielebekendmakingen.nl/stcrt-2026-29611.html | 2026-11-30, read for EUR 273,000 effective 1 January 2027 |
| Belastingdienst, percentages belastingrente | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente | 2026-11-22 completed nl-income-tax proof reused 2026-11-30 for 5% from 1 January 2026; not a guaranteed 2027 rate |

| Supreme Court 15 November 2024, 23/02383, reasons 3.1–3.2.1 and decision; underlying 2016 case | https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:HR:2024:1658 | 2026-12-08, actual original normal-browser read after tool-only failure |
| Amsterdam Court 2 May 2023, 22/00515, quoted UBIB article 11 and expiry/time-apportionment reasons, upheld on cassation | https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:GHAMS:2023:1536 | 2026-12-08, actual original normal-browser read after tool-only failure |
| KG:202:2025:21, notice of non-application through 2026 and transitional scope; substantive new allocation answer not awarded for 2025/2026 | https://kennisgroepen.belastingdienst.nl/publicaties/kg202202521-toerekening-gemeenschappelijke-inkomensbestanddelen-aan-partieel-buitenlandse-belastingplichtige/ | 2026-12-08 |

Not yet confirmed: final operative 2027 salary norms, salary-norm grandfathering and the pre-2024 cohort’s 2027 cap; specific prior-agreement and correction-message exceptions; disputed foreign secondment/continuity and individual foreign-asset/treaty computations. These are non-usable holds, not approved outcomes. Check this point with one of our partner accountants.
