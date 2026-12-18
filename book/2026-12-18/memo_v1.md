# CDP — Cabra da Peste — Proposta da semana de 18/12/2026 (v1)

> Dados de mercado: retrato `store-2026-10-02+54-2026-12-17`. Dados reais (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética.

| Campo | Valor |
|---|---|
| Estado | **EM REVISÃO** |
| Proposta | CDP-2026-12-18-cdp-restricoes (versão 1) |
| Criada em / por | 18/12/2026 11:38 (Brasília) — CDP — motor quantitativo |
| PL de referência | USD 999,8 mil |
| Retrato dos dados de mercado | store-2026-10-02+54-2026-12-17 — `cc6277852f70` |
| Hash do mandato | `2ddf7d89ac76` |
| Hash da pesquisa | `df7c93ebda1b` |

## Resumo de risco

| Métrica | Valor | Referência |
|---|---|---|
| Vol ex-ante (a.a.) | 3,27% | meta aplicada 3,64% (mandato 5,00%); banda 3,00%–7,00% — dentro da banda |
| Vol fatorial (a.a.) | 0,68% | 6,22% da variância com κ_F no modelo de decisão (limite 10,00%) |
| Vol específica (a.a.) | 3,20% | fonte pretendida do retorno (alpha puro) |
| Beta previsto | -0,005 | limite ±0,050 |
| Exposição bruta (% do PL) | 86,54% | faixa 50%–250% |
| Exposição líquida (% do PL) | +1,00% | limite ±1,00% |
| Comprado / vendido (% do PL) | 43,77% / -42,77% |  |
| Nº de posições compradas / vendidas | 46 / 51 |  |
| VaR 1d 99% | 0,54% (USD 5,4 mil) | paramétrico/histórico (modelo de risco) |
| ES 1d 99% | 0,62% (USD 6,2 mil) |  |
| VaR 1 semana 99% | 1,07% (USD 10,7 mil) |  |
| N efetivo | 81,1 | diversificação (1/Σw² normalizado) |
| Máx. fechamentos para liquidar | 0,3 fech. | long ≤ 3,0 fech.; short ≤ 2,0 fech. |
| % do gross liquidável em 1 fechamento | 100,00% | capacidade estrutural do leilão e da janela pré-fechamento |
| Fatia idiossincrática — modelo de decisão | 93,78% | meta 90%; piso 85% (com janelas de evento) |
| Fatia idiossincrática — modelo base | 93,78% | meta 90%; piso 85% (sem janelas de evento) |
| Inflação de 2ª ordem do risco fatorial (κ_F) | 1,45 | aplicada à variância fatorial na medida idiossincrática |

### Decomposição da variância ex-ante por grupo (modelo de decisão, κ_F no bloco fatorial)

| Grupo | Fração da variância |
|---|---|
| Mercado | -0,48% |
| País | 0,19% |
| Setor | 3,12% |
| Estilo | 2,43% |
| Macro (commodities e dólar) | 0,97% |
| Específico (idiossincrático) | 93,78% |

### Testes de estresse (resultado estimado)

| Cenário | % do PL | US$ |
|---|---|---|
| Quebra: 5 maiores posições compradas −30% | -2,41% | USD -24,1 mil |
| Squeeze: 5 maiores posições vendidas +30% | -1,87% | USD -18,7 mil |
| Eleição México jun/2024 | -0,60% | USD -6,0 mil |
| Choque fiscal BRL dez/2024 | -0,32% | USD -3,2 mil |
| Gap Argentina +41% | -0,09% | USD -0,9 mil |
| Gap Chile −15% | -0,07% | USD -0,7 mil |
| Gap Brasil −10% | -0,03% | USD -0,3 mil |
| Gap Peru −10% | -0,01% | USD -0,1 mil |
| Gap Colômbia −11% | 0,00% | USD 0,00 mm |
| Brasil −15% | 0,00% | USD 0,0 mil |
| Commodities −15% | +0,01% | USD +0,1 mil |
| Gap México −13% | +0,03% | USD +0,3 mil |
| Gap Brasil +10% | +0,03% | USD +0,3 mil |
| México −15% | +0,05% | USD +0,5 mil |
| Colapso do fator momentum −3σ | +0,06% | USD +0,6 mil |
| Mercado da América Latina −20% | +0,09% | USD +0,9 mil |
| Gap Argentina −56% | +0,13% | USD +1,3 mil |
| Tarifas dos EUA (abr/2025) | +0,19% | USD +1,9 mil |
| Eleição Brasil out/2022 (2º turno) | +0,22% | USD +2,2 mil |
| Estresse de juros nos EUA jun/2022 | +0,25% | USD +2,5 mil |
| Crise da covid (fev-mar/2020) | n/d | n/d |
| Estallido social Chile (out-nov/2019) | n/d | n/d |
| Joesley Day (mai/2017) | n/d | n/d |
| PASO Argentina 2019 | n/d | n/d |
| Taper tantrum (mai-jun/2013) | n/d | n/d |

### Maiores contribuições fatoriais (fração da variância)

| Fator | Contribuição |
|---|---|
| Estilo — Vol residual | 0,75% |
| Setor — Comunicações | 0,71% |
| Estilo — Beta de mercado | 0,51% |
| Macro — ouro | 0,48% |
| Setor — Energia | 0,48% |
| Mercado da América Latina | -0,34% |
| Setor — Imobiliário | 0,26% |
| Setor — Consumo básico | 0,25% |
| Setor — Industriais | 0,19% |
| Estilo — Liquidez | 0,18% |

### Maiores contribuições de risco por empresa (fração da variância)

| Empresa | Contribuição |
|---|---|
| Magazine Luiza | 6,60% |
| Movida | 6,56% |
| PicPay (PicS N.V.) | 4,94% |
| Cosan | 4,01% |
| Lithium Argentina | 3,91% |
| Genomma Lab | 3,69% |
| Aura Minerals | 3,22% |
| Brava Energia | 3,16% |
| Adecoagro | 2,56% |
| Inter&Co | 2,55% |

## Controles do mandato

100 controles; 0 fora do limite (0 obrigatórios, 0 de alerta).

| Resultado | Tipo | Controle | Valor | Limite | Detalhe |
|---|---|---|---|---|---|
| dentro | obrigatório | Beta previsto | -0,0045 | 0,0500 | Beta previsto −0,005 (limite ±0,050). |
| dentro | obrigatório | Taxa de aluguel das posições vendidas | 0,0413 | 0,0500 | Taxas de aluguel dentro do limite de 5,00% a.a. |
| dentro | obrigatório | Exposição líquida por país (Argentina) | -0,0023 | 0,0200 | Líquido no país Argentina: −0,23% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Brasil) | 0,0028 | 0,0200 | Líquido no país Brasil: 0,28% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Chile) | 0,0050 | 0,0200 | Líquido no país Chile: 0,50% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Colômbia) | 0,0000 | 0,0200 | Líquido no país Colômbia: 0,00% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Regional (América Latina)) | 0,0050 | 0,0200 | Líquido no país Regional (América Latina): 0,50% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (México) | -0,0020 | 0,0200 | Líquido no país México: −0,20% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Panamá) | 0,0050 | 0,0200 | Líquido no país Panamá: 0,50% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Peru) | 0,0014 | 0,0200 | Líquido no país Peru: 0,14% do PL (limite ±2,00%). |
| dentro | obrigatório | Exposição líquida por país (Uruguai) | -0,0048 | 0,0200 | Líquido no país Uruguai: −0,48% do PL (limite ±2,00%). |
| dentro | obrigatório | Defasagem dos dados de mercado | 0,0000 | 4,0000 | Dados de mercado de 18/12/2026 para a semana de 18/12/2026: 0 dias corridos (máximo 4). |
| dentro | obrigatório | Stop de drawdown (corte da exposição bruta) | -0,0098 | -0,0500 | Drawdown −0,98% (stop −5,00%, zeragem −7,50%). |
| dentro | obrigatório | Exposição bruta máxima | 0,8654 | 2,5000 | Exposição bruta 0,87x do PL (máximo 2,50x). |
| dentro | obrigatório | Piso da fatia idiossincrática (modelo de decisão) | 0,9378 | 0,8500 | Fatia idiossincrática 93,78% da variância ex-ante no modelo de decisão (com janelas de evento), κ_F = 1,45 (piso 85,00%, nunca relaxado). |
| dentro | obrigatório | Piso da fatia idiossincrática (modelo base) | 0,9378 | 0,8500 | Fatia idiossincrática 93,78% da variância ex-ante no modelo base (sem janelas de evento), κ_F = 1,45 (piso 85,00%, nunca relaxado). |
| dentro | obrigatório | Prazo de liquidação das posições compradas | 0,2837 | 3,0000 | Máximo de 0,28 fechamentos à capacidade estrutural do leilão (limite 3,0). |
| dentro | obrigatório | Prazo de liquidação das posições vendidas | 0,1152 | 2,0000 | Máximo de 0,12 fechamentos à capacidade estrutural do leilão (limite 2,0). |
| dentro | obrigatório | Compra só em nomes elegíveis e sem veto | 0,0000 | 0,0000 | Todas as compras são permitidas. |
| dentro | obrigatório | Peso máximo por nome (posição comprada) | 0,0198 | 0,0400 | Nenhuma posição comprada acima do teto por nome. |
| dentro | obrigatório | Peso máximo por nome (posição vendida) | 0,0125 | 0,0250 | Nenhuma posição vendida acima do teto por nome. |
| dentro | obrigatório | Exposição líquida | 0,0100 | 0,0100 | Líquido 1,00% do PL (limite ±1,00%); comprado 43,77%, vendido −42,77%. |
| dentro | obrigatório | Cobertura do modelo de risco | 0,0000 | 0,0000 | Todos os nomes com peso têm risco modelado. |
| dentro | obrigatório | Exposição líquida por setor (comunicações) | 0,0150 | 0,0250 | Líquido no setor Comunicações: 1,50% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (consumo discricionário) | -0,0107 | 0,0250 | Líquido no setor Consumo discricionário: −1,07% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (consumo básico) | 0,0150 | 0,0250 | Líquido no setor Consumo básico: 1,50% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (energia) | -0,0120 | 0,0250 | Líquido no setor Energia: −1,20% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (financeiro) | -0,0080 | 0,0250 | Líquido no setor Financeiro: −0,80% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (saúde) | 0,0001 | 0,0250 | Líquido no setor Saúde: 0,01% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (industriais) | 0,0150 | 0,0250 | Líquido no setor Industriais: 1,50% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (tecnologia) | 0,0007 | 0,0250 | Líquido no setor Tecnologia: 0,07% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (materiais) | -0,0023 | 0,0250 | Líquido no setor Materiais: −0,23% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (imobiliário) | 0,0100 | 0,0250 | Líquido no setor Imobiliário: 1,00% do PL (limite ±2,50%). |
| dentro | obrigatório | Exposição líquida por setor (utilidades públicas) | -0,0126 | 0,0250 | Líquido no setor Utilidades públicas: −1,26% do PL (limite ±2,50%). |
| dentro | obrigatório | Sem nova venda a descoberto em nome vetado | 0,0000 | 0,0000 | Nenhuma venda a descoberto nova ou aumentada em nome com resultado próximo ou free float baixo. |
| dentro | obrigatório | Venda a descoberto só em linhas alugáveis e sem veto | 0,0000 | 0,0000 | Todas as posições vendidas são alugáveis e sem veto. |
| dentro | obrigatório | Sem posição vendida com risco alto de squeeze | 0,0000 | 0,0000 | Nenhuma posição vendida em nome com risco de squeeze alto. |
| dentro | obrigatório | Teto da posição vendida com risco médio de squeeze | 0,0036 | 0,0125 | Posições vendidas com risco de squeeze médio ou sem dado dentro do teto de 1,25%. |
| dentro | obrigatório | Exposição ao estilo (beta de mercado) | -0,0176 | 0,1000 | Exposição líquida −0,018 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (sensibilidade cambial) | 0,0043 | 0,1000 | Exposição líquida +0,004 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (liquidez) | -0,0321 | 0,1000 | Exposição líquida −0,032 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (momentum) | -0,0106 | 0,1000 | Exposição líquida −0,011 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (vol residual) | 0,0500 | 0,1000 | Exposição líquida +0,050 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (tamanho (size)) | -0,0500 | 0,1000 | Exposição líquida −0,050 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição ao estilo (valor (value)) | -0,0391 | 0,1000 | Exposição líquida −0,039 desvios-padrão × PL (limite ±0,10). |
| dentro | obrigatório | Exposição líquida ao tema (estatais) | 0,0000 | 0,0100 | Líquido 0,00% no tema estatais (limite ±1,00%). |
| dentro | obrigatório | Volatilidade ex-ante máxima | 0,0327 | 0,0700 | Volatilidade ex-ante 3,27% a.a. (teto da banda 7,00%). |
| dentro | obrigatório | Pesos numéricos válidos | 0,0000 | 0,0000 | Todos os pesos são finitos. |
| dentro | alerta | Beta previsto (limite operacional) | -0,0045 | 0,0200 | Beta previsto −0,005 (limite operacional ±0,020). |
| dentro | alerta | Sensibilidade a commodity (cobre) | -0,0064 | 0,0300 | Σ w·β = −0,0064 (limite ±0,03); 10% na commodity ⇒ −0,06% do PL. |
| dentro | alerta | Sensibilidade a commodity (ouro) | -0,0100 | 0,0300 | Σ w·β = −0,0100 (limite ±0,03); 10% na commodity ⇒ −0,10% do PL. |
| dentro | alerta | Sensibilidade a commodity (petróleo) | 0,0032 | 0,0300 | Σ w·β = +0,0032 (limite ±0,03); 10% na commodity ⇒ +0,03% do PL. |
| dentro | alerta | Sensibilidade a commodity, limite operacional (cobre) | -0,0064 | 0,0100 | Σ w·β = −0,0064 (limite operacional ±0,010). |
| dentro | alerta | Sensibilidade a commodity, limite operacional (ouro) | -0,0100 | 0,0100 | Σ w·β = −0,0100 (limite operacional ±0,010). |
| dentro | alerta | Sensibilidade a commodity, limite operacional (petróleo) | 0,0032 | 0,0100 | Σ w·β = +0,0032 (limite operacional ±0,010). |
| dentro | alerta | Perda em gap de país | -0,0009 | -0,0150 | Pior cenário: Gap AR +41% com −0,09% do PL (limite −1,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Argentina) | -0,0023 | 0,0050 | Líquido no país Argentina: −0,23% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Brasil) | 0,0028 | 0,0100 | Líquido no país Brasil: 0,28% do PL (limite operacional ±1,00%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Chile) | 0,0050 | 0,0050 | Líquido no país Chile: 0,50% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Colômbia) | 0,0000 | 0,0050 | Líquido no país Colômbia: 0,00% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Regional (América Latina)) | 0,0050 | 0,0050 | Líquido no país Regional (América Latina): 0,50% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (México) | -0,0020 | 0,0100 | Líquido no país México: −0,20% do PL (limite operacional ±1,00%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Panamá) | 0,0050 | 0,0050 | Líquido no país Panamá: 0,50% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Peru) | 0,0014 | 0,0050 | Líquido no país Peru: 0,14% do PL (limite operacional ±0,50%). |
| dentro | alerta | Exposição líquida por país, limite operacional (Uruguai) | -0,0048 | 0,0050 | Líquido no país Uruguai: −0,48% do PL (limite operacional ±0,50%). |
| dentro | alerta | Nível de revisão do drawdown | -0,0098 | -0,0250 | Drawdown −0,98% (gatilho de revisão −2,50%). |
| dentro | alerta | Parcela fatorial do risco | 0,0622 | 0,1000 | Risco fatorial = 6,22% da variância com inflação de 2ª ordem κ_F = 1,45 no bloco fatorial (limite 10,00%); o restante é específico (alpha puro). |
| dentro | alerta | Exposição bruta mínima | 0,8654 | 0,5000 | Exposição bruta 0,87x do PL (mínimo recomendado 0,50x). |
| dentro | alerta | Meta da fatia idiossincrática (modelo de decisão) | 0,9378 | 0,9000 | Fatia idiossincrática 93,78% da variância ex-ante no modelo de decisão (com janelas de evento), κ_F = 1,45 (meta 90,00%). |
| dentro | alerta | Meta da fatia idiossincrática (modelo base) | 0,9378 | 0,9000 | Fatia idiossincrática 93,78% da variância ex-ante no modelo base (sem janelas de evento), κ_F = 1,45 (meta 90,00%). |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0000 | 0,0400 | Comprado 0,00% (teto 4,00%), vendido 0,00% (teto 2,50%) somando CSN Siderúrgica Nacional, CSN Mineração: holding e controlada contam como um só nome. |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0031 | 0,0400 | Comprado 0,31% (teto 4,00%), vendido 0,00% (teto 2,50%) somando Metalúrgica Gerdau, Gerdau: holding e controlada contam como um só nome. |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0169 | 0,0400 | Comprado 1,69% (teto 4,00%), vendido 0,00% (teto 2,50%) somando Itaúsa, Itaú Unibanco: holding e controlada contam como um só nome. |
| dentro | alerta | Grupo de controle (holding e controladas) | 0,0203 | 0,0400 | Comprado 0,00% (teto 4,00%), vendido 2,03% (teto 2,50%) somando Bradespar, Vale: holding e controlada contam como um só nome. |
| dentro | alerta | Exposição líquida por setor, limite operacional (comunicações) | 0,0150 | 0,0150 | Líquido no setor Comunicações: 1,50% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (consumo discricionário) | -0,0107 | 0,0150 | Líquido no setor Consumo discricionário: −1,07% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (consumo básico) | 0,0150 | 0,0150 | Líquido no setor Consumo básico: 1,50% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (energia) | -0,0120 | 0,0150 | Líquido no setor Energia: −1,20% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (financeiro) | -0,0080 | 0,0150 | Líquido no setor Financeiro: −0,80% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (saúde) | 0,0001 | 0,0150 | Líquido no setor Saúde: 0,01% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (industriais) | 0,0150 | 0,0150 | Líquido no setor Industriais: 1,50% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (tecnologia) | 0,0007 | 0,0150 | Líquido no setor Tecnologia: 0,07% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (materiais) | -0,0023 | 0,0150 | Líquido no setor Materiais: −0,23% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (imobiliário) | 0,0100 | 0,0150 | Líquido no setor Imobiliário: 1,00% do PL (limite operacional ±1,50%). |
| dentro | alerta | Exposição líquida por setor, limite operacional (utilidades públicas) | -0,0126 | 0,0150 | Líquido no setor Utilidades públicas: −1,26% do PL (limite operacional ±1,50%). |
| dentro | alerta | Contribuição máxima de um nome ao risco | 0,0660 | 0,0800 | Maior contribuição: Magazine Luiza com 6,60% da variância (limite 8,00%). |
| dentro | alerta | Exposição ao estilo, limite operacional (beta de mercado) | -0,0176 | 0,0500 | Exposição líquida −0,018 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (sensibilidade cambial) | 0,0043 | 0,0500 | Exposição líquida +0,004 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (liquidez) | -0,0321 | 0,0500 | Exposição líquida −0,032 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (momentum) | -0,0106 | 0,0500 | Exposição líquida −0,011 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (vol residual) | 0,0500 | 0,0500 | Exposição líquida +0,050 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (tamanho (size)) | -0,0500 | 0,0500 | Exposição líquida −0,050 (limite operacional ±0,05). |
| dentro | alerta | Exposição ao estilo, limite operacional (valor (value)) | -0,0391 | 0,0500 | Exposição líquida −0,039 (limite operacional ±0,05). |
| dentro | alerta | Ordens dentro da capacidade do fechamento | 0,0000 | 0,0000 | Toda abertura ou aumento cabe na capacidade do leilão e da janela pré-fechamento. |
| dentro | alerta | Giro semanal | 0,3000 | 0,3000 | Giro Σ\|Δw\| = 30,00% do PL (limite 30,00%). |
| dentro | alerta | Volatilidade ex-ante mínima | 0,0327 | 0,0300 | Volatilidade ex-ante 3,27% a.a. (piso da banda 3,00%). |
| na meta | indicador | Emissores sem fechamento negociável | 0,0000 | n/d | Nenhum emissor congelado. |
| na meta | indicador | Dados dos vetos de venda a descoberto | 69,0000 | n/d | 69 emissores sem data de resultado ou free float conhecidos (sem data: sinalizado, sem veto; sem free float em nome pequeno: vetado). Participação máxima do controlador sem fonte pública estruturada: não avaliada. |
| na meta | indicador | Origem dos dados | 0,0000 | n/d | Dados reais de snapshot imutável (hash verificado). |
| na meta | indicador | Distância à meta de volatilidade | 0,0327 | 0,0364 | Volatilidade ex-ante 3,27% contra a meta 3,64% (diferença −0,36 p.p.). |

