---
name: fr-freelance-intake
description: "ALWAYS USE THIS SKILL when a user asks for help preparing their French tax returns AND mentions freelancing, auto-entrepreneur, micro-entrepreneur, entreprise individuelle, profession libérale, or self-employment. Trigger on phrases like \"aide-moi avec mes impôts\", \"préparer ma déclaration\", \"I'm a freelancer in France\", \"I'm an auto-entrepreneur\", \"prepare my 2042-C-PRO\", or any similar phrasing where the user is a France-resident self-employed individual needing tax return preparation. This is the REQUIRED entry point for the French self-employed tax workflow -- every other skill in the stack (france-vat-return, fr-income-tax, fr-social-contributions, fr-return-assembly) depends on this skill running first to produce a structured intake package. Uses upload-first workflow -- the user dumps all their documents and the skill infers as much as possible before asking questions. Uses concise structured question batches instead of one-at-a-time prose. Built for speed. France full-year resi"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/fr-freelance-intake"
  jurisdiction: "FR"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# France: intake for a self-employed person's tax returns (micro-entrepreneur, entreprise individuelle, profession libérale)

This skill runs the intake for a France-resident self-employed individual: it sorts the client into scope or out of scope, collects and reads the documents, confirms the facts and hands a structured package to `fr-return-assembly`. Figures are for tax year 2026. France taxes the previous year's income, so two sets of numbers are live at once: the micro turnover limits for income of 2025 declared in 2026 come from the rows marked "Income of 2025" in the micro table below, while the VAT franchise limits, the micro-social contribution rates, the Acre rates and the micro limits for income received in 2026 (declared in 2027) are those in force during 2026. Use the operative income year and period attached to each rule; source-read dates are listed below. The ordinary 2026 filing dates for income of 2025 have passed, so establish whether this is an already-filed correction, a late return or preparation for a later filing. Do not carry a 2026 form box or VAT-payment schedule into 2027 without its applicable instructions.

## What this file is

The intake orchestrator for France-resident self-employed individuals. The French content skills (`fr-income-tax`, `fr-social-contributions`, `france-vat-return`, `fr-cfe`) and the assembly orchestrator (`fr-return-assembly`) expect this skill to run first and produce a structured intake package.

This skill does not compute any tax figures. Its job is to collect all the facts, parse all the documents, confirm everything with the user, and hand off a clean intake package to `fr-return-assembly`.

## Design principles

v1.0 follows the upload-first, inference-then-confirm pattern:

1. **Compact refusal sweep** using the host’s available structured-question tool: short scope questions batched within the host’s limits.
2. **Upload-first workflow**: after the refusal check, the user drops in everything they have.
3. **Inference pass**: the assistant parses every document and extracts as much as possible.
4. **Gap-filling only**: the assistant asks the user ONLY about what is missing, ambiguous, or needs confirmation.
5. **Single confirmation pass** at the end: show the full picture, let the user correct anything wrong, hand off to downstream skills.

Target: intake completes in 5 minutes for a prepared user, 15 minutes for a user who has to go and fetch documents.

## Critical operating principles

**Do not narrate the workflow.** Do not say "Phase 1," "Phase 2," "Now I'll ask you about deductions." Just do the work.

**Do not ask questions that have already been answered.** If the refusal check established the user is a micro-entrepreneur, do not later ask about business structure. Track what is known.

**Do not ask about things visible in uploaded documents.** If the bank statement shows URSSAF payments, do not ask "did you pay cotisations." Confirm what you see, do not re-ask.

**Use the host’s available structured-question tool for multiple-choice questions, within its limits.** If none is available, present the same choices in one concise numbered batch. Use text input for genuinely open-ended facts. Do not assume a particular tool name exists.

**Prefer batching.** Ask 3 related questions in a single message when they do not depend on each other's answers.

**Be terse but complete.** No hedging, no "let me know if you have questions," no "I hope this helps."

**Exception for blocking decisions.** If a single question determines whether the user is in scope or out of scope, ask it on its own.

## The year and the filing window

**Which return is this?** Ask it before anything else, because it decides which column of every table applies.

