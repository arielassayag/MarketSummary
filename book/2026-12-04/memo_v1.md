# CDP — Cabra da Peste — Proposta da semana de 04/12/2026 (v1)

> Dados de mercado: retrato `store-2026-10-02+44-2026-12-03`. Dados reais (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética.

| Campo | Valor |
|---|---|
| Estado | **EM REVISÃO** |
| Proposta | CDP-2026-12-04-cdp-restricoes (versão 1) |
| Criada em / por | 04/12/2026 11:46 (Brasília) — CDP — motor quantitativo |
| PL de referência | USD 987,9 mil |
| Retrato dos dados de mercado | store-2026-10-02+44-2026-12-03 — `90f8c3790700` |
| Hash do mandato | `2ddf7d89ac76` |
| Hash da pesquisa | `26699b702d4d` |

## Resumo de risco

| Métrica | Valor | Referência |
|---|---|---|
| Vol ex-ante (a.a.) | 3,36% | meta aplicada 3,64% (mandato 5,00%); banda 3,00%–7,00% — dentro da banda |
| Vol fatorial (a.a.) | 0,58% | 4,27% da variância com κ_F no modelo de decisão (limite 10,00%) |
| Vol específica (a.a.) | 3,31% | fonte pretendida do retorno (alpha puro) |
| Beta previsto | -0,002 | limite ±0,050 |
| Exposição bruta (% do PL) | 92,26% | faixa 50%–250% |
| Exposição líquida (% do PL) | +1,00% | limite ±1,00% |
| Comprado / vendido (% do PL) | 46,63% / -45,63% |  |
| Nº de posições compradas / vendidas | 46 / 52 |  |
| VaR 1d 99% | 0,55% (USD 5,4 mil) | paramétrico/histórico (modelo de risco) |
| ES 1d 99% | 0,63% (USD 6,3 mil) |  |
| VaR 1 semana 99% | 1,10% (USD 10,9 mil) |  |
| N efetivo | 84,2 | diversificação (1/Σw² normalizado) |
| Máx. fechamentos para liquidar | 0,3 fech. | long ≤ 3,0 fech.; short ≤ 2,0 fech. |
| % do gross liquidável em 1 fechamento | 100,00% | capacidade estrutural do leilão e da janela pré-fechamento |
| Fatia idiossincrática — modelo de decisão | 95,73% | meta 90%; piso 85% (com janelas de evento) |
| Fatia idiossincrática — modelo base | 95,73% | meta 90%; piso 85% (sem janelas de evento) |
| Inflação de 2ª ordem do risco fatorial (κ_F) | 1,45 | aplicada à variância fatorial na medida idiossincrática |

### Decomposição da variância ex-ante por grupo (modelo de decisão, κ_F no bloco fatorial)

| Grupo | Fração da variância |
|---|---|
| Mercado | -0,23% |
| País | 0,44% |
| Setor | 1,13% |
| Estilo | 2,41% |
| Macro (commodities e dólar) | 0,52% |
| Específico (idiossincrático) | 95,73% |

### Testes de estresse (resultado estimado)

| Cenário | % do PL | US$ |
|---|---|---|
| Quebra: 5 maiores posições compradas −30% | -2,21% | USD -21,8 mil |
| Squeeze: 5 maiores posições vendidas +30% | -1,91% | USD -18,9 mil |
| Eleição México jun/2024 | -0,63% | USD -6,2 mil |
| Gap Argentina −56% | -0,19% | USD -1,8 mil |
| Gap México −13% | -0,13% | USD -1,3 mil |
| México −15% | -0,09% | USD -0,9 mil |
| Gap Chile −15% | -0,07% | USD -0,7 mil |
| Estresse de juros nos EUA jun/2022 | -0,07% | USD -0,6 mil |
| Gap Brasil +10% | -0,06% | USD -0,6 mil |
| Gap Peru −10% | -0,02% | USD -0,2 mil |
| Commodities −15% | +0,01% | USD +0,1 mil |
| Brasil −15% | +0,02% | USD +0,2 mil |
| Gap Colômbia −11% | +0,04% | USD +0,4 mil |
| Mercado da América Latina −20% | +0,05% | USD +0,4 mil |
| Gap Brasil −10% | +0,06% | USD +0,6 mil |
| Gap Argentina +41% | +0,14% | USD +1,3 mil |
| Colapso do fator momentum −3σ | +0,17% | USD +1,7 mil |
| Choque fiscal BRL dez/2024 | +0,22% | USD +2,2 mil |
| Tarifas dos EUA (abr/2025) | +0,22% | USD +2,2 mil |
| Eleição Brasil out/2022 (2º turno) | +0,98% | USD +9,7 mil |
| Crise da covid (fev-mar/2020) | n/d | n/d |
| Estallido social Chile (out-nov/2019) | n/d | n/d |
| Joesley Day (mai/2017) | n/d | n/d |
| PASO Argentina 2019 | n/d | n/d |
| Taper tantrum (mai-jun/2013) | n/d | n/d |

### Maiores contribuições fatoriais (fração da variância)

| Fator | Contribuição |
|---|---|
| Estilo — Vol residual | 0,69% |
| Estilo — Momentum | 0,36% |
| Estilo — Liquidez | 0,27% |
| Macro — ouro | 0,25% |
| Estilo — Beta de mercado | 0,17% |
| Mercado da América Latina | -0,16% |
| Setor — Consumo básico | 0,16% |
| Setor — Utilidades públicas | 0,15% |
| Setor — Materiais | 0,15% |
| Setor — Imobiliário | 0,15% |

### Maiores contribuições de risco por empresa (fração da variância)

| Empresa | Contribuição |
|---|---|
| Sigma Lithium | 6,91% |
| PicPay (PicS N.V.) | 5,74% |
| Genomma Lab | 4,78% |
| Lithium Argentina | 3,70% |
| Aura Minerals | 3,01% |
| Movida | 2,81% |
| Tenda | 2,70% |
| Cogna | 2,58% |
| Grupo Aeroméxico | 2,53% |
| Adecoagro | 2,29% |

## Controles do mandato

100 controles; 0 fora do limite (0 obrigatórios, 0 de alerta).

| Resultado | Tipo | Controle | Valor | Limite | Detalhe |
|---|---|---|---|---|---|
| dentro | obrigatório | Beta previsto | -0,0024 | 0,0500 | Beta previsto −0,002 (limite ±0,050). |
| dentro | obrigatório | Taxa de aluguel das posições vendidas | 0,0088 | 0,0500 | Taxas de aluguel dentro do limite de 5,00% a.a. |
| dentro | obrigatório | Exposição líquida por país (Argentina) | 0,0033 | 0,0200 | Líquido no país Argentina: 0,33% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Brasil) | -0,0063 | 0,0200 | Líquido no país Brasil: −0,63% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Chile) | 0,0050 | 0,0200 | Líquido no país Chile: 0,50% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Colômbia) | -0,0040 | 0,0200 | Líquido no país Colômbia: −0,40% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Regional (América Latina)) | 0,0000 | 0,0200 | Líquido no país Regional (América Latina): 0,00% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (México) | 0,0100 | 0,0200 | Líquido no país México: 1,00% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Panamá) | 0,0050 | 0,0200 | Líquido no país Panamá: 0,50% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Peru) | 0,0015 | 0,0200 | Líquido no país Peru: 0,15% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Uruguai) | -0,0045 | 0,0200 | Líquido no país Uruguai: −0,45% do PL (limite ±2,00%). |
| dentro | obrigatório | Defasagem dos dados de mercado | 0,0000 | 4,0000 | Dados de mercado de 04/12/2026 para a semana de 04/12/2026: 0 dias corridos (máximo 4). |
| dentro | obrigatório | Stop de drawdown (corte da exposição bruta) | -0,0215 | -0,0500 | Drawdown −2,15% (stop −5,00%, zeragem −7,50%). |
| dentro | obrigatório | Exposição bruta máxima | 0,9226 | 2,5000 | Exposição bruta 0,92x do PL (máximo 2,50x). |
| dentro | obrigatório | Piso da fatia idiossincrática (modelo de decisão) | 0,9573 | 0,8500 | Fatia idiossincrática 95,73% da variância ex-ante no modelo de decisão (com janelas de evento), κ_F = 1,45 (piso 85,00%, nunca relaxado). |
| dentro | obrigatório | Piso da fatia idiossincrática (modelo base) | 0,9573 | 0,8500 | Fatia idiossincrática 95,73% da variância ex-ante no modelo base (sem janelas de evento), κ_F = 1,45 (piso 85,00%, nunca relaxado). |
| dentro | obrigatório | Prazo de liquidação das posições compradas | 0,2648 | 3,0000 | Máximo de 0,26 fechamentos à capacidade estrutural do leilão (limite 3,0). |
| dentro | obrigatório | Prazo de liquidação das posições vendidas | 0,0912 | 2,0000 | Máximo de 0,09 fechamentos à capacidade estrutural do leilão (limite 2,0). |
| dentro | obrigatório | Compra só em nomes elegíveis e sem veto | 0,0000 | 0,0000 | Todas as compras são permitidas. |
| dentro | obrigatório | Peso máximo por nome (posição comprada) | 0,0220 | 0,0400 | Nenhuma posição comprada acima do teto por nome. |
| dentro | obrigatório | Peso máximo por nome (posição vendida) | 0,0136 | 0,0250 | Nenhuma posição vendida acima do teto por nome. |
| dentro | obrigatório | Exposição líquida | 0,0100 | 0,0100 | Líquido 1,00% do PL (limite ±1,00%); comprado 46,63%, vendido −45,63%. |
| dentro | obrigatório | Cobertura do modelo de risco | 0,0000 | 0,0000 | Todos os nomes com peso têm risco modelado. |
| dentro | obrigatório | Exposição líquida por setor (comunicações) | 0,0051 | 0,0250 | Líquido no setor Comunicações: 0,51% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (consumo discricionário) | -0,0069 | 0,0250 | Líquido no setor Consumo discricionário: −0,69% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (consumo básico) | 0,0150 | 0,0250 | Líquido no setor Consumo básico: 1,50% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (energia) | 0,0032 | 0,0250 | Líquido no setor Energia: 0,32% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (financeiro) | -0,0064 | 0,0250 | Líquido no setor Financeiro: −0,64% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (saúde) | 0,0016 | 0,0250 | Líquido no setor Saúde: 0,16% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (industriais) | 0,0075 | 0,0250 | Líquido no setor Industriais: 0,75% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (tecnologia) | 0,0052 | 0,0250 | Líquido no setor Tecnologia: 0,52% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (materiais) | -0,0094 | 0,0250 | Líquido no setor Materiais: −0,94% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (imobiliário) | 0,0102 | 0,0250 | Líquido no setor Imobiliário: 1,02% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (utilidades públicas) | -0,0150 | 0,0250 | Líquido no setor Utilidades públicas: −1,50% do PL (limite ±2,50%). |
| dentro | obrigatório | Sem nova venda a descoberto em nome vetado | 0,0000 | 0,0000 | Nenhuma venda a descoberto nova ou aumentada em nome com resultado próximo ou free float baixo. |
| dentro | obrigatório | Venda a descoberto só em linhas alugáveis e sem veto | 0,0000 | 0,0000 | Todas as posições vendidas são alugáveis e sem veto. |
| dentro | obrigatório | Sem posição vendida com risco alto de squeeze | 0,0000 | 0,0000 | Nenhuma posição vendida em nome com risco de squeeze alto. |
| dentro | obrigatório | Teto da posição vendida com risco médio de squeeze | 0,0040 | 0,0125 | Posições vendidas com risco de squeeze médio ou sem dado dentro do teto de 1,25%. |
| dentro | obrigatório | Exposição ao estilo (beta de mercado) | -0,0130 | 0,1000 | Exposição líquida −0,013 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (sensibilidade cambial) | 0,0156 | 0,1000 | Exposição líquida +0,016 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (liquidez) | -0,0366 | 0,1000 | Exposição líquida −0,037 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (momentum) | -0,0414 | 0,1000 | Exposição líquida −0,041 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (vol residual) | 0,0500 | 0,1000 | Exposição líquida +0,050 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (tamanho (size)) | -0,0500 | 0,1000 | Exposição líquida −0,050 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (valor (value)) | -0,0362 | 0,1000 | Exposição líquida −0,036 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição líquida ao tema (estatais) | 0,0097 | 0,0100 | Líquido 0,97% no tema estatais (limite ±1,00%). |
| dentro | obrigatório | Volatilidade ex-ante máxima | 0,0336 | 0,0700 | Volatilidade ex-ante 3,36% a.a. (teto da banda 7,00%). |
| dentro | obrigatório | Pesos numéricos válidos | 0,0000 | 0,0000 | Todos os pesos são finitos. |
| dentro | alerta | Beta previsto (limite operacional) | -0,0024 | 0,0200 | Beta previsto −0,002 (limite operacional ±0,020). |
| dentro | alerta | Sensibilidade a commodity (cobre) | -0,0058 | 0,0300 | Σ w·β = −0,0058 (limite ±0,03); 10% na commodity ⇒ −0,06% do PL. |
| dentro | alerta | Sensibilidade a commodity (ouro) | -0,0100 | 0,0300 | Σ w·β = −0,0100 (limite ±0,03); 10% na commodity ⇒ −0,10% do PL. |
| dentro | alerta | Sensibilidade a commodity (petróleo) | -0,0011 | 0,0300 | Σ w·β = −0,0011 (limite ±0,03); 10% na commodity ⇒ −0,01% do PL. |
| dentro | alerta | Sensibilidade a commodity, limite operacional (cobre) | -0,0058 | 0,0100 | Σ w·β = −0,0058 (limite operacional ±0,010). |
| dentro | alerta | Sensibilidade a commodity, limite operacional (ouro) | -0,0100 | 0,0100 | Σ w·β = −0,0100 (limite operacional ±0,010). |
| dentro | alerta | Sensibilidade a commodity, limite operacional (petróleo) | -0,0011 | 0,0100 | Σ w·β = −0,0011 (limite operacional ±0,010). |
| dentro | alerta | Perda em gap de país | -0,0019 | -0,0150 | Pior cenário: Gap AR −56% com −0,19% do PL (limite −1,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Argentina) | 0,0033 | 0,0050 | Líquido no país Argentina: 0,33% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Brasil) | -0,0063 | 0,0100 | Líquido no país Brasil: −0,63% do PL (limite operacional ±1,00%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Chile) | 0,0050 | 0,0050 | Líquido no país Chile: 0,50% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Colômbia) | -0,0040 | 0,0050 | Líquido no país Colômbia: −0,40% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Regional (América Latina)) | 0,0000 | 0,0050 | Líquido no país Regional (América Latina): 0,00% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (México) | 0,0100 | 0,0100 | Líquido no país México: 1,00% do PL (limite operacional ±1,00%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Panamá) | 0,0050 | 0,0050 | Líquido no país Panamá: 0,50% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Peru) | 0,0015 | 0,0050 | Líquido no país Peru: 0,15% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Uruguai) | -0,0045 | 0,0050 | Líquido no país Uruguai: −0,45% do PL (limite operacional ±0,50%). |
| dentro | alerta | Nível de revisão do drawdown | -0,0215 | -0,0250 | Drawdown −2,15% (gatilho de revisão −2,50%). |
| dentro | alerta | Parcela fatorial do risco | 0,0427 | 0,1000 | Risco fatorial = 4,27% da variância com inflação de 2ª ordem κ_F = 1,45 no bloco fatorial (limite 10,00%); o restante é específico (alpha puro). |
| dentro | alerta | Exposição bruta mínima | 0,9226 | 0,5000 | Exposição bruta 0,92x do PL (mínimo recomendado 0,50x). |
| dentro | alerta | Meta da fatia idiossincrática (modelo de decisão) | 0,9573 | 0,9000 | Fatia idiossincrática 95,73% da variância ex-ante no modelo de decisão (com janelas de evento), κ_F = 1,45 (meta 90,00%). |
| dentro | alerta | Meta da fatia idiossincrática (modelo base) | 0,9573 | 0,9000 | Fatia idiossincrática 95,73% da variância ex-ante no modelo base (sem janelas de evento), κ_F = 1,45 (meta 90,00%). |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0000 | 0,0400 | Comprado 0,00% (teto 4,00%), vendido 0,00% (teto 2,50%) somando CSN Siderúrgica Nacional, CSN Mineração: holding e controlada contam como um só nome. |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0034 | 0,0400 | Comprado 0,34% (teto 4,00%), vendido 0,00% (teto 2,50%) somando Metalúrgica Gerdau, Gerdau: holding e controlada contam como um só nome. |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0106 | 0,0400 | Comprado 1,06% (teto 4,00%), vendido 0,00% (teto 2,50%) somando Itaúsa, Itaú Unibanco: holding e controlada contam como um só nome. |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0186 | 0,0400 | Comprado 0,00% (teto 4,00%), vendido 1,86% (teto 2,50%) somando Bradespar, Vale: holding e controlada contam como um só nome. |
| dentro | alerta | Exposição líquida por setor, limite operacional (comunicações) | 0,0051 | 0,0150 | Líquido no setor Comunicações: 0,51% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (consumo discricionário) | -0,0069 | 0,0150 | Líquido no setor Consumo discricionário: −0,69% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (consumo básico) | 0,0150 | 0,0150 | Líquido no setor Consumo básico: 1,50% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (energia) | 0,0032 | 0,0150 | Líquido no setor Energia: 0,32% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (financeiro) | -0,0064 | 0,0150 | Líquido no setor Financeiro: −0,64% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (saúde) | 0,0016 | 0,0150 | Líquido no setor Saúde: 0,16% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (industriais) | 0,0075 | 0,0150 | Líquido no setor Industriais: 0,75% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (tecnologia) | 0,0052 | 0,0150 | Líquido no setor Tecnologia: 0,52% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (materiais) | -0,0094 | 0,0150 | Líquido no setor Materiais: −0,94% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (imobiliário) | 0,0102 | 0,0150 | Líquido no setor Imobiliário: 1,02% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (utilidades públicas) | -0,0150 | 0,0150 | Líquido no setor Utilidades públicas: −1,50% do PL (limite operacional ±1,50%). |
| dentro | alerta | Contribuição máxima de um nome ao risco | 0,0691 | 0,0800 | Maior contribuição: Sigma Lithium com 6,91% da variância (limite 8,00%). |
| dentro | alerta | Exposição ao estilo, limite operacional (beta de mercado) | -0,0130 | 0,0500 | Exposição líquida −0,013 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (sensibilidade cambial) | 0,0156 | 0,0500 | Exposição líquida +0,016 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (liquidez) | -0,0366 | 0,0500 | Exposição líquida −0,037 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (momentum) | -0,0414 | 0,0500 | Exposição líquida −0,041 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (vol residual) | 0,0500 | 0,0500 | Exposição líquida +0,050 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (tamanho (size)) | -0,0500 | 0,0500 | Exposição líquida −0,050 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (valor (value)) | -0,0362 | 0,0500 | Exposição líquida −0,036 (limite operacional ±0,05). |
| dentro | alerta | Ordens dentro da capacidade do fechamento | 0,0000 | 0,0000 | Toda abertura ou aumento cabe na capacidade do leilão e da janela pré-fechamento. |
| dentro | alerta | Giro semanal | 0,3000 | 0,3000 | Giro Σ\|Δw\| = 30,00% do PL (limite 30,00%). |
| dentro | alerta | Volatilidade ex-ante mínima | 0,0336 | 0,0300 | Volatilidade ex-ante 3,36% a.a. (piso da banda 3,00%). |
| na meta | indicador | Emissores sem fechamento negociável | 0,0000 | n/d | Nenhum emissor congelado. |
| na meta | indicador | Dados dos vetos de venda a descoberto | 30,0000 | n/d | 30 emissores sem data de resultado ou free float conhecidos (sem data: sinalizado, sem veto; sem free float em nome pequeno: vetado). Participação máxima do controlador sem fonte pública estruturada: não avaliada. |
| na meta | indicador | Origem dos dados | 0,0000 | n/d | Dados reais de snapshot imutável (hash verificado). |
| na meta | indicador | Distância à meta de volatilidade | 0,0336 | 0,0364 | Volatilidade ex-ante 3,36% contra a meta 3,64% (diferença −0,28 p.p.). |

