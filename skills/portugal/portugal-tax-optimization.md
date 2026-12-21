---
name: portugal-tax-optimization
description: "Utilize esta skill ao aconselhar sobre estratégias LEGAIS de minimização fiscal para contribuintes portugueses no ano fiscal de 2026, particulares, trabalhadores independentes (recibos verdes) e pequenos empresários. Acione com expressões como \"reduzir o meu imposto Portugal\", \"planeamento fiscal\", \"regime simplificado\", \"contabilidade organizada\", \"optimização do IRS\", \"segurança social trabalhador independente\", \"IVA\", \"recibos verdes\", \"Categoria B\", \"deduções Portugal\", ou qualquer questão sobre minimização legal do IRS ou IRC português. Cobre selecção de entidade, regime simplificado vs contabilidade organizada, tributação conjunta, IRS Jovem, deduções à coleta, amortizações, utilização de prejuízos, timing, optimização do IVA, segurança social, PPR, englobamento e linhas vermelhas (cláusula geral anti-abuso). Fora do âmbito, ver, pt-income-tax (cálculo da Categoria B), pt-irs-employees-investment (Categorias A, E, F, G, H), pt-nhr-ifici, pt-social-contributions, portugal-vat-return, pt-corporate-tax, portugal-crypto-tax. LEIA SEMPRE esta skill antes de prestar aconselhamento de optimização fiscal portuguesa. Trigger also on, \"reduce my tax Portugal\", \"tax planning\", \"regime simplificado\", \"organized accounts\", \"IRS optimization\", \"social security self-employed\", \"IVA\", \"recibos verdes\", \"Category B\", \"deductions Portugal\"."
version: 2.1
jurisdiction: PT
tax_year: 2026
last_updated: 2026-12-21
depends_on:
  - bookkeeping-workflow-base
category: tax-optimization
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: tax-optimization
type: decision
---

# Portugal Tax Optimization


Esta skill reúne as alavancas legais de planeamento fiscal em Portugal para 2026. Não repete os cálculos completos: liga às skills de domínio do mesmo pacote, que mandam quando os números divergem.

- `pt-income-tax`: IRS da Categoria B (coeficientes, regra dos 15%, IRS Jovem, retenções, pagamentos por conta).
- `pt-irs-employees-investment`: Categorias A, E, F, G e H, deduções à coleta, mínimo de existência, englobamento.
- `pt-nhr-ifici`: residentes não habituais (RNH) e IFICI.
- `pt-social-contributions`: Segurança Social dos trabalhadores independentes.
- `portugal-vat-return`: IVA, isenção do art. 53.º, declarações periódicas.
- `pt-corporate-tax`: IRC, derramas, tributações autónomas, prejuízos.
- `portugal-crypto-tax`: criptoativos.

A revisão anterior e as provas concluídas das skills portuguesas são reutilizadas apenas para as mesmas condições e anos. As condições corrigidas e as unidades ainda sem citação foram verificadas em 1 de dezembro de 2026. As datas originais das leituras reutilizadas ficam preservadas; uma estimativa ou remissão não equivale a uma decisão fiscal individual.

## Scope

This skill is the "which should I" guide for lawful IRS and IRC planning in Portugal in tax year 2026: simplified regime or organised accounts, joint or separate taxation, deductions people forget, depreciation, losses, timing, VAT and social security choices, retirement savings, capital income options, and where planning becomes abuse (LGT art. 38). The 2026 IRS bands are the ones cut by Decreto-Lei 212/2026 (4 November 2026, effect from 1 January 2026).

Who is in: Portuguese-resident individuals (employees, self-employed, landlords, investors) and small companies. Who is out: non-residents and the IFICI regime beyond pointers (`pt-nhr-ifici`), groups and transfer pricing, and anything to be filed: computations are estimates for a contabilista certificado to confirm.

### Quick reference

**Referência Rápida**

| Campo | Valor |
| --- | --- |
| Ano fiscal | Ano civil (1 de janeiro a 31 de dezembro) |
| Legislação primária | Código do IRS (CIRS); Código do IRC (CIRC); Código do IVA (CIVA); Código dos Regimes Contributivos (Lei 110/2009); Estatuto dos Benefícios Fiscais (EBF) |
| Anti-abuso | Cláusula geral anti-abuso: art. 38.º, n.º 2, da Lei Geral Tributária (LGT); procedimento no art. 63.º do CPPT |
| Autoridade fiscal | Autoridade Tributária e Aduaneira (AT) |
| Prazo de entrega | 1 de abril a 30 de junho do ano seguinte, por via eletrónica (Modelo 3; CIRS art. 60.º, n.º 1). Rendimentos de 2026: 1 de abril a 30 de junho de 2027 |
| Taxa marginal máxima (pessoas singulares) | 48% (acima de €86.634) mais taxa adicional de solidariedade de 5% acima de €250.000, ou seja até 53% (CIRS art. 68.º e 68.º-A) |
| Taxa de IRC (sociedades) | Taxa geral de 19% para períodos iniciados em 2026 e 18% para períodos iniciados em 2027 ([Lei 64/2025, art. 3.º, n.os 2 e 3](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx)). Para PME e Small Mid Cap elegíveis, 15% sobre os primeiros €50.000 de matéria coletável (CIRC art. 87.º, n.º 2). Ver `pt-corporate-tax` |
| Taxas de IVA | Continente 6%, 13% e 23% (CIVA art. 18.º, n.º 1). Açores 4%, 9% e 16%; Madeira 4%, 12% e 22% (ver `portugal-vat-return`) |
| Segurança social (trabalhador independente) | 21,4% (25,2% para empresários em nome individual e titulares de EIRL) sobre o rendimento relevante |
| IAS 2026 | €537,13 |

#### Escalões de IRS (2026)

**Escalões de IRS (2026)**: CIRS art. 68.º, n.º 1, na redação do Decreto-Lei 212/2026, de 4 de novembro (taxas dos escalões 1 a 6 reduzidas para os rendimentos obtidos em 2026, com efeitos desde 1 de janeiro de 2026).

| Escalão | Rendimento coletável (€) | Taxa normal (A) | Taxa média (B) |
| --- | --- | --- | --- |
| 1 | Até 8.342 | 12,20% | 12,200% |
| 2 | Mais de 8.342 até 12.587 | 15,20% | 13,212% |
| 3 | Mais de 12.587 até 17.838 | 20,70% | 15,416% |
| 4 | Mais de 17.838 até 23.089 | 23,60% | 17,277% |
| 5 | Mais de 23.089 até 29.397 | 30,60% | 20,136% |
| 6 | Mais de 29.397 até 43.090 | 34,60% | 24,732% |
| 7 | Mais de 43.090 até 46.566 | 43,10% | 26,103% |
| 8 | Mais de 46.566 até 86.634 | 44,60% | 34,658% |
| 9 | Superior a 86.634 | 48,00% | (não aplicável) |

Como a AT calcula (art. 68.º, n.º 2): o limite do maior escalão que cabe no rendimento é tributado à taxa média (B) desse escalão; o excedente é tributado à taxa normal (A) do escalão seguinte. Exemplo: €35.000 = 29.397 × 20,136% + (35.000 - 29.397) × 34,60% = €7.858,02.

- **Taxa adicional de solidariedade**: 2,5% sobre a parte do rendimento coletável entre €80.000 e €250.000; 5% acima de €250.000 _(CIRS art. 68.º-A, n.os 1 e 2)_
- **Mínimo de existência (2026)**: valor de referência igual ao maior entre €12.880 e 1,5 × 14 × IAS (€11.279,73), ou seja €12.880 _(CIRS art. 70.º, n.º 1)_. Aplica-se a quem tem rendimentos sobretudo de trabalho, pensões ou atividades da tabela do art. 151.º. A fórmula completa está em `pt-irs-employees-investment`.

## Ask the client first

- Resident in Portugal for 2026? Married or in a de facto union (joint or separate taxation)?
- Which categories of income: A (employment), B (self-employed, simplified or organised accounts), E (capital), F (rents), G (gains)?
- Category B: gross income, activity code (coefficient) and real expenses?
- Age, and whether IRS Jovem or a PPR is in play?
- Any property sale with reinvestment in a main home, or crypto held more than 365 days?

## Rates, bands and thresholds

Figures below were found on 2026-11-14 on the Portal das Finanças (AT consolidated codes and the AT copy of Decreto-Lei 212/2026). The full band table, solidarity surcharge and IRS Jovem are owned by `pt-income-tax`.

| Item | Figure | Tax year | Source |
| --- | --- | --- | --- |
| IRS bands 1 to 6, normal rates (Decreto-Lei 212/2026, effect from 1 January 2026) | 12.20% / 15.20% / 20.70% / 23.60% / 30.60% / 34.60% | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto-Lei-212-2026.pdf |
| IRS band limits for bands 1 to 6 (upper limits) | EUR 8,342 / 12,587 / 17,838 / 23,089 / 29,397 / 43,090 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx |
| IRS bands 7 to 9 (to EUR 46,566 / to EUR 86,634 / above) | 43.10% / 44.60% / 48.00% | 2026 | same |
| General family expenses: share / cap per taxpayer (single-parent families 45%, cap EUR 335) | 35% / EUR 250 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78b.aspx |
| Health expenses: share / cap per household | 15% / EUR 1,000 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78c.aspx |
| Education and training: share / cap per household | 30% / EUR 800 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78d.aspx |
| Home loan interest (contracts to 31 December 2011): cap | EUR 296 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78e.aspx |
| Care homes: share / cap | 25% / EUR 403.75 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs84.aspx |
| Alimony fixed by court or approved agreement | 20% | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs83a.aspx |
| VAT on invoices in listed sectors: share of VAT / cap per household | 15% / EUR 250 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78f.aspx |
| PPR retirement savings: 20% of payments, cap under 35 / 35 to 50 / over 50 | EUR 400 / EUR 350 / EUR 300 | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf-artigo-21-ordm-.aspx |
| Interest and other capital income: final withholding (aggregation optional) | 28% | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx |
| Dividends when aggregated: share included | 50% | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs40a.aspx |
| Residential letting: first test qualifying EBF45C 10% through 2029 or a more favourable rate; ordinary residential/other letting | 25% / 28% only outside applicable relief | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Ordinary resident property balance: public-support exception requires separate testing | 50% outside the statutory exception | 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_71_2018.pdf |

