---
jurisdiction: US-CA
applicable: [IT-IND, IT-CORP, VAT, SC, PR, TP, XB]
not_applicable: {}
covered_by:
  IT-IND: ca-540-individual-return
  IT-CORP: ca-llc-fee-and-tax
  VAT: california-sales-tax
  SC: ca-payroll
  PR: ca-payroll
  XB: ca-residency-leaving-california
partial:
  IT-IND: "2026 blind and senior exemption credits, exemption-credit and itemized-limitation AGI levels, AMT amounts, excess business loss limit, renter's credit amounts and the renter's credit income limits for separate, head of household and surviving spouse filers, and CalEITC, YCTC and FYTC amounts not yet published by the FTB; 2025 amounts shown"
  IT-CORP: "LLC annual tax and fee only (with Form 568 and the PTE elective tax); no Form 100 or 100S corporation franchise tax skill"
  TP: "no transfer pricing or combined-report skill"
---

# California (US-CA): tax pack

Calendar tax year for individuals. Income tax authority: the Franchise Tax Board (FTB), ftb.ca.gov; sales and use tax: the California Department of Tax and Fee Administration (CDTFA); payroll: the Employment Development Department (EDD). Currency: US dollars. California taxes residents on all income at nine rates from 1% to 12.3% (2026 FTB tax rate schedules), plus a 1% Behavioral Health Services Tax on taxable income over $1,000,000 (R&TC 17043). It follows the Internal Revenue Code as of January 1, 2025 (R&TC 17024.5) and so does not follow the One Big Beautiful Bill Act. An LLC doing business in California pays an $800 annual tax. A US state: federal income tax, FICA and FUTA sit on top of every domain here.

## Domains

| Domain | Skill | Status |
|---|---|---|
| IT-IND, individual income tax (method, the `covered_by` owner) | ca-540-individual-return | checked against the law (partial) |
| IT-IND, individual income tax (figures card, linked from the method) | ca-income-tax | accountant-reviewed (partial) |
| IT-IND, estimated tax | ca-estimated-tax-540es | checked against the law |
| IT-IND, how a salary is taxed (employee: PIT brackets, SDI, Behavioral Health Services Tax, withholding) | ca-salary-tax-employee | accountant-reviewed |
| IT-IND, health coverage penalty | ca-form-3853-coverage | checked against the law |
| IT-IND, personal credits (dependent care, joint custody, dependent parent, senior head of household, adoption, renter's) | ca-personal-credits | accountant-reviewed (partial) |
| IT-CORP, LLC annual tax and fee (the `covered_by` owner) | ca-llc-fee-and-tax | checked against the law (partial) |
| IT-CORP, single-member LLC Form 568 filing | ca-smllc-form-568 | checked against the law |
| IT-CORP, partnership return (Form 565, multi-member Form 568, California Schedule K-1) | ca-partnership-return-565-568 | accountant-reviewed (partial) |
| IT-CORP, pass-through entity elective tax | ca-pte-elective-tax | checked against the law |
| IT-IND and IT-CORP, FTB deadlines, penalties and interest (individuals and businesses) | ca-deadlines-penalties-interest | accountant-reviewed (partial) |
| VAT / sales and use tax | california-sales-tax | checked against the law |
| VAT, crypto and digital assets (crypto sales and swaps, goods paid in crypto, NFTs, 2027 digital products) | ca-crypto-sales-tax | accountant-reviewed |
| SC and PR, payroll withholding, SDI and unemployment insurance | ca-payroll | checked against the law |
| IT-CORP and IT-IND, New Employment Credit (wind-down, carryover, recapture) | ca-new-employment-credit | accountant-reviewed |
| XB, cross-border and residency | ca-residency-leaving-california | checked against the law |
| XB, federal nonresident alien or dual-status filer (California return after a 1040-NR, treaties, filing status) | ca-nonresident-alien-dual-status | accountant-reviewed |
| Workflow, freelancer intake | us-ca-freelance-intake | checked against the law |
| Workflow, federal and California assembly | us-ca-return-assembly | checked against the law |
| IT-IND, crypto and digital assets (California differences: no capital gains rate, personal theft losses) | ca-crypto-income-tax | accountant-reviewed |
| Bookkeeping | ca-bookkeeping-monthly-close | accountant-reviewed |
| Formation | ca-formation | checked against the law |
| Formation, closing a dormant entity (FTB voluntary administrative dissolution and cancelation) | ca-voluntary-administrative-dissolution | accountant-reviewed |

Each job in `covered_by` names one skill. The other files in a row with the same domain do a different step of that job (figures, estimates, a filing, a workflow) and link to the owner. `ca-540-es-estimated-tax` was retired on 2026-11-13; its content is in `ca-estimated-tax-540es`. `ca-sales-use-tax` was retired on 2026-11-13; its content is in `california-sales-tax`.

Out of scope for this pack: property tax (county level); corporate franchise tax on Form 100 and S corporations on Form 100S; cannabis, fuel, insurance and other industry taxes; local business taxes (city and county). California has no estate or inheritance tax.

## Official sources

- 2026 California Tax Rate Schedules: https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf (read 2026-11-13)
- FTB Tax News, October 2026 (2026 indexing: standard deduction, exemption credits, renter's credit limits): https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html (read 2026-12-03)
- 2026 Instructions for Form 540-ES: https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf (read 2026-11-13)
- 2025 California 540 Personal Income Tax Booklet: https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf (read 2026-11-13)
- 2025 Schedule CA (540) instructions: https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html (read 2026-11-13)
- R&TC 17024.5 (IRC conformity date): https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17024.5 (read 2026-11-13)
- R&TC 17043 (Behavioral Health Services Tax): https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17043 (read 2026-11-13)
- R&TC 17014 (residents): https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17014 (read 2026-11-13)
- FTB limited liability company: https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html (read 2026-11-13)
