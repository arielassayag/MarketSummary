# Risco — CDP — Cabra da Peste — 2026-12-29 16:05 (Brasília)

> DADOS SIMULADOS de posições, execução e resultados — Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-24 (semana vigente 2026-12-18; hash `2c8634a193f0`)

## Ações recomendadas (determinísticas)

- revisar: Último registro diário é de 2026-12-24; o pregão de 2026-12-28 não foi fechado
- revisar: Exposição líquida +1,47% fora do limite ±1,00% (net neutral)
- revisar: Shorts com risco de squeeze HIGH: 1 no último fechamento

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `registro_defasado` | Último registro diário é de 2026-12-24; o pregão de 2026-12-28 não foi fechado | rodar o fechamento diário pendente (skill diario) |
| SOFT | `net_fora_do_limite` | Exposição líquida +1,47% fora do limite ±1,00% (net neutral) | reequilibrar no próximo rebalanceamento |
| SOFT | `squeeze_high` | Shorts com risco de squeeze HIGH: 1 no último fechamento | reavaliar/reduzir no próximo rebalanceamento |

## NAV e drawdown (último fechamento)

- NAV: USD 1,00 mm (pico USD 1,01 mm)
- Retorno do dia: +0,07%; acumulado: +0,45%
- Drawdown: -0,51% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,30% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: +0,005 (limite ±0,050)
- Net: +1,47% (limite ±1,00%); gross 87,77%; long 44,62%; short -43,15%; 46 longs / 51 shorts
- VaR 99% 1d: 0,55% (limite 1,00%); ES 99% 1d: 0,64% (limite 1,25%)
- Vol realizada 21d: 4,31%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 93,85%; realizada em 63 pregões: 86,59%; sem modelo (1 − R² ajustado): 88,25% (desvio de amostragem sob a nula 9,97%)
- Meta 90,00%; piso 85,00%; registros na janela: 55

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD -4.486 (-0,45% do NAV)
- NAV estimado: USD 1.000,0 mil; drawdown estimado: -0,96% — estágio normal
- Net/gross estimados: +1,03% / 87,09%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| MOVI3.SA | LONG | -13,03% | -13,33% | USD -2.746 | -0,27% |
| TEO | LONG | -10,04% | -10,04% | USD -1.364 | -0,14% |
| VAMO3.SA | LONG | -5,78% | -6,11% | USD -847 | -0,08% |
| LAR | SHORT | -6,03% | -6,03% | USD +668 | +0,07% |
| CSAN3.SA | SHORT | +4,82% | +4,46% | USD -556 | -0,06% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 1
- Short EMBJ3.SA (fechamento): +13,28% desde a entrada; +0,16% do NAV
- Short ASR (fechamento): +7,99% desde a entrada; +0,09% do NAV
- Short ARCO (fechamento): -13,61% desde a entrada; -0,20% do NAV
- Short BRAV3.SA (fechamento): -34,83% desde a entrada; -0,69% do NAV
- Short AGRO (fechamento): -13,16% desde a entrada; -0,19% do NAV
- Short TIMS3.SA (fechamento): +14,35% desde a entrada; +0,16% do NAV
- Short CX (fechamento): -14,65% desde a entrada; -0,22% do NAV
- Short PAX (fechamento): -2,42% desde a entrada; -0,03% do NAV
- Short AURE3.SA (fechamento): -8,13% desde a entrada; -0,11% do NAV
- Short INTR (fechamento): -4,07% desde a entrada; -0,05% do NAV
- Short BRAP4.SA (fechamento): -15,86% desde a entrada; -0,24% do NAV
- Short MGLU3.SA (fechamento): +0,11% desde a entrada; 0,00% do NAV
- Short FLRY3.SA (fechamento): -4,43% desde a entrada; -0,06% do NAV
- Short VLRS (fechamento): +3,21% desde a entrada; +0,04% do NAV
- Short CSAN3.SA (fechamento): -3,12% desde a entrada; -0,04% do NAV
- Short AUGO (fechamento): -14,56% desde a entrada; -0,21% do NAV
- Short BBAS3.SA (fechamento): -4,37% desde a entrada; -0,05% do NAV
- Short NU (fechamento): -7,90% desde a entrada; -0,10% do NAV
- Short LAR (fechamento): -25,41% desde a entrada; -0,38% do NAV
- Short BMA (fechamento): +0,17% desde a entrada; 0,00% do NAV
- Short BPAC11.SA (fechamento): -8,93% desde a entrada; -0,10% do NAV
- Short UGPA3.SA (fechamento): -18,85% desde a entrada; -0,21% do NAV
- Short SAPR11.SA (fechamento): -22,62% desde a entrada; -0,27% do NAV
- Short MELI (fechamento): -17,86% desde a entrada; -0,20% do NAV
- Short ENGI11.SA (fechamento): -23,51% desde a entrada; -0,26% do NAV
- Short BBDC4.SA (fechamento): +0,14% desde a entrada; 0,00% do NAV
- Short VALE (fechamento): -13,46% desde a entrada; -0,12% do NAV
- Short EQTL3.SA (fechamento): -31,07% desde a entrada; -0,34% do NAV
- Short RDOR3.SA (fechamento): -17,56% desde a entrada; -0,15% do NAV
- Short BAP (fechamento): -5,60% desde a entrada; -0,04% do NAV
- Short PASS3.SA (fechamento): -8,86% desde a entrada; -0,07% do NAV
- Short BCH (fechamento): -4,57% desde a entrada; -0,03% do NAV
- Short ALPA4.SA (fechamento): -42,21% desde a entrada; -0,48% do NAV
- Short PAC (fechamento): +0,55% desde a entrada; 0,00% do NAV
- Short ENEV3.SA (fechamento): -7,90% desde a entrada; -0,06% do NAV
- Short MOTV3.SA (fechamento): -10,85% desde a entrada; -0,07% do NAV
- Short VIVT3.SA (fechamento): +11,32% desde a entrada; +0,06% do NAV
- Short PAAS (fechamento): +0,24% desde a entrada; 0,00% do NAV
- Short VBBR3.SA (fechamento): -12,73% desde a entrada; -0,07% do NAV
- Short BRSR6.SA (fechamento): -26,23% desde a entrada; -0,18% do NAV
- Short DLO (fechamento): -5,48% desde a entrada; -0,03% do NAV
- Short GLOB (fechamento): +2,28% desde a entrada; +0,01% do NAV
- Short NEXA (fechamento): -5,66% desde a entrada; -0,03% do NAV
- Short SMFT3.SA (fechamento): +4,03% desde a entrada; +0,02% do NAV
- Short DIRR3.SA (fechamento): -9,28% desde a entrada; -0,04% do NAV
- Short CMIG4.SA (fechamento): -10,39% desde a entrada; -0,04% do NAV
- Short FMX (fechamento): -4,51% desde a entrada; -0,02% do NAV
- Short PAM (fechamento): -8,74% desde a entrada; -0,03% do NAV
- Short RAIL3.SA (fechamento): -14,80% desde a entrada; -0,05% do NAV
- Short TGS (fechamento): +12,40% desde a entrada; +0,03% do NAV
- Short LREN3.SA (fechamento): -13,19% desde a entrada; -0,04% do NAV
- Short EMBJ3.SA (intradiário): +12,19% desde a entrada; +0,14% do NAV
- Short ASR (intradiário): +6,56% desde a entrada; +0,08% do NAV
- Short ARCO (intradiário): -15,12% desde a entrada; -0,23% do NAV
- Short BRAV3.SA (intradiário): -31,99% desde a entrada; -0,63% do NAV
- Short AGRO (intradiário): -13,26% desde a entrada; -0,20% do NAV
- Short TIMS3.SA (intradiário): +14,67% desde a entrada; +0,16% do NAV
- Short CX (intradiário): -15,63% desde a entrada; -0,24% do NAV
- Short PAX (intradiário): -3,63% desde a entrada; -0,05% do NAV
- Short AURE3.SA (intradiário): -8,98% desde a entrada; -0,12% do NAV
- Short INTR (intradiário): -6,31% desde a entrada; -0,08% do NAV
- Short BRAP4.SA (intradiário): -16,31% desde a entrada; -0,24% do NAV
- Short MGLU3.SA (intradiário): -3,58% desde a entrada; -0,04% do NAV
- Short FLRY3.SA (intradiário): -4,95% desde a entrada; -0,06% do NAV
- Short VLRS (intradiário): +3,27% desde a entrada; +0,04% do NAV
- Short CSAN3.SA (intradiário): +1,56% desde a entrada; +0,02% do NAV
- Short AUGO (intradiário): -17,37% desde a entrada; -0,25% do NAV
- Short BBAS3.SA (intradiário): -1,32% desde a entrada; -0,02% do NAV
- Short NU (intradiário): -10,20% desde a entrada; -0,13% do NAV
- Short LAR (intradiário): -29,91% desde a entrada; -0,44% do NAV
- Short BMA (intradiário): -0,77% desde a entrada; -0,01% do NAV
- Short BPAC11.SA (intradiário): -8,11% desde a entrada; -0,09% do NAV
- Short UGPA3.SA (intradiário): -15,50% desde a entrada; -0,18% do NAV
- Short SAPR11.SA (intradiário): -23,12% desde a entrada; -0,28% do NAV
- Short MELI (intradiário): -19,68% desde a entrada; -0,22% do NAV
- Short ENGI11.SA (intradiário): -23,83% desde a entrada; -0,27% do NAV
- Short BBDC4.SA (intradiário): -1,20% desde a entrada; -0,01% do NAV
- Short VALE (intradiário): -13,95% desde a entrada; -0,13% do NAV
- Short EQTL3.SA (intradiário): -31,01% desde a entrada; -0,34% do NAV
- Short RDOR3.SA (intradiário): -16,89% desde a entrada; -0,14% do NAV
- Short BAP (intradiário): -6,41% desde a entrada; -0,05% do NAV
- Short PASS3.SA (intradiário): -8,86% desde a entrada; -0,07% do NAV
- Short BCH (intradiário): -5,03% desde a entrada; -0,04% do NAV
- Short ALPA4.SA (intradiário): -43,39% desde a entrada; -0,50% do NAV
- Short PAC (intradiário): +0,02% desde a entrada; 0,00% do NAV
- Short ENEV3.SA (intradiário): -8,68% desde a entrada; -0,06% do NAV
- Short MOTV3.SA (intradiário): -10,40% desde a entrada; -0,07% do NAV
- Short VIVT3.SA (intradiário): +10,42% desde a entrada; +0,05% do NAV
- Short PAAS (intradiário): -3,13% desde a entrada; -0,02% do NAV
- Short VBBR3.SA (intradiário): -8,81% desde a entrada; -0,05% do NAV
- Short BRSR6.SA (intradiário): -26,05% desde a entrada; -0,17% do NAV
- Short DLO (intradiário): -6,87% desde a entrada; -0,03% do NAV
- Short GLOB (intradiário): +1,13% desde a entrada; +0,01% do NAV
- Short NEXA (intradiário): -8,21% desde a entrada; -0,04% do NAV
- Short SMFT3.SA (intradiário): +7,12% desde a entrada; +0,03% do NAV
- Short DIRR3.SA (intradiário): -14,60% desde a entrada; -0,06% do NAV
- Short CMIG4.SA (intradiário): -9,89% desde a entrada; -0,04% do NAV
- Short FMX (intradiário): -4,29% desde a entrada; -0,01% do NAV
- Short PAM (intradiário): -9,72% desde a entrada; -0,03% do NAV
- Short RAIL3.SA (intradiário): -15,34% desde a entrada; -0,05% do NAV
- Short TGS (intradiário): +11,24% desde a entrada; +0,02% do NAV
- Short LREN3.SA (intradiário): -13,60% desde a entrada; -0,04% do NAV