## The method, step by step


1. **Place each income** in its category and note which rules give a choice (aggregation of capital income, rents and gains; joint taxation; simplified regime or organised accounts).
2. **Compute both sides of each choice** with the 2026 bands (art. 68(2) method: average rate of the last full band plus the normal rate on the excess) using `pt-income-tax`.
3. **Collect every deduction**: check e-fatura for general family, health, education, housing, care homes and VAT-on-invoices deductions; add PPR and alimony.
4. **Time income and expenses** where the law allows (see "Estratégias de Timing").
5. **Test each idea against the anti-abuse clause** (LGT art. 38; CPPT art. 63). If in doubt, request a binding ruling.
6. **Hand the chosen position** to the return skills (`pt-return-assembly`).

### Repartição de Rendimentos e Estruturação

#### Empresário em Nome Individual (ENI) vs Sociedade (Lda)

- **Regime simplificado**: aplica-se a quem não ultrapassou €200.000 de rendimentos da Categoria B no ano anterior _(CIRS art. 28.º, n.º 2)_. Rendimento tributável = bruto × coeficiente: 0,75 para as atividades profissionais da tabela do art. 151.º; 0,35 para outras prestações de serviços; 0,15 para vendas de mercadorias e produtos, restauração, bebidas e hotelaria, com a exceção legal do alojamento local em moradia ou apartamento _(CIRS art. 31.º, n.º 1 a), b) e c))_. Outros coeficientes (0,95, 0,30, 0,10, 1 e 0,50) estão em `pt-income-tax`. Não se deduzem despesas reais além do coeficiente. Para os coeficientes 0,75 e 0,35 aplica-se a regra dos 15% (Secção 3).
- **Primeiros anos de atividade**: os coeficientes das alíneas b), c) e f) são reduzidos em 50% no ano de início e em 25% no ano seguinte, se não houver rendimentos das Categorias A ou H nesse ano; não se aplica se a atividade cessou há menos de 5 anos _(CIRS art. 31.º, n.os 10 e 11; ver `pt-income-tax`)_.
- **Contabilidade organizada**: o simplificado cessa quando €200.000 são ultrapassados em dois períodos consecutivos ou, num único período, em mais de 25% (mais de €250.000); a mudança obrigatória produz efeitos no período seguinte. A opção pode ser feita no início ou até ao fim de março do ano em que produz efeitos e mantém-se até alteração tempestiva _(CIRS art. 28.º, n.os 4 a 6)_. O lucro segue as regras fiscais do IRC com as adaptações do IRS; não basta pagar uma despesa pessoal ou antecipar um pagamento para a deduzir. Requer contabilidade e contabilista certificado. Compare o lucro fiscal, contribuições e honorários, não apenas a margem do coeficiente.
- **Sociedade (Sociedade Unipessoal por Quotas, Lda, ou SA)**: taxa geral de IRC de 19% nos períodos iniciados em 2026 e de 18% nos iniciados em 2027, com 15% sobre os primeiros €50.000 para PME _(CIRC art. 87.º, n.º 2; Lei 64/2025, art. 3.º)_. A taxa reduzida exige a qualificação efetiva PME/Small Mid Cap e as condições de atividade e de minimis; não se presume apenas pelo volume de negócios. Uma qualificação não estabelecida impede essa comparação individual. Check this point with one of our partner accountants. Acrescem as derramas efetivamente aplicáveis e tributações autónomas (ver `pt-corporate-tax`). Os lucros distribuídos a sócios residentes pagam 28% de taxa liberatória _(CIRS art. 71.º, n.º 1)_ ou, por opção de englobamento, entram em apenas 50% nos escalões progressivos quando a sociedade pagadora tem sede ou direção efetiva em Portugal e está sujeita e não isenta de IRC, e o beneficiário é residente; não se generaliza esta regra a qualquer dividendo estrangeiro _(CIRS art. 40.º-A, n.os 1 e 2)_.
- **Comparação de regimes.** Simule o IRS e a Segurança Social nos dois regimes da Categoria B com os mesmos rendimentos. No simplificado, aplique o coeficiente da atividade e confirme os encargos a justificar e as contribuições dedutíveis. Na contabilidade organizada, use os gastos fiscalmente aceites. Compare o custo total, incluindo os honorários. O coeficiente de 0,75 por si só não determina a escolha. Para uma sociedade, compare com o mesmo lucro antes de impostos e inclua IRC, derramas, tributações autónomas, formalidades, contabilidade e imposto sobre dividendos se houver distribuição. Verifique a opção pelo englobamento antes de usar os 28% no cenário de distribuição.

#### Tributação Conjunta

Casados e unidos de facto são tributados separadamente por defeito. Podem optar pela tributação conjunta todos os anos; ambos fazem a opção na declaração _(CIRS art. 59.º; ver `pt-irs-employees-investment`)_. Na tributação conjunta as taxas aplicam-se ao rendimento coletável dividido por dois e o resultado é multiplicado por dois _(CIRS art. 69.º, n.os 1 e 3)_. A divisão por dois favorece casais com rendimentos muito desiguais (Exemplo 2). Atenção: na tributação separada os limites das deduções por agregado são divididos entre os cônjuges, e o limite global das deduções do art. 78.º, n.º 7, depende do rendimento coletável. Simular os dois cenários no Portal das Finanças.

#### IRS Jovem

Quem tem até 35 anos e não é dependente pode isentar parte dos rendimentos das Categorias A e B nos primeiros 10 anos de obtenção de rendimentos, por opção na declaração _(CIRS art. 12.º-B, n.º 1)_. A isenção é de 100% no 1.º ano, 75% do 2.º ao 4.º, 50% do 5.º ao 7.º e 25% do 8.º ao 10.º, com o limite de 55 × IAS = €29.542,15 por ano em 2026 _(CIRS art. 12.º-B, n.º 5)_. Não está disponível para quem beneficia ou beneficiou de RNH/IFICI, optou pelo art. 12.º-A ou não tem a situação tributária regularizada. Contam os anos de rendimentos não como dependente; os anos sem A/B suspendem a contagem, sem ultrapassar a idade máxima. Cálculo em `pt-income-tax`.

#### RNH / IFICI

Para optimização sob RNH/IFICI ver skill `pt-nhr-ifici`.

### Deduções que a Maioria Esquece (Optimização equivalente a PTKP)

#### Deduções à Coleta: CIRS art. 78.º a 78.º-F, 83.º-A e 84.º

**Deduções à Coleta (2026)**

| Categoria | Dedução | Limite | Fonte |
| --- | --- | --- | --- |
| Despesas gerais familiares | 35% das faturas com NIF (45% em famílias monoparentais) | €250 por sujeito passivo (€335 monoparental) | Art. 78.º-B, n.os 1 e 9 |
| Saúde | 15% das despesas de saúde | €1.000 por agregado | Art. 78.º-C, n.º 1 |
| Educação e formação | 30% das despesas | €800 por agregado (mais até €300 quando a diferença provém de renda de estudante deslocado; a própria dedução de renda tem máximo de €400) | Art. 78.º-D, n.º 1 |
| Habitação: renda | 15% da renda elegível da habitação própria e permanente, deduzidos os apoios oficiais | Para rendimentos de 2026 declarados em 2027, o limite geral é €900. Para rendimentos de 2027, passa a €1.000. Em ambos os anos prevalece o limite do n.º 4 se for superior. Ver cálculo abaixo. | [CIRS art. 78.º-E, n.os 1 a), 4 e 10 e regras transitórias](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78e.aspx) |
| Habitação: juros | 15% dos juros, só contratos até 31 de dezembro de 2011 | €296 (€450 para rendimento coletável até ao 1.º escalão, com escala até €30.000) | Art. 78.º-E, n.os 1 b) e 5 |
| Lares | 25% dos encargos com lares e apoio domiciliário | €403,75 | Art. 84.º, n.º 1 |
| Pensão de alimentos | 20% dos montantes fixados por sentença ou acordo homologado, se o beneficiário não fizer parte do agregado | Conta para o limite global do art. 78.º, n.º 7 | Art. 83.º-A, n.º 1 |
| IVA em faturas (e-fatura) | 15% do IVA em restauração e alojamento, cabeleireiros, oficinas auto e moto, veterinários e outros setores; 100% do IVA dos passes de transportes públicos; 30% nos setores desportivos previstos; 35% em medicamentos veterinários; os setores culturais acrescentados para 2026 seguem as condições do art. 78.º-F | €250 por agregado | Art. 78.º-F, n.os 1, 3, 6 e 8 |
| PPR | 20% das entregas | €400 / €350 / €300 conforme a idade | EBF art. 21.º, n.º 2 |
| Donativos | Benefício individual não estabelecido | Não utilizar a antiga indicação genérica de 15% | Check this point with one of our partner accountants. |

**Limite da dedução das rendas.** Use o rendimento coletável R após o divisor do art. 69.º na tributação conjunta. B é o limite superior do primeiro escalão do ano dos rendimentos. O [art. 78.º-E e as normas transitórias](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78e.aspx) dão os seguintes limites antes do limite global.

- Em 2026, com 75% do aumento, use €1.050 até B. Acima de B e até €30.000, compare €900 com €750 + €300 × (€30.000 − R) / (€30.000 − B) e use o maior.
- Em 2027, com 100% do aumento, use €1.100 até B. Acima de B e até €30.000, compare €1.000 com €800 + €300 × (€30.000 − R) / (€30.000 − B) e use o maior.
- Acima de €30.000 aplica-se o limite geral do ano. A dedução nunca excede 15% da renda elegível líquida de apoios. Para outros anos consulte a redação aplicável e o Guia `pt-irs-employees-investment`.