## Principais posições

### 10 maiores posições compradas

| # | Empresa | País | Setor | Peso | Nocional | Linha | % do volume médio | Risco de squeeze | Sinal quant. (z) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Genomma Lab | México | Consumo básico | +2,20% | USD 21,7 mil | LABB.MX (local) | 0,8% | n/d (23) | +1,26 |
| 2 | YPF | Argentina | Energia | +1,40% | USD 13,8 mil | YPF (ADR) | 0,0% | baixo (9) | +2,04 |
| 3 | Banco Pine | Brasil | Financeiro | +1,25% | USD 12,3 mil | PINE4.SA (local) | 0,4% | baixo (13) | +1,14 |
| 4 | Tenda | Brasil | Consumo discricionário | +1,25% | USD 12,3 mil | TEND3.SA (local) | 0,0% | baixo (26) | +1,12 |
| 5 | Telecom Argentina | Argentina | Comunicações | +1,25% | USD 12,3 mil | TEO (ADR) | 0,3% | baixo (4) | +1,63 |
| 6 | Grupo Aeroméxico | México | Industriais | +1,25% | USD 12,3 mil | AERO (ADR) | 0,2% | baixo (21) | +0,06 |
| 7 | Suzano | Brasil | Materiais | +1,25% | USD 12,3 mil | SUZB3.SA (local) | 0,0% | baixo (19) | +0,15 |
| 8 | PicPay (PicS N.V.) | Brasil | Financeiro | +1,25% | USD 12,3 mil | PICS (listada nos EUA) | 0,2% | baixo (27) | +0,67 |
| 9 | Petrobras | Brasil | Energia | +1,25% | USD 12,3 mil | PBR (ADR) | 0,0% | baixo (18) | +2,67 |
| 10 | Axia Energia (ex-Eletrobras) | Brasil | Utilidades públicas | +1,25% | USD 12,3 mil | AXIA3.SA (local) | 0,0% | baixo (5) | +0,15 |

