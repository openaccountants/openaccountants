---
name: portugal-bookkeeping
description: "Utilize esta skill sempre que lhe forem colocadas questões sobre contabilidade portuguesa no ano de 2026, plano de contas SNC (Portaria 218/2015), normas NCRF, NCRF-PE e NC-ME, categorias de dimensão com os novos limites de 2026 (DL 126-B/2025), demonstrações financeiras (Portaria 220/2015), regras fiscais de depreciação (DR 25/2009, CIRC 29.º a 34.º), tributação autónoma, regime simplificado da Categoria B (CIRS 28.º e 31.º), faturação com programa certificado, comunicação de faturas (dia 5), SAF-T (PT), IES até 15 de julho e conservação por 10 anos. Active perante \"contabilidade Portugal\", \"SNC\", \"código de contas\", \"microentidade\", \"NC-ME\", \"IES\", \"SAF-T(PT)\", \"contabilista certificado\", \"regime simplificado\", \"contabilidade organizada\". Trigger also on, \"Portuguese bookkeeping\", \"Portugal accounting\", \"SNC chart of accounts\", \"Portuguese GAAP\", \"SAF-T Portugal\". Fora de âmbito, cálculo do IRC (pt-corporate-tax), IRS (pt-income-tax), IVA (portugal-vat-return), Segurança Social (pt-s"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/portugal-bookkeeping"
  jurisdiction: "PT"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# Portugal Bookkeeping

## Scope

**Unresolved filing conditions.** Check with a partner accountant whether the 2027 State Budget has changed the accounting SAF-T start, the valuation of stock for 2026 or the treatment of PDF invoices after 2026. Confirm which of the IES obligations apply to the entity. The worked cases cannot decide these questions.

This skill covers bookkeeping in Portugal for 2026: the SNC chart of accounts (Código de Contas, Portaria 218/2015), revenue recognition, expense classification and the IRC adjustments that follow from it (non-deductible costs, autonomous taxes, depreciation), the profit and loss and balance sheet models, bank reconciliation, the micro and small entity simplifications, SAF-T(PT), retention, and the link to the tax skills.

Who is in: entities within the SNC and self-employed people whose applicable accounting obligations require it. Determine SNC scope separately from the IRS simplified-regime test: the individual commercial/industrial/agricultural SNC exemption uses a three-year average of net turnover, not merely the prior-year category B figure. IFRS reporters, banks and insurers and public-sector entities require their own framework. For simplified-regime category B tax records, use (`pt-income-tax`). Annual accounts are in `portugal-financial-statements`; invoicing is in `portugal-einvoice`.

### Quick reference

**Referência Rápida** (ano de 2026)

| Campo | Valor |
| --- | --- |
| Período de tributação | Ano civil (CIRC art. 8.º, n.º 1). As pessoas coletivas podem adotar outro período anual, que coincida com o período de prestação de contas e se mantenha pelo menos 5 períodos imediatos; a limitação tem a exceção de entrada em grupo consolidado cuja mãe adota período diferente (art. 8.º, n.os 2 e 3) |
| Normas contabilísticas | SNC (Sistema de Normalização Contabilística, DL 158/2009): NCRF (28 normas), NCRF-PE (pequenas entidades), NC-ME (microentidades) |
| Plano de contas padrão | Código de Contas (Portaria n.º 218/2015), de aplicação obrigatória para as entidades sujeitas ao SNC, para períodos iniciados em ou após 1 de janeiro de 2016 |
| Modelos de demonstrações financeiras | Portaria n.º 220/2015 |
| Organismo normalizador | CNC (Comissão de Normalização Contabilística) |
| Principal legislação | DL 158/2009 (republicado pelo DL 98/2015; limites de dimensão alterados pelo DL 126-B/2025 a partir de 2026); Portarias 218/2015 e 220/2015; DL 28/2019 (faturas e conservação); DL 198/2012 (comunicação de faturas e de inventários) |
| Classificação de atividade | CAE (Classificação Portuguesa das Atividades Económicas) |
| Ficheiro normalizado | SAF-T (PT) (Portaria 321-A/2007). A comunicação mensal de faturas pode fazer-se por ficheiro SAF-T (PT) de faturação. O SAF-T (PT) da contabilidade aplica-se aos períodos de 2027 e seguintes, a entregar em 2028 ou em períodos seguintes (Lei 73-A/2025, art. 95.º, n.º 2); o Orçamento do Estado para 2027 pode alterar estas datas |
| Obrigação de relato anual | IES eletrónica: regra ordinária até 15 de julho do ano seguinte (período de 2026: 15 de julho de 2027), mesmo não útil; período não civil: dia 15 do 7.º mês; confirmar prazos de cessação e extensões válidas (CIRC art. 121.º) |
| Autoridade tributária | AT (Autoridade Tributária e Aduaneira) |
| Ordem profissional | OCC (Ordem dos Contabilistas Certificados) |
| Contabilista certificado | As entidades que possuam ou devam possuir contabilidade organizada precisam de um contabilista certificado: só ele pode assumir a responsabilidade técnica e assinar as demonstrações financeiras e as declarações fiscais (Estatuto da OCC, art. 10.º, n.º 1, al. b)) |
| Atraso máximo na contabilidade | 90 dias, contados do último dia do mês a que as operações respeitam (CIRC art. 123.º, n.º 3) |
| Período de conservação de documentos | IVA: 10 anos civis subsequentes; para registos/documentos de regularizações de bens de investimento do art. 51.º, contar da última regularização dos arts. 24.º/25.º; verificar ainda o DL 28/2019 e prazos especiais |

## Ask the client first

- Company, other entity, or self-employed person? If self-employed, simplified regime or organised accounts (and was gross income above EUR 200,000)?
- Size category for the period (micro, small, medium, large) and the standard used (NC-ME, NCRF-PE, NCRF)?
- Does the business own or lease passenger cars, and at what purchase cost?
- Mainland, Azores or Madeira (VAT rates differ)?
- Employees on payroll, and who is the contabilista certificado?

## Rates, bands and thresholds

Figures below were found on 2026-11-14 on the Portal das Finanças, the CNC, the Diário da República PDF of Decreto Regulamentar 25/2009 and the Segurança Social guides listed under Sources. The two social security rows now link to GOV.PT and to Decreto-Lei 2/2018, read on 2026-12-24. Tax rates are owned by `pt-corporate-tax`, `portugal-vat-return` and `pt-social-contributions`; they appear here because bookkeeping entries depend on them.

| Item | Figure | Tax year | Source |
| --- | --- | --- | --- |
| Category B simplified regime: yearly gross income not above | EUR 200,000 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs28.aspx |
| Maximum delay in organised accounts | 90 days from the end of the month | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc123.aspx |
| Retention of books and supporting documents | 10 years | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva52.aspx |
| IES ordinary deadline for the 2026 calendar year | 15 July 2027, even if not a working day; valid extensions prevail | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc121.aspx |
| IRC general rate, periods starting in 2026 / SME rate on the first EUR 50,000 | 19% / 15% | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx |
| Autonomous tax: representation expenses | 10% | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc88.aspx |
| Autonomous tax: car costs, purchase cost below EUR 37,500 / EUR 37,500 to below EUR 45,000 / EUR 45,000 or more | 8% / 25% / 32% | 2026 | same |
| Autonomous tax: undocumented expenses | 50% (70% for exempt or non-commercial entities) | 2026 | same |
| Depreciation: computers and software (DR 25/2009, codes 2240 and 2440) | 33.33% a year | 2026 | https://files.diariodarepublica.pt/1s/2009/09/17800/0627006285.pdf |
| VAT return / VAT payment, monthly and quarterly | 20th / 25th of the 2nd month after the period. June and the second quarter: 20 September / 25 September | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva41.aspx and https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva27.aspx |
| VAT rates, mainland: reduced / intermediate / standard | 6% / 13% / 23% | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva18.aspx |
| Social security, employees of for-profit entities: employer / employee | 23.75% / 11% | 2026 | https://www.gov.pt/servicos/obter-informacoes-sobre-as-contribuicoes-para-a-seguranca-social-pagamento-de-entidade-empregadora-por-trabalhador-por-conta-de-outrem |
| Social security, self-employed: general / sole traders and EIRL holders whose activity is exclusively commercial or industrial and declared as such (see Segurança Social below) | 21.4% / 25.2% | 2026 | https://files.diariodarepublica.pt/1s/2018/01/00600/0023800242.pdf |

## The method, step by step


1. **Set the regime.** Confirm the entity is within SNC/CIRC123 or the applicable individual rules and identify the contabilista certificado responsible. For category B, check the prior-period EUR 200,000 test, current option and exit history under CIRS28; separately establish any SNC exemption. A current income estimate alone does not determine the regime.
2. **Use the Código de Contas** (Portaria 218/2015) and the size-category standard; keep entries no more than 90 days behind (CIRC art. 123(3)).
3. **Book revenue and expenses** under the rules below, flagging non-deductible items and autonomous-tax items (CIRC arts 23-A and 88) for the Modelo 22.
4. **Depreciate** fixed assets using the applicable accounting method and tax limits; distinguish NC-ME straight-line accounting from any permitted tax declining-balance method below.
5. **Reconcile** bank accounts monthly and send the monthly invoice data (SAF-T(PT) or real time) by the 5th (`portugal-einvoice`).
6. **Close the year**: prepare the statements in the Portaria 220/2015 models, file the IES by the applicable following-year deadline, and keep everything for 10 years.

### Plano de Contas Padrão (Código de Contas SNC)

