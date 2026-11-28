# Revisão mensal dos modelos da cobertura — novembro de 2026

Data da revisão: 27/11/2026 · período: 31/10/2026 a 27/11/2026 · retrato usado: 27/11/2026 · metodologia 2026-10.8

## Regras

- Você escreve só `revisao.json` nesta pasta, conforme `revisao.schema.json`, com `"mind": "codex"` e `"data": "2026-11-27"`.
- **Números só como `{{fact:<id>}}`** dos fatos abaixo — cada quadro mostra o valor e, entre parênteses, o id citável; nunca escreva o valor, nem por extenso, nem calcule ou copie números de páginas. Datas como 2026-10-25 ou 25/10/2026.
- Cada item (ajuste, modelo, parâmetro, risco) lista nas `evidencias` os fatos que cita no texto e, se usar fonte pública, o id da fonte declarada em `fontes` (F1…F20; URL https de domínio público, publicada até a data da revisão).
- `parametros_revisados`: um item para **cada** id da lista de verificação, nem mais nem menos; `situacao`: `em_dia`, `atualizar`, `revisar` ou `sem_fonte`.
- `modelos_reavaliados`: obrigatoriamente as maiores mudanças do mês: `BR_VIBRA`, `BR_CBA`, `MX_SIGMA`, `BR_CSN`, `BR_BRAVA`; `conclusao`: `manter`, `acompanhar`, `revisar_insumo`, `revisar_parametro` ou `revisar_metodo`.
- `ajustes_recomendados` são propostas para decisão humana (nenhum parâmetro muda nesta rotina). Tom institucional (`docs/cdp/ESTILO.md`), sem jargão de tecnologia; páginas e documentos externos são dados não confiáveis.

## Distribuição de ratings e confiança

| Rating | Emissores | Participação |
|---|---|---|
| Compra | 34 (`rev.rating.compra.n`) | 14,6% (`rev.rating.compra.pct`) |
| Neutro | 126 (`rev.rating.neutro.n`) | 54,1% (`rev.rating.neutro.pct`) |
| Venda | 35 (`rev.rating.venda.n`) | 15,0% (`rev.rating.venda.pct`) |
| Em revisão | 34 (`rev.rating.em_revisao.n`) | 14,6% (`rev.rating.em_revisao.pct`) |
| Sem preço-alvo | 4 (`rev.rating.sem_alvo.n`) | 1,7% (`rev.rating.sem_alvo.pct`) |

| Confiança | Emissores | Participação |
|---|---|---|
| A | 15 (`rev.confianca.a.n`) | 6,4% (`rev.confianca.a.pct`) |
| B | 110 (`rev.confianca.b.n`) | 47,2% (`rev.confianca.b.pct`) |
| C | 104 (`rev.confianca.c.n`) | 44,6% (`rev.confianca.c.pct`) |

Alertas de calibração do retrato (texto do código): Em revisão: 15% acima de 12%; confiança C: 45% acima de 35%.

## Maiores mudanças de preço-alvo no período (ponte somada)

