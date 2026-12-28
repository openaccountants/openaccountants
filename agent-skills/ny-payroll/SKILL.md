---
name: ny-payroll
description: "New York employer payroll for 2026. State, New York City and Yonkers withholding (2026 NYS-50-T tables, supplemental rates 11.70% state, 4.25% city, 1.95975% Yonkers resident, 0.50% Yonkers nonresident), NYS-1 deposits under the $700 rule and the 3-day or 5-day rule, the quarterly NYS-45, unemployment insurance (2026 wage base $17,600, new employer total rate 4.1%, rated range 1.7% to 9.5%, 0.075% re-employment service fund), Paid Family Leave (0.432% to an annual cap of $411.91), disability benefits (one-half of one percent up to 60 cents a week), the general minimum wage ($17.00 New York City, Long Island and Westchester; $16.00 elsewhere) and Wage Theft Prevention Act notices. MCTMT figures live in ny-mctmt. Trigger on \"New York payroll\", \"NYS-45\", \"NYS-1\", \"IT-2104\", \"NY unemployment insurance\", \"NY PFL\", \"NY disability\", \"Wage Theft Prevention Act\". New York only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ny-payroll"
  jurisdiction: "US-NY"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# New York employer payroll, 2026: withholding, NYS-45, unemployment insurance, PFL, disability benefits and wage notices

> **Source-cited draft.** Have a qualified tax professional review payroll coverage, allocation and payments.

