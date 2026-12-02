---
name: ie-prsi-cross-border
description: "Irish PRSI for workers who cross borders, and PRSI Class K on unearned income, for tax year 2026. Covers which country's social insurance applies under EU Regulation 883/2004 (Article 11 work-country rule, Article 12 postings of up to 24 months, Article 13 work in two or more states), the A1 portable document, Ireland's bilateral social security agreements and their posting periods, retention on Irish PRSI for postings elsewhere (52 weeks), inbound workers with an A1 or certificate of coverage, Class K for employees and occupational pensioners under 66 with rent, dividends or interest, and the 2026 PRSI rates by class after the 1 October 2026 increase. Trigger on: A1 certificate Ireland, posted worker PRSI, certificate of coverage, PRSI working abroad, Class K PRSI, PRSI on rental income employee. Out of scope: ie-prsi-class-s (self-employed), ie-payroll (PAYE and Class A detail), ie-cross-border (tax residence)."
version: 0.6
jurisdiction: IE
tax_year: 2026
last_updated: 2026-12-02
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
type: situation-rules
---

# Ireland: PRSI for posted and cross-border workers, and Class K (2026)

PRSI (Pay Related Social Insurance) is set by the Department of Social Protection (DSP) under the Social Welfare Consolidation Act 2005 and collected by Revenue. This skill answers two questions: which country's social insurance a cross-border worker pays, and when an employee or pensioner pays PRSI at Class K on unearned income. The PRSI year is the calendar year. Rates rose on 1 October 2026, so 2026 has two period rates.

Related skills: Class S for the self-employed is in [ie-prsi-class-s](ie-prsi-class-s.md); Class A payroll mechanics, the PRSI credit and PAYE are in [ie-payroll](ie-payroll.md); tax residence, SARP and the PAYE Exclusion Order are in [ie-cross-border](ie-cross-border.md). A PAYE Exclusion Order changes the employer's PAYE/USC deduction obligation; it does not decide social-insurance coverage or by itself prove a tax exemption. Continue Irish PRSI where Irish coverage remains applicable.

**Unverified ordinary posting/filing decisions.** The detailed Irish prior-insurance benchmarks, fixed bilateral/UK periods, two-month provisional process and monthly/SC1 collection rules identified below remain unverified and nonusable. Do not decide a posting exemption or file from those references. The separately quoted ordinary EU principles and Class K statutory method do not resolve those gaps.

## Who this applies to