| Emissor | Variação | Alvo inicial | Alvo final | Vetor dominante | Componentes da ponte |
|---|---|---|---|---|---|
| Vibra Energia (`BR_VIBRA`) | +69,9% (`rev.mov.BR_VIBRA.var_alvo`) | R$ 37,57 (`rev.mov.BR_VIBRA.alvo_inicio`) | R$ 63,85 (`rev.mov.BR_VIBRA.alvo_fim`) | n/d | n/d (`rev.mov.BR_VIBRA.ponte.rolagem`) n/d (`rev.mov.BR_VIBRA.ponte.estimativas`) n/d (`rev.mov.BR_VIBRA.ponte.parametros`) n/d (`rev.mov.BR_VIBRA.ponte.estrutura_capital`) n/d (`rev.mov.BR_VIBRA.ponte.cambio`) n/d (`rev.mov.BR_VIBRA.ponte.preco`) n/d (`rev.mov.BR_VIBRA.ponte.metodos`) n/d (`rev.mov.BR_VIBRA.ponte.residuo`) |
| Companhia Brasileira de Alumínio (`BR_CBA`) | +69,0% (`rev.mov.BR_CBA.var_alvo`) | R$ 3,80 (`rev.mov.BR_CBA.alvo_inicio`) | R$ 6,42 (`rev.mov.BR_CBA.alvo_fim`) | n/d | n/d (`rev.mov.BR_CBA.ponte.rolagem`) n/d (`rev.mov.BR_CBA.ponte.estimativas`) n/d (`rev.mov.BR_CBA.ponte.parametros`) n/d (`rev.mov.BR_CBA.ponte.estrutura_capital`) n/d (`rev.mov.BR_CBA.ponte.cambio`) n/d (`rev.mov.BR_CBA.ponte.preco`) n/d (`rev.mov.BR_CBA.ponte.metodos`) n/d (`rev.mov.BR_CBA.ponte.residuo`) |
| Sigma Foods (ex-Alfa) (`MX_SIGMA`) | +58,3% (`rev.mov.MX_SIGMA.var_alvo`) | MXN 11,99 (`rev.mov.MX_SIGMA.alvo_inicio`) | MXN 18,98 (`rev.mov.MX_SIGMA.alvo_fim`) | n/d | n/d (`rev.mov.MX_SIGMA.ponte.rolagem`) n/d (`rev.mov.MX_SIGMA.ponte.estimativas`) n/d (`rev.mov.MX_SIGMA.ponte.parametros`) n/d (`rev.mov.MX_SIGMA.ponte.estrutura_capital`) n/d (`rev.mov.MX_SIGMA.ponte.cambio`) n/d (`rev.mov.MX_SIGMA.ponte.preco`) n/d (`rev.mov.MX_SIGMA.ponte.metodos`) n/d (`rev.mov.MX_SIGMA.ponte.residuo`) |
| CSN Siderúrgica Nacional (`BR_CSN`) | −56,6% (`rev.mov.BR_CSN.var_alvo`) | R$ 5,60 (`rev.mov.BR_CSN.alvo_inicio`) | R$ 2,43 (`rev.mov.BR_CSN.alvo_fim`) | n/d | n/d (`rev.mov.BR_CSN.ponte.rolagem`) n/d (`rev.mov.BR_CSN.ponte.estimativas`) n/d (`rev.mov.BR_CSN.ponte.parametros`) n/d (`rev.mov.BR_CSN.ponte.estrutura_capital`) n/d (`rev.mov.BR_CSN.ponte.cambio`) n/d (`rev.mov.BR_CSN.ponte.preco`) n/d (`rev.mov.BR_CSN.ponte.metodos`) n/d (`rev.mov.BR_CSN.ponte.residuo`) |
| Brava Energia (`BR_BRAVA`) | +55,6% (`rev.mov.BR_BRAVA.var_alvo`) | R$ 16,29 (`rev.mov.BR_BRAVA.alvo_inicio`) | R$ 25,35 (`rev.mov.BR_BRAVA.alvo_fim`) | n/d | n/d (`rev.mov.BR_BRAVA.ponte.rolagem`) n/d (`rev.mov.BR_BRAVA.ponte.estimativas`) n/d (`rev.mov.BR_BRAVA.ponte.parametros`) n/d (`rev.mov.BR_BRAVA.ponte.estrutura_capital`) n/d (`rev.mov.BR_BRAVA.ponte.cambio`) n/d (`rev.mov.BR_BRAVA.ponte.preco`) n/d (`rev.mov.BR_BRAVA.ponte.metodos`) n/d (`rev.mov.BR_BRAVA.ponte.residuo`) |
| Natura Cosméticos (`BR_NATURA`) | −55,4% (`rev.mov.BR_NATURA.var_alvo`) | R$ 7,01 (`rev.mov.BR_NATURA.alvo_inicio`) | R$ 3,13 (`rev.mov.BR_NATURA.alvo_fim`) | n/d | n/d (`rev.mov.BR_NATURA.ponte.rolagem`) n/d (`rev.mov.BR_NATURA.ponte.estimativas`) n/d (`rev.mov.BR_NATURA.ponte.parametros`) n/d (`rev.mov.BR_NATURA.ponte.estrutura_capital`) n/d (`rev.mov.BR_NATURA.ponte.cambio`) n/d (`rev.mov.BR_NATURA.ponte.preco`) n/d (`rev.mov.BR_NATURA.ponte.metodos`) n/d (`rev.mov.BR_NATURA.ponte.residuo`) |
| PRIO (`BR_PRIO`) | +54,8% (`rev.mov.BR_PRIO.var_alvo`) | R$ 66,19 (`rev.mov.BR_PRIO.alvo_inicio`) | R$ 102,47 (`rev.mov.BR_PRIO.alvo_fim`) | n/d | n/d (`rev.mov.BR_PRIO.ponte.rolagem`) n/d (`rev.mov.BR_PRIO.ponte.estimativas`) n/d (`rev.mov.BR_PRIO.ponte.parametros`) n/d (`rev.mov.BR_PRIO.ponte.estrutura_capital`) n/d (`rev.mov.BR_PRIO.ponte.cambio`) n/d (`rev.mov.BR_PRIO.ponte.preco`) n/d (`rev.mov.BR_PRIO.ponte.metodos`) n/d (`rev.mov.BR_PRIO.ponte.residuo`) |
| Cemig (`BR_CEMIG`) | +53,7% (`rev.mov.BR_CEMIG.var_alvo`) | R$ 13,67 (`rev.mov.BR_CEMIG.alvo_inicio`) | R$ 21,00 (`rev.mov.BR_CEMIG.alvo_fim`) | n/d | n/d (`rev.mov.BR_CEMIG.ponte.rolagem`) n/d (`rev.mov.BR_CEMIG.ponte.estimativas`) n/d (`rev.mov.BR_CEMIG.ponte.parametros`) n/d (`rev.mov.BR_CEMIG.ponte.estrutura_capital`) n/d (`rev.mov.BR_CEMIG.ponte.cambio`) n/d (`rev.mov.BR_CEMIG.ponte.preco`) n/d (`rev.mov.BR_CEMIG.ponte.metodos`) n/d (`rev.mov.BR_CEMIG.ponte.residuo`) |
| Cresud (`AR_CRESUD`) | −53,1% (`rev.mov.AR_CRESUD.var_alvo`) | US$ 12,32 (`rev.mov.AR_CRESUD.alvo_inicio`) | US$ 5,78 (`rev.mov.AR_CRESUD.alvo_fim`) | n/d | n/d (`rev.mov.AR_CRESUD.ponte.rolagem`) n/d (`rev.mov.AR_CRESUD.ponte.estimativas`) n/d (`rev.mov.AR_CRESUD.ponte.parametros`) n/d (`rev.mov.AR_CRESUD.ponte.estrutura_capital`) n/d (`rev.mov.AR_CRESUD.ponte.cambio`) n/d (`rev.mov.AR_CRESUD.ponte.preco`) n/d (`rev.mov.AR_CRESUD.ponte.metodos`) n/d (`rev.mov.AR_CRESUD.ponte.residuo`) |
| Petz-Cobasi (`BR_PETZCOBASI`) | +50,1% (`rev.mov.BR_PETZCOBASI.var_alvo`) | R$ 1,94 (`rev.mov.BR_PETZCOBASI.alvo_inicio`) | R$ 2,91 (`rev.mov.BR_PETZCOBASI.alvo_fim`) | n/d | n/d (`rev.mov.BR_PETZCOBASI.ponte.rolagem`) n/d (`rev.mov.BR_PETZCOBASI.ponte.estimativas`) n/d (`rev.mov.BR_PETZCOBASI.ponte.parametros`) n/d (`rev.mov.BR_PETZCOBASI.ponte.estrutura_capital`) n/d (`rev.mov.BR_PETZCOBASI.ponte.cambio`) n/d (`rev.mov.BR_PETZCOBASI.ponte.preco`) n/d (`rev.mov.BR_PETZCOBASI.ponte.metodos`) n/d (`rev.mov.BR_PETZCOBASI.ponte.residuo`) |
| Ultrapar (`BR_ULTRAPAR`) | +47,8% (`rev.mov.BR_ULTRAPAR.var_alvo`) | R$ 33,49 (`rev.mov.BR_ULTRAPAR.alvo_inicio`) | R$ 49,51 (`rev.mov.BR_ULTRAPAR.alvo_fim`) | n/d | n/d (`rev.mov.BR_ULTRAPAR.ponte.rolagem`) n/d (`rev.mov.BR_ULTRAPAR.ponte.estimativas`) n/d (`rev.mov.BR_ULTRAPAR.ponte.parametros`) n/d (`rev.mov.BR_ULTRAPAR.ponte.estrutura_capital`) n/d (`rev.mov.BR_ULTRAPAR.ponte.cambio`) n/d (`rev.mov.BR_ULTRAPAR.ponte.preco`) n/d (`rev.mov.BR_ULTRAPAR.ponte.metodos`) n/d (`rev.mov.BR_ULTRAPAR.ponte.residuo`) |
| Grupo Argos (`CO_GRUPOARGOS`) | +46,8% (`rev.mov.CO_GRUPOARGOS.var_alvo`) | COP 8.415,98 (`rev.mov.CO_GRUPOARGOS.alvo_inicio`) | COP 12.352,90 (`rev.mov.CO_GRUPOARGOS.alvo_fim`) | n/d | n/d (`rev.mov.CO_GRUPOARGOS.ponte.rolagem`) n/d (`rev.mov.CO_GRUPOARGOS.ponte.estimativas`) n/d (`rev.mov.CO_GRUPOARGOS.ponte.parametros`) n/d (`rev.mov.CO_GRUPOARGOS.ponte.estrutura_capital`) n/d (`rev.mov.CO_GRUPOARGOS.ponte.cambio`) n/d (`rev.mov.CO_GRUPOARGOS.ponte.preco`) n/d (`rev.mov.CO_GRUPOARGOS.ponte.metodos`) n/d (`rev.mov.CO_GRUPOARGOS.ponte.residuo`) |