## Principais posições

### 10 maiores posições compradas

| # | Empresa | País | Setor | Peso | Nocional | Linha | % do volume médio | Risco de squeeze | Sinal quant. (z) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Movida | Brasil | Industriais | +1,98% | USD 19,8 mil | MOVI3.SA (local) | 0,1% | alto (70) | +1,52 |
| 2 | Genomma Lab | México | Consumo básico | +1,86% | USD 18,6 mil | LABB.MX (local) | 0,7% | n/d (25) | +1,49 |
| 3 | Itaú Unibanco | Brasil | Financeiro | +1,69% | USD 16,9 mil | ITUB (ADR) | 0,0% | alto (70) | +0,73 |
| 4 | Banco Pine | Brasil | Financeiro | +1,25% | USD 12,5 mil | PINE4.SA (local) | 0,4% | baixo (16) | +0,98 |
| 5 | Tenda | Brasil | Consumo discricionário | +1,25% | USD 12,5 mil | TEND3.SA (local) | 0,1% | baixo (24) | +0,92 |
| 6 | Telecom Argentina | Argentina | Comunicações | +1,25% | USD 12,5 mil | TEO (ADR) | 0,3% | baixo (11) | +1,90 |
| 7 | Petrobras | Brasil | Energia | +1,25% | USD 12,5 mil | PBR (ADR) | 0,0% | baixo (20) | +2,91 |
| 8 | Grupo Aeroméxico | México | Industriais | +1,25% | USD 12,5 mil | AERO (ADR) | 0,2% | baixo (24) | -0,29 |
| 9 | Suzano | Brasil | Materiais | +1,25% | USD 12,5 mil | SUZB3.SA (local) | 0,0% | baixo (17) | +0,50 |
| 10 | Porto Seguro | Brasil | Financeiro | +1,25% | USD 12,5 mil | PSSA3.SA (local) | 0,1% | baixo (20) | +0,87 |