Teses de pesquisa (texto citado como fornecido; números vêm do código):

- **Genomma Lab**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Genomma Lab: abstenção fundamental. Escore de squeeze em 23,0 e aluguel em n/d são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **Banco Pine**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Banco Pine: abstenção fundamental. Escore de squeeze em 12,8 e aluguel em 0,79% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **Tenda**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Tenda: abstenção fundamental. Escore de squeeze em 26,0 e aluguel em 0,35% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **Telecom Argentina**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Telecom Argentina: abstenção fundamental. Escore de squeeze em 3,9 e aluguel em 0,30% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **Grupo Aeroméxico**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Grupo Aeroméxico: abstenção fundamental. Escore de squeeze em 20,9 e aluguel em 0,30% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **Suzano**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Suzano: abstenção fundamental. Escore de squeeze em 19,0 e aluguel em 3,45% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **PicPay (PicS N.V.)**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > PicPay (PicS N.V.): abstenção fundamental. Escore de squeeze em 27,4 e aluguel em 0,30% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **Petrobras**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Petrobras: abstenção fundamental. Escore de squeeze em 17,6 e aluguel em 3,74% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- **Axia Energia (ex-Eletrobras)**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Axia Energia (ex-Eletrobras): abstenção fundamental. Escore de squeeze em 5,5 e aluguel em 0,04% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
- _Sem nota de pesquisa:_ YPF

