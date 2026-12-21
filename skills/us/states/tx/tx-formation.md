---
name: tx-formation
description: "Prepare an ordinary Texas LLC or for-profit corporation filing, or register an existing non-Texas LLC or corporation, for 2026. Current SOSPortal preparation, USD 300 formation and USD 750 foreign-registration fees, name and registered-office checks, initial Comptroller correspondence and conditional franchise-tax/PIR workflow. Distinguishes registration duty, tax nexus, permit presumptions, statutory revenue and report years. Preserves series, legal effectiveness, termination, BOI and personal-liability topics with explicit holds where unproved; two original fee/nexus cases remain conditional. Trigger on Texas LLC, Certificate of Formation, foreign LLC Texas, Form 205, Form 304, registered agent and Public Information Report."
version: "1.2"
jurisdiction: US-TX
tax_year: 2026
last_updated: 2026-12-21
depends_on:
  - tx-franchise-tax
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: formation
type: situation-rules
---

# Texas entity formation and registration, 2026

> **Source and review history.** The original Guide recorded research on 13 November 2026 and described itself as an unreviewed source-cited draft. That is historical provenance, not a new professional attestation. The current ordinary preparation route below uses the Texas Secretary of State’s public instructions and fee schedule actually read on 12 December 2026, together with completed 27 November franchise-tax proof. A Texas-licensed adviser must resolve uncertain legal entity, registration-duty or document-authority questions; this Guide does not form an entity, make a declaration or certify an accepted filing.

