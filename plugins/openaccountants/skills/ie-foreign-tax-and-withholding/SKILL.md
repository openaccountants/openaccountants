---
name: ie-foreign-tax-and-withholding
description: "Use this skill for Irish double tax relief and withholding on cross-border payments in tax year 2026. It covers the foreign tax credit under Schedule 24 TCA 1997 (credit limited to the Irish tax on the same income, the effective-rate cap and regrossing for individuals, the corporation tax cap for companies, unilateral relief for companies, and pooling of surplus credit on dividends, branch profits, interest and royalties), how treaties take effect (section 826), how a non-resident company is taxed on Irish income (section 25 and section 1034), Irish withholding on dividends (25%), interest and patent royalties (20%) and the domestic exemptions, and a treaty rate table for 12 partners. Trigger on: foreign tax credit Ireland, Schedule 24, double taxation relief, treaty rate, DWT exemption, interest withholding, non-resident company Ireland. Out of scope: ie-cross-border (residence, SARP, exit tax), ie-non-dom, ie-corporation-tax, ie-income-tax-form11, ie-transfer-pricing."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ie-foreign-tax-and-withholding"
  jurisdiction: "IE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# Ireland: foreign tax credit, treaty withholding rates and non-resident companies (2026)

This skill answers three questions. How much credit does an Irish resident get for foreign tax? What does Ireland withhold when it pays dividends, interest or royalties abroad, and what does a treaty reduce that to? How is a company that is not resident in Ireland taxed on Irish income?

Residence, SARP, split-year treatment and the company exit tax are in [ie-cross-border](ie-cross-border.md). The remittance basis is in [ie-non-dom](ie-non-dom.md). Corporation tax rates and the participation exemption are in [ie-corporation-tax](ie-corporation-tax.md). Branch profit attribution between related parties is in [ie-transfer-pricing](ie-transfer-pricing.md).

The source clauses below were checked on 1 December 2026 against Revenue's Finance Act 2025 Notes for Guidance, current Revenue rules and manuals, and the published treaty texts and protocols. They support the stated 2026 computations subject to the conditions below. This is not a statement that every later Finance Bill is unchanged or enacted. The China MLI holding, anti-abuse, dual-residence and withholding effective-date conditions below were separately checked on 2 December 2026 against the Convention and the final deposit notifications.

## Who this applies to

- **An Irish resident individual or company with foreign income** that was taxed abroad. Credit relief under Schedule 24 is given only to a person resident in Ireland (Schedule 24, paragraph 3), with limited exceptions for EU and EEA companies trading here through a branch (paragraphs 9A, 9B, 9C).
- **An Irish company or individual paying dividends, interest or royalties to a non-resident.** The payer withholds and pays the tax over, unless a domestic exemption or a treaty applies.
- **A company that is not resident in Ireland** with Irish income: a branch or agency here, Irish rental property, or Irish interest, royalties or dividends.

Company residence is decided under section 23A (see [ie-cross-border](ie-cross-border.md)). Establish residence under the relevant treaty. For passive-income relief, also establish beneficial ownership where the applicable article requires it, the absence of an excluding permanent-establishment or fixed-base connection, and entitlement under the treaty’s anti-abuse rules. Residence alone does not establish a withholding exemption.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Dividend withholding tax (DWT) on distributions by Irish resident companies (section 172A, 172B) | 25% | 2026 | [Revenue: DWT](https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/index.aspx) |
| Withholding on yearly interest paid by a company, or paid to a person whose usual place of abode is abroad (section 246(2)) | Standard rate of income tax, 20% | 2026 | [Notes for Guidance, Part 8](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part08.pdf); [Notes for Guidance, Part 2, section 15](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part02.pdf) |
| Withholding on patent royalties and annual payments (sections 237, 238) | Standard rate of income tax, 20% | 2026 | [Notes for Guidance, Part 8](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part08.pdf) |
| Income tax on a non-resident company's Irish income that is outside corporation tax (section 15(1)) | Standard rate, 20% | 2026 | [Notes for Guidance, Part 2](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part02.pdf) |
| Income tax bands, single person | 20% on the first EUR 44,000, 40% on the balance | 2026 | [Revenue: tax rates, bands and reliefs](https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx) |
| Single person tax credit; employee (PAYE) tax credit | EUR 2,000 each | 2026 | [Revenue: tax rates, bands and reliefs](https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx) |
| Foreign tax credit cap, individual (Schedule 24, paragraph 5) | Foreign income times the Irish effective rate on total income | 2026 | [Notes for Guidance, Schedules](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/schedules.pdf) |
| Foreign tax credit cap, company (Schedule 24, paragraph 4) | Irish corporation tax attributable to that income; 25% of the income where it is taxed at 25% | 2026 | [Notes for Guidance, Schedules](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/schedules.pdf) |
| Surplus foreign tax on a 5% or more foreign dividend, usable against other foreign dividends (Schedule 24, paragraph 9E) | 75% of the surplus on a dividend taxed at 25%; 87.5% of the surplus on a dividend taxed at 12.5% (the rest is relieved by reducing the income) | 2026 | [Notes for Guidance, Schedules](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/schedules.pdf) |
| Unilateral relief on non-treaty trading interest, royalties or leasing income (paragraphs 9D, 9DB, 9DC) | 87.5% of the foreign tax, capped at the Irish corporation tax on that income (12.5% is already relieved as a deduction) | 2026 | [Notes for Guidance, Schedules](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/schedules.pdf) |
| Time limit to claim a foreign tax credit (Schedule 24, paragraph 12(2)) | 6 years after the end of the year of assessment or accounting period | 2026 | [Notes for Guidance, Schedules](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/schedules.pdf) |
| Minimum holding for unilateral credit and pooling on foreign dividends (paragraphs 9B, 9E) | 5% | 2026 | [Notes for Guidance, Schedules](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/schedules.pdf) |