### 10 maiores posições vendidas

| # | Empresa | País | Setor | Peso | Nocional | Linha | % do volume médio | Risco de squeeze | Sinal quant. (z) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Cogna | Brasil | Consumo discricionário | -1,36% | USD -13,5 mil | COGN3.SA (local) | 0,1% | baixo (23) | -0,27 |
| 2 | Sigma Lithium | Brasil | Materiais | -1,25% | USD -12,3 mil | SGML (listada nos EUA) | 0,1% | baixo (39) | -1,49 |
| 3 | Liberty Latin America | Regional (América Latina) | Comunicações | -1,25% | USD -12,3 mil | LILAK (listada nos EUA) | 0,1% | baixo (25) | -1,65 |
| 4 | Auren Energia | Brasil | Utilidades públicas | -1,25% | USD -12,3 mil | AURE3.SA (local) | 0,1% | baixo (23) | -1,93 |
| 5 | Fleury | Brasil | Saúde | -1,25% | USD -12,3 mil | FLRY3.SA (local) | 0,0% | baixo (30) | +0,25 |
| 6 | Aura Minerals | Brasil | Materiais | -1,25% | USD -12,3 mil | AUGO (listada nos EUA) | 0,0% | baixo (31) | +1,02 |
| 7 | Brava Energia | Brasil | Energia | -1,25% | USD -12,3 mil | BRAV3.SA (local) | 0,1% | baixo (26) | -0,65 |
| 8 | Banco do Brasil | Brasil | Financeiro | -1,25% | USD -12,3 mil | BBAS3.SA (local) | 0,0% | baixo (24) | -0,45 |
| 9 | Patria Investments | Brasil | Financeiro | -1,25% | USD -12,3 mil | PAX (listada nos EUA) | 0,1% | baixo (30) | -1,88 |
| 10 | Embraer | Brasil | Industriais | -1,25% | USD -12,3 mil | EMBJ3.SA (local) | 0,0% | baixo (7) | -0,59 |

