---
name: hu-vat-return
description: "Hungarian VAT (általános forgalmi adó, ÁFA) for tax year 2026: who must charge it, the 27%, 18%, 5% and 0% rates (0% for prescription-only medicines from 1 September 2026), the subjective exemption limit of HUF 20 million for 2026 and HUF 22 million for 2027, the EU small-business scheme (EUR 100,000), monthly, quarterly or annual filing set from 2024 data, the 20th-of-the-month and 25 February deadlines, form 2665 and its M sheets, online invoice data reporting, refund minimums, domestic reverse charge, blocked input VAT, cash accounting, late-payment interest and penalties under the Art., plus how to prepare the return: form 2665 row by row, the balance steps, what to hold and what to refer. Trigger on: Hungarian VAT, prepare or review a Hungarian VAT return, áfa bevallás, 2665, alanyi adómentesség, áfa gyakoriság, havi negyedéves éves áfa, Online Számla, fordított adózás, NAV refund. Out of scope: invoice software and data format (hungary-einvoice), income tax (hu-income-tax), corpo"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/hu-vat-return"
  jurisdiction: "HU"
  tax_year: "2026"
  last_updated: "2026-12-29"
---

# Hungary VAT (ÁFA): rates, thresholds, filing and penalties, tax year 2026 v2.4

> **Source-cited draft: not reviewed by an accountant.** This skill is general tax reference material for AI-assisted work. It has not been reviewed for any business's facts. Do not rely on it to file, pay or take a position without review by a qualified professional in Hungary.

**What this skill does.** It sets out the law layer of Hungarian VAT for 2026: who is in, the rates, the exemption and filing thresholds, deadlines, refunds and penalties. It then gives the method for preparing form 2665, the row for each kind of transaction, and worked cases. Every figure comes from the VAT Act (Act CXXVII of 2007, "Áfa tv.") or the Tax Procedure Act (Act CL of 2017, "Art."), read on the National Legislation Database, and from NAV guidance.

**Sibling skills.** [hungary-einvoice](hungary-einvoice.md) covers invoice software and Online Számla data. [hu-income-tax](hu-income-tax.md) and [hu-corporate-tax](hu-corporate-tax.md) cover income taxes. Load `vat-workflow-base` and `eu-vat-directive` alongside.

## Who this applies to

