---
name: lu-company-formation
description: "Starting and closing a small business in Luxembourg in 2026. Covers the choice between sole trader (entreprise individuelle, Einzelunternehmen), SARL, SARL-S and ASBL: capital, liability, founding deed and the fees set by law. Covers the business permit (autorisation d'établissement, Niederlassungsgenehmigung): who needs one, the fixed place of business, professional integrity (honorabilité), qualification by activity group, how to apply on MyGuichet.lu and the EUR 50 fee. Then the registrations in order: trade and companies register (RCS, registre de commerce, Handelsregister) at the LBR, beneficial owners register (RBE), CCSS affiliation, VAT registration (immatriculation TVA) with the AED and the ACD file, the first-year duties and the steps to stop (cessation d'activité, radiation). Trigger on: start a business in Luxembourg, créer une entreprise, Firma gründen, set up a SARL-S, business permit. It computes no tax: use lu-corporate-tax, luxembourg-income-tax, luxembourg-vat-return and luxembourg-social-contributions."
version: 0.2
jurisdiction: LU
category: international
tax_year: 2026
last_updated: 2026-12-11
tier: 2
domain: formation
type: filing-howto
---

# Luxembourg: starting and closing a small business (2026)

> **General reference only.** This skill is general reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, deadlines or local procedures. Do not rely on it to found, register or close a business without review by a qualified professional in Luxembourg.

## Scope

Use this skill to take a small business in Luxembourg from the idea to the first year, or to close it: pick the legal form, get the business permit, register with the trade and companies register (RCS, run by the Luxembourg Business Registers, LBR), the beneficial owners register (RBE), the social security centre (CCSS), the VAT office (AED) and the direct tax office (ACD). The core figures and sources were read on 4 December 2026. The 11 December corrections reuse that research and add the specified company-law conversion and liquidation conditions; they do not certify every possible later legal change. A point marked non-usable below must be settled before applying it to a business.