Teses de pesquisa (texto citado como fornecido; números vêm do código):

- **Sigma Lithium**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sigma Lithium: abstenção fundamental. Escore de squeeze em 38,7 e aluguel em 0,30% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Liberty Latin America**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Liberty Latin America: abstenção fundamental. Escore de squeeze em 24,8 e aluguel em 0,30% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Auren Energia**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Auren Energia: abstenção fundamental. Escore de squeeze em 23,2 e aluguel em 0,06% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Fleury**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Fleury: abstenção fundamental. Escore de squeeze em 30,3 e aluguel em 0,32% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Aura Minerals**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Aura Minerals: abstenção fundamental. Escore de squeeze em 31,3 e aluguel em 0,10% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Brava Energia**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Brava Energia: abstenção fundamental. Escore de squeeze em 25,6 e aluguel em 0,08% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Banco do Brasil**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Banco do Brasil: abstenção fundamental. Escore de squeeze em 23,7 e aluguel em 0,50% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Patria Investments**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Patria Investments: abstenção fundamental. Escore de squeeze em 30,1 e aluguel em 0,30% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- **Embraer**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Embraer: abstenção fundamental. Escore de squeeze em 7,3 e aluguel em 0,12% são referências de risco, sem certificar disponibilidade executável ou revisão integral de controle e catalisadores.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: os indicadores disponíveis não substituem revisão documental de eventos, controle e risco de recall.
- _Sem nota de pesquisa:_ Cogna

## Exposições

### Por país (% do PL)