- **Taxable persons.** Anyone who carries on an economic activity and supplies goods or services in Hungary for consideration is a VAT taxable person (Áfa tv. 2. § a)). Companies (Kft., Zrt.), sole traders (egyéni vállalkozó) and foreign businesses supplying in Hungary are all in.
- **Subjective exemption (alanyi adómentesség).** A business established in Hungary may choose not to charge VAT for 2026 if its total consideration for supplies, added up over the calendar year, did not exceed HUF 20,000,000 in 2025 and is neither reasonably expected to exceed nor actually exceeds it in 2026 (Áfa tv. 188. § (1)-(2), 377. §). The test is the running total for the calendar year. A part-year total is not scaled up to twelve months. The one pro-rata test is for a business that chooses the exemption when it registers (189. §). Exceeding the 2025 limit of HUF 18 million in 2025 does not bar the choice for 2026. Sales of fixed assets and intangible rights used in the business, new buildings and building plots, public-interest exempt supplies (85. § (1)), ancillary exempt financial and insurance services (86. § (1) a)-g)) and agricultural special-status supplies are left out of the count (188. § (3)). An exempt business charges no VAT, deducts no input VAT and issues invoices without VAT (187. §).
- **Choosing and losing the exemption.** The choice is notified to NAV by the last day of the year before (192. § (2)), so by 31 December 2025 for 2026 and by 31 December 2026 for 2027, or on registration, when the limit is tested pro rata (189. §). A business that is already exempt on 31 December, still qualifies for the next year and wants to stay exempt has nothing to file (NAV notices for 2026 and 2027). The exemption ends when the limit is actually exceeded during the year, and the business reports that to NAV within 15 days (NAV booklet 14). The supply whose consideration crosses the limit is already taxable, and the business may not choose the exemption again until the end of the second calendar year after the year it ended (191. § (1) c), (2), (3)). For 2026, 2027 and 2028 the law lifts that bar: a business that meets the year's limit may choose the exemption even if the two-year wait has not run (377. § (2), 378. § (2), and for 2028 the new 379. § (2), in force from 1 January 2027).
- **Limits already legislated.** HUF 22,000,000 for 2027 (378. §) and HUF 24,000,000 for 2028. For 2028, supplies must not have exceeded HUF 24 million in 2027 and must neither be reasonably expected to exceed nor actually exceed it in 2028 (new 379. § (1)). Both amendments are enacted but not yet in force on 29 December 2026, so the consolidated Áfa tv. does not show them yet: 379. § starts on 1 January 2027 and the general limit in 188. § (2) changes on 1 January 2028 (Act LXXXIV of 2025, 16. §, 19. § and 35. § (4)-(5), https://njt.jog.gov.hu/jogszabaly/2025-84-00-00.0). NAV's notice gives the same figure.
- **EU small-business scheme.** A Hungarian business may use another member state's small-business exemption only if its EU-wide turnover did not exceed EUR 100,000 in the previous year or the current year, and its turnover in that state did not exceed that state's own exemption limit (195/A. § (3)). It must notify NAV in advance. NAV issues an identification number within 35 working days if the conditions are met (195/A. § (4)). NAV cancels the number once EU turnover exceeds EUR 100,000 in the year, and the business may not choose the scheme again until the end of the next calendar year (195/E. § a), 195/F. §). An EU business may use the Hungarian exemption if it meets the Hungarian limit above and its EU-wide turnover did not exceed EUR 100,000 in either year. It notifies its own member state, not NAV (195/G. § (3)-(4)). Its exemption ends once EU turnover exceeds EUR 100,000 in the year (195/K. § (1) b)).
- **Out of scope here.** VAT groups, margin schemes, travel agents, the agricultural special scheme and import VAT under a NAV licence. Refer them (see "When to refuse or refer").
- **Changes from 1 January 2027 that this skill does not cover.** Among other things, Act LXXX of 2026 also changes the platform rule for goods sold through an online platform by sellers not established in the EU (12/C. § (2)), the timing rules for periodic settlements and advances under the one-stop-shop schemes (58. § (6), 61. § (6)), call-off stock relief, now limited to goods sent by 30 June 2028 (12/A. § (1)), the receipt exemption for public passenger transport (167. § d)) and the deadline for sending receipt data. eÁfa filers may choose to report the EU sales list transaction by transaction (Annex 4/A part I point 6/A). Read the amended text for these points (https://magyarkozlony.hu/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes).

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate | 27% | 2026 | Áfa tv. 82. § (1), https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Reduced rate, Annex 3 (for example books, sheet music, periodicals, certain medicines, certain pork, beef, sheep, goat and poultry meat, eggs, milk, fish, district heating, internet access, restaurant food and on-site non-alcoholic drinks, commercial accommodation, certain new homes) | 5% | 2026 | Áfa tv. 82. § (2) and Annex 3, https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Reduced rate: firewood, and sawdust, wood waste, pellets and briquettes for heating, by the listed tariff headings, supplied from 15 September 2026 | 5% | 2026 | Áfa tv. Annex 3 part I rows 61-62; NAV tax question 2026/6, https://nav.gov.hu/print/ado/adozasi_kerdes/2026_6._Adozasi_kerdes_-_A_tuzifa_ertekesitese_5_-os_adomertekerol |
| Reduced rate, Annex 3/A (milk products, flour and cereal bakery products, admission to occasional open-air events) | 18% | 2026 | Áfa tv. 82. § (3) and Annex 3/A, https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Zero rate: daily newspapers (published at least four times a week) | 0% | 2026 | Áfa tv. 82. § (4), Annex 3/B row 1, https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Zero rate: prescription-only medicines and magistral preparations for human use, from 1 September 2026 | 0% | 2026 | Annex 3/B rows 2-3, inserted by Act XL of 2026, in force 1 September 2026, https://njt.jog.gov.hu/jogszabaly/2026-40-00-00 |
| VAT fraction of a VAT-inclusive amount at 27% / 18% / 5% | 21.26% / 15.25% / 4.76% | 2026 | Áfa tv. 83. §, https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Subjective exemption limit for 2026 | HUF 20 million | 2026 | Áfa tv. 188. § (2), 377. §; NAV notice, https://nav.gov.hu/ado/afa/Emelkedik_az_alanyi_adomentesseg_ertekhatara |
| Subjective exemption limit for 2027 | HUF 22 million | 2027 | Áfa tv. 378. §; NAV notice, https://nav.gov.hu/ado/afa/Emelkedik_az_alanyi_adomentesseg_ertekhatara |
| EU small-business scheme: EU-wide turnover cap, previous and current year (the local limit must be met too) | EUR 100,000 | 2026 | Áfa tv. 195/A. § (3), 195/G. § (3), https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Cash accounting (pénzforgalmi elszámolás): cap on supplies net of VAT, previous and current year | HUF 125,000,000 | 2026 | Áfa tv. 196/C. § (1), https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Monthly filing: VAT to be accounted for in 2024, total for the year or annualised for a part year, positive and at least | HUF 1 million | 2026 | Art. 2. melléklet I. B) 3.1.2; NAV booklet 24, https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/24.-Bevallasi-adofizetesi-informaciok-2026.01.26 |
| Annual filing: 2024 VAT to be accounted for, total for the year or annualised for a part year, either sign, below | HUF 250 thousand | 2026 | Art. 2. melléklet I. B) 3.1.3.1; NAV booklet 24, https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/24.-Bevallasi-adofizetesi-informaciok-2026.01.26 |
| Annual filing: 2024 supplies net of VAT, total for the year, not above (and no EU VAT number) | HUF 50 million | 2026 | Art. 2. melléklet I. B) 3.1.3.2; NAV booklet 14, https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/14.-Hasznos-tudnivalok-kezdo-afaalanyoknak-2025.-02.-03 |
| Refund minimum: monthly / quarterly / annual filer | HUF 1,000,000 / 250,000 / 50,000 | 2026 | Áfa tv. 186. § (1) b), https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Refund payout deadline (general) | 75 days from receipt of the return, at the earliest from its due date | 2026 | Art. 64. § (1), https://njt.jog.gov.hu/jogszabaly/2017-150-00-00 |
| Refund payout where every supplier invoice behind the period's deductions is paid in full by the day of filing and the return says so | 30 days; 45 days if the refund exceeds HUF 1 million | 2026 | Art. 64. § (3), https://njt.jog.gov.hu/jogszabaly/2017-150-00-00; form 2665 guide, https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F2665%2F2665-kitoltesi-utmutato |
| Refund payout, reliable taxpayer (megbízható adózó) | 30 days; 20 days for a reliable listed company (nyrt.) | 2026 | Art. 154. § (3)-(4), https://njt.jog.gov.hu/jogszabaly/2017-150-00-00 |
| Refund payout, risky taxpayer (kockázatos adózó) | 75 days, and the paid-invoice rule does not apply | 2026 | Art. 158. §, https://njt.jog.gov.hu/jogszabaly/2017-150-00-00 |
| Refund claimed in the return that closes a liquidation or winding-up | 60 days; 45 days for the simplified procedures | 2026 | Art. 64. § (1); form 2665 guide, https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F2665%2F2665-kitoltesi-utmutato |
| Paper invoice data to NAV: within 4 days, or within 1 day if the invoice VAT is at least | HUF 500,000 | 2026 | Áfa tv. Annex 10 point 3; NAV booklet 14, https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/14.-Hasznos-tudnivalok-kezdo-afaalanyoknak-2025.-02.-03 |
| Domestic reverse charge on supplies by a business under insolvency-type procedure: any fixed asset, and other goods and services with a market price above | HUF 100,000 | 2026 | Áfa tv. 142. § (1) g), https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 |
| Distance sales and e-services to EU consumers by a business established in one member state only: home-state VAT applies up to (net, previous and current year). From 1 January 2027 goods count only if they are sent from the member state where the seller is established | EUR 10,000 a year | 2026 | Áfa tv. 49/A. § (1), https://njt.jog.gov.hu/jogszabaly/2007-127-00-00; from 2027 Act LXXX of 2026, 22. § (2), https://magyarkozlony.hu/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes |
| EU sales list moves from quarterly to monthly when, in a quarter, either intra-EU supplies of goods or intra-EU acquisitions of goods, each tested on its own and net of VAT, exceed | EUR 50,000 | 2026 | Áfa tv. Annex 4/A part I point 3; NAV booklet 24, https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/24.-Bevallasi-adofizetesi-informaciok-2026.01.26 |
| Central bank base rate (sets late interest) | 5.50% from 26 August 2026 | 2026 | NAV notice, https://nav.gov.hu/ugyfeliranytu/jegybank |