Para o arrendamento, confirme o contrato ao abrigo do RAU ou NRAU. No direito real de habitação duradoura, identifique o ano em que as importâncias são tributáveis para o proprietário. Confirme a fatura comunicada de serviço isento de IVA na classe 68200, a comunicação do senhorio nos termos do art. 115.º, n.º 5 quando dispensado de faturar, ou a documentação admitida para as entidades do art. 78.º, n.º 6 b) ii). Não acumule as deduções de renda e juros. Na tributação separada, se o limite for definido por agregado, cada cônjuge ou unido de facto dispõe de metade do limite. A percentagem aplica-se às despesas próprias e a metade das despesas dos dependentes (arts. 78.º-E, n.os 1, 2 e 6 e 78.º, n.º 14).

Cada taxa pressupõe a despesa e prova legalmente elegíveis, não qualquer gasto com essa descrição: saúde não reembolsada e IVA/prescrição aplicáveis; educação por prestador reconhecido, sem duplicação com Categoria B; estudante deslocado até 25 anos e a mais de 50 km, com a comunicação exigida. Alimentos têm de estar pagos, não reembolsados, sem outra dedução pelo mesmo beneficiário; para filhos adultos aplicam-se os requisitos do art. 13.º, n.º 5 b). Lares/apoio têm o âmbito pessoal, limite de rendimentos dos familiares e setores do art. 84.º. Ver as condições em `pt-irs-employees-investment` e nas fontes, não apenas os limites da tabela.

O limite global das deduções de saúde, educação, habitação, pensões de alimentos, IVA em faturas e lares depende do rendimento coletável _(CIRS art. 78.º, n.º 7)_; as despesas gerais familiares e os dependentes ficam fora desse limite. Os benefícios fiscais, incluindo a dedução PPR nos termos do EBF art. 21.º, estão sujeitos aos limites aplicáveis do art. 78.º. Ver `pt-irs-employees-investment`.

As faturas comunicadas à AT até ao fim de fevereiro do ano seguinte contam para as deduções _(art. 78.º-B, n.º 5)_. A AT mostra os valores até 15 de março e o contribuinte pode reclamar até 31 de março _(art. 78.º-B, n.os 6 e 7)_. Um trabalhador independente só deduz como despesas pessoais as faturas fora da sua atividade _(art. 78.º-B, n.º 4)_.

#### Deduções Específicas da Categoria B (Contabilidade Organizada)

- **Deduções Específicas da Categoria B**: em contabilidade organizada, o lucro tributável segue as regras do IRC. Deduzem-se gastos reais: renda de escritório, equipamento, serviços profissionais, deslocações, formação, telecomunicações, seguros, depreciações e a Segurança Social obrigatória. Os gastos têm de ser incorridos ou suportados para obter ou garantir rendimentos sujeitos a imposto e documentados (CIRC art. 23.º, por remissão do CIRS art. 32.º). A afetação parcial da habitação tem o limite próprio do art. 33.º; não há dedução automática de toda a Segurança Social ou despesa pessoal.

#### Regime Simplificado: Regra de Justificação dos 15%

- **Regra de Justificação dos 15%**: para os coeficientes 0,75 e 0,35, acresce ao rendimento tributável a diferença positiva entre 15% do bruto dessas prestações de serviços e a soma de _(CIRS art. 31.º, n.º 13)_:
  - a) €4.587,09 (dedução específica da Categoria A, 8,54 × IAS) ou, se maior, as contribuições obrigatórias para a Segurança Social não deduzidas ao abrigo do art. 31.º, n.º 2;
  - b) despesas com pessoal comunicadas à AT;
  - c) rendas de imóveis afetos à atividade, em faturas comunicadas;
  - d) 1,5% do valor patrimonial tributário (VPT) dos imóveis próprios afetos à atividade (4% em hotelaria e alojamento local);
  - e) outras despesas da atividade em faturas comunicadas à AT (materiais, eletricidade, água, comunicações, deslocações e outras);
  - f) importações e aquisições intracomunitárias da atividade.
- **Uso misto**: rendas, imóveis e outras despesas só parcialmente afetos à atividade contam a 25% _(art. 31.º, n.º 14)_.
- **Afetação**: as faturas e os imóveis afetos à atividade identificam-se no Portal das Finanças até ao fim de fevereiro do ano seguinte _(art. 31.º, n.º 15)_.
- **Segurança Social**: no simplificado, com coeficientes 0,75 e 0,35, deduzem-se as contribuições obrigatórias da atividade na parte que exceda 10% do bruto, até ao rendimento líquido _(art. 31.º, n.º 2)_.

Peça sempre NIF em todas as compras profissionais. Sem outras importâncias elegíveis nem contribuições não deduzidas superiores à dedução específica, a diferença entre €4.587,09 e 15% do bruto é o valor a evidenciar. Exemplo nessa hipótese: bruto de €40.000 dá 15% = €6.000; faltam €1.412,91 em despesas comunicadas para não haver acréscimo.

### Optimização de Amortizações

#### Amortizações: Contabilidade Organizada

**Amortizações: Contabilidade Organizada** _(Decreto Regulamentar 25/2009)_

As depreciações aceites fiscalmente usam as taxas específicas da Tabela I (por setor) ou, na falta delas, as taxas genéricas da Tabela II anexas ao Decreto Regulamentar 25/2009 (art. 5.º). As taxas anuais da linha reta abaixo constam do texto original publicado no Diário da República (1.ª série, n.º 178, 14 de setembro de 2009); prevalece a Tabela I quando aplicável. Bens usados, abertura de escrita, grandes reparações e obras em imóveis alheios seguem a utilidade esperada do art. 5.º, n.º 2, não uma taxa automática da tabela. O código 2250 usa a redação da Lei82-D/2014, art. 23.º. Em edifícios de uso misto, manda a característica predominante; o mobiliário exclui arte/antiguidades e tem a exceção dos centros de formação profissional indicada abaixo.

| Categoria de Ativo (código da Tabela II) | Taxa |
| --- | --- |
| Edifícios habitacionais (2010) | 2% |
| Edifícios comerciais e administrativos (2015) | 2% |
| Edifícios industriais (2020) | 5% |
| Edifícios afetos a hotéis, restaurantes, garagens, saúde, ensino e serviços recreativos e culturais (2025) | 5% |
| Mobiliário (2430), excluindo arte/antiguidades | 12,5%; afeto a centro de formação: máximo16,66%, salvo taxa superior na tabela |
| Computadores (2240) | 33,33% |
| Programas de computadores (2440) | 33,33% |
| Aparelhos telemóveis (2251) | 20% |
| Viaturas automóveis ligeiras e mistas (2375) | 25% |
| Máquinas não especificadas (2295) | 12,5% |
| Equipamento básico de um setor | Taxa específica da Tabela I para esse setor; na falta dela, o código da Tabela II do tipo de ativo |
| Equipamentos de energia solar, fotovoltaica ou eólica (2250) | 8% (redação da Lei 82-D/2014, art. 23.º) |

- **Limite amortização viaturas**: não são aceites as depreciações de viaturas ligeiras de passageiros ou mistas, incluindo elétricas, na parte do custo de aquisição que excede o montante fixado por portaria _(CIRC art. 34.º, n.º 1 e); DR 25/2009, art. 11.º)_. Para viaturas adquiridas em períodos iniciados a partir de 1 de janeiro de 2015, o montante é: €62.500 para veículos exclusivamente elétricos; €50.000 para híbridos plug-in; €37.500 para veículos a GPL ou gás natural veicular; €25.000 para as restantes _(Portaria 467/2010, art. 1.º, n.º 4, na redação da Lei 82-D/2014, art. 24.º)_. A versão anterior desta skill dava €37.500 para "outras" viaturas: é o limite das viaturas a GPL ou GNV; as viaturas a gasolina ou gasóleo têm €25.000. O limite não se aplica aos bens afetos ao serviço público de transportes ou destinados a aluguer na atividade normal (DR25/2009 art. 11.º, n.º 2). A tributação autónoma tem os seus próprios testes (ver `pt-corporate-tax`).

#### Regime Simplificado

- **Regime Simplificado**: não há depreciações autónomas. O coeficiente substitui todas as despesas. Comprar um ativo não gera dedução adicional, salvo na regra dos 15% se a fatura for de despesa da atividade.

#### Reinvestimento de Mais-Valias (IRC, Sociedades)

- **Reinvestimento de Mais-Valias (IRC)**: o saldo positivo entre mais-valias e menos-valias na venda de ativos fixos tangíveis, intangíveis e biológicos não consumíveis, detidos há pelo menos um ano, conta apenas em metade, quando o valor de realização é reinvestido em ativos elegíveis no período anterior, no próprio período ou até ao fim do 2.º período seguinte _(CIRC art. 48.º, n.º 1)_. Exige ainda os ativos e condições dos n.os 1 b), 3, 5 e 8 a 10: não basta comprar qualquer ativo, designadamente uma propriedade de investimento. O reinvestimento parcial é proporcional. Declare a intenção e a concretização. Em IRC, se o reinvestimento ficar por cumprir total ou parcialmente no fim do segundo período seguinte ao da realização, acrescente ao rendimento desse período a diferença não incluída no lucro tributável ou a parte proporcional em falta, majorada em 15% ([CIRC art. 48.º, n.º 6](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc48.aspx)). Na Categoria B com contabilidade organizada, a remissão do art. 32.º do CIRS permite aplicar o regime e o art. 31.º, n.º 6 determina o mesmo acréscimo em caso de incumprimento. Para operações antigas, confirme a eventual suspensão do prazo antes de concluir que houve incumprimento.

### Utilização de Prejuízos

#### Prejuízos da Categoria B (Trabalhadores Independentes)