O Código de Contas da Portaria n.º 218/2015 é obrigatório para as entidades sujeitas ao SNC e está estruturado em 8 classes. As contas abaixo seguem a numeração e as designações da Portaria. Algumas contas não existem para as microentidades (ex.: 37 Ativos biológicos) e a Portaria assinala-o no Quadro Síntese. Usar a Portaria com a [Declaração de Retificação 41-A/2015](https://files.diariodarepublica.pt/1s/2015/09/18401/0000200002.pdf), que corrige, entre outras, as designações das contas 61 e 6811: a conta 6811 é «Impostos diretos». Distinguir as subcontas internas da entidade do Código publicado.

A tabela seguinte mostra contas de base, não uma lista automaticamente utilizável por toda microentidade. Aplicar os ajustamentos específicos da Portaria: entre outros, as contas 37, 42, 46, 57, 66, 77, 274 e 8122 não são contas de base aplicáveis às ME; a conta 14 tem a designação simplificada «Outros». A existência de um código não decide a norma de reconhecimento nem a dedução fiscal.

#### Classe 1: Meios Financeiros Líquidos

**Classe 1: Meios Financeiros Líquidos**

| Código | Conta | Descrição |
| --- | --- | --- |
| 11 | Caixa | Caixa (numerário) |
| 12 | Depósitos à ordem | Contas bancárias à ordem |
| 13 | Outros depósitos bancários | Outros depósitos bancários (a prazo) |
| 14 | Outros instrumentos financeiros | Derivados, instrumentos detidos para negociação e outros ativos e passivos financeiros ("Outros" para as microentidades) |

#### Classe 2: Contas a Receber e a Pagar

**Classe 2: Contas a Receber e a Pagar**

| Código | Conta | Descrição |
| --- | --- | --- |
| 21 | Clientes | Clientes (contas a receber comerciais) |
| 211 | Clientes c/c | Clientes, conta corrente |
| 2111 | Clientes gerais | Clientes gerais |
| 212 | Clientes, títulos a receber | Letras a receber |
| 218 | Adiantamentos de clientes | Adiantamentos de clientes |
| 219 | Perdas por imparidade acumuladas | Perdas por imparidade acumuladas |
| 22 | Fornecedores | Fornecedores (contas a pagar comerciais) |
| 221 | Fornecedores c/c | Fornecedores, conta corrente |
| 222 | Fornecedores, títulos a pagar | Letras a pagar |
| 225 | Faturas em receção e conferência | Faturas em receção e conferência |
| 228 | Adiantamentos a fornecedores | Adiantamentos a fornecedores |
| 23 | Pessoal | Contas do pessoal |
| 231 | Remunerações a pagar | Remunerações a pagar |
| 232 | Adiantamentos | Adiantamentos ao pessoal |
| 24 | Estado e outros entes públicos | Estado e outros entes públicos |
| 241 | Imposto sobre o rendimento | Debitada pelos pagamentos e retenções sofridas; creditada no fim do período pelo imposto estimado. A Portaria não fixa subcontas; a entidade pode subdividir |
| 242 | Retenção de impostos sobre rendimentos | Imposto retido na fonte a terceiros (IRS/IRC), subdivisível pela natureza dos rendimentos |
| 243 | Imposto sobre o valor acrescentado (IVA) | IVA |
| 2431 | IVA: Suportado | IVA suportado |
| 2432 | IVA: Dedutível | IVA dedutível |
| 2433 | IVA: Liquidado | IVA liquidado |
| 2434 | IVA: Regularizações | IVA, regularizações |
| 2435 | IVA: Apuramento | IVA, apuramento |
| 2436 | IVA: A pagar | IVA a pagar |
| 2437 | IVA: A recuperar | IVA a recuperar |
| 2438 | IVA: Reembolsos pedidos | IVA, reembolsos pedidos |
| 2439 | IVA: Liquidações oficiosas | IVA, liquidações oficiosas |
| 244 | Outros impostos | Outros impostos |
| 245 | Contribuições para a Segurança Social | Contribuições para a Segurança Social |
| 246 | Tributos das autarquias locais | Tributos das autarquias locais |
| 25 | Financiamentos obtidos | Financiamentos obtidos (empréstimos) |
| 251 | Instituições de crédito e sociedades financeiras | Empréstimos bancários |
| 26 | Acionistas/sócios | Acionistas/sócios |
| 27 | Outras contas a receber e a pagar | Outras contas a receber e a pagar |
| 271 | Fornecedores de investimentos | Fornecedores de investimentos (credores de capex) |
| 272 | Devedores e credores por acréscimos (periodização económica) | Acréscimos de rendimentos e de gastos |
| 274 | Impostos diferidos | Impostos diferidos |
| 278 | Outros devedores e credores | Outros devedores e credores |
| 28 | Diferimentos | Gastos a reconhecer e rendimentos a reconhecer |
| 29 | Provisões | Provisões |

#### Classe 3: Inventários e Ativos Biológicos

**Classe 3: Inventários e Ativos Biológicos**

| Código | Conta | Descrição |
| --- | --- | --- |
| 31 | Compras | Compras |
| 311 | Mercadorias | Compras de mercadorias para revenda |
| 312 | Matérias-primas, subsidiárias e de consumo | Compras de matérias |
| 317 | Devoluções de compras | Devoluções de compras |
| 318 | Descontos e abatimentos em compras | Descontos e abatimentos em compras |
| 32 | Mercadorias | Mercadorias (existências) |
| 33 | Matérias-primas, subsidiárias e de consumo | Matérias (existências) |
| 34 | Produtos acabados e intermédios | Produtos acabados e intermédios |
| 35 | Subprodutos, desperdícios, resíduos e refugos | Subprodutos e desperdícios |
| 36 | Produtos e trabalhos em curso | Produção em curso |
| 37 | Ativos biológicos | Ativos biológicos (conta inexistente para as microentidades) |
| 38 | Reclassificação e regularização de inventários e ativos biológicos | Nas ME: reclassificação e regularização de inventários |
| 39 | Adiantamentos por conta de compras | Adiantamentos por conta de compras |

#### Classe 4: Investimentos (Ativos Fixos)

**Classe 4: Investimentos (Ativos Fixos)**

| Código | Conta | Descrição |
| --- | --- | --- |
| 41 | Investimentos financeiros | Investimentos financeiros |
| 42 | Propriedades de investimento | Propriedades de investimento |
| 43 | Ativos fixos tangíveis | Ativos fixos tangíveis |
| 431 | Terrenos e recursos naturais | Terrenos e recursos naturais |
| 432 | Edifícios e outras construções | Edifícios e outras construções |
| 433 | Equipamento básico | Equipamento básico (maquinaria) |
| 434 | Equipamento de transporte | Equipamento de transporte (viaturas) |
| 435 | Equipamento administrativo | Equipamento administrativo (escritório/informática) |
| 436 | Equipamentos biológicos | Equipamentos biológicos |
| 437 | Outros ativos fixos tangíveis | Outros ativos fixos tangíveis |
| 438 | Depreciações acumuladas | Depreciações acumuladas |
| 439 | Perdas por imparidade acumuladas | Perdas por imparidade acumuladas |
| 44 | Ativos intangíveis | Ativos intangíveis |
| 441 | Goodwill | Goodwill |
| 442 | Projetos de desenvolvimento | Projetos de desenvolvimento |
| 443 | Programas de computador | Programas de computador |
| 444 | Propriedade industrial | Propriedade industrial (patentes, marcas) |
| 446 | Outros ativos intangíveis | Outros ativos intangíveis |
| 448 | Amortizações acumuladas | Amortizações acumuladas |
| 449 | Perdas por imparidade acumuladas | Perdas por imparidade acumuladas |
| 45 | Investimentos em curso | Investimentos em curso |
| 46 | Ativos não correntes detidos para venda | Ativos não correntes detidos para venda |

#### Classe 5: Capital, Reservas e Resultados Transitados

**Classe 5: Capital, Reservas e Resultados Transitados**

| Código | Conta | Descrição |
| --- | --- | --- |
| 51 | Capital subscrito | Capital social |
| 52 | Ações (quotas) próprias | Ações (quotas) próprias |
| 53 | Outros instrumentos de capital próprio | Outros instrumentos de capital próprio (ex.: prestações suplementares) |
| 54 | Prémios de emissão | Prémios de emissão |
| 55 | Reservas | Reservas |
| 551 | Reservas legais | Reservas legais |
| 552 | Outras reservas | Outras reservas |
| 56 | Resultados transitados | Resultados transitados |
| 57 | Ajustamentos em ativos financeiros | Ajustamentos em ativos financeiros |
| 58 | Excedentes de revalorização de ativos fixos tangíveis e intangíveis | Excedentes de revalorização |
| 59 | Outras variações no capital próprio | Outras variações no capital próprio |

#### Classe 6: Gastos

**Classe 6: Gastos**

| Código | Conta | Descrição |
| --- | --- | --- |
| 61 | Custo das mercadorias vendidas e das matérias consumidas (CMVMC) | Designação fixada pela Declaração de Retificação 41-A/2015 |
| 62 | Fornecimentos e serviços externos (FSE) | Fornecimentos e serviços externos |
| 621 | Subcontratos | Subcontratos |
| 622 | Serviços especializados | Serviços especializados |
| 6221 | Trabalhos especializados | Trabalhos especializados (contabilidade, jurídicos, informáticos, etc.) |
| 6222 | Publicidade e propaganda | Publicidade e propaganda |
| 6223 | Vigilância e segurança | Vigilância e segurança |
| 6224 | Honorários | Honorários |
| 6225 | Comissões | Comissões |
| 6226 | Conservação e reparação | Manutenção e reparação |
| 6228 | Outros | Outros serviços especializados |
| 623 | Materiais | Materiais |
| 6231 | Ferramentas e utensílios de desgaste rápido | Ferramentas de desgaste rápido |
| 6232 | Livros e documentação técnica | Livros e documentação técnica |
| 6233 | Material de escritório | Material de escritório |
| 6234 | Artigos para oferta | Artigos para oferta |
| 624 | Energia e fluidos | Energia e fluidos |
| 6241 | Eletricidade | Eletricidade |
| 6242 | Combustíveis | Combustíveis |
| 6243 | Água | Água |
| 625 | Deslocações, estadas e transportes | Deslocações, estadas e transportes |
| 6251 | Deslocações e estadas | Deslocações e estadas |
| 6252 | Transportes de pessoal | Transportes de pessoal |
| 6253 | Transportes de mercadorias | Transportes de mercadorias |
| 626 | Serviços diversos | Serviços diversos |
| 6261 | Rendas e alugueres | Rendas e alugueres |
| 6262 | Comunicação | Comunicações (telecomunicações) |
| 6263 | Seguros | Seguros |
| 6264 | Royalties | Royalties |
| 6265 | Contencioso e notariado | Contencioso e notariado |
| 6266 | Despesas de representação | Despesas de representação |
| 6267 | Limpeza, higiene e conforto | Limpeza, higiene e conforto |
| 6268 | Outros serviços | Outros serviços |
| 63 | Gastos com o pessoal | Gastos com o pessoal |
| 631 | Remunerações dos órgãos sociais | Remunerações dos órgãos sociais |
| 632 | Remunerações do pessoal | Remunerações do pessoal |
| 633 | Benefícios pós-emprego | Benefícios pós-emprego |
| 634 | Indemnizações | Indemnizações |
| 635 | Encargos sobre remunerações | Encargos sobre remunerações (Segurança Social a cargo da entidade empregadora) |
| 636 | Seguros de acidentes no trabalho e doenças profissionais | Seguros de acidentes de trabalho |
| 637 | Gastos de ação social | Gastos de ação social |
| 638 | Outros gastos com o pessoal | Outros gastos com o pessoal |
| 64 | Gastos de depreciação e de amortização | Gastos de depreciação e amortização |
| 641 | Propriedades de investimento | Depreciação, propriedades de investimento |
| 642 | Ativos fixos tangíveis | Depreciação, ativos fixos tangíveis |
| 643 | Ativos intangíveis | Amortização, ativos intangíveis |
| 65 | Perdas por imparidade | Perdas por imparidade |
| 66 | Perdas por reduções de justo valor | Perdas por reduções de justo valor |
| 67 | Provisões do período | Provisões do período |
| 68 | Outros gastos | Outros gastos |
| 681 | Impostos | Impostos (ex.: IMI, imposto do selo) |
| 6811 | Impostos diretos | Impostos diretos |
| 6812 | Impostos indiretos | Impostos indiretos |
| 6813 | Taxas | Taxas |
| 682 | Descontos de pronto pagamento concedidos | Descontos de pronto pagamento concedidos |
| 683 | Dívidas incobráveis | Dívidas incobráveis |
| 684 | Perdas em inventários | Perdas em inventários (sinistros, quebras) |
| 686 | Gastos nos restantes investimentos financeiros | Gastos nos restantes investimentos financeiros |
| 687 | Gastos em investimentos não financeiros | Gastos em investimentos não financeiros |
| 688 | Outros | Outros gastos diversos (ex.: multas, donativos) |
| 69 | Gastos de financiamento | Gastos de financiamento |
| 691 | Juros suportados | Juros suportados |
| 692 | Diferenças de câmbio desfavoráveis | Diferenças de câmbio desfavoráveis |
| 698 | Outros gastos de financiamento | Outros gastos de financiamento (ex.: comissões de financiamento) |

#### Classe 7: Rendimentos

**Classe 7: Rendimentos**

| Código | Conta | Descrição |
| --- | --- | --- |
| 71 | Vendas | Vendas de mercadorias e produtos |
| 72 | Prestações de serviços | Prestações de serviços |
| 73 | Variações nos inventários da produção | Variações nos inventários da produção |
| 74 | Trabalhos para a própria entidade | Trabalhos para a própria entidade (capitalizados) |
| 75 | Subsídios à exploração | Subsídios à exploração |
| 76 | Reversões | Reversões de imparidades e provisões |
| 77 | Ganhos por aumentos de justo valor | Ganhos por aumentos de justo valor |
| 78 | Outros rendimentos | Outros rendimentos |
| 781 | Rendimentos suplementares | Rendimentos suplementares |
| 782 | Descontos de pronto pagamento obtidos | Descontos de pronto pagamento obtidos |
| 783 | Recuperação de dívidas a receber | Recuperação de dívidas a receber |
| 784 | Ganhos em inventários | Ganhos em inventários |
| 786 | Rendimentos nos restantes ativos financeiros | Rendimentos nos restantes ativos financeiros |
| 787 | Rendimentos em investimentos não financeiros | Rendimentos em investimentos não financeiros (ex.: mais-valias de ativos fixos) |
| 788 | Outros | Outros rendimentos |
| 79 | Juros, dividendos e outros rendimentos similares | Juros obtidos, dividendos e rendimentos similares |

#### Classe 8: Resultados

**Classe 8: Resultados**

| Código | Conta | Descrição |
| --- | --- | --- |
| 81 | Resultado líquido do período | Resultado líquido do período |
| 811 | Resultado antes de impostos | Resultado antes de impostos |
| 812 | Imposto sobre o rendimento do período | Imposto sobre o rendimento do período |
| 8121 | Imposto estimado para o período | Imposto corrente estimado |
| 8122 | Imposto diferido | Imposto diferido |
| 818 | Resultado líquido | Resultado líquido |
| 89 | Dividendos antecipados | Dividendos antecipados |

### Reconhecimento do Rédito

#### Base de Caixa vs Base de Acréscimo

**Base de Caixa vs Base de Acréscimo**

| Tipo de entidade | Base | Notas |
| --- | --- | --- |
| Entidades sujeitas ao SNC | Acréscimo (obrigatória) | Para efeitos fiscais, os rendimentos e gastos são imputáveis ao período em que são obtidos ou suportados, independentemente do recebimento ou pagamento (CIRC art. 18.º, n.º 1) |
| Microentidades (NC-ME) | Acréscimo | A NC-ME simplifica a mensuração, mas mantém o acréscimo (gastos reconhecidos quando surge a diminuição de benefícios, NC-ME 3.6) |
| Pessoas singulares com atividade comercial, industrial ou agrícola e volume de negócios médio dos últimos 3 anos até 200.000 EUR | Fora do SNC | Dispensadas do SNC (DL 158/2009, art. 10.º, n.º 1). Deixam de estar dispensadas no período seguinte àquele em que o limite é ultrapassado (art. 10.º, n.º 5) |
| Trabalhadores independentes (Categoria B do IRS) | Regime simplificado ou contabilidade organizada | O regime simplificado aplica coeficientes aos rendimentos; a contabilidade organizada segue o acréscimo |

#### Regras-Chave

- **Rédito da venda de bens**: Reconhecido apenas quando cumulativamente passam os riscos e vantagens significativos ao comprador, não se mantém envolvimento de gestão/controlo efetivo, o rédito e os custos são mensuráveis com fiabilidade e são prováveis os benefícios económicos (NCRF 20, § 14; NC-ME 12.4). Para efeitos fiscais, considera-se em geral realizado na data da entrega ou expedição ou, se anterior, na da transferência de propriedade (CIRC art. 18.º, n.º 3, al. a)).
- **Rédito de prestação de serviços**: Na NC-ME, pela fase de acabamento apenas se forem fiavelmente mensuráveis o rédito, a fase de acabamento e os custos incorridos/para concluir, e se forem prováveis os benefícios económicos (12.5); se o desfecho não puder ser estimado com fiabilidade, só até aos gastos reconhecidos que sejam recuperáveis (12.6). Fiscalmente, na data de conclusão do serviço, exceto serviços continuados ou com mais de um ato, que são imputados proporcionalmente à execução (CIRC art. 18.º, n.º 3, al. b)).
- **NC-ME (microentidades)**: Aplica as mesmas condições de reconhecimento: bens quando os riscos e vantagens passam ao comprador; serviços pela fase de acabamento (NC-ME 12.4 a 12.6).
- **IVA e prazo da fatura**: Distinguir o facto gerador do art. 7.º da exigibilidade do art. 8.º do CIVA: havendo obrigação de faturar, em regra a exigibilidade ocorre na emissão tempestiva, no fim do prazo se a fatura for tardia, ou no recebimento antecipado, pelo montante recebido. O art. 36.º prevê o 5.º dia útil seguinte ao facto gerador; nas prestações intracomunitárias de serviços abrangidas pela alínea b), o dia 15 do mês seguinte; no pagamento antecipado ou coincidente com o facto gerador, a data do recebimento. IVA de caixa e operações especiais seguem os seus próprios testes; usar portugal-vat-return e portugal-einvoice, sem decidir pela data do extrato bancário.