Teses de pesquisa (texto citado como fornecido; números vêm do código):

- **Movida**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 70,0, dias para cobrir em 2,8 dias e aluguel em 3,63%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
- **Genomma Lab**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 25,2, dias para cobrir em n/d e aluguel em n/d. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
- **Itaú Unibanco**
  - Tese _(pesquisa da gestão (IA), análise fundamentalista)_:
    > Releitura da nota de 2026-12-17: separar perímetro colombiano, vendas de carteira e retorno recorrente. Não transformar revisão tributária em melhora operacional uniforme.
- **Banco Pine**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 16,4, dias para cobrir em 5,5 dias e aluguel em 0,64%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
- **Tenda**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 24,3, dias para cobrir em 1,2 dias e aluguel em 0,21%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
- **Telecom Argentina**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 11,1, dias para cobrir em 1,3 dias e aluguel em 0,30%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
- **Petrobras**
  - Tese _(pesquisa da gestão (IA), análise fundamentalista)_:
    > Proventos definidos não comprovam caixa recorrente após investimento e arrendamentos. Nota de 2026-12-16 relida; notícias do dia sobre Pescada exigem conciliação antes de inferir impacto.
- **Grupo Aeroméxico**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 24,3, dias para cobrir em 4,2 dias e aluguel em 0,30%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
- **Suzano**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 17,4, dias para cobrir em 5,7 dias e aluguel em 3,71%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
- **Porto Seguro**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 19,6, dias para cobrir em 7,1 dias e aluguel em 0,09%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.