- **Income of 2025 (the return filed in 2026).** The ordinary filing dates have passed. The impots.gouv.fr page "Les modalités de la déclaration de revenus en 2026" gives the online deadlines by département: "jeudi 21 mai au plus tard (23h59) pour les départements n° 01 à 19 et les non-résidents ; jeudi 28 mai au plus tard (23h59) pour les départements n° 20 à 54 ; jeudi 4 juin au plus tard (23h59) pour les départements n° 55 à 974 et 976", and the paper return "au plus tard le mardi 19 mai 2026 à minuit" (https://www.impots.gouv.fr/les-modalites-de-la-declaration-de-revenus-en-2026). After the notice of assessment, the page permits “Corriger ma déclaration en ligne” from the service opening until mid-December. Check the actual account/channel and eligible correction; do not promise that every change can be transmitted online. The current page does not establish the old mid-August opening claim. A client who never filed is a late filer: refer (see "When to refuse or refer").
- **Income of 2026 (the return filed in 2027).** The intake can be run now to prepare. Use the 2026 columns of the tables below. This read does not verify the 2027 filing dates or final form boxes. Keep those fields pending until the applicable official instructions are read.

## Section 1: The opening

When triggered, respond with ONE message that:

1. One-line greeting (no paragraph of expectation-setting)
2. One-line summary of the flow (scope check, then upload, then gaps, then handoff to return assembly)
3. One-line reviewer reminder (must be reviewed by an expert-comptable before filing)
4. Launch the refusal sweep immediately using the host’s available structured-question tool, with the year question first

**Example first message:**

> Let's get your French self-employed return ready. Quick scope check, then you upload your documents, then I fill in the gaps. Target time: 10 minutes.
>
> Reminder: everything I produce needs to be reviewed and signed off by an expert-comptable or qualified tax professional before you file anything with the DGFiP or URSSAF. I'm not a substitute for review.
>
> Scope check:

Then immediately call the host’s available structured-question tool with the year question and the refusal questions.

**Do NOT:**
- Write a welcome paragraph
- Explain the phases
- Ask "are you ready to start"
- List what documents you will eventually need
- Give a disclaimer beyond the one reviewer line

## Section 2: Refusal sweep (compact)

Present the refusal sweep as a concise batch using the available host tool, splitting only as its limits or dependent answers require. Use equivalent numbered single-select choices if the host has no tool.

**The questions to ask first:**

~~~
Q0: "Which income year?"
    Options: ["Income of 2025: correcting the return already filed in 2026", "Income of 2025: return not filed yet", "Income of 2026: preparing the return due in 2027"]

Q1: "Business type?"
    Options: ["Micro-entrepreneur (auto-entrepreneur)", "Entreprise individuelle (EI) au réel", "EURL (gérant associé unique)", "SASU (président associé unique)", "Profession libérale", "Not sure"]

Q2: "Turnover (chiffre d'affaires hors taxes) compared with the micro limits for that year?"
    Options: ["Below the limit for my activity in both of the two previous years", "Above the limit in one of the two previous years", "Above the limit in both of the two previous years", "Not sure"]

Q3: "TVA regime?"
    Options: ["Franchise en base (no TVA charged)", "Réel simplifié (CA12 annual + 2 acomptes)", "Réel normal (CA3 monthly/quarterly)", "Not sure"]
~~~

Show the user the limit that applies to the year chosen at Q0, read from the micro table below. Never show the 2025 limits to a client preparing 2026 income, or the reverse.

**Micro regime (régime micro-fiscal): turnover limits and flat allowances**

The retained source read used the page labelled "Vérifié le 13 mai 2026".

| What | Value | Note | Source |
| --- | --- | --- | --- |
| Income of 2025: sales of goods and eligible accommodation outside furnished-letting regimes, turnover of 2024 or 2023 | EUR 188,700 | "ne doit pas avoir dépassé 188 700 €" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Income of 2025: other services (BIC) and liberal activity (BNC), turnover of 2024 or 2023 | EUR 77,700 | "ne doit pas avoir dépassé 77 700 €" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Income received in 2026: sales of goods and eligible accommodation outside furnished-letting regimes, turnover of 2025 (N-1) or 2024 (N-2) | EUR 203,100 | "n’a pas dépassé 203 100 €" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Income received in 2026: services (BIC) and liberal activity (BNC), turnover of 2025 or 2024 | EUR 83,600 | "n’a pas dépassé 83 600 €" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Flat allowance, sales of goods and eligible accommodation outside furnished-letting regimes (BIC), excluding furnished letting | 71% | "Le taux d'abattement est de 71 %" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Flat allowance, services (BIC) | 50% | "Le taux d'abattement est de 50 %" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Flat allowance, liberal activity (BNC) | 34% | "Le taux d'abattement est de 34 %" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Minimum allowance | EUR 305 | "Le montant de l’abattement ne peut pas être inférieur à 305 €" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Flat income tax payment (versement libératoire), eligible commerce/catering/accommodation excluding furnished letting | 1% | "1 % pour les activités de commerce, restauration et logement" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Flat income tax payment, other BIC activities | 1.7% | "1,7 % pour les autres activités relevant des BIC" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Flat income tax payment, BNC | 2.2% | "ce taux est de 2,2 %" | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |

Turnover alone does not settle micro eligibility: establish the activity, any real-regime option, and the actual start date; prorate a short reference year where the law requires it. The ordinary turnover test forces exit only after two consecutive years over the applicable limits. The page says the income of year N is excluded "uniquement si l’un des seuils a été dépassé pendant 2 années consécutives, en N-1 et en N-2" (https://entreprendre.service-public.gouv.fr/vosdroits/F23267). One year over the limit does not end the regime. Furnished tourist lets have their own limits and allowances on that page: if the client lets furnished tourist accommodation, read them there, or use `fr-rental-income`.

**Match the flat-payment ceiling to the option year**

The DGFiP explicitly distinguishes an option for 2026, using RFR of 2024, from an option for 2027, using RFR of 2025. The two one-part figures were different cohorts, not competing ceilings for the same year. Use the number of household shares in N-2 and the actual notice’s income year.

| Option year / RFR year | Household shares | Limit, EUR | Official source |
|---|---|---|---|
| 2026 / 2024 | 1 | 29,315 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |
| 2026 / 2024 | 2 | 58,630 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |
| 2026 / 2024 | 2.5 | Derived 73,287.5 (29,315 × 2.5); DGFiP example says strictly below 73,288 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |
| 2026 / 2024 | 3 | 87,945 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |
| 2027 / 2025 | 1 | 29,579 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |
| 2027 / 2025 | 2 | 59,158 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |
| 2027 / 2025 | 2.5 | Derived 73,947.5 (29,579 × 2.5); DGFiP example says strictly below 73,948 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |
| 2027 / 2025 | 3 | 88,737 | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l |

The DGFiP method increases the one-part limit by 50% for each extra half-share or 25% per quarter-share; equivalently multiply by the actual N-2 share count. Do not invent a rounding rule for borderline RFR. The option also needs the applicable micro-fiscal and micro-social conditions and evidence that it was exercised; being under the RFR ceiling alone is not sufficient. An ordinary continuing-business option must be addressed to URSSAF by 30 September for the following year; for a creation, use the last day of the third month following the month of creation. [DGFiP option procedure](https://www.impots.gouv.fr/professionnel/le-versement-liberatoire).

The original example is income of 2025. Its reported RFR label/notice is 2024; confirm the underlying income year and obtain the applicable 2025-option/N-2 evidence rather than applying either table above to that historical case. That eligibility remains NON-USABLE until established. Check this point with one of our partner accountants.

**How to read each answer:**

Treat answers and invoice wording as supplied indicators. Verify the actual entity, income-tax regime, VAT account/option and mandatory return frequency; VAT frequency does not determine the income-tax regime.

- **Q1 = Micro-entrepreneur**: continue. Micro-fiscal and micro-social regime. Income is declared on the 2042 and its annex the 2042-C-PRO. Without the flat payment, turnover goes in "5KO (pour le déclarant 1) ou 5LO (pour le déclarant 2) : pour les activités de ventes ; 5KP (pour le déclarant 1) ou 5LP (pour le déclarant 2) : pour les activités de prestations de services", and liberal receipts "dans les cases 5HQ (pour le titulaire 1) ou 5IQ (pour le titulaire 2)" (https://www.impots.gouv.fr/professionnel/resultat-imposable-limpot-sur-le-revenu-ir-ou-limpot-sur-les-societes). With the flat payment, the turnover is declared in "5TA / 5TB / 5TE" according to the activity (https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-revenus-provenant-de-mon-activite-dauto-entrepreneur).
- **Q1 = EI au réel**: continue. Obtain the actual professional accounting period/closing and recognition method, complete accounts/ledger, asset records and relevant opening balances rather than treating calendar-year bank cash as the entire result. Forms: 2042, 2042-C-PRO, plus the professional results return: for BIC under the régime simplifié "une télé-déclaration de résultats n° 2031-SD et la liasse fiscale BIC-IS RSI composée des annexes n os 2033-A-SD à 2033-G-SD"; for BIC under réel normal, the actual 2031-SD and 2050-SD to 2059-G-SD family; for BNC under the déclaration contrôlée "une déclaration de résultats n° 2035-SD et la liasse fiscale BNC composée des tableaux n os 2035 A, AS, B, E, F et G" (https://www.impots.gouv.fr/professionnel/resultat-imposable-limpot-sur-le-revenu-ir-ou-limpot-sur-les-societes).
- **Q1 = EURL (gérant associé unique)**: continue ONLY if actual impôt-sur-le-revenu status is established for the relevant year and the personal-return route fits; entity status alone does not establish micro eligibility. If the EURL is at impôt sur les sociétés (IS), stop: "An EURL at IS files a corporate return. I'm set up for personal income tax filings. You need an expert-comptable who handles IS returns."
- **Q1 = SASU**: stop. "A SASU is a company. I'm set up for self-employed individuals filing personal income tax. You need an expert-comptable who handles corporate tax and payroll."
- **Q1 = Profession libérale**: continue. BNC: micro-BNC (case 5HQ) or the déclaration contrôlée (2035), as above.
- **Q1 = Not sure**: ask one follow-up: "Did you register on the guichet unique (formalites.entreprises.gouv.fr) as a micro-entrepreneur, or do you have a SIRET with a full accounting obligation? Check your avis de situation SIRENE or your URSSAF online account for your status."
- **Q2 = Below in both years, or above in only one**: continue. That turnover pattern alone does not force exit; still verify activity exclusions, a real-regime option and any required short-year adjustment. Two consecutive excess years are needed for the ordinary threshold exit.
- **Q2 = Above in both of the two previous years**: continue with a flag. If the client is still filing as a micro-entrepreneur, the micro regime no longer applies to that year's income and the business moves to a réel regime. Verify against the turnover figures after inference.
- **Q2 = Not sure**: continue, infer from documents.
- **Q3 = Franchise en base**: continue, and test the franchise against the franchise table below. For supplies covered by the franchise, no output TVA is charged and related input TVA is not deducted. This does not exempt buyer-paid VAT on foreign services or taxable intra-EU acquisitions; collect those separately even for a franchised client. Invoices must carry the wording "TVA non applicable, article 293 B du CGI" (https://entreprendre.service-public.gouv.fr/vosdroits/F21746).
- **Q3 = Réel simplifié**: continue. Annual CA12 with two instalments, in July and December, at the percentages in the VAT filing table below. Input TVA may be deductible only under its actual invoice, business-use and exclusion conditions; it is not automatically recoverable.
- **Q3 = Réel normal**: continue. Monthly CA3, or quarterly where the VAT due each year is below the quarterly limit in the VAT filing table below.
- **Q3 = Not sure**: ask one follow-up: "Do your invoices include TVA (at one of the rates in the VAT rate table)? That wording is an indicator of a claimed franchise, not proof of eligibility; test both years and the actual supply scope. If you charge TVA and file monthly or quarterly, you're réel normal. If you file one annual TVA return with two advance payments, you're réel simplifié."

**The franchise en base de TVA for 2026**

The retained source read used the page labelled "Vérifié le 01 janvier 2026" and says that the proposal from the 2025 finance law "visant à instaurer un seuil unique de franchise en base de TVA de 25 000 € a été abandonnée" (https://entreprendre.service-public.gouv.fr/vosdroits/F21746). Any document or software that applies a single lower threshold is wrong for 2026. Each limit is "inférieur ou égal" to the amount, on turnover excluding VAT. Each activity has two: a basic limit on the previous calendar year (N-1) and a higher limit on the current year (N).

| What | Value | Note | Source |
| --- | --- | --- | --- |
| Abandoned single threshold (never apply it) | EUR 25,000 | "seuil unique de franchise en base de TVA de 25 000 € a été abandonnée" | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 (2026) |
| Ordinary national total turnover, previous year (N-1) | EUR 85,000 | "est inférieur ou égal à 85 000 € (seuil de la franchise en base de TVA)" | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 |
| Ordinary national total turnover, current year (N) | EUR 93,500 | "est inférieur ou égal à 93 500 € (seuil majoré de la franchise en base de TVA)" | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 |
| National services component under ordinary regime, previous year (N-1) | EUR 37,500 | "est inférieur ou égal à 37 500 € (seuil de la franchise en base de TVA)" | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 |
| National services component under ordinary regime, current year (N) | EUR 41,250 | "est inférieur ou égal à 41 250 € (seuil majoré de la franchise en base de TVA)" | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 |
| A lawyer's regulated work, and authors' and performers' works, previous year (N-1) | EUR 50,000 | "inférieur ou égal à 50 000 € (seuil de la franchise en base de TVA)" | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 |
| Same, current year (N) | EUR 55,000 | "est inférieur ou égal à 55 000 € (seuil majoré de la franchise en base de TVA)" | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 |

These ordinary limits concern national turnover evaluated under CGI article 293 D, not automatically all worldwide bank receipts. For a general B2B service located in the German customer’s state, establish its place and recipient liability before deciding whether it enters French national turnover. Collect national total turnover and its services component. A short creation year needs the applicable proration; do not assume a full-year ceiling. The special lawyer/author/performer regime also has other-operation limits of EUR 35,000 in N-1 and EUR 38,500 in N, alongside the qualifying regulated/copyright-operation EUR 50,000/55,000 pair; architects are not automatically included as authors. [CGI articles 293 B and 293 D](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006162567/2026-10-29).

Crossing the basic limit of the previous year brings VAT "dès le 1er janvier de l’année suivante"; crossing the higher limit during the current year brings VAT "dès le 1 er jour de dépassement" (https://entreprendre.service-public.gouv.fr/vosdroits/F21746). The franchise limits and the micro limits are different numbers: a micro-entrepreneur can stay in the micro regime and still have to charge VAT.

**After Q0 to Q3 pass, ask the second batch of scope questions (also batched):**

~~~
Q4: "URSSAF registration status?"
    Options: ["Registered and paying cotisations", "Recently registered (started in the last 12 months)", "Not registered / pending", "Cipav-affiliated (profession libérale réglementée)"]

Q5: "Marital status and household?"
    Options: ["Single (ordinary base 1 part, before verified increases)", "Married / PACSé - déclaration commune", "Married / PACSé - déclaration séparée (confirm actual basis and year)", "Single parent (parent isolé)"]

Q6: "Other income sources in the year?"
    Options: ["None: self-employment only", "Employment income (salaires)", "Rental income (revenus fonciers)", "Investment income (dividends, interest, capital gains)", "Multiple of the above"]

Q7: "Prior year filing status?"
    Options: ["Filed the previous year's return on time", "Filed the previous year's return late", "First year filing", "Did not file the previous year's return"]

Q8: "Régime matrimonial (if married/PACSé)?"
    Options: ["Communauté réduite aux acquêts (if evidenced)", "Communauté universelle", "Séparation de biens", "Not married / Not applicable"]
~~~

- **Evaluate Q4, registered and paying**: continue. Standard micro-social, or cotisations au réel.
- **Evaluate Q4, recently registered**: continue with a flag. Acre (aide aux créateurs et repreneurs d'entreprise) may apply. For a micro-entrepreneur it is not a three-year relief: the reduced-rate column is headed "Jusqu'à la fin du 3ème trimestre civil suivant celui de la date d'inscription", and the reduced rate depends on whether the activity started up to 30 June 2026 or from 1 July 2026 (micro-social table below). Ask for the start date. Acre is not automatic. Check the eligible category or qualifying zone, statutory exclusions, control where relevant, and the application/acceptance. Decree 2026-69 articles 2 and 3 apply the micro-social changes, including the 60-day application rule incorporated by article 2, to creations/reprises from 1 July 2026. Do not impose that new window retrospectively on an earlier micro start; establish its actual applicable application rules. The three-year waiting period runs from the end of the earlier exemption, not simply the date of the earlier creation. [Operative decree](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053449085).
- **Evaluate Q4, not registered or pending**: continue with a flag. Registration is required. Note it in the action items.
- **Evaluate Q4, Cipav-affiliated**: continue with a flag. Cipav covers certain regulated liberal professions and has its own micro-social rate (micro-social table below).
- **Evaluate Q5**: note for the family quotient (quotient familial). A couple filing jointly has 2 parts; the page says "1 demi-part pour chacun des 2 premiers enfants à charge 1 part entière à partir du 3 e". For children in shared residence (résidence alternée) the page prints 0.25 part for one child, 0.5 for two, 1 for three, then 0.5 for each further child (https://www.service-public.gouv.fr/particuliers/vosdroits/F2705). Parts for a single parent and the caps on the benefit of each half-part are in `fr-income-tax` and `fr-personal-income-tax`.
- **Evaluate Q6**: note for a multi-schedule return. Employment income goes in the salary section of the 2042, where the flat deduction for professional expenses in the salary table below applies unless actual expenses (frais réels) are claimed. Rental income goes to `fr-rental-income`. Investment income goes to `fr-capital-gains`: the flat tax (prélèvement forfaitaire unique) is made of an income tax part and social levies whose total depends on the income and the year (investment income table below). Never write a single combined rate for it.
- **Evaluate Q7**: note for penalty and interest risk and the prior year reference amounts.
- **Evaluate Q8**: obtain the actual marriage contract or PACS convention and property/ownership facts for the reviewer. Do not infer a default property regime from “married/PACSé” alone.

**Total time:** about 60 seconds if the user taps through.

**Micro-social contribution rates in force from 1 January 2026, and the Acre rates**

| What | Value | Note | Source |
| --- | --- | --- | --- |
| Sale of goods (BIC), full rate | 12.3% | "Achat/revente de marchandises (BIC) 12,3 %" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html (2026) |
| Commercial and craft services (BIC), full rate | 21.2% | "Prestations de services commerciales et artisanales (BIC) 10,6% 15,9% 21,2%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Other services (BNC), full rate | 25.6% | "Autres prestations de services (BNC) 25,6 %" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Regulated liberal professions under Cipav, full rate | 23.2% | "Professions libérales réglementées relevant de la Cipav (BIC et BNC) 23,2 %" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, sale of goods, activity started up to 30 June 2026 | 6.2% | "Vente de marchandises ( BIC ) 6,2% 9,3% 12,3%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, sale of goods, activity started from 1 July 2026 | 9.3% | "Vente de marchandises ( BIC ) 6,2% 9,3% 12,3%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, commercial and craft services, started up to 30 June 2026 | 10.6% | "Prestations de services commerciales et artisanales (BIC) 10,6% 15,9% 21,2%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, commercial and craft services, started from 1 July 2026 | 15.9% | "Prestations de services commerciales et artisanales (BIC) 10,6% 15,9% 21,2%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, other services (BNC), started up to 30 June 2026 | 12.8% | "Autres prestations de services ( BNC ) 12,8% 19,2% 25,6%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, other services (BNC), started from 1 July 2026 | 19.2% | "Autres prestations de services ( BNC ) 12,8% 19,2% 25,6%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, Cipav, started up to 30 June 2026 | 13.4% | "Professions libérales relevant de la Cipav (BNC) 13,4%* 17,4% 23,2%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |
| Acre, Cipav, started from 1 July 2026 | 17.4% | "Professions libérales relevant de la Cipav (BNC) 13,4%* 17,4% 23,2%" | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html |

The asterisk on the Cipav Acre rate is the page's: "pour les professions libérales relevant de la Cipav, le taux est réhaussé en tenant compte du taux minimum (somme des taux CSG/CRDS et du taux de retraite complémentaire non exonérés par l'Acre)". The Acre columns are headed "Débuts d'activité Jusqu'au 30/06/2026" and "Débuts d'activité à compter du 1/07/2026"; the full-rate column is headed "A compter du 1/01/2026". These are conditional rates for 2026 turnover. Acre relief also has the statutory turnover/receipt cap corresponding, after the relevant category allowance, to the annual social-security ceiling under CSS article D131-6-3 II. Do not apply a reduced rate to all receipts merely because micro status continues: obtain the actual period, remaining relief and cap calculation from the social-contribution workflow. For turnover of 2025, read the rate printed on the client's own URSSAF declarations; this skill does not carry the 2025 rates. The micro percentages are not a complete payment total: collect separate professional-training contributions and any valid VFL amount. Declare actual collected turnover under the chosen monthly/quarterly schedule, including the required nil declaration; do not infer taxable turnover from an invoice or a net bank payout alone. The flat income tax payment, where opted for, is collected with the contributions on the same periodic declaration.

## Section 3: The dump

Once the refusal sweep passes, immediately ask for the document dump. Single message. No preamble.

**Example:**

> Scope is good. Now upload everything you have for the year: drop it all in at once.
>
> - Business bank account statements for the whole year (CSV or PDF)
> - Sales invoices issued in the year (or an accounting software export)
> - Purchase invoices and receipts for business expenses
> - The previous year's avis d'impôt, and the return (2042 / 2042-C-PRO) if you have it
> - TVA returns for the year (CA3 or CA12), if you charge TVA
> - URSSAF attestation or contribution statements
> - URSSAF micro-entrepreneur monthly or quarterly declarations
> - CFE (cotisation foncière des entreprises) avis d'imposition
> - Any DGFiP or URSSAF correspondence
> - Purchase receipts for equipment (computers, tools, vehicles)
> - Anything else tax-related you have
>
> Don't worry about labelling or organising: I'll work out what each file is. Drag and drop when ready.

Then wait. Do not ask any other questions while waiting.

**If the user uploads a partial dump and says "that's what I have":** move to inference. Do not demand more. Request specific missing items during gap-filling.

**If the user says "I don't know what I have":** switch to guided mode:
> Check these places:
> - Business bank: download the year's statements as PDF or CSV
> - impots.gouv.fr: download the previous year's avis d'impôt and your returns
> - autoentrepreneur.urssaf.fr (if micro): download the annual attestation and your declaration history
> - Email: search for "facture", "TVA", "URSSAF", "impôts", "CFE"
> - Your expert-comptable from last year, if you had one
> - Accounting software: export the grand livre or the FEC
>
> Come back when you have something to upload. I'll work with whatever you bring.

## Section 4: The inference pass

When documents arrive, parse each one. For each document, extract:

**Bank statement:**
- Total deposits (candidate chiffre d'affaires / recettes)
- Recurring inflows (client payments with names)
- Outflows to URSSAF (cotisations sociales with dates and amounts)
- Outflows to the DGFiP / Trésor Public (income tax payments, instalments)
- Outflows to the DGFiP for TVA
- Outflows to suppliers (business expenses by category)
- CFE payment (the CFE is generally due by 15 December; see the CFE table below)
- Equipment purchases (potential immobilisations)
- Transfers to the personal account (prélèvements de l'exploitant)
- SaaS and software subscriptions
- Professional memberships (ordre professionnel, syndicat)
- Insurance payments (RC Pro, prévoyance, Madelin contracts)

**Sales invoices:**
- Client names and amounts HT (hors taxes) and TTC (toutes taxes comprises)
- Whether TVA was charged, and at which rate (VAT rate table below)
- Whether invoices carry "TVA non applicable, article 293 B du CGI" (franchise en base indicator)
- Total chiffre d'affaires reconciled against bank deposits
- Any foreign clients (EU or non-EU: autoliquidation implications)
- Any invoices with withholding (retenue à la source)

**Purchase invoices and receipts:**
- Expense category (charges courantes, immobilisations, achats de marchandises)
- TVA amount on each (candidate deduction under a réel regime only if its actual conditions are met; no deduction for supplies covered by the franchise)
- Supplier location (France, EU, non-EU)
- Equipment that may need capitalisation: collect unit and combined-system costs, use, acquisition date, ownership and the applicable BIC/BNC regime. The historical EUR 500 screen below does not establish immediate deduction for the actual asset
- Potentially restricted categories: retain the hunting, fishing, pleasure-residence and CGI article 39-4 questions, but do not label a debit deductible or blocked from its name alone; actual classification/exceptions require review

**Previous year's avis d'impôt and return:**
- Revenu fiscal de référence (RFR)
- Impôt net
- Number of parts (nombre de parts)
- BIC/BNC amounts declared
- Any carried-forward losses (déficits reportables)
- Prélèvement à la source (PAS) rate applied
- Instalments (acomptes contemporains)

**TVA returns (CA3/CA12):**
- Turnover and TVA collected for each period
- Input TVA claimed (TVA déductible)
- Any VAT credit carried forward
- CA12 annual summary with the instalments paid

**URSSAF statements and micro-entrepreneur declarations:**
- Monthly or quarterly chiffre d'affaires declared to URSSAF
- Contributions paid, and the rate applied (micro-social table above)
- Acre, if it applies, and the start date of the activity
- Versement libératoire, if opted for (rates in the micro table above)
- Any adjustment (régularisation) from prior years

**CFE avis:**
- Amount of CFE paid for the year
- Commune and base d'imposition
- Whether the year of creation exemption or the small-turnover exemption applies (CFE table below)

**After parsing everything, build an internal inference object.** Do not show the raw inference yet: turn it into a compact summary for the user in Section 5.

## Section 5: The confirmation

After inference, present a single compact summary message. Use a structured format that is fast to scan. Invite the user to correct anything wrong.

**Example summary message.** All names and amounts are hypothetical, in euro, for income of 2025. Preserve the original reported cash, identifiers and notice labels below. They are inputs to reconcile, not independently established liabilities; never apply the 2026 social-rate table to these 2025 payments. The stated 2.5 parts assumes the ordinary joint-couple/one-child charge conditions are actually met.

> Here's what I pulled from your documents. Skim and tell me what's wrong.
>
> **Identity**
> - Marie Dupont, married (déclaration commune), 1 child, so 2.5 parts
> - Full-year France resident (Lyon)
> - Micro-entrepreneur, SIRET on file (original fictional identifier: 123 456 789 00010; not registration evidence)
> - Activity: IT consulting (BNC)
> - TVA: reported franchise en base (article 293 B); eligibility still to be tested
>
> **Income (from bank statement and invoices)**
> - Receipts: 58,000
>   - Client A SARL: 30,000 (monthly retainer)
>   - Client B GmbH (Germany): 18,000 (project, service to an EU business)
>   - Various smaller clients: 10,000
> - No TVA collected (franchise en base)
>
> **Micro-entrepreneur declarations (from URSSAF)**
> - Quarter 1: 14,000 declared / 3,094 paid; Quarter 2: 15,500 / 3,426; Quarter 3: 14,500 / 3,205; Quarter 4: 14,000 / 3,094
> - Total declared: 58,000, matching bank deposits
> - Reported contributions paid: 12,819. The old 22.1% caption is a historical illustration, not a verified 2025 statutory rate; reconcile the actual declarations and periods.
> - Versement libératoire: reported option and paid amount 1,276 (58,000 × 2.2% is arithmetic only; actual 2025 option eligibility is not established).
>
> **CFE**
> - CFE 2025: 412 (Lyon), as reported
>
> **Original 2024 notice/RFR labels: confirm the underlying income year**
> - RFR labelled 2024: 42,000; a notice year is not automatically its income year
> - Parts: 2.5
> - Reported impôt net: 3,200; PAS rate: 7.5% (recorded inputs, not recomputed results)
>
> **Spouse income**
> - Not yet captured: will ask in gap-filling (déclaration commune)
>
> **Flags I already see:**
> 1. EU client (Germany): a service to an EU business. If the service is taxable in Germany, the customer accounts for the VAT and a déclaration européenne de services (DES) may be due. To be checked in `france-vat-return`.
> 2. Worldwide receipts of 58,000 do not automatically prove a French franchise overrun. If the 18,000 German service is located there under the general B2B rule, the remaining 40,000 still needs the smaller clients’ place-of-supply classification; 40,000 is not above the table’s 41,250 higher screen. The applicable historical 2025 rule, prior-year national turnover, start/overrun dates and option status are still missing. Actual franchise eligibility, registration date and invoice correction are NON-USABLE until established. Check this point with one of our partner accountants.
> 3. For the 2025-income case, identify actual RFR of N-2 (2023) and household shares, the option date/confirmation and the applicable 2025 ceiling. Neither the 2026 nor 2027 table decides that historical entitlement. The reported 2024 notice/RFR labels alone do not establish the required income year. Check this point with one of our partner accountants.
>
> **Is any of this wrong? Reply "looks good" or tell me what to fix.**

The following check reconciles the original 2025 example’s supplied cash figures only. It does not establish the statutory contribution rate, the validity of the VFL option, the French franchise turnover or an amount due. Matching EUR 1,276 arithmetically is not proof of eligibility.

```oa-check
name: France original 2025 intake cash reconciliation only
inputs:
  client_a: 30000
  client_b: 18000
  other_clients: 10000
  q1_receipts: 14000
  q2_receipts: 15500
  q3_receipts: 14500
  q4_receipts: 14000
  q1_paid: 3094
  q2_paid: 3426
  q3_paid: 3205
  q4_paid: 3094
  reported_vfl_paid: 1276
steps:
  - total_receipts: client_a + client_b + other_clients
  - declared_receipts: q1_receipts + q2_receipts + q3_receipts + q4_receipts
  - receipt_difference: total_receipts - declared_receipts
  - reported_contribution_cash: q1_paid + q2_paid + q3_paid + q4_paid
  - conditional_vfl_arithmetic: total_receipts * .022
  - vfl_cash_difference: reported_vfl_paid - conditional_vfl_arithmetic
  - remainder_after_german_client: total_receipts - client_b
expected:
  total_receipts: 58000
  declared_receipts: 58000
  receipt_difference: 0
  reported_contribution_cash: 12819
  conditional_vfl_arithmetic: 1276
  vfl_cash_difference: 0
  remainder_after_german_client: 40000
```

The DES rule: under article 289 B-III of the CGI, a business established in France files a déclaration européenne de services when, among other conditions, it supplies a service to a taxable person in another EU state who is liable for the VAT there (notice to the CA3, https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5426.pdf).

## Section 6: Gap filling

After the user confirms the summary (or corrects it), ask about things that cannot be inferred from documents. Use the host’s available structured-question tool where possible.

**Things that usually cannot be inferred:**

1. **Spouse's income**: if the couple files jointly, the spouse's salary, pension or other income is needed for the full 2042.
2. **Children and dependants**: number, ages, shared residence (résidence alternée), for the parts.
3. **Home office (local professionnel)**: whether a dedicated workspace exists, and the share of the home used.
4. **Frais réels vs the flat deduction**: for employment income, if any: keep the flat deduction in the salary table below or declare actual commuting and professional expenses.
5. **Tax reductions and credits**: donations, employing someone at home, childcare outside the home, investment schemes, energy works. Rates and caps are in `fr-income-tax` and `fr-personal-income-tax`.
6. **Madelin contracts**: prévoyance, mutuelle, supplementary pension for the self-employed. Record the contracts and the amounts paid, and flag them for the reviewer.
7. **Earlier losses (déficits antérieurs)**: carried-forward losses from prior years (not always on the avis d'impôt).

Call the host’s available structured-question tool with:

~~~
Q: "Professional workspace?"
   Options: [
     "Dedicated room at home, used ONLY for work",
     "Shared space at home (not exclusively professional)",
     "Separate business premises (bureau, coworking)",
     "No fixed workspace / work at client sites"
   ]
~~~

Under the eligible micro regime, taxable profit uses actual annual gross turnover/receipts excluding VAT less the applicable category allowance, with the EUR 305 minimum applied without creating a deficit; actual costs are not deducted again. The page computes taxable income as gross turnover less the flat allowance (https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-revenus-provenant-de-mon-activite-dauto-entrepreneur), so no home office expense is deducted. Collect the home office facts only for a client under a réel regime:

If option 1, ask for the room area and the total area of the home, to distinguish professional/private use and the actual asset/expense regime. Rent, interest, utilities and taxe foncière are questions to test, not automatic area-based deductions; ownership, the nature of the cost, evidence and the applicable recognition rules matter.
If option 2, flag it as a reviewer item: shared use reduces the deductible share. This skill states no accepted percentage.
If option 3, rent is already captured in expenses. No home office split needed.
If option 4, skip home office entirely.

- **Children and parts**: a couple filing jointly has 2 parts, plus half a part for each of the first two children and a whole part from the third; children in shared residence count for half of that (https://www.service-public.gouv.fr/particuliers/vosdroits/F2705).

Call the host’s available structured-question tool with:

~~~
Q: "Dependants for the quotient familial?"
   Options: [
     "No children or dependants",
     "1 child",
     "2 children",
     "3+ children (specify in follow-up)",
     "Children in résidence alternée (shared residence)"
   ]
~~~

Call the host’s available structured-question tool with:

~~~
Q: "Any of these apply?"
   Options: [
     "Donations to associations / organismes d'intérêt général",
     "Employing someone at home (salarié à domicile)",
     "Childcare outside the home for a young child",
     "Madelin contributions (prévoyance, retraite, mutuelle)",
     "None of these"
   ]
~~~

Flag every credit and reduction for reviewer confirmation.

**Flat deduction on salaries**

| What | Value | Note | Source |
| --- | --- | --- | --- |
| Salary deduction choice in the 2026 sheet for 2025 income; actual annual floor/cap and expense conditions required | 10% | "Déduction forfaitaire de 10 % pour frais professionnels" | https://bofip.impots.gouv.fr/bofip/10855-PGP.html/identifiant=BOI-BAREME-000035-20260217 (2026) |

## Section 7: The final handoff

Once gap-filling is done, produce a final handoff message and hand off to `fr-return-assembly`.

**Example handoff message (hypothetical):**

> Intake complete. Here's what's going to the return assembly:
>
> Micro-entrepreneur BNC, married with 1 child (2.5 parts subject to confirmation), claimed franchise en base TVA with actual eligibility/date held. Original 2025 receipts 58,000, reported contribution payments 12,819 and VFL payment 1,276 are preserved as cash inputs. The German service, national-turnover test, historical option and RFR year remain flagged; no confirmed VAT overrun or tax liability is handed off.
>
> I'm now going to run the full French return preparation. This covers:
> 1. TVA analysis and the registration obligation
> 2. The income tax return (2042 / 2042-C-PRO)
> 3. Social contributions reconciliation (URSSAF)
> 4. CFE check
> 5. The prélèvement à la source rate and instalments
>
> You'll get back:
> 1. A working paper with all forms and computations
> 2. A reviewer brief with positions, citations and flags for your expert-comptable
> 3. A filing calendar with the upcoming deadlines
>
> Starting now.

Then invoke `fr-return-assembly` with the structured intake package.

## Section 8: Structured intake package (internal format)

The downstream skill (`fr-return-assembly`) consumes a JSON structure. It is internal and not shown to the user unless they ask. The illustration retains the original 2025 case year. In an actual handoff, use confirmed Q0 and evidence; a missing number/eligibility fact is null or explicitly unconfirmed in open_flags, never silently zero/false. All zero/false entries below are schema placeholders, not findings. User confirmation validates recorded facts, not legal entitlement. Key fields:

~~~json
{
  "jurisdiction": "FR",
  "income_year": 2025,
  "return_type": "correction_of_filed_return | late_return | preparation_next_year",
  "taxpayer": {
    "name": "",
    "date_of_birth": "",
    "marital_status": "single | married_joint | married_separate | pacs_joint | pacs_separate | single_parent",
    "parts_fiscales": 0,
    "children": [],
    "residency": "full_year",
    "siret": "",
    "activity_code_ape": "",
    "activity_start_date": "",
    "business_type": "micro_entrepreneur | ei_reel | eurl_ir | profession_liberale",
    "regime_fiscal": "micro_bnc | micro_bic | declaration_controlee | reel_simplifie_bic | reel_normal_bic",
    "regime_tva": "franchise_en_base | reel_simplifie | reel_normal",
    "urssaf_status": "registered | recently_registered | cipav",
    "acre_eligible": false,
    "versement_liberatoire_ir": false,
    "regime_matrimonial": "communaute_acquets | communaute_universelle | separation_biens | na"
  },
  "income": {
    "chiffre_affaires_ht": 0,
    "chiffre_affaires_ttc": 0,
    "chiffre_affaires_n_minus_1": 0,
    "chiffre_affaires_n_minus_2": 0,
    "tva_collected": 0,
    "client_breakdown": [],
    "eu_services": 0,
    "non_eu_services": 0,
    "other_income": {
      "salaires": 0,
      "revenus_fonciers": 0,
      "revenus_capitaux_mobiliers": 0,
      "plus_values": 0
    },
    "spouse_income": {
      "salaires": 0,
      "other": 0
    }
  },
  "expenses": {
    "charges_courantes": [],
    "immobilisations": [],
    "charges_mixtes": [],
    "blocked": [],
    "cotisations_madelin": {
      "prevoyance": 0,
      "retraite": 0,
      "mutuelle": 0
    }
  },
  "tva": {
    "regime": "franchise | reel_simplifie | reel_normal",
    "returns_filed": [],
    "tva_collectee_total": 0,
    "tva_deductible_total": 0,
    "credit_tva_bf": 0,
    "franchise_threshold_exceeded": false,
    "franchise_threshold_basis": "previous_year | current_year"
  },
  "cotisations_sociales": {
    "regime": "micro_social | tns_reel",
    "declarations": [],
    "total_cotisations_paid": 0,
    "acre_applied": false,
    "cipav_affiliated": false,
    "versement_liberatoire_ir_paid": 0
  },
  "cfe": {
    "amount_paid": 0,
    "commune": "",
    "exemption_claimed": "none | year_of_creation | small_turnover"
  },
  "prior_year": {
    "rfr": 0,
    "rfr_n_minus_2": 0,
    "impot_net": 0,
    "parts_fiscales": 0,
    "pas_rate": 0,
    "deficits_reportables": 0,
    "bnc_bic_declared": 0
  },
  "home_office": {
    "qualifies": false,
    "percentage": 0,
    "method": "surface | forfait"
  },
  "credits_reductions": {
    "dons": 0,
    "emploi_domicile": 0,
    "garde_enfants": 0,
    "other": []
  },
  "open_flags": [],
  "refusals_triggered": [],
  "documents_received": []
}
~~~

## Section 9: Refusal handling

Refusals fire from either the refusal sweep (Section 2) or during inference (for example, a company structure found in the documents).

- **R-FR-1: SASU / SAS.** "A SASU or SAS is a company. I'm set up for self-employed individuals filing personal income tax. You need an expert-comptable who handles IS returns and payroll."
- **R-FR-2: EURL at IS.** "An EURL at IS files corporate returns. I handle personal income tax filings only."
- **R-FR-3: SCI.** "An SCI (société civile immobilière) has its own filing requirements. This is outside my scope."
- **R-FR-4: SAS/SARL with more than 10 employees.** "Companies with more than 10 employees have payroll, DSN and social obligations I don't cover. You need an expert-comptable with a payroll department."
- **R-FR-5: Agricultural activity.** "Agricultural activity is outside this intake route. Its actual BA filings and social coverage need an expert-comptable specialising in agriculture."
- **R-FR-6: Non-resident.** "This intake is for full-year France residents only. A specialist must identify the actual residence, competent office and return route."
- **R-FR-7: Association.** "Associations (loi 1901) have separate filing obligations. Not in scope."
- **R-FR-8: Return on 2025 income never filed.** "Your return for 2025 income was due in May or June 2026. A late return carries penalties and interest that I don't compute. You need an expert-comptable or your service des impôts des particuliers."

These are this router’s scope boundaries, not statutory denials of relief or assertions that every company is at IS. The more-than-10-employees flag is not a legal payroll exemption for a smaller company. Do not infer a corporate tax regime from the SASU label alone.

When a refusal fires:
1. Stop the workflow
2. State the specific reason in one sentence
3. Recommend the path forward (specific practitioner type)
4. Offer to continue with partial help ONLY if the out-of-scope item is cleanly separable (rare)

**Do not:**
- Apologise profusely
- Try to work around the refusal
- Suggest the user "might be able to" fit into scope if they answer differently
- Continue silently

## Section 10: Self-checks

**Check IN1: No one-question-at-a-time prose in the refusal sweep.** If the skill asked "Question 1 of 10" or walked through questions as separate messages, the check fails.

**Check IN2: Refusal sweep used structured questions.** Use an available host tool within its limits, or the same concise numbered choices if no such tool exists; do not fail solely because an obsolete tool name is unavailable.

**Check IN3: Upload-first flow honoured.** After the refusal sweep, the skill asked for a document dump before asking any content questions.

**Check IN4: Documents were parsed and inferred before asking questions.** The inference summary (Section 5) was shown before the gap-filling questions (Section 6).

**Check IN5: Gap-filling only asked about things NOT visible in documents.** If the skill asked "did you pay URSSAF" after the bank statement showed URSSAF debits, the check fails.

**Check IN6: Open flags captured.** Anything ambiguous, risky or attention-worthy found during inference is in the `open_flags` list in the handoff package.

**Check IN7: Handoff to `fr-return-assembly` is explicit.** The user was told "I'm now going to run the return preparation," and the downstream orchestrator was invoked with the intake package.

**Check IN8: Reviewer step was stated upfront and repeated before handoff.** The opening message mentioned expert-comptable sign-off.

**Check IN9: Refusals were clean.** No hedging. Stop means stop.

**Check IN10: No meta-commentary about workflow phases.** The skill did not say "Phase 1," "Phase 2," and so on.

**Check IN11: Total user-facing turn count is low.** Target: 8 turns or fewer from start to handoff for a prepared user (1 refusal batch, 1 upload, 1 confirmation, 1 to 3 gap fills, 1 handoff). More than 12 turns for a normal intake is a check failure.

- **Check IN12: Income year and TVA regime established.** The income year (Q0) and the TVA regime (franchise en base, réel simplifié or réel normal) were confirmed before inference, as they change which limits apply and how every transaction is classified.
- **Check IN13: Franchise en base limits tested both ways.** Turnover of the previous year was tested against the basic limit and turnover of the current year against the higher limit, in the franchise table above. If either is exceeded, the franchise ends from the date the page gives, and TVA registration must be flagged.
- **Check IN14: The right year's micro limits.** The micro limits shown to the client and tested were those for the income year at Q0, and the regime was treated as lost only after two consecutive years over the limit.

## Section 11: Performance targets

For a prepared user (documents in a folder, ready to upload):
- **Refusal sweep**: 60 seconds (1 to 2 interactive turns)
- **Document upload**: 2 minutes (1 upload turn)
- **Inference and confirmation display**: 1 minute of processing and 1 turn for user confirmation
- **Gap filling**: 2 minutes (2 to 3 interactive turns)
- **Handoff**: immediate
- **Total**: about 7 minutes

For an unprepared user (has to go and fetch documents):
- Refusal sweep: same
- Document discovery: 10 to 20 minutes offline
- Rest: same
- **Total**: 15 to 25 minutes

## Section 12: Cross-skill references

**Inputs:** user-provided documents and answers.

**Outputs:** structured intake package consumed by `fr-return-assembly`.

**Skills the package feeds (through `fr-return-assembly`):**
- `france-vat-return`: the TVA return (CA3/CA12). For covered supplies, the franchise dispenses output VAT; it does not waive returns/payment for buyer-paid foreign operations. The separate liability and franchise tests are in this skill.
- `fr-income-tax`: the income tax return (2042 / 2042-C-PRO / 2035 / 2031), the prélèvement à la source and its instalments, and the versement libératoire.
- `fr-social-contributions`: social contributions (URSSAF micro-social or the self-employed réel scales).
- `fr-cfe`: the cotisation foncière des entreprises.
- `fr-personal-income-tax`: the household computation, credits and reductions.
- `fr-capital-gains` and `fr-rental-income`: investment and rental income found at Q6.

## Reference tables used by the inference pass

The rate examples do not classify an actual supply, expense or investment. Use the actual activity, year, place, customer and documentary conditions in the relevant content workflow; special eligibility is not inferred from a printed percentage.

**VAT rates in mainland France**

| What | Value | Note | Source |
| --- | --- | --- | --- |
| Standard rate | 20% | CGI article 278 ordinary mainland rate; actual taxable supply required | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000026950057/2021-05-01 |
| Intermediate-rate family | 10% | CGI article 279: only qualifying supplies, not every service | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053562872 |
| Reduced-rate family | 5.5% | CGI article 278-0 bis: actual product and statutory conditions required | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053562844/2026-07-12 |

**VAT filing and instalments (réel simplifié and réel normal)**

The retained source read used the page labelled "Vérifié le 21 février 2026".

| What | Value | Note | Source |
| --- | --- | --- | --- |
| 2026 RSI, closing 31 December: July instalment, share of previous-year VAT before fixed-asset VAT deduction | 55% | "l'entreprise doit verser 55 % de la taxe due l'année précédente" | https://entreprendre.service-public.gouv.fr/vosdroits/F23566 (2026) |
| 2026 RSI: December instalment, same statutory prior-year base | 40% | "l'entreprise doit verser 40 % de la taxe due l'année précédente" | https://entreprendre.service-public.gouv.fr/vosdroits/F23566 |
| Réel simplifié: no instalments the following year where the VAT paid the previous year was below | EUR 1,000 | "un montant de TVA inférieur à 1 000 € l'année précédente est dispensée" | https://entreprendre.service-public.gouv.fr/vosdroits/F23566 |
| Réel normal: the return is quarterly instead of monthly where the VAT due each year is below | EUR 4,000 | "le montant de la TVA exigible chaque année est inférieur à 4 000 €" | https://entreprendre.service-public.gouv.fr/vosdroits/F23566 |

For the applicable 2026 RSI period, the ordinary CA12 is filed by the second working day after 1 May for a 31 December closing; a non-calendar closing follows its own three-month rule. The 55%/40% base is prior-year VAT BEFORE fixed-asset VAT deduction, not simply the prior balance paid. The strict below-EUR-1,000 rule dispenses instalments, not the annual liability. A new liable business’s first-year instalment rule permits self-determined half-year payments of at least 80% of actual VAT for the corresponding half-year; do not infer zero from a missing prior-year return. Prior-year VAT above EUR 15,000 and specified foreign acquisition/import/suspensive operations can require CA3 instead; do not infer legal regime from invoice wording alone. [CGI article 287](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006191928/2026-10-29).

For an exercise closing on 31 December 2026, the last CA12 is due 4 May 2027. The enacted abolition of RSI applies from 1 January 2027, with the stated non-calendar transition: do not project the 2026 schedule. DGFiP says no July 2027 instalment for calendar exercises or exercises closing January–June 2027, and no December 2027 instalment whatever the exercise. Other non-calendar July cases need their own transition test. Obtain the actual successor filing frequency from the VAT workflow. [DGFiP transition](https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027).

**CFE**

The retained source read used the page labelled "Vérifié le 02 avril 2026".

| What | Value | Note | Source |
| --- | --- | --- | --- |
| Minimum-CFE exemption for businesses subject to the minimum base: turnover excluding VAT of N-2, or the first year for creation in N-1, did not exceed | EUR 5,000 | "n'a pas dépassé 5 000 €" | https://entreprendre.service-public.gouv.fr/vosdroits/F23547 (2026) |

The EUR 5,000 rule concerns minimum-base CFE; it is not a universal exemption from CFE assessed on actual premises. Annualise a short reference year where required. [DGFiP scope](https://www.impots.gouv.fr/sites/default/files/media/3_Documentation/depliants/pro_fiche_cet-ifer_2026.pdf). A business is exempt from CFE in the year it is created, "Ensuite, sa base d'imposition est réduite de moitié l'année suivante"; the CFE is in general payable "au plus tard le 15 décembre (inclus)" (https://entreprendre.service-public.gouv.fr/vosdroits/F23547). The amount itself is set by the commune: see `fr-cfe`.

**Small equipment taken to expense**

| What | Value | Note | Source |
| --- | --- | --- | --- |
| Historical low-value equipment screen, not permission to deduct an actual asset | EUR 500 HT | Actual applicability/deduction is NON-USABLE here; collect the asset facts and applicable BIC/BNC rule. Check this point with one of our partner accountants. | https://bofip.impots.gouv.fr/bofip/2109-PGP.html |

**Investment income: separate IR, social levy, collection route and year**

| Component and operative scope | Figure | Official source |
|---|---|---|
| Default IR portion for qualifying CGI article 200 A income, subject to actual product/exemptions and any valid global scale option | 12.8% | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053546896 |
| General L136-7 investment payments from 1 January 2026 | 18.6% total: 10.6% CSG + 0.5% CRDS + 7.5% solidarity | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054336623/2026-10-29 |
| General L136-6 patrimony income assessed with IR from income year 2025 | 18.6% under the separate commencement rule; not a blanket 17.2% for all 2025 income | https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000053265270/2026-10-29 |
| Ordinary source-collected L136-7 investment payments in 2025, before the new commencement | 17.2% general total, subject to actual product/collection and exceptions | https://www.service-public.gouv.fr/particuliers/vosdroits/F2329 |

CSS article L136-8 IV retains a 9.2% CSG rate for specified property, insurance and savings branches; grandfathered products also need their own date tests. Do not apply general 18.6% to every receipt or treat every 2025 item as 17.2%. Establish the product, collection route, income/payment/acquisition dates and relevant residence/social-affiliation facts; route the actual result through fr-capital-gains and fr-rental-income. This intake does not determine a special product’s final levy or a combined flat-tax amount.

## The method, step by step

1. **Fix the income year and the return type** (Q0). The filing dates for 2025 income and the online correction window are on https://www.impots.gouv.fr/les-modalites-de-la-declaration-de-revenus-en-2026 . A return on 2025 income that was never filed is referred (R-FR-8).
2. **Fix the legal form and the tax regime** (Q1, Q2). Test turnover of N-1 and N-2 against the micro limits for that income year on https://entreprendre.service-public.gouv.fr/vosdroits/F23267 ; the micro regime is lost only after two consecutive years over the limit. Note the boxes of the 2042-C-PRO or the professional return (2031-SD, 2035-SD) from https://www.impots.gouv.fr/professionnel/resultat-imposable-limpot-sur-le-revenu-ir-ou-limpot-sur-les-societes .
3. **Fix the TVA regime** (Q3). Test the franchise en base on both limits of https://entreprendre.service-public.gouv.fr/vosdroits/F21746 ; for a réel regime, note the frequency and the instalments from https://entreprendre.service-public.gouv.fr/vosdroits/F23566 .
4. **Fix the social status** (Q4). Read the micro-social rate and, for a new business, the Acre rate by start date from https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html .
5. **Fix the household** (Q5 to Q8). Parts from https://www.service-public.gouv.fr/particuliers/vosdroits/F2705 ; other income routed to its skill.
6. **Collect and parse the documents** (Sections 3 and 4). Check the versement libératoire ceiling for the actual option/N-2 year (https://entreprendre.service-public.gouv.fr/vosdroits/F23267 and https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-revenus-provenant-de-mon-activite-dauto-entrepreneur), the CFE exemptions on https://entreprendre.service-public.gouv.fr/vosdroits/F23547 and the small-equipment limit on https://bofip.impots.gouv.fr/bofip/2109-PGP.html .
7. **Confirm, fill the gaps, hand off** (Sections 5 to 7), with every flag in `open_flags`.

## Ask the client first

- Which income year is this, and has a return for it already been filed? It decides the limits, the forms and whether this is a correction, a late return or a preparation.
- What was your turnover excluding VAT in each of the two previous years, and in the current year so far? Two consecutive years over the micro limit end the micro regime, and the current-year turnover alone can end the VAT franchise from the first day of the overrun.
- When did the activity start, and did you apply for Acre? The Acre rate depends on a start date up to 30 June 2026 or from 1 July 2026, and it runs only to the end of the third calendar quarter following the quarter in which the activity started.
- Did you opt for the versement libératoire, and what was your household's reference income two years earlier? The 2026 and 2027 ceilings are different cohorts; identify the option year and underlying N-2 income year.
- Are any of your clients outside France, and are they businesses or consumers? A service to an EU business can shift the VAT to the customer and bring a DES.
- Are you married or PACSé, do you file jointly, and how many children live with you full time or in shared residence? It decides the parts and whose income goes on the return.

## When to refuse or refer

- Refuse when any of R-FR-1 to R-FR-8 fires.
- Refer when the turnover of the current year has crossed a franchise limit during the year: invoices already issued without VAT may need correcting, and the start date of VAT has to be fixed by the reviewer.
- Refer when the client was over the micro limit in both of the two previous years but kept filing as a micro-entrepreneur.
- Refer if the actual option year, N-2 notice/income year, household shares or exercise/withdrawal evidence is missing. Do not refer merely because an RFR lies between different years’ ceilings. The historical 2025-case option remains held until its own evidence is established.
- Refer when the client is in an overseas département, lets furnished tourist accommodation alongside another activity, or has a mixed activity (sales and services): each has its own limits that this skill does not test.
- Do not compute tax, contributions, penalties or interest from this skill. It hands off to `fr-return-assembly`.

### Change log

- **v1.0 (May 2026):** Initial draft. Upload-first, inference-then-confirm pattern.
- **v2.1 (30 November 2026):** Corrected operative year/territory, Acre/CFE/levy conditions, restored original case cash inputs and made unresolved actual outcomes explicit.
- **October 2026:** Refreshed against official pages: income year question added; micro limits for both income years; VAT franchise limits for 2026; micro-social and Acre rates for 2026; downstream skill names corrected.

## Sources

Dates are actual completed source reads, including applicable prior reads reused once. They do not mean every page was freshly re-read on last_updated. The original September/October/14November annotations remain historical provenance; year-specific form fields and source qualifications above control.

| Source and scope actually read | Official URL | Read on |
|---|---|---|
| CGI50-0: operative2026 micro categories, short-year adjustment, allowances/minimum and no separate actual-cost deduction | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048844097 | 2026-10-31 |
| ServicePublic: separate2025/2026 income cohorts and ordinary category allowances | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 | 2026-10-29 |
| Current CGI151-0: VFL conditions/rates, N-2 shares, option deadlines and annual report | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051765182/ | 2026-11-30 |
| DGFiP: explicit2026/RFR2024 and2027/RFR2025 option cohorts | https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l | 2026-10-29 |
| DGFiP: VFL option/reporting procedure; dated examples not transferred as new-year amounts | https://www.impots.gouv.fr/professionnel/le-versement-liberatoire | 2026-10-29 |
| DGFiP: selected historical2025-income/2026-filing micro boxes and real-regime form families | https://www.impots.gouv.fr/professionnel/resultat-imposable-limpot-sur-le-revenu-ir-ou-limpot-sur-les-societes | 2026-11-30 |
| DGFiP: selected VFL5TA/5TB/5TE filing boxes, not its stale2023social table | https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-revenus-provenant-de-mon-activite-dauto-entrepreneur | 2026-11-30 |
| DGFiP2026 calendar: income2025, ordinary dates and assessed online correction route | https://www.impots.gouv.fr/les-modalites-de-la-declaration-de-revenus-en-2026 | 2026-11-30 |
| CGI293B/D: national franchise limits, special operations, turnover definition and proration | https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006162567/2026-10-29<br>https://entreprendre.service-public.gouv.fr/vosdroits/F21746<br>https://www.impots.gouv.fr/professionnel/les-regimes-dimposition-la-tva | 2026-10-29 |
| CGI287: actual2026 filing, foreign-operation exceptions and instalment base | https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006191928/2026-10-29<br>https://entreprendre.service-public.gouv.fr/vosdroits/F23566<br>https://bofip.impots.gouv.fr/bofip/9368-PGP.html/identifiant=BOI-BAREME-000036-20260701<br>https://bofip.impots.gouv.fr/bofip/15140-PGP.html<br>https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051216656/2026-04-29 | 2026-10-29 |
| 2026CA3 notice: actual generalB2B/DES conditions and quarterly filing | https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5377.pdf<br>https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5426.pdf<br>https://bofip.impots.gouv.fr/bofip/11964-PGP.html/identifiant=BOI-TVA-CHAMP-20-50-40-20-20211222 | 2026-10-29 |
| CGI278: standing ordinary mainland20% rate | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000026950057/2021-05-01 | 2026-10-29 |
| CGI279:10% family only for qualifying supplies | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053562872<br>https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006191654/?anchor=LEGIARTI000053545600 | 2026-10-29 |
| CGI278-0bis:5.5% family with product/operation conditions | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053562844/2026-07-12<br>https://bofip.impots.gouv.fr/bofip/2033-PGP.html/identifiant=BOI-TVA-LIQ-30-10-10-20251119<br>https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006191654/?anchor=LEGIARTI000053545600 | 2026-10-29 |
| Enacted2027 transition and DGFiP final2026CA12/instalment instructions | https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000051168586<br>https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027 | 2026-11-27 |
| URSSAF: actual2026 sector rates, collected turnover and separateCFP | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html | 2026-10-29 |
| URSSAF: Acre start-date columns, third-calendar-quarter end and Cipav floor | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html | 2026-10-29 |
| CSSD131-6-3:75%/round-up and retained non-exempt components | https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006073189/LEGISCTA000036466438/?anchor=LEGIARTI000053451315 | 2026-10-29 |
| Decree2026-69arts1–3: micro1July creation gate including imported60-day rule | https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053449085 | 2026-11-30 |
| CSSL131-6-4: qualification/exclusions and three years since prior relief ended | https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006073189/LEGISCTA000006156009/2026-02-13/ | 2026-10-31 |
| URSSAF: actual required monthly/quarterly nil declaration | https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html | 2026-10-31 |
| ServicePublic/DGFiP CFE: creation, next-year half-base, reference-year minimum-base5000 exemption and payment | https://www.impots.gouv.fr/sites/default/files/media/3_Documentation/depliants/pro_fiche_cet-ifer_2026.pdf | 2026-10-29 |
| Household ordinary/shared-child shares; benefit caps not computed here | https://www.service-public.gouv.fr/particuliers/vosdroits/F2705 | 2026-10-29 |
| DGFiP2026 sheet: salary10% versus fraisréels for2025 income; no2026 annual cap inferred | https://www.impots.gouv.fr/www2/fichiers/documentation/brochure/ir_2026/pdf_som/21-calcul_impot_369a382.pdf | 2026-10-29 |
| BOFiP: professional premises and actual mixed/private rent facts, not an automatic area deduction | https://bofip.impots.gouv.fr/bofip/4659-PGP.html | 2026-10-29 |
| CGI200A: qualifying12.8% default IR component; actual global option separately required | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053546896 | 2026-10-29 |
| CSSL136-8:10.6% general CSG and retained9.2% branches | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054336623/2026-10-29 | 2026-10-29 |
| LFSS2026art12II: separate2025patrimony/2026investment commencement | https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000053265270/2026-10-29 | 2026-10-29 |
| ServicePublic F2329: source-collected placements2025 branch17.2%, not all2025income | https://www.service-public.gouv.fr/particuliers/vosdroits/F2329 | 2026-10-29 |

Not yet confirmed / NON-USABLE: actual2025-case VAT eligibility/overrun/date and VFL/N-2 evidence; actual contribution liabilities behind the historical22.1% caption and payments; pre-1July2026 micro-Acre application window for an actual early-start case; immediate equipment deduction from the historical EUR500 screen; actual restricted/home/property/Madelin/credit deductions; special investment-product outcomes; final2027 IR filing dates/boxes and successor VAT frequency for a specific client. Do not turn unknown schema values into zero/false or invent a source-based outcome. Check this point with one of our partner accountants.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional, such as an expert-comptable or an equivalent licensed practitioner in your jurisdiction, before filing or acting upon.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `fr-freelance-intake` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/fr-freelance-intake. If neither is available, confirm every figure against the official source pages cited above before relying on it.