#### Regime Simplificado para Trabalhadores Independentes (Categoria B do IRS)

- **Limite do regime simplificado**: 200.000 EUR de rendimentos da categoria B no período de tributação anterior  _(artigo 28.º, n.º 2, do CIRS)_
- **Coeficiente 0,75**: Rendimentos das atividades profissionais da tabela do artigo 151.º do CIRS  _(artigo 31.º, n.º 1, al. b), do CIRS)_
- **Coeficiente 0,15**: Vendas de mercadorias e produtos, operações com criptoativos (exceto mineração), e serviços de restauração, bebidas e hotelaria (com exceções para o alojamento local)  _(artigo 31.º, n.º 1, al. a), do CIRS)_
- **Coeficiente 0,35**: Prestações de serviços não previstas nas alíneas anteriores  _(artigo 31.º, n.º 1, al. c), do CIRS)_
- **Coeficiente 0,10**: Subsídios destinados à exploração e restantes rendimentos da categoria B não previstos nas outras alíneas (não se aplica às prestações de serviços)  _(artigo 31.º, n.º 1, al. f), do CIRS)_
- **Serviços a sociedades relacionadas**: Coeficiente 1 para serviços do sócio a sociedade transparente e para as sociedades abrangidas pelo art. 31.º, n.º 1, al. g): participação individual direta/indireta de pelo menos 5%, ou familiar prevista na lei de pelo menos 25%, durante mais de 183 dias do período. Não aplicar automaticamente 0,75/0,35 nesses casos.
- **Outros coeficientes**: 0,95 (mineração de criptoativos, propriedade intelectual, rendimentos de capitais e prediais imputáveis), 0,30 (subsídios não destinados à exploração), 0,50 (alojamento local em moradia ou apartamento em área de contenção)  _(artigo 31.º, n.º 1, als. d), e) e h), do CIRS)_
- **Registos no regime simplificado**: Sem contabilidade organizada. O titular regista as faturas emitidas e recebidas (registos do art. 50.º, n.º 1, als. a) a c), do CIVA) e, em separado, os reembolsos de despesas feitas por conta do cliente; os lançamentos são feitos no prazo máximo de 60 dias  _(artigo 116.º, n.os 1 e 4, do CIRS)_. Ficam dispensados os titulares isentos ao abrigo do art. 53.º do CIVA que emitam faturas só pelas aplicações da AT (art. 116.º, n.º 5, al. b))
- **Saída do regime simplificado**: Só cessa quando o limite de 200.000 EUR é ultrapassado em dois períodos consecutivos, ou num só período em mais de 25 %; nesse caso, a contabilidade organizada aplica-se a partir do período seguinte  _(artigo 28.º, n.º 6, do CIRS)_
- **Opção pela contabilidade organizada**: Na declaração de início de atividade ou até ao fim de março do ano em que se pretende mudar; a opção mantém-se até nova declaração de alterações (já não existe o prazo mínimo de 3 anos)  _(artigo 28.º, n.os 3 a 5, do CIRS)_
- **Contabilidade organizada**: Quem não está no regime simplificado tem de dispor de contabilidade organizada, aplicando-se o art. 123.º do CIRC  _(artigo 117.º do CIRS)_

Para titulares do regime de Residente Não Habitual (RNH) ou do Incentivo Fiscal à Investigação Científica e Inovação (IFICI), consulte a skill pt-nhr-ifici para o tratamento específico desses regimes. Para o cálculo do IRS da categoria B, consulte a skill pt-income-tax. Os coeficientes não são, por si sós, o apuramento final: confirmar os ajustamentos aplicáveis de contribuições, despesas e início de atividade em pt-income-tax.

### Classificação de Gastos

#### Gastos Dedutíveis (IRC)

Um gasto deve ser incorrido ou suportado para obter ou garantir rendimentos sujeitos a IRC e estar documentalmente comprovado; aplicar ainda as exclusões do art. 23.º-A e os limites específicos, não apenas a rubrica da tabela. Nas aquisições de bens/serviços, o documento identifica fornecedor e adquirente, NIF quando exigidos, quantidade/designação, contraprestação e data; se o fornecedor estiver obrigado a faturar, o comprovativo tem de assumir a forma de fatura (art. 23.º, n.os 3, 4 e 6).

**Gastos Dedutíveis (IRC)**

| Categoria | Código SNC | Dedutibilidade |
| --- | --- | --- |
| Renda (instalações da empresa) | 6261 | Dedutível |
| Eletricidade, combustíveis e água | 6241 / 6242 / 6243 | Dedutível (combustíveis só na parte provada como relativa a bens do ativo ou locados e dentro de consumos normais, art. 23.º-A, n.º 1, al. j)) |
| Honorários e trabalhos especializados (contabilista, advogado) | 6224 / 6221 | Dedutível |
| Seguros (de empresa) | 6263 | Dedutível |
| Publicidade | 6222 | Dedutível |
| Material de escritório | 6233 | Dedutível |
| Telecomunicações | 6262 | Dedutível na parte empresarial |
| Despesas e comissões bancárias | 6268 / 698 | Dedutível |
| Gastos com o pessoal | 63x | Dedutível (participação nos lucros só se paga até ao fim do período seguinte, art. 23.º-A, n.º 1, al. n)) |
| Deslocações e estadas (empresariais) | 6251 | Dedutível mediante documentação |
| Subscrições de software | 6221 | Dedutível |
| Conservação e reparação | 6226 | Dedutível |