### 10 maiores posições vendidas

| # | Empresa | País | Setor | Peso | Nocional | Linha | % do volume médio | Risco de squeeze | Sinal quant. (z) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Magazine Luiza | Brasil | Consumo discricionário | -1,25% | USD -12,5 mil | MGLU3.SA (local) | 0,0% | baixo (32) | -0,99 |
| 2 | Auren Energia | Brasil | Utilidades públicas | -1,25% | USD -12,5 mil | AURE3.SA (local) | 0,1% | baixo (22) | -1,91 |
| 3 | Volaris | México | Industriais | -1,25% | USD -12,5 mil | VLRS (ADR) | 0,2% | baixo (11) | -2,59 |
| 4 | Fleury | Brasil | Saúde | -1,25% | USD -12,5 mil | FLRY3.SA (local) | 0,1% | baixo (28) | +0,11 |
| 5 | Patria Investments | Brasil | Financeiro | -1,25% | USD -12,5 mil | PAX (listada nos EUA) | 0,1% | baixo (37) | -2,13 |
| 6 | Banco do Brasil | Brasil | Financeiro | -1,25% | USD -12,5 mil | BBAS3.SA (local) | 0,0% | baixo (26) | -1,07 |
| 7 | Arcos Dorados | Regional (América Latina) | Consumo discricionário | -1,25% | USD -12,5 mil | ARCO (listada nos EUA) | 0,1% | baixo (21) | -1,42 |
| 8 | TIM Brasil | Brasil | Comunicações | -1,25% | USD -12,5 mil | TIMS3.SA (local) | 0,0% | baixo (12) | -0,19 |
| 9 | Embraer | Brasil | Industriais | -1,25% | USD -12,5 mil | EMBJ3.SA (local) | 0,0% | baixo (8) | -0,65 |
| 10 | Cemex | México | Materiais | -1,25% | USD -12,5 mil | CX (ADR) | 0,0% | baixo (7) | -0,57 |