The treaty rate table is under Cross-border points.

## The taxable base

### Schedule 24: the credit for foreign tax

**General rule.** Where a treaty allows it, foreign tax on foreign income is credited against the Irish tax on the same income (paragraph 2(1) and (2)). Without a treaty there is no credit under paragraph 2 (paragraph 2(3)); companies have the unilateral reliefs below. No credit is given for a qualified IIR or UTPR (Pillar Two top-up) under paragraph 2(4).

**Individuals.** The credit goes first against income tax, then any balance against USC (paragraph 2(2A), 5A).

1. Work out the Irish effective rate: total income tax payable divided by total income (paragraph 5(1)). Foreign income goes in gross, with no deduction for foreign tax (paragraph 7(4)). For a person caught by the high earners restriction, use adjusted income and the tax under section 485E.
2. The credit cannot exceed the foreign income times that effective rate.
3. If the foreign rate is higher than the Irish effective rate, the foreign income is regrossed. Net foreign income is grossed up at the Irish effective rate; the credit is the regrossed income times the effective rate; the foreign tax not credited is deducted from the income (paragraph 7(3)(c)). Revenue's worked case: EUR 1,000 gross, EUR 150 foreign tax (15%), Irish effective rate 12%. Regrossed income EUR 966; credit EUR 116; EUR 34 is deducted, using Revenue’s illustrative whole-euro rounding (the unrounded regrossing is 850 / 0.88 = 965.909090…). Do not treat these rounded figures as an exact cents computation.
4. For USC, first subtract from foreign tax both the income-tax credit and the tax value of any reduction of income in the income-tax computation. Only the resulting unrelieved balance can be considered for USC credit, capped at the foreign income times the person's effective USC rate (paragraph 5A). Apply the paragraph 5A/7A income base and per-source allocation; do not carry the income-tax regrossing reduction into the USC base or transfer one spouse’s credit to the other.
5. The income-tax credit cannot exceed the income tax payable for the year (paragraph 6). USC credit is a separate computation; it is not included in that income-tax-only ceiling.

A person may elect not to take the credit and deduct the foreign tax instead (paragraph 10). Compare the permitted alternatives using the actual income and foreign tax; do not assume one always gives greater relief.

**Companies.** The credit cannot exceed the corporation tax attributable to the doubly taxed income, measured under Irish rules (paragraph 4(1), (2)). Revenue's example: German tax EUR 1,000, Irish corporation tax on the same income EUR 800, credit EUR 800. Where the income is taxed at 25%, the cap is 25% of the income (paragraph 4(4)). The company may allocate its deductions across its income and gains to its best advantage, but must allocate all of them, subject to the separate treatment of relevant trading charges in paragraph 4(6). For doubly taxed trading receipts such as interest received by a financial trader, the income is a share of net trading income by gross receipts (paragraph 4(2A)). Foreign tax that cannot be credited can reduce the income charged under paragraph 7(3)(c), subject to that paragraph’s Irish-measure limit; do not deduct foreign tax without that restriction. The financial-trade receipts formula does not replace the actual-profit treatment for a foreign branch.

**Dividends from foreign companies.** Credit also covers underlying tax on the profits out of which the dividend is paid, through any number of tiers, where the foreign dividend-paying company is a 5% subsidiary of the recipient and of the ultimate Irish parent, and each lower company in the chain is a 5% subsidiary of the one above (paragraph 9B). The underlying-tax and relevant-company conditions must also be met. The relevant company must be resident in Ireland or in an EU or treaty EEA state with an Irish branch. Paragraph 9 treats a fixed-rate dividend as ordinary where the Irish company controls at least half the votes.

**Unilateral relief (companies only).** For the qualifying company income below, Schedule 24 gives relief subject to each paragraph’s conditions. It is not a second credit for tax already relieved under a treaty, refunded or otherwise recovered:

- qualifying dividends from a foreign subsidiary, including attributable underlying tax and a foreign QDTT (paragraph 9A). First check whether the dividend is exempt under the participation-exemption rules in [ie-corporation-tax](ie-corporation-tax.md); do not compute a credit against tax that is not charged;
- profits of a foreign branch, including a foreign QDTT (paragraph 9DA);
- trading interest, royalties and leasing income with foreign withholding tax (paragraphs 9D, 9DB, 9DC).