#### Gastos Parcial ou Totalmente Não Dedutíveis

**Gastos Parcial ou Totalmente Não Dedutíveis** (CIRC art. 23.º-A, n.º 1)

| Categoria | Limitação |
| --- | --- |
| IRC, incluindo as tributações autónomas | Não dedutível (al. a)) |
| Despesas não documentadas | Não dedutíveis (al. b)) + tributação autónoma de 50 % (art. 88.º, n.º 1) |
| Multas, coimas e juros compensatórios e moratórios por infrações não contratuais | Não dedutíveis (al. e)) |
| Ajudas de custo e km em viatura própria não faturados a clientes, sem mapa de controlo por pagamento | Não dedutíveis, exceto na parte tributada em IRS do beneficiário; mapa com locais, tempo, objetivo e, para viatura própria, veículo/proprietário e quilómetros (al. h)) |
| Depreciações e rendas de viaturas ligeiras de passageiros acima do limite da Portaria 467/2010 | Não dedutíveis na parte excedente (art. 34.º, n.º 1, al. e); art. 23.º-A, n.º 1, al. i)) |
| Pagamentos a residentes em regime fiscal claramente mais favorável ou para contas em instituições aí residentes/domiciliadas | Não dedutíveis, salvo prova de operações efetivas, sem caráter anormal nem montante exagerado; pagamentos indiretos conhecidos ou que devessem ser conhecidos também abrangidos; relações especiais podem fazer presumir conhecimento (al. r), n.º 7) |
| Despesas de representação e encargos com viaturas | Dedutíveis, mas sujeitos a tributação autónoma (art. 88.º) |

#### Tributação Autónoma

Tributação adicional incidente sobre determinados gastos, devida ainda que a empresa não tenha lucro tributável (CIRC art. 88.º). Taxas de 2026, alinhadas com a skill pt-corporate-tax:

**Tributação Autónoma**

| Gasto | Taxa |
| --- | --- |
| Despesas de representação (art. 88.º, n.º 7) | 10 % |
| Encargos com viaturas ligeiras de passageiros, custo de aquisição inferior a 37.500 EUR (art. 88.º, n.º 3, al. a)) | 8 % |
| Encargos com viaturas, custo de 37.500 EUR a menos de 45.000 EUR (al. b)) | 25 % |
| Encargos com viaturas, custo igual ou superior a 45.000 EUR (al. c)) | 32 % |
| Híbridos plug-in elegíveis e viaturas a GNV, mesmos escalões (art. 88.º, n.º 18) | 2,5 % / 7,5 % / 15 % |
| Viaturas exclusivamente elétricas (art. 88.º, n.º 20) | Só ficam sujeitas por este número se o custo exceder 62.500 EUR e não houver exclusão do n.º 6; taxa-base 10 %, com o teste de agravamento aplicável em separado |
| Despesas não documentadas (art. 88.º, n.os 1 e 2) | 50 % (70 % se a entidade for isenta ou não exercer a título principal atividade comercial, industrial ou agrícola) |
| Ajudas de custo e km em viatura própria ao serviço do empregador, não faturados a clientes (art. 88.º, n.º 9) | 5 %, exceto na parte tributada em IRS do beneficiário |
| Pagamentos a residentes em regime fiscal claramente mais favorável ou para contas em instituições aí residentes/domiciliadas (art. 88.º, n.º 8) | 35 % (55 % para entidades do n.º 2), salvo prova de operações efetivas sem caráter anormal ou montante exagerado |
| Agravamento em período com prejuízo fiscal (art. 88.º, n.º 14) | +10 pontos percentuais, exceto no período de início de atividade e no seguinte e, em 2026, nas situações do art. 95.º, n.º 5, da Lei 73-A/2025 (ver pt-corporate-tax) |

Os encargos com viaturas incluem depreciações, rendas ou alugueres, seguros, manutenção e conservação, combustíveis e impostos sobre a posse ou utilização (art. 88.º, n.º 5). Confirmar a exclusão para exploração de serviço público de transportes, aluguer na atividade normal ou acordo de tributação do uso pessoal nos termos do art. 88.º, n.º 6; não tributar automaticamente todo o custo de compra. As taxas dos n.os 7, 9, 11 e 13 e o agravamento não se aplicam a sujeitos passivos no regime simplificado do IRC (art. 88.º, n.º 16).

Em 2026, a exceção transitória ao agravamento de 10 pontos aplica-se se houve lucro tributável em um dos três períodos anteriores e as declarações dos artigos 120.º e 121.º dos dois períodos anteriores foram cumpridas nos termos legais, ou se 2026 corresponde ao início de atividade ou a um dos dois períodos seguintes. No RETGS, o teste usa o prejuízo do grupo (art. 88.º e regra transitória de 2026). Não presumir que toda empresa com prejuízo beneficia da exceção.

### Limiares Ativo vs Gasto

#### Regras de Capitalização

**Regras de Capitalização**

| Regra | Detalhe |
| --- | --- |
| Capitalização | Na NC-ME, reconhecer um ativo fixo tangível apenas se forem prováveis benefícios económicos futuros e o custo/valor puder ser mensurado com fiabilidade (3.3), além de ser detido para produção, fornecimento, arrendamento ou fins administrativos e uso esperado durante mais de um período (7.1) |
| Elementos de reduzido valor | Ativos com custo unitário até 1.000 EUR podem ser totalmente depreciados num só período de tributação, salvo se fizerem parte de um conjunto que deva ser depreciado como um todo; constam do mapa de depreciações numa linha própria (DR 25/2009, art. 19.º) |
| Dispêndio subsequente | Componentes, grandes reparações e beneficiações reconhecidos como ativo são depreciáveis (CIRC art. 29.º, n.º 5); a sua taxa calcula-se pela vida útil esperada (art. 31.º, n.º 6) |

#### Taxas de Depreciação (Decreto Regulamentar n.º 25/2009: Tabela II, taxas genéricas)

**Taxas de Depreciação (Decreto Regulamentar n.º 25/2009: Tabela II)**  _(Trechos originais da Tabela II, com o enquadramento fiscal atual; não constitui um histórico exaustivo de alterações de todos os códigos.)_

As taxas da Tabela I (por setor de atividade) prevalecem para o equipamento específico do setor; a Tabela II aplica-se aos bens comuns. A vida útil máxima resulta da quota mínima (metade da taxa). Os prazos em anos abaixo são indicações arredondadas obtidas das taxas; não são uma regra autónoma de arredondamento fiscal nem substituem a vida útil e os limites aplicáveis ao bem concreto.

| Tipo de ativo (código Tabela II) | Método | Taxa máxima anual | Vida útil mínima / máxima |
| --- | --- | --- | --- |
| Edifícios industriais (2020) | Linha reta | 5 % | 20 / 40 anos |
| Edifícios comerciais e administrativos (2015) | Linha reta | 2 % | 50 / 100 anos |
| Edifícios habitacionais (2010) | Linha reta | 2 % | 50 / 100 anos |
| Edificações ligeiras (fibrocimento, madeira, zinco) (2005) | Linha reta | 10 % | 10 / 20 anos |
| Máquinas não especificadas (2295) | Linha reta | 12,5 % | 8 / 16 anos |
| Viaturas pesadas e reboques de mercadorias (2385) | Linha reta | 20 % | 5 / 10 anos |
| Viaturas pesadas de passageiros (2380) | Linha reta | 14,28 % | 7 / 14 anos |
| Viaturas ligeiras e mistas (2375) | Linha reta | 25 % | 4 / 8 anos |
| Computadores (2240) | Linha reta | 33,33 % | 3 / 6 anos |
| Programas de computadores (2440) | Linha reta | 33,33 % | 3 / 6 anos |
| Mobiliário (2430) | Linha reta | 12,5 % | 8 / 16 anos |
| Máquinas de escrever, de calcular, de contabilidade e de fotocopiar (2275) | Linha reta | 20 % | 5 / 10 anos |
| Ferramentas e utensílios (2265) | Linha reta | 25 % | 4 / 8 anos |
| Goodwill adquirido numa concentração de atividades empresariais | Partes iguais | 1/15 por período (gasto fiscal nos primeiros 15 períodos, para goodwill reconhecido em períodos iniciados em ou após 1 de janeiro de 2024) | 15 anos, sujeito às condições e exclusões do art. 45.º-A |

O goodwill exige aquisição em concentração, reconhecimento autónomo nas contas individuais e as condições do art. 45.º-A: excluem-se as operações no regime especial do art. 74.º, goodwill de participações sociais, aquisições a entidades em jurisdição fiscalmente favorecida ou com relações especiais. Não aplicar automaticamente a regra de 15 períodos ao goodwill anterior a 2024.

Limites ao custo de viaturas ligeiras de passageiros adquiridas em períodos iniciados em ou após 1 de janeiro de 2015 para efeitos de depreciação (Portaria 467/2010, art. 1.º, n.º 4): 62.500 EUR (elétricas), 50.000 EUR (híbridas plug-in), 37.500 EUR (GPL ou GNV), 25.000 EUR (restantes). A parte do custo acima do limite não é depreciável fiscalmente (CIRC art. 34.º, n.º 1, al. e)).

#### Regras-Chave

- **Método regra**: Linha reta (CIRC art. 30.º, n.º 1). As quotas decrescentes podem ser usadas em ativos fixos tangíveis não adquiridos em estado de uso e que não sejam edifícios, viaturas ligeiras de passageiros ou mistas (salvo serviço público de transportes ou aluguer), mobiliário e equipamentos sociais (art. 30.º, n.º 2). Na NC-ME o método contabilístico é sempre a linha reta (NC-ME 7.14)
- **Coeficientes das quotas decrescentes**: 1,5 (vida útil inferior a 5 anos), 2 (5 ou 6 anos), 2,5 (mais de 6 anos) (CIRC art. 31.º, n.º 4)
- **Quota mínima**: Metade da taxa da linha reta; as quotas mínimas não deduzidas não podem ser recuperadas noutros períodos (CIRC art. 31.º-A, n.os 3 e 4)
- **Quota abaixo da mínima**: Exige comunicação à AT até ao fim do período de tributação, com as quotas e as razões (CIRC art. 31.º-A, n.º 5)
- **Início da depreciação**: Só depois de o ativo entrar em funcionamento ou utilização (CIRC art. 29.º, n.º 4). No primeiro ano o sujeito passivo pode optar por uma taxa proporcional ao número de meses desde o mês de entrada em funcionamento (art. 31.º, n.º 7)
- **Terrenos não depreciáveis**: Não é aceite a depreciação de imóveis na parte do valor do terreno (CIRC art. 34.º, n.º 1, al. b))
- **Vida útil máxima**: Não se aceitam depreciações para além do período máximo de vida útil, que resulta das quotas mínimas (CIRC art. 34.º, n.º 1, al. d), e n.º 2)

### Modelo da Demonstração de Resultados (por Naturezas)