Teses de pesquisa (texto citado como fornecido; números vêm do código):

- **Magazine Luiza**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 32,2, dias para cobrir em 1,0 dias e aluguel em 4,13%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Auren Energia**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 22,1, dias para cobrir em 10,2 dias e aluguel em 0,06%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Volaris**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 11,2, dias para cobrir em 1,0 dias e aluguel em 0,30%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Fleury**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 27,7, dias para cobrir em 7,1 dias e aluguel em 0,18%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Patria Investments**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 36,7, dias para cobrir em 6,1 dias e aluguel em 0,30%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Banco do Brasil**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 26,2, dias para cobrir em 7,8 dias e aluguel em 0,34%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Arcos Dorados**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 21,5, dias para cobrir em 3,1 dias e aluguel em 0,30%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **TIM Brasil**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 11,6, dias para cobrir em 4,5 dias e aluguel em 0,05%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Embraer**
  - Tese _(pesquisa da gestão (IA), análise fundamentalista)_:
    > Releitura da nota de 2026-12-17: incentivos aprovados não demonstram outorga ou diluição efetiva; adiantamentos exigem entrega e investimento antes de inferir caixa recorrente.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.
- **Cemex**
  - Tese _(pesquisa da gestão (IA), risco da venda a descoberto)_:
    > Sentinela de risco com squeeze em 7,1, dias para cobrir em 2,4 dias e aluguel em 0,30%. Revisão documental de controle, free float e eventos ainda incompleta; nenhuma conclusão de ausência de risco.
  - Risco de squeeze _(pesquisa da gestão (IA), risco da venda a descoberto)_: **cautela** —
    > Cautela: indicadores quantitativos não certificam disponibilidade executável, dispersão de controle ou ausência de catalisador. A diligência documental permanece incompleta.

## Exposições

### Por país (% do PL)