Revenue lists these as the unilateral reliefs and names no general unilateral credit for an individual ([Revenue: relief](https://www.revenue.ie/en/tax-professionals/tax-agreements/double-taxation-treaties/relief.aspx)).

**Pooling of surplus credit (companies).** Where foreign tax exceeds the Irish tax on one item, the surplus can go against Irish tax on similar items in the same accounting period:

- foreign dividends from 5% holdings: surplus on a dividend taxed at 25% goes against corporation tax on other foreign dividends of the period, and surplus on a dividend taxed at 12.5% goes only against tax on other 12.5% dividends, with any balance carried forward (paragraph 9E(2) and (3));
- foreign branch income: only the permitted credit portion of unrelieved foreign tax is pooled (87.5% where the applicable Irish rate is 12.5%), not the entire foreign-tax surplus (paragraph 9FA);
- interest from associated companies in treaty countries received in a financial trade: the paragraph 9F association test concerns at least 25% of profits/assets on a winding-up and excludes artificial arrangements. Apply its rate-adjusted surplus-credit rules rather than pooling the entire foreign-tax surplus;
- foreign trading royalties: here the unrelieved foreign tax reduces other foreign royalty income of the period, allocated as the company chooses, rather than being credited (paragraph 9DB(4) to (6));
- leasing income, carried forward against the same stream (paragraph 9DC).

Revenue also allows a carry-back of branch foreign tax that arises solely from timing differences, at 87.5% of the stranded tax. This is not relief for differences in tax rates, permanent expenses or exemptions. The repayment claim must be made within four years after the earlier accounting period ends, specifying the amount, relevant profits and timing difference; later foreign payment does not remove that claim deadline. Foreign tax must actually be paid and not repaid, offset or relieved twice ([TDM Part 35-02-06](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35/35-02-06.pdf)).

**Capital gains.** Schedule 24 applies to CGT through section 828. Foreign tax on a gain is credited only against Irish CGT. Foreign tax that cannot be credited under a treaty is deductible in computing the gain (section 828(4)). Where an older treaty does not cover capital gains, paragraph 9FB gives unilateral credit for foreign tax on the gain; it names Belgium, Cyprus, France, Italy, Japan, Luxembourg, the Netherlands, Pakistan and Zambia.

**Tax sparing.** Foreign tax given up under a foreign incentive counts as paid only where the treaty says so (section 829).

### Section 826: how treaties take effect

A treaty has force of law once the Government makes an order approved by Dáil Éireann and the order is listed in Part 1 of Schedule 24A. The Multilateral Instrument (MLI) has force of law the same way, through an order listed in Part 5 of Schedule 24A (section 826(1E)). Schedule 24 gives the credit mechanics. ([Notes for Guidance, Part 35](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part35.pdf))

### Non-resident companies (section 25, section 1034)

- **Trading here through a branch or agency:** corporation tax on trading income arising directly or indirectly through the branch, income from property or rights used or held by the branch, and chargeable gains on assets used for the branch (section 25(2)). Profits are attributed to the branch under the Authorised OECD Approach for periods from 1 January 2022 (section 25A).
- **Irish rental income (Case V):** corporation tax from 1 January 2022, with gains on those properties also in corporation tax; development land gains stay in CGT (section 25(2A)).
- **Other Irish-source income with no branch** (for example interest or royalties): income tax at the standard rate of 20% (section 15(1)), usually collected by withholding at source. Gains on Irish specified assets are charged to CGT (section 29).
- **Tax deducted at source** from income that falls into the company's corporation tax is set against that corporation tax. It is not repaid until the corporation tax liability for the period has been determined, subject to the statutory exceptions; this is not an additional requirement that the CT has first been paid (section 25(3)).
- **Assessment through a representative.** A non-resident can be assessed in the name of any agent, branch or representative in Ireland, with the same liability as if it were resident (sections 1034, 1035, applied to corporation tax by section 1040). The section 1035A financial-trade exclusion requires an authorised agent acting independently in the ordinary course at arm’s length, limited economic involvement (normally the agent and connected residents’ aggregate entitlement is no more than 20%, excluding service fees), no other agency for that person, and the non-resident trading solely through that agent. It is not an exclusion for every investment manager.
- Dividends from Irish companies to the branch are not taxed again as distributions (section 129), with limited exceptions.

([Notes for Guidance, Part 2](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part02.pdf); [Notes for Guidance, Part 45](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part45.pdf))

### Domestic exemptions from Irish withholding

**Dividends (section 172D).** No DWT on a distribution to a non-resident beneficial owner who has a current declaration with the payer:

- an individual neither resident nor ordinarily resident in Ireland who is resident in a "relevant territory" (an EU state or a treaty country, including one whose treaty is signed but not yet in force), with a certificate from that country's tax authority;
- a company resident in a relevant territory and not controlled by Irish residents;
- a company controlled by residents of relevant territories who are not themselves controlled from outside those territories;
- a company whose principal class of shares (or its 75% parent’s) is substantially and regularly traded on an Irish stock exchange, a recognised exchange in a relevant territory, or an exchange approved by the Minister; the separate class wholly owned by two or more qualifying listed companies can also apply.

These are qualifying routes, not an exhaustive substitute for section 172D. Companies use Form V2B; individuals use V2A and other bodies V2C. V2A/V2C require certification by the residence-country tax authority. Provide the required declaration to the company, AWA or QI before relying on relief, and renew the exemption by 31 December of the fifth year following the issue year, as Revenue’s current [non-resident DWT instructions](https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/exemptions-for-non-residents.aspx) specify. A change that defeats eligibility cannot be ignored until renewal.

**Interest (section 246(3)).** The main exemption for groups is paragraph (h): interest paid in the course of a trade or business by a company to a company resident in a relevant territory that taxes foreign interest generally, or where the treaty exempts the interest. It does not apply if the interest goes to an Irish branch of the recipient. Other paragraphs cover specified bank, section 110, investment-undertaking and State-body payments; identify the particular paragraph and satisfy its conditions before using it.

**Royalties (section 242A).** No withholding on royalties paid by a company in the course of its trade or business to a company resident in an EU state or treaty country that taxes foreign royalties generally, paid for bona fide commercial reasons and not as part of a tax-avoidance arrangement. It does not cover royalties connected with the recipient’s Irish branch or agency. The qualifying recipient is also taken out of the Irish charge. The Interest and Royalties Directive route (sections 267G to 267K) requires qualifying Member State companies/establishments, the beneficial-owner and tax conditions, and uninterrupted two-year association through at least 25% voting control (including qualifying common control). Irish or non-EU recipient establishments, excluded long-dated/perpetual debt and non-arm’s-length royalty amounts do not qualify; bona fide commercial/non-avoidance conditions remain. Section 267L is the separate, conditional Swiss extension, not a general EU-company exemption.

**Outbound payments defensive measures (Part 33, Chapter 5; section 817V for interest, section 817W for royalties).** Finance (No. 2) Act 2023 introduced measures for payments by Irish resident companies or Irish branches to associated entities resident or situated in a "specified territory": a country on Annex I of the EU list of non-cooperative jurisdictions, or a no-tax or zero-tax territory. Only to the extent that the applicable defensive provision applies are the relevant exclusions/exemptions disapplied. Interest can include non-yearly interest. Do not conclude that every payment to every zero-tax recipient automatically suffers 20%; determine the association, territory and payment conditions and applicable exclusions first. A treaty rate may remain available where its conditions and Revenue’s at-source procedure are satisfied. ([TDM Part 08-03-06](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-08/08-03-06.pdf), paragraph 1.3)

## Deadlines and filing

- **Foreign tax credit:** claimed in the income tax return (Form 11) or the corporation tax return (CT1), within 6 years after the end of the year or accounting period (Schedule 24, paragraph 12(2)). Paragraph 13 provides an extended window where the relevant material assessments/adjustments are delayed; identify the actual triggering determination rather than assuming any late payment restarts six years. The separate branch carry-back repayment above has a four-year claim deadline.
- **Interest and patent royalty withholding by an Irish company (section 239):** returned for each accounting period within 9 months of its end, by day 23 of that month when filed on ROS. The tax is due with the corporation tax for the period and is treated as corporation tax. Income tax suffered on payments received can be set off.
- **Treaty rate at source on interest and patent royalties:** where no domestic exemption applies, the payer may withhold at the treaty rate instead of 20% on receipt of a self-certification from the payee: Form 8-3-6 Interest (section 9.1) or Form 8-3-6 Patent Royalties for an individual payee (section 9.2), certified by the payee's tax authority, or uncertified with a residence certificate (a US Form 6166 for US residents). The payee must be beneficial owner, resident only in the treaty partner for treaty purposes, entitled to the refund/rate, and outside an excluding Irish branch connection. Interest self-certification ordinarily concerns an opaque person; a transparent vehicle needs the separate look-through conditions and cannot simply certify as the owner. The payer reports interest in CT1 or Form 11 and patent royalties in CT1, and retains the declarations and entitlement records. The individual patent-royalty procedure requires payment in the paying company’s trade and excludes back-to-back/conduit arrangements. The self-certification expires after 5 years or on a material change in the payee's facts. For patent royalties paid to non-resident companies Revenue applies a similar practice under TDM Part 08-01-04 ([TDM Part 08-03-06](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-08/08-03-06.pdf), section 9 and footnote 8).
- **DWT:** ROS return and payment by day 14 of the month after the distribution, including a return where no DWT was deducted ([Revenue: payment and filing](https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/payment-and-filing-a-return.aspx)).
- **Non-resident company:** a branch or Case V landlord files CT1 like a resident company (see [ie-corporation-tax](ie-corporation-tax.md)).

## Penalties and interest

- **Late payment of corporation tax, income tax and CGT,** including withholding tax returned under section 239: interest at 0.0219% a day (section 1080). ([Revenue: guidelines for charging interest on late payment](https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/Guidelines-for-charging-interest-on-late-payment-20240715074235.pdf))
- **Missed withholding:** a payer who should have withheld under section 238 or 246 is assessed for the tax (section 238(4)); the section 239 tax on an estimated assessment carries interest from the date it was due.
- **Late return surcharges** on Form 11 and CT1 are in [ie-income-tax-form11](ie-income-tax-form11.md) and [ie-corporation-tax](ie-corporation-tax.md).
- **Wrong treaty claim:** Revenue can raise an amended assessment where foreign income was under-assessed or credit given wrongly (Schedule 24, paragraph 11).

## Cross-border points

### Treaty withholding rates

These are the ordinary passive-income ceilings in the cited articles, subject to residence, beneficial ownership where required, ownership/holding periods, taxable-income conditions, PE/fixed-base exclusions and treaty entitlement. Government, pension, charity, investment-fund, former-resident and special instrument provisions may give a different result: establish the applicable category before using the ordinary rate. The table does not grant relief merely because a recipient lives in a treaty country. For French, Italian, Luxembourg and Japanese dividends, the dividend column below is the foreign-source direction only; the older Irish-source wording does not establish a modern Irish DWT ceiling here. Use section 172D only where its actual conditions and declarations are satisfied.

| Partner | Dividends | Interest | Royalties | Source (Revenue treaty text) |
|---|---|---|---|---|
| United Kingdom | 15%; 5% to a company controlling directly or indirectly 10% or more of the votes | 0% | 0% | [Synthesised text with MLI](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/u/synthesised-text-mli-ireland-uk-dtc.pdf), Articles 11 to 13 |
| United States | 15%; 5% to a company owning 10% or more of the voting stock; special RIC/REIT restrictions apply | 0% | 0% | [1997 Convention](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/u/usa-1997.pdf), Articles 10 to 12 |
| Germany | 15%; 5% to a company other than a partnership or REIT holding directly 10% or more of the capital throughout a 365-day period including payment (reorganisation exception) | 0% | 0% | [2011 Convention](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/g/germany-2011.pdf), Articles 10 to 12; [2021 Protocol](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/g/germany-protocol-2021.pdf) |
| France | French dividends to Irish residents: 15%; 10% to an Irish company holding 50% or more of the capital for 365 days | 0% | 0% | [Synthesised text with MLI](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/f/synthesised-text-mli-ireland-france-dtc.pdf), Articles 9 to 11 |
| Netherlands | 15%; 0% to a company other than a partnership holding directly 10% or more of the capital throughout 365 days including payment (reorganisation exception), or a qualifying pension fund | 0% | 0% | [2019 Convention](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/n/netherlands-2.pdf), Articles 10 to 12 |
| Luxembourg | Luxembourg dividends to Irish residents: 15%; 5% to a company (not a partnership) controlling directly 25% or more of the votes | 0% | 0% | [Synthesised text with MLI](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/l/synthesised-text-mli-ireland-luxembourg-dtc.pdf), Articles 9 to 11 |
| Spain | Irish dividends: exemption subject to Article 10(1)’s legacy tax-credit exception and entitlement conditions. Spanish dividends: 15%; 0% to a company controlling directly 25% or more of the votes for 365 days, under the Spanish Parent-Subsidiary rules | 0%, but Spain may charge up to 10% if its domestic law taxes the interest (Protocol) | 5% copyright of literary, dramatic, musical or artistic work; 8% films, tapes and other image or sound media, industrial, commercial or scientific equipment, and copyright of scientific work; 10% all other | [Synthesised text with MLI](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/s/synthesised-text-mli-ireland-spain-dtc.pdf), Articles 10 to 12 and Protocol |
| Italy | Italian dividends to Irish residents: 15% | 10% | 0% | [Convention](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/i/italy.pdf), Articles 9 to 11 |
| Switzerland | 15%; 0% to a company other than a partnership holding directly 10% or more of the capital, a pension scheme or the other state’s central bank; 2019 Protocol PPT applies | 0% | 0% | [Convention](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/s/switzerland.pdf), Articles 10 and 11; [2012 Protocol](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/s/switzerland-protocol-2.pdf), new Article 9 |
| Japan | Japanese dividends to Irish residents: 15%; 10% to an Irish company subject to Irish tax on the dividend and owning 25% or more of the voting shares throughout the 6 months immediately before payment | 10% | 10% | [Synthesised text with MLI](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/j/synthesised-text-of-the-mli-and-the-ireland-japan-double-taxation-convention.pdf), Articles 11 to 13 |
| China | 10%; 5% if the beneficial owner is a company holding directly at least 25% of the votes throughout a 365-day period including payment day (MLI reorganisation exception below) | 10% (special public-financing exemptions) | 10%; equipment rentals 10% of 60% of gross | [Agreement](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/c/china.pdf), Articles 10 to 12; MLI conditions below |
| India | 10% | 10% | 10% (also fees for technical services) | [Synthesised text with MLI](https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/i/synthesised-text-mli-ireland-india-dtc.pdf), Articles 10 to 12 |

Prior independent review: 23 October 2026. Targeted clauses and changed dependencies read again on 1 December 2026; no fresh full Act-status review is claimed. Notes:

- The Netherlands convention signed on 13 June 2019 has effect in Ireland from 1 January 2021, as Revenue’s dates-of-effect table confirms. Establish the current convention rather than applying the superseded treaty.
- France, Italy, Luxembourg and Japan: the Irish side of these older treaties only exempts the dividend from "Irish sur-tax" (France: only for individuals). Irish DWT relief requires the actual section 172D conditions and declaration; no Irish-source treaty DWT rate for these four destinations is established by this table. Do not use the older sur-tax wording as a zero-DWT instruction. Check this point with one of our partner accountants.
- Germany: the 365-day holding condition for the 5% rate comes from the Protocol signed on 19 January 2021 (S.I. No. 508 of 2021). Revenue's dates-of-effect table gives it effect in Ireland from 1 January 2022 for income tax, corporation tax and CGT, so it applies throughout 2026. ([Revenue: dates of effect of Ireland's tax treaties](https://www.revenue.ie/en/tax-professionals/tax-agreements/dates-of-effect/index.aspx))
- MLI: in the six synthesised texts above (UK, France, Luxembourg, Spain, Japan, India) the MLI adds the principal purpose test and, for France and Spain only, the 365-day holding period on dividends. Their displayed ordinary rates remain as shown, but satisfying the rate’s ownership test does not override the PPT. Switzerland’s separate 2019 Protocol also inserts a PPT, effective for withholding from 1 January 2021; this is additional to its 2012 dividend amendment. China’s matched MLI conditions are set out separately below.
- China: both final deposit notifications identify Article 10(2)(a), so MLI Article 8 adds the 365-day ownership period including payment day. In calculating that period, disregard ownership changes directly resulting from a corporate reorganisation, such as a merger or divisive reorganisation, of the shareholder company or dividend-paying company. MLI Article 7 denies a benefit where, considering all relevant facts and circumstances, obtaining it was one of an arrangement’s or transaction’s principal purposes, unless granting it accords with the object and purpose of the relevant treaty provisions. For a dual-resident non-individual, MLI Article 4 replaces the treaty residence tie-breaker with competent-authority agreement, considering effective management, incorporation or constitution and other relevant factors; without agreement, relief is available only to the extent and in the manner the authorities agree. Ireland’s MLI entered into force on 1 May 2019 and China’s on 1 September 2022; Article 35(1)(a) therefore applies these changes to withholding events from 1 January 2023, including 2026. These conditions supplement the base treaty’s beneficial-ownership, PE/fixed-base and arm’s-length limitations; they do not grant automatic relief. ([MLI Convention](https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/beps-mli/multilateral-convention-to-implement-tax-treaty-related-measures-to-prevent-beps.pdf), Articles 4, 7, 8, 34 and 35; [Ireland final position](https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/beps-mli/beps-mli-position-ireland-instrument-deposit.pdf); [China final position](https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/beps-mli/beps-mli-position-china-instrument-deposit.pdf))
- The US treaty has its own credit sequence for a US citizen resident in Ireland (Article 24(3)): Ireland excludes tax imposed solely by citizenship; the US credit/resourcing rules then address double taxation. This is a separate computation, not a claim that Ireland credits all US citizenship tax. Example 1 expressly excludes US citizenship.
- Each rate is a ceiling for the beneficial owner. Treaty anti-abuse rules apply on top: the MLI principal purpose test where the synthesised text shows it, Spain's Protocol rule denying relief to holding companies more than 50% owned by non-residents, and the "special relationship" rule limiting the rate to an arm’s-length amount. The US has Article 23 limitation-on-benefits conditions; an individual resident is a qualified person, but a company cannot assume that status. PE/fixed-base connections may remove the passive-income ceiling entirely. Spain’s Protocol preserves an equipment-sale-credit exception to the conditional Spanish 10% interest rule and a separate bareboat international-transport rule; classify the payment before applying the ordinary column.

### Getting the treaty rate on foreign income received

Foreign tax above the treaty rate is not "foreign tax" for Schedule 24 (paragraph 1, which counts only tax for which the treaty allows credit). Reclaim the excess from the foreign authority. A Revenue certificate of residence for the claim is described in [TDM Part 35-01-05](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35/35-01-05.pdf).

## Worked examples

### Example 1: Irish resident with US dividends, higher-rate taxpayer

Siobhán is single, resident and domiciled in Ireland. In 2026 she earns a salary of EUR 90,000 and receives US dividends of EUR 10,000 gross from US shares (under 10% of any company). The US withholds 15% under Article 10(2)(b) of the treaty: EUR 1,500. She is not a US citizen. The worksheet assumes she is the beneficial owner of ordinary company dividends (not a RIC/REIT distribution), the shares are not connected with a US PE or fixed base, she qualifies for the full single-person and Employee credits, and there are no other deductions or reliefs. These are explicit computation assumptions, not facts inferred from salary alone.

- Total income: 90,000 + 10,000 = EUR 100,000. The dividend goes in gross (paragraph 7(4)).
- Income tax: 20% of 44,000 = 8,800; 40% of 56,000 = 22,400; total 31,200. Less credits of EUR 4,000: EUR 27,200.
- Irish effective rate: 27,200 / 100,000 = 27.2%.
- Credit cap: 10,000 times 27.2% = EUR 2,720. The US tax of EUR 1,500 is below it, so the full EUR 1,500 is credited. No regrossing, because the foreign rate (15%) is below the Irish effective rate.
- Irish income tax due: 27,200 minus 1,500 = EUR 25,700.
- The dividend bears 40% overall: EUR 1,500 in the US plus EUR 2,500 in Ireland (Irish tax on it at her marginal 40% is EUR 4,000).
- No foreign tax is left over for USC. Compute USC separately under [ie-usc](ie-usc.md); establish the actual PRSI class and liability under [ie-prsi-class-s](ie-prsi-class-s.md) rather than assuming every dividend recipient has the same PRSI treatment.

```oa-check
name: Irish resident, EUR 10,000 US dividend with 15% US tax, salary EUR 90,000 (2026)
inputs:
  salary: 90000
  dividend: 10000
  us_rate: 0.15
  band: 44000
  credits: 4000
steps:
  - total_income: salary + dividend
  - gross_tax: band * 0.20 + (total_income - band) * 0.40
  - tax_before_ftc: gross_tax - credits
  - effective_rate: tax_before_ftc / total_income
  - us_tax: dividend * us_rate
  - credit_cap: dividend * effective_rate
  - credit: min(us_tax, credit_cap)
  - irish_tax_due: tax_before_ftc - credit
  - irish_tax_on_dividend: dividend * 0.40 - credit
  - total_tax_on_dividend: us_tax + irish_tax_on_dividend
expected:
  total_income: 100000.00
  tax_before_ftc: 27200.00
  effective_rate: 0.272
  us_tax: 1500.00
  credit_cap: 2720.00
  credit: 1500.00
  irish_tax_due: 25700.00
  irish_tax_on_dividend: 2500.00
  total_tax_on_dividend: 4000.00
```

### Example 2: Irish company pays EUR 100,000 interest to its German parent

An Irish trading company borrows from its German parent, which owns all of it and is resident and taxed in Germany. In 2026 it pays EUR 100,000 of yearly interest on the loan. The parent has no Irish branch. The zero-withholding worksheet is conditional on the interest being ordinary arm’s-length debt interest, Germany generally taxing the parent’s foreign interest, valid treaty residence/beneficial ownership and entitlement, and no other distribution or defensive-measure provision defeating that treatment.

- Default rule: a company paying yearly interest deducts 20% (section 246(2)). That would be EUR 20,000.
- Domestic exemption: the interest is paid in the course of the Irish company's business to a company resident in an EU state that taxes foreign interest generally, so section 246(3)(h) applies. No withholding. The German parent receives EUR 100,000.
- The treaty gives the same answer: Article 11(1) of the 2011 Germany convention taxes the interest only in Germany.
- The interest is not recharacterised as a distribution: section 130(2)(d)(iv) would treat interest to a non-resident 75% parent as a distribution, but section 130(2B) excludes a parent resident in another EU state. ([Notes for Guidance, Part 6](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part06.pdf))
- Confirm that no outbound payments defensive measure applies to this payment; the zero-withholding worksheet depends on that condition as well as the stated German residence and tax treatment.
- The edge case is conditional: if the lender instead falls within the applicable defensive measure and no exclusion, other exemption or treaty reduction is available, the company would withhold EUR 20,000, return it in its section 239 return within 9 months of the year end, and pay it with its corporation tax. Whether the interest is deductible for the payer is a separate question (see [ie-corporation-tax](ie-corporation-tax.md) and [ie-transfer-pricing](ie-transfer-pricing.md)).

The `exempt_rate` and `treaty_rate` inputs below are available only after those entitlement conditions are established. The specified-territory line assumes the fully taxable counterfactual just described.

```oa-check
name: Irish company pays EUR 100,000 interest to German parent (2026)
inputs:
  interest: 100000
  domestic_rate: 0.20
  exempt_rate: 0
  treaty_rate: 0
steps:
  - wht_without_exemption: interest * domestic_rate
  - wht_actual: interest * min(exempt_rate, treaty_rate)
  - received_by_parent: interest - wht_actual
  - wht_if_specified_territory: interest * domestic_rate
expected:
  wht_without_exemption: 20000.00
  wht_actual: 0.00
  received_by_parent: 100000.00
  wht_if_specified_territory: 20000.00
```

## Ask the client first

1. Where is the payee or the payer resident for tax, and is it the beneficial owner? Get a residence certificate.
2. For dividends: the shareholding percentage, votes or capital, and how long it has been held (treaty thresholds of 10%, 25% or 50%, and 365-day or 6-month holding periods).
3. Is the payment made in the course of a trade or business, and does the recipient have an Irish branch?
4. Is the recipient an associated entity in a no-tax or zero-tax territory, or on Annex I of the EU list?
5. For a credit claim: the gross foreign income, the foreign tax actually paid after any treaty reclaim, and the person's total Irish income for the year.
6. For a non-resident company: does it trade in Ireland through a branch or agent, or hold Irish property?

## Sources

| Source | URL | Read on |
|---|---|---|
| Revenue, Notes for Guidance TCA 1997, Schedules (Schedule 24, Schedule 24A), Finance Act 2025 edition. Read for the foreign tax credit rules in Schedules 24 and 24A. | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/schedules.pdf | 2026-10-23 |
| Revenue, Notes for Guidance TCA 1997, Part 35 (sections 826 to 829), Finance Act 2025 edition | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part35.pdf | 2026-10-23 |
| Revenue, Notes for Guidance TCA 1997, Part 2 (sections 15, 25, 25A) | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part02.pdf | 2026-10-23 |
| Revenue, Notes for Guidance TCA 1997, Part 6 (sections 172A, 172B, 172D) | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part06.pdf | 2026-10-23 |
| Revenue, Notes for Guidance TCA 1997, Part 8 (sections 238, 239, 242A, 246) | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part08.pdf | 2026-10-23 |
| Revenue, Notes for Guidance TCA 1997, Part 45 (sections 1032 to 1040) | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part45.pdf | 2026-10-23 |
| Taxes Consolidation Act 1997. Read for the text of the sections cited in this skill. | https://www.irishstatutebook.ie/eli/1997/act/39/enacted/en/html | 2026-10-23 |
| Revenue, double taxation relief (unilateral relief). Read for unilateral relief where no treaty applies. | https://www.revenue.ie/en/tax-professionals/tax-agreements/double-taxation-treaties/relief.aspx | 2026-10-23 |
| TDM Part 35-02-06, foreign branch double taxation relief (last reviewed May 2026) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35/35-02-06.pdf | 2026-10-23 |
| TDM Part 35-01-05, certification of tax residence | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35/35-01-05.pdf | 2026-10-23 |
| TDM Part 08-03-06, interest and royalties without deduction of tax (last reviewed May 2026) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-08/08-03-06.pdf | 2026-10-23 |
| Revenue, tax rates, bands and reliefs. Read for the 2026 income tax rates and bands. | https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx | 2026-10-23 |
| Revenue, guidelines for charging interest on late payment. Read for the daily interest rate on late tax. | https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/Guidelines-for-charging-interest-on-late-payment-20240715074235.pdf | 2026-10-23 |
| Ireland-UK convention, synthesised text with MLI. Read for the dividend, interest and royalty articles of the UK treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/u/synthesised-text-mli-ireland-uk-dtc.pdf | 2026-10-23 |
| Ireland-US convention 1997. Read for the dividend, interest and royalty articles of the US treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/u/usa-1997.pdf | 2026-10-23 |
| Ireland-Germany convention 2011 and 2021 Protocol. Read for the withholding articles of the German treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/g/germany-2011.pdf | 2026-10-23 |
| Ireland-Germany 2021 Protocol. Read for the changes made by the 2021 German protocol. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/g/germany-protocol-2021.pdf | 2026-10-23 |
| Revenue, dates of effect of Ireland's tax treaties. Read for the date each treaty takes effect. | https://www.revenue.ie/en/tax-professionals/tax-agreements/dates-of-effect/index.aspx | 2026-10-23 |
| S.I. No. 508 of 2021, Double Taxation Relief (Federal Republic of Germany) Order 2021. Read for the commencement of the 2021 German protocol. | https://www.irishstatutebook.ie/eli/2021/si/508/made/en/print | 2026-10-23 |
| Finance Act 2026 (No. 24 of 2026). Read for changes to withholding and foreign tax credit rules. | https://www.irishstatutebook.ie/eli/2026/act/24/enacted/en/html | 2026-10-23 |
| Finance (No. 2) Bill 2026, as initiated. Read for proposed changes not yet enacted. | https://data.oireachtas.ie/ie/oireachtas/bill/2026/98/eng/initiated/b9826d.pdf | 2026-10-23 |
| Ireland-France convention, synthesised text with MLI. Read for the withholding articles of the French treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/f/synthesised-text-mli-ireland-france-dtc.pdf | 2026-10-23 |
| Ireland-Netherlands convention 2019. Read for the withholding articles of the Dutch treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/n/netherlands-2.pdf | 2026-10-23 |
| Netherlands treaty database, Ireland convention 2019 (entry into force). Read for the entry into force date of the Dutch treaty. | https://verdragenbank.overheid.nl/en/Treaty/Details/012626 | 2026-10-23 |
| Ireland-Luxembourg convention, synthesised text with MLI. Read for the withholding articles of the Luxembourg treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/l/synthesised-text-mli-ireland-luxembourg-dtc.pdf | 2026-10-23 |
| Ireland-Spain convention, synthesised text with MLI. Read for the withholding articles of the Spanish treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/s/synthesised-text-mli-ireland-spain-dtc.pdf | 2026-10-23 |
| Ireland-Italy convention. Read for the withholding articles of the Italian treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/i/italy.pdf | 2026-10-23 |
| Ireland-Switzerland convention. Read for the withholding articles of the Swiss treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/s/switzerland.pdf | 2026-10-23 |
| Ireland-Switzerland 2012 Protocol. Read for the changes made by the 2012 Swiss protocol. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/s/switzerland-protocol-2.pdf | 2026-10-23 |
| Ireland-Japan convention, synthesised text with MLI. Read for the withholding articles of the Japanese treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/j/synthesised-text-of-the-mli-and-the-ireland-japan-double-taxation-convention.pdf | 2026-10-23 |
| Ireland-China agreement. Read for the withholding articles of the Chinese treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/c/china.pdf | 2026-10-23 |
| Ireland-India convention, synthesised text with MLI. Read for the withholding articles of the Indian treaty. | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/i/synthesised-text-mli-ireland-india-dtc.pdf | 2026-10-23 |

| Revenue, current DWT rate, exemptions and filing instructions | https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/index.aspx | 2026-12-01 |
| Switzerland 2019 Protocol, Article VII (PPT) and IX; Revenue dates of effect | https://www.revenue.ie/en/tax-professionals/documents/double-taxation-treaties/s/switzerland-protocol-3.pdf | 2026-12-01 |

| Source | URL | Read on |
|---|---|---|
| MLI Convention, selected Articles 2, 4, 7, 8, 34 and 35 for the Ireland–China matching and withholding conditions; not a whole-Convention review | https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/beps-mli/multilateral-convention-to-implement-tax-treaty-related-measures-to-prevent-beps.pdf | 2026-12-02 |
| Ireland final MLI deposit position (29 January 2019), selected matching notifications/reservations for China, Articles 2, 4, 7, 8 and 35 | https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/beps-mli/beps-mli-position-ireland-instrument-deposit.pdf | 2026-12-02 |
| China final MLI deposit position (25 May 2022), selected matching notifications/reservations for Ireland, Articles 2, 3, 4, 7 and 8 | https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/beps-mli/beps-mli-position-china-instrument-deposit.pdf | 2026-12-02 |
| Revenue, Ireland MLI entry into force and partner-dependent effect | https://www.revenue.ie/en/tax-professionals/tax-agreements/multilateral-agreements/index.aspx | 2026-12-02 |
| OECD fifth treaty-abuse peer review, China section: deposit and 1 September 2022 entry into force only | https://www.oecd.org/en/publications/prevention-of-tax-treaty-abuse-fifth-peer-review-report-on-treaty-shopping_9afac47c-en/full-report/china-people-s-republic-of_be7571b9.html | 2026-12-02 |

The 23 October source dates above record the retained original investigation. The 1 December targeted rereads and exact operative quotations, including source limits, are recorded in the accompanying private whole-Guide ledger; they do not represent a new read of every section of each source. Historical Bill and Act rows are retained as provenance only and do not establish current Bill status.

Not yet confirmed: **Not usable without further advice:** this Guide does not establish a general unilateral income-tax credit for an individual’s non-treaty income. Do not claim one from the company rules or infer that no other relief could exist. Check this point with one of our partner accountants. The four older Irish-source dividend treaty ceilings are separately identified above. No current Bill 98 enactment conclusion is supplied.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ie-foreign-tax-and-withholding` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ie-foreign-tax-and-withholding. If neither is available, confirm every figure against the official source pages cited above before relying on it.