As entidades sujeitas ao SNC apresentam a demonstração dos resultados por naturezas; a demonstração por funções é adicional facultativa (DL 158/2009, art. 11.º, n.os 1 e 2). O esquema abaixo serve para organização do trabalho, não como lista obrigatória de linhas para toda entidade. Escolher os modelos da Portaria 220/2015: anexos 1 a 6 para o normativo geral, 7 a 10 para pequenas entidades e 18 e 19 para microentidades. Adicionar linhas relevantes e retirar linhas só quando não exista quantia em simultâneo em todas as datas de relato; não transpor linhas de justo valor/impostos diferidos para uma ME automaticamente.

#### Por Naturezas (esquema de trabalho; selecionar o modelo aplicável)

**Modelo Demonstração de Resultados por Naturezas**

Excerto ilustrativo, não exaustivo. O modelo completo inclui também resultado de atividades descontinuadas, atribuição do resultado em contas consolidadas e resultado por ação básico, quando aplicáveis. Selecionar o anexo adequado à categoria e ao tipo de contas.

```
Vendas e serviços prestados                                      xxx
Subsídios à exploração                                           xxx
Variação nos inventários da produção                           +/-xxx
Trabalhos para a própria entidade                                xxx
Custo das mercadorias vendidas e das matérias consumidas        (xxx)
Fornecimentos e serviços externos                               (xxx)
Gastos com o pessoal                                            (xxx)
Ajustamentos de inventários (perdas/reversões)                 -/+xxx
Imparidade de dívidas a receber (perdas/reversões)             -/+xxx
Provisões (aumentos/reduções)                                  -/+xxx
Outras imparidades (perdas/reversões)                          -/+xxx
Aumentos/reduções de justo valor                               +/-xxx
Outros rendimentos                                               xxx
Outros gastos                                                   (xxx)
                                                              -------
Resultado antes de depreciações, gastos de financiamento
e impostos (EBITDA)                                              xxx

Gastos/reversões de depreciação e de amortização               -/+xxx
                                                              -------
Resultado operacional (antes de gastos de financiamento
e impostos) (EBIT)                                               xxx

Juros e rendimentos similares obtidos                            xxx
Juros e gastos similares suportados                             (xxx)
                                                              -------
Resultado antes de impostos                                      xxx

Imposto sobre o rendimento do período                          -/+xxx
                                                              -------
Resultado líquido do período                                     xxx
```

### Modelo do Balanço

A Portaria 220/2015 apresenta modelos verticais com classificação corrente/não corrente. O esquema seguinte é um excerto não exaustivo: selecionar o anexo adequado e incluir as demais linhas aplicáveis, nomeadamente interesses que não controlam e passivos não correntes detidos para venda, se relevantes. Não constitui formulário de entrega.

#### Modelo

**Modelo do Balanço**

```
ATIVO

Ativo não corrente
  Ativos fixos tangíveis                                      xxx
  Propriedades de investimento                                xxx
  Goodwill                                                    xxx
  Ativos intangíveis                                          xxx
  Ativos biológicos                                           xxx
  Participações financeiras - método da equivalência patrimonial xxx
  Outros investimentos financeiros                            xxx
  Créditos a receber                                          xxx
  Ativos por impostos diferidos                               xxx
                                                           -------
  Total do ativo não corrente                                 xxx

Ativo corrente
  Inventários                                                 xxx
  Ativos biológicos                                           xxx
  Clientes                                                    xxx
  Estado e outros entes públicos                              xxx
  Capital subscrito e não realizado                           xxx
  Outros créditos a receber                                   xxx
  Diferimentos                                                xxx
  Ativos financeiros detidos para negociação                  xxx
  Outros ativos financeiros                                   xxx
  Ativos não correntes detidos para venda                     xxx
  Caixa e depósitos bancários                                 xxx
                                                           -------
  Total do ativo corrente                                     xxx

TOTAL DO ATIVO                                                xxx
                                                           =======

CAPITAL PRÓPRIO E PASSIVO

Capital próprio
  Capital subscrito                                           xxx
  Ações (quotas) próprias                                    (xxx)
  Outros instrumentos de capital próprio                      xxx
  Prémios de emissão                                          xxx
  Reservas legais                                             xxx
  Outras reservas                                             xxx
  Resultados transitados                                      xxx
  Excedentes de revalorização                                 xxx
  Ajustamentos/outras variações no capital próprio            xxx
  Resultado líquido do período                                xxx
                                                           -------
  Total do capital próprio                                    xxx

Passivo não corrente
  Provisões                                                   xxx
  Financiamentos obtidos                                      xxx
  Responsabilidades por benefícios pós-emprego                xxx
  Passivos por impostos diferidos                             xxx
  Outras dívidas a pagar                                      xxx
                                                           -------
  Total do passivo não corrente                               xxx

Passivo corrente
  Fornecedores                                                xxx
  Adiantamentos de clientes                                   xxx
  Estado e outros entes públicos                              xxx
  Financiamentos obtidos                                      xxx
  Outras dívidas a pagar                                      xxx
  Diferimentos                                                xxx
  Passivos financeiros detidos para negociação                xxx
  Outros passivos financeiros                                 xxx
                                                           -------
  Total do passivo corrente                                   xxx

TOTAL DO CAPITAL PRÓPRIO E PASSIVO                            xxx
                                                           =======
```

### Padrões de Reconciliação Bancária

#### Extratos bancários

Para Millennium BCP, Caixa Geral de Depósitos, Novo Banco, Santander, BPI, ActivoBank ou outro banco, pedir ao cliente o extrato e confirmar o formato/campos efetivamente fornecidos no seu canal (CSV, OFX ou PDF) antes de importar. Não presumir que todos os canais disponibilizam os mesmos formatos.

#### Descrições Habituais de Movimentos

**Descrições Habituais de Movimentos** (padrões práticos, não normas)

São hipóteses para procurar o documento e reconciliar o movimento; não lançar automaticamente por texto do banco nem inferir dedução em IRC ou IVA. Confirmar montante, entidade, período, natureza e divisão de pagamentos mistos.

| Padrão | Classificação |
| --- | --- |
| TRF, TRANSFERENCIA | Transferência (verificar sentido) |
| DD, DEBITO DIRETO | Débito direto (gasto recorrente) |
| MB, MULTIBANCO | Pagamento ATM/cartão |
| PAGAMENTO DE SERVICOS | Pagamento de serviços (utilidades, Estado, etc.) |
| AT-AUTORIDADE TRIBUTARIA | Pagamento de imposto à AT (conta 24x) |
| SEGURANCA SOCIAL, SS | Pagamento à Segurança Social (conta 245) |
| COMPRA/VENDA MB WAY | Pagamento móvel |
| JUROS | Juros (691 se suportados; 79 se obtidos) |
| COMISSAO, DESPESA | Despesas bancárias |
| IMPOSTO SELO | Imposto do selo (sobre operações bancárias, conta 681) |

### Simplificações para Microentidades e Pequenos Negócios

#### Categorias de Dimensão (períodos iniciados em ou após 1 de janeiro de 2026)

O DL 126-B/2025 alterou o art. 9.º do DL 158/2009 e aplica-se às demonstrações financeiras dos exercícios iniciados em ou após 1 de janeiro de 2026. Os limites de número de empregados não mudaram.

**Categorias de Dimensão (2026)**

| Categoria | Total do balanço | Volume de negócios líquido | Número médio de empregados |
| --- | --- | --- | --- |
| Microentidade | ≤ 450.000 EUR (antes: 350.000 EUR) | ≤ 900.000 EUR (antes: 700.000 EUR) | ≤ 10 |
| Pequena entidade | ≤ 5.000.000 EUR (antes: 4.000.000 EUR) | ≤ 10.000.000 EUR (antes: 8.000.000 EUR) | ≤ 50 |
| Média entidade | ≤ 25.000.000 EUR (antes: 20.000.000 EUR) | ≤ 50.000.000 EUR (antes: 40.000.000 EUR) | ≤ 250 |
| Grande entidade | Ultrapassa dois dos três limites da média entidade; as entidades de interesse público são sempre grandes | | |

- **Volume de negócios líquido**: Deduzir descontos/abatimentos, IVA e impostos diretamente ligados. Se este valor não representar a atividade, presumindo-se tal quando é inferior a 75% dos rendimentos totais, adicionar outros rendimentos de transações operacionais com terceiros nos termos do art. 2.º, n.º 2.
- **Regra dos 2 de 3 critérios**: Cada categoria abrange as entidades que, à data do balanço, não ultrapassem dois dos três limites (DL 158/2009, art. 9.º). Os limites reportam-se ao período imediatamente anterior; a entidade só sai da categoria quando ultrapassa dois dos três limites em dois períodos consecutivos, a partir do terceiro período, e regressa quando deixa de os ultrapassar em dois períodos consecutivos (art. 9.º-A).
- **Grupos**: Pequenos grupos: balanço 7.500.000 EUR, volume de negócios 15.000.000 EUR, 50 empregados; grupos médios: 25.000.000 EUR, 50.000.000 EUR, 250 empregados (art. 9.º-B, na redação do DL 126-B/2025). Excluir as categorias menores antes de testar a seguinte; testar empresa-mãe e subsidiárias em base consolidada na data do balanço da mãe, com as regras temporais do art. 9.º-A. Os limites financeiros aumentam 20% somente quando se verificam cumulativamente as condições legais de não compensação de participações e não eliminação das operações/saldos/resultados intragrupo (atuais n.os 4 e 5); não aplicar o aumento por defeito.

#### Normas Aplicáveis

**Normas Aplicáveis**

| Categoria | Norma | Principais simplificações |
| --- | --- | --- |
| Microentidade | NC-ME (obrigatória, salvo opção por NCRF ou NCRF-PE declarada na Modelo 22; DL 158/2009, art. 9.º-D) | Sem impostos diferidos (método do imposto a pagar); ativos ao custo; sem demonstração dos fluxos de caixa nem das alterações no capital próprio; anexo dispensável se as divulgações do art. 11.º, n.º 4, constarem no fim do balanço |
| Pequena entidade | NCRF-PE (por opção, em alternativa às NCRF; art. 9.º-C) | Dispensa da demonstração dos fluxos de caixa e da demonstração das alterações no capital próprio; modelos reduzidos (art. 11.º, n.º 3) |
| Média/Grande | NCRF completas (NCRF 1 a 28) | Balanço, demonstração dos resultados por naturezas, demonstração das alterações no capital próprio, demonstração dos fluxos de caixa e anexo (art. 11.º, n.º 1) |

#### Simplificações NC-ME (Microentidades)

- **Demonstrações financeiras**: Balanço e demonstração dos resultados (modelos reduzidos); sem demonstração dos fluxos de caixa nem das alterações no capital próprio (DL 158/2009, art. 11.º, n.º 3)
- **Anexo**: A dispensa da microentidade exige, quando aplicável, divulgar no fim do balanço os compromissos financeiros, garantias e contingências fora do balanço, natureza/forma das garantias reais e, separadamente, pensões e compromissos com coligadas/associadas; adiantamentos/créditos aos órgãos sociais com juros, condições, reembolsos, amortizações/renúncias e garantias assumidas por categoria; e as informações de ações/quotas próprias do art. 66.º, n.º 5, al. d), do CSC. Não aplicar um alegado limite genérico de 15 rubricas (art. 11.º, n.º 4).
- **Mensuração de ativos**: Ativos fixos tangíveis ao custo, deduzido da depreciação acumulada (NC-ME 7.6); sem revalorizações; depreciação sempre em linha reta (NC-ME 7.14)
- **Impostos sobre o rendimento**: Método do imposto a pagar, sem impostos diferidos; inclui as tributações autónomas (NC-ME 16.1 e 16.2)
- **Locações**: A NC-ME distingue locações financeiras e operacionais. O locatário reconhece a locação financeira como ativo e passivo (NC-ME 9.5); as rendas de locações operacionais são gasto em linha reta durante o prazo (NC-ME 9.8)