| Nome | Comprado | Vendido | Líquido | Bruto | Limite |
|---|---|---|---|---|---|
| Regional (América Latina) | 2,27% | -1,77% | +0,50% | 4,05% | ±2,00% |
| Panamá | 0,50% | 0,00% | +0,50% | 0,50% | ±2,00% |
| Chile | 1,18% | -0,68% | +0,50% | 1,86% | ±2,00% |
| Uruguai | 0,00% | -0,48% | -0,48% | 0,48% | ±2,00% |
| Brasil | 29,85% | -29,57% | +0,28% | 59,42% | ±2,00% |
| Argentina | 4,21% | -4,44% | -0,23% | 8,65% | ±2,00% |
| México | 4,52% | -4,72% | -0,20% | 9,24% | ±2,00% |
| Peru | 1,24% | -1,11% | +0,14% | 2,35% | ±2,00% |

### Por setor (% do PL)

| Nome | Comprado | Vendido | Líquido | Bruto | Limite |
|---|---|---|---|---|---|
| Comunicações | 3,33% | -1,83% | +1,50% | 5,15% | ±2,50% |
| Consumo básico | 3,08% | -1,58% | +1,50% | 4,66% | ±2,50% |
| Industriais | 6,74% | -5,24% | +1,50% | 11,98% | ±2,50% |
| Utilidades públicas | 4,53% | -5,79% | -1,26% | 10,32% | ±2,50% |
| Energia | 3,00% | -4,21% | -1,20% | 7,21% | ±2,50% |
| Consumo discricionário | 3,99% | -5,07% | -1,07% | 9,06% | ±2,50% |
| Imobiliário | 1,00% | 0,00% | +1,00% | 1,00% | ±2,50% |
| Financeiro | 9,24% | -10,04% | -0,80% | 19,28% | ±2,50% |
| Materiais | 6,41% | -6,65% | -0,23% | 13,06% | ±2,50% |
| Tecnologia | 0,50% | -0,44% | +0,07% | 0,94% | ±2,50% |
| Saúde | 1,94% | -1,94% | +0,01% | 3,88% | ±2,50% |

### Fatores de estilo (σ × PL)

| Nome | Comprado | Vendido | Líquido | Bruto | Limite |
|---|---|---|---|---|---|
| Tamanho (size) | 0,000 | 0,000 | -0,050 | 0,050 | ±0,100 |
| Vol residual | 0,000 | 0,000 | +0,050 | 0,050 | ±0,100 |
| Valor (value) | 0,000 | 0,000 | -0,039 | 0,039 | ±0,100 |
| Liquidez | 0,000 | 0,000 | -0,032 | 0,032 | ±0,100 |
| Beta de mercado | 0,000 | 0,000 | -0,018 | 0,018 | ±0,100 |
| Momentum | 0,000 | 0,000 | -0,011 | 0,011 | ±0,100 |
| Sensibilidade cambial | 0,000 | 0,000 | +0,004 | 0,004 | ±0,100 |

## Hedges cambiais sugeridos

| Moeda | Exposição | Hedge | Instrumento | Racional |
|---|---|---|---|---|
| ARS | USD -2,3 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em ARS: -0,23% do PL (USD -2.311), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 0, shorts USD 0; sem necessidade líquida de caixa local. |
| BRL | USD +2,8 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em BRL: +0,28% do PL (USD 2.764), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 223.232, shorts USD 230.939; excedente líquido em BRL ≈ USD 7.707 (garantias/conversão). |
| CLP | USD +5,0 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em CLP: +0,50% do PL (USD 4.999), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 0, shorts USD 0; sem necessidade líquida de caixa local. |
| MXN | USD -2,0 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em MXN: -0,20% do PL (USD -2.006), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 18.599, shorts USD 0; necessidade líquida de comprar MXN à vista ≈ USD 18.599. |
| PEN | USD +1,4 mil | USD 0,00 mm | sem hedge (abaixo do limiar) | Exposição econômica líquida em PEN: +0,14% do PL (USD 1.351), somando linhas locais e ADRs. Dentro do limiar de 1,00%: sem hedge. Liquidação local: compras USD 0, shorts USD 0; sem necessidade líquida de caixa local. |

## Ordens

| Item | Valor |
|---|---|
| Nº de ordens | 80 (compra 23, recompra 11, venda 15, venda a descoberto 31) |
| Volume bruto negociado | USD 297,8 mil (29,79% do PL) |
| Giro (Σ\|Δw\|) | 29,79% |
| Custo estimado | USD 266 (20,3 bps do volume; 0,027% do PL) |
| Maior % do volume médio diário | 0,3% |
| Maior prazo estimado de execução | 0,1 fech. |
| Ordens na B3 com perna no fracionário (sufixo F) | 51 de 51 |
| Ordens na BMV com perna em pico (abaixo do lote que forma preço) | 1 de 1 |
| Maior erro do arredondamento a ações inteiras | -0,007% do PL (PAC); soma 0,035% |

_29 ordens sem estimativa de custo — excluídas da soma de custos (custo ausente)._

## Pesquisa e visões

Autoria: pesquisa da gestão; 118 notas por empresa (118 com apoio de IA), 7 notas macro, 106 visões.

1 manchete considerada — conteúdo NÃO confiável, não reproduzido neste memo.

### Notas macro

#### AR — regime: neutro (viés +0)
_(pesquisa da gestão (IA))_

> O informe monetário de novembro descreve reforma institucional e evolução de crédito e moeda. A intenção de preservar estabilidade não comprova eliminação de risco cambial ou fiscal.

Riscos:
- Choques de oferta, câmbio e condições financeiras podem frustrar o cenário.