**New homes stay at 5% after 2026.** The repeal of the 5% rate for certain new homes, due on 1 January 2027, was cancelled before it took effect (Act LXXX of 2026, 122. §, https://magyarkozlony.hu/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes). A NAV page of 23 December 2024 still says the rate ends on 31 December 2026. Do not follow it on this point.

## The taxable base

- **What is taxed.** Supplies of goods and services in Hungary, intra-EU acquisitions, imports, and services bought from abroad that are taxable in Hungary under the general business-to-business rule, where the Hungarian buyer pays the VAT (Áfa tv. 37. § (1), 140. §).
- **Base.** The consideration excluding VAT. A VAT-inclusive amount contains VAT equal to the fraction in the table (83. §).
- **Foreign currency.** Convert with the last rate valid on the day the law names: the day of supply in general, the day the VAT must be determined for intra-EU acquisitions, advances and the 60. § cases where the buyer owes the VAT, and the invoice date for periodic settlements. The rate is the selling rate of a Hungarian bank licensed to exchange currency. A business may use the Hungarian central bank (MNB) or European Central Bank rate instead if it notifies NAV first. It then uses that choice for every foreign-currency supply and acquisition, until the end of the next calendar year (80. §, 80/A. §).
- **Exempt without deduction.** Financial and insurance services, healthcare, education, residential letting and other public-interest and other exempt supplies (85. §-86. §). Where a business has both taxable and exempt supplies and cannot attribute input VAT directly, it apportions.
- **Domestic reverse charge (fordított adózás).** The buyer pays the VAT on construction work on real estate subject to a building permit or notification (the buyer states this to the supplier in writing beforehand), related labour hire, scrap and waste (Annex 6), certain crops (Annex 6/A) and certain steel goods (Annex 6/B), real estate where the seller opted to tax, goods sold as security to settle a debt that has fallen due, emission rights, certain sales of gas and electricity to a dealer (the buyer states its status in writing beforehand), and sales of fixed assets, or of other goods and services above HUF 100,000 at market price, by a business under liquidation or another insolvency procedure. Both parties must be VAT-registered in Hungary, and neither may have a status under the Áfa tv., such as the subjective exemption, under which VAT could not be claimed from it (142. § (1), (3)). The seller's invoice carries no VAT and says "fordított adózás" (142. § (7), 169. § n)).
- **Input VAT.** Deductible to the extent purchases are used for taxable supplies (120. §), with an invoice in the business's own name (127. § (1) a)). Blocked in full (124. § (1)-(2)): petrol for any vehicle, passenger cars, other fuel and goods for running or maintaining them, motorcycles over 125 cm3, yachts, residential property, food, drink, hospitality (restaurants), entertainment, taxi, parking and road tolls. Partly blocked: 30% of the VAT on fixed and mobile telephone and VoIP services (124. § (3)); 50% of the VAT on running, maintaining and hiring a passenger car (124. § (4)). The exceptions follow.
- **Car costs: two separate blocks.** Petrol is blocked in full whatever the vehicle. The passenger car itself, other fuel for it, and other goods to run or maintain it are also blocked in full (124. § (1) a)-d)). Services to run or maintain a passenger car, and its hire, are blocked at 50% (124. § (4)). For hire only, the business may instead deduct by actual business use under the general rules (125/A. §). The full blocks lift if the goods were proven to be bought for resale (125. § (1) a)). The block on the car itself also lifts if it is used wholly or predominantly for taxi services or for hiring out (125. § (2) a)-b)). Goods other than fuel, and services, for a car that is hired out lift if their cost is built into the hire charge (125. § (2) c)). The 50% block lifts if at least 50% of the service charge is proven to be built into the taxable amount of the same service sold on (125. § (1) f)). The petrol block also lifts where the petrol is built as a direct material into other goods sold, or is used in certain development work on cleaner engines (125. § (2) i)-j)).
- **Phones.** The 30% block is fixed by law and does not depend on how much the phone is used privately. It lifts only where at least 30% of the charge is proven to be built into the taxable amount of the same service sold on in the business's own name (125. § (1) e), 15. §). Private use is a separate limit: only business use counts at all (120. §).
- **Restaurants, entertainment, food and drink.** Restaurant and entertainment services are blocked in full, whoever attended and whatever the business reason (124. § (2) g)-h)). The block lifts only where the service is proven to be bought to be sold on in the business's own name for someone else's benefit (125. § (1) d), 15. §). Food and drink lift if bought for resale, or if used wholly or predominantly as a direct material in other supplies (125. § (1) a), (2) g)).
- **Taxi, parking and road tolls.** Lift where proven to be sold on in the same way (125. § (1) d)). Parking and tolls also lift for the business's own vehicles over 3.5 tonnes (125. § (2) h)).
- **Proof of an exception.** The business must keep separate records that show the condition is met (126. § (1)). "Predominantly" means at least 90%, averaged over a reasonable period (126. § (2)).
- **Time limit for input VAT.** The return takes input VAT charged by suppliers, and VAT on intra-EU acquisitions, that arose in the period itself or earlier, but no earlier than the calendar year before the one the period falls in. VAT the business assesses itself on services from abroad, under the domestic reverse charge or on imports is deducted only in the period it arose. Anything older, but not time-barred, is claimed by correcting the return for the period it arose in (153/A. § (1), (3)).
- **Cash accounting: who can choose it.** A business may elect to pay VAT when paid by its customers if on 1 January it is a small enterprise under the SME Act, or would be one if that act covered it, is established in Hungary (or, with no business establishment anywhere, lives there), is not in bankruptcy or liquidation, does not use the subjective exemption (196/B. § (1)), and its supplies net of VAT did not exceed HUF 125 million in the previous year and are neither reasonably expected to exceed nor actually exceed it in the current year (196/C. § (1)). Sales of fixed assets and of intangible rights used in the business, exempt intra-EU supplies of goods (89. §), public-interest exempt supplies (85. § (1)) and ancillary exempt financial and insurance services (86. § (1) a)-g)) are left out of the count (196/C. § (2)). It elects by the last day of the year before (196/G. § (2)), or on registration or on crossing the subjective exemption limit, with the cap tested pro rata (196/D. §). A business already on the scheme that still qualifies and wants to stay has nothing to file (NAV booklet 14).
- **Cash accounting: timing.** A business on the scheme accounts for the VAT on a sale when it receives the payment, but only if its invoice says "pénzforgalmi elszámolás" (196/B. § (2) a) and (4)). It deducts the input VAT its suppliers charge it only once it has paid the supplier, and for a part payment only up to that part, whether or not the supplier's invoice has those words (196/B. § (2) b) and (3) a)). The next two points give the exceptions. A buyer who is not on cash accounting is affected too: for a supply under the scheme, its right to deduct arises only when the supplier has to account for the VAT. Normally that is when the supplier receives the payment, and for a part payment only up to that part (119. § (1), 196/B. § (2) a) and (3) a); NAV booklet 14). A debt that ends in another way, such as assignment, waiver or assumption of the debt, counts as paid (196/B. § (3) b)). The payment rule continues for supplies made under the scheme after the supplier leaves it, except in the cases in the next point (196/F. § (4)).
- **Cash accounting: supplier closes or changes status before it is paid.** The supplier must then account for the VAT without waiting for payment (196/B. § (5)). In liquidation, winding-up or compulsory strike-off it does so in the return that closes its activity. If it suspends its activity or ends without a successor, it does so in an out-of-turn return. If it changes to a status in which VAT could not be claimed from it, it does so on the day before the change. At the same times a business on the scheme may deduct the input VAT on its own purchases that it has not yet paid for. For a status change, this applies where the change ends its right to deduct (196/B. § (6)). When a buyer who has not paid may deduct in these cases is not settled by the texts read. Check this point with one of our partner accountants.
- **Cash accounting: goods and supplies outside it.** Normal timing stays, for the seller and for a buyer on the scheme, for goods handed over under a lease or instalment sale that passes ownership by the end of the term or on full payment (10. § a)). For the seller, it also stays for exempt intra-EU supplies of goods (89. §) and supplies under another special scheme (196/B. § (2) a)-b)).
- **Cash accounting: refunds, price increases and leaving.** If an invoice with the wording is cancelled or reduced and money goes back, the supplier's reduction and the buyer's increase both go in the period of the refund. If the price on such an invoice goes up, the extra VAT is due, and the buyer's right to deduct it arises, when the extra amount is paid. A business on the scheme uses the same timing for its own deductions when any invoice it has received is cancelled or changed while it is on the scheme, with or without the wording (196/B. § (2) c)). The scheme ends the day after the business crosses the HUF 125 million cap. The crossing supply is already outside it, and the business may not choose the scheme again until the end of the second year after (196/F. § (1) b), (2)-(3)). It also ends at the year end if the business opts out for the next year or is no longer a small enterprise on 1 January, and on the day before a suspension or before the final order for bankruptcy, liquidation, winding-up or compulsory strike-off (196/F. § (1) a), c)-e)). The business tells NAV when the scheme ends: by the last day of the year for an opt-out or the loss of small-enterprise status, and under the general change-notice rules in the other cases (196/G. §). After it ends, the act keeps the payment rule only for the VAT the business owes, not for its input VAT (196/F. § (4)).
- **Rounding.** The return main sheets are in thousand forints, rounded: 499 forints and below down, 500 forints and above up (Art. 2. melléklet I. A) 1; form 2665 guide). The M sheets are in forints.