It computes no tax and no contribution. Hand those to [lu-corporate-tax](lu-corporate-tax.md) (company taxes), [luxembourg-income-tax](luxembourg-income-tax.md) (the owner's income tax), [luxembourg-vat-return](luxembourg-vat-return.md) (franchise, returns), [luxembourg-social-contributions](luxembourg-social-contributions.md) and [luxembourg-payroll](luxembourg-payroll.md) (staff), and the sole trader versus company tax comparison to [luxembourg-tax-optimization](luxembourg-tax-optimization.md).

### Quick reference

| Question | Answer and conditions | Official source |
|---|---|---|
| Sole trader capital and liability | No minimum capital and no founding deed. The owner answers for all business debts with personal assets | [Guichet.lu, Entreprise individuelle](https://guichet.public.lu/fr/entreprises/creation-developpement/forme-juridique/entreprise-individuelle-societe-personnes/entreprise-individuelle.html) |
| SARL minimum capital | EUR 12,000, fully subscribed at formation. Shares must be fully paid within 12 months of formation unless the articles set a shorter period. Three things cannot wait and are paid in full on the day of formation: the part of the capital that exceeds EUR 12,000, a share premium, and shares issued for a contribution in kind | [Companies law of 10 August 1915, arts. 710-5 and 710-6](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html) |
| SARL-S capital | Between EUR 1 and EUR 12,000. For cash contributions the 12-month payment period covers the whole subscribed capital | [Companies law, art. 720-4](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html) |
| Who needs a business permit | Anyone who, to make a profit and on a habitual basis, works independently in commerce, crafts, industry or one of the liberal professions the law lists. It makes no difference whether this is the person's main occupation or a sideline. The permit comes before the activity | [Law of 2 September 2011, arts. 1 and 3](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Permit fee | EUR 50 per permit (chancery duty), paid online on MyGuichet.lu or by tax stamp or bank transfer for a postal application | [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html) |
| Permit decision time | The Minister acknowledges the file within 15 days and decides within 3 months of the day the file is complete. The professional-qualification recognition cases described in step 4 can add 1 month. Tacit grant depends on the applicable complete-file period expiring without a decision | [Law of 2 September 2011, art. 31](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| RCS entries and changes | Requested at the latest within 1 month of the event that makes them necessary | [RCS law of 19 December 2002, art. 15](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html) |
| CCSS affiliation of a self-employed person | The entry declaration is due no later than 8 days from the start of the activity | [CCSS, S'affilier](https://ccss.public.lu/fr/independants/commencer-arreter-activite/affilier.html) |
| VAT start declaration | For a person whose start-declaration duty is established, within 15 days of starting. The franchise conflict below is a non-usable hold, not an exemption or a universal registration instruction | [Grand-ducal regulation of 1 December 2009, art. 1](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2009/12/01/n7/consolide/20210701/fr/html/eli-etat-leg-rgd-2009-12-01-n7-consolide-20210701-fr-html.html) |

## Ask the client first

- What exactly is the activity, and is it carried on habitually and for profit, whether as the main occupation or next to a job?
- Who will own and who will run the business day to day? Are all owners natural persons, and does any of them already hold shares in a SARL-S?
- Which diplomas and experience does the person who will run it hold, and where has that person lived in the last 10 years?
- Where will the business operate: own or rented premises, a home, a shared office or a domiciliation address?
- How much capital is promised, in cash or in kind, and when will it be paid?
- Starting or stopping? If stopping: the date the activity ended, the legal form and whether staff are employed.

## The method, step by step

### 1. Choose the legal form

| Form | Capital | Liability | Founding act | Who can be an owner or manager | Official source |
|---|---|---|---|---|---|
| Sole trader (entreprise individuelle) | No minimum | Unlimited: private and business assets are one | None; no separate legal person is created | The owner acts in their own name | [Guichet.lu, Entreprise individuelle](https://guichet.public.lu/fr/entreprises/creation-developpement/forme-juridique/entreprise-individuelle-societe-personnes/entreprise-individuelle.html) |
| SARL (société à responsabilité limitée) | At least EUR 12,000 | Each partner commits only a fixed stake | Notarial deed, on pain of nullity. Every later change to the articles takes the same form | A single partner is allowed; at most 100 partners | [Companies law, arts. 100-4, 100-12, 710-1, 710-4, 710-5](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html) |
| SARL-S (SARL simplifiée) | EUR 1 to EUR 12,000 | As for a SARL | Notarial deed or private deed | Partners must be natural persons, on pain of nullity. A person can be a partner in only one SARL-S at a time, except for shares received on a death. Managers must be natural persons | [Companies law, arts. 100-4, 720-1 to 720-6](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html) |
| ASBL (association sans but lucratif) | None set | The association is a legal person from the day of its RCS registration | Articles filed with the RCS | At least 2 founding members; a board of at least 3 directors, whose mandates are unpaid | [Law of 7 August 2023 on ASBLs and foundations, arts. 1, 2 and 5](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/08/07/a592/jo/fr/pdfa/eli-etat-leg-loi-2023-08-07-a592-jo-fr-pdfa.pdf) |

Points that decide the choice:

- **SARL-S limits.** A SARL-S can only have an object that comes under the law of 2 September 2011 on business permits, so an activity outside that law cannot use this form. Its name must be followed by "société à responsabilité limitée simplifiée" or "SARL-S". Someone who is already a partner in one SARL-S and then becomes a partner in another is deemed to stand surety, jointly and severally, for the obligations of the other company that arise after joining it; shares received on a death are the exception, and the surety ends when the company leaves the SARL-S rules or its dissolution is published. [Companies law, arts. 720-2, 720-3, 720-5](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html). A SARL-S whose capital would exceed EUR 12,000 must change its legal form. [Guichet.lu, SARL-S](https://guichet.public.lu/fr/entreprises/creation-developpement/forme-juridique/societe-capitaux/sarl-s.html).
- **Changing company form.** A SARL-S changing into an ordinary SARL needs an authentic notarial act: art. 1010-9 requires an authentic act unless both forms can be founded privately, whereas an ordinary SARL cannot. The general internal transformation routes in art. 100-3 expressly exclude a SARL-S as the destination; do not propose converting an existing company into a SARL-S under those routes. This settles the deed form and destination restriction only. Establish the permitted route, actual capital, resolutions, reports, publication and tax consequences separately; unresolved conditions block the transaction. [Companies law, arts. 100-3, 100-4, 1010-1 and 1010-9](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html).
- **Legal reserve.** Every year a SARL must put at least one twentieth (5%) of its net profit into a reserve. The duty stops once the reserve equals one tenth of the capital and starts again if the reserve drops below that level. A SARL-S makes the same yearly transfer until its capital and reserve together equal EUR 12,000. [Companies law, arts. 710-23 and 720-4](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html).
- **ASBL.** The law defines the ASBL by what it does not do: it runs no industrial or commercial operations, or it does not aim to bring its members a material gain. It is not a vehicle for paying profit to its founders. [Law of 7 August 2023, art. 1](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/08/07/a592/jo/fr/pdfa/eli-etat-leg-loi-2023-08-07-a592-jo-fr-pdfa.pdf).
- **Tax, at headline level only.** The profit of a sole trader is taxed in the hands of the owner; a SARL is subject to corporate income tax (impôt sur le revenu des collectivités). [Guichet.lu, registration for income tax](https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/impots/enregistrement-impot-revenu.html). For the figures use [luxembourg-income-tax](luxembourg-income-tax.md), [lu-corporate-tax](lu-corporate-tax.md) and [luxembourg-tax-optimization](luxembourg-tax-optimization.md).
- **Social security, at headline level only.** A sole trader affiliates as self-employed. In a SARL or SARL-S, the manager on whom the business permit rests counts as self-employed when that manager is a partner with over 25% of the shares. [Guichet.lu, affiliation of a self-employed person](https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/securite-sociale/affiliation-independant.html). For rates and bases use [luxembourg-social-contributions](luxembourg-social-contributions.md).

### 2. Check whether a business permit is needed

| Situation | Permit? | Official source |
|---|---|---|
| Commerce, crafts, industry or a listed liberal profession, done for profit and habitually, full time or on the side | Yes, before starting | [Law of 2 September 2011, arts. 1 and 3](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Intellectual service providers whose activity is not on the list of liberal professions (for example consultants) | Yes: the permit for commercial activities and services | [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html) |
| Lawyers, doctors, dentists, veterinary surgeons, statutory auditors (réviseurs d'entreprises) | No permit under this law: their professions fall under other laws | [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html) |
| Journalism; writing books that are not self-published | No | [Law of 2 September 2011, art. 8(3)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| A school enterprise project with a teaching aim | No, while its yearly turnover net of tax stays at or under EUR 35,000 | [Law of 2 September 2011, art. 8(3)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Selling one's own handmade goods, recovered items or items not bought for resale | No, on Guichet.lu's reading that such sellers are not professionals (the law has no article saying so). Yes (commercial permit) if the seller takes part in fairs and markets or sells through a dedicated website | [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html) |
| A business from another EU state providing occasional and temporary services in Luxembourg | No permit. Craft and industrial businesses give prior notification | [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html) |
| Services to other companies of the same group | No | [Law of 2 September 2011, art. 30](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |

The law sets no turnover floor under which a habitual, for-profit activity is free of the permit. The only euro limit in art. 8(3) is the EUR 35,000 for school projects.

### 3. Test the three permit conditions

Three sets of conditions, in arts. 4 to 27, must all be satisfied before the Minister grants a permit: establishment, professional integrity and qualification. [Law of 2 September 2011, art. 3](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html).

**The person who runs the business (dirigeant).** The business names at least one natural person as dirigeant. Four tests apply to that person: qualification and integrity; being physically present in the establishment and actually managing it day to day, all the time; a genuine tie to the business, as its owner or, for a company, as a representative entered in the RCS; and a clean record on social charges and taxes, tax withheld at source counting too. For craft trades on lists A and B, nobody may be dirigeant of more than 2 businesses that do not belong to the same group. The limit falls away for a person who owns, directly or indirectly, 25% or more of each business. [Law of 2 September 2011, arts. 4 and 4bis](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html).

**Fixed place of business.** The business must operate from a fixed place in Luxembourg. The law reads that as five things: premises suited to the kind and size of the activity; the administrative and technical equipment the activity needs; effective and permanent direction of the activity; regular presence of the dirigeant; and all business, accounting and staff documents accessible there at any time. An address rented from a domiciliation agent (law of 31 May 1999) does not count. [Law of 2 September 2011, art. 5](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html).

**Professional integrity (honorabilité).** It is required of the dirigeant, of the holder of the majority of the shares and of anyone able to exercise significant influence on management. It is judged on past conduct, counting only facts not more than 10 years old. Breaches named in the law include: acting through or as a front person; false documents in the application; failing RCS filing and publication duties at least twice in the last 3 financial years; not making the RBE entry for at least 6 months; a final criminal conviction linked to the activity; and not filing direct tax returns (withholding returns included) or indirect tax returns for 2 consecutive years within a 3-year period. [Law of 2 September 2011, art. 6](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html).

Proof to attach: [Guichet.lu, Honorabilité professionnelle](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/honorabilite.html).

| Applicant | Documents |
|---|---|
| Resident in Luxembourg for more than 10 years | A declaration of honour on management positions, shareholdings and significant influence in businesses in the 3 years before the application; a Luxembourg criminal record extract, bulletin no. 3 |
| Non-resident, or resident for less than 10 years | The same declaration of honour; a sworn declaration of non-bankruptcy made before a notary; a criminal record extract or equivalent from each state of residence in the 10 years before the application; a Luxembourg bulletin no. 3 if already working in Luxembourg |

**Qualification, by activity group.**

| Activity group | Qualification required | Official source |
|---|---|---|
| Commercial activities not otherwise regulated | None | [Law of 2 September 2011, art. 8(1)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Industrial activity | No specific qualification | [Law of 2 September 2011, art. 14](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Crafts, list A (main trades) | A brevet de maîtrise (master craftsman's certificate) in the trade or in its essential parts | [Law of 2 September 2011, art. 12(2)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Crafts, list B (secondary trades) | A diplôme d'aptitude professionnelle (DAP, vocational aptitude diploma) in the trade or in its essential parts | [Law of 2 September 2011, art. 12(2)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Crafts, list C | None | [Law of 2 September 2011, art. 12(2)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Liberal professions under this law (for example architect, consulting engineer in construction, chartered accountant, accountant, surveyor) | The diploma, practice and tests set profession by profession | [Law of 2 September 2011, arts. 15 to 26](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |

The Minister can accept equivalent diplomas or experience for crafts under a grand-ducal regulation (art. 12(3)). Annexes 1, 2 and 3 to the law name the trades on lists A, B and C. Some commercial activities have their own article with extra conditions or a named permit: travel organisers (arts. 8bis and 8ter), vehicle sales (art. 8quater), letting offices or shared workspace (art. 8quinquies), food retail (art. 8sexies), high-value movable goods (art. 8septies), side lending (art. 8octies), cafés, restaurants, accommodation and discotheques (art. 9) and real estate professions (art. 10). Check the article for the activity before filing.

### 4. Apply for the permit

1. **Where.** Online in the professional space of MyGuichet.lu, signing in with a LuxTrust "private" or "pro" certificate. A paper file can be posted to the Ministry of the Economy instead. The applicant is the owner of a sole trader business, or the company's representative entered in the RCS. [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html).
2. **Fee.** EUR 50, paid in the online procedure, or by a EUR 50 tax stamp bought from the AED or proof of a EUR 50 transfer for a postal file. Art. 33 of the law gives no fixed amount: it leaves the fee to a grand-ducal regulation, within a floor of EUR 24 and a ceiling of EUR 2,500.
3. **Timing.** Within 15 days of receiving the file the Minister sends an acknowledgement that names any missing document. When the missing documents come in, a second acknowledgement follows, and the period runs from that one. The Minister must give a reasoned decision within 3 months of receiving the complete file. In cases under Title III of the law of 28 October 2016 on the recognition of professional qualifications the period can be extended by a month. If the period ends without a decision, the permit is deemed granted. [Law of 2 September 2011, art. 31](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html).
4. **A company being formed.** A company gets its final permit only once its articles are on file at the RCS (Guichet.lu, same page). A SARL-S goes in this order: the founder applies to the Ministry of the Economy; if the file is admissible the Ministry answers by letter with a provisional permit number; the founder enters that number on the RCS form; once the company is registered the RCS passes this on to the Ministry, and the Ministry then issues the final permit. [LBR, SARL-S brochure, version 4.0](https://www.lbr.lu/mjrcs/jsp/webapp/static/mjrcs/fr/mjrcs/pdf/Brochure_SARLS.pdf).
5. **After the grant.** The permit is delivered online and can be looked up by the public. Each permit carries a two-dimensional barcode. Guichet.lu lists where to show it: letters, e-mails, websites, quotes, invoices, the front of every point of sale and the panels on building sites. The law itself requires it on the business's site ("site de l'entreprise") and in each point of sale, and not showing it is punished by a fine of EUR 25 to EUR 250 (art. 39(3bis)). [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html); [Law of 2 September 2011, arts. 28(1), 32(1) and 39(3bis)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html).

### 5. Sign the founding deed (companies and ASBLs)

- **SARL.** Notarial deed. The notary checks that the capital is fully subscribed and records what has been paid. [Companies law, arts. 100-4 and 710-6(2)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html).
- **SARL-S.** A private deed is enough. Use exactly the name given to the Ministry: if the name in the articles differs, the RCS returns the filing. Three attachments go with the RCS request: the articles; a sworn statement on how much capital is subscribed and how much is still to be paid; and documents proving each partner's identity and home address. [LBR, SARL-S brochure, version 4.0](https://www.lbr.lu/mjrcs/jsp/webapp/static/mjrcs/fr/mjrcs/pdf/Brochure_SARLS.pdf).
- **Language.** The RCS takes deeds and documents in three languages only: French, German and Luxembourgish. A version in any other official EU language may be added voluntarily, filed together with the original. Where the two texts differ, the company cannot hold the translation against third parties. [RCS law, art. 22-2](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html).
- **Name.** A new business must be clearly distinct in its name or trade sign from every other. The RCS checks only that the name is not already entered in the register; that check leaves trade name protection rules untouched. A sole trader who trades under a sign has to show their own first names and surname with it, and may not add anything that would make people think of a company. [RCS law, arts. 16 and 17](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html).

### 6. Register with the RCS and the RBE

- **Who registers with the RCS.** Individual traders (commerçants personnes physiques), commercial companies and the other entities listed in art. 1. An individual who trades must ask for registration; the entry gives, among other things, the trade sign, the address of the main establishment, the object, the date the business was created and the number of the business permit. [RCS law, arts. 1 and 3](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html).
- **When.** At the latest within 1 month of the event that makes the entry necessary (art. 15).
- **How.** Online on the LBR website through a requisition form, after signing in with a LuxTrust product, a Luxembourg eID card or an eIDAS certificate. [LBR, SARL-S brochure, version 4.0](https://www.lbr.lu/mjrcs/jsp/webapp/static/mjrcs/fr/mjrcs/pdf/Brochure_SARLS.pdf).
- **RBE.** The registered entities the RBE law names enter their beneficial owners in the RBE: its list starts at point 2° of art. 1 of the RCS law, so commercial companies (point 2°) and ASBLs (point 7°) are in and individual traders (point 1°) are out. They do so within 1 month of the moment they knew or should have known of the event. [RBE law of 13 January 2019, arts. 1 and 4](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/01/13/a15/consolide/20250201/fr/html/eli-etat-leg-loi-2019-01-13-a15-consolide-20250201-fr-html.html).

### 7. Affiliate with the CCSS

A person who works for their own account files the entry declaration for self-employed workers with the CCSS. The deadline is 8 days from the day the activity begins. A self-employed person who works through a company (a partner-manager who owns over 25% of the shares, or a director-manager) affiliates with the entry declaration form for employees instead. [CCSS, S'affilier](https://ccss.public.lu/fr/independants/commencer-arreter-activite/affilier.html). Contributions: [luxembourg-social-contributions](luxembourg-social-contributions.md).

### 8. Register for VAT with the AED

First establish whether the person must make the start declaration under the applicable VAT rules. For a person within that duty, the regulation requires declaration to the AED within 15 days of starting and provides registration of the non-compliant person by the AED of its own motion. This is not a determination that every franchise business must register or is exempt: that conflicting population remains non-usable below. [Grand-ducal regulation of 1 December 2009, art. 1](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2009/12/01/n7/consolide/20210701/fr/html/eli-etat-leg-rgd-2009-12-01-n7-consolide-20210701-fr-html.html). The discharge that art. 2, point e) of that regulation once gave to businesses under the small business franchise was deleted in 2013. [Grand-ducal regulation of 29 March 2013, art. 16](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2013/03/29/n1/jo/fr/html/eli-etat-leg-rgd-2013-03-29-n1-jo-fr-html.html).

Once the applicable declaration duty and form are established, file the initial declaration (natural persons or legal persons) online on MyGuichet.lu or by post. It asks for a bank account (IBAN and BIC) and the date the activity really started, which sets the first return period. Open the bank account first. [Guichet.lu, Inscription à la TVA](https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/impots/inscription-tva.html). Franchise, rates and returns: [luxembourg-vat-return](luxembourg-vat-return.md).

### 9. Open the file with the ACD

A natural person does not have to announce the new business to the ACD: the Ministry of the Economy passes the news on when it grants the permit. A company must first have filed its articles with the RCS. The tax office normally writes to the new business with its file number, and may enclose an opening declaration that asks, among other things, for the expected result of each of the first 2 financial years; the office can then set quarterly advances. A business that hears nothing must contact the ACD itself. [Guichet.lu, registration for income tax](https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/impots/enregistrement-impot-revenu.html).

### 10. First-year duties

| Duty | Rule | Official source |
|---|---|---|
| Changes to the permit | A new permit is needed for a change or extension of the object or a change of dirigeant | [Law of 2 September 2011, art. 28(4)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Notifications to the Minister within 1 month | Opening another point of sale; the dirigeant moving home; moving the fixed place of business; where they apply, the documents required by arts. 8bis and 10 and the temporary-work authorisation. A new branch is notified within the month in which it is set up | [Law of 2 September 2011, art. 28(2) and (5)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Departure of the dirigeant | Tell the Minister within 1 month. A provisional permit of at most 6 months can be granted | [Law of 2 September 2011, art. 29](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| RCS and RBE changes | Within 1 month of the event | [RCS law, art. 15](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html); [RBE law, art. 4](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/01/13/a15/consolide/20250201/fr/html/eli-etat-leg-loi-2019-01-13-a15-consolide-20250201-fr-html.html) |
| Annual accounts filed with the RCS | Within the month of their approval, and in any case no more than 7 months from the end of the financial year (for individual traders: of the calendar year). Companies such as a SARL or SARL-S always file. An individual trader files only when turnover net of VAT for the last financial year is above EUR 100,000: at or under that amount the trader falls under art. 13 of the Commercial Code and outside the accounts chapter of the RCS law | [RCS law, arts. 25 and 75](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html); [Commercial Code, art. 13](https://data.legilux.public.lu/filestore/eli/etat/leg/code/commerce/20260803/fr/pdf/eli-etat-leg-code-commerce-20260803-fr-pdf.pdf); [Guichet.lu, Dépôt des comptes annuels](https://guichet.public.lu/fr/entreprises/gestion-juridique-comptabilite/registre-commerce/depots-publications/depot-comptes-annuels.html) |
| Legal reserve (SARL, SARL-S) | See step 1 | [Companies law, arts. 710-23 and 720-4](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html) |

Tax returns, advances, VAT returns and CCSS bills follow from the registrations above: use the sibling skills named in Scope.

### 11. Closing down

**Sole trader.** [Guichet.lu, Cessation d'activité d'un commerçant](https://guichet.public.lu/fr/entreprises/creation-developpement/cessation-activite/depart-chef-entreprise/cessation-commercant.html):

1. Tell the Minister of the Economy of the departure of the authorised dirigeant within 1 month.
2. Within 8 days of the end of the activity, leave the CCSS as self-employed with the exit declaration, and file exit declarations for any employees.
3. Send the cessation declaration to the AED within 15 days of the cessation (also in [Grand-ducal regulation of 1 December 2009, art. 5](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2009/12/01/n7/consolide/20210701/fr/html/eli-etat-leg-rgd-2009-12-01-n7-consolide-20210701-fr-html.html)).
4. Strike the trader off the RCS by electronic filing. This is the only step with a fee.
5. No notice to the ACD is needed.

**SARL or SARL-S.** Other than by court order, dissolution can only result from a decision of the general meeting taken in the form required for changes to the articles. A dissolved company is deemed to exist for its liquidation, and its documents must say it is in liquidation. Where a company is dissolved voluntarily because one person has come to hold every share, the deed is void unless three certificates are attached, one each from the CCSS, the ACD and the AED, confirming that the company is in order with its social security contributions, taxes and duties. Each certificate must be dated within the 3 months before the deed and not later than the deed. [Companies law, arts. 710-3 and 1100-1](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html). Dissolution is not proof that liquidation is finished or that an ordinary company can immediately be struck off. Art. 1100-15 places the liquidators’ report, accounts and examination before the decision on their management, and requires publication of the closure of liquidation. Establish that the actual liquidation has completed, or that a separately verified special closing route applies, before preparing the appropriate RCS closure filing. The company’s CCSS and AED cessation duties and dates must also be established for its actual situation; do not copy the sole-trader calendar as a complete company closing procedure. Check an unresolved closing route with one of our partner accountants. [Companies law, arts. 1100-1 and 1100-15](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html).

**The permit** loses its validity on voluntary cessation of the activity for more than 2 years, on judicial liquidation and on a bankruptcy judgment. [Law of 2 September 2011, art. 28(6)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html).

## Boundary and exception table

| Case | Rule | Official source |
|---|---|---|
| Working without the required permit | Natural persons: prison of 8 days to 3 years and a fine of EUR 251 to EUR 125,000, or one of the two. Legal persons: a fine of EUR 500 to EUR 250,000 | [Law of 2 September 2011, art. 39(3)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| Missing a one-month notification under art. 28(5) | A penalty of EUR 25 to EUR 250 | [Law of 2 September 2011, art. 39(2)](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |
| RCS file not brought up to date within 30 days of the manager's registered request | The manager can: show the file as not up to date from the first day of the 2nd month after the request; issue certificates of the failures from the 3rd month; impose EUR 40 a day from the first day of the 7th month to the last day of the 9th month; strike the file off from the 12th month, which does not dissolve the entity | [RCS law, art. 19-6](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html) |
| RBE entry knowingly not requested in time, or knowingly inaccurate, incomplete or out of date | A fine of EUR 1,250 to EUR 1,250,000 on the registered entity | [RBE law, art. 20](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/01/13/a15/consolide/20250201/fr/html/eli-etat-leg-loi-2019-01-13-a15-consolide-20250201-fr-html.html) |
| SARL with more than 100 partners | It must be converted within 1 year of passing the limit | [Companies law, art. 710-4](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html) |
| A legal person as partner or manager of a SARL-S | Not allowed. A SARL can have a legal person as manager | [Companies law, arts. 720-2 and 720-6](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html); [Guichet.lu, SARL](https://guichet.public.lu/fr/entreprises/creation-developpement/forme-juridique/societe-capitaux/sarl.html) |
| Guichet.lu SARL-S page (last changed 23 July 2019) says the capital is fully paid at formation | The law as amended by the law of 18 May 2026 allows cash contributions to be paid within 12 months. The law prevails | [Companies law, art. 720-4](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html) |
| National of a country outside the EU who wants to settle as self-employed | Sends the permit file together with the residence permit application for self-employed persons, in one file, to the Minister of Immigration | [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html) |
| Lending as a side activity to finance the business's own goods or services | The business needs a permit for its main activity and for the side lending | [Law of 2 September 2011, art. 8octies](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html) |

## Worked cases

### Fees set by law: one founder, SARL-S or SARL

One natural person wants limited liability for a commercial activity and is choosing between a SARL-S and a SARL. Count only the amounts fixed by an official tariff. Both need the EUR 50 permit and an RBE entry at EUR 15 plus 17% VAT. RCS registration costs EUR 14.61 plus 17% VAT for a SARL-S and EUR 105.91 plus 17% VAT for a SARL. The SARL deed is notarial, so the EUR 75 fixed registration duty applies. That gives EUR 84.64 for the SARL-S and EUR 266.46 for the SARL, a difference of EUR 181.82. Not included: the notary's fee for the SARL deed, the registration duty on the privately signed SARL-S deed, and bank or adviser costs. The capital is the company's own money, not a fee: at least EUR 1 for the SARL-S and EUR 12,000 for the SARL, payable within 12 months of formation when contributed in cash.

```oa-check
name: Luxembourg statutory formation fees, SARL-S versus SARL (2026)
inputs:
  permit_fee: 50
  rcs_sarls: 14.61
  rcs_sarl: 105.91
  rbe_entry: 15
  vat_rate: 0.17
  notarial_fixed_duty: 75
steps:
  - rcs_sarls_gross: rcs_sarls * (1 + vat_rate)
  - rcs_sarl_gross: rcs_sarl * (1 + vat_rate)
  - rbe_gross: rbe_entry * (1 + vat_rate)
  - total_sarls: permit_fee + rcs_sarls_gross + rbe_gross
  - total_sarl: permit_fee + rcs_sarl_gross + rbe_gross + notarial_fixed_duty
  - difference: total_sarl - total_sarls
expected:
  rbe_gross: 17.55
  total_sarls: 84.64
  total_sarl: 266.46
  difference: 181.82
```

### Legal reserve in the first profitable year

A SARL with EUR 12,000 of capital and a SARL-S with EUR 1,000 of capital each make a first net profit of EUR 40,000 and have no reserve yet. One twentieth of the profit is EUR 2,000. The SARL stops at one tenth of its capital, EUR 1,200. The SARL-S must go on until capital plus reserve reach EUR 12,000, so its room is EUR 11,000 and the full EUR 2,000 goes to the reserve.

```oa-check
name: Luxembourg legal reserve, SARL versus SARL-S, first profit
inputs:
  net_profit: 40000
  sarl_capital: 12000
  sarls_capital: 1000
  sarls_target: 12000
steps:
  - one_twentieth: net_profit / 20
  - sarl_reserve_cap: sarl_capital / 10
  - sarl_allocation: min(one_twentieth, sarl_reserve_cap)
  - sarls_room: sarls_target - sarls_capital
  - sarls_allocation: min(one_twentieth, sarls_room)
expected:
  one_twentieth: 2000
  sarl_reserve_cap: 1200
  sarl_allocation: 1200
  sarls_room: 11000
  sarls_allocation: 2000
```

## When to refuse or refer

- Do not compute tax, VAT or contributions from this skill. Use the sibling skills named in Scope.
- Do not say an activity is free of the permit because turnover is small or because it is a side activity.
- Refer to the Ministry of the Economy (permits service), the House of Entrepreneurship or a Luxembourg adviser: a home, shared office or other doubtful place of business; a regulated activity (hotels, restaurants and cafés, real estate, transport, travel, security, construction professions); foreign diplomas; a profession under its own law; a non-EU founder; contributions in kind; moving an existing sole trader business into a company; an ASBL that wants to trade.
- Do not promise a start date from the average handling time of permits. The legal limit is the one in art. 31.
- Do not label this skill as checked or approved by an accountant.

## Filing and payment

| Step | Where | Fee | Official source |
|---|---|---|---|
| Business permit | MyGuichet.lu, or post to the Ministry of the Economy | EUR 50 per permit | [Guichet.lu, Autorisation d'établissement](https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html) |
| RCS registration, individual trader | LBR website, electronic filing | EUR 14.61 plus 17% VAT. Strike-off EUR 14.61, other change EUR 10.96, each plus VAT | [LBR, RCS tariffs, version 16.0](https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf) |
| RCS registration, SARL | LBR website | EUR 105.91 plus 17% VAT. Change of articles EUR 54.78, other change EUR 10.96, strike-off EUR 105.91, each plus VAT | [LBR, RCS tariffs, version 16.0](https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf) |
| RCS registration, SARL-S | LBR website | EUR 14.61 plus 17% VAT. Any change EUR 10.96, strike-off EUR 14.61, each plus VAT | [LBR, RCS tariffs, version 16.0](https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf) |
| RCS registration, ASBL | LBR website | EUR 14.61 plus 17% VAT. Any change EUR 10.96, strike-off EUR 14.61, each plus VAT | [LBR, RCS tariffs, version 16.0](https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf) |
| Registration duty collected by the LBR for the State | With the RCS filing of a private deed | EUR 12 per document filed, no VAT | [LBR, RCS tariffs, version 16.0, point 6.1](https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf); [RCS law, art. 22-3](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html) |
| Fixed registration duty on a company formation or a change of articles recorded in a notarial deed | Through the notary | EUR 75 | [Law of 19 December 2008, arts. 1 to 3](https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2008/12/19/n7/jo/fr/html/eli-etat-leg-loi-2008-12-19-n7-jo-fr-html.html); [AED, registration duties owed by companies](https://pfi.public.lu/fr/professionnel/taxe-abonnement/droits.html) |
| RBE entry or change | LBR website | EUR 15 each, plus 17% VAT | [Grand-ducal regulation of 15 February 2019, annex A](https://lbrcontent.public.lu/dam-assets/code-legal/legislation/rbe/fr/rgd-15-02-2019.pdf) |
| Late RCS filing of an entry, deed or document | Added to the filing fee | A surcharge of EUR 50 when filed in the second month following the event, EUR 200 in the third or fourth month, EUR 500 from the fifth month on, each plus 17% VAT | [LBR, RCS tariffs, version 16.0, point 1.4](https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf) |
| Annual accounts filed in time | LBR website | EUR 19 plus 17% VAT. Filed late, a surcharge is added to the filing fee: EUR 50 in the 8th month after the year end, EUR 200 in months 9 to 11, EUR 500 from the 12th month, each plus VAT | [LBR, RCS tariffs, version 16.0, points 1.3 and 1.4](https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf) |
| CCSS entry declaration | CCSS form | No fee stated | [CCSS, S'affilier](https://ccss.public.lu/fr/independants/commencer-arreter-activite/affilier.html) |
| VAT initial declaration | MyGuichet.lu or post to the AED | No fee stated | [Guichet.lu, Inscription à la TVA](https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/impots/inscription-tva.html) |

The late-filing surcharge does not apply to an ASBL or a foundation that regularises its file after a request from the manager of the register (RCS law, art. 19-6(5)).

## Completion checklist

- Legal form chosen, with the reason recorded; for a SARL-S, each partner is a natural person and the one-SARL-S rule is checked with its inherited-share exception and the surety consequences stated in step 1.
- Permit need tested against art. 1 and the exceptions; fixed place, integrity and qualification evidence collected; EUR 50 paid; the required permit is granted before activity, or its lawful tacit grant is established under step 4. A provisional SARL-S number supports the formation/RCS filing sequence only; it is not permission to trade.
- Deed signed in the right form and language; capital subscribed; what is paid and what is still owed recorded with its due date.
- RCS registration requested within 1 month; RBE entry made within 1 month (not for a sole trader).
- CCSS entry declaration within 8 days of the start; VAT start declaration within 15 days where the duty is established, with the franchise conflict held; ACD file opened or chased.
- Permit barcode on stationery, invoices and website; calendar set for accounts filing (companies, and individual traders above EUR 100,000 of turnover), notifications and the tax, VAT and contribution duties in the sibling skills.
- On closing a sole trader: the Minister told within 1 month, the CCSS exit declaration within 8 days, the AED cessation declaration within 15 days and the RCS strike-off. For a company, establish the dissolution decision in the required form, the three certificates for the specified one-shareholder route, and actual liquidation completion or a separately verified special route before the corresponding closure filing; establish the company-specific cessation declarations and dates separately.

## Mistakes to avoid

- **11 December 2026:** a provisional SARL-S filing number is not a trading permit; inherited shares are an exception to the one-SARL-S restriction; dissolution does not itself finish liquidation. Keep an unresolved VAT-franchise classification or company closing route non-usable rather than filling it with the sole-trader rules.

## Sources

| Source | URL | Read on |
|---|---|---|
| Law of 2 September 2011 on access to the professions of craftsman, trader, industrialist and certain liberal professions, Legilux consolidation applicable 20 November 2026 (arts. 1, 3 to 10, 12, 14 to 31, 32, 33, 39) | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2011/09/02/n1/consolide/20261120/fr/html/eli-etat-leg-loi-2011-09-02-n1-consolide-20261120-fr-html.html | 2026-12-04 |
| Law of 10 August 1915 on commercial companies, Legilux consolidation applicable 2 June 2026 (arts. 100-3, 100-4, 100-12, 710-1 to 710-6, 710-23, 720-1 to 720-6, 1010-1, 1010-9, 1100-1 and 1100-15; core read 4 December, additional targeted retained-copy read 11 December) | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/1915/08/10/n1/consolide/20260602/fr/html/eli-etat-leg-loi-1915-08-10-n1-consolide-20260602-fr-html.html | 2026-12-04 |
| Law of 19 December 2002 on the trade and companies register and on accounting and annual accounts, Legilux consolidation applicable 23 December 2025 (arts. 1, 3, 15, 16, 17, 19-6, 22-2, 22-3, 25, 75) | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2002/12/19/n1/consolide/20251223/fr/html/eli-etat-leg-loi-2002-12-19-n1-consolide-20251223-fr-html.html | 2026-12-04 |
| Law of 13 January 2019 creating a register of beneficial owners, Legilux consolidation applicable 1 February 2025 (arts. 1, 4, 20) | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2019/01/13/a15/consolide/20250201/fr/html/eli-etat-leg-loi-2019-01-13-a15-consolide-20250201-fr-html.html | 2026-12-04 |
| Grand-ducal regulation of 15 February 2019 on RBE registration and fees, annex A (LBR copy) | https://lbrcontent.public.lu/dam-assets/code-legal/legislation/rbe/fr/rgd-15-02-2019.pdf | 2026-12-04 |
| Law of 7 August 2023 on non-profit associations and foundations, Mémorial A 592 (arts. 1, 2, 5) | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2023/08/07/a592/jo/fr/pdfa/eli-etat-leg-loi-2023-08-07-a592-jo-fr-pdfa.pdf | 2026-12-04 |
| Law of 19 December 2008 on registration duties on company deeds (arts. 1 to 3) | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2008/12/19/n7/jo/fr/html/eli-etat-leg-loi-2008-12-19-n7-jo-fr-html.html | 2026-12-04 |
| Grand-ducal regulation of 1 December 2009 on declaring the start, change and end of an activity for VAT, Legilux consolidation applicable 1 July 2021 (arts. 1, 2, 5) | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2009/12/01/n7/consolide/20210701/fr/html/eli-etat-leg-rgd-2009-12-01-n7-consolide-20210701-fr-html.html | 2026-12-04 |
| Grand-ducal regulation of 29 March 2013 amending VAT regulations (art. 16) | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2013/03/29/n1/jo/fr/html/eli-etat-leg-rgd-2013-03-29-n1-jo-fr-html.html | 2026-12-04 |
| Commercial Code, Legilux consolidation of 3 August 2026. Read for art. 13 (individual traders with turnover up to EUR 100,000) | https://data.legilux.public.lu/filestore/eli/etat/leg/code/commerce/20260803/fr/pdf/eli-etat-leg-code-commerce-20260803-fr-pdf.pdf | 2026-12-04 |
| Guichet.lu, Dépôt des comptes annuels. Read for who must file annual accounts | https://guichet.public.lu/fr/entreprises/gestion-juridique-comptabilite/registre-commerce/depots-publications/depot-comptes-annuels.html | 2026-12-04 |
| LBR, RCS tariffs, version 16.0. Read for points 1.1, 1.3, 1.4 and 6.1 | https://lbrcontent.public.lu/dam-assets/informations/fr/tarifs-rcs.pdf | 2026-12-04 |
| LBR, brochure on the SARL-S filing formalities, version 4.0. Read for the registration procedure, the name check and the provisional permit number | https://www.lbr.lu/mjrcs/jsp/webapp/static/mjrcs/fr/mjrcs/pdf/Brochure_SARLS.pdf | 2026-12-04 |
| AED, registration duties owed by companies (page updated 9 August 2021). Read for the EUR 75 fixed duty | https://pfi.public.lu/fr/professionnel/taxe-abonnement/droits.html | 2026-12-04 |
| CCSS, S'affilier (self-employed). Read for the 8-day entry declaration and the form used by partner-managers | https://ccss.public.lu/fr/independants/commencer-arreter-activite/affilier.html | 2026-12-04 |
| Guichet.lu, Autorisation d'établissement (page changed 14 July 2025). Read for who applies, special cases, the fee, how to apply and the barcode | https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/autorisation-etablissement.html | 2026-12-04 |
| Guichet.lu, Honorabilité professionnelle. Read for the documents to attach | https://guichet.public.lu/fr/entreprises/creation-developpement/autorisation-etablissement/autorisation-honorabilite/honorabilite.html | 2026-12-04 |
| Guichet.lu, Entreprise individuelle (page changed 12 July 2019). Read for capital, creation and liability | https://guichet.public.lu/fr/entreprises/creation-developpement/forme-juridique/entreprise-individuelle-societe-personnes/entreprise-individuelle.html | 2026-12-04 |
| Guichet.lu, SARL. Read for the legal person as manager | https://guichet.public.lu/fr/entreprises/creation-developpement/forme-juridique/societe-capitaux/sarl.html | 2026-12-04 |
| Guichet.lu, SARL-S (page changed 23 July 2019). Read for the change of form above EUR 12,000 and the capital wording | https://guichet.public.lu/fr/entreprises/creation-developpement/forme-juridique/societe-capitaux/sarl-s.html | 2026-12-04 |
| Guichet.lu, Inscription à la TVA (page changed 17 February 2025). Read for the deadline, the bank account and the initial declaration | https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/impots/inscription-tva.html | 2026-12-04 |
| Guichet.lu, registration for income tax (page changed 29 June 2016). Read for how the ACD file is opened | https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/impots/enregistrement-impot-revenu.html | 2026-12-04 |
| Guichet.lu, affiliation of a self-employed person (page changed 20 October 2020). Read for managers treated as self-employed | https://guichet.public.lu/fr/entreprises/creation-developpement/obligations-fiscales-sociales/securite-sociale/affiliation-independant.html | 2026-12-04 |
| Guichet.lu, Cessation d'activité d'un commerçant (page changed 17 February 2025). Read for the closing steps and deadlines | https://guichet.public.lu/fr/entreprises/creation-developpement/cessation-activite/depart-chef-entreprise/cessation-commercant.html | 2026-12-04 |

Topic outline adapted from the Luxembourg skills by BravoLisa (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/; text rewritten and every figure re-read from the official sources above). Tax and accounting knowledge: BravoLisa - https://bravolisa.lu

**Not yet confirmed: non-usable holds.** Do not decide any unresolved entitlement, exemption, classification, deadline or transaction below from a job title, turnover, an old form or a missing client answer alone. Ask one of our partner accountants to settle the missing legal condition before using that result. The ordinary rules already stated remain usable only within their verified conditions.

Not yet confirmed: (1) the grand-ducal regulation that fixes the permit fee at EUR 50 was not found; the amount is taken from Guichet.lu and the law gives only the EUR 24 to EUR 2,500 range. (2) Guichet.lu's VAT registration page still lists businesses under the franchise under optional registration, while the 2013 regulation deleted their discharge from the 15-day declaration; confirm with the AED before telling a franchise business it need not declare. (3) Whether the EUR 12 registration duty is charged on an individual trader's own registration request, and which duty a privately signed SARL-S deed bears in practice. (4) Whether a craft sole trader who only provides services counts as a trader who must register with the RCS; liberal professionals working in their own name are not on the art. 1 list. (5) Whether a private home or a shared office meets the five elements of a fixed place of business. (6) Whether translators, interpreters, graphic and web designers and similar providers fall under the commercial permit, a craft list or no permit. (7) The notarial-act requirement is now answered in step 1; the full conversion procedure, capital, resolutions, reports, publication and tax treatment still require independent confirmation for the actual transaction. (8) How much commercial activity an ASBL may carry on. (9) Chamber of Commerce and Chamber of Trades membership contributions for a new business. (10) Notary fees and the valuation of contributions in kind. (11) Guichet.lu also lists non-use of a permit for more than 2 years from its issue as a ground of lapse, which art. 28(6) does not contain. (12) A bill to replace the prior permit with an online notification for activities without a qualification condition was reported as pending; the law read on 4 December 2026 still requires the permit before the activity. (13) Whether a holder of an EU Blue Card can be the manager on whom a company's permit rests. (14) The exclusion of SARL-S as destination under the general transformation routes is now answered in step 1; no alternative transaction or special route is approved here.
