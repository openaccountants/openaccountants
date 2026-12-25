---
name: ca-voluntary-administrative-dissolution
description: >
  Use this skill when a California domestic corporation or domestic LLC has
  stopped doing business (or never did business), has no assets, and was never
  properly dissolved or canceled, so the $800 minimum franchise tax or annual
  LLC tax keeps accruing. It covers FTB voluntary administrative dissolution
  (FTB 3715 PC) and cancelation (FTB 3716 PC) under R&TC 23310, the abatement
  of unpaid qualified taxes, interest and penalties, the order of FTB and
  Secretary of State steps by entity status, the 50% clawback penalty under
  R&TC 23311, and the FTB-initiated administrative dissolution of entities
  suspended for 60 or more consecutive months. Tax year 2026. Trigger on
  "abandoned LLC", "dormant corporation", "zombie LLC", "FTB 3715", "FTB 3716",
  "administrative dissolution", "administrative cancelation", or "how do I
  close an LLC that owes $800 a year".
version: 1.1
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
category: formation
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-04
tier: 1
domain: formation
type: situation-rules
---

# California voluntary administrative dissolution and cancelation (FTB 3715 PC and 3716 PC)

**Historical review record.** The following 4 December banner records the original review. The scoped 11 December primary-source checks and holds below do not constitute a new human attestation or an actual approval of an entity’s application.

> **Source-cited, accountant-approved.** Built from the FTB voluntary and FTB-initiated
> administrative dissolution pages, forms FTB 3715 PC and 3716 PC, FTB Tax News
> December 2026, FTB Publication 1038 and the Secretary of State abatement page,
> read on 2026-12-04. Reviewed and approved by Raz Gasparyan on 2026-12-04. All outputs must be reviewed
> by a qualified tax professional before anything is filed.

## Scope

First establish the entity’s actual California tax classification and each year’s liability. The ordinary $800 corporation minimum and $800 LLC annual tax have exceptions; an inactive SOS record alone does not establish a final bill or abatement. For an otherwise taxable registered domestic LLC, stopping activity alone does not end the annual-tax obligation. The ordinary closing exception requires the complete Publication 1038 conditions below (see also ca-llc-fee-and-tax). Since January 1,
2019, such an entity can ask the Franchise Tax Board (FTB) in writing to abate
the unpaid "qualified" taxes, interest and penalties for the years it certifies,
under penalty of perjury, that it was not doing business and had no remaining
assets. This skill covers:

- who qualifies, and who does not (foreign entities, entities registered 12
  months or less that never did business, entities with assets);
- what is abated and what is not forgiven;
- the order of FTB and SOS steps, which depends on the entity's status;
- the 50% penalty if the certification turns out to be wrong;
- the FTB-initiated (involuntary) process for entities suspended for 60 or more
  consecutive months;
- the comparison with the ordinary closing route in FTB Publication 1038.

Out of scope, refer: foreign (out-of-state) corporations and LLCs, which cannot
use this process; nonprofit corporations, which have their own FTB process;
revivor of a suspended entity that wants to keep operating; the LLC fee and
measured franchise tax for years the entity did business; and any year under a
pending or final state or federal audit. The annual LLC tax and fee rules
themselves are in ca-llc-fee-and-tax; formation and Statements of Information
are in ca-formation.

## Ask the client first

- Is the entity a California (domestic) corporation or LLC, or was it formed in
  another state and registered in California? Only domestic entities qualify.
- What is its current SOS status (active, FTB suspended, SOS/FTB suspended,
  dissolved, canceled)? Check the California Business Search.
- When did it register with the SOS, and did it ever do business? If it did,
  on what date did it stop?
- Have all returns been filed, and all tax, penalties and interest paid, up to
  the date it stopped doing business?
- Does it have any asset at all today: a bank or investment account (even with
  a small balance), equipment, inventory, real property, licenses, receivables
  being collected, or loans to owners? Did it distribute assets, and to whom?
- Has it received an FTB Administrative Dissolution or Cancellation Intent
  Notice (5125C for corporations, 5126C for LLCs), and on what date?