## Deadlines and filing

- **Frequency for 2026 is set by 2024 data** (Art. 2. melléklet I. B) 3.1):
  - **Monthly** if the 2024 VAT to be accounted for (output VAT less deductible input VAT), added up for the year (or annualised if it covers only part of the year), was positive and reached HUF 1 million (3.1.2). Also monthly, whatever the amount: a business formed without a legal predecessor, in its registration year and the year after (3.1.13); a VAT group (3.1.9); an indirect customs representative or tax-warehouse operator (3.1.10); a business whose only Hungarian supplies are the intra-EU sales that follow an exempt import (3.1.11); a business that registers with back-dated effect, for the earlier periods not covered by a return (3.1.14).
  - **Annual** only if the 2024 VAT to be accounted for, either sign, was below HUF 250,000, AND 2024 supplies net of VAT did not exceed HUF 50 million, AND the business has no EU VAT number (3.1.3). A business that passes the first two tests but holds an EU VAT number files quarterly.
  - **Quarterly** in every other case (3.1.1).
  - **Mid-year switches.** These use the running total since 1 January. It is not annualised. A quarterly filer moves to monthly once its cumulative VAT to be accounted for since 1 January is positive and reaches HUF 1 million. The first monthly return is for the month after the quarter in which that happened (3.1.5). An annual filer moves to quarterly once the cumulative difference reaches HUF 250,000, whether payable or refundable, turnover exceeds HUF 50 million, or it gets an EU VAT number. Its first return covers 1 January to the end of that quarter (3.1.4). It moves to monthly once the difference is positive and reaches HUF 1 million: the first return covers 1 January to the end of that quarter, and monthly returns start with the next month (3.1.6).
- **Due dates.** Return and payment by the 20th of the month after the month or quarter. Annual filers by 25 February of the following year (Art. 2. melléklet I. B) 1.1, 2.1; 3. melléklet I. 2.1). A refund can be claimed from the same date. A deadline that falls on a non-working day moves to the next working day (form 2665 guide). A return is due even if the balance is zero or negative (NAV booklet 14).
- **Form.** Form 2665 for 2026 periods, filed through ÁNYK or by approving NAV's eÁfa draft, on the web or by machine interface (Áfa tv. 184. §; NAV booklet 14). If more than one is sent, the first one filed is the return (184. § (6)). "2665A" is the name of the main sheets inside form 2665. Filing through eÁfa, on the web or by machine interface, becomes compulsory and form filing ends. This starts with the period that includes 1 July 2027 for a business that meets all three tests: it is among the largest taxpayers for 2026, it files monthly in the period that includes 1 September 2026, and it is established in Hungary (NAV was to notify these by 15 December 2026). Everyone else may still choose the form or eÁfa in 2027, and must use eÁfa from the period that includes 1 January 2028. Private persons who are taxable only because they sell a new means of transport, and non-taxable buyers of one that are not legal persons, keep the form (Áfa tv. 383. §; NAV, https://nav.gov.hu/ado/eafa/informaciok/ket-lepesben-valik-kotelezove-az-eafa-rendszer-hasznalata).
- **M sheets (domestic recapitulative statement).** For every received invoice on which the business deducts VAT, it reports the first eight digits of the supplier's tax number, the base, VAT, invoice number and the supply date shown on the invoice, or the issue date if none is shown. Invoices for advances count too. Only invoices under normal taxation go on the M sheets, not reverse-charge ones. There is no value threshold. eÁfa filers are exempt (Áfa tv. Annex 10 points 9-15; form 2665 guide).
- **Online invoice data (Online Számla).** Data on every invoice issued under the Áfa tv. goes to NAV. Software invoices are reported electronically as issued. Paper invoices within 4 days, or by the next day if the invoice VAT is HUF 500,000 or more (Annex 10 points 1-4). Compare the period's sales with this data before filing. See [hungary-einvoice](hungary-einvoice.md).
- **EU sales list (összesítő nyilatkozat).** Form 26A60 for intra-EU supplies and acquisitions. Monthly filers submit it monthly and quarterly filers quarterly, by the 20th of the following month. A quarterly filer switches to monthly once either its intra-EU supplies of goods or its intra-EU acquisitions of goods in a quarter exceed EUR 50,000 net of VAT. The two are not added together, and services do not count. The first list then runs from the start of the quarter to the end of the month the limit was passed, and is due by the 20th of the next month (Áfa tv. Annex 4/A part I points 2-3). It goes back to quarterly after four quarters in a row under the limit, if it does not file VAT returns monthly (point 4). Approving an eÁfa draft does not replace it (NAV booklet 14).
- **Exempt businesses** file a VAT return only for a month in which they owe VAT, have an EU transaction that goes on the EU sales list, or use a right to deduct (Áfa tv. 257. § (1)-(2)). Those returns are always monthly (Art. 2. melléklet I. B) 3.4) and go on the form, not through eÁfa (NAV booklet 14).