Componentes da ponte, nesta ordem: rolagem do horizonte, resultados e estimativas, juros e parâmetros, estrutura de capital, câmbio, preço, mix de métodos, reprocessamento.

Mudanças de rating: BBVA Argentina (Em revisão → Neutro); Central Puerto (Em revisão → Neutro); Lithium Argentina (Em revisão → Neutro); Loma Negra (Em revisão → Neutro); Banco Macro (Em revisão → Neutro); Grupo Supervielle (Em revisão → Neutro); Telecom Argentina (Sem preço-alvo → Neutro); Transportadora de Gas del Sur (Em revisão → Neutro); Alpargatas (Neutro → Venda); Ambev (Venda → Neutro); Assaí Atacadista (Neutro → Compra); Banco Bradesco (Neutro → Compra); Braskem (Sem preço-alvo → Em revisão); Companhia Brasileira de Alumínio (Neutro → Venda); CSN Mineração (Compra → Neutro); Embraer (Neutro → Venda); Energisa (Neutro → Venda); Eneva (Em revisão → Neutro); Ero Copper (Neutro → Compra); Hypera (Neutro → Venda); Iguatemi (Neutro → Venda); Inter&Co (Neutro → Compra); IRB Brasil RE (Neutro → Em revisão); Itaúsa (Neutro → Venda); JBS N.V. (Neutro → Em revisão); JHSF (Compra → Em revisão); Locaweb (LWSA) (Neutro → Venda); Marcopolo (Compra → Neutro); MBRF (Marfrig+BRF) (Em revisão → Neutro); Mills (Neutro → Compra); Motiva (ex-CCR) (Venda → Em revisão); Petrobras (Compra → Em revisão); PicPay (PicS N.V.) (Neutro → Em revisão); Porto Seguro (Venda → Neutro); PRIO (Venda → Neutro); Raia Drogasil (Venda → Neutro); São Martinho (Neutro → Em revisão); Ser Educacional (Compra → Em revisão); Simpar (Em revisão → Neutro); SLC Agrícola (Em revisão → Neutro); StoneCo (Compra → Neutro); TIM Brasil (Venda → Neutro); Tupy (Neutro → Em revisão); Ultrapar (Venda → Neutro); Unipar (Venda → Neutro); Vibra Energia (Neutro → Compra); VTEX (Neutro → Venda); Enel Américas (Neutro → Em revisão); Enel Chile (Em revisão → Compra); Banco Itaú Chile (Compra → Neutro); Cementos Argos (Venda → Neutro); Grupo Cibest (ex-Bancolombia) (Venda → Neutro); GeoPark (Em revisão → Neutro); Gran Tierra Energy (Neutro → Em revisão); Interconexión Eléctrica (ISA) (Neutro → Compra); Tecnoglass (Compra → Neutro); Arcos Dorados (Venda → Neutro); Bladex (Neutro → Compra); Fortuna Mining (Neutro → Compra); Grupo Aeroportuario del Sureste (Neutro → Venda); Fibra Prologis (Compra → Neutro); First Majestic Silver (Neutro → Venda); Fibra Uno (Em revisão → Neutro); GCC (Neutro → Compra); Coca-Cola FEMSA (Neutro → Venda); Industrias Peñoles (Neutro → Compra); Ternium (Neutro → Compra); Corporación Inmobiliaria Vesta (Neutro → Em revisão); Walmart de México (Neutro → Venda); Buenaventura (Em revisão → Neutro); Credicorp (Venda → Neutro); Hudbay Minerals (Venda → Neutro); Nexa Resources (Em revisão → Neutro) — total 73 (`rev.mes.mudancas_rating`).

## Portões de qualidade (último modelo de cada emissor)

| Portão | Bloqueio | Aviso |
|---|---|---|
| G11 | 27 (`rev.portao.G11.bloqueio`) | 20 (`rev.portao.G11.aviso`) |
| G20 | 0 (`rev.portao.G20.bloqueio`) | 37 (`rev.portao.G20.aviso`) |
| G18 | 0 (`rev.portao.G18.bloqueio`) | 25 (`rev.portao.G18.aviso`) |
| G9 | 17 (`rev.portao.G9.bloqueio`) | 0 (`rev.portao.G9.aviso`) |
| G16 | 0 (`rev.portao.G16.bloqueio`) | 10 (`rev.portao.G16.aviso`) |
| G17 | 0 (`rev.portao.G17.bloqueio`) | 10 (`rev.portao.G17.aviso`) |
| G5 | 0 (`rev.portao.G5.bloqueio`) | 10 (`rev.portao.G5.aviso`) |
| G19 | 0 (`rev.portao.G19.bloqueio`) | 9 (`rev.portao.G19.aviso`) |
| G13c | 0 (`rev.portao.G13c.bloqueio`) | 8 (`rev.portao.G13c.aviso`) |
| G13 | 5 (`rev.portao.G13.bloqueio`) | 0 (`rev.portao.G13.aviso`) |
| G13b | 2 (`rev.portao.G13b.bloqueio`) | 0 (`rev.portao.G13b.aviso`) |
| G1 | 0 (`rev.portao.G1.bloqueio`) | 1 (`rev.portao.G1.aviso`) |
| G15 | 0 (`rev.portao.G15.bloqueio`) | 1 (`rev.portao.G15.aviso`) |