- **Prejuízos da Categoria B**: o resultado líquido negativo da Categoria B reporta-se aos 12 anos seguintes, apenas contra resultados positivos da Categoria B e de harmonia com a parte aplicável do CIRC art. 52.º, incluindo o limite ordinário de 65%; a exceção depende da natureza e ano efetivos do prejuízo _(CIRS art. 55.º, n.º 1 a))_. No regime simplificado não se geram prejuízos, porque o coeficiente produz sempre rendimento positivo; mas prejuízos anteriores à entrada no simplificado podem ser deduzidos nesse regime _(art. 55.º, n.º 4)_.
- **Restrição-chave**: o resultado negativo de qualquer categoria só se deduz a resultados positivos da mesma categoria _(art. 55.º, n.º 1)_. Um prejuízo da Categoria B não reduz o salário (Categoria A), os rendimentos de capitais (Categoria E) nem outras categorias.

#### Prejuízos da Categoria F (Rendas)

- O resultado negativo da Categoria F reporta-se aos 6 anos seguintes _(art. 55.º, n.º 1 b))_. O reporte perde-se se o imóvel não gerar rendimentos da Categoria F em pelo menos 36 meses, seguidos ou interpolados, nos 5 anos seguintes _(art. 55.º, n.º 8)_.

#### IRC (Sociedades)

- **IRC (Sociedades): Prejuízos**: os prejuízos fiscais deduzem-se aos lucros tributáveis de um ou mais períodos posteriores, sem limite de tempo, nas deduções feitas em períodos iniciados a partir de 1 de janeiro de 2023, incluindo prejuízos anteriores cujo prazo ainda corria nessa data _(CIRC art. 52.º, n.º 1; Lei 24-D/2022, art. 228.º, n.º 1)_. A dedução de cada ano não pode exceder 65% do lucro tributável desse ano; a parte não deduzida passa para os anos seguintes _(art. 52.º, n.º 2)_. O limite sobe 10 pontos (75%) quando a diferença resulta de prejuízos de 2020 e 2021 _(Lei 27-A/2020, art. 11.º, n.º 2)_. Prejuízos anteriores a 2023 de períodos abrangidos pelo REAID (art. 6.º, n.º 1, da Lei 61/2014) mantêm o prazo em vigor em 31 de dezembro de 2022 _(Lei 24-D/2022, art. 228.º, n.º 2)_. Os prejuízos perdem-se se mudar a titularidade de mais de 50% do capital ou a maioria dos direitos de voto, salvo as exceções do n.º 9 ou quando a operação não teve como objetivo principal, ou um dos principais, a evasão fiscal, nomeadamente por razões económicas válidas _(art. 52.º, n.os 8 e 9)_. Ver a skill `pt-corporate-tax`.

#### Menos-Valias (Categoria G)

- **Menos-Valias mobiliárias (Categoria G)**: o saldo negativo de ações, outros valores mobiliários, derivados e criptoativos reporta-se aos 5 anos seguintes só quando o contribuinte opta pelo englobamento ou é obrigado a ele _(CIRS art. 55.º, n.º 1 d))_. Quem fica na taxa autónoma de 28% não reporta perdas.
- **Menos-valias imobiliárias**: a parte do saldo negativo incluída nos termos do art. 43.º, n.º 2, reporta-se aos 5 anos seguintes _(art. 55.º, n.º 1 c))_.

### Estratégias de Timing

**Estratégias de Timing**

| Estratégia | Detalhe |
| --- | --- |
| Pagamentos por conta de IRS | Quem tem rendimentos da Categoria B faz três pagamentos por conta até 20 de julho, 20 de setembro e 20 de dezembro. O total é 65% do valor da fórmula legal, e um pagamento abaixo de €50 não é exigível (CIRS art. 102.º, n.os 1 a 3). Se as retenções e pagamentos já feitos cobrirem o imposto do ano, ou a atividade parar, pode deixar de pagar; pode também reduzi-los, mas uma diferença superior a 20% pode gerar juros compensatórios apenas nas condições do n.º 6, incluindo liquidação do penúltimo ano até 31 de maio e manutenção do agregado (art. 102.º; ver `pt-income-tax`) |
| Diferir faturação para janeiro | O regime depende dos testes do art. 28.º, incluindo as condições de saída acima. A tributação da Categoria B segue o momento em que a fatura é obrigatória para IVA ou, quando não é obrigatória, o pagamento/disponibilização; com contabilidade, aplica-se o CIRC art. 18.º. Não deslocar rendimento pela simples emissão tardia de uma fatura |
| Antecipar despesas antes do fim do ano | Em contabilidade organizada, reconhecer gastos e depreciações no período legal a que pertencem; pagar adiantamentos ou comprar um ativo em dezembro não dá dedução integral imediata. No simplificado, só despesas elegíveis ajudam no teste dos 15%, sem duplicação |
| Validação e-fatura | Confirmar que todas as faturas com NIF estão comunicadas e classificadas no Portal das Finanças até ao fim de fevereiro (CIRS art. 78.º-B, n.º 5; art. 31.º, n.º 15). Maximiza as deduções à coleta e a regra dos 15% |
| Tributação conjunta vs separada | Simular ambos os cenários todos os anos. Especialmente vantajosa quando um dos cônjuges não tem rendimento ou tem rendimento baixo |
| Atualização da base contributiva | No regime trimestral, entregue a declaração até ao fim de janeiro, abril, julho e outubro. A base aplica-se ao mês da declaração e aos dois seguintes ([arts. 151.º-A e 163.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575)). Uma quebra de rendimento pode reduzir a base, sujeita aos limites e às regras de ajuste até 25% em escalões de 5% (ver «Optimização da Segurança Social»). |
| Diferimento de mais-valias | Reinvestir o valor da venda em nova habitação própria e permanente entre 24 meses antes e 36 meses depois da venda (CIRS art. 10.º, n.º 5) para excluir a mais-valia |
| Prazo de detenção | Valores mobiliários admitidos à negociação e organismos de investimento coletivo abertos, nas condições do art. 43.º, n.º 5: exclusão do saldo positivo ou negativo de 10% se detidos mais de 2 e menos de 5 anos, 20% de 5 a menos de 8, 30% a partir de 8; ficam de fora os rendimentos do n.º 3 e do art. 72.º, n.º 18, alíneas b) e c). Criptoativos: ver a hipótese condicionada do Exemplo 3; o prazo sozinho não decide o resultado |

### Optimização do IVA

**Optimização do IVA**

| Tópico | Detalhe |
| --- | --- |
| Limiar de isenção | Volume de negócios em território nacional no ano civil anterior até €15.000, sem exportações ou atividades conexas: isento ao abrigo do art. 53.º, n.º 1, do CIVA. Não liquida IVA nem deduz IVA. Rever todos os anos |
| Saída da isenção | A isenção termina no ano seguinte se o limiar for ultrapassado, e de imediato se no ano em curso o limiar for excedido em mais de 25% (€18.750) (CIVA art. 58.º, n.º 2 b) e n.º 4 b); ver `portugal-vat-return`) |
| Registo acima do limiar | Regime normal com declarações periódicas: trimestrais se o volume de negócios do ano anterior foi inferior a €650.000, mensais se igual ou superior; entrega até ao dia 20 do 2.º mês seguinte, com junho/2.º trimestre até 20 de setembro e ajustamentos de dia útil; pagamento ordinário até ao dia 25 correspondente. Recuperação depende da afetação, documentação e exclusões legais |
| Regime simplificado de IVA | Para prestadores de serviços e pequenos comerciantes, a isenção do art. 53.º é uma possível alternativa ao regime normal, com condições próprias. Não se excluem outros regimes especiais; uma opção individual neles não está estabelecida. Check this point with one of our partner accountants. |
| Taxas | Continente 6%, 13% e 23% (CIVA art. 18.º, n.º 1). Açores 4%, 9% e 16%. Madeira 4%, 12% e 22% (ver `portugal-vat-return`) |
| Planeamento da dedução do IVA | No regime normal, só IVA elegível e documentado para operações com direito à dedução, sujeito às exclusões do CIVA art. 21.º. Uso económico/privado exige afetação objetiva; operações económicas tributadas/isentas têm as regras de percentagem ou afetação real do art. 23.º (ver `portugal-vat-return`) |
| IVA em serviços transfronteiriços | Nos serviços abrangidos pela regra geral B2B, testar o estabelecimento efetivamente adquirente, a qualidade do cliente e as exceções de localização (por exemplo imóveis). Quando localizados noutro Estado membro e sujeitos à autoliquidação pelo cliente, não liquidar IVA português; confirmar a prova do cliente/VIES |
| Declaração recapitulativa | Nos períodos com serviços a sujeitos passivos cuja sede, estabelecimento estável destinatário ou, na sua falta, domicílio fique noutro Estado-Membro, inclua os que não sejam tributáveis em Portugal por aplicação do art. 6.º, n.º 6 a) do CIVA. Pode omitir os isentos no Estado-Membro de tributação. Aplique os prazos e condições do art. 30.º do RITI (art. 23.º do RITI e art. 29.º, n.os 1 i) e 17 do CIVA). |

### Optimização da Segurança Social

#### Contribuições dos Trabalhadores Independentes