- Did it ever do business under another name?

## The method, step by step

1. **Screen out non-qualifying entities.** Stop if the entity is foreign
   (registered in California but formed elsewhere), has not ceased doing
   business, has assets, or registered 12 months or less ago and never did
   business. These are the STOP conditions on forms FTB 3715 PC and 3716 PC.
2. **Fix the cessation date and the years.** The years that can be abated are
   the taxable years covered by the certification: years in which the entity
   was not doing business. Amounts owed for periods before the entity stopped
   doing business are not forgiven.
3. **Bring the pre-cessation years current.** FTB approves the request only when
   all returns are filed, and all taxes, penalties and interest are paid, up to
   the date the entity ceased doing business. The entity may apply before that
   is done; FTB will check it.
4. **Choose the route from the actual SOS status** (table below). The FTB program page tells an active entity to file the SOS dissolution/cancelation certificate. A suspended entity can request the voluntary program, but its exact special SOS-clearance/letter procedure is unverified here. Suspend that filing step until the applicable acceptance conditions are independently established. Publication 1038’s ordinary suspended-entity revivor route is a separate route; it does not prove a voluntary-program exception.
5. **Apply.** Online through MyFTB ("Submit an Administrative Dissolution
   Application"), or by mail or fax on FTB 3715 PC (corporation) or FTB 3716 PC
   (LLC). Establish the actual signatory’s authority and complete the form’s signature authorization. The historical Tax News list of roles is not a general grant of authority to any person with that title; actual agency, identity and capacity remain required.
6. **Complete the SOS filing.** Applying to FTB does not legally terminate the
   entity. The SOS dissolution or cancelation filing does. FTB may abate the
   qualified amounts once the SOS formally dissolves or cancels the entity.
7. **Keep the evidence and distinguish the clawback from its additional penalty.** Keep the signed certification, asset disclosures, FTB decision and SOS filing. The forms address dissolution/cancelation under R&TC 23310 followed by continued business as defined in 23101(a), OR remaining assets not disclosed when abatement was requested. In that case the total abated tax, interest and penalties become due and payable. FTB MAY additionally assess 50% of the total TAX abated, plus accrued statutory interest; that percentage is not applied to the abated interest and penalties. Actual statutory classification, discovery, decision and amounts must be established. The unread underlying statute is not represented as a new primary-code read.

### Order of steps by SOS status

| Status on the SOS record | Supported action | Remaining conditions and evidence |
| --- | --- | --- |
| Active (LLC) | File the appropriate SOS cancelation certificate, as directed by the FTB program page | Contact FTB (916-845-7700); mandatory chronology, current SOS form selection, online steps and actual acceptance must be established |
| Active (stock corporation) | File the appropriate SOS dissolution certificate, as directed by the FTB program page | Contact FTB; mandatory chronology and the historical bizfile/File Amendment sequence are unverified here and cannot be used as current filing instructions |
| FTB suspended or SOS/FTB suspended | The forms permit a voluntary request without requiring suspension; submit the correctly authorized entity request if its substantive conditions are met | **NON-USABLE filing step:** the special SOS acceptance/approval-letter route is not proved here. Confirm the applicable clearance and filing conditions before termination; the ordinary Publication 1038 route instead requires revivor conditions |
| Already dissolved or canceled | The entity can still request the abatement from FTB | FTB reviews the request |

Source for the table: [SOS FTB Abatement and Voluntary Administrative Termination](https://sos.ca.gov/business-programs/business-entities/ftb-abatement/) and [FTB voluntary administrative dissolution/cancelation](https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html).

## Rates, bands and thresholds

| Rule | 2026 value | Source |
| --- | --- | --- |
| Program start | Voluntary requests available since January 1, 2019 | [FTB voluntary administrative dissolution/cancelation](https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html) |
| Entities that qualify | Domestic corporation or domestic LLC registered with the SOS for more than 12 months; status active, suspended, dissolved or canceled | [FTB voluntary administrative dissolution/cancelation](https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html) |
| Entities that do not qualify | Registered 12 months or less and never did business; has not ceased doing business; has assets; registered with the SOS as a foreign entity | [FTB 3716 PC](https://www.ftb.ca.gov/forms/misc/3716-PC.pdf) and [FTB 3715 PC](https://www.ftb.ca.gov/forms/misc/3715-PC.pdf) |
| Certification | Written request: no active transaction for financial/monetary gain or profit, stopped or never did business, no remaining assets; the signed forms certify supplied information and attachments under penalty of perjury | [FTB program](https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html); [FTB 3716 PC](https://www.ftb.ca.gov/forms/misc/3716-PC.pdf) |
| Approval condition | All returns filed, and all taxes, penalties and interest paid, up to the date the entity ceased doing business | [FTB 3716 PC](https://www.ftb.ca.gov/forms/misc/3716-PC.pdf) |
| What may be abated | FTB MAY abate unpaid qualified amounts after formal SOS termination, for certified years. The program page lists fees; the forms refer to qualified taxes, interest and penalties. The exact statutory definition and whether a particular fee/measured tax qualifies remain **NON-USABLE** until independently established | [FTB voluntary administrative dissolution/cancelation](https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html) and [FTB 3716 PC](https://www.ftb.ca.gov/forms/misc/3716-PC.pdf) |
| What is not forgiven | Delinquent taxes and penalties owed from before the entity stopped doing business | [FTB voluntary administrative dissolution/cancelation](https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html) |
| Ordinary annual/minimum amount, actual liability first | $800 for an otherwise liable ordinary LLC/corporation, subject to the actual tax classification, year and statutory exceptions. Publication 1038’s relief for current/subsequent years requires ALL THREE: timely final return INCLUDING extension for the PRECEDING year; no California business after its last day; appropriate SOS documents within 12 months of the final return’s filing date. A final box or inactivity alone is insufficient | [R&TC 17941](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17941.); [R&TC 23153](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=23153.); [FTB Publication 1038](https://www.ftb.ca.gov/forms/misc/1038.html) |
| Clawback (R&TC 23311) | If the entity continues doing business or had undisclosed assets: all abated tax, interest and penalties become due, and FTB may assess an additional penalty of 50 percent of the total tax abated, plus interest under R&TC 19101 | [FTB 3716 PC](https://www.ftb.ca.gov/forms/misc/3716-PC.pdf) |
| FTB-initiated dissolution: trigger | Domestic corporation or LLC suspended by FTB for 60 or more consecutive months; process began January 1, 2020 | [FTB administrative dissolution/cancellation](https://www.ftb.ca.gov/help/business/administrative-dissolution-cancellation.html) |
| FTB-initiated dissolution: objection window | 60 days from the date on the Intent Notice (5125C or 5126C) | [FTB administrative dissolution/cancellation](https://www.ftb.ca.gov/help/business/administrative-dissolution-cancellation.html) |
| FTB-initiated dissolution: revival window | 90 days from FTB's receipt of a timely written objection to revive (file returns, pay all amounts, file a current Statement of Information, fulfill any other requirements, file FTB 3557 BC or 3557 LLC) | [FTB administrative dissolution/cancellation](https://www.ftb.ca.gov/help/business/administrative-dissolution-cancellation.html) |
| Ordinary closing route | File delinquent returns/pay balances including penalties, fees and interest; file final/current-year return marked final; cease California business after that final taxable year; file appropriate SOS forms within 12 months. For avoiding current/subsequent minimum/annual tax, separately satisfy the complete preceding-year/timely-return test above. Ordinary FTB-suspended/forfeited entities must satisfy the publication’s revivor conditions before SOS termination | [FTB Publication 1038](https://www.ftb.ca.gov/forms/misc/1038.html) |

**LLC-specific final-return gateway.** For an LLC relying on [R&TC 17947](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17947.), a final annual tax return is a return filed under Section 18633.5 where the taxpayer is NOT required to file a subsequent return reflecting the imposition of tax under that chapter. Establish that legal condition as well as the timely preceding-year/no-later-business/12-month filing conditions; marking a return final does not establish it. This admitted statutory definition applies to the LLC route. Establish the corporate closing route separately.

Where to send a paper request: Business Entity Correspondence, Franchise Tax
Board, PO Box 942857, ZIP 94257-4040; fax 916-855-5519; phone 916-845-7700.
The FTB program page gives the city as Sacramento and the December 2026 Tax
News as Rancho Cordova; the PO Box and ZIP are the same.

## Situations and exceptions

| Situation | Treatment |
| --- | --- |
| LLC or corporation formed in another state and registered in California | Not available. Use the ordinary surrender (foreign corporation) or cancellation (foreign LLC) route in FTB Publication 1038; refer. |
| Nonprofit corporation | Separate FTB nonprofit process (FTB 916-845-4171 per the SOS page); refer. |
| A bank account with any balance remains open | The entity has an asset and does not qualify while it holds it. Do not advise how to dispose of assets to qualify; refer to the client's attorney or accountant. |
| Assets were distributed after the business stopped | Disclose them on the form (question 3 of FTB 3716 PC and 3715 PC) with values, recipients and dates. |
| Returns for years before cessation are missing | The entity can apply, but FTB approves only once those returns are filed and paid. |
| Registered 12 months or less, never did business | Not this process; see the ordinary route and the short-year and first-year rules in ca-llc-fee-and-tax and ca-formation. |
| Entity received an FTB Intent Notice (5125C or 5126C) and agrees | No action: it is administratively dissolved or canceled 60 days from the notice date, with no appeal rights once final. |
| Entity received an Intent Notice and wants to keep the entity | Object in writing within 60 days, then revive within 90 days of FTB's receipt of the objection. |

## Worked cases

**Original calculation history, with legal conditions held.** Both complete original cases and their blocks are preserved below. The $800 inputs and 2018/2017 formations are stipulated illustrations; they do not prove an actual year’s liability. Case 1’s zero voluntary-route amount is not an approval or refund: actual qualified-tax coverage, certified years, FTB discretion and the suspended entity’s SOS-clearance route must be established before relying on an abatement or savings. Case 2’s additional $2,000 applies only if FTB actually assesses the discretionary 50% penalty after its conditions are met. The original 4 December independent record reports both cases recomputed; unchanged arithmetic has not been rerun.

### Case 1: abandoned LLC, ordinary route against voluntary cancelation (2026)

A California LLC was formed in 2018, did business through December 31, 2022,
then stopped. It filed its Forms 568 and paid its annual tax for 2018 to 2022,
and has no income since. It was never canceled, closed its bank account, with a
nil balance, on December 31, 2022, and holds no other asset. The LLC is FTB suspended, and the annual tax
for 2023, 2024, 2025 and 2026 is unpaid: 4 x $800 = $3,200, before penalties
and interest, which are not computed here.

Worked the ordinary way (Publication 1038), the LLC files the delinquent 2023
to 2025 returns and a final 2026 return, pays the $3,200 plus penalties and interest, revives, and then
cancels. Worked through voluntary cancelation, the LLC is suspended, so it files
FTB 3716 PC first. Its pre-cessation years are filed and paid, so FTB can
approve, and once the SOS cancels it, FTB may abate the qualified tax for the
years it certifies it was not doing business. The figure that decides is the
$3,200 of annual tax (plus its penalties and interest) that the ordinary route
pays and the voluntary route asks FTB to abate. Each further year the LLC stays
on the record adds $800.

```oa-check
name: CA voluntary cancelation 2026, Case 1 dormant LLC, ordinary against voluntary
inputs:
  annual_tax: 800
  dormant_years: 4
  pre_cessation_unpaid: 0
steps:
  - ordinary_route_tax: annual_tax * dormant_years + pre_cessation_unpaid
  - voluntary_route_tax: pre_cessation_unpaid
  - tax_asked_to_abate: ordinary_route_tax - voluntary_route_tax
  - each_further_year: annual_tax
expected:
  ordinary_route_tax: 3200.00
  voluntary_route_tax: 0.00
  tax_asked_to_abate: 3200.00
  each_further_year: 800.00
```

### Case 2: the clawback when an asset was not disclosed (2026)

A California stock corporation incorporated in 2017 stopped doing business at
the end of 2020, with its returns filed and paid through 2020. On its FTB
3715 PC it certified that it had no remaining assets, and FTB abated the $800
minimum franchise tax for 2021 to 2025: 5 x $800 = $4,000, with the related
penalties and interest. In 2026 FTB finds a brokerage account the corporation
still held and had not disclosed.

Under R&TC 23311, as stated on the form, the $4,000 of abated tax (and the
abated interest and penalties) become due and payable, and FTB may assess an
additional penalty equal to 50 percent of the total tax abated: $2,000. Before
interest under R&TC 19101 and before the abated penalties and interest, which
are not computed here, the amount coming back is $6,000.

```oa-check
name: CA voluntary dissolution 2026, Case 2 clawback on an undisclosed asset
inputs:
  minimum_tax: 800
  abated_years: 5
  clawback_pct: 50
steps:
  - tax_abated: minimum_tax * abated_years
  - additional_penalty: pct(tax_abated, clawback_pct)
  - due_before_interest: tax_abated + additional_penalty
expected:
  tax_abated: 4000.00
  additional_penalty: 2000.00
  due_before_interest: 6000.00
```

## When to refuse or refer

Refer to a qualified California tax professional when:

- the entity is foreign, a nonprofit, or a series LLC;
- it is unclear whether, or when, the entity stopped doing business, including
  any year in which it did business for part of the year;
- the entity has been registered for 12 months or less and did business before
  it stopped (neither the FTB page nor the forms address this case);
- the entity holds or recently transferred any asset, or the client asks how to
  dispose of assets so that it can qualify;
- any year is under a state or federal audit, or a pending assessment;
- the client wants to keep the entity (revivor), or has received an Intent
  Notice and is deciding whether to object;
- the client asks whether the LLC fee or the measured franchise tax for a year
  can be abated, or how much interest and penalty will be abated.

Do not sign or submit the certification for the client. Keep the original Tax News list (officer, owner, member, director or authorized power of attorney) as a historical, unverified role list. Independently establish the actual human signatory’s authority, identity and capacity before that person gives the form’s certification under penalty of perjury. A role title alone does not establish authority.

## Sources

Each page below was downloaded from the agency's own site and read on the date
shown, for the provisions listed. The cases use fabricated facts; they are not a
filing position.

| Official source | Provisions used | Read on |
| --- | --- | --- |
| https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html | Read for eligibility, statuses, what may be abated and what is not forgiven, how to apply, FTB's checks, the 50% penalty (page last updated 03/17/2026) | 2026-12-04 |
| https://www.ftb.ca.gov/forms/misc/3716-PC.pdf | Read for the STOP conditions, approval conditions, qualification questions and the R&TC 23310 and 23311 penalty text (REV 07-2019) | 2026-12-04 |
| https://www.ftb.ca.gov/forms/misc/3715-PC.pdf | Read for the corporation STOP conditions, approval conditions and the R&TC 23311 penalty text | 2026-12-04 |
| https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/index.html | Read for the December 2026 edition's article on voluntary administrative dissolution/cancelation: certification (no remaining assets, including a bank account), who may submit, forms, address. This index page rotates monthly; re-cite to the December 2026 archive page once FTB publishes it | 2026-12-04 |
| https://www.ftb.ca.gov/help/business/administrative-dissolution-cancellation.html | Read for the FTB-initiated process: 60 consecutive months, Intent Notices 5125C and 5126C, 60-day objection, 90-day revival, no appeal (page last updated 12/18/2025) | 2026-12-04 |
| https://sos.ca.gov/business-programs/business-entities/ftb-abatement/ | Read for the SOS four-step order for LLCs and stock corporations, by status, and the exclusion of foreign entities | 2026-12-04 |
| https://www.ftb.ca.gov/forms/misc/1038.html | Read for the ordinary closing route (Publication 1038, revised 04/2015) | 2026-12-04 |
| https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html | Read for the $800 LLC annual tax and $800 corporation minimum franchise tax | 2026-12-04 |
| https://www.ftb.ca.gov/tax-pros/law/legislation/2017-2018/ab2503-FINAL.pdf | Read for background: the FTB bill analysis of AB 2503, which created both processes; the audit exclusion in Scope and the refer list rests only on it, and is used only to refer | 2026-12-04 |

Not yet confirmed: the text of R&TC 23310 and 23311 (the California
Legislature site was not reachable; the rules above rest on FTB's forms and
pages); which taxes count as "qualified taxes", including whether the LLC fee
and the measured franchise tax are excluded (the AB 2503 bill analysis says
they are, while the FTB page lists "fees" among the amounts it may abate);
how FTB treats the taxable year in which the entity stopped doing business
part-way through; any extension of the 90-day revival period; whether a year
under a pending or final audit is excluded (stated only in the AB 2503 bill
analysis); whether an entity registered 12 months or less that did business
and then stopped can use the process; and whether the FTB-initiated
dissolution abates the unpaid balance (the FTB page does not say).

### 11 December 2026 scoped source update and remaining holds

The current check read the original FTB program, both request forms, the separate FTB-initiated process and Publication 1038 for the specific conditions above. Program metadata remains 17 March 2026; the involuntary page remains 18 December 2025; Publication 1038 remains revised April 2015. The forms show July 2019 on pages 1/3 and May 2019 on page 2. These dates are not a new 2026 legal commencement or a whole-law certification.

| Original official source, additional scope | Actually read |
| --- | --- |
| https://www.ftb.ca.gov/help/business/voluntary-administrative-dissolution-cancelation.html: qualification, statuses, active-entity direction, request/termination distinction, filing/payment checks, contacts and discretionary clawback | 2026-12-11 |
| https://www.ftb.ca.gov/forms/misc/3716-PC.pdf: all three pages: STOP conditions, certification/approval, asset/distribution questions, signature and complete clawback conditions | 2026-12-11 |
| https://www.ftb.ca.gov/forms/misc/3715-PC.pdf: all three pages: corresponding corporate conditions, signature and complete clawback | 2026-12-11 |
| https://www.ftb.ca.gov/help/business/administrative-dissolution-cancellation.html: qualified domestic/60-month gate, written objection, receipt-based 90 days, full revival requirements, finality/no appeal | 2026-12-11 |
| https://www.ftb.ca.gov/forms/misc/1038.html: ordinary closing, ALL THREE preceding-year minimum/annual-tax conditions, ordinary suspended revivor and entity-form distinctions | 2026-12-11 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17947. : complete LLC final-return definition and cancellation conditions, reused from the prior California reader’s native proof; no new request | 2026-11-27 |

The original SOS abatement URL returned only a tool Internal Error on 11 December, with no HTTP status or publisher-denial evidence. It was stopped without a browser, alias, format or containing-body retry. Accordingly its exact special suspended-entity approval-letter procedure and online filing sequence remain non-usable. The old R&TC 23310/23311 “not reachable” record has an unknown failure class and was not repaired. The rotating Tax News index, AB 2503 analysis and already-stopped business due-date page were not reread; they do not prove a new current announcement, audit exclusion or actual fee eligibility. The original Source rows above remain historical records.

Actual qualified-tax definitions/fees/measured taxes, partial-year cessation, audit effects, entities registered at most 12 months that did business, any extension of the revival window, signatory capacity and involuntary-process debt forgiveness remain genuine legal holds. Actual returns, balances, assets/distributions, entity status, notice/receipt dates, FTB decisions and SOS acceptance remain separate factual inputs. No application, declaration, payment, relief or termination has been made by this Guide.

**11 December correction:** a request and an approval letter do not by themselves prove either an actual abatement amount or the suspended entity’s special SOS filing clearance. Keep the two decisions and their evidence separate.

## Disclaimer

This skill and its outputs are provided for informational and computational
purposes only and do not constitute tax, legal or financial advice. Open
Accountants and its contributors accept no liability for errors, omissions or
outcomes arising from its use. All outputs must be reviewed and signed off by a
qualified professional before anything is filed or certified.

> Contributed by Raz Gasparyan.