Implicações para a carteira:
- Convicção baixa; postura defensiva e seleção submetida aos limites do mandato.

#### BR — regime: neutro (viés +0)
_(pesquisa da gestão (IA))_

> Política monetária permanece restritiva e a comunicação do Copom enfatiza choques de oferta e desaceleração. Convicção baixa para direção da bolsa; separar demanda de inflação de custos.

Riscos:
- Choques de oferta, câmbio e condições financeiras podem frustrar o cenário.

Implicações para a carteira:
- Convicção baixa; postura defensiva e seleção submetida aos limites do mandato.

#### CL — regime: neutro (viés +0)
_(pesquisa da gestão (IA))_

> O comunicado de 2026-12-15 registra aperto monetário com atividade fraca e pressão inflacionária. Julgamento: cautela com demanda doméstica e sensibilidade ao dólar.

Riscos:
- Choques de oferta, câmbio e condições financeiras podem frustrar o cenário.

Implicações para a carteira:
- Convicção baixa; postura defensiva e seleção submetida aos limites do mandato.

#### CO — regime: neutro (viés +0)
_(pesquisa da gestão (IA))_

> O calendário oficial mantém decisão monetária em 2026-12-18. Resultado ainda não recebido nesta análise; não antecipar deliberação ou reação de mercado.

Riscos:
- Choques de oferta, câmbio e condições financeiras podem frustrar o cenário.

Implicações para a carteira:
- Convicção baixa; postura defensiva e seleção submetida aos limites do mandato.

Eventos:
- Decisão monetária colombiana; resultado pendente nesta análise. (18/12/2026; incerto)

#### GLOBAL — regime: neutro (viés +0)
_(pesquisa da gestão (IA))_

> O Fed elevou a faixa de juros em 2026-12-09 e descreve inflação elevada. Julgamento: custo de capital e volatilidade externa justificam postura defensiva, sem aposta direcional regional.

Riscos:
- Choques de oferta, câmbio e condições financeiras podem frustrar o cenário.

Implicações para a carteira:
- Convicção baixa; postura defensiva e seleção submetida aos limites do mandato.

#### MX — regime: neutro (viés +0)
_(pesquisa da gestão (IA))_

> O comunicado de 2026-12-17 informa manutenção da taxa e ambiente externo volátil. Leitura do resultado indexado; PDF não acessível nesta consulta. Não presumir novo ciclo de cortes.

Riscos:
- Choques de oferta, câmbio e condições financeiras podem frustrar o cenário.

Implicações para a carteira:
- Convicção baixa; postura defensiva e seleção submetida aos limites do mandato.

#### PE — regime: neutro (viés +0)
_(pesquisa da gestão (IA))_

> Publicação do perfil oficial do banco central informa manutenção da taxa em dezembro; documento integral não acessível nesta consulta. Não inferir dissipação dos choques de oferta ou direção dos ativos.

Riscos:
- Choques de oferta, câmbio e condições financeiras podem frustrar o cenário.

Implicações para a carteira:
- Convicção baixa; postura defensiva e seleção submetida aos limites do mandato.

### Visões aplicadas

| Empresa | Origem | Visão | Confiança | Restrições | Autoria |
|---|---|---|---|---|---|
| Adecoagro | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Central Puerto | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Cresud | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Financiero Galicia | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| IRSA | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Lithium Argentina | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Macro | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Pampa Energía | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Supervielle | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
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
| Cosan | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Cury | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Caixa Seguridade | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Direcional | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Embraer | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Energisa | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Eneva | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Equatorial | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Fleury | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Gerdau | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grendene | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Hypera | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Inter&Co | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| ISA Energia Brasil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Itaú Unibanco | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| JBS N.V. | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Magazine Luiza | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Marcopolo | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Motiva (ex-CCR) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Moura Dubeux | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Movida | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Multiplan | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Nu Holdings | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| PagSeguro Digital | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Patria Investments | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Petrobras | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Petz-Cobasi | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| PicPay (PicS N.V.) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Pine | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Porto Seguro | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Rede D'Or São Luiz | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Lojas Renner | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Riachuelo (ex-Guararapes) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Rumo | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Sabesp | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Sanepar | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Banco Santander Brasil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Smart Fit | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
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
| Enel Chile | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| SQM | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| GeoPark | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Arcos Dorados | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Copa Holdings | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| dLocal | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Fortuna Mining | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Liberty Latin America | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| MercadoLibre | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Millicom (Tigo) | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Aeroméxico | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| América Móvil | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Grupo Aeroportuario del Sureste | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Cemex | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Endeavour Silver | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| FEMSA | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| First Majestic Silver | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Grupo Aeroportuario del Pacífico | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Genomma Lab | pesquisa (IA) | 0 | 100% | sem venda | pesquisa da gestão |
| Vista Energy | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Volaris | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Buenaventura | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Credicorp | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Hudbay Minerals | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |
| Nexa Resources | pesquisa (IA) | 0 | 0% | \|peso\| ≤ 1,25% | pesquisa da gestão |

## Otimizador