- **Taxa**: 21,4% para trabalhadores independentes e 25,2% para empresários em nome individual e titulares de EIRL. Para cônjuges e unidos de facto abrangidos, ver o quadro abaixo ([Código dos Regimes Contributivos, arts. 133.º, 134.º e 168.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575)).
- **Cálculo do rendimento relevante**: trimestral, com base nos rendimentos do trimestre anterior: 70% das prestações de serviços; 20% das vendas de bens e dos serviços de hotelaria, restauração e bebidas declarados como tal. A base mensal é um terço do rendimento relevante do trimestre.
- **Mínimo**: falta conciliar a atualização pelo IAS prevista no [art. 163.º, n.os 2 e 8](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575) com o valor indicado na orientação administrativa. Não use aqui um valor para a contribuição mínima do art. 163.º, n.º 2, nem os encargos de início ou reinício que dela dependam (art. 165.º). Check this point with one of our partner accountants.
- **Limite máximo**: a base de incidência mensal tem o limite de 12 × IAS = €6.445,56 (IAS 2026 = €537,13).
- **Declaração e pagamento**: declaração trimestral até ao fim de janeiro, abril, julho e outubro; pagamento todos os meses entre o dia 10 e o dia 20 do mês seguinte.
- **Contabilidade organizada**: a Segurança Social fixa em outubro a base mensal do ano civil seguinte. Corresponde a 1/12 do lucro tributável do ano anterior, com um mínimo de 1,5 × IAS (€805,70 usando o IAS de 2026). Neste regime não há declaração trimestral. Para passar ao apuramento trimestral a partir de janeiro, é necessário pedir a alteração no prazo da notificação ([arts. 151.º-A, 162.º, 163.º e 164.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575)). Para 2027, [o prazo terminou em 30 de novembro de 2026](https://www.gov.pt/noticias/declaracao-trimestral-trabalhadores-independentes-podem-mudar-ate-30-de-novembro). No início ou reinício aplica-se o regime trimestral até a Segurança Social conhecer a declaração de IRS comunicada pela AT ([art. 57.º-D](https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-regulamentar/2011-56720826)). Ver `pt-social-contributions`.

#### Isenções e Reduções

**Isenções e Reduções**

| Situação | Tratamento |
| --- | --- |
| Primeiros 12 meses de atividade | O primeiro enquadramento produz efeitos no primeiro dia do 12.º mês posterior ao mês de início. Se a atividade cessar nos primeiros 12 meses e recomeçar nos 12 meses seguintes à cessação, a contagem fica suspensa e retoma no primeiro dia do mês do reinício. Nos restantes reinícios, o enquadramento produz efeitos no primeiro dia desse mês. Pode pedir a antecipação nos períodos da declaração trimestral, com efeitos no primeiro dia do mês seguinte ao pedido ([arts. 145.º e 146.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575), [art. 57.º-A](https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-regulamentar/2011-56720826)) |
| Meses 13 a 24 | Não se aplica aqui uma redução automática de 50%. Uma redução específica não estabelecida é não utilizável. Check this point with one of our partner accountants. |
| Acumulação trabalho dependente + independente | Isento como independente se o rendimento relevante médio mensal for inferior a 4 × IAS = €2.148,52 e as duas atividades forem para entidades distintas sem relação de domínio/grupo, o outro regime obrigatório cobrir todas as eventualidades e a remuneração mensal média relevante no trimestre anterior à verificação atingir 1 × IAS (€537,13 em 2026). Se as restantes condições se verificarem, ao atingir ou ultrapassar 4 IAS só o excesso entra na base, sem ajuste de 25% ([arts. 157.º e 163.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575), [art. 59.º](https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-regulamentar/2011-56720826)) |
| Pensionista | Isento se recebe pensão de invalidez ou velhice (nacional ou estrangeira), se a atividade for legalmente cumulável com a pensão ([art. 157.º, n.º 1, al. b)](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575)) |
| Cônjuge do empresário | O cônjuge que trabalha efetivamente com o independente de forma regular e permanente fica abrangido pelo mesmo regime, tal como o unido de facto que cumpra os requisitos da Lei n.º 7/2001, à taxa de 21,4% (25,2% no caso de ENI ou EIRL). O cálculo individual da base/ajuste do cônjuge e a alternativa de contratação como trabalhador dependente não ficam estabelecidos. Check this point with one of our partner accountants. |

#### Estratégias de Optimização

- **Início de atividade**: o primeiro enquadramento produz efeitos no primeiro dia do 12.º mês posterior ao mês do início, sujeito à continuidade, suspensão/reinício e eventual pedido antecipado ([arts. 145.º e 146.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575)); não confundir adiamento do enquadramento com uma isenção universal de doze meses. No IRS, a redução de certos coeficientes nos dois primeiros anos depende das condições indicadas em «Empresário em Nome Individual (ENI) vs Sociedade (Lda)» (CIRS, art. 31.º, n.os 10 e 11). Planear o arranque com estes dois efeitos.
- **Acumulação trabalho dependente + freelance**: testar todas as condições da isenção e a sua produção de efeitos; um salário ou contrato sozinho não prova a isenção, e a fronteira de 4 IAS não é uma isenção integral de qualquer faturação.
- **Ajuste da base**: o independente pode escolher uma base até 25% acima ou abaixo do valor apurado, em escalões de 5% ([arts. 163.º e 164.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575)), sujeito aos limites legais, incluindo 12 × IAS; não se aplica à base do excesso por acumulação, nem ao lucro tributável sem opção trimestral. A contribuição mínima do art. 163.º, n.º 2, continua por confirmar. Compare o custo contributivo e os efeitos possíveis na proteção segundo o regime e a carreira reais; não se projeta aqui um aumento ou redução garantidos de qualquer prestação futura. Decidir com o cliente.
- **Entidades contratantes**: uma pessoa coletiva ou uma pessoa singular com atividade empresarial que beneficie, no ano civil, de mais de 50% do valor total da atividade do independente tem contribuição própria se o trabalhador estiver obrigado a contribuir e obtiver pelo menos 6 IAS em serviços nesse ano (€3.222,78 em 2026). Agregam-se os serviços às empresas do mesmo grupo ([arts. 140.º, 140.º-A e 167.º](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575)). Não basta a percentagem isolada (ver `pt-social-contributions`). Diversificar clientes pode alterar a percentagem, mas não pode disfarçar trabalho dependente.
- **PPR (Plano Poupança Reforma)**: dedução à coleta de 20% das entregas, com limite de €400 (menos de 35 anos), €350 (35 a 50 anos) e €300 (mais de 50 anos), por sujeito passivo; a idade conta a 1 de janeiro do ano da entrega; entregas depois da reforma não dão dedução _(EBF art. 21.º, n.os 2, 9 e 10)_.

### Investimento e Reforma

**Investimento e Reforma**

| Instrumento | Tratamento Fiscal |
| --- | --- |
| PPR (Plano Poupança Reforma) | Dedução à coleta de 20% das entregas, com limite por idade (EBF art. 21.º, n.º 2). No reembolso total ou parcial nas condições da lei, incluindo prestações durante um período não superior a dez anos, a matéria coletável é 2/5 do rendimento, tributado autonomamente a 20%, ou seja 8% efetivos (art. 21.º, n.º 3 b)). Prestações regulares e periódicas fora dessa alínea seguem a Categoria H. Reembolso que não seja por morte nem ocorra numa das situações legais depois de pelo menos 5 anos contados de cada entrega: as deduções são devolvidas à coleta com mais 10% por cada ano ou fração (art. 21.º, n.º 4). Reembolso fora das situações legais: taxa-base de 21,5% (art. 21.º, n.º 5), sem prejuízo das reduções do CIRS art. 5.º, n.º 3, quando as entregas da primeira metade sejam pelo menos 35% do total. A situação legal concreta de reembolso e essa redução não estão apuradas aqui. Check this point with one of our partner accountants. |
| Juros de depósitos | Taxa liberatória de 28% ou opção pelo englobamento (CIRS art. 71.º, n.os 1 e 9). Compare a liquidação completa com e sem opção; a taxa marginal isolada não decide o resultado |
| Dividendos (sociedades portuguesas) | Taxa liberatória de 28%. Se optar pelo englobamento, apenas 50% entram no rendimento (art. 40.º-A, n.º 1): no escalão máximo, 50% × 48% = 24%, antes da taxa de solidariedade |
| Mais-valias: valores mobiliários | Taxa autónoma de 28% sobre o saldo (art. 72.º, n.º 1 c)); exclusões de saldo apenas para os títulos negociados/OIC abertos e os intervalos/condições descritos em "Prazo de detenção" (art. 43.º, n.º 5). Os residentes podem optar pelo englobamento nos casos do art. 72.º, n.º 13, salvo quando obrigatório pelo n.º 14. Este inclui os rendimentos das alíneas b) e c) do n.º 18. Aplica-se ao saldo das operações do art. 10.º, n.º 1 b), com ativos detidos menos de 365 dias quando o rendimento coletável, incluindo o saldo, atinge o último escalão (art. 72.º, n.º 14). Menos-valias: Secção 5 |
| Mais-valias: imóveis | 50% do saldo incluído nos casos ordinários; a exceção de apoio público superior a 30% do VPT com alienação antes de dez anos exige teste próprio, não se presume a inclusão de 50% (art. 43.º, n.º 2). Exclusão por reinvestimento em habitação própria e permanente (art. 10.º, n.º 5). Se o valor declarado for inferior ao valor considerado para IMT, prevalece este (art. 44.º, n.º 2) |
| Rendimentos prediais (Categoria F) | Antes da comparação, testar o EBF art. 45.º-C: 10% para rendimentos auferidos de 1 de janeiro de 2026 até 31 de dezembro de 2029 de contratos exclusivamente para habitação com renda mensal moderada, salvo taxa mais favorável. O limite inicial é 2,5 × [€920](https://portugal.gov.pt/gc25/comunicacao/noticias/o-que-muda-em-2026) = €2.300, sujeito à portaria aplicável; some a contraprestação total de todos os arrendatários e divida o valor anual pelos meses decorridos. Inclua móveis, equipamentos e partes acessórias ligados materialmente ao imóvel com caráter permanente e serviços que o valorizem, mesmo em negócios separados. Se não qualificar, a regra ordinária é 25% habitacional/28% outros; contratos longos têm condições próprias. Não assumir contrato, meses ou limite atualizado não demonstrados. O mesmo art. 45.º-C(2) tem consideração de 50% para IRC/Categoria B com contabilidade, apenas na sua população. Deduzem-se por imóvel os gastos efetivamente suportados, pagos e documentados para obter ou garantir as rendas, como seguros de renda e conservação. Para IMI e imposto do selo, o rendimento desse imóvel tem de ser tributado no ano do pagamento. Nos encargos obrigatórios de condomínio pagos por titular de várias frações do mesmo prédio, use a permilagem de cada fração no título constitutivo. Exclua encargos financeiros, depreciações, mobiliário, eletrodomésticos, artigos de conforto ou decoração e AIMI (art. 41.º, n.os 1 a 5 e 9). Não há amortização do edifício na Categoria F |
| Criptoativos | O prazo não basta para uma decisão individual: classificação, tipo de operação e condições pessoais/contraparte têm de estar estabelecidos. O Exemplo 3 mantém apenas ramos aritméticos condicionais. Check this point with one of our partner accountants. Ver `portugal-crypto-tax` |

#### Estratégia de Englobamento

- **Estratégia de Englobamento**: optar pelo englobamento (inclusão nos escalões progressivos) pode alterar o imposto sobre capitais, rendas ou mais-valias; compare a liquidação completa, incluindo o EBF45C se aplicável, os restantes rendimentos da categoria, limites de deduções e mínimo de existência. Não decidir pela taxa marginal isolada. Mas o englobamento é tudo ou nada por categoria: quem engloba um rendimento engloba todos os da mesma categoria _(CIRS art. 22.º, n.º 5)_. O englobamento também aumenta o rendimento coletável, o que pode reduzir o limite global das deduções e afastar o mínimo de existência. Modelar antes de optar.

#### Reinvestimento em Habitação Própria Permanente

- **Reinvestimento em Habitação Própria Permanente**: o ganho na venda da habitação própria e permanente é excluído se o valor de realização, deduzido da amortização de eventual empréstimo contraído para adquirir o imóvel vendido, for reinvestido noutra habitação própria e permanente (ou terreno e construção, ampliação ou melhoramento) entre os 24 meses anteriores e os 36 meses posteriores à venda, e se a intenção e o montante a reinvestir forem declarados na declaração do ano da venda _(CIRS art. 10.º, n.º 5, alíneas a) a c))_. O imóvel vendido tem de ter sido a habitação própria e permanente, comprovada pelo domicílio fiscal, nos 12 meses anteriores à venda (ou ao reinvestimento, se anterior) _(art. 10.º, n.º 5 e))_. Verifique separadamente as circunstâncias excecionais previstas no n.º 23 antes de dispensar os 12 meses. O imóvel comprado tem de ser afeto à habitação própria e permanente até 12 meses após o reinvestimento _(art. 10.º, n.º 6 a))_. Nos restantes casos, peça a inscrição na matriz do imóvel ou das alterações no prazo de 48 meses após a realização e afete o imóvel à habitação até ao fim do quinto ano seguinte ao da realização. Confirme a fixação do domicílio fiscal. Reinvestimento parcial: exclusão proporcional _(art. 10.º, n.º 12)_. Condições sobre a localização (Portugal ou UE/EEE), o uso como domicílio fiscal e a regra de 2026 a 2029 para reinvestimento em habitação arrendada: ver `pt-irs-employees-investment`.