**Answer first.** For the ordinary types below, the [current SOS fee schedule](https://www.sos.texas.gov/business/fee-schedule) charges **USD 300** for a Texas LLC or for-profit corporation certificate, and **USD 750** for a non-Texas LLC or corporation registration. Determine the entity type and whether Texas registration is actually required before choosing a filing. Use the current public preparation route, then the official SOSPortal; an instruction or paid fee is not proof of acceptance or legal effectiveness. Ordinary LLCs and corporations have no annual SOS report under the current agency instructions; their separately established Comptroller duties can still require a PIR even without tax. Apply the full nexus, entity, revenue and report-year conditions below. Do not infer federal BOI relief, a liability shield or a tax exemption from a Texas filing.

## Who this applies to

In scope: a founder, owner or adviser forming a Texas LLC, series LLC or for-profit corporation, or registering an LLC or corporation formed elsewhere to transact business in Texas, in 2026: the Secretary of State filing and fee, the registered agent, the link to the Comptroller, the annual information report, nexus for franchise tax, and the choice of state.

Out of scope, and where it goes:

| Topic | Skill |
| --- | --- |
| Franchise tax computation, the no tax due test, E-Z and Long Form | `tx-franchise-tax` |
| Texas sales and use tax permit | the Texas sales tax skill named in this folder's README |
| Employer registration with the Texas Workforce Commission | `tx-payroll` |
| Federal classification (Form 8832) and the S corporation election (Form 2553) | `us-s-corp-election-decision` |
| A foreign-owned single-member LLC's Form 5472 | `us-form-5472-foreign-owned-us` |
| Formation rules of other states | `us-state-formation-matrix` |
| Nonprofit corporations, professional entities needing licensing-board approval, limited partnerships beyond a mention | Refer (see "When to refuse or refer") |

## Rates, bands and thresholds

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| Certificate of Formation, LLC (Form 205) | USD 300; ordinary Texas LLC (fee schedule lists Form 205) | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Certificate of Formation, for-profit corporation (Form 201) | USD 300; ordinary for-profit corporation (Form 201) | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Registration of a foreign LLC (Form 304) | USD 750; ordinary foreign LLC (Form 304), plus applicable late filing fee | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Registration of a foreign corporation (Form 301) | USD 750; ordinary foreign corporation (Form 301), plus applicable late filing fee | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Certificate of formation or foreign registration, limited partnership | USD 750 in the stated schedule categories; LP procedure is outside the ordinary method | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Certificate of amendment (corporation; same fee for an LLC) | USD 150 for the stated ordinary entity; special-type fees differ | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Statement of change of registered office or agent (Form 401) | USD 15 for the ordinary entity; nonprofit/cooperative fees differ | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Certificate of termination (corporation; same fee for an LLC) | USD 40 for an ordinary TEXAS entity; foreign withdrawal/termination is a different USD 15 category | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Name reservation | USD 40 initial or renewal | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Certificate of merger or conversion | USD 300 PLUS any filing fee for a Texas entity created by EITHER transaction | [Current SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule) |
| Delayed effective date, where permitted | Up to 90 days after signing. State the delay in the filing itself. A cover letter does not suffice. | [Texas SOS, filing date and time FAQ](https://www.sos.texas.gov/faq-library?page=6) |
| Franchise tax no tax due threshold (2026 and 2027 reports) | USD 2,650,000 annualized total revenue | [Texas Comptroller, franchise tax](https://comptroller.texas.gov/taxes/franchise/) |
| Franchise tax nexus for an out-of-state taxable entity | Texas gross receipts of USD 500,000 or more in the federal income tax accounting period establish economic nexus even without physical presence. Check physical presence and the use-tax permit separately. | [Comptroller, Remote Sellers, franchise tax section](https://comptroller.texas.gov/taxes/sales/remote-sellers.php) |
| Late Public Information Report (PIR) or Ownership Information Report (OIR) | The USD 50 late-report penalty does **not** apply to either information report. File any required report even when no tax is due. | [Comptroller, tax notices](https://comptroller.texas.gov/taxes/franchise/notices.php) |
| State tax on individuals' net income | Original constitutional statement: none (prohibited). That constitutional body was not read in this pass; this is NON-USABLE for an actual tax position here | Historical [Article 8, Section 24-a citation](https://statutes.capitol.texas.gov/Docs/CN/htm/CN.8.htm); no current-law proof claimed |

Franchise tax rates and the rest of its figures have one home: `tx-franchise-tax`.

## The base

### Forming a Texas LLC (Form 205)

Use the [current SOS public preparation instructions](https://www.sos.texas.gov/business/start-a-texas-business), read 12 December 2026, for an ordinary new Texas LLC after establishing that this is the appropriate legal entity. This is a practical preparation and filing route, not a determination that a particular name, organizer, owner or filing is legally acceptable.

1. **Identify the filing and name.** A new Texas business is created through a Certificate of Formation. Choose the entity type, and prepare its proposed legal name with the appropriate organizational identifier. Make the preliminary SOSPortal search; the current fee schedule charges USD 1 per search. The name must be distinguishable from existing records. The agency makes the final determination after reviewing the filing; a search or reservation does not establish a trademark right or guarantee acceptance.
2. **Prepare the agent and office.** For the public individual-agent route, identify the person in Texas who has consented to serve and the registered office. It must be a physical Texas street address, not a PO box or private mailbox service; the agent must be available in person during business hours to receive papers. Establish the actual person, consent and location. The wider legal qualifications for an organizational agent or a disputed appointment are not supplied by this profile.
3. **Prepare the other published details.** Have the initial mailing address and the governing persons’ names and addresses ready. The mailing address may be outside Texas and may be a PO box or mailbox service. The current page identifies LLC members/managers and corporate directors as examples of governing persons. Filed information is public; do not put social-security numbers, dates of birth or email accounts in the filed document. Determine the actual lawful governing arrangement before using the information.
4. **Use the official submission route.** The page directs SOSPortal → Business Filings → Start New Filing → Create or Register an Entity, then the Certificate of Formation. The current fee is USD 300 for the ordinary LLC category; nonprofit/cooperative/professional-association/limited-partnership categories are excluded from that general fee row. The [fee page](https://www.sos.texas.gov/business/fee-schedule) lists Credit Card/ACH for SOSPortal and check/money order for mail or in-person payments. No login, mandate, declaration, filing or payment is made here; actual authority, service prompts, acceptance and effectiveness remain to be established.

**Legacy Form 205 details, not current form-field certification.** The original paper outline listed the words “limited liability company” or “limited company” and abbreviations, government-name restrictions, an organizational agent other than the LLC itself or a resident individual, manager-managed versus member-managed choices, lawful purpose, supplemental provisions, organizer/signature and immediate/later/event effectiveness within 90 days. The old PDF URI now returns a publisher migration notice; none of those exact paper fields or legal effectiveness alternatives was read from a current form here. Keep this outline as history and hold any result that needs those unproved particulars. The current public preparation method above remains usable within its stated scope; it does not pretend to be a complete paper form or signatory instruction. The [separate SOS timing FAQ](https://www.sos.texas.gov/faq-library?page=6) says that a specified time uses Central Time even if another zone is given. It excludes noon and midnight, including 12:00 a.m. and 12:00 p.m. No delayed date is available for a name reservation or registration, a statement of event or fact filing, a certificate of abandonment, an assumed name certificate or its abandonment. Confirm that the specific filing permits delay. The default rule, event conditions and actual effective date remain unresolved here.

After an actual accepted filing, the agency directs obtaining an EIN from the IRS and retaining internal governing documents at the principal office; SOS does not accept bylaws/company agreements for filing. Establish any banking, tax-permit and employer registrations separately. Federal disregarded/partnership defaults and corporate/S elections require their own applicable conditions; no election or federal classification is awarded here. Federal disregard does not by itself exempt a legally formed LLC from the Texas franchise-tax regime. The Comptroller steps below are separate from legal formation.

### Forming a for-profit corporation (Form 201)

The same current public preparation route applies to the chosen ordinary corporation type: proposed distinguishable name and organizational identifier, actual consenting agent/physical office, mailing address and governing persons’ names/addresses, then the Certificate of Formation through the official portal. The current fee schedule expressly lists Form 201 in the USD 300 category. Actual acceptance and legal effectiveness are not inferred from that fee.

The original Form 201 outline specified corporation/company/incorporated/limited name endings, at least one initial director and share structure. Its old PDF also returned the publisher migration notice. Those exact current form fields, capital/governance requirements and signer authority are not verified here; do not use the historical outline as a completed document. A federal S election is separate from Texas formation and does not itself establish a Texas franchise-tax exemption. Use `us-s-corp-election-decision` only for an independently established applicable federal profile.

### Series LLC

**NON-USABLE legal/shield outcome pending the actual series conditions.** Preserve the original topic: BOC Chapter 101, Subchapter M; a certificate notice, a company agreement establishing series, separate asset records, and distinct assets/members/debts. The earlier outline recommended separate bank accounts, books, contracts and insurance and warned about mixed records. The statutory body and its full qualifications were not read in this pass, so those practices do not certify a protected-series liability shield or make a series the correct choice for rental properties. Obtain the actual legal classification and advice before using a series.

The ordinary LLC fee category does not decide every series-related filing, entity or tax-reporting consequence. The Comptroller’s treatment of each protected series remains separately unproved. The current SOS foreign-registration page says an out-of-state series LLC is registered as the LLC entity, not each series; that limited instruction is not proof of the Texas domestic shield or all tax consequences. Check this point with one of our partner accountants.

### Registering an out-of-state (foreign) entity (Forms 304 and 301)

Use the [current public registration instructions](https://www.sos.texas.gov/business/register-a-non-texas-business), read 12 December 2026, for an existing LLC or corporation formed under another state’s or country’s law, once its actual Texas registration duty or chosen lawful registration has been established. Registration duty and franchise-tax nexus are different tests. The agency says Texas law does not specifically define transacting business and identifies BOC 9.251’s sixteen non-transacting activities; that body was not read here. An uncertain business-duty decision remains NON-USABLE, not automatically “no registration” or “must register” from a receipts figure alone.

Prepare the home-jurisdiction entity type and legal name; an available Texas name or the required available fictitious name with organizational ending; a person in Texas who has consented to be registered agent and a physical registered office; the principal-office address (which need not be Texas); governing persons’ names/addresses; and the actual date Texas business began or will begin. Name acceptance is determined on review. The same office, public-record and sensitive-information precautions above apply.

The official route is SOSPortal → Business Filings → Start New Filing → Create or Register an Entity, then the Application for Registration. The [current fee schedule](https://www.sos.texas.gov/business/fee-schedule) lists ordinary foreign corporations (Form 301) and LLCs (Form 304) at USD 750, excluding nonprofit corporations, cooperative associations and LLPs from that general row. If the entity transacted Texas business for MORE THAN ninety days without registering, the stated late fee is the registration fee for EACH full OR partial CALENDAR YEAR of unregistered Texas business. Establish the actual dates, duty and type; do not substitute a count of complete 365-day periods or award an assessed fee here.

The old Form 304 outline additionally listed EIN, state/date of formation, home-validity certificate, purposes and an assumed-name label. Current paper-form requirements, the relationship of that old label to the agency’s current fictitious-name instruction, and the legal consequences for an unregistered entity’s right to sue have not been established here. Preserve them as NON-USABLE legal/document holds; they are not completed by a portal-preparation checklist. No account, declaration, registration or acceptance was performed.

### The Comptroller side: the annual information report

After SOS registration, the current public pages say the Comptroller creates a Texas tax account for MOST business entities and mails the taxpayer number, Webfile number and instructions for the Franchise Tax Accountability Questionnaire. Keep and reconcile the actual letter and status; a filing does not prove that the account or questionnaire has been completed.

For an ordinary taxable LLC or corporation, establish its status, exemptions and any combined-group requirement separately from federal disregard and SOS registration. Use the federal accounting period ending in the year before the report is originally due. Calendar 2026 ordinarily feeds the 2027 report. Establish when the entity first became subject to tax. Where the normal year end precedes that date, the [Comptroller’s first-report example](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php) uses a one-day zero period on 5 October 2025 for the 2026 report and **5 October 2025 through 31 August 2026** for 2027. Do not start the second period a day later or infer the tax start date from incorporation alone.

- The ordinary no-tax-due test uses annualized total revenue from the ENTIRE business (or the applicable combined group), with the statutory federal-line mapping and exclusions, not Texas receipts or taxable profit alone. USD 2,650,000 is inclusive for reports originally due in 2026 or 2027. Apply the threshold/annualization method in `tx-franchise-tax` to the actual period and legal group.
- For ordinary reports originally due from 1 January 2024, Form 05-163 is discontinued. At or below the threshold a taxable LLC or corporation still files its PIR (05-102). Professional associations, limited partnerships and financial institutions also use the PIR. Other ordinary taxable entities use the OIR (05-167). Above the threshold, file the computation report too, even with zero Texas receipts. For an ordinary separate filer with tax strictly below USD 1,000, that filing remains required even though no payment is due. See [filing FAQ](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php). For a combined group at or below the threshold, each member organized in Texas or with Texas nexus still files its own information report. [Group instructions](https://comptroller.texas.gov/taxes/franchise/ntd-rpt-updates-2024.php)
- The annual date is 15 May, shifted to the next business day for a weekend/holiday; the already-established calendar derivation gives 17 May 2027. This is not a claim that 2027 form layouts were read. Use the applicable year’s actual filing requirements, notices and extensions.
- Under the current SOS instructions, ordinary LLCs/corporations do not file an annual SOS report; the LLP annual obligation is distinct. The PIR reports the required ownership/management information publicly. Do not confuse an SOS renewal, a tax computation and an information report.

**New veteran-owned businesses.** The [Comptroller’s eligibility and verification instructions](https://comptroller.texas.gov/taxes/franchise/veteran-business.php) cover entities formed or organized in Texas in 2016–2019 or from 1 January 2022. Every owner must be an individual honorably discharged from a branch of the US Armed Services. Obtain a Texas Veterans Commission verification letter for each owner. On Form 05-904 record each name, verification code, ownership share and signature, accounting for 100% of ownership. For an LLC or corporation submit the letters and certification to the SOS with formation documents, omitting those formation documents if already formed there. The Comptroller verifies eligibility.

For a verified qualifying business, the initial five-year period carries no franchise tax or PIR/OIR obligation. Reports due before 2024 still required Form 05-163. For reports originally due from 1 January 2024, the [Comptroller discontinues that filing](https://comptroller.texas.gov/taxes/franchise/ntd-rpt-updates-2024.php). If qualification is lost during the period, notify the Comptroller. The entity becomes subject to franchise tax. Verify the actual period, continuing ownership and status before omitting a report. No SOS fee waiver or passive-entity exemption follows from this screen.

**Forfeiture and personal liability hold.** The [October 2026 Comptroller notice](https://comptroller.texas.gov/taxes/tax-policy-news/2026-october.php) says Form 05-212 mailings began on 29 September 2026 for unmet filing or payment requirements. For that group the agency warned of SOS registration forfeiture unless the right to transact business was revived **before 29 January 2027**. Check the actual notice and account status. Follow the [resolution instructions](https://comptroller.texas.gov/taxes/franchise/notices.php) for missing or unaccepted reports and unpaid amounts. A missing PIR or OIR still matters even without the USD 50 charge.

Do not turn this notice into a universal timetable. The historical 45-day and 120-day stages, personal liability for new Texas debts after the due date and before revival, defenses, court rights, reinstatement and actual forfeiture remain NON-USABLE without the relevant law and case record. Missing filings can jeopardize good standing and protection. Preserve the notices and seek legal advice. Check this point with one of our partner accountants.

### Franchise tax nexus for an out-of-state entity

Use the admitted ordinary Rule 3.586 method, read 27 November 2026, after establishing the taxable entity, actual activity, federal period and legally sourced receipts. Physical presence includes employees/representatives, a place of business, property and services in Texas; those are examples, not a complete negative test. An uncertain special/general-partner presence classification remains held.

For each federal income-tax accounting period ending in 2019 or later, a foreign taxable entity with Texas gross receipts of USD 500,000 OR MORE has economic nexus even without physical presence. Receipts are the rule’s federal-reportable revenue BEFORE property/material/labor/other costs, sourced under Rule 3.591(e)/(f); the gross-receipt threshold also applies to an alternative apportioner. A customer’s address, a bank memo or an untested sales allocation does not establish that source amount.

**Do not omit the permit branch.** A Texas use-tax permit creates a REBUTTABLE nexus presumption. Under the quoted commencement rule, use the EARLIEST applicable physical-presence date, use-tax-permit date (1 January 2019 for a pre-2019 permit), or first day of the qualifying receipts accounting period. Below USD 500,000 and no listed office/staff alone therefore cannot establish no nexus. Establish permit status, any lawful rebuttal and other presence facts. No nexus-clearance or start date is awarded where those predicates are unresolved. The [marketplace guidance](https://comptroller.texas.gov/taxes/sales/marketplace-providers-sellers.php) confirms the permit presumption and earliest-date test for marketplace providers and sellers. Use the separate report-year instructions above for filing requirements.

Nexus, report duty, statutory annualized whole-business/group revenue and actual tax are separate. A below-threshold no-tax result does not necessarily remove the PIR; tax nexus does not automatically decide SOS registration or sales-tax registration. Actual filing, allocation, exemption, sourcing and amount outcomes remain conditional.

### Federal beneficial ownership (BOI) reporting

**NON-USABLE federal conclusion here.** The historical Guide asserted that a March 2025 interim rule and a final rule dated 11 August 2026 removed BOI reporting for US-created entities and US persons, while foreign-formed registered entities might still report. No complete current FinCEN body was read or recovered in this pass; those dates, populations and exemption/timing conditions are preserved as unverified history, not a current filing instruction. A Texas entity filing, a US owner label or an SOS fee does not establish a federal BOI result. Use the actual applicable [FinCEN instructions](https://www.fincen.gov/boi) only once their operative conditions and actual owner/entity profile are established. Check this point with one of our partner accountants.

### Texas or another state?

The Texas-only ordinary SOS filing comparison is USD 300 to form the ordinary Texas entity versus USD 750 to register an ordinary entity formed elsewhere, plus the other jurisdiction’s own charges. The legacy constitutional no-individual-income-tax statement is not current legal proof in this pass. Assess actual legal structure, investor needs, operations, federal/state tax and registration duties separately; SOS says it cannot choose the structure for a person. The profiles below are planning prompts, not entity-choice or liability-shield approvals.

| Owner profile | Usual answer, for an attorney to confirm |
| --- | --- |
| Texas-based freelancer, consultant or small business, one owner | Texas LLC |
| Several owners, operating in Texas, no outside investors planned | Texas LLC with a written company agreement |
| Startup planning to raise institutional venture capital | Often a Delaware corporation registered in Texas, because investors ask for it; the legal reasons are outside this skill |
| Several rental properties, one owner, who will keep separate books for each | Compare separate LLCs and a possible series only after the actual Texas legal/insurance/tax conditions are resolved; separate books alone do not prove a series shield |
| Non-US founder with no US presence | The current SOS page does not impose a universal owner citizenship/residence bar, but actual contractual capacity, the entity’s own ownership restrictions, federal classification/5472/S-election/BOI and other jurisdictions require their own conditions; no automatic federal filing/exemption result |

## Deadlines and filing

| What | When | Where |
| --- | --- | --- |
| Certificate of Formation or foreign registration | Use the current public route after the actual entity and any registration duty are established; legal acceptance/effectiveness and any special timing remain required | Official SOSPortal; current USD 300/750 category fees. Legacy paper instructions were not recovered |
| Change of registered agent or office (Form 401) | Actual change procedure, authority and deadline must be established; a fee does not complete it | Current ordinary SOS fee USD 15; special entity fees differ |
| Required ordinary PIR or OIR | Annually by 15 May (17 May 2027), subject to applicable extensions and exemptions | Comptroller Webfile |
| Franchise tax report, if above USD 2,650,000 | Same date | Comptroller (`tx-franchise-tax`) |
| Ending the entity | Actual final tax, clearance, termination/withdrawal and legal effectiveness need their own conditions. Original 31 December, 5:00 p.m./last-working-day “avoid next report” rule is historical and NON-USABLE here | Ordinary Texas termination fee USD 40; foreign withdrawal/termination category USD 15. Final-report duties are separate; no tax clearance or accepted termination awarded |

**Separate ordinary final-report duty.** Completed 27 November Comptroller proof says a Texas entity terminating, converting or merging files its final tax report and pays any amount due in the year it plans that transaction. An out-of-state entity ending Texas nexus generally files and pays within 60 days of ceasing nexus. These tax-report instructions do not establish tax-clearance certification, the legal transaction’s effectiveness or the historical 31 December/5:00 p.m. next-report exclusion. Use the actual ending-nexus/entity facts and applicable special conditions; no transaction or final liability is awarded.

## Penalties and interest

| Failure | Consequence | Source |
| --- | --- | --- |
| Late required franchise tax computation report | USD 50 per report, even when no tax is due. Exclude a late PIR or OIR from this charge. | [Comptroller penalties](https://comptroller.texas.gov/taxes/franchise/) and [specific information-report exception](https://comptroller.texas.gov/taxes/tax-policy-news/2026-october.php) |
| Tax paid late | Ordinary penalty 5%, plus another 5% after 30 days, minimum USD 1; EFT failures may add 5%. Interest begins day 61 at the applicable annually determined rate; no future fixed rate inferred | [Tax Code171.362](https://tcss.legis.texas.gov/resources/TX/htm/TX.171.htm), [111.060](https://tcss.legis.texas.gov/resources/TX/htm/TX.111.htm) and [Comptroller instructions](https://comptroller.texas.gov/forms/05-915.pdf); completed 27 November proof reused |
| Historical 45-day forfeiture stage | NON-USABLE without the complete applicable notice/triggers/defenses; no automatic personal liability | Historical Form 05-915 outline; admitted franchise proof explicitly holds individual-liability outcomes |
| Historical 120-day stage | NON-USABLE without the actual legal forfeiture/reinstatement conditions and notices | Historical outline only; no automatic registration forfeiture certified |

## Cross-border points

| Situation | Treatment |
| --- | --- |
| Entity formed in another state, operating from Texas | Determine actual SOS registration duty separately; if the ordinary registration route applies its fee is USD 750. Independently determine franchise-tax nexus, entity/report year and PIR duties |
| Out-of-state seller with Texas receipts under USD 500,000 and no physical presence | No economic threshold trigger from that amount alone; establish the Texas use-tax-permit presumption, any lawful rebuttal and all other applicable nexus criteria before concluding no nexus |
| Out-of-state seller at USD 500,000 or more of Texas receipts | Economic nexus only once the rule’s gross-receipt/sourcing/period conditions are met; determine PIR/computation/threshold/group requirements separately. Do not equate tax nexus with SOS registration |
| Non-US founder of a Texas LLC | No automatic Form 5472/pro forma1120, S election or BOI result from nationality alone; use the independently applicable federal profile. Texas requirements remain separate |
| Entity formed outside the US and registered in Texas | Actual foreign-entity BOI scope/timing/exemptions remain unproved here, not cleared by the Texas registration |

### Red flags to raise with the client

| Flag | Why it matters |
| --- | --- |
| No one reads mail at the franchise tax mailing address or registered office | Unread notices create a compliance risk; actual forfeiture/status and personal-liability outcomes require the applicable notices, statutory conditions and defenses and remain NON-USABLE here |
| Several LLCs under common ownership | Determine the actual Texas combined-group conditions; common ownership alone is not a completed group determination. A legally established group shares the applicable threshold |
| Series LLC run from one bank account | The actual series shield and asset-record conditions are unresolved here; do not award protection from a banking arrangement |
| Operating in Texas through an unregistered out-of-state entity | Late-fee rule: MORE THAN 90 days of unregistered Texas business, with actual duty, entity and dates established; litigation limits/remedies remain NON-USABLE pending their own legal conditions |
| Revenue heading over USD 2,650,000 | Apply statutory revenue/annualization/group and computation-report rules; crossing the threshold alone does not establish a positive tax amount |

## Two worked examples that recompute

**Example 1, a decision: form in Texas, or form elsewhere and register?** A single owner in Austin will run a consulting business only in Texas. Texas Secretary of State cost of forming in Texas: USD 300. Cost of forming in another state and registering in Texas: USD 750 in Texas, plus the other state's formation fee and any annual fee there. The Texas-only difference is USD 450 before the other state's fees. Those are the stated ordinary fee categories, not an actual filing or entity-choice determination. The original conclusion that the franchise tax/PIR are the same either way requires the actual entity, nexus, exemption, group and report conditions above; it is retained only as a conditional comparison. The former blanket recommendation to form in Texas unless investors require elsewhere is not legal advice or an awarded formation outcome.

```oa-check
name: Texas fees, form in Texas against register a foreign LLC
inputs:
  texas_formation: 300
  foreign_registration: 750
steps:
  - extra_texas_cost: foreign_registration - texas_formation
expected:
  extra_texas_cost: 450.00
```

**Example 2, an out-of-state LLC selling into Texas.** A Colorado LLC with no office or staff in Texas has total revenue of USD 1,900,000 for calendar year 2026, of which USD 620,000 is Texas gross receipts. The original arithmetic remains: USD 120,000 above the USD 500,000 receipts test and USD 750,000 below the USD 2,650,000 threshold. The original modeled result was nexus for 2026, a 2027 PIR/Comptroller registration, no franchise tax and no computation report. That result is CONDITIONAL: the receipts must actually satisfy Rule 3.586/3.591, the relevant statutory annualized entire-business or applicable combined-group revenue must be established, and the entity, subject date, report and exemption conditions must apply. No absence of a use-tax permit, other nexus factor or combined group is invented to preserve an actual tax result. Tax nexus also does not award an SOS registration-duty finding. The two gaps below remain arithmetic, not proof of a filed 2027 form or an actual liability/exemption.

```oa-check
name: Out-of-state LLC, nexus and the no tax due threshold (2027 report)
inputs:
  texas_receipts: 620000
  nexus_test: 500000
  total_revenue: 1900000
  threshold: 2650000
steps:
  - over_nexus: texas_receipts - nexus_test
  - under_threshold: threshold - total_revenue
expected:
  over_nexus: 120000.00
  under_threshold: 750000.00
```

## Ask the client first

Use the existing engagement/case records first and ask only for missing information. Also establish any Texas use-tax permit and rebuttal, the statutory receipts/whole-business or group revenue basis and report period, actual registration-duty analysis, governing/agent consent and filing authority, and the actual SOS/Comptroller letters, acceptance/effectiveness and notices. No client was contacted or account accessed here.

1. **Who owns it, and will there be outside investors?** One owner, several, a company, or a non-US person; and whether venture investors are expected.
2. **Where does the business operate and sell?** Only Texas, or other states; for an out-of-state entity, Texas receipts in the year and any office, staff or property in Texas.
3. **Is there already an entity, formed in Texas or elsewhere?** If elsewhere, when it first did business in Texas.
4. **Who will be the registered agent, and at what Texas street address?** And which mailing address the Comptroller should use.
5. **Expected revenue, and any related entities?** For the franchise tax threshold and combined group rules.
6. **Several properties or business lines to keep apart?** For the series LLC question, and whether separate books will really be kept.

## Sources

The twelve entries preserve the original 13 November research history. Where the old citation failed, the source column identifies separate evidence and its limited scope. The historical dates do not date the replacement evidence. Original SOS Forms 205/201/304 now returned the authority’s migration notice; the original BOC4 URL returned the general statute home page without fee clauses. Neither outcome is a new form/statute read, HTTP403 or robot denial. The current public instructions and fee schedule were reached through the authority’s displayed links. Their actual read dates and limited scopes are listed below. No old form body, private portal or legal filing result is certified by that navigation.

| Source | URL | Read on |
| --- | --- | --- |
| Texas Secretary of State, Form 205, Certificate of Formation, Limited Liability Company (revised 09/26). Read for the $300 fee, name words, registered agent, governing authority, purpose, the franchise tax mailing address, supplemental provisions, effectiveness (90 days) and the mailing address. | [SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule), read 12 December 2026 for fees only. The original paper form remains unverified. | 2026-11-13 |
| Texas Secretary of State, Form 304, Application for Registration of a Foreign Limited Liability Company. Read for the $750 fee and the required items, including the date business started and late fees. | [SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule), read 12 December 2026 for fees only. The original paper form remains unverified. | 2026-11-13 |
| Texas Secretary of State, Form 201, Certificate of Formation, For-Profit Corporation. Read for the name words and the minimum of one director. | [SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule), read 12 December 2026 for fees only. The original paper form remains unverified. | 2026-11-13 |
| Texas Business Organizations Code Chapter 4. Read for 4.151 (name reservation $40, merger or conversion $300), 4.152 (corporation: formation $300, amendment $150, foreign registration $750, change of agent $15, termination $40), 4.154 (LLC fees same as corporation) and 4.155 (limited partnership $750). | [SOS statutory fee schedule](https://www.sos.texas.gov/business/fee-schedule), read 12 December 2026 for fees only. The original Chapter 4 text remains unverified. | 2026-11-13 |
| Texas Secretary of State, SOSPortal. Read for the $1.00 search fee. | https://www.sos.state.tx.us/corp/sosda/index.shtml | 2026-11-13 |
| Texas Comptroller, Franchise Tax page. Read for the $2,650,000 threshold, the $50 late report penalty, payment penalties and the 2026 forfeiture notices. | https://comptroller.texas.gov/taxes/franchise/ | 2026-11-13 |
| Texas Comptroller, 2026 Franchise Tax Report Forms. Read for PIR/OIR-only filing at or below the threshold, the end of the No Tax Due Report and the new veteran-owned business exception. | https://comptroller.texas.gov/taxes/franchise/forms/2026-franchise.php | 2026-11-13 |
| Form 05-915, 2026 Franchise Tax Report Information and Instructions. Read for entities subject to tax (including single member and series LLCs and S corporations), disregarded entities, final reports and termination timing, and forfeiture (45 and 120 days, personal liability). | https://comptroller.texas.gov/forms/05-915.pdf | 2026-11-13 |
| Comptroller Rule 3.586, Margin: Nexus (STAR 202601004R). Read for physical presence and the $500,000 receipts test. | [Comptroller franchise tax guidance](https://comptroller.texas.gov/taxes/sales/remote-sellers.php), read 20 December 2026 for the threshold and start dates. The original rule is retained in the earlier research record. | 2026-11-13 |
| Texas Tax Code Chapter 171. Read for 171.255 (liability of directors and officers). | https://statutes.capitol.texas.gov/Docs/TX/htm/TX.171.htm | 2026-11-13 |
| Texas Constitution Article 8. Read for Section 24-a. | https://statutes.capitol.texas.gov/Docs/CN/htm/CN.8.htm | 2026-11-13 |
| FinCEN, Beneficial Ownership Information. Read for the March 2025 interim final rule and the 11 August 2026 final rule exempting US companies. | https://www.fincen.gov/boi | 2026-11-13 |

Not yet confirmed: the specific legal/service outcomes identified above. Historical unconfirmed topics retained: the original Guide had not reread BOC Chapter 101, Subchapter M or proved protected-series reporting, exact Form201 fee text, expedite fees or processing times. Current ordinary Form201/205 fee proof is now supplied by the actual SOS fee schedule, while paper-field, series, effectiveness, expedite-service availability and actual processing/outcome holds remain. Incidental expedite prices on the fee page are not a processing guarantee or a newly adopted expedited-filing service.


### Current operative instructions and bounded reused proof

| Source | URL | Actual read/scope |
| --- | --- | --- |
| Current Texas SOS new-business public preparation/filing route | https://www.sos.texas.gov/business/start-a-texas-business | 2026-12-12; actual original healthy HTML, no publisher update date displayed; public preparation/route only, no current PDF form/portal/signatory or legal-effectiveness certification |
| Current Texas SOS non-Texas-business public registration route | https://www.sos.texas.gov/business/register-a-non-texas-business | 2026-12-12; actual original healthy HTML; foreign details/official route/late-fee and ordinary annual scope; actual business-duty decision remains conditional |
| Current Texas SOS statutory fee schedule | https://www.sos.texas.gov/business/fee-schedule | 2026-12-12; actual original healthy HTML; ordinary entity-specific fees/exceptions, calendar-year late-fee rule and conversion/merger formation-fee qualification; no filing execution or special entitlement |

Completed 27 November 2026 `tx-franchise-tax` native proof is reused for its actual shared entity, nexus/permit/start, receipt/revenue, report-year/PIR and ordinary penalty/interest conditions. Its sources include the [2026 instructions](https://comptroller.texas.gov/forms/05-915.pdf), Rule 3.586 (STAR 202601004R, previous reading only, later unavailable to the figures check), [2026 forms](https://comptroller.texas.gov/taxes/franchise/forms/2026-franchise.php) and the [franchise-tax page](https://comptroller.texas.gov/taxes/franchise/). This reuse is not a new Source read, 2027 form/layout confirmation, independent whole-Guide approval or actual tax outcome.

**Current holds and mistakes to avoid (21 December 2026):** keep fees, a preparation/submission route, accepted legal formation, SOS registration duty and franchise-tax nexus separate. Do not omit the permit presumption or assume a group/exemption/sourcing answer. The current public route and fee proof do not fill the unread specific paper fields, the default, event conditions or actual legal effectiveness beyond the general timing FAQ, organizational-agent/uncertain legal classifications, BOC9.251 business-duty body, series shield, individual veteran qualification or other special exemptions, individual officer liability, tax-clearance/termination timing, constitutional/federal BOI or federal tax-election/5472 conditions. Those results remain NON-USABLE where required. No filing, payment, taxpayer declaration, certificate, account or professional attestation is made by this Guide.
