---
name: id-withholding
description: "Calculate Indonesian withholding tax on 2026 payments to resident businesses, permanent establishments and non-residents. Use for PPh 23, PPh 26, PPh 4(2) final, potong pajak, royalties, interest, dividends, equipment hire, property rent and construction. Separate PPN from the invoice, check NPWP status and contractor certificates, test P3B relief with Form DGT and calculate cash payable. Identify the correct Coretax bukti potong (Bupot), payment deadline and SPT Masa PPh Unifikasi return. Route personal work and services to SPT Masa PPh 21/26."
jurisdiction: ID
category: cross-border
tax_year: 2026
tax_year_notes: "Calendar year 2026; incorporates UU HPP (UU 7/2021), PMK 131/2024 (effective 11% non-luxury PPN), PMK 81/2024 (Coretax deadlines and filing), and PMK 112/2025 (6-part single Form DGT)."
last_updated: 2026-12-12
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "RILIA PUTRI"
reviewed_on: 2026-11-03
tier: 1
domain: cross-border
version: "2.0"
type: computation
---

# Indonesia withholding tax for 2026

## Scope

For each payment by an Indonesian business from 1 January to 31 December 2026, identify who must account for income tax (PPh). Calculate the base in rupiah (IDR), tax withheld and cash due to the payee. Record whether the tax is final or creditable, the withholding slip, the tax period and the payment and filing dates.

Use this method for resident suppliers, landlords, investors, Indonesian permanent establishments (bentuk usaha tetap, BUT) and foreign recipients. Check the specific final tax and sector rules before using the general PPh 23 or PPh 26 rates. A self-payment by the recipient leaves the payer's cash payment intact.

## Ask the client first

1. Who pays, in what capacity and through which establishment? Confirm the payer's tax number (NPWP), legal form and any appointment as a withholding agent.
2. Who earns the income? Obtain residence, entity or individual status, NPWP or applicable national identity number (NIK), foreign tax identity and any connection to an Indonesian BUT.
3. What does the contract supply? Obtain the invoice, licence rights, lease terms, separately priced items, reimbursement evidence and any construction certificate.
4. What amount is payable, in which currency and on what terms? Check whether the supplier charges VAT (PPN), whether the price includes it and who bears PPh. Establish when payment was due, made available and made.
5. What changes the domestic treatment? Check any exemption or small business certificate, dividend resolution and investment records, bond terms or founder share status.
6. For treaty relief, which tax treaty (P3B) and article apply? Obtain residence evidence, Form DGT or its receipt, beneficial ownership information and the facts about activities in Indonesia.

## The method, step by step

### 1. Identify the payer, recipient and period under [UU PPh arts. 23 and 26](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf)