### Linhas Vermelhas (Cláusula Anti-Abuso e Riscos de Inspeção)

#### Cláusula Geral Anti-Abuso

- **Cláusula geral anti-abuso**: são desconsideradas para efeitos tributários as construções que, tendo como finalidade principal ou uma das finalidades principais obter uma vantagem fiscal que frustre o objeto do direito fiscal, sejam realizadas com abuso das formas jurídicas ou não sejam genuínas. A tributação faz-se pelas normas aplicáveis à realidade económica _(LGT art. 38.º, n.º 2)_. A aplicação exige audição prévia do contribuinte, que tem 30 dias para responder, e autorização prévia do dirigente máximo do serviço ou funcionário com competência delegada _(CPPT art. 63.º, n.os 5 e 7)_.

#### Gatilhos de Inspeção da AT

**Gatilhos de Inspeção da AT** (pontos de reconciliação e risco; não se afirma um algoritmo de seleção ou inspeção automática)

| Gatilho | Risco |
| --- | --- |
| Inconsistência entre rendimento declarado e e-fatura | Reconciliar faturas comunicadas e rendimento reconhecido; a regra fiscal de momento e as obrigações documentais continuam aplicáveis, sem afirmar um gatilho automático |
| Regime simplificado com rendimento perto de €200.000 | Não adotar fragmentação artificial; a aplicação da cláusula exige os elementos do LGT art. 38.º, n.º 2, e o procedimento legal, não apenas proximidade de €200.000 |
| Falha na justificação dos 15% de despesas (regime simplificado) | A diferença acresce automaticamente ao rendimento tributável (CIRS art. 31.º, n.º 13) |
| Dupla atividade: serviços não declarados | Reconciliar movimentos com receitas efetivas; não presumir que todo o crédito é rendimento nem afirmar uma seleção automática de inspeção |
| Falsos recibos verdes (relação laboral disfarçada de prestação de serviços) | A classificação laboral e as consequências concretas exigem os factos e a base laboral aplicável; não há requalificação ou coima automática estabelecida aqui. Check this point with one of our partner accountants. |
| Transmissões imobiliárias abaixo do valor para IMT | Para as mais-valias prevalece o valor considerado para IMT, se maior (CIRS art. 44.º, n.º 2) |
| Estruturas offshore sem substância | A imputação CFC depende dos testes e exceções do CIRC art. 66.º; não é automática para todo o sócio residente. O resultado de uma estrutura concreta fica não utilizável. Check this point with one of our partner accountants. |
| Fuga a contribuições à Segurança Social | A Segurança Social recebe da AT os dados de início de atividade; contribuições em atraso pagam juros e coimas (ver `pt-social-contributions`) |
| Pedidos de reembolso de IVA de montante elevado | Não se afirma inspeção obrigatória apenas pelo montante; testar as condições e pedidos de informação/garantia do CIVA art. 22.º com `portugal-vat-return` |

#### Proibições Absolutas

- **Proibições Absolutas**: NUNCA aconselhar emissão de recibos verdes para trabalho que constitua relação laboral dependente; NUNCA aconselhar omissão de rendimento quando as faturas são comunicadas via e-fatura; NUNCA aconselhar declarar transmissões imobiliárias abaixo do valor real; NUNCA aconselhar fragmentação artificial de rendimento para se manter abaixo do limite de €200.000 do regime simplificado; NUNCA aconselhar a não inscrição em IVA quando acima do limiar de isenção; NUNCA aconselhar evitar a inscrição na Segurança Social quando legalmente exigida.

### Calendário Anual de Planeamento Fiscal

**Calendário Anual de Planeamento Fiscal (2026, com a declaração de 2027)**

| Quando | Ação |
| --- | --- |
| Janeiro | Declaração trimestral à Segurança Social até ao fim do mês. Contribuição mensal entre os dias 10 e 20. Rever as faturas do ano anterior no e-fatura |
| Fevereiro | Até ao fim do mês: faturas do ano anterior comunicadas contam para as deduções (art. 78.º-B, n.º 5); identificar faturas e imóveis afetos à atividade para a regra dos 15% (art. 31.º, n.º 15) |
| Março | Até 15 de março a AT mostra as deduções à coleta; reclamação até 31 de março (art. 78.º-B, n.os 6 e 7). Até ao fim de março: opção por contabilidade organizada para o ano (art. 28.º) |
| Abril | Abertura da entrega do IRS (1 de abril). Declaração trimestral à Segurança Social. Simular tributação conjunta vs separada e englobamento |
| Maio | Continuação da entrega do IRS. Simular o imposto do ano em curso |
| 30 de junho | Prazo final da Modelo 3 (art. 60.º, n.º 1). Anexo B (Categoria B), Anexo H (benefícios e deduções), Anexo J (rendimentos do estrangeiro), conforme o caso |
| Julho | 1.º pagamento por conta até 20 de julho (art. 102.º). Declaração trimestral à Segurança Social |
| Setembro | 2.º pagamento por conta até 20 de setembro. Revisão fiscal a meio do ano |
| Outubro | Declaração trimestral à Segurança Social. Rever rendimentos de capitais para a decisão de englobamento |
| Novembro | Planear entregas para PPR do fim do ano. Rever prazos de reinvestimento de vendas de imóveis (24 meses antes, 36 meses depois) |
| Dezembro | 3.º pagamento por conta até 20 de dezembro. **Mês crítico:** entregas para PPR e donativos. Garantir que as faturas da atividade têm NIF. Antecipar despesas em contabilidade organizada |

## Worked cases

**Variantes históricas preservadas.** A versão inicial do Exemplo 1 tinha os mesmos €50.000 brutos e €8.000 de despesas, mas não esclarecia a inclusão da Segurança Social; apresentava ainda €1.500 de honorários como estimativa não comprovada. Essa estimativa não é uma tarifa nem é absorvida nos atuais €8.000: sem saber inclusão, período e dedutibilidade, não há custo final comparável. No antigo Exemplo 2, €60.000/€10.000 (ou €0) eram descritos apenas como rendimentos; o caso atual estipula rendimento coletável e não deve ser usado para transformar os valores históricos em bases líquidas sem prova. O Exemplo 4 inicial mantinha venda €300.000, custo €200.000 e reinvestimento parcial €200.000, sem datas ou outro rendimento; as datas e €30.000 do caso posterior não são factos daquele vendedor anterior. Estas variantes sem os factos necessários não produzem uma liquidação utilizável. Check this point with one of our partner accountants.

The four cases below (kept from the earlier version and recomputed with the Decreto-Lei 212/2026 bands) are each a decision worked both ways: simplified regime or organised accounts, joint or separate taxation, selling crypto before or after 365 days, and reinvesting a property gain or not.


Os exemplos usam os escalões de 2026 e o método do art. 68.º, n.º 2 (taxa média do escalão completo mais taxa normal sobre o excedente). Não incluem deduções à coleta nem o mínimo de existência, salvo indicação.

#### Exemplo 1: Regime Simplificado vs Contabilidade Organizada (Freelancer)