## Penalties and interest

| Item | Rule | Source |
|---|---|---|
| Late payment interest (késedelmi pótlék) | Central bank base rate plus 5 percentage points, divided by 365, per day. At 5.50%, 10.50% a year. The daily rate is cut, not rounded, to three decimals | Art. 209. § (1)-(2); NAV base rate notice |
| Self-revision surcharge (önellenőrzési pótlék) | Base rate divided by 365, per day; 1.5 times on a second self-revision of the same return | Art. 212. § (1), (1a) |
| Tax penalty (adóbírság) on a shortfall found by NAV | 50% of the shortfall; 200% if linked to hidden income or false or destroyed records. Late interest still runs | Art. 215. § (3)-(5) |
| Penalty discount | Half the penalty is waived if the taxpayer waives appeal and pays the assessed tax difference by the due date | Art. 216. § |
| Default fine (mulasztási bírság) for late, missing or wrong returns and reports | Up to HUF 400,000 for an individual, HUF 1,000,000 for others | Art. 220. § (1) |
| Missed return or report after NAV's 15-day call | HUF 50,000 (individual) or HUF 200,000 (others), then HUF 200,000 or HUF 500,000 after a second call | Art. 221. § (2)-(3) |
| Missing, late, incomplete, wrong or untrue invoice data, for both the online invoice data and the M sheets | Cap: number of invoices affected times the default fine maximum, which the act writes in words: négyszázezer (400 thousand) forints for an individual, egymillió (1 million) forints for others | Art. 229. §; Áfa tv. Annex 10; Art. 220. § (1) for the two amounts, https://njt.jog.gov.hu/jogszabaly/2017-150-00-00 ; NAV guideline 3006/2018 points 24 and 56, https://nav.gov.hu/pfile/file?path=%2Fszabalyzok%2Futmutatok%2F3006-2018%2F3006-2018_20250930_e.pdf1 |

Correcting an error by self-revision before NAV finds it removes the tax penalty and default fine (Art. 214. §). The self-revision surcharge is then due.

## Cross-border points

- **Services bought from EU or non-EU businesses** that are taxable in Hungary under the general rule (Áfa tv. 37. § (1)): the Hungarian business buyer self-assesses VAT at the Hungarian rate and deducts it in the same return if entitled (140. §).
- **Services sold to EU businesses** under the general rule are taxed in the customer's state. The invoice says "fordított adózás" and the service goes on the EU sales list.
- **Intra-EU supplies of goods** are exempt with deduction if the goods are proven to leave Hungary for another member state, the buyer has a VAT number there and has given it to the seller, and the seller puts the supply correctly on the EU sales list (89. § (1), (1a)). Intra-EU acquisitions are self-assessed by the buyer. The VAT belongs to the period of the invoice, and at the latest is due on the 15th of the month after the supply (form 2665 guide).
- **Sales to EU consumers.** Distance sales of goods and telecom, broadcasting and electronic services stay taxed in Hungary up to EUR 10,000 a year EU-wide, net of VAT, if the business is established only in Hungary and stayed within the limit in the previous year too. The sale that crosses the limit is already taxed in the customer's state, usually through the one-stop shop, and the business tells NAV (Áfa tv. 49/A. § (1)-(2)). A business under the limit may choose the customer's state's VAT, and is then bound until the end of the second following year (49/A. § (4)). From 1 January 2027 the EUR 10,000 rule covers goods only if they are sent from the member state where the seller is established. Goods sent from stock in another member state fall outside it (Áfa tv. 49/A. § (1) b) as amended by Act LXXX of 2026, 22. § (2), https://magyarkozlony.hu/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes).
- **Foreign businesses** making taxable supplies in Hungary on which the buyer does not self-assess must register with NAV. The subjective exemption is open only to Hungarian-established businesses and to EU businesses using the EU small-business scheme (187. §, 195/G. §).
- **Exports** of goods outside the EU are exempt with the right to deduct (98. §, 121. §). The exit from the EU must happen within 90 days of the supply and be certified by the customs authority. If the goods leave later but within 360 days, the VAT charged can be taken back by correcting the invoice (98. § (5)). If the buyer ships the goods, the buyer must not be established in Hungary (98. § (2)-(3)).

## The method, step by step