#### Empresário em Nome Individual (Trabalhador Independente)

- **Dispensa do SNC**: Pessoas singulares com atividade comercial, industrial ou agrícola cujo volume de negócios médio dos últimos três anos não exceda 200.000 EUR (DL 158/2009, art. 10.º, n.º 1); no início de atividade, valor anualizado estimado (n.º 3); ultrapassado o limite, SNC a partir do período seguinte (n.º 5). Este teste não se confunde com o limite de rendimentos da categoria B do CIRS.
- **Regime simplificado**: Até 200.000 EUR de rendimentos da categoria B no ano anterior (CIRS art. 28.º, n.º 2); tributação pela aplicação dos coeficientes do art. 31.º; sem contabilidade organizada, apenas os registos do art. 116.º do CIRS
- **Contabilidade organizada facultativa/obrigatória**: Por opção (art. 28.º, n.º 3) ou quando o regime simplificado cessa (art. 28.º, n.º 6)
- **Contabilista certificado**: Obrigatório quando há contabilidade organizada, porque só ele pode assumir a regularidade técnica e assinar as declarações fiscais baseadas na contabilidade (Estatuto da OCC, art. 10.º, n.º 1, al. b))

Para o tratamento do regime de Residente Não Habitual (RNH) e do Incentivo Fiscal à Investigação Científica e Inovação (IFICI), consulte a skill pt-nhr-ifici.

### Articulação com Skills Fiscais

#### Imposto sobre o Rendimento das Pessoas Coletivas (IRC)