**Freelancer de uma atividade da tabela do art. 151.º, residente, sem outros rendimentos, rendimentos brutos de €50.000 em 2026. Outras despesas reais da atividade (sem a Segurança Social): €8.000, todas em faturas comunicadas. Não está nos dois primeiros anos de atividade.**

Os €7.490 abaixo são a hipótese comum de contribuições elegíveis efetivamente suportadas para este exercício, não uma liquidação anual deduzida apenas do bruto sem conhecer os trimestres e a cobertura. As despesas de €8.000 têm de passar os ajustamentos fiscais aplicáveis; o pagamento/documento, sozinho, não confirma toda a dedução.

1. **Segurança Social** (mesma hipótese nos dois cenários): 70% × 50.000 × 21,4% = €7.490. A média mensal ilustrativa (35.000 / 12 = €2.916,67) fica abaixo do teto mensal de €6.445,56, mas não permite verificar cada trimestre. Em contabilidade organizada sem opção trimestral, a base mensal é 1/12 do lucro tributável do ano anterior, sujeita ao mínimo e ao teto aplicáveis. O exemplo mantém a mesma contribuição por hipótese.
2. **Regime simplificado:** 50.000 × 0,75 = €37.500. A Segurança Social acima de 10% do bruto deduz-se: 7.490 - 5.000 = €2.490 (art. 31.º, n.º 2). Rendimento tributável €35.010. Regra dos 15%: 15% × 50.000 = €7.500; justificado = 5.000 (maior entre €4.587,09 e a Segurança Social não deduzida de €5.000) + 8.000 = €13.000. Não há acréscimo. IRS: 29.397 × 20,136% + (35.010 - 29.397) × 34,60% = €7.861,48.
3. **Contabilidade organizada:** 50.000 - 8.000 - 7.490 = €34.510. IRS: 29.397 × 20,136% + (34.510 - 29.397) × 34,60% = €7.688,48.
4. **Resultado:** a contabilidade organizada poupa €173,00 de IRS antes dos honorários do contabilista certificado. Compare a diferença de IRS com o custo incremental efetivo dos honorários, incluindo a sua dedutibilidade no período e os demais custos/contribuições; honorários brutos superiores a €173 não bastam para concluir que o simplificado ganha. Com Segurança Social acima de 10% do bruto, a contabilidade organizada só baixa o IRS quando as outras despesas reais excedem 15% do bruto (aqui €7.500).

```oa-check
name: PT freelancer art. 151, gross 50,000, simplified vs organised accounts, 2026 bands
inputs:
  gross: 50000
  expenses: 8000
  ss_share: 0.70
  ss_rate: 0.214
  coef: 0.75
  specific_deduction: 4587.09
  band5_top: 29397
  band5_avg: 0.20136
  band6_rate: 0.346
steps:
  - ss: gross * ss_share * ss_rate
  - ss_deductible: max(0, ss - 0.10 * gross)
  - simplified_taxable: gross * coef - ss_deductible
  - justified: max(specific_deduction, ss - ss_deductible) + expenses
  - addback: max(0, 0.15 * gross - justified)
  - simplified_tax: round(band5_top * band5_avg + (simplified_taxable + addback - band5_top) * band6_rate, 2)
  - organised_taxable: gross - expenses - ss
  - organised_tax: round(band5_top * band5_avg + (organised_taxable - band5_top) * band6_rate, 2)
  - saving_organised: simplified_tax - organised_tax
expected:
  ss: 7490.00
  simplified_taxable: 35010.00
  addback: 0
  simplified_tax: 7861.48
  organised_taxable: 34510.00
  organised_tax: 7688.48
  saving_organised: 173.00
```

#### Exemplo 2: Tributação Conjunta vs Separada

**Casal casado. Rendimento coletável do Cônjuge A: €60.000. Cônjuge B: €10.000 (segundo cenário: €0).**

1. **Separada:** A: 46.566 × 26,103% + (60.000 - 46.566) × 44,60% = €18.146,69. B: 8.342 × 12,20% + (10.000 - 8.342) × 15,20% = €1.269,74. Total €19.416,43.
2. **Conjunta:** 70.000 / 2 = €35.000. Imposto sobre metade: 29.397 × 20,136% + (35.000 - 29.397) × 34,60% = €7.858,02. Vezes dois: €15.716,04. **A tributação conjunta poupa €3.700,39** neste caso.
3. **Se o Cônjuge B aufere €0:** conjunta: 60.000 / 2 = €30.000; 29.397 × 20,136% + 603 × 34,60% = €6.128,02; vezes dois €12.256,04. Separada: €18.146,69. **A tributação conjunta poupa €5.890,65.**
4. Antes de optar, refazer a comparação com as deduções à coleta e o mínimo de existência (art. 70.º), que o exemplo não inclui: na tributação separada cada cônjuge tem os seus limites, e o limite global do art. 78.º, n.º 7, muda com o rendimento coletável.

```oa-check
name: PT couple 60,000 and 10,000 taxable, joint vs separate, 2026 bands
inputs:
  a_income: 60000
  b_income: 10000
  band1_top: 8342
  band1_rate: 0.122
  band2_rate: 0.152
  band5_top: 29397
  band5_avg: 0.20136
  band6_rate: 0.346
  band7_top: 46566
  band7_avg: 0.26103
  band8_rate: 0.446
steps:
  - tax_a: round(band7_top * band7_avg + (a_income - band7_top) * band8_rate, 2)
  - tax_b: round(band1_top * band1_rate + (b_income - band1_top) * band2_rate, 2)
  - separate: tax_a + tax_b
  - half: (a_income + b_income) / 2
  - joint: 2 * round(band5_top * band5_avg + (half - band5_top) * band6_rate, 2)
  - saving_joint: separate - joint
  - joint_b_zero: 2 * round(band5_top * band5_avg + (a_income / 2 - band5_top) * band6_rate, 2)
  - saving_b_zero: tax_a - joint_b_zero
expected:
  tax_a: 18146.69
  tax_b: 1269.74
  separate: 19416.43
  joint: 15716.04
  saving_joint: 3700.39
  joint_b_zero: 12256.04
  saving_b_zero: 5890.65
```

#### Exemplo 3: Criptoativos Detidos Mais de 365 Dias

**Comprou BTC por €10.000 em janeiro de 2025. Vendeu por €25.000 em março de 2026 (mais de 365 dias). Não é atividade empresarial.**

O ganho aritmético é €15.000. O prazo satisfaz o elemento temporal do art. 10.º, n.º 22, mas os factos não estabelecem todas as condições pessoais/da contraparte nem resolvem a remissão interna do atual n.º 24. Não fica determinado um imposto individual de €0. Check this point with one of our partner accountants.

O bloco conserva apenas dois ramos matemáticos: **se** a exclusão for efetivamente aplicável, €0; **se** o ganho curto estiver sujeito à taxa autónoma ordinária de 28%, €15.000 × 28% = €4.200. Nenhum ramo supre os factos em falta ou confirma o resultado fiscal deste vendedor.

```oa-check
name: PT crypto conditional arithmetic branches only, gain 15,000, 2026
inputs:
  cost: 10000
  proceeds: 25000
  rate: 0.28
  held_over_365: 1
steps:
  - gain: proceeds - cost
  - tax_short: gain * rate
  - tax_long: gain * rate * (1 - held_over_365)
expected:
  gain: 15000
  tax_short: 4200.00
  tax_long: 0
```

#### Exemplo 4: Reinvestimento em Habitação Própria Permanente

**Venda em junho de 2026 da habitação própria e permanente por €300.000, comprada em março de 2025 por €200.000 e usada como domicílio fiscal desde a compra (mais de 12 meses antes da venda, art. 10.º, n.º 5 e)). Sem empréstimo. Outro rendimento coletável do vendedor: €30.000. Sem correção monetária: detida menos de 24 meses (art. 50.º, n.º 1).**

O cálculo é condicionado a estes preços serem os valores fiscais aplicáveis, sem outros custos dedutíveis e sem a exceção de apoio público do art. 43.º, n.º 2 a). O benefício de reinvestimento exige ainda localização elegível PT/UE/EEE com troca de informações quando necessária, domicílio fiscal e demais condições do art. 10.º; a simples compra e os prazos não bastam para um vendedor real.

1. Mais-valia €100.000; 50% incluído = €50.000 (art. 43.º, n.º 2 b)). Rendimento coletável passa de €30.000 para €80.000.
2. IRS sobre €30.000: €6.128,02. IRS sobre €80.000: 46.566 × 26,103% + (80.000 - 46.566) × 44,60% = €27.066,69. Imposto adicional da venda: **€20.938,67**. (Sem taxa de solidariedade: aplica-se só acima de €80.000.)
3. Reinvestir os €300.000 em nova habitação própria e permanente dentro do prazo, declarar a intenção e morar nela no prazo de 12 meses: **€0 de imposto** sobre a venda (art. 10.º, n.os 5 e 6).
4. Reinvestimento parcial de €200.000 (2/3 do valor de realização): exclui-se a parte proporcional (art. 10.º, n.º 12). Fica tributado 1/3 do ganho: 100.000 / 3 × 50% = €16.666,67 incluídos. IRS sobre €46.666,67: 46.566 × 26,103% + 100,67 × 44,60% = €12.200,02; imposto adicional **€6.072,00**.

```oa-check
name: PT main home sale gain 100,000, other income 30,000, full and two-thirds reinvestment, 2026 bands
inputs:
  sale: 300000
  cost: 200000
  other_income: 30000
  reinvested: 200000
  inclusion: 0.50
  band5_top: 29397
  band5_avg: 0.20136
  band6_rate: 0.346
  band7_top: 46566
  band7_avg: 0.26103
  band8_rate: 0.446
steps:
  - gain: sale - cost
  - included: gain * inclusion
  - tax_base: round(band5_top * band5_avg + (other_income - band5_top) * band6_rate, 2)
  - tax_with_sale: round(band7_top * band7_avg + (other_income + included - band7_top) * band8_rate, 2)
  - extra_no_reinvest: tax_with_sale - tax_base
  - included_partial: round(gain * (1 - reinvested / sale) * inclusion, 2)
  - taxable_partial: other_income + included_partial
  - tax_partial: round(band7_top * band7_avg + (taxable_partial - band7_top) * band8_rate, 2)
  - extra_partial: tax_partial - tax_base
expected:
  included: 50000
  tax_base: 6128.02
  tax_with_sale: 27066.69
  extra_no_reinvest: 20938.67
  included_partial: 16666.67
  tax_partial: 12200.02
  extra_partial: 6072.00
```