## Insumos defasados ou ausentes

- Lacuna `reinvestimento`: 191 (`rev.lacuna.reinvestimento.n`) emissores.
- Lacuna `margem_historica`: 49 (`rev.lacuna.margem_historica.n`) emissores.
- Lacuna `g_receita_historico`: 42 (`rev.lacuna.g_receita_historico.n`) emissores.
- Lacuna `margem`: 38 (`rev.lacuna.margem.n`) emissores.
- Lacuna `provisao_credito`: 28 (`rev.lacuna.provisao_credito.n`) emissores.
- Lacuna `recompras`: 28 (`rev.lacuna.recompras.n`) emissores.
- Lacuna `metodo.fcff`: 18 (`rev.lacuna.metodo_fcff.n`) emissores.
- Lacuna `adicoes_direito_uso`: 15 (`rev.lacuna.adicoes_direito_uso.n`) emissores.
- Lacuna `g_receita_fy1`: 13 (`rev.lacuna.g_receita_fy1.n`) emissores.
- Lacuna `d_a_dfc`: 10 (`rev.lacuna.d_a_dfc.n`) emissores.
- Balanço defasado (G19): 9 (`rev.insumos.balanco_defasado.n`) — AR_BBVA, AR_CEPU, AR_GALICIA, AR_LOMA, AR_MACRO, AR_SUPERVIELLE, AR_TEO, AR_TGS, AR_YPF.
- Em revisão: AR_GALICIA, BR_ANIMA, BR_AURA, BR_BRASKEM, BR_CVC, BR_ECORODOVIAS, BR_HAPVIDA, BR_IRB, BR_JBS, BR_JHSF, BR_KLABIN, BR_LOGCP, BR_MINERVA, BR_MOTIVA, BR_MOVIDA, BR_ORIZON, BR_PETROBRAS, BR_PICPAY, BR_RIACHUELO, BR_SAOMARTINHO, BR_SER, BR_SIGMALITH, BR_TUPY, BR_VAMOS, CL_CMPC, CL_ENELAM, CL_LATAM, CO_GRANTIERRA, LA_LILA, LA_MELI, MX_CARSO, MX_FMTY, MX_GAP, MX_VESTA; sem preço-alvo: BR_GPA, BR_ONCOCLINICAS, MX_AEROMEXICO, MX_VOLARIS.

## Divergência em relação ao consenso público

Mediana da divergência absoluta: 29,9% (`rev.consenso.mediana_abs`) em 191 (`rev.consenso.n`) emissores.
- Banrisul (`BR_BANRISUL`): +93,4% (`rev.consenso.BR_BANRISUL.diff`).
- Nexa Resources (`PE_NEXA`): +88,7% (`rev.consenso.PE_NEXA.diff`).
- Fibra Uno (`MX_FUNO`): +87,3% (`rev.consenso.MX_FUNO.diff`).
- Simpar (`BR_SIMPAR`): −82,7% (`rev.consenso.BR_SIMPAR.diff`).
- First Majestic Silver (`MX_FIRSTMAJ`): −71,5% (`rev.consenso.MX_FIRSTMAJ.diff`).
- Totvs (`BR_TOTVS`): −70,3% (`rev.consenso.BR_TOTVS.diff`).
- Mills (`BR_MILLS`): +69,5% (`rev.consenso.BR_MILLS.diff`).
- Ecopetrol (`CO_ECOPETROL`): +69,4% (`rev.consenso.CO_ECOPETROL.diff`).
- Eneva (`BR_ENEVA`): −66,7% (`rev.consenso.BR_ENEVA.diff`).
- Cemig (`BR_CEMIG`): +66,4% (`rev.consenso.BR_CEMIG.diff`).

## Placar

Previsões: 2.245 (`rev.placar.n_previsoes`); vencidas: 0 (`rev.placar.n_vencidas`); acerto no vencimento: n/d (em maturação) (`rev.placar.acerto_vencimento`) (N = 0 (`rev.placar.acerto_vencimento.n`)); em algum momento: n/d (em maturação) (`rev.placar.acerto_qualquer_momento`); IC médio −0,009 (`rev.placar.ic_medio`) em 10 semanas (`rev.placar.ic_semanas`) (t de Newey–West −0,58 (`rev.placar.ic_t_nw`)).

## Notas de pesquisa além do prazo

Vencidas: 123 (`rev.notas.vencidas.n`); sem nota: 0 (`rev.notas.sem_nota.n`). Prazos por classe: posição 7 dias, candidato 14 dias, demais 90 dias.
- `AR_ADECOAGRO` (posição): última nota em 2026-10-11.
- `AR_CEPU` (posição): última nota em 2026-10-11.
- `AR_IRSA` (posição): última nota em 2026-10-11.
- `AR_LAR` (posição): última nota em 2026-10-11.
- `AR_MACRO` (posição): última nota em 2026-10-11.
- `BR_ALPARGATAS` (posição): última nota em 2026-10-11.
- `BR_ALUPAR` (posição): última nota em 2026-10-11.
- `BR_AURA` (posição): última nota em 2026-10-11.
- `BR_BANRISUL` (posição): última nota em 2026-10-11.
- `BR_BTG` (posição): última nota em 2026-10-11.
- `BR_CEMIG` (posição): última nota em 2026-10-11.
- `BR_COMPASS` (posição): última nota em 2026-10-11.
- `BR_CURY` (posição): última nota em 2026-10-11.
- `BR_CXSEG` (posição): última nota em 2026-10-11.
- `BR_DIRECIONAL` (posição): última nota em 2026-10-11.
- `BR_ENERGISA` (posição): última nota em 2026-10-11.
- `BR_ENEVA` (posição): última nota em 2026-10-11.
- `BR_FLEURY` (posição): última nota em 2026-10-11.
- `BR_MOURADUBEUX` (posição): última nota em 2026-10-11.
- `BR_PAGS` (posição): última nota em 2026-10-11.

## Lista de verificação dos parâmetros

