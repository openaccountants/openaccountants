---
name: us-itin-form-w-7
description: "How to get or renew a US individual taxpayer identification number on Form W-7 for tax year 2026. Covers who needs an ITIN and who must use an SSN instead, the tax return or the exception that must go with the application, the identity documents, acceptance agents and certifying acceptance agents, the Austin filing address, processing times, and when an unused ITIN expires. Trigger on \"ITIN\", \"Form W-7\", \"individual taxpayer identification number\", \"acceptance agent\", \"certifying acceptance agent\", \"ITIN renewal\", \"no Social Security number\"."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-itin-form-w-7"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Getting an ITIN on Form W-7, tax year 2026

> **Working draft.** Uses the Instructions for Form W-7 (December 2024 revision) and the IRS ITIN Acceptance Agent Program guidance, with the selected application conditions read on 3 December 2026. Tax-return eligibility, treaty entitlement and an individual ITIN's expired status must be established from the actual facts.

**Answer first.** An ITIN is a nine-digit federal tax number for someone who must have a US taxpayer identification number but does not have, and cannot get, a Social Security number. Apply on Form W-7, attached to the front of the federal return that needs it, unless a documented exception applies. Use original identity documents or issuing-agency-certified copies. A valid passport proves identity and foreign status by itself, but some dependents need additional US-residency evidence. Renew an actually expired ITIN only when it will be included on a federal tax return.

## Scope and who this is for

In scope: a first ITIN application or renewal associated with a 2026 federal return, or an applicable exception in the Form W-7 instructions. This includes spouses and dependents with an independently established allowable tax benefit or their own return, nonresidents filing a return or claiming an established treaty benefit, and submission by mail, a designated Taxpayer Assistance Center (TAC), or an acceptance agent.

An ITIN is for federal tax purposes only. It does not confer Social Security benefits, immigration status or permission to work. This Guide does not determine residence, treaty entitlement, filing status or entitlement to a tax credit.

| Topic | Destination / boundary |
| --- | --- |
| Whether a nonresident must file Form 1040-NR | `us-form-1040-nr-nonresident-return` |
| Withholding on a foreign seller of US real property and Form 8288-B | `us-nonresident-cgt`; this Guide covers only the W-7 exception-document dependency |
| Earned income credit and child tax credit computations | Outside this application method; establish the applicable tax-year credit rules separately, without treating an ITIN as proof of entitlement |
| Adoption taxpayer identification number | Form W-7A, outside this Guide |

## Ask the client first

1. Does the person already have an SSN, qualify for one, or have an SSN application pending? Obtain any required SSA denial letter.
2. New application or renewal? Record the old ITIN and the name under which it was issued. For renewal, establish that it is actually expired and will be included on a return.
3. Why is the number needed? Identify the reason box, required return or exact exception, and evidence of any allowable tax benefit or treaty entitlement.
4. Which current original or issuing-agency-certified documents are available? Does a dependent need US-residency evidence? Can an appropriate TAC or CAA authenticate the particular documents?
5. Record the last tax year the number appeared on a filed return, but do not infer a concrete calendar expiry solely by adding three to that tax year; see the expiry boundary below.

## The method, step by step

### Processing periods and application requirements

These are application rules, not tax rates or guaranteed completion dates.