For PPh 23, check whether the payer is a government body, resident entity, event organiser, BUT, other foreign company representative or designated resident individual. For rent, [PER-11/PJ/2025 art. 16](https://jdih.kemenkeu.go.id/api/download/a94edee5-e585-4eeb-b9e7-a76f616c92fb/PER-11_PJ_2025.pdf) also designates resident individuals in independent practice or business who keep books. Check the payer rules for each other article separately. PPh 26 can also apply to a resident individual payer.

For PPh 23(1) and 26(1), use the earliest date the income is paid, made available for payment or falls due. Establish this from the contract, resolution and payment records. An invoice date alone does not decide the period. For foreign currency, document the applicable Ministry of Finance (KMK) tax exchange rate at the tax point and convert the gross amount to IDR.

Check final PPh 4(2) first for an individual running a construction business (Step 5). It takes precedence over the general PPh 21 rule for personal services. Route other employment and personal service fees to the individual rules. For a foreign enterprise, establish whether the income belongs to its Indonesian BUT. Apply the relevant resident or final regime to income attributable to the BUT. Review head office receipts connected to the BUT under arts. 5 and 26(5) before treating a payment as final.

### 2. Recover the fee before PPN under [PMK 131/2024 arts. 2–4 and 6](https://jdih.kemenkeu.go.id/api/download/f128868e-3cf6-4596-8407-c34eeca0e7be/2024pmkeuangan131.pdf)

For ordinary taxable non-luxury goods (BKP) and services (JKP), the rule effective 1 January 2025 charges 12% on a VAT base (DPP) of 11/12 of the price. This gives **11% effective PPN**. For a wholly taxable invoice at that rate, use the following calculation.

- Fee before PPN = VAT-inclusive total ÷ **1.11**.
- PPN = invoice total less the fee, cross-checked as fee × 12% × 11/12.
- Start PPh 23 or final PPh 4(2) on the full fee before PPN. The 11/12 adjustment belongs only to the VAT calculation.

If PPN is itemised, reconcile it to the tax invoice. If no PPN was charged, use the fee as billed. Separate mixed supplies first. Luxury BKP subject to PPnBM generally carry 12% PPN on the full selling price or import value in 2026. Check any separate statutory VAT base, fixed amount, exemption or facility before reversing PPN.

For other services under [PMK 141/PMK.03/2015 art. 1(3)–(5)](https://jdih.kemenkeu.go.id/api/download/fulltext/2015/141~PMK.03~2015Per.pdf), catering uses the entire charge excluding PPN. For other listed services, exclude only qualifying amounts supported by the prescribed evidence. Match outsourced wages to the employment contract and payroll list, materials to purchase invoices, third-party payments through the supplier to invoices and a written agreement, and reimbursements to third-party invoices or proof of payment. Keep unsupported amounts in the base.

### 3. Check domestic dividends before applying [UU PPh arts. 4(3)(f)(1), 17(2c)–(2d) and 23(4)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf)

For an Indonesian dividend declared by a shareholders' meeting, an equivalent mechanism or a valid interim distribution, the company pays the resident shareholder without withholding. [PP 55/2022 art. 9(2)](https://www.pajak.go.id/id/peraturan/XD3LYwn1km-55-tahun-2022) distinguishes the recipients.

- **Resident corporate shareholder.** The domestic dividend is 100% exempt regardless of the stake. There is no minimum shareholding or reinvestment test.
- **Resident individual (orang pribadi, OP).** Exempt the portion invested in a qualifying Indonesian investment by the end of the third month after the receipt year. Maintain it for at least 3 tax years counting the receipt year. Switch only into another permitted investment. File the investment realisation report electronically through the taxpayer portal by the end of the third month after each year through the third tax year. Keep the investment and annual return records together. See [PP 55/2022 arts. 10–11](https://www.pajak.go.id/id/peraturan/XD3LYwn1km-55-tahun-2022) and [PMK 81/2024 arts. 370 and 374](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf).
- **Uninvested or non-qualifying portion.** The OP owes **10% final tax** on this portion from receipt or acquisition. Article 17(2c) sets the final rate ceiling. [PP 9/2021 art. 10](https://jdih.kemenkeu.go.id/api/download/7ea693a8-4168-4919-b21c-c0db049b369e/9TAHUN2021PP.pdf) preserves the compatible rate rule in PP 19/2009 art. 1. The OP self-pays by the **15th of the following month** and reports the payment in **SPT Masa PPh Unifikasi** under [PMK 81/2024 arts. 372–373](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf). If the exemption fails later, revisit the original period and check interest.

### 4. Apply the [PPh 23 rules for residents and BUTs](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf)

| Income in 2026 | Creditable PPh 23 on gross income | Authority |
|---|---|---|
| Equipment hire and other use of property outside a final regime | 2% | [UU PPh art. 23(1)(c)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) |
| Technical, management and consulting fees outside personal services and final tax | 2% | [UU PPh art. 23(1)(c)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) |
| Listed other services including accounting, legal work, design, cleaning, catering and freight forwarding | 2% excluding PPN, subject to the documented exclusions above | [PMK 141/PMK.03/2015 art. 1(1)–(6)](https://jdih.kemenkeu.go.id/api/download/fulltext/2015/141~PMK.03~2015Per.pdf) |
| Non-exempt dividends still within the article and ordinary non-bank interest | 15% | [UU PPh art. 23(1)(a) and (4)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) |
| Royalties excluding PPN | 15% of gross. For a resident individual using NPPN, apply 15% to 40% of gross (6% effective) | [DJP Press Release SP-11/2023](https://www.pajak.go.id/id/siaran-pers/djp-permudah-administrasi-penerima-royalti) |
| Non-lottery competition or activity prizes and awards paid to resident entities or BUTs | 15% | [UU PPh art. 23(1)(a)(4)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) |
| Recipient has no NPWP and the NIK exception below does not apply | Increase the applicable rate by 100% | [UU PPh art. 23(1a)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) |

**Royalties.** [DJP Press Release SP-11/2023](https://www.pajak.go.id/id/siaran-pers/djp-permudah-administrasi-penerima-royalti) describes individuals using the net income calculation norms (NPPN) as those in business or independent practice with annual gross turnover below IDR 4.8 billion. **Payer check.** Obtain the individual’s NPPN notification receipt (BPS) before withholding. **Example.** On IDR 100,000,000 excluding PPN, withhold IDR 100,000,000 × 40% × 15% = **IDR 6,000,000** with timely evidence or IDR 15,000,000 at the ordinary rate.

**Prizes and awards.** Withhold **PPh 21** on non-lottery competition or activity prizes and awards paid to a resident individual, even outside employment. See [PMK 168/2023 arts. 3(3), 5(f) and 16(4)](https://jdih.kemenkeu.go.id/api/download/e60a82e0-b218-40f5-9d18-b924aa1e11ce/2023pmkeuangan168.pdf).

Match the actual service to one of the 62 entries in art. 1(6)(a)–(bj) of PMK 141/PMK.03/2015. Legal services are in item (d). The residual item (bj) concerns services charged to a national or regional government budget.

**NPWP and NIK.** A missing NPWP on the invoice alone does not justify doubling. Use the ordinary rate if the slip records a resident individual's NIK administered by Dukcapil and integrated with DJP, even if the individual has yet to activate it as an NPWP. See [PER-11/PJ/2025 arts. 18(2)(e) and 21(1)](https://jdih.kemenkeu.go.id/api/download/a94edee5-e585-4eeb-b9e7-a76f616c92fb/PER-11_PJ_2025.pdf) and [DJP PENG-6/PJ.09/2024 points 2 and 7–8](https://pajak.go.id/id/pengumuman/penggunaan-nomor-pokok-wajib-pajak-pada-sistem-administrasi-perpajakan). Only if the recipient lacks both an NPWP and a qualifying NIK does PPh 23 double from 2% to **4%** or from 15% to **30%**.

Exclude payments to banks, finance leases with a purchase option, the domestic dividends above, qualifying partnership profit shares, cooperative surplus distributed to members and qualifying financing intermediaries under [art. 23(4)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf). Check separately for final tax and any valid exemption certificate. If withholding is nil, check the BPPU and Unifikasi reporting rules under Filing and payment.

### 5. Select the [final PPh 4(2) regime](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf)

For land or building rent, include related service, maintenance, security and facility charges even under separate agreements. Use the amounts paid or recognised as owed, excluding PPN. The tenant withholds if it is a withholding agent. Otherwise the landlord pays. Lodging with accommodation services falls outside this rental rule. See [PP 34/2017 arts. 2–4](https://www.pajak.go.id/id/peraturan/09lJ2gzlqL-34-tahun-2017).

For construction, identify execution, integrated work or consultancy from the contract. Final PPh 4(2) covers qualifying individual construction businesses. To select the rate, check the individual contractor's competency certificate (SKK) or the business certificate (SBU) and its qualification and coverage.

Under [PP 51/2008 art. 5(1)–(3)](https://www.pajak.go.id/id/peraturan/We1ozeM3rQ-51-tahun-2008), apply the rate to each construction payment excluding PPN. A customer who is a withholding agent deducts final PPh at payment. Otherwise the contractor self-pays on each amount received excluding PPN. Keep unrelated work separate.

| Payment in 2026 | Final rate and base | Authority |
|---|---|---|
| Land or building rent | 10% of gross rent including related charges | [PP 34/2017 art. 4(1)–(2)](https://www.pajak.go.id/id/peraturan/09lJ2gzlqL-34-tahun-2017) |
| Construction execution by a small SBU holder or an individual with SKK | 1.75% of payment | [PP 9/2022 art. 3(1)(a)](https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022) |
| Construction execution without the required SBU or SKK | 4% of payment | [PP 9/2022 art. 3(1)(b)](https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022) |
| Other certified execution, including medium and large businesses | 2.65% of payment | [PP 9/2022 art. 3(1)(c)](https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022) |
| Integrated construction with SBU | 2.65% of payment | [PP 9/2022 art. 3(1)(d)](https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022) |
| Integrated construction without SBU | 4% of payment | [PP 9/2022 art. 3(1)(e)](https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022) |
| Construction consultancy with SBU or individual SKK | 3.5% of payment | [PP 9/2022 art. 3(1)(f)](https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022) |
| Construction consultancy without the required SBU or SKK | 6% of payment | [PP 9/2022 art. 3(1)(g)](https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022) |
| Ordinary deposit or savings interest and Bank Indonesia certificate (SBI) discounts | 20% of gross interest or discount, subject to the exceptions below | [PP 131/2000 arts. 1–4](https://www.pajak.go.id/id/peraturan/DVd7aYa3OM-131-tahun-2000) |
| Qualifying bond interest of a resident or BUT, including government bonds | 10% of the coupon or discount base, subject to the holder exceptions below | [PP 91/2021 arts. 1–4](https://www.pajak.go.id/en/regulations/AMdwxzrl8z-91-tahun-2021) |
| Lottery prize in cash or in kind | Organiser withholds 25% of gross cash or market value | [PP 132/2000 arts. 1–3](https://www.pajak.go.id/id/peraturan/j2lWaRo1am-132-tahun-2000) |
| Share sale on the Indonesia Stock Exchange (IDX) | Exchange collects 0.1% of gross sale proceeds | [PP 41/1994 arts. 1–2](https://www.pajak.go.id/en/regulations/x6d2K0Dlze-41-tahun-1994) as amended by [PP 14/1997 art. I](https://www.pajak.go.id/en/regulations/oyl6e8adm6-14-tahun-1997) |
| Founder shares under the additional final tax option for a new listing | Additional 0.5% of founder share value at the IPO price, once | [PP 14/1997 art. I, inserting arts. 1A, 2A and 3A](https://www.pajak.go.id/en/regulations/oyl6e8adm6-14-tahun-1997) |

**Deposits.** The bank normally withholds. Under [PP 131/2000 art. 3](https://www.pajak.go.id/id/peraturan/DVd7aYa3OM-131-tahun-2000), check the exemption for an unsplit balance of at most IDR 7,500,000, domestic banks and Indonesian branches of foreign banks, qualifying pension funds and designated housing savings. Check treaty entitlement for foreign depositors and refer special deposit schemes before using the ordinary rate.

**Bonds.** For debt securities with a term exceeding 12 months, use gross coupon interest for the holding period. Discount is the positive excess of the sale price or face value over cost, excluding accrued interest for a coupon bond. Under [PP 91/2021 arts. 2–4](https://www.pajak.go.id/en/regulations/AMdwxzrl8z-91-tahun-2021), a loss on sale of a coupon bond may offset running interest. Qualifying pension funds and banks fall outside this final regime. Banks use ordinary taxation. Check whether the issuer, custodian, intermediary or buyer withholds, or the holder must self-pay for government bonds administered through the specified central bank settlement system.

### 6. Test [PPh 26](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) and [P3B relief](https://jdih.kemenkeu.go.id/api/download/8830a44a-12f5-4717-84c0-fed0e6239bdf/2025pmkeuangan112.pdf)

| Non-resident income in 2026 | Domestic treatment before treaty relief | Authority |
|---|---|---|
| Dividends, ordinary interest including premiums, discounts and guarantee fees, royalties, rent, service or activity fees, prizes, pensions, periodic payments, swap premiums, other hedges and debt forgiveness gains | Generally final at 20% of gross for a non-resident outside a BUT, subject to special rules | [UU PPh art. 26(1) and (5)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) |
| Qualifying bond interest of a non-resident other than a BUT | 10% of coupon interest for the holding period or the qualifying discount, subject to the applicable P3B | [PP 9/2021 art. 3(3)–(7)](https://jdih.kemenkeu.go.id/api/download/7ea693a8-4168-4919-b21c-c0db049b369e/9TAHUN2021PP.pdf) |
| Branch profits tax on an Indonesian BUT | 20% of taxable income after income tax unless qualifying reinvestment in Indonesia or treaty relief applies | [UU PPh art. 26(4)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf) |

Calculate branch profits tax separately from invoice withholding. The tax attaches to after-tax profits even if the branch has yet to remit them. Check the exceptions to finality for income connected with a BUT and for a later change to resident or BUT status under art. 26(5).

**Software and SaaS.** Start with the rights and activities in the agreement. Identify any grant to reproduce, modify, distribute or exploit intellectual property, hosted access, support and implementation. Test royalties under art. 26(1)(c) and services under art. 26(1)(d). Then read the relevant P3B definition of royalties, any separate services article and the business profits and permanent establishment articles. If the business profits article reserves taxation to the residence state absent an Indonesian permanent establishment, establish whether one exists and what income belongs to it. A subscription label alone cannot settle the classification.

**Treaty evidence.** Use the **6-part Form DGT** under [PMK 112/2025 arts. 8–15, 28–29 and annex](https://jdih.kemenkeu.go.id/api/download/8830a44a-12f5-4717-84c0-fed0e6239bdf/2025pmkeuangan112.pdf). Under art. 29, the regulation took effect on 31 December 2025. A [PER-25/PJ/2018 Form DGT](https://www.pajak.go.id/id/peraturan/G61yn7kdRD-per-25-pj-2018) issued before that date remains valid through its stated period under [DJP PENG-2/PJ.09/2026 point 2](https://pajak.go.id/id/pengumuman/pelaksanaan-peraturan-menteri-keuangan-nomor-112-tahun-2025-tentang-tata-cara-penerapan).

1. Verify treaty residence and the relevant article, income category, ownership conditions, beneficial ownership where required and entitlement to relief. Apply the Principal Purpose Test in art. 28 where applicable. Examine whether a principal purpose of the arrangement was to obtain the treaty benefit.
2. Check Part I (recipient) and Part II (residence certification). Banks and pension funds complete Part III on the first page. For other recipients using the new 6-part Form DGT under PMK 112/2025, check Part IV (individuals) or Part V (entities), then the recipient declaration in Part VI. For other recipients using a grandfathered [7-part Form DGT under PER-25/PJ/2018](https://www.pajak.go.id/id/peraturan/G61yn7kdRD-per-25-pj-2018) issued before PMK 112/2025 was promulgated and valid through its stated period (DJP PENG-2/PJ.09/2026 point 2), check Part IV (individuals) or Parts V and VI (entities), including the Part VI beneficial ownership section where applicable to dividends, interest or royalties. Then check the recipient declaration in Part VII. Check the signatures and the stated period (maximum 12 months). It must cover the **withholding tax point in Step 1**, the earliest date the income is paid, made available for payment or falls due. The cash payment date alone is insufficient.
3. An English certificate of domicile (CoD) can replace Part II certification. It must identify the recipient, issue date and competent official with signature or equivalent. Use its stated period or, if absent, only the month of issue. Check the separate evidence route for governments, central banks and other specified institutions in arts. 12–13.
4. Match the form to the underlying records, enter its details and upload it through the taxpayer portal. Give the receipt to the recipient. For each later withholding tax point, verify coverage, match the receipt to the uploaded form and recheck eligibility.
5. Apply the substantiated treaty result. If the required evidence or substantive conditions fail, use the applicable domestic rate. Issue a slip and report even when the treaty eliminates withholding. Review any excess through the refund procedure in art. 15.

### 7. Calculate the deduction and cash payment

For a gross contract, multiply the eligible base by the applicable rate. Keep self-paid taxes separate.

- If the supplier receives the PPN, deduct only the withheld PPh from the VAT-inclusive invoice.
- If a designated buyer (Pemungut PPN) collects and remits PPN directly under [UU PPN art. 16A(1)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf), deduct that PPN as well. With the Case 1 figures, the firm would receive IDR 55,500,000 less IDR 5,500,000 PPN less IDR 1,000,000 PPh 23 = **IDR 49,000,000**.

If the contract guarantees a net fee and the payer bears a proportional tax on the entire grossed-up fee, divide the guaranteed fee before PPN by one minus the rate expressed as a decimal. Reconcile the resulting gross amount to the tax invoice before paying.

## Boundary and exception table

| Transaction in 2026 | Action | Authority |
|---|---|---|
| Domestic shipping company carrying passengers or goods between Indonesian ports or between an Indonesian and a foreign port in either direction | Final PPh 15 is 1.2% of qualifying gross transport revenue. Check separately whether the payer withholds on hire or charter payments or the carrier self-pays | [KMK 416/KMK.04/1996 arts. 1–2](https://www.pajak.go.id/en/regulations/4N3QO8xdgK-416-kmk-04-1996) |
| Foreign shipping company or airline carrying passengers or goods loaded in Indonesia for domestic or overseas destinations | Final PPh 15 is 2.64% of qualifying gross revenue. Check Indonesian BUT status, treaty relief and whether the charterer withholds or the carrier self-pays separately | [KMK 417/KMK.04/1996 arts. 1–2](https://www.pajak.go.id/en/regulations/0m3D6BBdMK-417-kmk-04-1996) |
| Individual paid for work, services or activities | Apply final PPh 4(2) first for a qualifying construction business (Step 5). Otherwise report resident PPh 21 or applicable non-resident PPh 26 on SPT Masa PPh 21/26 | [PMK 81/2024 art. 171(2)](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf) |
| Founder declines the additional final tax option | Check ordinary income tax on the founder's sale. Keep off-exchange sales outside the IDX calculation | [PP 14/1997 art. I, inserting art. 3A](https://www.pajak.go.id/en/regulations/oyl6e8adm6-14-tahun-1997) |

## Worked cases

### Case 1. Legal advice and office rent

An Indonesian company receives a **VAT-inclusive invoice of IDR 55,500,000** from a resident legal advisory firm with an NPWP. Both the firm and the office landlord charge ordinary PPN. The company is a withholding agent and pays the PPN to the suppliers.

Divide IDR 55,500,000 by 1.11 to recover the IDR 50,000,000 fee. PPN is IDR 5,500,000 (12% × 11/12 of the fee). Under PMK 141/PMK.03/2015 art. 1(6)(d), PPh 23 at 2% is IDR 1,000,000. Pay the firm **IDR 54,500,000**. For comparison, if the same taxable fee were due to a vendor without an NPWP, the 4% deduction would be IDR 2,000,000.

The separate office lease costs IDR 100,000,000 excluding PPN. Add IDR 11,000,000 PPN at the effective 11% rate. Withhold IDR 10,000,000 final PPh 4(2) at 10% under PP 34/2017 art. 4. Pay the landlord **IDR 101,000,000**. The firm can credit its PPh 23. The landlord records final tax.

```oa-check
name: Recover the legal fee and compare the separate office lease
inputs:
  invoice: 55500000
  rent: 100000000
steps:
  - fee: invoice / 1.11
  - ppn: fee * 0.12 * 11 / 12
  - pph23: fee * 0.02
  - cash_to_firm: invoice - pph23
  - no_npwp: fee * 0.02 * 2
  - rent_ppn: rent * 0.12 * 11 / 12
  - rent_tax: rent * 0.10
  - cash_to_landlord: rent + rent_ppn - rent_tax
expected:
  fee: 50000000
  ppn: 5500000
  pph23: 1000000
  cash_to_firm: 54500000
  no_npwp: 2000000
  rent_ppn: 11000000
  rent_tax: 10000000
  cash_to_landlord: 101000000
```

### Case 2. Treaty evidence and contractor certification

An Indonesian company owes a foreign company **IDR 200,000,000** gross for a royalty. The recipient has no Indonesian BUT and needs Form DGT to claim relief. The same domestic calculation applies to a covered service fee under art. 26(1)(d). Classify a service separately before applying any treaty.

- Without valid Form DGT evidence, withhold 20% under PPh 26, or IDR 40,000,000. Remit **IDR 160,000,000**.
- Assume the applicable royalty article permits 10% and eligibility is established with a valid 6-part Form DGT under PMK 112/2025. Withhold IDR 20,000,000 and remit **IDR 180,000,000**. The withholding saving is IDR 20,000,000. The treaty rate is illustrative only.

For a separate domestic construction execution payment of IDR 500,000,000 excluding PPN, a small SBU holder or an individual with SKK incurs 1.75% final tax, or **IDR 8,750,000**. A medium or large certified contractor incurs 2.65%, or **IDR 13,250,000**. Without the required certificate, the tax is 4%, or **IDR 20,000,000**. Apply only the result matching the contractor under PP 9/2022 art. 3(1).

```oa-check
name: Compare royalty withholding and construction execution certificates
inputs:
  gross_royalty: 200000000
  assumed_treaty_rate: 0.10
  works: 500000000
steps:
  - statutory: gross_royalty * 0.20
  - net_statutory: gross_royalty - statutory
  - treaty: gross_royalty * assumed_treaty_rate
  - net_treaty: gross_royalty - treaty
  - saving: statutory - treaty
  - small_or_skk: works * 0.0175
  - medium_or_large: works * 0.0265
  - uncertified: works * 0.04
expected:
  statutory: 40000000
  net_statutory: 160000000
  treaty: 20000000
  net_treaty: 180000000
  saving: 20000000
  small_or_skk: 8750000
  medium_or_large: 13250000
  uncertified: 20000000
```

## When to refuse or refer

- Pause the affected calculation if payer capacity, residence, tax point, exchange rate, PPN treatment, contract split or certificate status cannot be established. Request the missing document and show conditional outcomes only.
- Refer disputed software rights, treaty eligibility, beneficial ownership, permanent establishment attribution, branch reinvestment and mixed construction contracts to a qualified Indonesian tax consultant (Konsultan Pajak).
- Use `id-payroll-pph21` for payroll, `id-pph-final-umkm` for the small business turnover regime and `indonesia-vat` for VAT on imported services or digital supplies. Check withholding duties under a turnover certificate before using PPh 23.
- Refer import collections, other PPh 22 transactions, extractive industries, crypto and platform-specific rules for separate assessment. For a land or building sale, obtain advice from a land deed official (PPAT) or Konsultan Pajak before signing. The rental calculation does not cover a transfer.

## Filing and payment

### Choose the Coretax return

[PMK 81/2024 arts. 162(1)(a)(1) and 171(1)–(2)](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf) require separate returns. Classify the income before selecting the return.

- **SPT Masa PPh 21/26** covers PPh 21 and PPh 26 on an individual's employment, services or activities.
- **SPT Masa PPh Unifikasi** covers PPh 4(2), 15, 22, 23 and other PPh 26, including payments to non-individuals and passive income outside the individual work rules. Include reportable self-payments. Under art. 171(8), no Unifikasi return is required for a period with neither a transaction requiring a slip nor a required self-payment. A treaty result of nil can still require a slip.

**Domestic nil withholding.** Under [PER-11/PJ/2025 arts. 15(1), 18(1)(a) and 20(2)(a)](https://jdih.kemenkeu.go.id/api/download/a94edee5-e585-4eeb-b9e7-a76f616c92fb/PER-11_PJ_2025.pdf), issue a **BPPU** to the resident or BUT and report it in **SPT Masa PPh Unifikasi** even when tax is nil because of an exemption certificate (SKB), a statutory withholding exemption, a qualifying goods purchase by a Surat Keterangan holder, an eligible individual UMKM supplier's turnover statement in place of that certificate or a 0% rate. Do not treat these periods as empty.

### Issue, pay and file

1. In Coretax DJP, open eBupot for the correct taxpayer and period. For standard Unifikasi slips use **BPPU** for residents and BUTs or **BPNR** for non-residents. Check whether an equivalent document applies, for example for specified bank interest or exchange transactions. Enter the tax identities, object code, invoice or contract reference, tax base, rate, relief and tax. Record the treaty evidence where relevant. Sign electronically, give the bukti potong to the recipient and retain its number. See [PER-11/PJ/2025 arts. 14–21](https://jdih.kemenkeu.go.id/api/download/a94edee5-e585-4eeb-b9e7-a76f616c92fb/PER-11_PJ_2025.pdf).
2. **Pay by the 15th of the following month.** The ordinary monthly rule covers PPh 4(2), 15, 21, 22, 23, 25 and 26. Check the exceptions for import collections and additional founder tax. Confirm the account and payment codes (KAP/KJS), generate the billing code, pay through an authorised channel and retain the payment receipt and NTPN. See [PMK 81/2024 arts. 94(2)–(3), 100–101](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf).
3. **File by the 20th of the following month.** Reconcile the Unifikasi main form with DAFTAR-I for standard slips, DAFTAR-II for self-payments or aggregate deposits and LAMPIRAN-I for equivalent documents. Match deposits to the liability, sign, submit and save the electronic receipt. The OP's taxable domestic dividend belongs with self-payments. See [PER-11/PJ/2025 arts. 22–23](https://jdih.kemenkeu.go.id/api/download/a94edee5-e585-4eeb-b9e7-a76f616c92fb/PER-11_PJ_2025.pdf) and [PMK 81/2024 arts. 171 and 373](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf).
4. Move each deadline independently to the next working day if it falls on a Saturday, Sunday, national holiday, designated election holiday or national collective leave day under [PMK 81/2024 arts. 100 and 173](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf).

### Corrections and late compliance

Apply [PER-12/PJ/2026 arts. I–II](https://www.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026) from **1 October 2026**, including its transition for corrections filed from that date for periods starting in January 2025. The withholding agent may appoint officers or employees through the portal to sign slips. Check the amended equivalent-document and return correction rules.

Correct an erroneous slip, cancel one for a cancelled transaction or add an omitted slip. Check the audit, open preliminary examination, objection and refund restrictions before proceeding. Reconcile tax already paid and any applicable refund decisions, settle the shortfall and amend the affected return. Give the recipient the corrected record. See [PER-11/PJ/2025 arts. 24–25](https://jdih.kemenkeu.go.id/api/download/a94edee5-e585-4eeb-b9e7-a76f616c92fb/PER-11_PJ_2025.pdf) as amended.

Under [UU KUP arts. 7(1)–(2) and 9(2a)–(2c)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf), late filing generally costs **IDR 100,000 per late monthly PPh return**. The separate monthly PPN return carries **IDR 500,000**. Check statutory exceptions. For late monthly payment, multiply the unpaid amount by the applicable monthly KMK interest rate at the start of the penalty period and by the number of months from expiry of the due date to payment. Count a part month as a full month, capped at 24 months. The monthly rate varies with the benchmark plus 5 percentage points divided by 12. Check arts. 8 and 13 separately for an amendment or assessment.

## Completion checklist

- [ ] Record payer authority, recipient status, period, contract, exchange rate and any exemption, treaty or certification evidence.
- [ ] Tie gross charges, PPN, withholding base, rate, PPh and net cash to the invoice and ledger. Separate supplier deductions from self-payments.
- [ ] Match the slip or equivalent document to the correct monthly return, payment and filing receipts. Track any correction or investment report still due.
- [ ] At year end, reconcile monthly records to the ledger. Use PPh 23 slips for the recipient's annual credit under [UU PPh art. 28(1)(c)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf). Keep final taxes outside ordinary tax credits.

## Sources

| Source | URL | Read on |
|---|---|---|
| Consolidated UU PPh arts. 4–5, 17, 23, 26 and 28, UU KUP arts. 7–9 and 13 and UU PPN art. 16A, including UU HPP No. 7/2021 amendments. Prizes and awards under art. 23(1)(a)(4), tax base, credits, exemptions, penalties and PPN collectors | https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf | 2026-12-12 |
| PMK 131/2024 arts. 2–4 and 6. PPN bases, special rules and commencement | https://jdih.kemenkeu.go.id/api/download/f128868e-3cf6-4596-8407-c34eeca0e7be/2024pmkeuangan131.pdf | 2026-12-12 |
| PMK 81/2024 arts. 94, 100–101, 162, 171, 173 and 370–374. Payments, returns and dividend reporting | https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf | 2026-12-12 |
| PER-11/PJ/2025 arts. 14–25. Payers, slip identities, nil withholding, Unifikasi schedules and corrections | https://jdih.kemenkeu.go.id/api/download/a94edee5-e585-4eeb-b9e7-a76f616c92fb/PER-11_PJ_2025.pdf | 2026-12-12 |
| DJP PENG-6/PJ.09/2024 points 2 and 7–8. Integrated NIK and ordinary withholding rates before activation | https://pajak.go.id/id/pengumuman/penggunaan-nomor-pokok-wajib-pajak-pada-sistem-administrasi-perpajakan | 2026-12-12 |
| PER-12/PJ/2026 arts. I–II. Amendments to arts. 17, 19 and 25, commencement and transition | https://www.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026 | 2026-12-12 |
| PMK 141/PMK.03/2015 art. 1 and annex. Other services, gross amounts and evidence | https://jdih.kemenkeu.go.id/api/download/fulltext/2015/141~PMK.03~2015Per.pdf | 2026-12-12 |
| DJP Press Release SP-11/2023, 21 March 2023. NPPN turnover threshold, royalty base excluding PPN and effective PPh 23 rate | https://www.pajak.go.id/id/siaran-pers/djp-permudah-administrasi-penerima-royalti | 2026-12-12 |
| PMK 168/2023 arts. 3(3), 5(f) and 16(4). PPh 21 on individual participants' prizes and awards | https://jdih.kemenkeu.go.id/api/download/e60a82e0-b218-40f5-9d18-b924aa1e11ce/2023pmkeuangan168.pdf | 2026-12-12 |
| PMK 112/2025 arts. 2, 8–15, 18, 28–29 and annex. Form DGT, treaty eligibility, relief and refunds | https://jdih.kemenkeu.go.id/api/download/8830a44a-12f5-4717-84c0-fed0e6239bdf/2025pmkeuangan112.pdf | 2026-12-12 |
| DJP PENG-2/PJ.09/2026 point 2. Continuing validity of earlier Forms DGT | https://pajak.go.id/id/pengumuman/pelaksanaan-peraturan-menteri-keuangan-nomor-112-tahun-2025-tentang-tata-cara-penerapan | 2026-12-12 |
| PER-25/PJ/2018 arts. 4 and 13–14. Historical consolidation of the residence form | https://www.pajak.go.id/id/peraturan/G61yn7kdRD-per-25-pj-2018 | 2026-12-12 |
| PP 55/2022 arts. 9–11. Domestic dividends, eligible investments and holding period | https://www.pajak.go.id/id/peraturan/XD3LYwn1km-55-tahun-2022 | 2026-12-12 |
| PP 91/2021 arts. 1–4. Resident and BUT bond interest, discounts and exclusions | https://www.pajak.go.id/en/regulations/AMdwxzrl8z-91-tahun-2021 | 2026-12-12 |
| PP 9/2021 arts. 3 and 10. Non-resident bond interest and continuing dividend rules | https://jdih.kemenkeu.go.id/api/download/7ea693a8-4168-4919-b21c-c0db049b369e/9TAHUN2021PP.pdf | 2026-12-12 |
| PP 34/2017 arts. 2–4. Land and building rent, tenant obligations and associated charges | https://www.pajak.go.id/id/peraturan/09lJ2gzlqL-34-tahun-2017 | 2026-12-12 |
| PP 51/2008 art. 5. Construction payments excluding PPN, withholding at payment and contractor self-payment | https://www.pajak.go.id/id/peraturan/We1ozeM3rQ-51-tahun-2008 | 2026-12-12 |
| PP 9/2022 art. I amending PP 51/2008 arts. 2–3 and 7. Construction classifications and rates | https://www.pajak.go.id/id/peraturan/XD3LBXrdkm-9-tahun-2022 | 2026-12-12 |
| PP 131/2000 arts. 1–4. Ordinary deposits, savings, SBI discounts and exemptions | https://www.pajak.go.id/id/peraturan/DVd7aYa3OM-131-tahun-2000 | 2026-12-12 |
| PP 132/2000 arts. 1–3 and explanatory notes. Lottery prizes and valuation | https://www.pajak.go.id/id/peraturan/j2lWaRo1am-132-tahun-2000 | 2026-12-12 |
| PP 41/1994 arts. 1–2. Exchange sales and collection mechanism | https://www.pajak.go.id/en/regulations/x6d2K0Dlze-41-tahun-1994 | 2026-12-12 |
| PP 14/1997 art. I amending art. 1 and inserting arts. 1A, 2A and 3A. Share sales and founder election | https://www.pajak.go.id/en/regulations/oyl6e8adm6-14-tahun-1997 | 2026-12-12 |
| KMK 416/KMK.04/1996 arts. 1–2. Domestic shipping routes and gross receipts | https://www.pajak.go.id/en/regulations/4N3QO8xdgK-416-kmk-04-1996 | 2026-12-12 |
| KMK 417/KMK.04/1996 arts. 1–2. Foreign shipping and aviation routes and gross receipts | https://www.pajak.go.id/en/regulations/0m3D6BBdMK-417-kmk-04-1996 | 2026-12-12 |

Not yet confirmed: Specific bilateral P3B treaty rate schedules, SaaS versus royalty or business profits characterisation under particular treaties and live Coretax KAP/KJS and tax object codes. Refer disputed SaaS characterisations to a qualified Indonesian tax consultant (Konsultan Pajak). Verify the applicable exchange rate, monthly interest rate and any special deposit, land transfer, off-exchange share, venture capital, crypto or platform regime separately before calculating.