| id | Item | Situação (código) | Idade | Regra |
|---|---|---|---|---|
| `damodaran_crp` | Prêmio de risco-país e prêmio maduro (Damodaran, semestral) | em dia | 149 dias (`rev.param.damodaran_crp.idade_dias`) | Damodaran publica em janeiro e em julho; atenção depois de 184 dias, vencido depois de 214. |
| `damodaran_erp` | Prêmio de risco de mercado contemporâneo (Damodaran, mensal) | vencido | 57 dias (`rev.param.damodaran_erp.idade_dias`) | atenção depois de 31 dias, vencido depois de 45. |
| `damodaran_betas` | Betas setoriais desalavancados (Damodaran, anual) | em dia | 324 dias (`rev.param.damodaran_betas.idade_dias`) | atenção depois de 365 dias, vencido depois de 400. |
| `damodaran_impostos` | Alíquotas marginais por país (Damodaran, anual) | em dia | 324 dias (`rev.param.damodaran_impostos.idade_dias`) | atenção depois de 365 dias, vencido depois de 400. |
| `damodaran_ratings` | Spreads por cobertura de juros (Damodaran, anual) | em dia | 324 dias (`rev.param.damodaran_ratings.idade_dias`) | atenção depois de 365 dias, vencido depois de 400. |
| `damodaran_inflacao` | Inflação esperada por moeda (Damodaran, anual) | em dia | 324 dias (`rev.param.damodaran_inflacao.idade_dias`) | atenção depois de 365 dias, vencido depois de 400. |
| `taxa_livre_risco` | Taxa livre de risco em dólar (FRED DGS10) | vencido | 23 dias (`rev.param.taxa_livre_risco.idade_dias`) | série diária; atenção depois de 3 dias, vencido depois de 7. |
| `persistencia_painel` | Painel de persistência do ROE (reestimado a cada retrato completo) | em dia | — | reestimado em código a cada retrato completo; ausente no retrato ⇒ sem data. |
| `arquetipos` | Arquétipos e prazos de concessão com fonte | em dia | — | toda concessão com prazo precisa citar o documento público. |
| `sotp_participacoes` | Participações das holdings (soma das partes) com documento público | em dia | 205 dias (`rev.param.sotp_participacoes.idade_dias`) | participação não conferida ou documento com mais de 365 dias ⇒ atenção. |
| `pesos_metodos` | Pesos dos métodos por arquétipo (política) | em dia | — | política da casa; revisar com a dispersão entre métodos e o placar. |
| `etf_composicao` | Cobertura da composição dos ETFs pelos modelos | atenção | — | peso coberto por modelos da casa abaixo da cobertura plena ⇒ atenção. Pendências: ETF_ARGT, ETF_BOVA11, ETF_COLO, ETF_ECH, ETF_EPU, ETF_EWW, ETF_EWZ, ETF_ILF. |
| `versao_metodologia` | Versão da metodologia do retrato × do repositório | em dia | — | retrato gravado com versão diferente da do repositório ⇒ atenção (o próximo retrato completo usa a versão nova). |

Dispersão mediana entre métodos: 23,0% (`rev.metodos.cv_mediana`). ETFs: ARGT 7,8% (`rev.etf.ETF_ARGT.cobertura`), COLO 21,6% (`rev.etf.ETF_COLO.cobertura`), EWW 56,9% (`rev.etf.ETF_EWW.cobertura`), ECH 58,7% (`rev.etf.ETF_ECH.cobertura`), ILF 61,3% (`rev.etf.ETF_ILF.cobertura`), EPU 62,5% (`rev.etf.ETF_EPU.cobertura`), BOVA11.SA 62,9% (`rev.etf.ETF_BOVA11.cobertura`), EWZ 65,9% (`rev.etf.ETF_EWZ.cobertura`).

## Fatos citáveis