## When to refuse or refer

- Artificial or non-genuine arrangements meeting the LGT38 test of a tax advantage frustrating the law: refuse. A lawful tax choice is not abusive merely because it saves tax.
- Non-residents, IFICI and treaty questions: `pt-nhr-ifici`, `pt-cross-border`, or refer.
- Company reorganisations, transfer pricing, CFC rules: refer.
- Missing facts for company-size classification, housing benefits, PPR repayment, spouse contribution computation or an individual crypto/treaty result: do not use an assumed outcome. Check this point with one of our partner accountants.

## Sources

As datas abaixo registam a proveniência anterior. Reutilizaram-se as citações aplicáveis dos processos portugueses concluídos em 27/28 de novembro e do processo de empregados/investimento de 1 de dezembro. As unidades em falta de PPR, lares/alimentos, anti-abuso, reinvestimento empresarial, tabelas de depreciação e limites de viaturas foram lidas em 1 de dezembro. Não se afirma uma nova leitura integral de cada código.

| Source | URL | Read on |
|---|---|---|
| CIRS art. 68. Read for the 2026 bands in the wording of Decreto-Lei 212/2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx | 2026-11-14 |
| Decreto-Lei 212/2026 of 4 November 2026 (AT copy). Read for the new rates of bands 1 to 6 and their effect from 1 January 2026 on income obtained in 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto-Lei-212-2026.pdf | 2026-11-14 |
| CIRS art. 68-A, solidarity surcharge | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68a.aspx | 2026-11-14 |
| CIRS art. 69, joint taxation divisor | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs69.aspx | 2026-11-14 |
| CIRS art. 59, joint taxation option | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs59.aspx | 2026-11-14 |
| CIRS art. 70, minimum existence | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs70.aspx | 2026-11-14 |
| CIRS art. 12-B, IRS Jovem | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs12b.aspx | 2026-11-14 |
| CIRS art. 22, aggregation of a whole category | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs22.aspx | 2026-11-14 |
| CIRS art. 25, specific deduction 8.54 x IAS | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs25.aspx | 2026-11-14 |
| CIRS art. 28, simplified regime limit | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs28.aspx | 2026-11-14 |
| CIRS art. 31, coefficients, 10% and 15% rules | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs31.aspx | 2026-11-14 |
| CIRS art. 10, capital gains, main home reinvestment, crypto 365 days | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs10.aspx | 2026-11-14 |
| CIRS art. 40-A, 50% of dividends | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs40a.aspx | 2026-11-14 |
| CIRS art. 41, Category F deductions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs41.aspx | 2026-11-14 |
| AT, PIV 14807, §§ 3 e 4, regra do saldo do ano | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/informacoes_vinculativas/rendimento/cirs/Documents/PIV_14807.pdf | 2026-12-20 |
| Lei 24-D/2022, CIRS art. 43.º, n.º 2, saldo positivo ou negativo | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_24_D_2022.pdf | 2026-12-20 |
| Lei 71/2018, CIRS art. 43.º, n.º 2, als. a) e b), apoio público e inclusão parcial | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_71_2018.pdf | 2026-12-20 |
| Lei 31/2024, art. 2.º, CIRS art. 43.º, n.º 5, ativos abrangidos e prazos | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_31_2024.pdf | 2026-12-20 |
| Governo, O que muda em 2026, valor do salário mínimo em 2026 | https://portugal.gov.pt/gc25/comunicacao/noticias/o-que-muda-em-2026 | 2026-12-20 |
| CIRS art. 44, value for IMT prevails | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs44.aspx | 2026-11-14 |
| CIRS art. 55, losses | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs55.aspx | 2026-11-14 |
| CIRS art. 60, filing period | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs60.aspx | 2026-11-14 |
| CIRS art. 71, 28% final withholding and option | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx | 2026-11-14 |
| CIRS art. 72, autonomous rates | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx | 2026-11-14 |
| CIRS art. 78, overall cap on deductions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78.aspx | 2026-11-14 |
| CIRS art. 78-B, general family expenses and e-fatura dates | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78b.aspx | 2026-11-14 |
| CIRS art. 78-C, health | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78c.aspx | 2026-11-14 |
| CIRS art. 78-D, education | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78d.aspx | 2026-11-14 |
| CIRS art. 78-E, habitação e regras transitórias da Lei 36/2024 e do DL 97/2026, art. 15.º | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78e.aspx | 2026-12-01 |
| CIRS art. 78-F, VAT on invoices | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78f.aspx | 2026-11-14 |
| CIRS art. 83-A, alimony | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs83a.aspx | 2026-11-14 |
| CIRS art. 84, care homes | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs84.aspx | 2026-11-14 |
| CIRS art. 102, payments on account | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs102.aspx | 2026-11-14 |
| CIRC art. 87, IRC rates, Lei 64/2025 art. 3 for periods starting in 2026 and 2027 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc87.aspx | 2026-11-14 |
| CIRC art. 52, tax losses, with Lei 24-D/2022 art. 228 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc52.aspx | 2026-11-14 |
| Lei 27-A/2020, art. 11(2), +10 points for 2020 and 2021 losses | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_27_A_2020.pdf | 2026-11-14 |
| CIRC art. 48, reinvestment of gains, n.º 6 read on 21 December | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc48.aspx | 2026-11-14 and 2026-12-21 |
| CIRC art. 34, car depreciation cap | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc34.aspx | 2026-11-14 |
| CIRC art. 66, controlled foreign companies | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIRC_2R/Pages/irc66.aspx | 2026-11-14 |
| Decreto Regulamentar 25/2009 (AT copy with amendment history; tables not reproduced) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/outros_diplomas/Documents/Dec_Regulamentar25_2009.pdf | 2026-11-14 |
| Decreto Regulamentar 25/2009, original text in the Diário da República (Tabela II rates) | https://files.diariodarepublica.pt/1s/2009/09/17800/0627006285.pdf | 2026-11-14 |
| Lei 82-D/2014, art. 23 (code 2250, 8%) and art. 24 (Portaria 467/2010 car caps) | https://files.diariodarepublica.pt/1s/2014/12/25202/0032000338.pdf | 2026-11-14 |
| Portaria 467/2010, art. 1(4), car cost caps (AT consolidated copy) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_467-2010.pdf | 2026-11-14 |
| Decreto-Lei97/2026, EBF45C qualifying moderate residential rent and 2026 effect | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/decreto-lei-97-2026.pdf | 2026-12-01 |
| CIRS art. 50, inflation correction after 24 months | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs50.aspx | 2026-11-14 |
| CIVA art. 53, small-business exemption EUR 15,000 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/artigo-53-o-do-civa.aspx | 2026-11-14 |
| CIVA art. 58, end of exemption, 25% margin | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva58.aspx | 2026-11-14 |
| CIVA art. 18, mainland VAT rates | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva18.aspx | 2026-11-14 |
| CIVA art. 6, place of supply of services | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva6.aspx | 2026-11-14 |
| CIVA art. 29, recapitulative statement | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva29.aspx | 2026-11-14 |
| CIVA art. 41, periodic return deadlines, EUR 650,000 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/iva41.aspx | 2026-11-14 |
| EBF art. 21, PPR | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf-artigo-21-ordm-.aspx | 2026-11-14 |
| LGT art. 38, general anti-abuse clause | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt38.aspx | 2026-11-14 |
| CPPT art. 63, anti-abuse procedure | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cppt/Pages/cppt63.aspx | 2026-11-14 |
| Código dos Regimes Contributivos, arts. 129.º a 168.º (independentes, dispensa, enquadramento e cálculo, com o mínimo por resolver) | https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-34514575 | 2026-11-27 |
| Regulamentação do Código, arts. 57.º-A, 57.º-B, 57.º-D e 59.º | https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-regulamentar/2011-56720826 | 2026-11-27 |
| Gov.pt, opção pelo apuramento trimestral para 2027, notícia de 6 de novembro de 2026 | https://www.gov.pt/noticias/declaracao-trimestral-trabalhadores-independentes-podem-mudar-ate-30-de-novembro | 2026-12-21 |

Not yet confirmed: specific outcomes not usable here: an alleged 50% social-contribution reduction in months 13–24; the unresolved minimum/initial-charge amount; spouse assessment or hiring alternative; an individual donations benefit; a missing household-notification deadline; labour reclassification/sanctions; company-size qualification; an actual crypto result without the remaining legal/factual gateways; the exact PPR repayment exception or reduced early-withdrawal rate. Check this point with one of our partner accountants. The former €60,000–€80,000 incorporation rule of thumb is replaced by the supported comparison method. Regional VAT rates, the €900 ordinary 2026 rent-credit limit and the higher phased cap are now backed by matching completed quotations; no new whole-source review or municipality-specific company charge is claimed.

## Disclaimer

Esta skill e os seus resultados são fornecidos apenas para fins informativos e computacionais e não constituem aconselhamento fiscal, jurídico ou financeiro. A Open Accountants e os seus contribuintes não assumem qualquer responsabilidade por erros, omissões ou consequências decorrentes da utilização desta skill. Todos os resultados devem ser revistos e validados por um profissional qualificado (como um Contabilista Certificado, consultor fiscal ou profissional licenciado equivalente na sua jurisdição) antes da entrega ou atuação.

A versão mais atualizada desta skill é mantida em [openaccountants.com](https://openaccountants.com).

> Contributed by Michael Cutajar.