## Alertas do registro de fechamento

- Preço ausente no pregão (linha não negociou; posição não reprecificada, valor mantido): ALPA4.SA, ALUP11.SA, ABEV3.SA, AURE3.SA, AXIA3.SA, BRSR6.SA, BBAS3.SA, BBSE3.SA (+43).
- Retornos fatoriais do dia estimados por regressão cross-section com as exposições da sessão anterior. Macro observado descontado antes da regressão estrutural.
- Exposição líquida +1,47% fora do limite ±1,00% (net neutral).
- Short DIRR3.SA (BR_DIRECIONAL) com risco de squeeze HIGH (era MEDIUM na decisão): reavaliar/reduzir.
- Limitação de dados: Viés de sobrevivência: o universo foi definido na data de criação (não é point-in-time); emissores deslistados antes dessa data não aparecem no histórico.
- Limitação de dados: Fundamentos (Yahoo Ticker.info) são retrato atual, NÃO point-in-time; múltiplos podem misturar moedas/classes — ver coluna fundamentals_quality.
- Limitação de dados: Adj Close do Yahoo é ajustado retroativamente por proventos/desdobramentos e muda a cada novo evento; o hash é por snapshot.
- Limitação de dados: Câmbio do Yahoo (=X) usa barras diárias carimbadas em Europe/London, normalizadas para a data do pregão; não é fixing oficial (PTAX/FIX/TRM).
- Limitação de dados: Short interest de ADRs refere-se ao float do ADS (não ao float total da companhia) e é publicado pela FINRA com defasagem (liquidação + 7 dias úteis).
- Limitação de dados: Saldo de aluguel B3 (BTC) inclui arbitragem/ETF/hedge (limite superior do short); taxas sem contratos no dia são a última taxa calculada (rate_stale).
- Limitação de dados: Notícias (Google News RSS) são conteúdo NÃO confiável: usadas apenas como dado citado.
- Limitação de dados: Notícias indisponíveis para 10 emissores.
- Limitação de dados: Volume zero com preço válido tratado como AUSENTE (NaN + volume_suspeito): 4547 observações em 108 linhas; maiores: EISA.SN (635), AMXB.MX (625), SGML (362), PCAR3.SA (252), GRUPOSURA.CL (186), GRUPOARGOS.CL (165), CIBEST.CL (159), ERO (156).
- Limitação de dados: Retornos diários > 35% em módulo (revisar eventos corporativos): BBAR (2), BMA (2), BMA.BA (1), CAAP (2), CEPU (2), CIBEST.CL (2), COLBUN.SN (1), CRESY (1), DLO (1), GGAL (2), GGAL.BA (1), GRUPOARGOS.CL (1), GRUPOSURA.CL (1), GTE (3), HAPV3.SA (1), IRS (1), JBSS32.SA (1), LOMA (1), LTM.SN (15), NAT…
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio mediano -3.7% (último -1.8%; referência +0.0%; tolerância 3%).
- Limitação de dados: Argentina: CCL implícito nas paridades ADR ≈ +5.9% vs câmbio oficial (ARS=X); preços locais em ARS embutem o CCL.
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (182): ANDINA-B.SN@2026-12-14 (1.0460), BCI.SN@2026-12-14 (1.0203), BSANTANDER.SN@2026-12-14 (1.0121), CENCOMALLS.SN@2026-12-14 (1.0023), CENCOSUD.SN@2026-12-14 (1.0226), CHILE.SN@2026-12-14 (1.0079), CMPC.SN@2026-12-14 (1.0058), COL…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 681.
- Limitação de dados: Benchmarks sem barra no pregão: BOVA11.SA, ^BVSP, ^MERV.
- Limitação de dados: Aluguel B3 sem publicação nova entre 2026-12-24 e 2026-12-24 (BDI publica em D+1).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- P&L intradiário contra o fechamento de 2026-12-24 (há pregões sem fechamento registrado no meio).
- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