| Item | Requirement / period | Population and condition | Source |
| --- | --- | --- | --- |
| IRS application-status notice | Allow 7 weeks | Domestic application outside peak processing; call if no notice by then | [W-7 instructions](https://www.irs.gov/instructions/iw7) |
| Peak or overseas application-status notice | Allow 9–11 weeks | Application submitted 15 January–30 April, or from overseas | same |
| Original documents not returned | Contact IRS after 60 days | Use the current mailing address; a prepaid Express Mail or courier envelope may be enclosed | same |
| Nonuse and expiry | The instructions say three consecutive tax years | The attributed general wording below is not a certified calendar-expiry calculation for the worked case | same |
| Agent's electronic application | Properly submitted applications: 60 days instead of 120 | Separate AA/CAA application, not the taxpayer's Form W-7 | [Acceptance Agent Program](https://www.irs.gov/individuals/itin-acceptance-agent-program) |
| CAA Exception 1(a) agreement evidence | From 1 June 2026 | Partnership/LLC name, EIN and applicant's name/signature; US-business partnership condition; EIN may instead be on included CP 575 or Letter 147C | same |

### 1. Check SSN eligibility and the application reason

Do not file Form W-7 if the person has an SSN or is eligible for one. The instructions identify US citizens and people admitted for permanent residence or US employment as eligible. If an SSN application is pending, wait; file W-7 only after SSA says the person is ineligible and attach its denial letter where required. Once an SSN is issued, use it instead of the ITIN, even if employment authorization has ended.

The box-f student, professor or researcher alternative is narrower: for the instructions' F-1, J-1 or M-1 study-only population that will not be employed, a DSO/RO letter stating no employment and solely study-related presence can replace the SSA denial letter for a return or Exception 2 application. Do not extend that alternative to someone receiving personal-service income. Follow the box-f passport/visa and required lines; its stated visa exception covers foreign addresses in Canada, Mexico or Bermuda. The separate SEVP certification route has its own Exception 2 conditions and documents.

Select the best applicable reason, even on renewal: (a) nonresident treaty claim; (b) nonresident return; (c) resident alien under the substantial-presence test; (d) dependent of a US citizen/resident; (e) spouse of a US citizen/resident; (f) nonresident student/professor/researcher; (g) dependent/spouse of a nonresident visa holder; or (h) other. A spouse is never a dependent. These labels do not establish eligibility: spouses and dependents need their own return or an allowable benefit on the attached return and the applicable schedule/form. Old spouse/dependent personal-exemption reasons do not establish a current benefit.

A box-a treaty exception also checks h and identifies the exception number, subsection/category, treaty country and article. Box-f treaty exceptions have the corresponding h/country/article requirements. Do not invent treaty entitlement. For b, supply the complete required foreign address; for c, the entry date. Dependent applications require the relationship and the US citizen/resident's full name and SSN/ITIN, plus the required entry date. Apply the stated military/Canada/Mexico residency exceptions rather than assuming them. A box-g application includes the required visa copy and entry date, subject to its actual eligibility conditions.

### 2. Assemble the return or the exact exception package

Attach the completed W-7 to the front of the original federal return(s) that need the ITIN. Multiple W-7s for the same return go on that return; leave the SSN area blank for each applicant. The IRS assigns the numbers and then processes the return. Identity information in the documents must match the W-7, including name, date of birth and citizenship.

An exception replaces the return only when its population and complete evidence requirements are met. Identify the exact exception on the dotted line by box h. Federal withholding/information reporting must occur in the current tax year where the tables require it. The following is an evidence screen, not proof that a client qualifies:

| Exception | Required population / evidence boundary |
| --- | --- |
| 1: partnership, specified bank interest or distributions | Apply the exact branch in the instructions; Exception 1 is unavailable if a federal tax return is required. Partnership 1(a) requires the specified US-investing partnership/assets/reporting-withholding population and agreement showing an applicant partner in a partnership conducting business in the United States. For CAA submissions from 1 June 2026, attach the partnership/LLC agreement portion showing partnership name and applicant name/signature; show the EIN there or include CP 575/Letter 147C. Bank 1(b)/(c) require their respective original signed bank letters. Distribution 1(d) accepts either an original document or a signed letter, in either case from the withholding agent on its official letterhead, showing the applicant's name and verifying the ITIN is needed for current-year distributions subject to information reporting and/or withholding. A self-generated income statement is accepted only with a contract copy or a withholding-agent letter with its postmarked envelope; a bank's request alone is insufficient |
| 2: treaty wages, scholarship/grant income or gaming | Use the full applicable 2(a), (b), (c) or (d) table. Treaty wages require the specified payer/employment evidence and completed withholding-agent portion of Form 8233; treaty scholarships require the listed institutional/identity/SSA-or-permitted-DSO evidence and W-8BEN. Non-treaty scholarships and SEVP certification have separate complete letter/document requirements. Gaming 2(d) requires an appropriate gaming official acting as an IRS ITIN acceptance agent; otherwise the instructions describe a year-end return route |
| 3: mortgage interest | Actual home mortgage on US real property and contract or similar evidence of the loan |
| 4: foreign person's US real-property disposition | Complete applicable 8288/8288-A/8288-B and contract/settlement/closing or nonrecognition evidence; the seller and nonrecognition branches have additional specified documents. This does not decide the substantive withholding/exemption outcome |
| 5: T.D. 9363 | Non-US representative of a foreign corporation needing an ITIN for its e-filing obligation; original signed employer letter on corporate letterhead stating the need and designated reporting responsibility |

Do not substitute a generic exception number for the complete applicable table. An eligible exception application may be submitted at any time.

### 3. Check identity, foreign status and dependent residency

Send originals or copies certified as exact copies by the issuing agency with its official stamped seal. A normal photocopy or notarized copy is not that certification. The instructions' military spouse/dependent notarized-copy exception requires the specified overseas/APO/FPO application and a copy of the servicemember's US military ID.

Use the instructions' 13-document table. Documents must be current when submitted; for passports/national IDs the postmark generally determines submission. At least one document must contain a photograph unless the applicant is a dependent under 14, or under 18 if a student. A valid passport or issuing-agency-certified passport copy proves identity and foreign status alone; include the visa pages when a visa is required. Without that passport, provide at least two listed document types that together establish identity/foreign status and satisfy the photograph rule.

**Every applicant under 18 without a valid passport needs an original civil birth certificate**, not just dependent applicants. Civil birth certificates have no expiration date.

Medical records are available only for dependents under 6; school records only for dependent students under 24. Apply the complete checklist: appropriate official document; applicant/provider or school details; US addresses where residency must be proved; care within 12 months or school term ending within 12 months; signed and dated letter where a letter is used; and attendance/coursework evidence for school records. A combination can cover the requirements. The instructions permit certain electronically received and printed school/medical/bank/utility/rental records to count as originals.

A dependent who must prove US residency needs a passport with an entry date or the required additional original document. The exception covers military dependents stationed overseas and the specified Canada/Mexico non-ODC population; Canada/Mexico dependents claimed for ODC still need residency proof unless the military exception applies. The permitted evidence is age-specific: under 6 medical/school/state-ID/visa; age 6 to 17 school/state-ID/driver's-license/visa; age 18 or older the listed identity/visa documents, a school record only under 24, or a US bank/rental/utility statement listing the applicant's name and US address. Do not infer residency from a passport lacking its entry date.

### 4. Complete renewal and signatures

Renew only an actually expired ITIN that will appear on a federal income tax return. Information-return-only use by a bank or other third party does not itself require renewal. Check renewal, complete 6e/6f with the old number and issue name, and attach the required original return and current evidence. Support a legal name change with the required documentation. An expired ITIN used on a return can delay processing. For a spouse/dependent benefit, include the required return schedule/form or ODC box.

The applicant normally supplies an original signature. For a dependent under 18 unable to sign, the parent or court-appointed guardian may sign, identify their relationship and attach guardianship papers where applicable; another adult requires the authorized Form 2848. An adult applicant or court-appointed guardian can sign, or authorize another signer using Form 2848; a spouse cannot sign for the other spouse without that power. If the applicant signs a mark, a witness must also sign and be identified. A submitted POA must be in English or accompanied by a certified English translation and clearly state its authorized purpose.

For a deceased applicant, all ordinary ITIN requirements still apply. Write “Deceased” and the death date at the top. Follow the chart for the actual surviving-spouse, court-appointed-executor/administrator or other-filer population: return and identity/foreign-status documents, court certificate for the executor, and Form 1310 if a refund is due plus death certificate for the other-filer branch. The special under 18 birth-certificate/passport-entry rule also applies.

### 5. Choose the correct submission channel

Do not use the ordinary 1040/1040-NR return address.

- **Mail:** Internal Revenue Service, ITIN Operation, P.O. Box 149342, Austin, TX 78714-9342.
- **Private delivery:** Internal Revenue Service, ITIN Operation, Mail Stop 6090-AUSC, 3651 S. Interregional Hwy 35, Austin, TX 78741-0000. The service can explain written proof of mailing.
- **Designated authenticating TAC:** appointment only, 844-545-5640. For dependent applicants it authenticates passports, national IDs and birth certificates; do not assume every document can be authenticated there. Authenticated documents are returned at the visit. A TAC without authentication service mails originals and the application to Austin.
- **AA:** helps complete/file W-7 and sends originals or issuing-agency-certified copies to the IRS for all applicants.
- **CAA:** authenticates originals or issuing-agency-certified copies except foreign military IDs; for dependents only passports and birth certificates. It returns authenticated documents immediately and attaches a certificate of accuracy for each W-7. Other dependent documents go to the IRS as originals or issuing-agency-certified copies.

Both AAs and CAAs must interview each applicant in person. Video may be used for the interview only; a CAA must possess the originals or issuing-agency-certified copies during it. Becoming an AA/CAA is the separate electronic agent application and required training, not a taxpayer's W-7 application.

### 6. Filing, payment and what happens next

File a first-time complete W-7/return package by the actual return due date, or timely request an extension if the return cannot be filed then. The W-7 instructions warn of possible refundable-credit consequences for an untimely/incomplete package; this Guide does not determine credit eligibility.

The ITIN application does not replace underlying return/payment duties. For Form 1040-ES, 1040-ES (NR) or 4868, complete the required information, write “ITIN TO BE REQUESTED” where the number is requested, and do not attach W-7. Do not wait for an ITIN before meeting an applicable estimated-payment or extension obligation.

Keep a copy of the application. The IRS sends the status notice by mail and returns originals to the W-7 mailing address. Allow 7 weeks, or 9–11 weeks for 15 January–30 April applications or overseas filing; call if no notice arrives by then. If originals have not returned within 60 days, call. A prepaid Express Mail/courier envelope can be enclosed. If documents are needed within 60 days, consider an appropriate authenticating TAC or CAA, subject to the actual document limits above. Help: 800-829-1040 in the US; 267-941-1000 outside.

You cannot e-file any return using an ITIN during the calendar year in which that ITIN is assigned, including a prior-year return. Multiple-year returns may be attached to W-7. E-filing is available in following calendar years.

### Expiry: general rule and calendar boundary

The December 2024 W-7 instructions state: “If your ITIN wasn’t included on at least one U.S. federal tax return for the last 3 consecutive tax years, it expires on December 31 of the third consecutive tax year, and must be renewed before being used again on a U.S. federal tax return.” They also require renewal with a federal return for an ITIN assigned before 2013 that was never renewed.

**This Guide does not convert the return's tax year into a certified calendar expiry date.** Establish the individual's actual expired status independently before applying the renewal method. The IRS ITIN landing page read on 3 December 2026 says to renew if expired and needed for an income tax return; that reading did not establish a dated nonuse cohort or resolve the worked case's calendar conversion. No concrete expiry or renewal-eligibility result below is usable on the strength of the arithmetic alone.

## Worked cases

**Renew, or wait?** The original scenario is an applicant whose ITIN was last included on a federal return for tax year 2022, absent from the 2023, 2024 and 2025 returns, with a 2026 return that needs the number. The former 31 December 2025 expiry result is withdrawn. No actual filing dates or independent expired-status facts are supplied, so this Guide certifies neither that date nor a different expiry date and does not determine renewal eligibility for this applicant. If actual expired status is established, use the complete renewal package above; bank information-return use alone does not require renewal.

**The following historical arithmetic record is nonoperational. Its name, formula and expected 2025 value are not a certified expiry date, renewal decision or filing instruction.**

```oa-check
name: ITIN expires after three unused tax years
inputs:
  last_year_on_return: 2022
  consecutive_years: 3
steps:
  - expiry_year: last_year_on_return + consecutive_years
expected:
  expiry_year: 2025
```

## When to refuse or refer

### Boundary and exception table

| Situation | Action |
| --- | --- |
| R-W7-SSN: person has/can get an SSN, or SSN application pending | Do not prepare W-7; resolve SSA eligibility/pending application first |
| Spouse/dependent without own return or established allowable benefit | No application/renewal on that basis |
| ITIN used only on a third party's information return | No renewal solely for that use |
| R-W7-EXCEPT: exception claimed without return | Establish exact branch and complete evidence; no invented exception or treaty entitlement |
| R-W7-TREATY: box a or f treaty claim | Establish actual treaty entitlement and identify the article before using the exception; no treaty eligibility is assumed |
| R-W7-DEP: dependent residency/benefit unclear | Obtain the missing actual facts/documents; do not conclude eligibility from a passport alone |
| Need an original document within 60 days | Consider an eligible TAC/CAA channel, rather than promising every document can be returned at once |
| First calendar year the ITIN is assigned | No e-file using that number in that calendar year |
| R-W7-CAA: signer wants to become an acceptance agent | Separate electronic agent application/training |
| Deceased applicant | Use the actual deceased-applicant chart and authorized signer |

## Completion checklist

- Actual SSN eligibility/pending status resolved; required denial or permitted study-only substitute obtained.
- Actual tax purpose, own return/allowable benefit and reason selection established; required dependent/visa/foreign-address fields completed.
- Original return(s) attached to front, SSN area blank, or complete documented exception with treaty evidence where applicable.
- Current original/issuing-agency-certified evidence matches the application; passport or required document combination, photograph, under 18 birth-certificate and dependent-residency requirements met.
- Original signature or valid authorized signature and supporting POA/guardianship documents supplied.
- Renewal 6e/6f and legal-name-change evidence completed; actual expired status independently established.
- Correct Austin channel/address and document authentication limits applied.
- Applicant told the issuance-calendar-year e-file prohibition and actual notice/document follow-up periods.

## Sources

Historical 13 November 2026 source/review records are retained as prior research records; they do not establish that every operative paragraph was then read. The entries below identify the selected readings used for this revision; the displayed instruction edition remains December 2024.

| Source / actual scope | URL | Date read / displayed edition |
| --- | --- | --- |
| W-7 eligibility, SSN, application/renewal, documents/table/footnotes, reason fields, exceptions 1–5/evidence, signatures/deceased, channels, deadlines/processing/e-file/extension-estimate and attributed general expiry | https://www.irs.gov/instructions/iw7 | 2026-12-03; instructions revised December 2024; page updated 24 August 2026 |
| AA/CAA authentication/COA/interview, agent-application boundary and 1 June 2026 Exception 1(a) agreement/EIN update | https://www.irs.gov/individuals/itin-acceptance-agent-program | 2026-12-03; page updated 30 April 2026 |
| ITIN landing-page renewal/after-application passage; no dated nonuse cohort/calendar-expiry determination supplied by that reading | https://www.irs.gov/itin | 2026-12-03 |

Not yet confirmed: the worked scenario’s concrete calendar expiry. That legal outcome is withdrawn, not a usable filing result. Credit/filing-status computations and underlying treaty/return eligibility are outside this application method and require their own applicable facts and authority.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-itin-form-w-7` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-itin-form-w-7. If neither is available, confirm every figure against the official source pages cited above before relying on it.