1. **Check that the client files regular returns at all.** A business with the subjective exemption, or with only exempt supplies, files only for some months (see "Exempt businesses" above).
2. **Set the 2026 filing frequency from 2024 data, not 2025 data**, then check for a mid-year switch (see "Deadlines and filing").
3. **Collect the data.** Sales and purchase invoices, the tax number (adószám), the last return, and the bank statement. A bank statement alone is not enough to prepare or file a return. Where the client files through eÁfa, start from NAV's draft, which the client completes and approves.
4. **Classify each transaction** from its invoice and contract, not from the bank text, and put it on its row in the table below. Apply the hold list first.
5. **Self-assess the purchases on which the buyer owes the VAT.** EU services under the general rule go on row 18, other EU services on row 19, non-EU services on row 27, taxable intra-EU acquisitions of goods on rows 12 to 14 by rate, and domestic reverse-charge purchases on row 29. The deductible part goes on row 67 (services), row 69 (EU goods) and, for the domestic reverse charge, rows 64 to 66 with the reverse-charge field filled in.
6. **Claim input VAT** on domestic purchases on rows 64 (5%), 65 (18%) and 66 (27%). Take out what 124. § blocks first. Apportion on row 68 only input VAT that cannot be tied to taxable or to exempt supplies item by item.
7. **Fill the M sheets** unless the client files through eÁfa.
8. **Compute the balance.** Row 36 totals the output VAT. Row 76 totals the deductible VAT. Row 82 brings in the credit from row 86 of the last return. Row 83 is row 36 less row 76 less row 82. If positive, it goes on row 84 (payable). If negative, it goes on row 85 where the client is entitled to a refund and claims it, and otherwise on row 86 to carry forward. Rows 82, 84, 85 and 86 carry no sign.
9. **Refund or carry forward.** A refund needs a negative balance that reaches the minimum for the client's filing frequency in the table above. A credit that reaches the minimum only when several consecutive periods are added together can be claimed from the period in which it does (Áfa tv. 186. § (5)). Otherwise carry it forward.
10. **File and pay by the deadline.** Both fall on the same day.
11. **File the EU sales list separately** on form 26A60.
12. **Cross-check sales against the online invoice data** before filing.

**Working paper.** Give each line its form 2665 row code (for example 07, 18, 27, 66, 67). The bottom line is row 84, 85 or 86. Keep main-sheet amounts in thousand forints and M-sheet amounts in forints. Bank statement words: bérleti díj (rent), bér or fizetés (salary), kamat (interest), átutalás (transfer), készpénz (cash). Transfers between the client's own accounts, dividends, loan principal and salaries are not purchases, so they go on no row. For a cash withdrawal, ask what was bought and get the invoice.

**Flag for the reviewer** large single transactions, any open classification with a large tax effect, a counterparty that dominates sales or purchases, many open items in one period, and any refund claim. These are a review choice, not a legal rule.

## Form 2665, row by row

The row numbers are those of the 2026 form. Rows not listed here (such as 03, 09, 23, 30, 37 to 50, 55 to 63, 78, 79 and 87 to 95 other than 91 to 93) are special cases: read the form guide.

| Row | What goes there | Source |
|---|---|---|
| 01 | Exempt export of goods outside the EU | https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F2665%2F2665-kitoltesi-utmutato |
| 02 | Exempt intra-EU supply of goods | same |
| 04 | Domestic sales where the buyer pays the VAT (reverse charge), net amount | same |
| 110 | Domestic sales at 0% | same |
| 05 | Domestic sales at 5%, base and VAT | same |
| 06 | Domestic sales at 18%, base and VAT | same |
| 07 | Domestic sales at 27%, base and VAT | same |
| 08 | Exempt supplies without the right to deduct (Áfa tv. 85.-87. §), and sales to a platform under 87/A. §, which do carry the right to deduct | same |
| 10 | VAT on a fixed asset the business builds for itself. Refer | same |
| 11 | Exempt intra-EU acquisitions of goods, including the final buyer's side of a triangular deal | same |
| 112, 12 to 14 | Taxable intra-EU acquisitions of goods, on the row for the rate (112 is the 0% row) | same |
| 15 | New means of transport bought from another EU state | same |
| 16 | Excise goods bought from another EU state | same |
| 17 | Exempt services bought from EU or non-EU businesses | same |
| 18 | Services from a business with a VAT number in another EU state, taxable in Hungary under 37. § (1), advances included. Must match form 26A60 | same |
| 19 | Other EU services taxable in Hungary, not on row 18, for example on real estate. Not on the EU sales list | same |
| 113, 20 to 22 | VAT the final buyer owes in a triangular deal, by rate | same |
| 114, 24 to 26 | Import VAT the business assesses itself under a NAV licence, by rate. Refer | same |
| 27 | Services from a non-EU business, base and VAT, advances included | same |
| 28 | Goods installed or assembled in Hungary by a foreign supplier, and gas, electricity, heat or cooling bought by a dealer, where the buyer owes the VAT | same |
| 29 | VAT the buyer owes under the domestic reverse charge | same |
| 51 to 54, 101 | Detail of row 29: real estate (51), waste (52), emission rights (53), services (54), crops and steel goods of Annexes 6/A and 6/B (101, with sheet 2665A-08 in forints) | same |
| 31 | Corrections that increase the VAT payable | same |
| 35 | Capital goods adjustments that increase the VAT payable (Áfa tv. 135.-136. §). Refer | same |
| 36 | Total output VAT: rows 01 to 35 and 110 | same |
| 64 | Deductible domestic input VAT at 5% | same |
| 65 | Deductible domestic input VAT at 18% | same |
| 66 | Deductible domestic input VAT at 27%. The deductible 70% of phone VAT goes on rows 64 to 66, not on row 68 | same |
| 111 | Base of domestic purchases of goods at 0% | same |
| 67 | Deductible VAT on rows 18, 19, 27 and 28 | same |
| 68 | Apportioned input VAT of a business with taxable and exempt supplies, with the full base, not the apportioned one | same |
| 69 | Deductible VAT on intra-EU acquisitions from rows 12 to 16 and 112, and on triangular deals from rows 113 and 20 to 22, apportioned amounts included | same |
| 70, 71 | Deductible import VAT: assessed by NAV and paid (70), or self-assessed on rows 24 to 26 (71) | same |
| 72, 73 | Compensation surcharge paid to special-status farmers. Refer | same |
| 74 | Deductible VAT on a fixed asset the business built for itself. Refer | same |
| 75 | Other deductions, such as a year-end adjustment in the business's favour | same |
| 76 | Total deductible input VAT: rows 63 to 75 and 111 | same |
| 77 | Of row 76: VAT on fixed assets bought | same |
| 82 | Credit brought forward from the previous period, without sign | same |
| 83 | Balance: row 36 less row 76 less row 82 | same |
| 84 | Payable (row 83 positive), without sign | same |
| 85 | Refund claimed (row 83 negative and a refund right exists), without sign | same |
| 86 | Credit carried forward to row 82 of the next return, without sign | same |
| 91 | All services whose place of supply is outside Hungary, whoever the customer is | same |
| 92 | Of row 91: services to EU businesses under the general place-of-supply rule, advances included. Must match form 26A60 | same |
| 93 | Of row 91: services to EU businesses taxed outside Hungary under a rule other than 37. § (1). Not on the EU sales list | same |
| M-02, M-02-K | Every received invoice under normal taxation on which VAT is deducted, and its later changes, with no value threshold. In forints. The columns by rate for the VAT actually deducted are optional | same |

A business that bought or imported a passenger car from abroad and owes the VAT on it also reports the chassis number on sheet 2665A-09.