| Nome | Comprado | Vendido | Líquido | Bruto | Limite |
|---|---|---|---|---|---|
| México | 5,12% | -4,12% | +1,00% | 9,25% | ±2,00% |
| Brasil | 31,46% | -32,09% | -0,63% | 63,54% | ±2,00% |
| Panamá | 0,50% | 0,00% | +0,50% | 0,50% | ±2,00% |
| Chile | 1,25% | -0,75% | +0,50% | 2,00% | ±2,00% |
| Uruguai | 0,00% | -0,45% | -0,45% | 0,45% | ±2,00% |
| Colômbia | 0,00% | -0,40% | -0,40% | 0,40% | ±2,00% |
| Argentina | 4,46% | -4,13% | +0,33% | 8,59% | ±2,00% |
| Peru | 1,34% | -1,19% | +0,15% | 2,53% | ±2,00% |
| Regional (América Latina) | 2,50% | -2,50% | 0,00% | 5,00% | ±2,00% |

### Por setor (% do PL)

| Nome | Comprado | Vendido | Líquido | Bruto | Limite |
|---|---|---|---|---|---|
| Utilidades públicas | 5,26% | -6,76% | -1,50% | 12,02% | ±2,50% |
| Consumo básico | 3,70% | -2,20% | +1,50% | 5,90% | ±2,50% |
| Imobiliário | 1,02% | 0,00% | +1,02% | 1,02% | ±2,50% |
| Materiais | 7,28% | -8,21% | -0,94% | 15,49% | ±2,50% |
| Industriais | 5,75% | -5,00% | +0,75% | 10,75% | ±2,50% |
| Consumo discricionário | 4,23% | -4,92% | -0,69% | 9,15% | ±2,50% |
| Financeiro | 9,81% | -10,45% | -0,64% | 20,26% | ±2,50% |
| Tecnologia | 0,52% | 0,00% | +0,52% | 0,52% | ±2,50% |
| Comunicações | 3,58% | -3,07% | +0,51% | 6,64% | ±2,50% |
| Energia | 3,34% | -3,02% | +0,32% | 6,35% | ±2,50% |
| Saúde | 2,16% | -2,00% | +0,16% | 4,16% | ±2,50% |

### Fatores de estilo (σ × PL)

| Nome | Comprado | Vendido | Líquido | Bruto | Limite |
|---|---|---|---|---|---|
| Vol residual | 0,000 | 0,000 | +0,050 | 0,050 | ±0,100 |
| Tamanho (size) | 0,000 | 0,000 | -0,050 | 0,050 | ±0,100 |
| Momentum | 0,000 | 0,000 | -0,041 | 0,041 | ±0,100 |
| Liquidez | 0,000 | 0,000 | -0,037 | 0,037 | ±0,100 |
| Valor (value) | 0,000 | 0,000 | -0,036 | 0,036 | ±0,100 |
| Sensibilidade cambial | 0,000 | 0,000 | +0,016 | 0,016 | ±0,100 |
| Beta de mercado | 0,000 | 0,000 | -0,013 | 0,013 | ±0,100 |

## Hedges cambiais sugeridos

| Moeda | Exposição | Hedge | Instrumento | Racional |
|---|---|---|---|---|
| ARS | USD +3,3 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em ARS: +0,33% do PL (USD 3.271), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 0, shorts USD 0; sem necessidade líquida de caixa local. |
| BRL | USD -6,2 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em BRL: -0,63% do PL (USD -6.228), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 230.377, shorts USD 240.062; excedente líquido em BRL ≈ USD 9.685 (garantias/conversão). |
| CLP | USD +4,9 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em CLP: +0,50% do PL (USD 4.940), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 0, shorts USD 0; sem necessidade líquida de caixa local. |
| COP | USD -4,0 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em COP: -0,40% do PL (USD -3.953), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 0, shorts USD 0; sem necessidade líquida de caixa local. |
| MXN | USD +9,9 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em MXN: +1,00% do PL (USD 9.879), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 21.745, shorts USD 0; necessidade líquida de comprar MXN à vista ≈ USD 21.745. |
| PEN | USD +1,5 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em PEN: +0,15% do PL (USD 1.512), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 0, shorts USD 0; sem necessidade líquida de caixa local. |

## Ordens

| Item | Valor |
|---|---|
| Nº de ordens | 93 (compra 25, recompra 15, venda 19, venda a descoberto 34) |
| Volume bruto negociado | USD 297,9 mil (30,15% do PL) |
| Giro (Σ\|Δw\|) | 30,15% |
| Custo estimado | USD 470 (16,7 bps do volume; 0,048% do PL) |
| Maior % do volume médio diário | 0,3% |
| Maior prazo estimado de execução | 0,1 fech. |
| Ordens na B3 com perna no fracionário (sufixo F) | 51 de 51 |
| Ordens na BMV com perna em pico (abaixo do lote que forma preço) | 1 de 1 |
| Maior erro do arredondamento a ações inteiras | -0,010% do PL (ASR); soma 0,063% |

_6 ordens sem estimativa de custo — excluídas da soma de custos (custo ausente)._

## Pesquisa e visões

Autoria: pesquisa da gestão; 112 notas por empresa (112 com apoio de IA), 7 notas macro, 110 visões.

### Notas macro

#### AR — regime: cautela (viés +0)
_(pesquisa da gestão (IA))_

> O informe monetário de outubro do BCRA descreve compra de divisas e esterilização de liquidez. O calendário agenda o próximo informe mensal para 2026-12-09. Julgamento: não inferir normalização definitiva dos lucros bancários.

#### BR — regime: cautela (viés +0)
_(pesquisa da gestão (IA))_

> Copom manteve a taxa em novembro, conforme comunicado oficial. Julgamento: convicção direcional baixa antes da próxima reunião; juros e inflação exigem postura defensiva.

#### CL — regime: cautela (viés +0)
_(pesquisa da gestão (IA))_

> O Banco Central de Chile manteve em novembro a decisão sobre convergência do capital contracíclico. É uma decisão de estabilidade financeira; não permite inferir mudança da taxa de política monetária. Convicção direcional baixa.

