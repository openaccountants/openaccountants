---
name: mexico-einvoice
description: "Use this skill whenever asked about Mexico e-invoicing, CFDI (Comprobante Fiscal Digital por Internet), SAT (Servicio de Administración Tributaria), PAC (Proveedor Autorizado de Certificación), timbrado (digital stamping), Anexo 20, CFDI version 4.0, XML schema for Mexican invoices, UUID/folio fiscal, RFC validation, complemento de pago, carta porte, nomina, cancelación de CFDI, or any question about generating, validating, certifying, or troubleshooting Mexican electronic invoices. Also trigger when advising on SAT compliance, PAC selection, XML structure, fiscal regime codes, product catalog codes (c_ClaveProdServ), or CFDI workflow. ALWAYS read this skill before touching any Mexico e-invoice work."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/mexico-einvoice"
  jurisdiction: "MX"
  tax_year: "2026"
  last_updated: "2026-12-01"
  trust_label: "Built by Michael Cutajar and the OpenAccountants team"
  review_status: "pending_review"
---

# Mexico Einvoice

## Who this applies to

**Quick Reference**

| Field | Value |
| --- | --- |
| Country | United Mexican States (Mexico) |
| Currency | MXN (Mexican Peso); multi-currency supported with exchange rate |
| E-Invoicing System | CFDI (Comprobante Fiscal Digital por Internet) |
| Governing Body | SAT (Servicio de Administración Tributaria) |
| Key Legislation | Código Fiscal de la Federación (CFF) Art. 29, 29-A; Resolución Miscelánea Fiscal (RMF) |
| Technical Standard | Anexo 20 Version 4.0 |
| Schema Format | XML (W3C compliant) |
| Current Version | CFDI 4.0; sole valid version from 1 April 2023 |
| Certification Model | Generate and seal XML; obtain certification through SAT or an authorised provider; deliver the certified XML |
| Implementation Status | Issue CFDI where the applicable tax law requires a receipt; determine the actual taxpayer and transaction duty |
| Taxpayer ID | RFC (Registro Federal de Contribuyentes) |

### Key Dates

| Event | Date / scope |
| --- | --- |
| CFDI 4.0 introduction | 1 January 2022 |
| CFDI 4.0 sole valid version | 1 April 2023 |
| Digital-service information access | CFF 30-B takes effect 1 April 2026 for providers within LIVA 1-A BIS/18-B; permanent online real-time access concerns information needed to check tax compliance, under SAT rules. This is not a duty of every platform customer. |

Earlier background dates (2004/2011 CFD/CFDI, 1 April 2014 universal-mandate label, and 1 July 2017 CFDI 3.3) are historical provenance, not current eligibility rules. The former 1 January 2023 sole-version statement was incorrect.

## Rates, bands and thresholds

### IVA (Value Added Tax)

| Treatment | Actual conditions | Source |
| --- | --- | --- |
| 16% | Ordinary taxable transactions under LIVA 1; determine territory and actual transaction first. | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf |
| 0% | Listed LIVA 2-A supplies, including qualifying patent medicines/food with statutory exclusions. Prepared food remains ordinarily 16%, including takeaway/delivery; a generic food label is insufficient. Export zero rating requires the applicable LIVA 29 category and foreign-use conditions. | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf |
| Exempt | Qualifying authorised/recognised education under 15 IV; medical professional services requiring a medical qualification and the specified provider conditions under 15 XIV; exclusively residential rent under 20 II, excluding furnished/hotel use and allocating mixed use. Zero-rated is not exempt. | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf |

Use the completed [Mexican IVA Guide](https://github.com/openaccountants/openaccountants/blob/main/skills/mexico/mexico-iva.md) for the full transaction and credit conditions.

### IEPS (Special Production and Services Tax)

Alcohol, tobacco, fuel, sugary drinks and pesticides remain sector-review topics. This Guide supplies no IEPS product classification, rate, quota or exemption. Do not select one from the product name alone. Check this point with one of our partner accountants.

### Tax Retention

**Tax Retention**

| Tax | Rate | When | Source |
| --- | --- | --- | --- |
| ISR retention | 10% (general regime payees; LISR Art. 106, penultimate paragraph, in force) | Professional services paid by personas morales to personas físicas | [LISR Art. 106, DOF 11-12-2013](https://dof.gob.mx/nota_detalle.php?codigo=5325373&fecha=11/12/2013) |
| ISR retention - RESICO | 1.25% (LISR Art. 113-J) | Business/professional services or rent from RESICO personas físicas to personas morales | [LISR Art. 113-J, DOF 12-11-2021](https://dof.gob.mx/nota_detalle.php?codigo=5635286&fecha=12/11/2021) |
| IVA retention | Two thirds of the IVA trasladado and effectively paid: 2/3 x 16% = 10.6667% of the pre-IVA consideration when the applicable IVA is 16%, computed (RLIVA Art. 3 fr. I: "las dos terceras partes del impuesto que se les traslade y que haya sido efectivamente pagado"; retention duty: LIVA Art. 1o.-A fr. II a) and c)) | Independent personal services, commission services, and temporary use of goods (leases) from personas físicas to personas morales | [RLIVA Art. 3 fr. I, DOF 04-12-2006](https://dof.gob.mx/nota_detalle.php?codigo=4939297&fecha=04/12/2006) |
| IVA retention - autotransporte | 4% of the consideration effectively paid (RLIVA Art. 3 fr. II) | Land freight autotransporte terrestre de bienes services received by personas morales | [RLIVA Art. 3 fr. II, DOF 04-12-2006](https://dof.gob.mx/nota_detalle.php?codigo=4939297&fecha=04/12/2006) |

### Calculation Rules

For an ordinary income invoice, line Importe = Cantidad × ValorUnitario. The tax Base must reflect the actual taxable consideration and applicable discounts/rules; it is not automatically every line Importe. With TipoFactor=Tasa, compute the applicable tax from Base × TasaOCuota and apply the standard’s precision/tolerance rules. Exento omits TasaOCuota and Importe; Cuota is a quota, not an assumed percentage.

Do not round every line mechanically to 2 decimals. Apply field precision, currency decimals and Anexo 20 validation limits; aggregate SubTotal/discounts and taxes as prescribed. Total = SubTotal − discounts + applicable transferred contributions − applicable retained contributions. An XML Total already accounts for the retentions; do not subtract them a second time from Total. P/T documents have zero SubTotal/Total under their own rules, not zero actual payment.

### Multi-Currency

Moneda identifies the invoice currency. TipoCambio expresses MXN per unit: it is required when Moneda differs from MXN and XXX; omit it for XXX; for MXN omit it or use 1. Payment-specific and payroll rules also apply. Invoice TipoCambio, payment TipoCambioP and the statutory tax-conversion date are distinct. Do not infer a tax conversion simply from an invoice date.

## The taxable base

### Who Must Comply

CFF 29 requires digital receipts when the applicable tax law establishes an invoicing duty for the activity, income or withholding. Sales, services, leases, payroll, donations and exports require their actual statutory analysis; imports may use a pedimento or qualifying foreign documentation, rather than automatically a supplier-issued Mexican CFDI. There is no general low-turnover exception established here. An invoice does not itself prove a deduction, credit or actual supply.

### Document Types (TipoDeComprobante)

**Document Types (TipoDeComprobante)**

| Code | Type | Description |
| --- | --- | --- |
| I | Ingreso | Income invoice (standard sales/services) |
| E | Egreso | Credit note / refund |
| T | Traslado | Transfer of goods (no payment) |
| N | Nómina | Payroll voucher |
| P | Pago | Payment receipt (Complemento de Pago) |

### Complementos (Supplements)

Payment receipts use the applicable Pagos complement; N documents require the Nómina complement. Determine each complement and its operative version from the actual transaction. The original Pagos 2.0, Carta Porte 3.1, Nómina 1.2, Comercio Exterior 2.0, INE political-party and Hidrocarburos labels remain specialist implementation topics, not certified version/eligibility instructions here. Check this point with one of our partner accountants.

### B2C Treatment

Under the generic-recipient rule use XAXX010101000 where no RFC is held; for a foreign tax resident not RFC-registered use XEXX010101000. These are recipient keys, not issuer substitutes. Generic-recipient postcode equals LugarExpedicion and regime 616; apply the relevant name/use/global-invoice conditions. Factura global aggregation is a separate rule; do not aggregate arbitrary named-customer invoices or choose a period merely for convenience. Check this point with one of our partner accountants.

## Deadlines and filing

### PAC Certification (Mandatory)

Obtain certification through SAT or an authorised provider; purchasing a PAC subscription is not universally compulsory. The ordinary flow is: generate and sign the XML, validate the applicable schema/catalogues and tax arithmetic, obtain the fiscal folio and timbre, receive the certified XML and deliver it to the recipient. The provider sends SAT a copy immediately after certification. A printed/PDF representation does not replace the XML.

Provider connections may differ; use the actual provider's documented interface. The old SOAP/REST examples, approximate 70+ provider count and under-3-second performance claim are not current compliance guarantees. RMF 2.7.2.9 measures the certification window from XML generation, using LugarExpedicion's timezone; its 72-hour validation is not a general extension for issuing invoices late.

### Communication Flow

Generate → seal → certify → obtain UUID/TimbreFiscalDigital → deliver certified XML → reconcile SAT/provider records. Preserve rejection responses and final status; a request acknowledgment alone is not certification.

### SAT Free Issuance Portal

RMF names the SAT tools “Genera tu factura” and “Portal de factura electrónica”; its limited individual e.firma substitution must not be extended to every taxpayer or tool. The current service endpoint, login/volume limits and availability have not been independently established here after an official service request failed. The old portal addresses and low-volume-only assertion are not operational instructions. Check this point with one of our partner accountants.

### Cancellation

Use the SAT portal or an authorised provider. CFF 29-A's ordinary outer limit is the month in which the ISR annual return for the invoice's issuance year must be submitted, not the month after issuance. Check the actual taxpayer's deadline and any special rule.

| Rule | Operative condition |
| --- | --- |
| Reason 01 | Errors with related replacement; record the replacement UUID in FolioSustitucion. |
| Reason 02 | Errors without related replacement. |
| Reason 03 | Operation did not occur. |
| Reason 04 | Named operation related to a global invoice. |
| Acceptance | Generally required unless an actual RMF 2.7.1.35 exception applies. MXN 1,000 is inclusive, but payment-complement and fuel exclusions mean amount alone is insufficient. |
| Recipient response | Three business days from receipt of the request, not 72 hours from sending; ordinary silence acceptance does not override special fuel rules. |
| Dependencies | Cancel related documents first where required; support the reason for income cancellation; verify final status. Rejection/request received is not a cancelled invoice. |

Exceptions include specified payroll/egreso/traslado, public-in-general/foreign-recipient, next-business-day and other precisely defined categories. Apply the full matrix in [CFDI cancellation](https://github.com/openaccountants/openaccountants/blob/main/skills/mexico/mx-cfdi.md); fuel/Carta Porte and specialised routes need their own conditions. Check this point with one of our partner accountants.

## Section 3 -- Technical Format

### XML Schema

**XML Schema**

| Aspect | Detail |
| --- | --- |
| Format | XML |
| Version Attribute | Version="4.0" |
| Root Element | `<cfdi:Comprobante>` |
| Primary Namespace | http://www.sat.gob.mx/cfd/4 |
| XSD Schema | cfdv40.xsd |
| Timbre Fiscal Schema | TimbreFiscalDigitalv11.xsd |
| Cadena original transformation | Apply the official formation sequence and applicable transformation; the old cadenaoriginal_4_0.xslt filename alone is not a validated implementation |
| Catalogs XSD | catCFDI.xsd |
| Encoding | UTF-8 |

### CFDI Lifecycle

Taxpayer ERP/System → Generate XML → Sign using the applicable CSD or permitted substitute →
Submit to PAC → PAC validates → PAC stamps (timbrado) →
PAC returns UUID + TimbreFiscalDigital → Verify final certification and retain XML →
PAC transmits copy to SAT

### Digital Certificates

**Digital Certificates**

| Certificate | Purpose |
| --- | --- |
| e.firma (FIEL) | General identity; limited individual substitution for CSD through the specified SAT tools under RMF 2.2.8, subject to restrictions |
| CSD (Certificado de Sello Digital) | Specifically for signing CFDI; obtained from SAT portal |
| Certification certificate | SAT certificate identified by NoCertificadoSAT for the TimbreFiscalDigital seal; distinguish it from the issuer CSD |

### Cadena Original

- **Cadena Original** - The cadena original follows Anexo 20’s defined order, separator and whitespace rules, including the applicable complements. The TimbreFiscalDigital has its own chain and is not included in the invoice chain. Generate the SHA-2 256 digest, apply the signer’s private-key RSA operation and Base 64 encode the result; use the official applicable transformation, not ad-hoc concatenation.

## Section 4 -- Mandatory Fields

### Comprobante (Root) Attributes

This is a checklist, not a complete XSD or permission to omit other required nodes. Required/conditional attributes depend on document type and the current standard, complements and RMF. Original nonusable catalogue lookups below need confirmation before actual issuance. Check this point with one of our partner accountants.

**Comprobante (Root) Attributes**

| Attribute | Description | Format/Values |
| --- | --- | --- |
| Version | Schema version | "4.0" |
| Serie | Optional internal series | 1–25 characters, subject to the XSD pattern; not limited to alphanumerics |
| Folio | Optional internal folio | 1–40 characters, subject to the XSD pattern; not limited to alphanumerics |
| Fecha | Issue date/time | AAAA-MM-DDThh:mm:ss |
| FormaPago | Conditional payment-form key | Actual compatible c_FormaPago entry; 03 transfer; PPD uses 99. Original 01 cash lookup is not certified here. |
| SubTotal | Subtotal before tax | Decimal |
| Moneda | Currency code | c_Moneda catalog (MXN, USD, EUR, etc.) |
| TipoCambio | Conditional currency conversion | MXN per unit; apply the MXN/XXX/other-currency conditions above |
| Total | Total amount | Decimal |
| TipoDeComprobante | Document type | I, E, T, N, P |
| Exportacion | Required export indicator | 01 No aplica;02 requires foreign-trade complement;04 may or may not require it. Original 02/03 translations and actual selection remain nonusable pending transaction/catalogue confirmation. |
| MetodoPago | Payment method | PUE (single payment) or PPD (deferred/partial) |
| LugarExpedicion | Issuing postal code | 5-digit Mexican postal code |
| Sello | Digital seal (signature) | Base 64-encoded RSA signature |
| NoCertificado | CSD certificate number | 20-digit string |
| Certificado | CSD public certificate | Base 64-encoded X.509 |

### Emisor (Issuer)

**Emisor (Issuer)**

| Element/Attribute | Description |
| --- | --- |
| Rfc | Issuer RFC (12 or 13 chars) |
| Nombre | Legal name (must match SAT records exactly) |
| RegimenFiscal | Fiscal regime code (c_RegimenFiscal catalog) |

### Receptor (Receiver)

**Receptor (Receiver)**

| Element/Attribute | Description |
| --- | --- |
| Rfc | Receiver RFC (or XAXX010101000 for generic B2C) |
| Nombre | Receiver legal name (must match SAT records) |
| DomicilioFiscalReceptor | Receiver's fiscal postal code (must match SAT records) |
| RegimenFiscalReceptor | Receiver's fiscal regime code |
| UsoCFDI | Compatible use and recipient regime/person type; G03 Gastos en general; original G01 acquisition description is not certified here; payment use CP01 where required |

### Conceptos (Line Items)

**Conceptos (Line Items)**

| Attribute | Description |
| --- | --- |
| ClaveProdServ | SAT product/service catalog code (8 digits) |
| NoIdentificacion | Internal product identifier |
| Cantidad | Quantity |
| ClaveUnidad | Unit of measure code (c_ClaveUnidad) |
| Unidad | Unit description |
| Descripcion | Item description |
| ValorUnitario | Unit price |
| Importe | Line amount (Cantidad × ValorUnitario) |
| ObjetoImp | Required actual tax-object catalogue key; Use current c_ObjetoImp and applicable validation. Original 01/02/03/04 English shortcuts are not reliable classification instructions. |

### Impuestos (Taxes)

**Impuestos (Taxes)**

| Path | Description |
| --- | --- |
| Concepto/Impuestos/Traslados/Traslado | Tax transfer per line |
| @Base | Taxable base |
| @Impuesto | Actual c_Impuesto catalogue key; the original 002/003 labels require catalogue confirmation before use |
| @TipoFactor | Tasa (rate), Cuota (fixed), Exento (exempt) |
| @TasaOCuota | Rate value (0.160000 for 16% IVA) |
| @Importe | Tax amount |
| Impuestos/TotalImpuestosTrasladados | Document-level total transferred taxes |
| Impuestos/TotalImpuestosRetenidos | Document-level total retained taxes |

### Timbre Fiscal Digital (Added by PAC)

**Timbre Fiscal Digital (Added by PAC)**

| Attribute | Description |
| --- | --- |
| Version | "1.1" |
| UUID | Folio fiscal (36-char UUID) - the unique invoice identifier |
| FechaTimbrado | PAC stamping timestamp |
| RfcProvCertif | PAC's RFC |
| SelloCFD | Taxpayer's seal (repeated) |
| NoCertificadoSAT | SAT certificate number used by PAC |
| SelloSAT | PAC/SAT digital seal |

## Section 6 -- Validation Rules

### PAC Validation Sequence

Check the applicable base/complement XSD, active catalogue entries, RFC/name/postcode/regime data, arithmetic and rounding, certificate status/identity and seal. Apply current RMF/Anexo 29 refinements; a field checklist alone does not certify XML. Match registered names under SAT’s published uppercase/numbers/spaces/punctuation instructions; do not impose an invented accent/case rule or make exhibition of a Constancia a prerequisite for issuing an invoice.

### Common Rejection Reasons

The original 301/302/303/305/306/307/402-to-error mappings are not a validated universal PAC/SAT error table. Do not repair a certificate, RFC or product code solely from those old numbers. Obtain the actual provider/endpoint/version response and authoritative specification. Retained troubleshooting topics are XML syntax, certificate expiry/revocation, seal, RFC, registered name/postcode and product key. Check this point with one of our partner accountants.

## Section 8 -- Archiving Requirements

Retain the original certified XML, required complements, related payment/replacement documents and cancellation acknowledgments/status records. Deliver the electronic file; provide a printed representation on request. The printed document only presumes the XML's existence and does not replace it.

CFF 30's ordinary five-year clock starts when the related returns were filed or should have been filed. For acts with continuing tax effects it starts with the return for the last affected year; a dispute uses the final resolution date. Specified corporate/return documents must be retained for the company's or contract's existence. Do not apply a universal five years from invoice issuance or automatic 6–7 years rule. SAT's copy/query service is not the taxpayer's sole archive.

Digital-service access under 30-B has its own population/information scope above; it does not independently establish a “5+years platform-data” retention period.

## Penalties and interest

| Original issue | Actual scope / limitation |
| --- | --- |
| Failure to issue, deliver/make available, or satisfy CFDI requirements | CFF 83 VII and 84 IV apply according to the particular category. For 2026,84 IV(a) prints MXN 22,300–127,530; this is not a universal per-event rate for every taxpayer. |
| Special taxpayer/document categories | 84 IV(b) prints 1,910–3,800 for the specified Title IV Chapter II Sections II/IV taxpayers; IV(c) 19,050–108,870 for authorised donees; IV(d) 450–670 for each receipt missing a required complement. Select the applicable infraction/category before assessing a fine. |
| Historical 2025 amount |19,700–112,650 is retained as historical provenance, not a 2026 penalty. |
| Repetition | IV(a) permits preventive closure 3–15 days; do not equate this automatically with permanent CSD cancellation. |
| CSD restriction/cancellation | Preserve this separate topic, but the actual 17-H/17-H Bis grounds, remediation and restoration require individual verification. Check this point with one of our partner accountants. |
| Fictitious/false invoices |113 Bis provides 2–9 years imprisonment for the statutory issue/sale/purchase/acquisition/fiscal-effect conduct; criminal responsibility is not inferred just from a supplier label. Check this point with one of our partner accountants. |
| Acquisition/use of listed-supplier invoices | Actual-supply evidence and the applicable procedure matter; no automatic deduction/credit or blanket penalty outcome. Check this point with one of our partner accountants. |
| Late cancellation | No usable fixed fine or presumed cancellation result supplied; establish actual breach, correction and final status. Check this point with one of our partner accountants. |

### Receiver Consequences

A valid stamp alone does not establish that the transaction occurred or that a deduction/IVA credit is allowed. Check actual business purpose, supporting evidence, correct recipient data, separately stated tax, actual payment and applicable deductibility/credit rules.

## Cross-border points

### Monthly VAT Return (Declaración Mensual IVA)

Reconcile issued/received XML, credit notes, retentions and actual settlements to the VAT working papers. CFDI type alone does not determine the period, taxable base or credit. Actual payment under LIVA 1-B governs ordinary cashflow VAT; the payment-complement issuance date does not move the tax point. A prefilled proposal must be reconciled, not adopted as proof of the correct return.

### Annual ISR Return

Reconcile CFDIs to the applicable ISR regime and supporting books. Do not equate annual income automatically with the sum of type I invoice face values: payment/accrual rules, credit notes, advances and the taxpayer's actual regime matter. A receipt is necessary where required, but not sufficient for a deduction. This Guide does not supply a separate annual ISR computation.

### Payroll (Nómina)

Type N requires its applicable Nómina complement. Preserve payroll/employee-return/withholding/IMSS reconciliation as a control. The original assertions about automatic prefill and IMSS cross-validation are not verified operational guarantees; use the actual statements, payroll records and official responses. Check this point with one of our partner accountants.

### Complemento de Pago

Where the operation is deferred or partly paid, issue the full-operation invoice then the required payment CFDI for actual receipts. Ordinary PPD uses 99; a fully paid ordinary invoice at/before issue uses PUE and the actual form. One REP may cover a payment or that month's payments for the same recipient; issue by the fifth natural day of the following month, applying actual calendar rules. The P receipt has zero main SubTotal/Total and currency XXX; it records the actual payment, related UUID, instalment/balances, currency/FX and applicable tax detail in its complement. Do not duplicate the sale or infer VAT is postponed until REP issuance.

### SAT Audit Crossmatching

Reconcile issuer/recipient and SAT/provider records, retain Buzón Tributario notices and investigate differences. Do not assume a particular mismatch always triggers an automated invitation letter, or treat an invitation as a final assessment. The old automation claim is nonusable. Check this point with one of our partner accountants.

## Worked examples

### Worked example 1: Services CFDI with ISR retention

**Original inputs preserved:** general-regime professional services; subtotal $10,000.00; IVA 16%; ISR retention 10%. For this computation the payee is an individual rendering personal independent professional services and the payer is a persona moral; the payment is fully settled, there are no discounts/other taxes and the ordinary IVA-retention rule applies.

| Computation | MXN |
| --- | ---: |
| Subtotal |10,000.00 |
| IVA transferred,16% |1,600.00 |
| Gross before retentions |11,600.00 |
| ISR retained,10% of fee |1,000.00 |
| IVA retained, two thirds of 1,600 |1,066.67 |
| CFDI Total / net paid to issuer |9,533.33 |

The original 10,600 was gross less ISR alone; it omits the applicable IVA retention and is not the final cash/CFDI Total. Keep the tax allocations separate and do not subtract the retentions again from the already-net XML Total.

```oa-check
name: Services CFDI with 10 percent ISR and two thirds IVA retention
inputs:
  subtotal: 10000
steps:
  - iva: round(subtotal * 0.16, 2)
  - gross: subtotal + iva
  - isr: round(subtotal * 0.10, 2)
  - iva_retained: round(iva * 2 / 3, 2)
  - total: gross - isr - iva_retained
  - net: total
expected:
  iva: 1600.00
  gross: 11600.00
  isr: 1000.00
  iva_retained: 1066.67
  total: 9533.33
  net: 9533.33
```

## Ask the client first

- Which CFDI types and monthly volumes; which PAC do they use?
- Do they themselves supply digital services within LIVA 1-A BIS/18-B, or merely transact with a platform? CFF 30-B is not a duty of every platform customer.
- Is the individual payee in the general professional-services regime or RESICO, and is the payer a persona moral? Which actual service and IVA-retention conditions apply?
- Who monitors acceptance and rejection of cancellation requests in the SAT portal?

## Sources

| Primary source and actual scope | URL | Actual read |
| --- | --- | --- |
| CFDI 4.0 operative version; unchanged prior exact quote reused | https://wwwmat.sat.gob.mx/consultas/35025/formato-de-factura-electronica-%28anexo-20%29 |2026-11-27 |
| Anexo 20 base schema/fields; new targeted field/rounding/signature/TFD passages, not a fresh whole 248-page review | https://dof.gob.mx/2022/SHCP/SHCP_130122.pdf |2026-11-27;2026-12-01 |
| RMF 2026: matching CSD/payment/cancellation provisions reused from completed CFDI proof | https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/rmf/RMF_2026-DOF-28122025.pdf |2026-11-27 |
| Anexo 29 plus July/November amendments: matching P/N/certification/cancellation dependencies reused | https://sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo_29_RMF2026-09012026.pdf |2026-11-27 |
| CFF, last reform 9 April 2026: article 29 trigger;30 archive;30-B and commencement;84 IV categories; 113 Bis, targeted new reads. Unchanged certification/cancellation/recipient quotations retain earlier provenance | https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf |2026-12-01; unchanged reused quotes 2026-11-27 |
| LIVA: actual payment,16%, qualifying zero/exempt supplies and credit conditions, completed IVA proof reused | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf |2026-11-27 |
| RLIVA 3: two-thirds and 4% retentions, completed exact proof reused | https://www.ordenjuridico.gob.mx/Documentos/Federal/pdf/wo88442.pdf |2026-11-27 |
| LISR 106/113-J: matched professional/RESICO withholding clauses, completed income proof reused | https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf |2026-12-01 |

Not yet confirmed: specialist complement/version and catalogue lookups, error-code mappings, current free-service endpoint, CSD restoration and individual penalty/remediation outcomes remain nonusable as stated above.

The earlier 31 October/2 November/14 November 2026 source-read entries and PR 909/1250 review are retained as historical provenance in the private ledger; they are not new reads or a whole-current-Guide independent pass. Specialist complement/catalogue/error lookups, current free-service endpoint and individually held procedure outcomes above are nonusable pending confirmation. Check this point with one of our partner accountants.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a Contador Público, CPA, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

<!-- openaccountants-cta-block -->

---

## Talk to a verified accountant

This guide is maintained by the OpenAccountants network - accountants who put
their name behind the tax answers AI gives people. The live, always-current
version (and the professional behind it) is at
[openaccountants.com](https://www.openaccountants.com).

- Use it in your AI: https://www.openaccountants.com/connect
- Meet the accountants: https://www.openaccountants.com/network

> **General reference only.** This document does not constitute tax, legal, or
> financial advice. Verify figures against the cited primary sources or with a
> licensed professional before relying on them.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-01. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `mexico-einvoice` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/mexico-einvoice. If neither is available, confirm every figure against the official source pages cited above before relying on it.