## Hold until the facts are known

Do not post or file an item while one of these is open. A supplier's name on a bank line does not prove the country, the rate or the right to deduct.

| Open point | What settles it |
|---|---|
| Rate on a sale | Identify the supply, then the rate or exemption |
| VAT on a purchase | An invoice in the client's name and evidence of business use |
| Country of the other party | The establishment that made or received the supply, from the invoice or contract. One brand can bill from an EU and a non-EU company |
| Business or consumer, for an EU customer | The customer's VAT number and status |
| Business-use share | Evidence of use, then the 124. § limits |
| Blocked input VAT | The kind of cost, then whether a 125. § exception is proven |
| Telecom bill | Split it by line: internet access is at 5% and is not a telephone service, other telecom lines follow the rate on the invoice, and telephone lines carry the 30% block |
| Filing channel | eÁfa or ÁNYK, which decides the M sheets |

## Worked examples

**Example 1: quarterly Kft, Q3 2026.** A Budapest Kft files quarterly. In July to September 2026 it sells HUF 12,000,000 net of services at 27%. It buys HUF 4,000,000 net of 27% goods and services, a HUF 200,000 net mobile phone contract, and a HUF 100,000 net client dinner. Output VAT is 12,000,000 × 27% = 3,240,000. Input VAT on the goods and services is 4,000,000 × 27% = 1,080,000. The phone contract carries 54,000 VAT, of which 30% is blocked, so 37,800 is deductible. The dinner's VAT is blocked in full. VAT payable is 3,240,000 − 1,080,000 − 37,800 = 2,122,200, shown on form 2665 as 2,122 thousand forints. Return and payment are due on 20 October 2026.

```oa-check
name: Quarterly Kft, Q3 2026, 27% sales with telephone and hospitality input VAT limits
inputs:
  sales_net: 12000000
  purchases_net: 4000000
  phone_net: 200000
  dinner_net: 100000
steps:
  - output_vat: sales_net * 0.27
  - input_vat_purchases: purchases_net * 0.27
  - phone_vat: phone_net * 0.27
  - phone_deductible: phone_vat * (1 - 0.30)
  - dinner_deductible: dinner_net * 0.27 * 0
  - payable: output_vat - input_vat_purchases - phone_deductible - dinner_deductible
  - return_thousands: round(payable / 1000)
expected:
  output_vat: 3240000
  input_vat_purchases: 1080000
  phone_deductible: 37800
  payable: 2122200
  return_thousands: 2122
```

**Example 2: a sole trader crosses the HUF 20 million exemption limit.** A sole trader chose the subjective exemption for 2026. By mid-November 2026 its supplies total HUF 19,200,000. It then invoices HUF 1,500,000, at a price agreed with the customer as final, so VAT is inside it. That supply takes the year's total to HUF 20,700,000, HUF 700,000 over the limit. The exemption ends, and the crossing supply is already taxable in full, not only the excess (Áfa tv. 191. § (2)). The VAT inside the agreed price is 1,500,000 × 21.26% = 318,900. In December it sells HUF 800,000 net, now charging 27%: 216,000. VAT due for 2026 is 534,900. It notifies NAV of the change within 15 days. Under 191. § (3) it would be barred from the exemption until the end of 2028, but 378. § (2) lifts the bar for 2027: its 2026 supplies are under HUF 22 million, so if its expected 2027 supplies also stay within HUF 22 million it may choose the exemption again for 2027.

```oa-check
name: Sole trader crossing the 2026 subjective exemption limit
inputs:
  sales_before: 19200000
  crossing_sale_gross: 1500000
  limit: 20000000
  december_net: 800000
steps:
  - excess_over_limit: sales_before + crossing_sale_gross - limit
  - vat_in_crossing_sale: crossing_sale_gross * 0.2126
  - vat_december: december_net * 0.27
  - vat_due: vat_in_crossing_sale + vat_december
expected:
  excess_over_limit: 700000
  vat_in_crossing_sale: 318900
  vat_december: 216000
  vat_due: 534900
```

**Example 3: a monthly return with a credit brought forward.** The invoices show taxable sales of HUF 1,000,000 net at 27%, deductible input VAT of HUF 135,000, and a credit of HUF 50,000 from the period before. Nothing else applies. Output VAT is 270,000. Row 83 is 270,000 − 135,000 − 50,000 = 85,000, so the balance is payable on row 84. In thousand forints, rows 36, 76, 82, 83 and 84 are 270, 135, 50, 85 and 85. Return and payment are due by the 20th of the following month.

```oa-check
name: Monthly return with a credit brought forward, rows 36 to 84
inputs:
  sales_net: 1000000
  input_vat: 135000
  prior_credit: 50000
steps:
  - output_vat: sales_net * 0.27
  - balance: output_vat - input_vat - prior_credit
  - row36: round(output_vat / 1000)
  - row76: round(input_vat / 1000)
  - row82: round(prior_credit / 1000)
  - row83: row36 - row76 - row82
expected:
  output_vat: 270000
  balance: 85000
  row36: 270
  row76: 135
  row82: 50
  row83: 85
```

**Examples 4 to 9: six bank lines.** The lines are hypothetical and carry no amounts. Each treatment assumes the invoice and contract confirm what the line suggests.

- **Example 4: software from a US company.** `03.04.2026 ; NOTION LABS INC ; debit`. A service from a non-EU business. Base and self-assessed VAT at 27% on row 27. The deductible part on row 67 if the service is used for taxable supplies.
- **Example 5: advertising from an Irish company.** `10.04.2026 ; GOOGLE IRELAND LIMITED ; debit`. A business-to-business service from another EU state, taxable in Hungary under 37. § (1). Base and self-assessed VAT at 27% on row 18, and on form 26A60. The deductible part on row 67.
- **Example 6: restaurant.** `15.04.2026 ; BORKONYHA ÉTTEREM ; debit`. No deduction: restaurant services are blocked in full (124. § (2) g)). The only way out is proof that the client bought the meal to sell it on in its own name for someone else's benefit (125. § (1) d)).
- **Example 7: service sold to a German company.** `22.04.2026 ; STUDIO KREBS GMBH ; credit`. Under the general rule the place of supply is Germany. No Hungarian VAT. The amount goes on row 91 and again on row 92, and on form 26A60. The invoice says "fordított adózás". Check the customer's VAT number.
- **Example 8: laptop.** `18.04.2026 ; MEDIAMARKT HU ; Laptop ; debit`. A domestic purchase at 27%. Input VAT on row 66 if used for taxable supplies. If it is a fixed asset, show the VAT again on row 77 and put the laptop on the asset register. A change of use within 60 months can trigger an adjustment (135. §): refer it.
- **Example 9: fuel.** `28.04.2026 ; MOL NYRT ; Fuel ; debit`. Hold until the fuel, the vehicle and the use are known. Petrol is blocked whatever the vehicle (124. § (1) a)). Other fuel is blocked if it is for a passenger car (124. § (1) b)). Neither block lifts because the car is used for business. See "Car costs" for the narrow exceptions.