#### CO — regime: cautela (viés +0)
_(pesquisa da gestão (IA))_

> As minutas de outubro do Banco de la República registram manutenção dos juros e preocupação com inflação. A reunião de novembro foi ordinária. Julgamento: cautela com carry, risco fiscal e câmbio.

#### GLOBAL — regime: cautela (viés +0)
_(pesquisa da gestão (IA))_

> As minutas de outubro do Federal Reserve apontam inflação elevada e riscos de amplificação por alavancagem e reprecificação de ativos. Julgamento: convicção baixa para direção global; preservar neutralidade e liquidez diante dos próximos eventos monetários.

#### MX — regime: cautela (viés +0)
_(pesquisa da gestão (IA))_

> O anúncio do Banxico de 2026-11-05 registra redução dos juros e inflação subjacente persistente. Julgamento: não extrapolar flexibilização; cautela com câmbio e política comercial.

#### PE — regime: cautela (viés +0)
_(pesquisa da gestão (IA))_

> O documento primário do programa monetário não pôde ser consultado. Não afirmamos taxa corrente nem ausência de evento; abstenção direcional e atenção a metais e câmbio.

### Visões aplicadas

| Empresa | Origem | Visão | Confiança | Restrições | Autoria |
|---|---|---|---|---|---|
| Adecoagro | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Corporación América Airports | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Central Puerto | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Cresud | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Financiero Galicia | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Globant | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| IRSA | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Lithium Argentina | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Macro | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Pampa Energía | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Telecom Argentina | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Transportadora de Gas del Sur | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Alpargatas | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Alupar | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Ambev | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Aura Minerals | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Auren Energia | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Axia Energia (ex-Eletrobras) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banrisul | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco do Brasil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| BB Seguridade | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Bradesco | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Bradespar | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Bradesco Saúde | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Brava Energia | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| BTG Pactual | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Companhia Brasileira de Alumínio | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Cemig | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Compass Gás e Energia | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Cosan | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Cury | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Caixa Seguridade | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Direcional | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Embraer | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Energisa | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Eneva | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Equatorial | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Fleury | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Gerdau | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Hypera | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Inter&Co | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| ISA Energia Brasil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Itaú Unibanco | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| JBS N.V. | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Marcopolo | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Motiva (ex-CCR) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Moura Dubeux | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Movida | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| MRV Engenharia | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Multiplan | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Nu Holdings | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| PagSeguro Digital | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Patria Investments | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Petrobras | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Petz-Cobasi | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| PicPay (PicS N.V.) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Pine | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Porto Seguro | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| PetroRecôncavo | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Rede D'Or São Luiz | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Lojas Renner | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Riachuelo (ex-Guararapes) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Rumo | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Sabesp | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Sanepar | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Santander Brasil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Sigma Lithium | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| StoneCo | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Suzano | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Tenda | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| TIM Brasil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Ultrapar | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Unipar | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Usiminas | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Vale | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Vamos | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Vibra Energia | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Vivara | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Telefônica Brasil (Vivo) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| VTEX | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| WEG | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco de Chile | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Santander-Chile | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Enel Chile | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| SQM | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| GeoPark | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Arcos Dorados | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Copa Holdings | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| dLocal | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Fortuna Mining | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Liberty Latin America | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| MercadoLibre | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Millicom (Tigo) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Aeroméxico | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| América Móvil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Aeroportuario del Sureste | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Cemex | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Endeavour Silver | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| FEMSA | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| First Majestic Silver | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Aeroportuario del Pacífico | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Genomma Lab | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Corporación Inmobiliaria Vesta | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Vista Energy | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Volaris | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Buenaventura | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Credicorp | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Hudbay Minerals | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Intercorp Financial Services | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Nexa Resources | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |

## Otimizador

| Item | Valor |
|---|---|
| Situação / solver | ótimo / CLARABEL |
| Tempo de solução | 5,46 s |
| Alpha esperado (a.a.) | 2,09% |
| Custo esperado (a.a.) | 0,45% |
| Candidatos | 231 |
| Excluídos | bloqueio free float: 7, bloqueio free float desconhecido: 1, bloqueio resultado estimado: 1, sem linha short: 86, squeeze alto: 24, squeeze medio teto: 6, squeeze na teto: 44, visao no long: 1, visao no short: 8, visao teto peso: 102 |
| Restrições ativas | net exposure, setor: Consumo básico, setor: Utilidades públicas, estilo: Tamanho (size), estilo: Vol residual, país (limite operacional): Chile, país (limite operacional): México, país (limite operacional): Panamá, tema: commodity:gold, turnover, teto vendido: Adecoagro, teto vendido: Lithium Argentina, teto comprado: Telecom Argentina, teto comprado: Alupar, teto vendido: Aura Minerals, teto vendido: Auren Energia, teto comprado: Axia Energia (ex-Eletrobras), teto vendido: Banco do Brasil, teto comprado: BB Seguridade, teto vendido: Brava Energia, teto vendido: BTG Pactual, teto vendido: Compass Gás e Energia, teto comprado: Caixa Seguridade, teto vendido: Embraer, teto vendido: Fleury, teto vendido: Inter&Co, teto comprado: PagSeguro Digital, teto vendido: Patria Investments, teto comprado: Petrobras, teto comprado: PicPay (PicS N.V.), teto comprado: Banco Pine, teto comprado: Porto Seguro, teto comprado: Riachuelo (ex-Guararapes), teto vendido: Sigma Lithium, teto comprado: StoneCo, teto comprado: Suzano, teto comprado: Tenda, teto vendido: TIM Brasil, teto comprado: Usiminas, teto comprado: WEG, teto comprado: SQM, teto vendido: Arcos Dorados, teto vendido: dLocal, teto comprado: Fortuna Mining, teto vendido: Liberty Latin America, teto comprado: Millicom (Tigo), teto comprado: Grupo Aeroméxico, teto vendido: Grupo Aeroportuario del Sureste, teto vendido: Cemex |