| Item | Valor |
|---|---|
| Situação / solver | ótimo / CLARABEL |
| Tempo de solução | 6,88 s |
| Alpha esperado (a.a.) | 2,22% |
| Custo esperado (a.a.) | 0,53% |
| Candidatos | 230 |
| Excluídos | bloqueio free float: 8, bloqueio free float desconhecido: 1, bloqueio resultado estimado: 1, sem linha short: 91, squeeze alto: 19, squeeze medio teto: 3, squeeze na teto: 44, visao no long: 1, visao no short: 8, visao teto peso: 98 |
| Restrições ativas | net exposure, setor: Comunicações, setor: Consumo básico, setor: Industriais, estilo: Tamanho (size), estilo: Vol residual, país (limite operacional): Chile, país (limite operacional): Regional (América Latina), país (limite operacional): Panamá, tema: commodity:gold, participação do país: Argentina, turnover, teto vendido: Adecoagro, teto comprado: Telecom Argentina, teto vendido: Alpargatas, teto vendido: Aura Minerals, teto vendido: Auren Energia, teto comprado: Axia Energia (ex-Eletrobras), teto vendido: Banco do Brasil, teto comprado: BB Seguridade, teto vendido: Bradespar, teto vendido: Brava Energia, teto vendido: Cosan, teto vendido: Embraer, teto vendido: Fleury, teto vendido: Inter&Co, teto vendido: Magazine Luiza, teto comprado: PagSeguro Digital, teto vendido: Patria Investments, teto comprado: Petrobras, teto comprado: PicPay (PicS N.V.), teto comprado: Banco Pine, teto comprado: Porto Seguro, teto comprado: Suzano, teto comprado: Tenda, teto vendido: TIM Brasil, teto comprado: Vamos, teto comprado: WEG, teto vendido: Arcos Dorados, teto vendido: dLocal, teto comprado: Fortuna Mining, teto comprado: Grupo Aeroméxico, teto vendido: Grupo Aeroportuario del Sureste, teto vendido: Cemex, teto comprado: Vista Energy, teto vendido: Volaris |

Observações do otimizador:
- Meta de vol ajustada pelo gestor: 3,64% (mandato 5,00%).
- Exposição bruta máxima efetivo: 2,00x (definido pelo gestor).
- Modo 'match': meta de vol não atingida com a aversão a risco dividida por até 64 (limite da busca); divisor usado 64,00.
- Teto de risco fatorial na carteira atingida (fatia fatorial máxima 10%): 1 passo(s); fatia idiossincrática: modelo de decisão 93,8%, modelo base 93,8%.
- Passadas de otimização: 2.
- Reparo de complementaridade: 3 emissores tinham perna comprada e vendida simultâneas (custo subestimado) e foram re-otimizados com uma única perna.
- Perna comprada 43,77%, vendida 42,77%; custo pontual 5,2 bps do PL; aluguel 19,0 bps a.a.
- Bloco macro no modelo de risco: petróleo Brent, cobre, ouro, índice do dólar (DXY) (0 emissores com beta pela média do setor).
- Fallback 1: apenas restrições da IA/PM (sem inclinações).
- [visões] IC das visões de IA = 0,01 (fase S1, teto 0,03).
- [visões] Grupo Financiero Galicia: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Itaú Unibanco: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Movida: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Vivara: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Liberty Latin America: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Endeavour Silver: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] First Majestic Silver: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Genomma Lab: 2 visões de pesquisa agregadas pela média das inclinações.
- [visões] Adecoagro: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Central Puerto: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Cresud: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Financiero Galicia: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] IRSA: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Lithium Argentina: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Macro: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Pampa Energía: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Supervielle: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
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
- [visões] Grendene: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Hypera: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Inter&Co: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] ISA Energia Brasil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Itaú Unibanco: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] JBS N.V.: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Magazine Luiza: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Marcopolo: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Motiva (ex-CCR): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Moura Dubeux: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Movida: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Multiplan: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Nu Holdings: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] PagSeguro Digital: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Patria Investments: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Petrobras: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Petz-Cobasi: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] PicPay (PicS N.V.): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Pine: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Porto Seguro: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Rede D'Or São Luiz: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Lojas Renner: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Riachuelo (ex-Guararapes): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Rumo: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Sabesp: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Sanepar: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Banco Santander Brasil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Smart Fit: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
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
- [visões] Enel Chile: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] SQM: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] GeoPark: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Arcos Dorados: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Copa Holdings: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] dLocal: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Fortuna Mining: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Liberty Latin America: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] MercadoLibre: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Millicom (Tigo): inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Aeroméxico: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] América Móvil: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Aeroportuario del Sureste: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Cemex: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Endeavour Silver: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] FEMSA: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] First Majestic Silver: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Grupo Aeroportuario del Pacífico: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Genomma Lab: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Vista Energy: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Volaris: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Buenaventura: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Credicorp: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Hudbay Minerals: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Nexa Resources: inclinação da pesquisa z=+0,00 ⇒ α +0,00% a.a.
- [visões] Após as visões: Ortogonalização WLS (pesos 1/σ²): 0,0% da variância ponderada do alpha bruto era explicada por fatores e foi removida.

## Decisões pendentes do gestor

- [ ] Validar posições vendidas com risco de squeeze médio ou alto: Direcional (médio).
- [ ] Confirmar a disponibilidade de aluguel para as 51 posições vendidas antes da execução.
- [ ] Revisar 118 notas da pesquisa com apoio de IA.
- [ ] Validar 106 restrições propostas pela pesquisa (sem venda / sem compra / teto de peso).
- [ ] Decidir sobre os hedges cambiais sugeridos: ARS, BRL, CLP, MXN, PEN.
- [ ] Revisar observações/relaxamentos do otimizador.
- [ ] Obter co-assinatura independente de Risco/Compliance (quatro olhos): Nova posição vendida com risco de squeeze: Direcional (médio). Volatilidade ex-ante 3,27% fora de [4,00%, 6,00%].
- [ ] Aprovar ou rejeitar com justificativa — a decisão fica vinculada aos hashes dos dados de mercado, do mandato, da pesquisa e da proposta.

---

_Todos os números deste memo foram calculados e formatados por código a partir da proposta; textos de pesquisa são citados como fornecidos e rotulados pela origem._

---

_Hash da proposta (SHA-256): `f410c86ee818da455b5b709b8f2cae0a6f0a8391bb61e04e924ebb4f500b0751`_