- **Employees sent abroad by an Irish employer**, to another EU or EEA state, Switzerland, the UK, a bilateral agreement country, or anywhere else.
- **Self-employed people resident in Ireland** who work for a time in another EU or EEA state, or who work in two or more states.
- **Workers posted into Ireland** by a foreign employer, and their Irish payroll operator.
- **People working in two or more states** at the same time (for example a remote worker living in Ireland with clients or an employer elsewhere).
- **Class K:** employees and occupational pensioners under 66 whose only other income is unearned (rent, investment income, dividends, deposit interest); modified rate contributors (civil and public servants recruited before 6 April 1995, Classes B, C and D) with self-employed or unearned income; and certain public office holders ([DSP: PRSI Class K](https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#PARTII-CHAPVA-SEC30B)).

Not covered: the benefit entitlements earned abroad and aggregation of contributions for pensions; frontier-worker sickness benefits; mariners and air crew rules (Article 11(4) and (5)); civil servants of other states; Volunteer Development Workers. Refer these to DSP's International Postings Section or a specialist.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Class A employee, weekly pay above EUR 352 (credit up to EUR 424) | 4.2% to 30 September 2026; 4.35% from 1 October 2026 | 2026 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Class A employer, weekly pay EUR 38 to EUR 552 | 9.00% to 30 September 2026; 9.15% from 1 October 2026 | 2026 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Class A employer, weekly pay above EUR 552 (all of the week's pay) | 11.25% to 30 September 2026; 11.40% from 1 October 2026 | 2026 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| PRSI credit, Class A and H, weekly pay EUR 352.01 to EUR 424 | Maximum EUR 12 a week, less one sixth of pay above EUR 352.01 | 2026 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Class S (self-employed), period rates | 4.2% to 30 September 2026; 4.35% from 1 October 2026; minimum EUR 650 | 2026 | https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#SEC21 |
| Class K1 (qualifying public office holders) | 4.2% to 30 September 2026; 4.35% from 1 October 2026. A weekly payment of EUR 100 or less is not charged; where year total is EUR 5,200 or less, contributions are repaid. Do not replace the statutory week/year tests with an assumed upfront annual exemption | 2026 | https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#PARTII-CHAPVA-SEC30B ; https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Class K9 (unearned income; modified rate contributors' other income), period rates | 4.2% to 30 September 2026; 4.35% from 1 October 2026; no employer share; no upper limit | 2026 | https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#PARTII-CHAPVA-SEC30F |
| Class S and qualifying K9 reckonable income returned through self-assessment, 2026 blended rate (PAYE emoluments excluded) | 4.2375% | 2026 | https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#PARTII-CHAPVA-SEC30F ; https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#SEC38BA |
| Class S and qualifying K9 reckonable income returned through self-assessment, 2025 blended rate (PAYE emoluments excluded) | 4.125% | 2025 | https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#SEC38BA |
| Classes B, C, D (pre-6 April 1995 public servants), employee, weekly pay EUR 352.01 to EUR 500 | 1.10% to 30 September 2026; 1.25% from 1 October 2026 | 2026 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Class H (NCOs and enlisted Defence Forces personnel, actual class first), employee above EUR 424 a week | 4.1% to 30 September 2026; 4.25% from 1 October 2026 | 2026 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Class J employer (most people with pay under EUR 38 a week from all employments) | 0.70% to 30 September 2026; 0.85% from 1 October 2026 | 2026 | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Class S self-employed-contributor floor (not the Class K9 charging gateway; all income including employment, before capital allowances) | EUR 5,000 a year | 2026 | https://assets.gov.ie/38671/0aa2cf3d831a4076b1b6208e1287d9f9.pdf |
| EU posting, maximum anticipated duration (Article 12) | 24 months | 2026 | https://europa.eu/youreurope/citizens/work/social-security-and-benefits/country-coverage/index_en.htm |
| Two-state work: "substantial activity" indicator in the state of residence | 25% | 2026 | https://europa.eu/youreurope/citizens/work/social-security-and-benefits/country-coverage/index_en.htm |

The 1 October 2026 rise comes from the schedule of increases in section 3(3) of the Social Welfare (Miscellaneous Provisions) Act 2024 and its Table; section 21 of the 2005 Act now reads 4.35% for self-employment contributions, and section 13 reads 4.35% for employees. The same Act set the earlier steps on 1 October 2024 and 1 October 2025, which is why 2025 self-assessed income uses a blended 4.125% ([revised Act, section 21](https://revisedacts.lawreform.ie/eli/2005/act/26/section/21/revised/en/html)).

## The taxable base

**Cross-border workers: one country only.** Under Regulation 883/2004 a person is subject to the social security law of one state only (Article 11(1)). The rule is the state where the work is done (Article 11(3)(a)). The exceptions:

1. **Posted employee (Article 12(1)).** An employee of an employer that normally carries on its activities in Ireland, sent to another state to work for that employer, stays on Irish PRSI if the anticipated duration does not exceed 24 months and the employee is not replacing another posted person. The original detailed Irish conditions—one month's prior Irish insurance for a hire-to-post, a continuing direct relationship and the actual posting employer—remain an unverified administrative/detailed-eligibility reference here. Do not use the fixed month benchmark as a proven entitlement or refusal rule.
2. **Self-employed (Article 12(2)).** A person normally self-employed in Ireland who does similar work in another state for up to 24 months stays on Irish PRSI (Class S). The original fixed two-month Irish prior-trading benchmark is not verified here. Commission guidance says the prior period varies by country and may be as little as two months, and requires the conditions for resuming self-employment at home to remain fulfilled; that is not proof of an automatic Irish two-month entitlement.
3. **Longer postings (Article 16).** If the work is known from the start to exceed 24 months, the other state must agree in advance before DSP issues an A1. An unforeseen extension also needs the host state's agreement.
4. **Two or more states (Article 13).** An employee working in two or more states pays in the state of residence if a substantial part of the activity is there (DSP uses 25% as the indicator). Otherwise, with one employer, the state of the employer's registered office or place of business (Article 13(1)(b)(i)); Article 13(1)(b)(ii) to (iv) set three further rules for two or more employers. A self-employed person pays in the state of residence if a substantial part is there, otherwise where the centre of interest is (Article 13(2)). A person employed in one state and self-employed in another normally follows the employment-state rule (Article 13(3)); several-employer and other genuinely complex individual determinations require their own applicable conditions and are nonusable here until resolved. Check this point with one of our partner accountants. All income is then treated as earned in that one state (Article 13(5)), so an Irish-covered worker pays PRSI on pay for work done abroad.

The detailed prior-period posting conditions above remain nonusable until established for the actual case.

**The A1 is the evidence.** Whichever state is competent issues the Portable Document A1. A worker posted out of Ireland keeps paying Irish PRSI through Irish payroll and is exempt in the host state. A worker posted into Ireland with an A1, a certificate of coverage under a bilateral agreement, or a DSP 52-week exemption is not liable to Irish PRSI on that employment; for payroll, Revenue requires the appropriate exemption evidence; without it, do not claim a payroll exemption. The legal applicable state is determined under the coordination rules, not created or switched merely by possessing or missing a form ([TDM Part 02-04-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-04-01.pdf)). The employer leaves the exempt pay out of "pay for PRSI" and keeps the certificate; no PRSI class is entered for these three exemption reasons ([PRSI Employer Guide 2026](https://assets.gov.ie/static/documents/338359b5/20260122_PRSI_Employer_Guide_-_January_2026_-_English_Version_copy.pdf.final.pdf)).

**Bilateral agreements: fixed periods and conditions unverified/nonusable.** The following original country/period references are preserved, not certified for an actual posting. Ireland has agreements with Australia, Canada, Japan, New Zealand, the Republic of Korea, Québec, the UK (for the Isle of Man, Jersey, Guernsey, Alderney, Herm and Jethou) and the USA. An Irish employer's employee posted temporarily to one of these stays on Irish PRSI for the period in the rates table and pays no social insurance there. Conditions: subject to Irish PRSI before the posting, employer resident or with a place of business in Ireland, posting temporary.

**The UK: unverified ordinary posting period/bridge.** Do not apply EU-only guidance automatically to Great Britain or Northern Ireland. The original source reference below remains nonusable pending its actual treaty/commencement and posting conditions. DSP applies the EU Regulation's posting rules to postings from Ireland to Great Britain and Northern Ireland. The EU-UK Trade and Cooperation Agreement's Protocol on Social Security and the Ireland-UK Convention on Social Security (commenced 31 December 2020) keep the arrangements in place.

**Domestic outbound retention: article 98.** Establish the applicable international rules first. Under article 98 of SI 312/1996, an insured person ordinarily resident in Ireland who is temporarily employed abroad in the service of an employer resident or with a place of business in Ireland remains within the employment-contribution provisions where the employment would fall within paragraph 1 of Part I of the First Schedule to the Principal Act but for the words “in the State”. For this rule, the person ceases to be treated as temporarily employed abroad after **52 contribution weeks**, unless the Minister decides otherwise in that particular case. Do not describe the extension as automatic or infer eligibility from an Irish payroll alone. This Irish rule does not itself exempt the worker from another country's charge; double contributions can arise where no applicable coordination instrument prevents them. The current application form/channel remains on hold below. [SI 312/1996, article 98](https://revisedacts.lawreform.ie/eli/1996/si/312/revised/en/html).

**Domestic inbound exception: article 97.** This is a discretionary Ministerial exception for temporary employment, for at most **52 contribution weeks**, not an automatic first-year exemption. The person must not be ordinarily resident in Ireland. The employer must satisfy the statutory alternative: it is not ordinarily resident in Ireland **or** does not have its principal place of business in Ireland, Northern Ireland, Great Britain or the Isle of Man. Apply the actual Article 97 decision and any governing international rules; do not replace these conditions with a blanket non-EEA/non-agreement-employer test. The required exemption evidence remains necessary for payroll. [SI 312/1996, article 97](https://revisedacts.lawreform.ie/eli/1996/si/312/revised/en/html).

**Class K: use its own statutory gateways.** Chapter 5B sections 30E–30G govern K9; they are not the Class S charge in section 21. Section 30E covers the specified modified-rate employed contributors, and employed contributors/occupational pensioners aged at least 16 but below pensionable age (66) with the specified unearned reckonable income and no reckonable emoluments or trade/profession/partnership income in that branch. Pension income may arise from the person's or a spouse/civil partner's previous employment. Use the actual statutory category; a job label alone is insufficient.

**Chargeable-person condition.** Under section 30F(1A), no contribution is payable on the section 30E(2) reckonable income or section 30E(3) unearned reckonable income in a year in which the person is not an income-tax chargeable person under TCA section 959A. The ordinary PAYE side-income concession requires net non-PAYE income not exceeding EUR 5,000 and gross non-PAYE income not exceeding EUR 30,000, plus coding/final-DIRT and statutory conditions. Proprietary directors/jointly assessed spouses have their own exception (dormant-company conditions matter); nil profit after reliefs does not automatically remove chargeability. The Class S EUR 5,000 aggregate floor is not this K9 gateway. It cannot replace the chargeable-person check or be deducted as an allowance.

**Base, rate and minimum.** Qualifying unearned reckonable income includes rent, investment income, dividends and deposit/savings interest, using the reckonable-income definition and applicable exclusions. Section 30F charges its statutory percentage, subject to the chargeable-person rule and section 38BA. For 2026 self-assessed income the 9/3-month formula gives 4.2375%; for 2025, 4.125%. PAYE emoluments are excluded from that annual blending rule. Each person's amount remains separate: section 30G(5)/(6) can collect through the assessable/nominated spouse or civil partner without changing the amount owed by each. Do not import section 21's EUR 650 Class S minimum into the section 30F calculation. The leaflet's K9-starred footnote mentions the self-employed minimum; it does not replace the statutory K9 percentage method.

There is no employer share or upper earnings cap in that K9 charge. Section 30F(2) disregards Chapter 5B contributions for benefit conditions; this is not a computation of a public-office holder's separate benefit rights. Those specific rights are nonusable here without their scheme conditions. Check this point with one of our partner accountants. Occupational pension payments themselves are recorded at Class M on that portion, not made K9 merely because the recipient has other income.

**Age.** The current section 30E condition is below pensionable age, defined as 66. Section 20's born-on-or-after-1-January-1958/under-70 continuation for Class S does not rewrite section 30E. A person already above 66 throughout the year is outside this Chapter 5B age condition even if employee insurance continues. The actual treatment of income around a mid-year 66th birthday is not computed here; that specific period allocation is nonusable. Check this point with one of our partner accountants.

**K1 is separate.** Qualifying public office holders come under sections 30A–30D. A weekly payment not exceeding EUR 100 is not charged; if the annual total does not exceed EUR 5,200, contributions for that year are repaid. Do not confuse those tests with K9's chargeable-person gateway.

## Deadlines and filing

- **A1 filing channel: unverified/nonusable original form reference.** The exact current EUW1/separate-form process below is not certified for filing here. **A1 for a posting out of Ireland:** apply to DSP's International Postings Section (PRSI Special Collection Section, Waterford) before the posting starts, on form EUW1 for an employee or the separate self-employed form. The A1 must be available for inspection in the host state. Report any change in the posting to the Section.
- **Two-state workers: application/finality procedure unverified and nonusable.** The original residence-institution/two-month rule below remains a source gap. **Two-state workers:** apply to the institution of the state of residence. Its decision is provisional; it becomes definitive if no state contests it within two months, and the A1 then issues.
- **Bilateral and article 98 postings:** apply to the International Postings Section for the certificate of coverage or retention before the posting.
- **Inbound workers:** the foreign employer obtains the A1 or certificate of coverage from the home state before the work starts. Where PRSI remains compulsorily due in Ireland and an employer has no access to Irish payroll, the Employer Guide requires direct payment to DSP under special collection arrangements. The original monthly-payment/year-end-SC1 and approval details are unverified and nonusable here; do not file or schedule payment from that parenthetical reference.
- **Class K reckonable income:** section 30G(4) applies the aggregated income-tax collection rules, through Form 11. K1/public-office and PAYE-emolument collection are separate; do not use the annual return blend as a payroll rate. Preliminary tax for 2026 (at least the lower of 90% of 2026 or 100% of 2025, or 105% of 2024 only for an eligible section 959AP direct-debit person whose relevant liability is neither actually nor deemed nil; authorisation/Collector-General conditions and statutory comparison adjustments matter) is due by 31 October 2026; the 2025 return and balance by the same date, extended to 18 November 2026 when both paying and filing are on ROS ([Revenue: pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx); [preliminary tax](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx)). The statutory following-year date for the 2026 return is 31 October 2027; no later ROS extension is assumed. The first-year prior-nil rule is subject to the joint-assessment exception. An unresolved special direct-debit scheme-condition outcome is nonusable. Check this point with one of our partner accountants.
- **Refunds:** PRSI overpaid (for example deducted before an A1 issued) may be reclaimed from DSP for an actual payment in error. Applications cannot be earlier than the last day of the contribution year, and must be within four years of that last day. Missing a form alone does not establish an overpayment; correct the insurance record where required.

## Penalties and interest

For the Form 11 surcharge, use the combined statutory income tax/USC/PRSI base with the applicable source-credit and proprietary-director conditions; preliminary tax does not simply reduce that base. No individual penalty assessment is computed here.

- **Late self-assessed payment:** the income-tax collection rules applied by section 30G(4) carry 0.0219% daily/part-day interest on the actual unpaid liability. A failed preliminary-tax test may accelerate the whole relevant liability from 31 October, not merely an assumed small shortfall. PAYE remittances follow their own collection/0.0274% daily regime; do not use the self-assessment rate for employer payroll arrears ([Revenue interest guidelines](https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/Guidelines-for-charging-interest-on-late-payment-20240715074235.pdf)).
- **Late Form 11:** surcharge of 5% of the tax due, up to EUR 12,695, if filed within two months after the due date; 10%, up to EUR 63,485, if later ([Revenue: pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx)).
- **No exemption evidence for an inbound worker:** Revenue's payroll rule requires the appropriate A1/certificate/52-week exemption document; do not claim a payroll exemption without the required evidence. Obtain the competent applicable-law determination separately; absence of a form alone is not the legal coordination rule ([TDM Part 02-04-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-04-01.pdf)). The original fixed assertion that a Social Welfare Inspector collects a higher-class assessment is an unverified collection-channel reference and remains nonusable here; section 21 does not prove that procedure. The actual classification/arrears decision and its challenge/payment process require their own record.
- **Missing outbound A1:** obtain the competent determination/evidence. Missing a form alone does not establish a switch to host-state coverage or prove Irish contributions were paid in error. Reclaim only an actual overpayment under the applicable refund rules.

## Cross-border points

- **Tax and social insurance follow different rules.** An employee can be taxed in one country and insured in another. Residence for tax is in [ie-cross-border](ie-cross-border.md); SARP and the PAYE Exclusion Order relieve tax, not PRSI.
- **Remote workers.** A person living in Ireland and working from home for an employer elsewhere in the EU is covered by the Irish system under Article 11(3)(a) if all the work is done here, or under Article 13 if work is split. An employer with no Irish presence then needs an Irish payroll or the Special Collection System.
- **Third-country nationals:** the original legal-residence reference does not prove that every nationality/EEA/Swiss/UK situation falls within the same coordination rules. A specific personal/material/territorial-scope determination remains nonusable here until its own conditions are established. Check this point with one of our partner accountants.
- **Class K and residence.** The Schedule 1 nonresident exception concerns self-employed contributors. It does not by itself prove a blanket resident-only rule for Chapter 5B/Class K. Apply the actual section 30E/30F and applicable-legislation conditions. A specific nonresident/source-income or overlapping-country outcome is nonusable without that determination. Check this point with one of our partner accountants.
- **Foreign unearned income** such as foreign dividends/rent can enter the reckonable-income definition where the person falls within the actual Irish Class K charge, including its age, chargeable-person and applicable-legislation conditions; do not infer coverage from Irish tax residence alone. Foreign tax credits for income tax are in [ie-foreign-tax-and-withholding](ie-foreign-tax-and-withholding.md).

## Worked examples

### Example 1: employee posted to Germany for 18 months, calendar 2026

An Irish software company posts an employee to its client's site in Munich from 1 January 2026 for an anticipated 18 months. She has been on the Irish payroll for three years. Her salary is EUR 6,500 a month, well above EUR 552 a week in every week. The company gets an A1 from DSP before she leaves.

- For this hypothetical arithmetic, assume the given A1 is valid for the period and the substantive posting conditions are satisfied, including actual Class A employment/age conditions, a genuinely normally-active Irish employer and continued employment/Irish coverage. Payroll for three years alone is not a substitute for that evidence. The posting is under 24 months and she is not replacing another posted worker, so the applicable Article 12(1) route keeps her on Irish PRSI. No German social insurance is due while the A1 runs.
- Employee PRSI: 9 months at 4.2% on EUR 6,500 is EUR 2,457.00; 3 months at 4.35% is EUR 848.25. Total EUR 3,305.25.
- Employer PRSI: 9 months at 11.25% is EUR 6,581.25; 3 months at 11.40% is EUR 2,223.00. Total EUR 8,804.25.
- Total PRSI for 2026: EUR 12,109.50, paid through Irish payroll.
- The edge case: if the client extends the project to 30 months, the posting goes past 24 months. The company must ask DSP to get Germany's agreement under Article 16 before the 24 months end, without an applicable agreed exception, the ordinary host-state rule applies beyond the qualifying posting period. The project contract alone does not extend the A1.

```oa-check
name: Posted employee, EUR 6,500 a month, Irish PRSI with A1, calendar 2026
inputs:
  monthly_pay: 6500
  months_old: 9
  months_new: 3
steps:
  - ee_old: monthly_pay * months_old * 0.042
  - ee_new: monthly_pay * months_new * 0.0435
  - employee_prsi: ee_old + ee_new
  - er_old: monthly_pay * months_old * 0.1125
  - er_new: monthly_pay * months_new * 0.114
  - employer_prsi: er_old + er_new
  - total_prsi: employee_prsi + employer_prsi
expected:
  ee_old: 2457.00
  ee_new: 848.25
  employee_prsi: 3305.25
  er_old: 6581.25
  er_new: 2223.00
  employer_prsi: 8804.25
  total_prsi: 12109.50
```

### Example 2: employee with rental income, Class K for 2026

Seán, aged 52, is a Class A employee earning EUR 60,000. He has no self-employed income. In 2026 he has net rental profit of EUR 20,000 (after expenses and capital allowances) and Irish deposit interest of EUR 1,000. He returns both on his 2026 Form 11.

- On the ordinary supplied facts, his EUR 20,000 net rental profit exceeds the PAYE side-income threshold and he is an income-tax chargeable person. His only additional income is unearned and he is under 66, so the section 30E/30F Class K9 conditions apply; filing a Form 11 alone would not prove the gateway.
- Base: EUR 20,000 plus EUR 1,000 is EUR 21,000. His EUR 60,000 salary is not a reason to import the Class S floor or minimum into K9.
- Rate: income returned through self-assessment for 2026 uses the blended rate of 4.2375%, not the two period rates.
- Class K: EUR 21,000 at 4.2375% is EUR 889.88. This uses the section 30F percentage method, without importing the Class S EUR 650 minimum.
- The edge case: had Seán been born in 1955, so over pensionable age in 2026 and born before 1 January 1958, Class K would not apply to his rent (DSP limits Class K for employees and occupational pensioners to those under 66, and section 30E itself requires the relevant K9 person to be under pensionable age), so this Class K component would be nil. His employee/payroll classification at that different age is not computed by this K9-only alternative.

```oa-check
name: Employee under 66 with rent EUR 20,000 and interest EUR 1,000, Class K 2026
inputs:
  rent: 20000
  interest: 1000
  blended_rate: 0.042375
  under_66: 1
steps:
  - unearned: rent + interest
  - class_k: round(unearned * blended_rate * under_66, 2)
  - class_k_if_born_before_1958_and_over_66: unearned * blended_rate * 0
expected:
  unearned: 21000.00
  class_k: 889.88
  class_k_if_born_before_1958_and_over_66: 0.00
```

Read the available contracts, insurance/certificate record, payroll and tax returns before asking for missing facts.

## Ask the client first

1. Where will the person live and where will they physically work, day by day, and for how long is the work expected to last?
2. Who employs and pays them, and where is that employer based and normally active? Is the person replacing someone already posted?
3. Was the person on Irish PRSI (or self-employed in Ireland) immediately before the posting, and for how long?
4. Is there already an A1, certificate of coverage or DSP exemption, and for which dates?
5. For Class K: the person's age, PRSI class (A, or B, C, D for pre-1995 public servants), any self-employed income, and the amounts of rent, dividends and interest.

## Sources

| Source | URL | Read on |
|---|---|---|
| DSP, Operational Guidelines: PRSI for those working abroad and the Special PRSI Collection System (updated 7 January 2026). Read for PRSI for people working abroad and the special collection system. | https://www.gov.ie/en/department-of-social-protection/publications/operational-guidelines-prsi-for-those-working-abroad-and-the-special-prsi-collection-system/ | 2026-10-23 |
| Regulation (EC) No 883/2004, consolidated text, Articles 11 to 13 and 16 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02004R0883-20190731 | 2026-10-23 |
| DSP, Operational Guidelines: PRSI contributions and classes (updated 6 January 2026). Read for the PRSI classes. | https://www.gov.ie/en/department-of-social-protection/publications/operational-guidelines-prsi-pay-related-social-insurance-contributions-and-classes/ | 2026-10-23 |
| DSP, PRSI Class K rates (updated 20 January 2026). Read for the 2026 Class K rates. | https://www.gov.ie/en/department-of-social-protection/publications/prsi-class-k-rates/ | 2026-10-23 |
| DSP, SW14 PRSI Contribution Rates and User Guide, January 2026. Read for the 2026 PRSI rates. | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf | 2026-10-23 |
| DSP, SW19 Rates of Payment 2026 (May 2026). Read for the 2026 benefit rates. | https://assets.gov.ie/static/documents/9c18b85f/20260520_Rates_of_Payment_Booklet_-_SW19_-_2026_May.pdf | 2026-10-23 |
| DSP, SW74 guide to PRSI for the self-employed (January 2025 edition; used only for the EUR 5,000 test and the non-resident rule). Read for the EUR 5,000 test. | https://assets.gov.ie/38671/0aa2cf3d831a4076b1b6208e1287d9f9.pdf | 2026-10-23 |
| DSP, PRSI Employer Guide, January 2026. Read for employer PRSI duties. | https://assets.gov.ie/static/documents/338359b5/20260122_PRSI_Employer_Guide_-_January_2026_-_English_Version_copy.pdf.final.pdf | 2026-10-23 |
| Social Welfare Consolidation Act 2005, section 21 (revised) | https://revisedacts.lawreform.ie/eli/2005/act/26/section/21/revised/en/html | 2026-10-23 |
| Social Welfare Consolidation Act 2005, Schedule 1 (revised). Read for the PRSI rates in Schedule 1. | https://revisedacts.lawreform.ie/eli/2005/act/26/schedule/1/revised/en/html | 2026-10-23 |
| Revenue, TDM Part 02-04-01, tax equalisation and assignee PRSI (reviewed September 2026) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-04-01.pdf | 2026-10-23 |
| Revenue, pay and file system. Read for the pay and file dates. | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx | 2026-10-23 |
| Revenue, preliminary tax. Read for the preliminary tax rule. | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx | 2026-10-23 |
| Revenue, guidelines for charging interest on late payment. Read for the daily interest rate on late tax. | https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/Guidelines-for-charging-interest-on-late-payment-20240715074235.pdf | 2026-10-23 |

### Applicable source checks, 1 December 2026

Read the independent Commission country-coverage guidance for its EU scope; SW14 printed pages 1–2 and 6–13 for the retained B/C/D/H/J/K/M class rows; Employer Guide printed pages 8–9, 11–14 and 20; TDM 02-04-01 section 6 on printed page 14; and the selected current SWCA 30A–30G clauses and relevant amendment/commencement rows. Reused the earlier completed Class S/payroll clauses and quoted 883/A1 evidence only for matching populations and periods. New posting rules expressly deferred to 2028 are not substituted into 2026. The original source dates above preserve their own provenance; they do not fill the unverified rules below.

- Commission: https://europa.eu/youreurope/citizens/work/social-security-and-benefits/country-coverage/index_en.htm (Read 2026-12-01.)
- Class K statute: https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#PARTII-CHAPVA-SEC30E (Read 2026-12-01.)
- Percentage and collection: https://revisedacts.lawreform.ie/eli/2005/act/26/revised/en/html#PARTII-CHAPVA-SEC30F (Read 2026-12-01.)
- Relevant amendment history: https://www.irishstatutebook.ie/eli/isbc/2005_26.html (Read 2026-12-01.)

### Additional domestic-rule read, 2 December 2026

Read the Law Reform Commission's administrative consolidation of SI 312/1996, displayed as updated to 1 January 2026: full articles 97–98 and the continuance annotations, for the domestic 52-contribution-week rules and their complete conditions. This is an administrative consolidation, not an authentic Gazette or a fresh read of every amendment. The separate filing/channel, bilateral, UK and provisional-decision gaps below remain nonusable. Source: https://revisedacts.lawreform.ie/eli/1996/si/312/revised/en/html.

### Not yet confirmed

Historical fixed-rule inputs, retained for audit only; unverified and nonusable:

| Unverified rule | Historical period | Year | Original citation |
|---|---|---|---|
| Bilateral posting periods: unverified/nonusable fixed-rule reference | Australia 4 years; Canada 2; Japan 5; New Zealand 2; Republic of Korea 5; Québec 2; UK (Isle of Man and Channel Islands) 3; USA 5 | 2026 | Same (DSP working abroad) |

Not yet confirmed: the ordinary Irish prior-insurance/detailed posting benchmarks (one month employee/two months self-employed); fixed bilateral periods and eligibility; the Great Britain/Northern Ireland treaty bridge and period; current EUW1/separate-form/residence-institution and two-month provisional process; monthly/SC1 collection and the specified inspector/arrears procedure. These remain unverified and nonusable; do not use them to decide coverage or file.

The earlier Class K questions are now separated from those gaps. Section 30E states the under-66 condition; a mid-year birthday allocation remains specifically nonusable. Section 30F sets the percentage/chargeable-person method; section 21's EUR 650 minimum is not imported. The original source conflict recorded 4.0125%/4.235% as DSP K-page figures: those historical numbers are not used; the statutory 9/3-month formula gives 4.125%/4.2375%.

> Contributed by OpenAccountants.