Observações do otimizador:
- Meta de vol ajustada pelo gestor: 3,64% (mandato 5,00%).
- Exposição bruta máxima efetivo: 2,00x (definido pelo gestor).
- Modo 'match': meta de vol não atingida com a aversão a risco dividida por até 64 (limite da busca); divisor usado 64,00.
- Teto de risco fatorial na carteira atingida (fatia fatorial máxima 10%): 1 passo(s); fatia idiossincrática: modelo de decisão 95,7%, modelo base 95,7%.
- Passadas de otimização: 2.
- Reparo de complementaridade: 1 emissor tinham perna comprada e vendida simultâneas (custo subestimado) e foram re-otimizados com uma única perna.
- Perna comprada 46,63%, vendida 45,63%; custo pontual 5,0 bps do PL; aluguel 12,1 bps a.a.
- Bloco macro no modelo de risco: petróleo Brent, cobre, ouro, índice do dólar (DXY) (0 emissores com beta pela média do setor).
- Fallback 1: apenas restrições da IA/PM (sem inclinações).
- [visões] IC das visões de IA = 0,01 (fase S1, teto 0,03).
- [visões] Grupo Financiero Galicia: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Globant: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Cosan: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Itaú Unibanco: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Movida: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] MRV Engenharia: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Vivara: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Genomma Lab: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Adecoagro: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Corporación América Airports: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Central Puerto: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Cresud: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Financiero Galicia: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Globant: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] IRSA: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Lithium Argentina: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Macro: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Pampa Energía: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Telecom Argentina: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Transportadora de Gas del Sur: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Alpargatas: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Alupar: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Ambev: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Aura Minerals: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Auren Energia: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Axia Energia (ex-Eletrobras): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banrisul: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco do Brasil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] BB Seguridade: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Bradesco: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Bradespar: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Bradesco Saúde: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Brava Energia: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] BTG Pactual: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Companhia Brasileira de Alumínio: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Cemig: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Compass Gás e Energia: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Cosan: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Cury: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Caixa Seguridade: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Direcional: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Embraer: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Energisa: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Eneva: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Equatorial: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Ero Copper: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Fleury: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Gerdau: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Hypera: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Inter&Co: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] ISA Energia Brasil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Itaú Unibanco: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] JBS N.V.: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Marcopolo: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Motiva (ex-CCR): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Moura Dubeux: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Movida: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] MRV Engenharia: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Multiplan: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Nu Holdings: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] PagSeguro Digital: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Patria Investments: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Petrobras: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Petz-Cobasi: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] PicPay (PicS N.V.): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Pine: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Porto Seguro: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] PetroRecôncavo: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Rede D'Or São Luiz: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Lojas Renner: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Riachuelo (ex-Guararapes): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Rumo: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Sabesp: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Sanepar: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Santander Brasil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Sigma Lithium: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] StoneCo: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Suzano: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Tenda: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] TIM Brasil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Ultrapar: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Unipar: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Usiminas: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Vale: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Vamos: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Vibra Energia: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Vivara: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Telefônica Brasil (Vivo): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] VTEX: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] WEG: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco de Chile: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Santander-Chile: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Enel Chile: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] SQM: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] GeoPark: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] LA_ARCOS: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] LA_COPA: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] LA_DLOCAL: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] LA_FORTUNA: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] LA_LILA: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] LA_MELI: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] LA_MILLICOM: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Aeroméxico: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] América Móvil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Aeroportuario del Sureste: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Cemex: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Endeavour Silver: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] FEMSA: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] First Majestic Silver: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Aeroportuario del Pacífico: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Genomma Lab: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Corporación Inmobiliaria Vesta: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Vista Energy: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Volaris: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Buenaventura: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Credicorp: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Hudbay Minerals: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Intercorp Financial Services: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Nexa Resources: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Após as visões: Ortogonalização WLS (pesos 1/σ²): 0,0% da variância ponderada do alpha bruto era explicada por fatores e foi removida.

## Decisões pendentes do gestor

- [ ] Validar posições vendidas com risco de squeeze médio ou alto: Tecnoglass (médio).
- [ ] Confirmar a disponibilidade de aluguel para as 52 posições vendidas antes da execução.
- [ ] Revisar 112 notas da pesquisa com apoio de IA.
- [ ] Validar 110 restrições propostas pela pesquisa (sem venda / sem compra / teto de peso).
- [ ] Decidir sobre os hedges cambiais sugeridos: ARS, BRL, CLP, COP, MXN, PEN.
- [ ] Revisar observações/relaxamentos do otimizador.
- [ ] Obter co-assinatura independente de Risco/Compliance (quatro olhos): Nova posição vendida com risco de squeeze: Tecnoglass (médio). Volatilidade ex-ante 3,36% fora de [4,00%, 6,00%].
- [ ] Aprovar ou rejeitar com justificativa — a decisão fica vinculada aos hashes dos dados de mercado, do mandato, da pesquisa e da proposta.

---

_Todos os números deste memo foram calculados e formatados por código a partir da proposta; textos de pesquisa são citados como fornecidos e rotulados pela origem._

---

_Hash da proposta (SHA-256): `3f1198e31367c342f7fc99f529a68318486508749c8195ad227d9b81416dc494`_