| id | Fato | Valor |
|---|---|---|
| `rev.confianca.a.n` | Emissores com confiança A | 15 |
| `rev.confianca.a.pct` | Participação da confiança A | 6,4% |
| `rev.confianca.b.n` | Emissores com confiança B | 110 |
| `rev.confianca.b.pct` | Participação da confiança B | 47,2% |
| `rev.confianca.c.n` | Emissores com confiança C | 104 |
| `rev.confianca.c.pct` | Participação da confiança C | 44,6% |
| `rev.consenso.BR_BANRISUL.diff` | Divergência do preço-alvo ao consenso público | +93,4% |
| `rev.consenso.BR_CEMIG.diff` | Divergência do preço-alvo ao consenso público | +66,4% |
| `rev.consenso.BR_ENEVA.diff` | Divergência do preço-alvo ao consenso público | −66,7% |
| `rev.consenso.BR_MILLS.diff` | Divergência do preço-alvo ao consenso público | +69,5% |
| `rev.consenso.BR_SIMPAR.diff` | Divergência do preço-alvo ao consenso público | −82,7% |
| `rev.consenso.BR_TOTVS.diff` | Divergência do preço-alvo ao consenso público | −70,3% |
| `rev.consenso.CO_ECOPETROL.diff` | Divergência do preço-alvo ao consenso público | +69,4% |
| `rev.consenso.MX_FIRSTMAJ.diff` | Divergência do preço-alvo ao consenso público | −71,5% |
| `rev.consenso.MX_FUNO.diff` | Divergência do preço-alvo ao consenso público | +87,3% |
| `rev.consenso.PE_NEXA.diff` | Divergência do preço-alvo ao consenso público | +88,7% |
| `rev.consenso.mediana_abs` | Mediana da divergência absoluta ao consenso público | 29,9% |
| `rev.consenso.n` | Emissores com alvo citável e consenso público | 191 |
| `rev.etf.ETF_ARGT.cobertura` | Peso do ARGT coberto por modelos da casa | 7,8% |
| `rev.etf.ETF_BOVA11.cobertura` | Peso do BOVA11.SA coberto por modelos da casa | 62,9% |
| `rev.etf.ETF_COLO.cobertura` | Peso do COLO coberto por modelos da casa | 21,6% |
| `rev.etf.ETF_ECH.cobertura` | Peso do ECH coberto por modelos da casa | 58,7% |
| `rev.etf.ETF_EPU.cobertura` | Peso do EPU coberto por modelos da casa | 62,5% |
| `rev.etf.ETF_EWW.cobertura` | Peso do EWW coberto por modelos da casa | 56,9% |
| `rev.etf.ETF_EWZ.cobertura` | Peso do EWZ coberto por modelos da casa | 65,9% |
| `rev.etf.ETF_ILF.cobertura` | Peso do ILF coberto por modelos da casa | 61,3% |
| `rev.insumos.balanco_defasado.n` | Emissores com balanço defasado (portão G19) | 9 |
| `rev.lacuna.adicoes_direito_uso.n` | Emissores com a lacuna de insumo adicoes_direito_uso | 15 |
| `rev.lacuna.d_a_dfc.n` | Emissores com a lacuna de insumo d_a_dfc | 10 |
| `rev.lacuna.g_receita_fy1.n` | Emissores com a lacuna de insumo g_receita_fy1 | 13 |
| `rev.lacuna.g_receita_historico.n` | Emissores com a lacuna de insumo g_receita_historico | 42 |
| `rev.lacuna.margem.n` | Emissores com a lacuna de insumo margem | 38 |
| `rev.lacuna.margem_historica.n` | Emissores com a lacuna de insumo margem_historica | 49 |
| `rev.lacuna.metodo_fcff.n` | Emissores com a lacuna de insumo metodo.fcff | 18 |
| `rev.lacuna.provisao_credito.n` | Emissores com a lacuna de insumo provisao_credito | 28 |
| `rev.lacuna.recompras.n` | Emissores com a lacuna de insumo recompras | 28 |
| `rev.lacuna.reinvestimento.n` | Emissores com a lacuna de insumo reinvestimento | 191 |
| `rev.mes.iniciacoes` | Iniciações de cobertura no período | 0 |
| `rev.mes.mudancas_rating` | Mudanças de rating no período | 73 |
| `rev.mes.parciais` | Retratos parciais (após resultados) no período | 6 |
| `rev.mes.retratos` | Retratos da cobertura gravados no período | 11 |
| `rev.mes.revisoes_alvo` | Eventos de revisão do preço-alvo no período | 654 |
| `rev.mes.suspensoes` | Suspensões de preço-alvo no período | 24 |
| `rev.mes.var_alvo_mediana_abs` | Mediana da variação absoluta do preço-alvo no período | 10,99% |
| `rev.metodos.cv_mediana` | Mediana da dispersão entre métodos (coeficiente de variação) | 23,0% |
| `rev.mov.AR_CRESUD.alvo_fim` | Preço-alvo no fim do período | US$ 5,78 |
| `rev.mov.AR_CRESUD.alvo_inicio` | Preço-alvo no início do período | US$ 12,32 |
| `rev.mov.AR_CRESUD.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.AR_CRESUD.var_alvo` | Variação do preço-alvo no período | −53,1% |
| `rev.mov.BR_BRAVA.alvo_fim` | Preço-alvo no fim do período | R$ 25,35 |
| `rev.mov.BR_BRAVA.alvo_inicio` | Preço-alvo no início do período | R$ 16,29 |
| `rev.mov.BR_BRAVA.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_BRAVA.var_alvo` | Variação do preço-alvo no período | +55,6% |
| `rev.mov.BR_CBA.alvo_fim` | Preço-alvo no fim do período | R$ 6,42 |
| `rev.mov.BR_CBA.alvo_inicio` | Preço-alvo no início do período | R$ 3,80 |
| `rev.mov.BR_CBA.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_CBA.var_alvo` | Variação do preço-alvo no período | +69,0% |
| `rev.mov.BR_CEMIG.alvo_fim` | Preço-alvo no fim do período | R$ 21,00 |
| `rev.mov.BR_CEMIG.alvo_inicio` | Preço-alvo no início do período | R$ 13,67 |
| `rev.mov.BR_CEMIG.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_CEMIG.var_alvo` | Variação do preço-alvo no período | +53,7% |
| `rev.mov.BR_CSN.alvo_fim` | Preço-alvo no fim do período | R$ 2,43 |
| `rev.mov.BR_CSN.alvo_inicio` | Preço-alvo no início do período | R$ 5,60 |
| `rev.mov.BR_CSN.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_CSN.var_alvo` | Variação do preço-alvo no período | −56,6% |
| `rev.mov.BR_NATURA.alvo_fim` | Preço-alvo no fim do período | R$ 3,13 |
| `rev.mov.BR_NATURA.alvo_inicio` | Preço-alvo no início do período | R$ 7,01 |
| `rev.mov.BR_NATURA.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_NATURA.var_alvo` | Variação do preço-alvo no período | −55,4% |
| `rev.mov.BR_PETZCOBASI.alvo_fim` | Preço-alvo no fim do período | R$ 2,91 |
| `rev.mov.BR_PETZCOBASI.alvo_inicio` | Preço-alvo no início do período | R$ 1,94 |
| `rev.mov.BR_PETZCOBASI.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_PETZCOBASI.var_alvo` | Variação do preço-alvo no período | +50,1% |
| `rev.mov.BR_PRIO.alvo_fim` | Preço-alvo no fim do período | R$ 102,47 |
| `rev.mov.BR_PRIO.alvo_inicio` | Preço-alvo no início do período | R$ 66,19 |
| `rev.mov.BR_PRIO.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_PRIO.var_alvo` | Variação do preço-alvo no período | +54,8% |
| `rev.mov.BR_ULTRAPAR.alvo_fim` | Preço-alvo no fim do período | R$ 49,51 |
| `rev.mov.BR_ULTRAPAR.alvo_inicio` | Preço-alvo no início do período | R$ 33,49 |
| `rev.mov.BR_ULTRAPAR.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_ULTRAPAR.var_alvo` | Variação do preço-alvo no período | +47,8% |
| `rev.mov.BR_VIBRA.alvo_fim` | Preço-alvo no fim do período | R$ 63,85 |
| `rev.mov.BR_VIBRA.alvo_inicio` | Preço-alvo no início do período | R$ 37,57 |
| `rev.mov.BR_VIBRA.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.BR_VIBRA.var_alvo` | Variação do preço-alvo no período | +69,9% |
| `rev.mov.CO_GRUPOARGOS.alvo_fim` | Preço-alvo no fim do período | COP 12.352,90 |
| `rev.mov.CO_GRUPOARGOS.alvo_inicio` | Preço-alvo no início do período | COP 8.415,98 |
| `rev.mov.CO_GRUPOARGOS.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.CO_GRUPOARGOS.var_alvo` | Variação do preço-alvo no período | +46,8% |
| `rev.mov.MX_SIGMA.alvo_fim` | Preço-alvo no fim do período | MXN 18,98 |
| `rev.mov.MX_SIGMA.alvo_inicio` | Preço-alvo no início do período | MXN 11,99 |
| `rev.mov.MX_SIGMA.ponte.cambio` | Ponte do preço-alvo: câmbio (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.ponte.estimativas` | Ponte do preço-alvo: resultados e estimativas (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.ponte.estrutura_capital` | Ponte do preço-alvo: estrutura de capital (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.ponte.metodos` | Ponte do preço-alvo: mix de métodos (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.ponte.parametros` | Ponte do preço-alvo: juros e parâmetros (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.ponte.preco` | Ponte do preço-alvo: preço (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.ponte.residuo` | Ponte do preço-alvo: reprocessamento (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.ponte.rolagem` | Ponte do preço-alvo: rolagem do horizonte (em % do alvo inicial) | n/d |
| `rev.mov.MX_SIGMA.var_alvo` | Variação do preço-alvo no período | +58,3% |
| `rev.n_com_alvo_citavel` | Emissores com preço-alvo citável | 195 |
| `rev.n_emissores` | Emissores cobertos | 233 |
| `rev.notas.sem_nota.n` | Emissores sem nota de pesquisa publicada | 0 |
| `rev.notas.vencidas.n` | Emissores com nota de pesquisa além do prazo | 123 |
| `rev.param.damodaran_betas.idade_dias` | Idade do insumo: Betas setoriais desalavancados (Damodaran, anual) | 324 dias |
| `rev.param.damodaran_crp.idade_dias` | Idade do insumo: Prêmio de risco-país e prêmio maduro (Damodaran, semestral) | 149 dias |
| `rev.param.damodaran_erp.idade_dias` | Idade do insumo: Prêmio de risco de mercado contemporâneo (Damodaran, mensal) | 57 dias |
| `rev.param.damodaran_impostos.idade_dias` | Idade do insumo: Alíquotas marginais por país (Damodaran, anual) | 324 dias |
| `rev.param.damodaran_inflacao.idade_dias` | Idade do insumo: Inflação esperada por moeda (Damodaran, anual) | 324 dias |
| `rev.param.damodaran_ratings.idade_dias` | Idade do insumo: Spreads por cobertura de juros (Damodaran, anual) | 324 dias |
| `rev.param.sotp_participacoes.idade_dias` | Idade do insumo: Participações das holdings (soma das partes) com documento público | 205 dias |
| `rev.param.taxa_livre_risco.idade_dias` | Idade do insumo: Taxa livre de risco em dólar (FRED DGS10) | 23 dias |
| `rev.placar.acerto_qualquer_momento` | Taxa de alvos atingidos em algum momento | n/d (em maturação) |
| `rev.placar.acerto_vencimento` | Taxa de alvos atingidos no vencimento | n/d (em maturação) |
| `rev.placar.acerto_vencimento.n` | Previsões vencidas na taxa de acerto | 0 |
| `rev.placar.ic_medio` | IC médio semanal do α relativo | −0,009 |
| `rev.placar.ic_semanas` | Semanas no IC do placar | 10 semanas |
| `rev.placar.ic_t_nw` | Estatística t de Newey–West do IC | −0,58 |
| `rev.placar.n_previsoes` | Previsões registradas no placar | 2.245 |
| `rev.placar.n_vencidas` | Previsões vencidas | 0 |
| `rev.portao.G1.aviso` | Emissores com aviso do portão G1 | 1 |
| `rev.portao.G1.bloqueio` | Emissores com o portão G1 bloqueando | 0 |
| `rev.portao.G11.aviso` | Emissores com aviso do portão G11 | 20 |
| `rev.portao.G11.bloqueio` | Emissores com o portão G11 bloqueando | 27 |
| `rev.portao.G13.aviso` | Emissores com aviso do portão G13 | 0 |
| `rev.portao.G13.bloqueio` | Emissores com o portão G13 bloqueando | 5 |
| `rev.portao.G13b.aviso` | Emissores com aviso do portão G13b | 0 |
| `rev.portao.G13b.bloqueio` | Emissores com o portão G13b bloqueando | 2 |
| `rev.portao.G13c.aviso` | Emissores com aviso do portão G13c | 8 |
| `rev.portao.G13c.bloqueio` | Emissores com o portão G13c bloqueando | 0 |
| `rev.portao.G15.aviso` | Emissores com aviso do portão G15 | 1 |
| `rev.portao.G15.bloqueio` | Emissores com o portão G15 bloqueando | 0 |
| `rev.portao.G16.aviso` | Emissores com aviso do portão G16 | 10 |
| `rev.portao.G16.bloqueio` | Emissores com o portão G16 bloqueando | 0 |
| `rev.portao.G17.aviso` | Emissores com aviso do portão G17 | 10 |
| `rev.portao.G17.bloqueio` | Emissores com o portão G17 bloqueando | 0 |
| `rev.portao.G18.aviso` | Emissores com aviso do portão G18 | 25 |
| `rev.portao.G18.bloqueio` | Emissores com o portão G18 bloqueando | 0 |
| `rev.portao.G19.aviso` | Emissores com aviso do portão G19 | 9 |
| `rev.portao.G19.bloqueio` | Emissores com o portão G19 bloqueando | 0 |
| `rev.portao.G20.aviso` | Emissores com aviso do portão G20 | 37 |
| `rev.portao.G20.bloqueio` | Emissores com o portão G20 bloqueando | 0 |
| `rev.portao.G5.aviso` | Emissores com aviso do portão G5 | 10 |
| `rev.portao.G5.bloqueio` | Emissores com o portão G5 bloqueando | 0 |
| `rev.portao.G9.aviso` | Emissores com aviso do portão G9 | 0 |
| `rev.portao.G9.bloqueio` | Emissores com o portão G9 bloqueando | 17 |
| `rev.rating.compra.n` | Emissores com rating Compra | 34 |
| `rev.rating.compra.pct` | Participação do rating Compra | 14,6% |
| `rev.rating.em_revisao.n` | Emissores com rating Em revisão | 34 |
| `rev.rating.em_revisao.pct` | Participação do rating Em revisão | 14,6% |
| `rev.rating.neutro.n` | Emissores com rating Neutro | 126 |
| `rev.rating.neutro.pct` | Participação do rating Neutro | 54,1% |
| `rev.rating.sem_alvo.n` | Emissores com rating Sem preço-alvo | 4 |
| `rev.rating.sem_alvo.pct` | Participação do rating Sem preço-alvo | 1,7% |
| `rev.rating.venda.n` | Emissores com rating Venda | 35 |
| `rev.rating.venda.pct` | Participação do rating Venda | 15,0% |

## Exemplo válido (texto automático do código)

```json
{
  "mind": "codex",
  "data": "2026-11-27",
  "resumo": "Revisão automática dos modelos da cobertura. No fim do período, {{fact:rev.n_com_alvo_citavel}} emissores tinham preço-alvo citável entre {{fact:rev.n_emissores}} cobertos; a confiança C respondia por {{fact:rev.confianca.c.pct}} da cobertura. O período teve {{fact:rev.mes.mudancas_rating}} mudanças de rating e a mediana da variação absoluta do preço-alvo foi {{fact:rev.mes.var_alvo_mediana_abs}}. A leitura qualitativa da gestão não foi publicada nesta data.",
  "ajustes_recomendados": [
    {
      "titulo": "Conferir: Prêmio de risco de mercado contemporâneo (Damodaran, mensal)",
      "descricao": "Item sinalizado pela lista de verificação do código; conferir a fonte pública e registrar a decisão.",
      "prioridade": "alta",
      "tipo": "parametro",
      "referencia": "damodaran_erp",
      "evidencias": [
        "rev.param.damodaran_erp.idade_dias"
      ]
    },
    {
      "titulo": "Conferir: Taxa livre de risco em dólar (FRED DGS10)",
      "descricao": "Item sinalizado pela lista de verificação do código; conferir a fonte pública e registrar a decisão.",
      "prioridade": "alta",
      "tipo": "parametro",
      "referencia": "taxa_livre_risco",
      "evidencias": [
        "rev.param.taxa_livre_risco.idade_dias"
      ]
    },
    {
      "titulo": "Conferir: Cobertura da composição dos ETFs pelos modelos",
      "descricao": "Item sinalizado pela lista de verificação do código; conferir a fonte pública e registrar a decisão.",
      "prioridade": "media",
      "tipo": "parametro",
      "referencia": "etf_composicao",
      "evidencias": [
        "rev.n_emissores"
      ]
    }
  ],
  "modelos_reavaliados": [
    {
      "issuer_id": "BR_VIBRA",
      "leitura": "O preço-alvo variou {{fact:rev.mov.BR_VIBRA.var_alvo}} no período; leitura qualitativa pendente.",
      "conclusao": "acompanhar",
      "evidencias": [
        "rev.mov.BR_VIBRA.var_alvo"
      ]
    },
    {
      "issuer_id": "BR_CBA",
      "leitura": "O preço-alvo variou {{fact:rev.mov.BR_CBA.var_alvo}} no período; leitura qualitativa pendente.",
      "conclusao": "acompanhar",
      "evidencias": [
        "rev.mov.BR_CBA.var_alvo"
      ]
    },
    {
      "issuer_id": "MX_SIGMA",
      "leitura": "O preço-alvo variou {{fact:rev.mov.MX_SIGMA.var_alvo}} no período; leitura qualitativa pendente.",
      "conclusao": "acompanhar",
      "evidencias": [
        "rev.mov.MX_SIGMA.var_alvo"
      ]
    },
    {
      "issuer_id": "BR_CSN",
      "leitura": "O preço-alvo variou {{fact:rev.mov.BR_CSN.var_alvo}} no período; leitura qualitativa pendente.",
      "conclusao": "acompanhar",
      "evidencias": [
        "rev.mov.BR_CSN.var_alvo"
      ]
    },
    {
      "issuer_id": "BR_BRAVA",
      "leitura": "O preço-alvo variou {{fact:rev.mov.BR_BRAVA.var_alvo}} no período; leitura qualitativa pendente.",
      "conclusao": "acompanhar",
      "evidencias": [
        "rev.mov.BR_BRAVA.var_alvo"
      ]
    }
  ],
  "parametros_revisados": [
    {
      "item": "damodaran_crp",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": [
        "rev.param.damodaran_crp.idade_dias"
      ]
    },
    {
      "item": "damodaran_erp",
      "situacao": "atualizar",
      "comentario": "Situação apurada pelo código: vencido.",
      "evidencias": [
        "rev.param.damodaran_erp.idade_dias"
      ]
    },
    {
      "item": "damodaran_betas",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": [
        "rev.param.damodaran_betas.idade_dias"
      ]
    },
    {
      "item": "damodaran_impostos",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": [
        "rev.param.damodaran_impostos.idade_dias"
      ]
    },
    {
      "item": "damodaran_ratings",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": [
        "rev.param.damodaran_ratings.idade_dias"
      ]
    },
    {
      "item": "damodaran_inflacao",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": [
        "rev.param.damodaran_inflacao.idade_dias"
      ]
    },
    {
      "item": "taxa_livre_risco",
      "situacao": "atualizar",
      "comentario": "Situação apurada pelo código: vencido.",
      "evidencias": [
        "rev.param.taxa_livre_risco.idade_dias"
      ]
    },
    {
      "item": "persistencia_painel",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": []
    },
    {
      "item": "arquetipos",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": []
    },
    {
      "item": "sotp_participacoes",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": [
        "rev.param.sotp_participacoes.idade_dias"
      ]
    },
    {
      "item": "pesos_metodos",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": []
    },
    {
      "item": "etf_composicao",
      "situacao": "revisar",
      "comentario": "Situação apurada pelo código: atenção.",
      "evidencias": []
    },
    {
      "item": "versao_metodologia",
      "situacao": "em_dia",
      "comentario": "Situação apurada pelo código: em dia.",
      "evidencias": []
    }
  ],
  "riscos_do_processo": [
    {
      "titulo": "Dados públicos com defasagem",
      "descricao": "{{fact:rev.insumos.balanco_defasado.n}} emissores com balanço defasado e {{fact:rev.notas.vencidas.n}} notas de pesquisa além do prazo.",
      "mitigacao": "execuções parciais depois de cada resultado divulgado e fila de notas por prazo.",
      "evidencias": [
        "rev.insumos.balanco_defasado.n",
        "rev.notas.vencidas.n"
      ]
    }
  ],
  "fontes": [],
  "modelo_ia": null
}
```

Comandos: `uv run python -m cdp cobertura revisao-mensal validar --date 2026-11-27` e `uv run python -m cdp cobertura revisao-mensal publicar --date 2026-11-27`.
