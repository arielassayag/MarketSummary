# Risco — CDP — Cabra da Peste — 2026-12-18 13:33 (Brasília)

> DADOS SIMULADOS de posições, execução e resultados — Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-17 (semana vigente 2026-11-27; hash `215e8173daf2`)
- Decisão da semana 2026-12-18 gravada, a executar no fechamento: vol ex-ante 3,27%, beta -0,005, gross 86,54%, net +1,00%, 46 longs / 51 shorts

## Ações recomendadas (determinísticas)

- revisar: PSSA3.SA: variação do fechamento +0.0% difere da do fechamento ajustado +1.4% — possível grupamento, desdobramento ou provento.
- revisar: Exposição líquida +1,08% fora do limite ±1,00% (net neutral)

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `possivel_evento_societario:PSSA3.SA` | PSSA3.SA: variação do fechamento +0.0% difere da do fechamento ajustado +1.4% — possível grupamento, desdobramento ou provento. | conferir o evento societário antes do próximo rebalanceamento |
| SOFT | `net_fora_do_limite` | Exposição líquida +1,08% fora do limite ±1,00% (net neutral) | reequilibrar no próximo rebalanceamento |

## NAV e drawdown (último fechamento)

- NAV: USD 999,8 mil (pico USD 1,01 mm)
- Retorno do dia: -0,04%; acumulado: -0,02%
- Drawdown: -0,98% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,40% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: +0,008 (limite ±0,050)
- Net: +1,08% (limite ±1,00%); gross 86,99%; long 44,04%; short -42,95%; 45 longs / 47 shorts
- VaR 99% 1d: 0,50% (limite 1,00%); ES 99% 1d: 0,63% (limite 1,25%)
- Vol realizada 21d: 4,24%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 93,55%; realizada em 63 pregões: 86,65%; sem modelo (1 − R² ajustado): 86,11% (desvio de amostragem sob a nula 11,17%)
- Meta 90,00%; piso 85,00%; registros na janela: 50

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD +100 (+0,01% do NAV)
- NAV estimado: USD 999,9 mil; drawdown estimado: -0,97% — estágio normal
- Net/gross estimados: +1,09% / 87,06%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| TEND3.SA | LONG | -5,98% | -5,97% | USD -1.020 | -0,10% |
| TEO | LONG | +2,48% | +2,48% | USD +410 | +0,04% |
| SUZB3.SA | LONG | +2,23% | +2,24% | USD +391 | +0,04% |
| PAGS | LONG | -1,52% | -1,52% | USD -372 | -0,04% |
| PINE4.SA | LONG | +2,81% | +2,83% | USD +355 | +0,04% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +19,66% desde a entrada; +0,44% do NAV
- Short PAX (fechamento): -4,84% desde a entrada; -0,11% do NAV
- Short AURE3.SA (fechamento): -9,21% desde a entrada; -0,21% do NAV
- Short FLRY3.SA (fechamento): -5,61% desde a entrada; -0,12% do NAV
- Short AUGO (fechamento): -14,25% desde a entrada; -0,29% do NAV
- Short CX (fechamento): -17,16% desde a entrada; -0,32% do NAV
- Short BBAS3.SA (fechamento): +0,46% desde a entrada; +0,01% do NAV
- Short EMBJ3.SA (fechamento): +8,83% desde a entrada; +0,10% do NAV
- Short ASR (fechamento): +6,55% desde a entrada; +0,08% do NAV
- Short TIMS3.SA (fechamento): +12,52% desde a entrada; +0,14% do NAV
- Short LAR (fechamento): -25,41% desde a entrada; -0,38% do NAV
- Short BMA (fechamento): -1,93% desde a entrada; -0,02% do NAV
- Short NU (fechamento): -13,19% desde a entrada; -0,16% do NAV
- Short AGRO (fechamento): -18,09% desde a entrada; -0,24% do NAV
- Short BRAV3.SA (fechamento): -40,67% desde a entrada; -0,72% do NAV
- Short ARCO (fechamento): -19,08% desde a entrada; -0,24% do NAV
- Short BPAC11.SA (fechamento): -9,91% desde a entrada; -0,11% do NAV
- Short UGPA3.SA (fechamento): -17,81% desde a entrada; -0,20% do NAV
- Short SAPR11.SA (fechamento): -21,97% desde a entrada; -0,27% do NAV
- Short INTR (fechamento): -6,85% desde a entrada; -0,07% do NAV
- Short BRAP4.SA (fechamento): -21,30% desde a entrada; -0,24% do NAV
- Short ENGI11.SA (fechamento): -22,64% desde a entrada; -0,26% do NAV
- Short MELI (fechamento): -22,40% desde a entrada; -0,25% do NAV
- Short BBDC4.SA (fechamento): -0,70% desde a entrada; -0,01% do NAV
- Short VALE (fechamento): -13,55% desde a entrada; -0,12% do NAV
- Short EQTL3.SA (fechamento): -30,60% desde a entrada; -0,34% do NAV
- Short ALPA4.SA (fechamento): -36,84% desde a entrada; -0,42% do NAV
- Short PASS3.SA (fechamento): -8,44% desde a entrada; -0,06% do NAV
- Short BAP (fechamento): -6,40% desde a entrada; -0,05% do NAV
- Short RDOR3.SA (fechamento): -18,80% desde a entrada; -0,16% do NAV
- Short BCH (fechamento): -4,44% desde a entrada; -0,03% do NAV
- Short ENEV3.SA (fechamento): -7,83% desde a entrada; -0,06% do NAV
- Short PAC (fechamento): -1,96% desde a entrada; -0,01% do NAV
- Short MOTV3.SA (fechamento): -11,97% desde a entrada; -0,08% do NAV
- Short VIVT3.SA (fechamento): +8,73% desde a entrada; +0,05% do NAV
- Short VBBR3.SA (fechamento): -10,28% desde a entrada; -0,06% do NAV
- Short DLO (fechamento): -4,53% desde a entrada; -0,02% do NAV
- Short NEXA (fechamento): -10,95% desde a entrada; -0,05% do NAV
- Short DIRR3.SA (fechamento): -7,35% desde a entrada; -0,03% do NAV
- Short CMIG4.SA (fechamento): -7,42% desde a entrada; -0,03% do NAV
- Short BRSR6.SA (fechamento): -38,28% desde a entrada; -0,20% do NAV
- Short FMX (fechamento): -4,14% desde a entrada; -0,01% do NAV
- Short AG (fechamento): -24,64% desde a entrada; -0,10% do NAV
- Short RAIL3.SA (fechamento): -15,98% desde a entrada; -0,05% do NAV
- Short PAM (fechamento): -13,14% desde a entrada; -0,04% do NAV
- Short LREN3.SA (fechamento): -11,88% desde a entrada; -0,03% do NAV
- Short TGS (fechamento): +7,01% desde a entrada; +0,02% do NAV
- Short LILAK (intradiário): +20,25% desde a entrada; +0,46% do NAV
- Short PAX (intradiário): -4,84% desde a entrada; -0,11% do NAV
- Short AURE3.SA (intradiário): -9,59% desde a entrada; -0,22% do NAV
- Short FLRY3.SA (intradiário): -4,78% desde a entrada; -0,10% do NAV
- Short AUGO (intradiário): -15,61% desde a entrada; -0,31% do NAV
- Short CX (intradiário): -16,70% desde a entrada; -0,31% do NAV
- Short BBAS3.SA (intradiário): -0,20% desde a entrada; 0,00% do NAV
- Short EMBJ3.SA (intradiário): +8,44% desde a entrada; +0,10% do NAV
- Short ASR (intradiário): +7,32% desde a entrada; +0,09% do NAV
- Short TIMS3.SA (intradiário): +12,83% desde a entrada; +0,14% do NAV
- Short LAR (intradiário): -27,21% desde a entrada; -0,40% do NAV
- Short BMA (intradiário): +1,06% desde a entrada; +0,01% do NAV
- Short NU (intradiário): -12,02% desde a entrada; -0,15% do NAV
- Short AGRO (intradiário): -17,55% desde a entrada; -0,23% do NAV
- Short BRAV3.SA (intradiário): -40,50% desde a entrada; -0,72% do NAV
- Short ARCO (intradiário): -18,13% desde a entrada; -0,23% do NAV
- Short BPAC11.SA (intradiário): -9,91% desde a entrada; -0,11% do NAV
- Short UGPA3.SA (intradiário): -18,39% desde a entrada; -0,21% do NAV
- Short SAPR11.SA (intradiário): -22,72% desde a entrada; -0,28% do NAV
- Short INTR (intradiário): -4,06% desde a entrada; -0,04% do NAV
- Short BRAP4.SA (intradiário): -21,99% desde a entrada; -0,25% do NAV
- Short ENGI11.SA (intradiário): -23,08% desde a entrada; -0,26% do NAV
- Short MELI (intradiário): -21,61% desde a entrada; -0,24% do NAV
- Short BBDC4.SA (intradiário): -0,14% desde a entrada; 0,00% do NAV
- Short VALE (intradiário): -14,44% desde a entrada; -0,13% do NAV
- Short EQTL3.SA (intradiário): -31,27% desde a entrada; -0,34% do NAV
- Short ALPA4.SA (intradiário): -36,78% desde a entrada; -0,42% do NAV
- Short PASS3.SA (intradiário): -10,97% desde a entrada; -0,08% do NAV
- Short BAP (intradiário): -5,34% desde a entrada; -0,04% do NAV
- Short RDOR3.SA (intradiário): -18,89% desde a entrada; -0,16% do NAV
- Short BCH (intradiário): -4,52% desde a entrada; -0,03% do NAV
- Short ENEV3.SA (intradiário): -8,65% desde a entrada; -0,06% do NAV
- Short PAC (intradiário): -1,15% desde a entrada; -0,01% do NAV
- Short MOTV3.SA (intradiário): -11,92% desde a entrada; -0,08% do NAV
- Short VIVT3.SA (intradiário): +8,91% desde a entrada; +0,05% do NAV
- Short VBBR3.SA (intradiário): -12,13% desde a entrada; -0,07% do NAV
- Short DLO (intradiário): -5,30% desde a entrada; -0,03% do NAV
- Short NEXA (intradiário): -9,67% desde a entrada; -0,04% do NAV
- Short DIRR3.SA (intradiário): -8,32% desde a entrada; -0,03% do NAV
- Short CMIG4.SA (intradiário): -7,75% desde a entrada; -0,03% do NAV
- Short BRSR6.SA (intradiário): -39,46% desde a entrada; -0,21% do NAV
- Short FMX (intradiário): -4,06% desde a entrada; -0,01% do NAV
- Short AG (intradiário): -23,39% desde a entrada; -0,10% do NAV
- Short RAIL3.SA (intradiário): -16,63% desde a entrada; -0,05% do NAV
- Short PAM (intradiário): -11,95% desde a entrada; -0,04% do NAV
- Short LREN3.SA (intradiário): -9,16% desde a entrada; -0,02% do NAV
- Short TGS (intradiário): +9,75% desde a entrada; +0,02% do NAV

## Alertas do registro de fechamento

- Retornos fatoriais do dia estimados por regressão cross-section com as exposições da sessão anterior. Macro observado descontado antes da regressão estrutural.
- Exposição líquida +1,08% fora do limite ±1,00% (net neutral).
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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (140): ANDINA-B.SN@2026-12-09 (0.9776), BCI.SN@2026-12-09 (1.0315), BSANTANDER.SN@2026-12-09 (1.0093), CENCOMALLS.SN@2026-12-09 (1.0069), CENCOSUD.SN@2026-12-09 (1.0235), CHILE.SN@2026-12-09 (1.0232), CMPC.SN@2026-12-09 (0.9819), COL…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 338.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: BAK vs BRKM5.SA desvio -6.9% no pregão (mediana +0.7%; tolerância 3%).
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio +5.5% no pregão (mediana -6.1%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