- **IES e registo da prestação de contas.** O prazo ordinário da declaração anual é 15 de julho do ano seguinte ou o dia 15 do 7.º mês para período não civil, sem prejuízo das regras de cessação e prorrogação (art. 121.º do CIRC). Segundo a [GOV.PT](https://www.gov.pt/servicos/pedir-a-prestacao-de-contas-do-registo-comercial), estão sujeitas a registo as sociedades comerciais e civis sob forma comercial, sociedades anónimas europeias, empresas públicas, estabelecimentos individuais de responsabilidade limitada e sociedades estrangeiras com representação permanente em Portugal. Neste último caso, apresentam-se as contas da representação. O registo é automático com a IES/DA, submetida no Portal das Finanças até ao dia 15 do 7.º mês após o fim do exercício (DL 8/2007, arts. 2.º e 5.º, na redação do [DL 87/2018](https://files.diariodarepublica.pt/1s/2018/10/21000/0513005131.pdf)), depois de declarar que as contas foram aprovadas e de pagar a referência multibanco gerada (IRN, lido em 2026-12-22). O pagamento faz-se no prazo de cinco dias úteis após a geração da referência ([Portaria 31/2019, art. 6.º, n.º 1, al. f)](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_31_2019.pdf), aplicável à IES/DA dos períodos de 2026 e seguintes: [Portaria 191/2025/1, art. 3.º, n.º 3](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_191_2025_1.pdf)). Só o contabilista certificado da entidade pode entregar a declaração de contas anuais (IRN, lido em 2026-12-22; Estatuto da OCC, art. 10.º, n.º 1, al. b)), e o seu NIF é obrigatório na IES/DA. A GOV.PT indica também os representantes legais entre quem pode pedir o registo. Se o representante legal quiser entregar sem contabilista: Check this point with one of our partner accountants.
- **Outras obrigações.** A IES/DA reúne informação contabilística, fiscal e estatística. Segundo as [instruções da folha de rosto da IES/DA](https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/modelos_formularios/decl_anual_inf_contabilistica_fiscal/Documents/IES_DA_Folha_de_Rosto.pdf), agrega num único ato a declaração anual de informação contabilística e fiscal, o registo da prestação de contas, a informação estatística ao INE, a informação contabilística anual ao Banco de Portugal, a informação estatística à DGAE e a confirmação do beneficiário efetivo. Confirmar quais destas obrigações se aplicam à entidade.
- **Confirmação anual do beneficiário efetivo (RCBE).** A informação do registo confirma-se por declaração anual até 31 de dezembro. As entidades que apresentam a IES podem fazê-lo na própria IES: no Quadro 11, selecionar o campo 1 e confirmar que a informação está exata, suficiente e atual com referência ao último dia do ano civil a que a declaração respeita. Entregar a IES sem o fazer não confirma o registo. A confirmação é dispensada se a entidade já atualizou a informação no mesmo ano civil e nada mudou desde então (Regime Jurídico do RCBE, art. 15.º).
- **Modelo 22**: Até ao último dia de maio (CIRC art. 120.º, n.º 1); período diferente do ano civil: até ao último dia do 5.º mês após o fim do período (n.º 2)
- **Resultado fiscal e Quadro 07**: O resultado fiscal parte do resultado contabilístico (conta 811/818) com as correções fiscais no Quadro 07 da Modelo 22
- **Principais correções fiscais**: Tributação autónoma, gastos não dedutíveis do art. 23.º-A, depreciações acima das quotas máximas, benefícios fiscais (SIFIDE II, RFAI, DLRR). Ver pt-corporate-tax
- **Taxa de IRC geral**: 19 % nos períodos de tributação iniciados em 2026 (18 % em 2027, 17 % a partir de 2028)  _(artigo 87.º, n.º 1, do CIRC; artigo 3.º da Lei n.º 64/2025; ver a skill pt-corporate-tax)_
- **Taxa reduzida PME primeiros 50.000 EUR**: 15 % em 2026 sobre os primeiros 50.000 EUR de matéria coletável de PME e Small Mid Cap; o excedente paga a taxa geral; derrama estadual sobre a parte do lucro tributável acima de 1.500.000 EUR (art. 87.º-A, n.º 1)  _(artigos 87.º, n.º 2, e 87.º-A do CIRC; ver a skill pt-corporate-tax)_

Utilize a skill pt-corporate-tax para o apuramento do IRC e a skill pt-income-tax para o IRS da categoria B.

#### IVA

- **Contas do IVA**: Conta 243 do Código de Contas, subcontas 2431 a 2439
- **Periodicidade mensal vs trimestral**: Declaração mensal se o volume de negócios do ano civil anterior for igual ou superior a 650.000 EUR; trimestral se inferior, salvo as exceções abaixo (CIVA art. 41.º, n.º 1)
- **Prazo de entrega da declaração**: Até ao dia 20 do 2.º mês seguinte ao mês ou ao trimestre (art. 41.º, n.º 1). **Exceção: as declarações de junho e do 2.º trimestre são entregues até 20 de setembro** (art. 41.º, n.º 10), não até 20 de agosto
- **Prazo de pagamento**: Até ao dia 25 do 2.º mês seguinte ao mês ou ao trimestre (art. 27.º, n.º 1). O imposto de junho e do 2.º trimestre paga-se até 25 de setembro (art. 27.º, n.º 10)
- **Quem não pode entregar por trimestre, mesmo abaixo de 650.000 EUR**: Quem optou por pagar o IVA das importações na declaração periódica (art. 27.º, n.º 8), quem está inscrito no registo de reembolso mensal (art. 22.º, n.º 8) e quem vende combustíveis, como gasolina, gasóleo e petróleo carburante (art. 41.º, n.º 6, na redação da Lei 65/2026). Os operadores de combustíveis abrangidos pelo art. 75.º-A, n.º 1, que estavam no regime trimestral quando a Lei 65/2026 entrou em vigor entregam a declaração de alterações em janeiro de 2027 e passam a declaração mensal a partir de 1 de janeiro de 2027 (Lei 65/2026, art. 8.º, n.º 2)
- **Taxas no continente**: 6 % (Lista I), 13 % (Lista II), 23 % (restantes) (CIVA art. 18.º, n.º 1)
- **Taxas nos Açores**: 4 % / 9 % / 16 %, fixadas pela Região ao abrigo do CIVA art. 18.º, n.º 3 (AT, Ofício Circulado 25045/2024; ver portugal-vat-return)
- **Taxas na Madeira**: 4 % / 12 % / 22 % (AT, Ofício Circulado 25045/2024; ver portugal-vat-return)
- **Conservação dos registos de IVA**: 10 anos civis subsequentes (CIVA art. 52.º, n.º 1); os registos do art. 51.º e documentos anexos contam o prazo desde a última regularização dos arts. 24.º e 25.º (n.º 2)

Utilize a skill portugal-vat-return para detalhes da submissão.

#### Faturação, comunicação de faturas e SAF-T (PT)

- **Programa de faturação certificado**: Sem prejuízo da alternativa das aplicações da AT prevista no art. 4.º-A, os sujeitos passivos com sede, estabelecimento estável ou domicílio em Portugal e os demais abrangidos pelo art. 35.º-A do CIVA são obrigados a usar programas certificados quando se verifique qualquer uma destas três condições: a) volume de negócios superior a 50.000 EUR no ano civil anterior (no ano de início de atividade com período inferior ao ano civil, o volume de negócios anualizado); b) utilizem programas informáticos de faturação; c) estejam obrigados a ter contabilidade organizada ou tenham optado por ela (DL 28/2019, art. 4.º, n.º 1). Desde 1 de julho de 2025 os sujeitos passivos com sede, estabelecimento estável ou domicílio nacional e os demais abrangidos pelas regras internas de faturação do art. 35.º-A do CIVA podem, em alternativa, usar as aplicações da AT; quem pratique uma só operação tributável nos termos da alínea a) do n.º 1 do art. 2.º do CIVA tem de as usar (art. 4.º-A, n.os 1 e 2, aditado pelo DL 49/2025). Fora destes casos, a fatura pode ser processada em documentos pré-impressos em tipografia autorizada (art. 3.º); outros meios eletrónicos, como máquinas registadoras, só servem para faturas simplificadas do art. 40.º do CIVA (art. 4.º, n.º 5).
- **Falha do programa de faturação.** Se o programa ficar inoperacional, os sujeitos passivos abrangidos pelo n.º 1 do [art. 4.º do DL 28/2019](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto_Lei_28_2019.pdf) devem emitir faturas ou documentos fiscalmente relevantes pré-impressos em tipografias autorizadas e recuperá-los posteriormente para o programa (n.º 4).
- **Comunicação dos elementos das faturas (e-fatura)**: Até ao dia 5 do mês seguinte ao da emissão, em tempo real, por ficheiro SAF-T (PT) ou por inserção no Portal das Finanças (DL 198/2012, art. 3.º, n.os 1 e 2). Quem está obrigado a produzir o SAF-T (PT) usa o envio em tempo real ou o ficheiro (art. 3.º, n.º 3). Os sujeitos abrangidos que não emitiram documentos no mês comunicam essa ausência pelo Portal no mesmo prazo do dia 5 (n.º 9)
- **Comunicação de inventários.** Quem tenha sede, estabelecimento estável ou domicílio fiscal em Portugal, contabilidade organizada e obrigação de inventário comunica eletronicamente à AT o inventário do último dia do exercício. O prazo ordinário é 31 de janeiro seguinte para o ano civil ou o fim do primeiro mês seguinte ao termo de outro período. O regime simplificado de IRS ou IRC dispensa a comunicação (DL 198/2012, art. 3.º-A). Quem tem contabilidade organizada mas não tem existências também tem de o declarar: no Portal das Finanças, em e-Fatura > Inventários > Enviar Ficheiro, selecionar «Não possuo existências» ([AT, FAQ 5121 e 5768](https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/questoes_frequentes/pages/faqs-00628.aspx)).
- **Valorização.** Segundo as [FAQ 5766 e 5767 da AT](https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/questoes_frequentes/pages/faqs-00628.aspx), a comunicação em janeiro de 2026 do inventário de 31 de dezembro de 2025 podia ser feita sem valorização. Para sujeitos passivos com inventário permanente obrigados a comunicar, a AT indica que os valores do final de 2026 devem ser comunicados em janeiro de 2027 com a estrutura da Portaria 126/2019. A regra de base é a do DL 198/2012, art. 3.º-A, n.º 1: o inventário comunica-se valorizado até 31 de janeiro. A [Lei 73-A/2025, art. 95.º, n.º 1](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei-73-A-2025.pdf), abre exceções: quem não está obrigado a inventário permanente fica dispensado da valorização nos períodos com início em ou após 1 de janeiro de 2026. Assim, em janeiro de 2027 comunica o inventário do final de 2026 sem ter de o valorizar. Quem está obrigado a inventário permanente comunica os valores. O Orçamento do Estado para 2027 vai alterar esta obrigação quando for publicado: o texto aprovado, [Decreto da Assembleia da República 124/XVII, art. 122.º, n.º 1](https://app.parlamento.pt/webutils/docs/doc.pdf?path=c445e5b2-5910-4d64-9897-25d116509b2f&fich=63024757-51ad-4792-a3d2-dc85ccfa198b.docx&Inline=true), dispensa todos os sujeitos passivos da valorização no período iniciado em ou após 1 de janeiro de 2026. O Presidente da República [decidiu promulgá-lo em 23 de dezembro de 2026](https://www.presidencia.pt/atualidade/toda-a-atualidade/2026/12/presidente-da-republica-promulga-lei-do-orcamento-do-estado-para-2027-e-requer-a-fiscalizacao-sucessiva-de-normas-ao-tribunal-constitucional/). Em 25 de dezembro de 2026 não estava confirmada a publicação dessa lei. Verificar no Diário da República antes de entregar em janeiro de 2027.
- **SAF-T (PT) da contabilidade**: A submissão aplica-se aos períodos de 2027 e seguintes, a entregar em 2028 ou em períodos seguintes ([Lei 73-A/2025, art. 95.º, n.º 2](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei-73-A-2025.pdf)). Não há ficheiro a submeter relativo a 2026. O texto aprovado do Orçamento do Estado para 2027 ([Decreto da Assembleia da República 124/XVII, art. 122.º, n.º 2](https://app.parlamento.pt/webutils/docs/doc.pdf?path=c445e5b2-5910-4d64-9897-25d116509b2f&fich=63024757-51ad-4792-a3d2-dc85ccfa198b.docx&Inline=true)) adia para os períodos de 2028 e seguintes, a entregar em 2029 ou em períodos seguintes; em 25 de dezembro de 2026 a publicação como lei não estava confirmada. O art. 3.º, n.º 2, da [Portaria 191/2025/1](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_191_2025_1.pdf) estabelece que o cumprimento das obrigações IES aí identificadas não fica dependente da submissão prévia do SAF-T de contabilidade. São questões distintas.
- **Faturas em PDF.** A [AT](https://info.portaldasfinancas.gov.pt/pt/at/Divulgacao/publicacoes_internas/Newsletter_AT/Documents/Newsletter-39-janeiro-2026.pdf) confirma que até 31 de dezembro de 2026 as faturas em PDF são consideradas faturas eletrónicas para efeitos fiscais. Ver `portugal-einvoice` para a aceitação pelo destinatário e os controlos de autenticidade e integridade. Para 2027, confirmar a legislação em vigor antes de aceitar ou rejeitar uma fatura com base no formato.
- **Capacidade de exportação**: As entidades com contabilidade organizada devem conseguir exportar ficheiros no formato definido por portaria (CIRC art. 123.º, n.º 8)

#### Segurança Social

- **Contribuição da entidade empregadora**: 23,75 % da remuneração ilíquida, no regime geral (Código Contributivo, art. 53.º; ISS, Guia Prático de Inscrição, Vinculação e Cessação de Atividade de Trabalhador por Conta de Outrem; ver pt-social-contributions)
- **Contribuição do trabalhador**: 11 % da remuneração ilíquida (idem)
- **Trabalhador independente**: 21,4 % do rendimento relevante; 25,2 % para empresários em nome individual e titulares de EIRL que exerçam exclusivamente atividade comercial ou industrial e o declarem no sítio da Segurança Social, e respetivos cônjuges que com eles trabalhem com regularidade e permanência (Código Contributivo, art. 134.º; [DR 1-A/2011, arts. 54.º-A, n.º 2, e 54.º-B](https://files.diariodarepublica.pt/1s/2018/07/12500/0285102869.pdf), na redação do DR 6/2018). A taxa aplica-se a partir do mês da declaração e deixa de se aplicar no mês seguinte ao da declaração de mudança. Quem também presta serviços profissionais não está neste grupo. Alterações a estes artigos depois de julho de 2018 não foram verificadas. Sem contabilidade organizada, o rendimento relevante é 70 % do valor das prestações de serviços e 20 % dos rendimentos da produção e venda de bens ([Código Contributivo, art. 162.º, n.º 1, na redação do DL 2/2018](https://files.diariodarepublica.pt/1s/2018/01/00600/0023800242.pdf)), e também 20 % nos serviços de hotelaria, restauração e bebidas (n.º 2; Segurança Social, Guia Prático do Trabalhador Independente, 2026). Com contabilidade organizada, corresponde em regra ao lucro tributável do ano civil imediatamente anterior (n.º 3), salvo se o trabalhador optar pelo apuramento trimestral (art. 164.º, n.º 3); ver pt-social-contributions
- **Registo contabilístico**: Registado na conta 245 até ao pagamento; o encargo da entidade empregadora vai a 635

Utilize a skill pt-social-contributions para detalhes.

#### Conservação de Documentos

- **Período de conservação obrigatório**: 10 anos para todos os livros, registos e documentos de suporte, salvo prazo especial; se o sujeito passivo exercer um direito com prazo mais longo, conserva até ao fim do prazo de caducidade da liquidação respetiva  _(DL 28/2019, art. 19.º, n.os 1 e 2; CIVA art. 52.º, n.º 1)_. O antigo n.º 4 do art. 123.º do CIRC foi revogado pelo DL 28/2019
- **Âmbito de aplicação**: Livros, registos, faturas e documentos de suporte, incluindo a documentação da análise, programação e execução dos tratamentos informáticos e as cópias de segurança dos programas de faturação e contabilidade (DL 28/2019, art. 19.º, n.º 4)
- **Conservação eletrónica**: Admitida, com armazenamento seguro, controlos de integridade e acesso e legibilidade pela AT (DL 28/2019, art. 19.º, n.º 3)
- **Local do arquivo**: Em papel: em estabelecimento em Portugal; em suporte eletrónico: em qualquer Estado-membro da UE; fora da UE só com autorização prévia da AT (DL 28/2019, art. 20.º, n.os 1 e 2). O local do arquivo indica-se na declaração de início de atividade (art. 20.º, n.º 5)

## Worked cases

### Case 1 (decision): simplified regime or organised accounts for a self-employed consultant?

Facts. Joana, a self-employed consultant, had gross category B income of EUR 180,000 in 2025 and expects about the same in 2026.

Working. Her stated 2025 category B income is EUR 20,000 below the EUR 200,000 prior-period limit. That figure alone does not establish her actual 2026 regime: confirm her current registration, any continuing organised-accounts option and prior exit history. A valid option persists until a timely change; the ordinary change deadline is the end of March. Exceeding EUR 200,000 in two consecutive periods, or exceeding it by more than 25% in one period (strictly above EUR 250,000), triggers organised accounts in the following period. Keep the 2025 facts and anticipated 2026 income; do not invent an earlier election or turnover year.

```oa-check
name: Portugal 2026, simplified regime limit for a self-employed consultant
inputs:
  income: 180000
  limit: 200000
steps:
  - headroom: limit - income
  - one_year_trigger: limit * 1.25
expected:
  headroom: 20000.00
  one_year_trigger: 250000.00
```

### Case 2: autonomous tax on a company car and representation expenses

Facts. Alfa, Lda owns a petrol passenger car bought for EUR 40,000. In 2026 it books EUR 6,000 of costs for the car (depreciation, fuel, insurance) and EUR 2,000 of representation expenses.

Working. For an entity and car within article 88(3), with no applicable exclusion or loss-year uplift, EUR 40,000 falls in the EUR 37,500 to below EUR 45,000 band: 25% of EUR 6,000 is EUR 1,500; 10% of EUR 2,000 representation expenses is EUR 200. The original EUR 1,700 block below is that conditional benchmark, not a finding of the final liability. If the 10-point loss-year uplift applies to both categories, the same costs give EUR 2,100 plus EUR 400 = EUR 2,500. Establish the fiscal result, activity/start history, applicable 2026 exception and vehicle use/exclusion before choosing the branch; none of those missing facts is supplied here. Book the applicable autonomous tax separately from deductible expenses; IRC including autonomous tax is not deductible under article 23-A(1)(a).

```oa-check
name: Portugal 2026, autonomous tax on car costs and representation
inputs:
  car_costs: 6000
  representation: 2000
steps:
  - car_at: car_costs * 0.25
  - rep_at: representation * 0.10
  - total_at: car_at + rep_at
expected:
  car_at: 1500.00
  rep_at: 200.00
  total_at: 1700.00
```

## When to refuse or refer

- IFRS, consolidated accounts, banks, insurers, public sector (SNC-AP), non-profit entities (ESNL): refer.
- Tax audits, missing books or accounts more than 90 days late: refer to a contabilista certificado.
- Transfer pricing, group restructurings, deferred tax beyond the basics: refer (`pt-corporate-tax`).
- Azores and Madeira regional rules beyond the VAT rates: refer.

## Sources

The dates show when each source was read. Where two dates are given, the later one covers only the passages this skill uses.

| Source | URL | Read on |
|---|---|---|
| DL 158/2009 (SNC), republicado pelo DL 98/2015: arts. 9.º a 11.º (categorias, NC-ME, NCRF-PE, dispensa, demonstrações financeiras) | https://files.diariodarepublica.pt/1s/2015/06/10600/0347003493.pdf | 2026-11-14; Diário da República lido em 2026-12-24 |
| DL 126-B/2025: novos limites de dimensão a partir de 2026 (arts. 9.º e 9.º-B do DL 158/2009) | https://files.diariodarepublica.pt/1s/2025/12/23501/0000400005.pdf | 2026-11-14; Diário da República lido em 2026-12-24 |
| Portaria 218/2015, Código de Contas SNC | https://files.diariodarepublica.pt/1s/2015/07/14200/0495804979.pdf | 2026-11-14; Diário da República lido em 2026-12-24 |
| Declaração de Retificação 41-A/2015, contas 61, 68, 69, 78 e 6811 | https://files.diariodarepublica.pt/1s/2015/09/18401/0000200002.pdf | 2026-12-24 |
| Portaria 220/2015, modelos de demonstrações financeiras | https://files.diariodarepublica.pt/1s/2015/07/14300/0498405018.pdf | 2026-11-14; Diário da República lido em 2026-12-24 |
| Aviso 8255/2015, NC-ME | https://files.diariodarepublica.pt/2s/2015/07/146000000/2074220749.pdf | 2026-11-14; Diário da República lido em 2026-12-24 |
| Aviso 8256/2015, NCRF (NCRF 20 Rédito) | https://files.diariodarepublica.pt/2s/2015/07/146000000/2074920845.pdf | 2026-11-14; Diário da República lido em 2026-12-24 |
| CIRC art. 8.º, período de tributação | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc8.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRC art. 18.º, periodização | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc18.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRC art. 23.º-A, encargos não dedutíveis | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc23a.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRC arts. 29.º, 30.º, 31.º, 31.º-A, depreciações | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc31a.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRC art. 34.º, depreciações não dedutíveis | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc34.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRC art. 45.º-A, goodwill em 15 períodos (Lei 82/2023) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc45a.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRC art. 87.º, taxas de IRC 2026 (Lei 64/2025) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx | 2026-11-14 |
| CIRC art. 87.º-A, derrama estadual acima de 1.500.000 EUR | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87a.aspx | 2026-11-14 |
| CIRC art. 88.º, tributação autónoma | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc88.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRC arts. 120.º e 121.º, Modelo 22 e IES | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc121.aspx | 2026-11-14 |
| CIRC art. 123.º, obrigações contabilísticas | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc123.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIRS art. 28.º, regime simplificado e opção | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs28.aspx | 2026-11-14 |
| CIRS art. 31.º, coeficientes | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs31.aspx | 2026-11-14 |
| CIRS arts. 116.º e 117.º, registos da categoria B | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs116.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIVA art. 18.º, taxas | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva18.aspx | 2026-11-14 |
| CIVA art. 36.º, prazo de emissão das faturas | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva36.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| CIVA art. 41.º, periodicidade (650.000 EUR) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva41.aspx | 2026-12-24 |
| CIVA art. 27.º, prazo de pagamento | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva27.aspx | 2026-12-24 |
| Lei 65/2026, arts. 8.º e 12.º (combustíveis, periodicidade mensal) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/lei-65-2026.pdf | 2026-12-24 |
| CIVA art. 52.º, conservação por 10 anos (DL 49/2025) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva52.aspx | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| DL 28/2019 (versão consolidada AT): arts. 3.º, 4.º, 19.º e 20.º | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto_Lei_28_2019.pdf | 2026-11-14 e 2026-12-22 (art. 4.º, n.os 1, 4 e 5) |
| AT, Newsletter 39, faturas em PDF | https://info.portaldasfinancas.gov.pt/pt/at/Divulgacao/publicacoes_internas/Newsletter_AT/Documents/Newsletter-39-janeiro-2026.pdf | 2026-12-20 |
| AT, FAQ 5121, 5766, 5767 e 5768, inventários | https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/questoes_frequentes/pages/faqs-00628.aspx | 2026-12-25 |
| GOV.PT, registo da prestação de contas, atualizado em 27.11.2026 | https://www.gov.pt/servicos/pedir-a-prestacao-de-contas-do-registo-comercial | 2026-12-24 |
| Decreto-Lei 87/2018, novo art. 5.º do DL 8/2007 (prazo da IES) | https://files.diariodarepublica.pt/1s/2018/10/21000/0513005131.pdf | 2026-12-24 |
| Portaria 31/2019, art. 6.º, n.º 1, al. f) (pagamento do registo) e art. 14.º (revoga a Portaria 499/2007) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_31_2019.pdf | 2026-12-24 |
| IRN, registo da prestação de contas (quem entrega, registo automático) | https://registo.justica.gov.pt/Empresas/Registar-prestacao-de-contas | 2026-12-22 |
| Portaria 191/2025/1, art. 3.º, n.os 2 e 3 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_191_2025_1.pdf | 2026-12-01; n.º 3 lido em 2026-12-24 |
| DL 198/2012 (versão consolidada AT): arts. 3.º e 3.º-A | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto-Lei%20n%20_198_2012_24_08.pdf | 2026-11-14; art. 3.º-A lido em 2026-12-24 |
| AT, FAQ 5108 a 5769, comunicação de inventários | https://info.portaldasfinancas.gov.pt/pt/faturas/Pages/faqs-00981.aspx | 2026-12-24 |
| Decreto da Assembleia da República 124/XVII (OE 2027), art. 122.º, aprovado em 24.11.2026; publicação como lei não confirmada | https://app.parlamento.pt/webutils/docs/doc.pdf?path=c445e5b2-5910-4d64-9897-25d116509b2f&fich=63024757-51ad-4792-a3d2-dc85ccfa198b.docx&Inline=true | 2026-12-25 |
| Presidência da República, promulgação do OE 2027, 23.12.2026 | https://www.presidencia.pt/atualidade/toda-a-atualidade/2026/12/presidente-da-republica-promulga-lei-do-orcamento-do-estado-para-2027-e-requer-a-fiscalizacao-sucessiva-de-normas-ao-tribunal-constitucional/ | 2026-12-25 |
| Lei 58/2020, republicação do Regime Jurídico do RCBE, art. 15.º | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_58_2020.pdf | 2026-12-24 |
| AT, folha de rosto da IES/DA, Quadro 11 e instruções | https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/modelos_formularios/decl_anual_inf_contabilistica_fiscal/Documents/IES_DA_Folha_de_Rosto.pdf | 2026-12-24 |
| Lei 73-A/2025 (OE 2026), art. 95.º (SAF-T da contabilidade, inventários, faturas PDF) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei-73-A-2025.pdf | 2026-12-24 |
| Decreto Regulamentar 6/2018, republicação do DR 1-A/2011, arts. 54.º-A e 54.º-B (condição da taxa de 25,2 %) | https://files.diariodarepublica.pt/1s/2018/07/12500/0285102869.pdf | 2026-12-24 |
| Lei 73-A/2025, Diário da República, art. 95.º, n.º 2 (SAF-T da contabilidade: períodos de 2027, entrega em 2028) | https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096 | 2026-10-30 |
| Portaria 191/2025/1, IES/DA | https://files.diariodarepublica.pt/1s/2025/04/07500/0005800061.pdf | 2026-11-14 |
| Decreto Regulamentar 25/2009, texto original (Tabela II) | https://files.diariodarepublica.pt/1s/2009/09/17800/0627006285.pdf | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| Decreto Regulamentar 25/2009, versão AT (art. 19.º, elementos de reduzido valor) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/outros_diplomas/Documents/Dec_Regulamentar25_2009.pdf | 2026-11-14 |
| Portaria 467/2010, limites de custo das viaturas | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_467-2010.pdf | 2026-11-14; trechos aplicáveis lidos em 2026-12-01 |
| Estatuto da Ordem dos Contabilistas Certificados (texto da OCC, 2024), art. 10.º | https://www.occ.pt/sites/default/files/public/2024-09/Estatuto_2024.pdf | 2026-11-14 |
| GOV.PT, contribuições da entidade empregadora, atualizado em 19.10.2026 (23,75 % / 11 %) | https://www.gov.pt/servicos/obter-informacoes-sobre-as-contribuicoes-para-a-seguranca-social-pagamento-de-entidade-empregadora-por-trabalhador-por-conta-de-outrem | 2026-12-24 |
| Decreto-Lei 2/2018, Código Contributivo, arts. 162.º, n.os 1 e 3, 164.º, n.º 3, e 168.º, n.os 1 e 4 (rendimento relevante; 21,4 % / 25,2 %) | https://files.diariodarepublica.pt/1s/2018/01/00600/0023800242.pdf | 2026-12-24 |
| Segurança Social, Guia Prático, Trabalhadores Independentes (21,4 %, 25,2 %, 70 %/20 %) | https://www.seg-social.pt/ptss/pssd/documento/cmc1xyfxz00dekl2ynxz676sw | 2026-11-14 |
| Segurança Social, Guia Prático, Inscrição, Vinculação e Cessação de Atividade de Trabalhador por Conta de Outrem (19 May 2026: 23,75 % / 11 %) | https://www.seg-social.pt/ptss/pssd/documento/cmc1xlxpq00d9kl2y0p3inyft | 2026-11-14 |
| AT, Ofício Circulado 25045/2024 (taxas do IVA nos Açores e na Madeira) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/instrucoes_administrativas/Documents/Oficio_circulado_25045_2024.pdf | 2026-11-14 |

| CIRC art. 23.º, finalidade e prova documental dos gastos | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc23.aspx | 2026-12-01 |
| CIRC art. 29.º, elementos sujeitos a deperecimento | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc29.aspx | 2026-12-01 |
| CIRC art. 30.º, métodos e autorização de métodos alternativos | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc30.aspx | 2026-12-01 |
| CIRC art. 31.º, taxas, fatores e meses de utilização | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc31.aspx | 2026-12-01 |
| CIVA arts. 7.º e 8.º, facto gerador e exigibilidade | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva7.aspx ; https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva8.aspx | 2026-12-01 |

Not yet confirmed. The 2027 State Budget was approved by Parliament on 24 November 2026 (Decree 124/XVII) and the President decided to promulgate it on 23 December 2026, but its publication as law was not confirmed on 25 December 2026. Its article 122 would excuse every business from valuing stock for the 2026 period, move the accounting SAF-T to 2028 periods delivered in 2029, and accept PDF invoices until 31 December 2027. Do not rely on any of these until the law is published; check it before filing in January 2027. Any change after July 2018 to the conditions for the 25.2% social security rate, the CAE revision in force and the tax treatment of goodwill recognised before 2024 are also not settled. The old claim that the micro-entity annex is limited to 15 items has no source and must not be used. For each of these: Check this point with one of our partner accountants. Ask the client for the actual bank export format.

## Disclaimer

Esta skill e os respectivos resultados são disponibilizados apenas para fins informativos e de apoio ao cálculo e não constituem aconselhamento fiscal, jurídico ou financeiro. A Open Accountants e os seus colaboradores não aceitam qualquer responsabilidade por erros, omissões ou consequências decorrentes da utilização desta skill. Todos os resultados devem ser revistos e validados por um profissional qualificado (Contabilista Certificado membro da OCC) antes da submissão ou de qualquer actuação com base nos mesmos.

> Contributed by Michael Cutajar.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `portugal-bookkeeping` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/portugal-bookkeeping. If neither is available, confirm every figure against the official source pages cited above before relying on it.