## When to refuse or refer

- **Status not clear.** A client taxed under KATA may be a VAT payer or exempt. Settle that first (see [hu-income-tax](hu-income-tax.md)).
- **Special schemes.** VAT groups (csoportos adóalanyiság), margin schemes, travel agents, agricultural special status and the compensation surcharge (rows 72 and 73).
- **Apportionment (arányosítás)** beyond a simple split on row 68.
- **Capital goods adjustment.** VAT on a fixed asset is watched for 60 months, or 240 months for real estate. A yearly adjustment is due if the deductible share changes and the difference reaches HUF 10,000 (Áfa tv. 135. §), and a sale within the period has its own rule (136. §). Refer it, and self-built assets (rows 10 and 74).
- **Imports** under a NAV licence (rows 24 to 26, 70 and 71), customs warehouses, and one-stop-shop returns.
- **Self-revision (önellenőrzés)** of an earlier return, and its surcharge.

## Ask the client first

- What were your total supplies in 2025, and what do you expect in 2026? (Decides whether the HUF 20 million exemption is available and whether it has been lost.)
- What did your 2024 returns show, when did you register, did you take over a predecessor, and do you hold an EU VAT number? (Decides monthly, quarterly or annual filing.)
- Do you file through eÁfa or on form 2665 through ÁNYK? (Decides whether you fill the M sheets.)
- Do you make exempt supplies, such as financial services, insurance or residential letting? (Decides apportionment.)
- Do you buy or run passenger cars, phones, restaurant or entertainment services? (Decides blocked input VAT. For cars, ask which fuel, whether the car is owned or hired, and whether it was bought for resale, taxi work or hire. For phones and meals, ask whether the cost was sold on.)
- What was row 86 of your last return, the credit carried forward? (Decides row 82.)
- Which exchange rate do you use, and did you notify NAV of it? (Decides the forint base of foreign invoices.)
- Do you buy from or sell to businesses or consumers abroad, and have you chosen cash accounting? (Decides reverse charge, the EU sales list, the one-stop shop and the timing of deduction.)

## Sources

| Source | URL | Read on |
|---|---|---|
| Read for the rates, exemption, reverse charge, deduction limits, refund minimums and annexes: Áfa tv., Act CXXVII of 2007 on VAT (consolidated, state of 1 December 2026, with annexes) | https://njt.jog.gov.hu/jogszabaly/2007-127-00-00 | 2026-12-29 |
| Art., Act CL of 2017 on the rules of taxation (2. and 3. melléklet, 64. §, 154. §, 158. §, 209.-229. §) | https://njt.jog.gov.hu/jogszabaly/2017-150-00-00 | 2026-12-29 |
| Read for Zero rate: prescription-only medicines and magistral preparations for human use, from 1 September 2026: Act XL of 2026 (0% rate for prescription-only medicines from 1 September 2026) | https://njt.jog.gov.hu/jogszabaly/2026-40-00-00 | 2026-12-29 |
| Read for Subjective exemption limit for 2026: NAV, notice on the higher subjective exemption limit (11 December 2025) | https://nav.gov.hu/ado/afa/Emelkedik_az_alanyi_adomentesseg_ertekhatara | 2026-12-29 |
| Read for the points the body cites to it: NAV, information booklet 14 (VAT for new taxpayers, 2026) | https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/14.-Hasznos-tudnivalok-kezdo-afaalanyoknak-2025.-02.-03 | 2026-12-29 |
| Read for the points the body cites to it: NAV, information booklet 24 (filing and payment, 2026) | https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/24.-Bevallasi-adofizetesi-informaciok-2026.01.26 | 2026-12-29 |
| Read for the form rows, balance, rounding, frequency and refund timing: NAV, form 2665 completion guide | https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F2665%2F2665-kitoltesi-utmutato | 2026-12-29 |
| Read for the EU sales list switch, invoice wording and the EUR 10,000 limit: NAV, information booklet 29 (EU transactions, 2026) | https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2026/29_Az_altalanos_szabalyok_szerint_adozo_afaalanyok_kozossegi_ugyletei_2026.01.26 | 2026-12-29 |
| Read for the 5% rate on firewood from 15 September 2026: NAV, tax question 2026/6 | https://nav.gov.hu/print/ado/adozasi_kerdes/2026_6._Adozasi_kerdes_-_A_tuzifa_ertekesitese_5_-os_adomertekerol | 2026-12-29 |
| Read for Central bank base rate (sets late interest): NAV, central bank base rate notice (5.50% from 26 August 2026) | https://nav.gov.hu/ugyfeliranytu/jegybank | 2026-12-29 |
| Read for the penalty on invoice data reports: NAV, guideline 3006/2018 on fines (point 56) | https://nav.gov.hu/pfile/file?path=%2Fszabalyzok%2Futmutatok%2F3006-2018%2F3006-2018_20250930_e.pdf1 | 2026-12-29 |
| Read for the limits for 2026, 2027 and 2028: Act LXXXIV of 2025 (14.-19. §, 35. §) | https://njt.jog.gov.hu/jogszabaly/2025-84-00-00.0 | 2026-12-29 |
| Read for nothing to file when already exempt on 31 December 2026: NAV, notice on the 2027 limit (1 December 2026) | https://nav.gov.hu/ado/afa/2027-tol_emelkedik_az_alanyi_adomentesseg_ertekhatara | 2026-12-29 |
| Read for compulsory eÁfa from July 2027 and January 2028: NAV, notice of 14 December 2026 | https://nav.gov.hu/ado/eafa/informaciok/ket-lepesben-valik-kotelezove-az-eafa-rendszer-hasznalata | 2026-12-29 |
| Read for the changes from 1 January 2027: Act LXXX of 2026 (20.-36. §, 122. §, 128. §), Magyar Közlöny 2026/183 | https://magyarkozlony.hu/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes | 2026-12-29 |

Not yet confirmed: the full Annex 3 list of 5% items is summarised, not reproduced.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-29. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `hu-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/hu-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
