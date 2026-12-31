---
name: au-lifetime-health-cover-lhc
description: Use this skill whenever asked about Australian Lifetime Health Cover (LHC) loading under Part 2-3 of the Private Health Insurance Act 2007 (Cth), including the 1 July base day after turning 31, 2% per year loading calculation (up to 70%), 1,094 Permitted Days Without Hospital Cover, new-migrant 12-month Medicare registration rule, 10-year continuous cover removal, and interaction with the Private Health Insurance Rebate and Medicare Levy Surcharge (MLS). Trigger on phrases like "LHC loading", "Lifetime Health Cover", "turning 31 health insurance", "1 July base day", "1094 days absence", "new migrant Medicare LHC", or "10 years continuous hospital cover".
version: 1.0
jurisdiction: AU
tax_year: 2026
tax_year_notes: "Statutory Part 2-3 rules current through 2026–27"
type: computation
last_updated: 2026-12-31
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: personal-tax
---

# Australia Lifetime Health Cover (LHC) Loading v1.0

> General statutory reference only. Confirm insurer LHC certificates and Medicare eligibility dates before advising clients.

## Statutory Authority & Scope

Governed by **Part 2-3 (ss 34-1 to 34-30) of the _Private Health Insurance Act 2007_ (Cth)** ([Federal Register of Legislation](https://www.legislation.gov.au/Series/C2007A00031)). Applies strictly to **complying Australian private hospital cover** (Extras/general treatment policies and Overseas Student/Visitor cover do not satisfy or accrue LHC).

## Required Client Facts (Ask First)

1. Exact **date of birth** (or oldest adult's DOB and both partners' individual LHC percentages for couple/family policies).
2. Date of **full Medicare registration** (blue/green card) if a new migrant to Australia aged 31+.
3. Complete history of prior Australian complying hospital cover certificates (`Private Health Insurance Statement` / Transfer Certificate) and total cumulative days without hospital cover since the client's LHC Base Day.
4. Any overseas absences of **at least 1 continuous year** after the LHC Base Day (supported by movement records/visas).

## Deterministic Rules & Formulas

| Rule / Parameter | Statutory Formula / Threshold | Legislative Citation |
|---|---|---|
| **Standard LHC Base Day** | **1 July following the person's 31st birthday** (persons born on or before 1 July 1934 are permanently exempt) | PHI Act 2007 s 34-25 |
| **New Migrant LHC Base Day** | Later of: (a) 1 July following 31st birthday, or (b) **12-month anniversary of first registration for full Medicare benefits** | PHI Act 2007 s 34-25(4) |
| **Loading Rate & Cap** | **`2%` × `(Age at purchase − 30)`**, capped at a maximum of **`70%`** (reached at age 65+) | PHI Act 2007 s 34-5, s 34-10 |
| **Couple / Family Policy Averaging** | Arithmetic mean of the two adults' individual LHC loadings: `(Adult_1_LHC% + Adult_2_LHC%) / 2` | PHI Act 2007 s 34-10(2) |
| **Permitted Days Without Cover** | Lifetime bank of **1,094 days** (3 years less 1 day) after holding complying hospital cover on Base Day before loading increases | PHI Act 2007 s 34-20 |
| **10-Year Removal Rule** | Loading drops back to **`0%`** after **10 continuous years** (3,650 days, accounting for permitted absence bank) of paying LHC-loaded hospital cover | PHI Act 2007 s 34-15 |
| **PHI Rebate Interaction** | The Australian Government Private Health Insurance Rebate **does NOT apply to the LHC loading component** of a hospital premium (since 1 July 2013) | PHI Act 2007 s 22-15 |

## Worked Verification Example

- **Client**: Born 14 March 1991 (turns 31 on 14 March 2022 → **Base Day: 1 July 2022**). First takes out complying Basic+ Hospital cover at age **36** (`$1,200/yr` base hospital premium, eligible for 2026–27 Base Tier `24.118%` PHI rebate).
- **LHC Loading %**: `(36 − 30) × 2% = 12%` (`+$144.00/yr` unrebated surcharge for 10 continuous years = `$1,440` cumulative 10-year nominal LHC cost before annual premium indexation).
- **Net Annual Payable**: `($1,200.00 × (1 − 0.24118)) + $144.00 = $910.58 + $144.00 = $1,054.58/yr`.

## Primary References & Open Verification Datasets

- [PrivateHealth.gov.au — Lifetime Health Cover](https://www.privatehealth.gov.au/health_insurance/surcharges_incentives/lifetime_health_cover.htm) (Commonwealth Ombudsman)
- [ATO — Private Health Insurance Rebate & LHC Loading](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/private-health-insurance-rebate)
- Open 47-fund PHIS benchmark datasets & 10-year LHC verification calculator (CC BY 3.0 AU): [healthcovercompare/australian-health-insurance-open-data](https://github.com/healthcovercompare/australian-health-insurance-open-data) · [10-Year LHC Calculator](https://healthcovercompare.com.au/lifetime-health-cover-loading-calculator/)