**Answer first.** A New York employer registers for withholding and unemployment insurance (UI) through NY Business Express, withholds state tax (and New York City or Yonkers tax where it applies) from the 2026 NYS-50-T tables, deposits withholding on Form NYS-1 once accumulated withholding reaches **USD 700**, and files Form **NYS-45** every quarter by the last day of the following month. For 2026 the UI wage base is **USD 17,600** per employee. A new employer pays **4.1%** in total (4.025% UI plus 0.075% re-employment service fund). Employees pay Paid Family Leave at **0.432%** of gross wages up to **USD 411.91** for the year, and the employer may take up to **60 cents a week** for ordinary disability benefits. The general minimum wage is **USD 17.00** an hour in New York City, Nassau, Suffolk and Westchester and **USD 16.00** in the rest of the state, [unchanged on 1 January 2027](https://www.governor.ny.gov/new-york-state-minimum-wage-2027). The employer mobility tax (MCTMT) is a separate quarterly return: see `ny-mctmt`.

**For payrolls made January 1 through December 31, 2027**, switch to the [2027 state tables](https://www.tax.ny.gov/forms/publications/wt/nys50-t-nys.htm) and NYS-50-T-Y (1/27) for both Yonkers categories. The 2026 Yonkers supplemental rates below are unconfirmed for 2027. Do not carry them forward. The [Tax Department change notice](https://www.tax.ny.gov/bus/wt/rate.htm) confirms that NYC brackets and exact methods did not change. Use [NYS-50-T-NYC (1/27)](https://www.tax.ny.gov/forms/publications/wt/nys50-t-nyc.htm). The state and city supplemental options remain 11.70% and 4.25% under the conditions below. Ask employees who used earlier worksheets or charts to give the employer a new [2027 IT-2104](https://www.tax.ny.gov/forms/current-forms/it/it2104i.htm). The [UI wage base](https://dol.ny.gov/bizserve/ui/prg/rate/wbarchive) rises to **$18,600** for 2027. Obtain the new assigned contribution rate separately.

## Scope and who this is for

Private employers with New York employees. This covers state and city withholding, deposits, quarterly reporting, unemployment insurance (UI), Paid Family Leave (PFL), disability benefits (DBL), general minimum wages and wage notices. Use `ny-mctmt` for quarterly employer mobility tax, to check Form MTA-305, household coverage and the applicable rules for each 2025 quarter. In short, test each quarter whether payroll expense for covered employees in the commuter district is [more than $312,500](https://www.tax.ny.gov/forms/publications/wt/nys50.htm). Refer federal payroll, individual returns, worker status, wage deductions, pay frequency and final pay, overtime, public employers, home care, tipped, agricultural and other industry rules.

## Ask the client first

1. **Where does each employee live (New York State, New York City, Yonkers, or out of state), and where do they work, on how many days in each place?** Use the Tax Department's Jurisdiction/Rate Lookup by address for addresses near city lines ([NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm)).
2. **Registration and UI rate.** Is the business registered for withholding and UI? What 2026 rate is on the Department of Labor rate notice? Is it a new employer?
3. **Deposit status.** How much New York State, New York City and Yonkers tax did it withhold in the calendar year before last (this sets the 3-day or 5-day rule), and has the Tax Department told it that it is a PrompTax filer?
4. **Disability and PFL insurer.** Who is the insurer, has the policy been in force with no lapse, and does the employer take the employee contributions?
5. **Work county for every employee** (for the minimum wage), and whether any employee is in a special industry.
6. **WTPA notices.** Do you have each employee’s signed acknowledgment and language confirmation? Check the template exception below. Were any bonuses or other supplemental wages paid separately from regular pay?

## The method, step by step

### Rates, bands and thresholds

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| Supplemental withholding rate, New York State (only if tax is withheld from regular wages) | 11.70% | [NYS-50-T-NYS (1/26)](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nys.pdf) |
| Supplemental withholding rate, New York City | 4.25% | [NYS-50-T-NYC (1/26)](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nyc.pdf) |
| Supplemental withholding rate, Yonkers resident | 1.95975% | [NYS-50-T-Y (1/26)](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_y.pdf) |
| Supplemental withholding rate, Yonkers nonresident | 0.50% | [NYS-50-T-Y (1/26)](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_y.pdf) |
| Yonkers resident surcharge, share of the New York State withholding | 16.75% | [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) |
| Short-period Yonkers nonresident work only, no withholding through expected local wages of | USD 3,000 a year, prorated for short tax periods | [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) |
| NYS-1 needed after the payroll that brings accumulated withholding to | USD 700 or more | [Tax Department, withholding due dates](https://www.tax.ny.gov/bus/wt/duedates.htm) |
| 3-business-day filer if required withholding in the calendar year before the previous year was | USD 15,000 or more (less: 5 business days) | [NYS-1-I](https://www.tax.ny.gov/pdf/current_forms/wt/nys1i.pdf) |
| UI taxable wage base per employee | USD 17,600 | [Labor Department wage base archive](https://dol.ny.gov/bizserve/ui/prg/rate/wbarchive) |
| UI new employer total rate (normal rate 3.4% per IA 318.12, plus subsidiary 0.625% (derived: 4.1% less 3.4% less 0.075%), plus 0.075% re-employment service fund) | 4.1% | [DOL, UI rate information](https://dol.ny.gov/unemployment-insurance-rate-information); [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) |
| UI total rate range for rated employers | 1.7% to 9.5% | [DOL, UI rate information](https://dol.ny.gov/unemployment-insurance-rate-information) |
| New employer normal rate cap | 3.4% | [Labor Department IA 318.12](https://forms.labor.ny.gov/UI/IA318.12.pdf) |
| Re-employment service fund, on taxable wages | 0.075% | [NYS-45 instructions](https://www.tax.ny.gov/pdf/current_forms/wt/nys45i.pdf) and [Labor Department service fund](https://dol.ny.gov/re-employment-service-fund-rsf) |
| UI general test (check succession separately): remuneration in a calendar quarter of | USD 300 or more | [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) |
| UI liability starts (household employers): cash wages in a calendar quarter of | USD 500 or more | [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) |
| Interest on overdue UI contributions, from the original due date (cannot be waived or reduced) | 12% a year on the unpaid balance. The monthly rule in the law is under Filing and payment. | [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) |
| PFL employee contribution, share of gross wages each pay period | 0.432% | [DFS 2026 rate decision](https://www.dfs.ny.gov/apps-and-licensing/health-insurers/pfl-rate-decision-2026-page) |
| PFL annual maximum employee contribution | USD 411.91 | [DFS 2026 rate decision](https://www.dfs.ny.gov/apps-and-licensing/health-insurers/pfl-rate-decision-2026-page) |
| PFL maximum weekly benefit (derived from 67% of the USD 1,833.63 state average weekly wage) | USD 1,228.53 | [§204(2)(a)](https://www.nysenate.gov/legislation/laws/WKC/204) and [2026 deduction notice](https://www.wcb.ny.gov/content/main/forms/PFLDocs/pfl-pay-deduction-notice-2026.pdf) |
| DBL ordinary contribution (optional for the employer) | one-half of one percent of wages, at most 60 cents a week | [WCB, disability benefits for employees](https://www.wcb.ny.gov/content/main/DisabilityBenefits/employee-disability-benefits.jsp) |
| Minimum wage, New York City, Nassau, Suffolk and Westchester, from 1 January 2026 (unchanged on 1 January 2027) | USD 17.00 an hour | [DOL, minimum wage](https://dol.ny.gov/history-minimum-wage-new-york-state) and [Governor, 2027 minimum wage](https://www.governor.ny.gov/new-york-state-minimum-wage-2027) |
| Minimum wage, rest of the state, from 1 January 2026 (unchanged on 1 January 2027) | USD 16.00 an hour | [DOL, minimum wage](https://dol.ny.gov/history-minimum-wage-new-york-state) and [Governor, 2027 minimum wage](https://www.governor.ny.gov/new-york-state-minimum-wage-2027) |
| WTPA hire notice damages, subject to conditions below | USD 50 per work day of violation per worker | [§198(1-b)](https://www.nysenate.gov/legislation/laws/LAB/198) and [DOL, WTPA fact sheet](https://dol.ny.gov/p715-wage-theft-prevention-act) |
| WTPA pay statement damages, subject to conditions below | USD 250 per work day of violation per worker | [§198(1-d)](https://www.nysenate.gov/legislation/laws/LAB/198) and [DOL, WTPA fact sheet](https://dol.ny.gov/p715-wage-theft-prevention-act) |

### Steps

1. Use NY Business Express for UI, withholding and wage registration. Report each new hire within 20 calendar days after the first day of compensated services. Apply the same deadline to ordinary rehires after at least 60 consecutive days apart. For commission-only work use the first day eligible to earn commissions. Electronic reporting uses two monthly transmissions if needed, 12–16 calendar days apart. For a newly hired non-US resident visa employee the clock starts with SSN receipt. Refer seasonal returns and layoff recalls at exactly 60 days because the specific recall wording differs. [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm).
2. Collect IT-2104. Encourage employees who used a pre-2026 worksheet or Part 5 or 6 charts to check their 2026 allowances or additional withholding on a new certificate under the [2026 instructions](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nys.pdf). If missing, an employer may use allowances on a W-4 from 2019 or earlier, or zero for a W-4 from 2020 onward. Send the Department copies for more than 14 allowances or an IT-2104-E exemption with usual earnings above $200 weekly. Include written support received for that exemption. [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm).
3. Test for a New York office or business activity. Outside employers neither incorporated nor licensed in New York and without an office or business there have no New York withholding duty merely because of employee residence. If they agree to withhold, New York’s withholding rules apply. Household withholding is voluntary by agreement. For covered employers withhold on all wages for state residents and apply city withholding to NYC residents even working elsewhere. [Nonresidents of New York City](https://www.tax.ny.gov/pit/file/nonresident-faqs.htm) are not liable for its personal income tax, so do not withhold city tax from them. For a state resident, reduce state withholding by the income tax that another state, its political subdivisions or DC requires the employer to withhold. This adjustment applies only to state withholding. Check city residence separately from work location. [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm).
4. For nonresidents, withhold on wages for services in the state or Yonkers. Check the Yonkers short-period exception in the table first. It removes both withholding and the certificate requirement for that city. For work partly in either jurisdiction, allocate each jurisdiction’s workdays over total workdays, excluding nonworking days. Entirely volume-based pay follows relative business volume. Obtain IT-2104.1 and adjust estimates during the year. Reject a zero allocation where some pay relates to local services. Recalculate if you know or have reason to believe a certificate is unreliable. Without a valid certificate or adequate current records, withhold on all wages for that jurisdiction. Refer telework for convenience-of-the-employer review. Check the separate short-term policy for nonresidents based outside the state expecting 14 or fewer New York workdays in the calendar year. Yonkers residents owe the surcharge wherever working. [NYS-50, parts I–K](https://www.tax.ny.gov/forms/publications/wt/nys50.htm).
5. Apply the correct year, locality, filing status, frequency and allowances to the wage tables or exact method. In 2026 use [state](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nys.pdf), [NYC](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nyc.pdf) and [Yonkers](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_y.pdf) publications. Undivided wages and bonuses are one regular payment. For separately paid or identified bonuses use the flat option only if withholding on regular pay. Otherwise combine with the latest regular pay this year, compute on the total and deduct tax already withheld. This aggregate method is also available where the flat option is permitted.

## Boundary and exception table

### UI and quarterly wage reporting

- General liability begins on the first day of the quarter reaching $300 of remuneration, or on succession to a liable business. For household service in the employer’s New York home the test is $500 of quarterly cash wages. Check special classes separately. Deducting UI contributions from employee pay is a misdemeanor. [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm).
- Track each employee’s annual taxable wages. Report the quarter’s excess on NYS-45 Part A line 2. From 2026 the January 1 adjustment uses 18% of the state average annual wage rounded up to the next $100, with no reduction in that average. [NYS-45](https://www.tax.ny.gov/pdf/current_forms/wt/nys45i.pdf) and [IA 318.12](https://forms.labor.ny.gov/UI/IA318.12.pdf).
- For 2026, check whether liability including predecessors was under five completed quarters at December 31, 2025. The new-employer normal rate is 3.4%. The [DOL total](https://dol.ny.gov/unemployment-insurance-rate-information) includes the subsidiary component and [service fund](https://dol.ny.gov/re-employment-service-fund-rsf). Do not add the fund twice or use it for FUTA credit. Obtain the actual rate from Labor. If the account lacks a rate, the [return instructions](https://www.tax.ny.gov/pdf/current_forms/wt/nys45i.pdf) describe a 9.9% default (9.825% plus 0.075%) and credit for overpayment. Guessing lower can leave a balance.

### PFL, disability and minimum wages

- Generally an employer with at least one employee on 30 workdays in the calendar year becomes covered four weeks after day 30. Days need not be consecutive. A successor to a covered employer is covered immediately. Check policy evidence. [Post Form DB-120](https://www.wcb.ny.gov/content/main/DisabilityBenefits/employers-rights-responsibilities.jsp) (disability coverage) and Form PFL-120 (Paid Family Leave coverage) in the business. Both come from the disability benefits insurer. PFL generally rides on DBL. Unless self-insured, pay the [PFL premium](https://paidfamilyleave.ny.gov/employer-responsibilities-and-resources) through your broker or insurer. Confirm a waiver before excluding seasonal or part-time workers. [Board coverage](https://www.wcb.ny.gov/content/main/coverage-required-db.jsp).
- Stop PFL deductions at the annual cap. For 2026 and 2027, [WCL §204(2)(a)](https://www.nysenate.gov/legislation/laws/WKC/204) provides eligible employees with up to 12 weeks in any 52-week period. The [employee notice](https://www.wcb.ny.gov/content/main/forms/PFLDocs/pfl-pay-deduction-notice-2027.pdf) confirms job protection for this paid leave. The weekly benefit is 67% of the employee’s average weekly wage, capped at 67% of the state average. The minimum is $100 a week. If wages at the time of leave are under $100 a week, the employee receives those full wages instead. The [NYS-50 income chart](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) includes premiums in UI, wage reporting and withholding and excludes benefits for those purposes. Deduct PFL premiums from [after-tax wages](https://www.tax.ny.gov/pit/file/paid_family_leave.htm) and report them on Form W-2 in box 14a as NYS PFL (box 14 before tax year 2026). Refer other questions on the tax treatment of premiums and benefits. [2026 notice](https://www.wcb.ny.gov/content/main/forms/PFLDocs/pfl-pay-deduction-notice-2026.pdf).

**Paid Family Leave from January 1, 2027.** For covered employees, apply [the 2027 decision](https://www.dfs.ny.gov/apps-and-licensing/health-insurers/pfl-rate-decision-2027-page) at 0.452% of wages each pay period. Stop at $451.81 for the calendar year. For comparison, the [2026 decision](https://www.dfs.ny.gov/apps-and-licensing/health-insurers/pfl-rate-decision-2026-page) sets 0.432% and $411.91. The [2027 employee notice](https://www.wcb.ny.gov/content/main/forms/PFLDocs/pfl-pay-deduction-notice-2027.pdf) gives a state average weekly wage of $1,922.25. At 67%, the weekly benefit ceiling works out to $1,287.91 to the nearest cent. The annual payroll cap and the weekly benefit ceiling serve different purposes.

**Construction employees from January 1, 2027.** [WCL §201(25)](https://www.nysenate.gov/legislation/laws/WKC/201) covers construction, demolition, reconstruction, excavation, rehabilitation, repairs, renovations, alterations or improvements for multiple employers under a collective bargaining agreement. For this group, [§203](https://www.nysenate.gov/legislation/laws/WKC/203) tests whether the employee worked the employer’s normal work week for at least 26 of the last 39 weeks with covered employers that signed a collective bargaining agreement. Check eligibility with the covered employer immediately before leave. Construction workers who qualified under that 26-of-39 test and return from an agreed, specified unpaid absence or unpaid vacation with the same or a different employer qualify immediately under that provision. After layoff with unemployment benefits, check the 26-of-39 test again on return. Confirm coverage, work records and the applicable procedure before deciding any claim. Keep the pre-2027 rules for earlier leave.

- DBL ordinarily pays 50% of average weekly wages over the last eight weeks worked, capped at $170 weekly, up to 26 weeks in 52. Employees cannot collect DBL and PFL at the same time. Together the two leaves cannot exceed 26 weeks in any 52-week period. With combined weekly wages above $120 across jobs, employees can request proportional contributions within the ordinary combined $0.60 weekly limit. Certain accepted plans permit larger agreed contributions related to benefits. [DBL](https://www.wcb.ny.gov/content/main/DisabilityBenefits/employee-disability-benefits.jsp).
- Apply the general minimum by work location. Keep the [2026 schedule](https://dol.ny.gov/history-minimum-wage-new-york-state) for 2026. **The general minimum wage does not change on January 1, 2027.** It stays at [$17.00 in New York City, Long Island and Westchester and $16.00 in the rest of the state](https://www.governor.ny.gov/new-york-state-minimum-wage-2027). The reason is a pause in the law. [Labor Law §652(1-b)](https://www.nysenate.gov/legislation/laws/LAB/652) indexes the minimum wage each January 1 from 2027, but paragraph (d) allows no increase for the following year if any one of three tests is met. The state says one was met for 2027. The [Governor’s bill memorandum](https://www.governor.ny.gov/sites/default/files/2026-10/gpb_44_minimum_wage_rates-memo.pdf) identifies the jobs test. The Governor has proposed new rates from March 1, 2027 ($17.60 and $16.55). That is a proposal, not law, and needs the Legislature’s approval. Check its status before running March payroll. Home care aide rates are separate and do rise on January 1, 2027, to [$20.00 and $19.00](https://www.governor.ny.gov/new-york-state-minimum-wage-2027). Check the applicable industry wage order before running payroll.
- **How the yearly adjustment works in later years.** The Commissioner must publish the rates by October 1 for the following January. Use the published rates. The law increases the current regional minimum by the rate of change in the average of the three most recent consecutive August–July periods, each compared with its preceding 12 months, using the unadjusted Northeast CPI-W or successor, and rounds the adjusted wage to the nearest five cents. It pauses the following year’s increase, for at most two consecutive years, if the latest annual index change is negative, the July-ending three-month average of the state’s seasonally adjusted U-3 unemployment rate rises at least 0.5 percentage point above its low in the prior 12 months, or seasonally adjusted state nonfarm employment in July falls below both April and January. Do not estimate an hourly rate from these tests.

### Wage notices

At hire, give each employee a [written pay notice](https://dol.ny.gov/notice-pay-rate). Include pay rates and basis, regular payday, employer legal and trade names, main business address, different mailing address if any, phone and wage allowances. For nonexempt employees include regular hourly and overtime rates. Each time, obtain a signed, dated acknowledgment with the employee’s language confirmation and give them a copy. Use English and their primary language for both documents. English suffices if Labor offers no template in that language.

Under [Labor Law §195(2)](https://www.nysenate.gov/legislation/laws/LAB/195), notify employees of changes in writing at least seven calendar days beforehand unless the wage statement shows the changes. [Give written advance notice](https://dol.ny.gov/p715-wage-theft-prevention-act) of reductions and give notice of every hospitality rate change.

Each payday, show dates covered, employee name, employer name, address and phone, rates and basis, gross and net pay, itemized deductions, allowances and credits. Include regular and overtime hours and rates for nonexempt employees, and each piece rate and the number of pieces completed at that rate for pieceworkers. Explain calculations in writing on request. Keep notices, acknowledgments and accurate, contemporaneous weekly payroll records for at least six years. Record the amount of sick leave provided to each employee. Check additional requirements for prevailing wage supplements, home care benefits and railroad employees.

**Posting and exit notices.** Under [§195(5)–(6)](https://www.nysenate.gov/legislation/laws/LAB/195), give employees the policy on sick leave, vacation, personal leave, holidays and hours in writing or post it publicly. Within five working days after termination, give written notice of the exact termination date and the cancellation date of related benefits.

- For workers covered by [§661](https://www.nysenate.gov/legislation/laws/LAB/661), prominently post the Commissioner’s digest and summary of the minimum wage law or applicable wage order, plus any required extra copies.
- Under [§201](https://www.nysenate.gov/legislation/laws/LAB/201), prominently display the Commissioner’s required copies or abstracts on each floor in the required language. Make them available on the employer’s website or by email and notify employees of electronic availability. Provide the same electronic access to other documents that state or federal law requires employers to post at work.

**Civil damages.** [Labor Law §198(1-b) and (1-d)](https://www.nysenate.gov/legislation/laws/LAB/198) counts work days of violation. In the employee’s own action the damages cap is $5,000 per employee for each category, separate from costs and reasonable attorney fees. The hire-notice claim tests whether the employee received the required notice within ten business days of starting. The duty still applies at hire. The statement claim has a separate trigger for failure to provide a required pay statement.

Complete and timely payment of all wages due is an affirmative defense. Refer any reasonable good-faith defense to counsel. The statement defense specifically cites §195(1)(e) on temporary help firms. For ordinary wage underpayment, §198(1-a) generally allows the Commissioner up to 100% of the unpaid wages in liquidated damages and sets damages at 100% of the unpaid wages in a successful court action, subject to the employer’s good-faith defense. Refer willful §194 violations and §191(1)(a) pay-frequency claims for separate rules.

### Payrolls for 2025

Use the original pay-year tables and rate notice. [UI base](https://dol.ny.gov/bizserve/ui/prg/rate/wbarchive) was $12,800. [PFL](https://www.wcb.ny.gov/content/main/PressRe/paid-family-leave-2025.jsp) was 0.388% up to $354.53. The [general minimum](https://dol.ny.gov/history-minimum-wage-new-york-state) was $16.50 in NYC, Nassau, Suffolk and Westchester and $15.50 elsewhere.

### Defaults when a fact is missing

| Missing fact | Default, and flag it |
| --- | --- |
| UI rate for a new employer | [4.1% total for 2026](https://dol.ny.gov/unemployment-insurance-rate-information), until the Department of Labor’s notice arrives. The [NYS-45 web application](https://www.tax.ny.gov/pdf/current_forms/wt/nys45i.pdf) fills in 9.9% if the account has no rate on record |
| 3-day or 5-day status | [5 business days for a new employer](https://www.tax.ny.gov/bus/wt/duedates.htm). Otherwise ask for the withholding total two years back |
| Employee’s IT-2104 | [Zero allowances (W-4 for 2020 or later) or the W-4 allowances (W-4 for 2019 or earlier)](https://www.tax.ny.gov/forms/publications/wt/nys50.htm). Ask for an IT-2104 |
| Whether the employer takes the DBL contribution | Assume it does not, because it is [allowed but not required](https://www.wcb.ny.gov/content/main/DisabilityBenefits/employee-disability-benefits.jsp). Ask |
| Employee’s work county | Do not guess the minimum wage region. Ask |

## Worked cases

These illustrations assume confirmed rates and ordinary covered employers. The 2025 comparison changes the base only. PFL figures illustrate the annual total before paycheck rounding. Apply the rate each pay period and track the running cap. Case 1 assumes at least $2,600 of second-quarter wages. [UI](https://dol.ny.gov/unemployment-insurance-rate-information), [fund](https://dol.ny.gov/re-employment-service-fund-rsf), [2026 PFL rate](https://www.dfs.ny.gov/apps-and-licensing/health-insurers/pfl-rate-decision-2026-page), [2026 deduction notice](https://www.wcb.ny.gov/content/main/forms/PFLDocs/pfl-pay-deduction-notice-2026.pdf), [deposit rules](https://www.tax.ny.gov/bus/wt/duedates.htm), [state](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nys.pdf), [Yonkers](https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_y.pdf).

**Case 1, UI and PFL for a new employer in 2026.** A new employer pays one employee USD 60,000 in 2026 (USD 1,153.85 a week, under the state average weekly wage of USD 1,833.63). Its UI rate is 4.025% plus 0.075% for the re-employment service fund. Only the first USD 17,600 is subject: UI USD 17,600 x 4.025% = USD 708.40; fund USD 17,600 x 0.075% = USD 13.20; total USD 721.60 (the same as 4.1% of USD 17,600). Under the 2025 base of USD 12,800 the same 4.1% would have cost USD 524.80. If USD 15,000 is paid in Q1, Q1 taxable wages are USD 15,000 and Q2 taxable wages are the remaining USD 2,600; later wages are excess wages on line 2 of Part A. The employee's PFL is 0.432% of USD 60,000 = USD 259.20, under the USD 411.91 cap. A colleague paid USD 120,000 would reach the cap: 0.432% x USD 120,000 = USD 518.40, so deductions stop once USD 411.91 has been taken.

```oa-check
name: New York UI for a new employer and PFL, 2026
inputs:
  wages: 60000
  high_wages: 120000
  wage_base: 17600
  ui_rate: 0.04025
  rsf_rate: 0.00075
  pfl_rate: 0.00432
  pfl_cap: 411.91
steps:
  - taxable: min(wages, wage_base)
  - ui: taxable * ui_rate
  - rsf: taxable * rsf_rate
  - total_ui: ui + rsf
  - ui_2025_base: min(wages, 12800) * 0.041
  - pfl: min(wages * pfl_rate, pfl_cap)
  - pfl_high: min(high_wages * pfl_rate, pfl_cap)
expected:
  taxable: 17600
  ui: 708.40
  rsf: 13.20
  total_ui: 721.60
  ui_2025_base: 524.80
  pfl: 259.20
  pfl_high: 411.91
```

**Case 2, a decision: when must this week's withholding be deposited?** An employer withheld USD 14,500 of New York State and New York City tax in 2024 (the calendar year before the previous year, for 2026). That is under USD 15,000, so it is a 5-business-day filer for 2026. Its weekly payroll withholds USD 450. After week 1 the accumulated tax is USD 450: under USD 700, so no NYS-1 yet. After week 2 it is USD 900: USD 700 or more, so file NYS-1 and pay within 5 business days of that payroll, then start the count again. Had 2024 withholding been USD 15,000 or more, the deadline would be 3 business days. Decision: deposit USD 900 after the week-2 payroll, within 5 business days. A USD 10,000 bonus paid in its own check to a Yonkers resident whose regular pay is taxed can use the flat rates: state USD 10,000 x 11.70% = USD 1,170; Yonkers resident USD 10,000 x 1.95975% = USD 195.98.

```oa-check
name: NYS-1 deposit decision and flat supplemental withholding, 2026
inputs:
  withheld_two_years_back: 14500
  weekly_withholding: 450
  bonus: 10000
steps:
  - is_3_day_filer: min(1, floor(withheld_two_years_back / 15000))
  - deposit_days: 5 - 2 * is_3_day_filer
  - after_week_1: weekly_withholding
  - after_week_2: weekly_withholding * 2
  - nys1_due_after_week_2: min(1, floor(after_week_2 / 700))
  - state_supplemental: bonus * 0.117
  - yonkers_supplemental: round(bonus * 0.0195975, 2)
expected:
  is_3_day_filer: 0
  deposit_days: 5
  after_week_1: 450
  after_week_2: 900
  nys1_due_after_week_2: 1
  state_supplemental: 1170.00
  yonkers_supplemental: 195.98
```

Further illustrations kept from the earlier version: an employee paid USD 1,000 a week has PFL of USD 4.32 a week and a DBL deduction of USD 0.60 (one-half of one percent would be USD 5.00, over the limit); a part-time employee paid USD 100 a week has a DBL deduction of USD 0.50. A general worker in Nassau County is owed at least USD 17.00 an hour in 2026 (USD 16.50 in 2025); the same job in Albany USD 16.00 (USD 15.50 in 2025).

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-NYP-REMOTE | An employee lives or works outside New York, works remotely, or moved during the year | Refer to `us-multi-state-residency-and-allocation`; never guess an allocation percentage |
| R-NYP-MULTIUI | Which state's UI covers a worker in more than one state | Refer: localization tests need the facts |
| R-NYP-TABLES | Asked to compute withholding from the return rate schedules | Refuse: use the NYS-50-T tables or exact calculation method for the right year |
| R-NYP-LABOR | Worker classification, overtime exemptions, industry minimum wages, WTPA litigation | Refer to an employment lawyer |
| R-NYP-DOL | PrompTax enrolment, successor employer UI transfers, voluntary UI contributions, UI rate disputes | Refer to the Department of Labor or the Tax Department |
| R-NYP-OPEN | A figure not yet confirmed (the 2025 new employer UI rate; the 2027 UI contribution rate) | Say so; do not guess |

## Filing and payment

- [NYS-1](https://www.tax.ny.gov/bus/wt/duedates.htm) is triggered when accumulated withholding reaches $700. If multiple payrolls occur Sunday through Saturday, filing can wait until the last payroll in the week. If a quarter ends between them, settle at least $700 after that quarter’s last payroll. Pay a remaining amount under $700 or an entire quarter under $700 with [NYS-45](https://www.tax.ny.gov/pdf/current_forms/wt/nys1i.pdf).
- For the ordinary deadline compare required withholding two calendar years back with $15,000. Below it allow five business days after the triggering payroll, otherwise three. New employers start on five until notified. Qualifying higher education organizations and health providers under Tax Law §9(a)(2) and (4) use five. The Department notifies the largest filers to use PrompTax and its own schedule. They cannot use NYS-1 Web File. [NYS-1 instructions](https://www.tax.ny.gov/pdf/current_forms/wt/nys1i.pdf), [NYS-50, parts AA–BB](https://www.tax.ny.gov/forms/publications/wt/nys50.htm). [Due dates](https://www.tax.ny.gov/bus/wt/duedates.htm).
- [NYS-45](https://www.tax.ny.gov/pdf/current_forms/wt/nys45i.pdf) and NYS-1 should be filed and paid electronically. [NYS-50, part AA](https://www.tax.ny.gov/forms/publications/wt/nys50.htm) requires this when the employer prepares the documents without professional tax help, uses a computer to prepare, document or calculate the filing, and has broadband. Check preparer rules or exemption status before using paper. Combined filers complete A, B and C together. UI-only filers complete A and C boxes a–f. Withholding-only filers complete B and C boxes a–e and g–j. Enter zeros in inapplicable tax fields. For a required return with no payroll complete A and B and enter zero on C line 24. Seasonal status requires at least one quarter without wage payments subject to withholding and UI because of the seasonality of the business. Check the box to claim it, skip subsequent quarters that year without covered wages, check the box on each required return and file at least once each year. Due April 30, July 31, October 31 and January 31, next business day if weekend or legal holiday. No extension. [Calendar](https://www.tax.ny.gov/bus/wt/duedates.htm).
- Since March 2025 separate state, NYC and Yonkers withholding for each employee in Part C. For amendments submit a complete new filing, including all employee records, and retain the original payroll date on NYS-1. NYS-45-X and NYS-45-ATT are discontinued. Fourth-quarter overpayments are refunded without cross-year credit. [Reporting changes](https://www.tax.ny.gov/bus/wt/changes-2025/default.htm). Report federal wage or withholding audit changes within 90 days after final determination. Use NYS-45 for a previously unfiled period or a complete amended NYS-45 for a filed one. Attach the final federal determination. [NYS-45](https://www.tax.ny.gov/pdf/current_forms/wt/nys45i.pdf).
- Keep employment tax records at least four years. For withholding, count from the later of the tax due date and payment. Keep nonresident allocation records. For information returns, count from the return due date. NYS-50 describes late UI interest as 12% annually from the due date and nonwaivable. [Labor Law §570(3)](https://www.nysenate.gov/legislation/laws/LAB/570) sets it at 1% of the unpaid contributions for each month in default. Twelve full months on an unchanged balance give 12%. Check partial months separately. The separate interest assessment surcharge was [last assessed in 2024](https://www.tax.ny.gov/forms/publications/wt/nys50.htm). Check any later bill against the Department of Labor’s notice. Contributions more than 60 days late lose experience credit. Mandatory electronic filing violations can cost $50 per paper document and $50 for omitted electronic payment, plus applicable filing penalties. A responsible person’s willful withholding failure can cost the tax plus interest. A baseless statement reducing withholding carries $500 per statement, waived where liability does not exceed credits including withholding and estimates. [NYS-50](https://www.tax.ny.gov/forms/publications/wt/nys50.htm). For other withholding amounts use the Tax Department’s [penalty and interest calculator](https://www.tax.ny.gov/bus/wt/penalties.htm).
- Missing DBL/PFL insurance can cost up to 0.5% of payroll for the lapse plus up to $500 per period, and the greater of Special Fund claims or 1% of payroll for the period. The failure to insure is a misdemeanor. A first violation can mean a $100–$500 fine, up to a year in prison or both. Repeat violations within five years can bring higher fines. Sole proprietors, partners and corporate presidents, secretaries and treasurers can face personal liability. Refer criminal exposure immediately. [Coverage penalties](https://www.wcb.ny.gov/content/main/DisabilityBenefits/penalties-no-coverage.jsp).

## Completion checklist

Reconcile registration, local addresses, work records, certificates, annual wage bases, rate notices, gross pay and deductions, quarter deposits, covered employees and amendments. Reconcile NYS-45 Part B to the NYS-1 deposits. Confirm the employer elected DBL deductions before taking any. Confirm DB-120 and PFL-120 are posted. Confirm pay rates meet the regional minimum wage. Test MCTMT each quarter with `ny-mctmt`. Retain dated notices and policy and payment confirmations.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Read for registration, scope, allocation, deadlines and penalties | https://www.tax.ny.gov/forms/publications/wt/nys50.htm | 2026-12-19 |
| Read for 2026 state payroll | https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nys.pdf | 2026-12-19 |
| Read for 2026 NYC payroll | https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_nyc.pdf | 2026-12-19 |
| Read for 2026 Yonkers payroll | https://www.tax.ny.gov/pdf/publications/withholding/nys50_t_y.pdf | 2026-12-19 |
| Read for deposit and quarterly dates | https://www.tax.ny.gov/bus/wt/duedates.htm | 2026-12-19 |
| Read for quarter residuals | https://www.tax.ny.gov/pdf/current_forms/wt/nys1i.pdf | 2026-12-19 |
| Read for filing, wage base and account fallback | https://www.tax.ny.gov/pdf/current_forms/wt/nys45i.pdf | 2026-12-19 |
| Read for 2026 assigned rates | https://dol.ny.gov/unemployment-insurance-rate-information | 2026-12-19 |
| Read for service fund | https://dol.ny.gov/re-employment-service-fund-rsf | 2026-12-19 |
| Read for March 2025 reporting changes | https://www.tax.ny.gov/bus/wt/changes-2025/default.htm | 2026-12-19 |
| 2026 contribution decision and employee notice, including state average wage | https://www.dfs.ny.gov/apps-and-licensing/health-insurers/pfl-rate-decision-2026-page and https://www.wcb.ny.gov/content/main/forms/PFLDocs/pfl-pay-deduction-notice-2026.pdf | 2026-12-20 |
| Read for disability benefits and contributions | https://www.wcb.ny.gov/content/main/DisabilityBenefits/employee-disability-benefits.jsp | 2026-12-19 |
| Read for coverage and waivers | https://www.wcb.ny.gov/content/main/coverage-required-db.jsp | 2026-12-19 |
| Read for noncoverage penalties | https://www.wcb.ny.gov/content/main/DisabilityBenefits/penalties-no-coverage.jsp | 2026-12-19 |
| Read for 2025 PFL | https://www.wcb.ny.gov/content/main/PressRe/paid-family-leave-2025.jsp | 2026-12-19 |
| Read for minimum wage history | https://dol.ny.gov/history-minimum-wage-new-york-state | 2026-12-19 |
| 2027 minimum wage unchanged, home care rates and March 2027 proposal | https://www.governor.ny.gov/new-york-state-minimum-wage-2027 | 2026-12-24 |
| Labor Law §652(1-b), yearly adjustment and pause tests | https://www.nysenate.gov/legislation/laws/LAB/652 | 2026-12-24 |
| Governor’s program bill 44 memorandum, which pause test was met | https://www.governor.ny.gov/sites/default/files/2026-10/gpb_44_minimum_wage_rates-memo.pdf | 2026-12-24 |
| Read for the interest assessment surcharge and the mobility tax threshold | https://www.tax.ny.gov/forms/publications/wt/nys50.htm | 2026-12-24 |
| Read for posting Forms DB-120 and PFL-120 | https://www.wcb.ny.gov/content/main/DisabilityBenefits/employers-rights-responsibilities.jsp | 2026-12-24 |
| Read for obtaining and paying for Paid Family Leave cover | https://paidfamilyleave.ny.gov/employer-responsibilities-and-resources | 2026-12-24 |
| Read for after-tax Paid Family Leave premiums and Form W-2 | https://www.tax.ny.gov/pit/file/paid_family_leave.htm | 2026-12-24 |
| Read for New York City nonresidents | https://www.tax.ny.gov/pit/file/nonresident-faqs.htm | 2026-12-24 |
| Read for the penalty and interest calculator | https://www.tax.ny.gov/bus/wt/penalties.htm | 2026-12-24 |
| Read for new employer components and wage base | https://forms.labor.ny.gov/UI/IA318.12.pdf | 2026-12-19 |
| Labor Law §195, pay notices, statements, records and termination | https://www.nysenate.gov/legislation/laws/LAB/195 | 2026-12-21 |
| Labor Law §198, civil remedies and defenses | https://www.nysenate.gov/legislation/laws/LAB/198 | 2026-12-21 |
| Labor Law §661, wage records and postings | https://www.nysenate.gov/legislation/laws/LAB/661 | 2026-12-21 |
| Labor Law §201, display locations and electronic availability | https://www.nysenate.gov/legislation/laws/LAB/201 | 2026-12-21 |
| Read for notice and statement rules | https://dol.ny.gov/p715-wage-theft-prevention-act | 2026-12-19 |
| Read for pay notice content | https://dol.ny.gov/notice-pay-rate | 2026-12-19 |
| Read for 2027 UI base | https://dol.ny.gov/bizserve/ui/prg/rate/wbarchive | 2026-12-19 |
| Read for 2027 state withholding | https://www.tax.ny.gov/forms/publications/wt/nys50-t-nys.htm | 2026-12-19 |
| Read for 2027 certificates | https://www.tax.ny.gov/forms/current-forms/it/it2104i.htm | 2026-12-19 |
| Read for 2027 city withholding | https://www.tax.ny.gov/forms/publications/wt/nys50-t-nyc.htm | 2026-12-19 |
| Read for 2027 state and Yonkers effective dates | https://www.tax.ny.gov/bus/wt/rate.htm | 2026-12-19 |
| Paid Family Leave contribution and state average for 2027 | https://www.dfs.ny.gov/apps-and-licensing/health-insurers/pfl-rate-decision-2027-page and https://www.wcb.ny.gov/content/main/forms/PFLDocs/pfl-pay-deduction-notice-2027.pdf | 2026-12-20 |
| Construction employee definition and eligibility from January 2027 | https://www.nysenate.gov/legislation/laws/WKC/201 and https://www.nysenate.gov/legislation/laws/WKC/203 | 2026-12-20 |
| Weekly family leave amount, floor and duration | https://www.nysenate.gov/legislation/laws/WKC/204 | 2026-12-20 |

Not yet confirmed: 2025 new employer percentage, 2027 UI rate, construction leave administration, Yonkers 2027 supplemental percentages, other posting requirements and premium tax treatment beyond the NYS-50 chart and the after-tax deduction. Obtain applicable official terms before use. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ny-payroll` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ny-payroll. If neither is available, confirm every figure against the official source pages cited above before relying on it.
