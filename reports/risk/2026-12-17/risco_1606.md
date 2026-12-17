# Risco — CDP — Cabra da Peste — 2026-12-17 16:06 (Brasília)

> DADOS SIMULADOS de posições, execução e resultados — Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-16 (semana vigente 2026-11-27; hash `deb1665f7278`)

## Ações recomendadas (determinísticas)

- revisar: Exposição líquida +1,14% fora do limite ±1,00% (net neutral)

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `net_fora_do_limite` | Exposição líquida +1,14% fora do limite ±1,00% (net neutral) | reequilibrar no próximo rebalanceamento |

## NAV e drawdown (último fechamento)

- NAV: USD 1,00 mm (pico USD 1,01 mm)
- Retorno do dia: +0,23%; acumulado: +0,02%
- Drawdown: -0,93% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,31% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: +0,008 (limite ±0,050)
- Net: +1,14% (limite ±1,00%); gross 85,02%; long 43,08%; short -41,94%; 45 longs / 47 shorts
- VaR 99% 1d: 0,48% (limite 1,00%); ES 99% 1d: 0,61% (limite 1,25%)
- Vol realizada 21d: 4,39%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 94,73%; realizada em 63 pregões: 86,68%; sem modelo (1 − R² ajustado): 85,60% (desvio de amostragem sob a nula 11,44%)
- Meta 90,00%; piso 85,00%; registros na janela: 49

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD -362 (-0,04% do NAV)
- NAV estimado: USD 999,9 mil; drawdown estimado: -0,97% — estágio normal
- Net/gross estimados: +1,10% / 86,97%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| TEND3.SA | LONG | +5,48% | +7,11% | USD +1.151 | +0,12% |
| PBR | LONG | +4,79% | +4,79% | USD +941 | +0,09% |
| PAX | SHORT | +3,77% | +3,77% | USD -794 | -0,08% |
| AXIA3.SA | LONG | +1,25% | +2,81% | USD +652 | +0,07% |
| BBSE3.SA | LONG | +1,33% | +2,90% | USD +601 | +0,06% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +14,79% desde a entrada; +0,33% do NAV
- Short PAX (fechamento): -7,79% desde a entrada; -0,18% do NAV
- Short AURE3.SA (fechamento): -8,75% desde a entrada; -0,20% do NAV
- Short FLRY3.SA (fechamento): -6,65% desde a entrada; -0,14% do NAV
- Short AUGO (fechamento): -15,70% desde a entrada; -0,32% do NAV
- Short CX (fechamento): -18,56% desde a entrada; -0,35% do NAV
- Short BBAS3.SA (fechamento): +1,39% desde a entrada; +0,02% do NAV
- Short EMBJ3.SA (fechamento): +9,78% desde a entrada; +0,11% do NAV
- Short ASR (fechamento): +6,02% desde a entrada; +0,07% do NAV
- Short TIMS3.SA (fechamento): +11,05% desde a entrada; +0,12% do NAV
- Short BMA (fechamento): -3,12% desde a entrada; -0,03% do NAV
- Short NU (fechamento): -15,38% desde a entrada; -0,19% do NAV
- Short BRAV3.SA (fechamento): -40,27% desde a entrada; -0,70% do NAV
- Short LAR (fechamento): -29,81% desde a entrada; -0,44% do NAV
- Short AGRO (fechamento): -20,05% desde a entrada; -0,26% do NAV
- Short ARCO (fechamento): -20,98% desde a entrada; -0,26% do NAV
- Short BPAC11.SA (fechamento): -10,40% desde a entrada; -0,12% do NAV
- Short SAPR11.SA (fechamento): -21,60% desde a entrada; -0,26% do NAV
- Short UGPA3.SA (fechamento): -20,16% desde a entrada; -0,22% do NAV
- Short BRAP4.SA (fechamento): -21,57% desde a entrada; -0,24% do NAV
- Short INTR (fechamento): -10,81% desde a entrada; -0,11% do NAV
- Short ENGI11.SA (fechamento): -23,19% desde a entrada; -0,26% do NAV
- Short MELI (fechamento): -23,85% desde a entrada; -0,27% do NAV
- Short BBDC4.SA (fechamento): -2,75% desde a entrada; -0,02% do NAV
- Short VALE (fechamento): -15,86% desde a entrada; -0,14% do NAV
- Short EQTL3.SA (fechamento): -30,82% desde a entrada; -0,33% do NAV
- Short ALPA4.SA (fechamento): -37,13% desde a entrada; -0,42% do NAV
- Short PASS3.SA (fechamento): -7,17% desde a entrada; -0,05% do NAV
- Short BAP (fechamento): -6,91% desde a entrada; -0,05% do NAV
- Short RDOR3.SA (fechamento): -18,57% desde a entrada; -0,15% do NAV
- Short BCH (fechamento): -4,82% desde a entrada; -0,03% do NAV
- Short ENEV3.SA (fechamento): -7,86% desde a entrada; -0,05% do NAV
- Short PAC (fechamento): -1,91% desde a entrada; -0,01% do NAV
- Short MOTV3.SA (fechamento): -14,00% desde a entrada; -0,09% do NAV
- Short VIVT3.SA (fechamento): +7,77% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (fechamento): -12,34% desde a entrada; -0,07% do NAV
- Short DLO (fechamento): -7,89% desde a entrada; -0,04% do NAV
- Short NEXA (fechamento): -13,87% desde a entrada; -0,06% do NAV
- Short CMIG4.SA (fechamento): -8,24% desde a entrada; -0,03% do NAV
- Short DIRR3.SA (fechamento): -12,96% desde a entrada; -0,05% do NAV
- Short FMX (fechamento): -4,43% desde a entrada; -0,02% do NAV
- Short BRSR6.SA (fechamento): -37,91% desde a entrada; -0,20% do NAV
- Short AG (fechamento): -29,05% desde a entrada; -0,12% do NAV
- Short RAIL3.SA (fechamento): -17,60% desde a entrada; -0,05% do NAV
- Short PAM (fechamento): -17,12% desde a entrada; -0,05% do NAV
- Short LREN3.SA (fechamento): -10,37% desde a entrada; -0,03% do NAV
- Short TGS (fechamento): +1,21% desde a entrada; 0,00% do NAV
- Short LILAK (intradiário): +17,46% desde a entrada; +0,39% do NAV
- Short PAX (intradiário): -4,32% desde a entrada; -0,10% do NAV
- Short AURE3.SA (intradiário): -9,74% desde a entrada; -0,23% do NAV
- Short FLRY3.SA (intradiário): -5,39% desde a entrada; -0,12% do NAV
- Short AUGO (intradiário): -13,85% desde a entrada; -0,28% do NAV
- Short CX (intradiário): -17,96% desde a entrada; -0,34% do NAV
- Short BBAS3.SA (intradiário): +1,66% desde a entrada; +0,02% do NAV
- Short EMBJ3.SA (intradiário): +8,73% desde a entrada; +0,10% do NAV
- Short ASR (intradiário): +6,48% desde a entrada; +0,08% do NAV
- Short TIMS3.SA (intradiário): +12,21% desde a entrada; +0,14% do NAV
- Short BMA (intradiário): +0,17% desde a entrada; 0,00% do NAV
- Short NU (intradiário): -12,40% desde a entrada; -0,15% do NAV
- Short BRAV3.SA (intradiário): -40,61% desde a entrada; -0,72% do NAV
- Short LAR (intradiário): -26,11% desde a entrada; -0,39% do NAV
- Short AGRO (intradiário): -18,38% desde a entrada; -0,24% do NAV
- Short ARCO (intradiário): -18,83% desde a entrada; -0,24% do NAV
- Short BPAC11.SA (intradiário): -9,52% desde a entrada; -0,11% do NAV
- Short SAPR11.SA (intradiário): -22,24% desde a entrada; -0,27% do NAV
- Short UGPA3.SA (intradiário): -17,68% desde a entrada; -0,20% do NAV
- Short BRAP4.SA (intradiário): -21,46% desde a entrada; -0,24% do NAV
- Short INTR (intradiário): -5,34% desde a entrada; -0,05% do NAV
- Short ENGI11.SA (intradiário): -22,74% desde a entrada; -0,26% do NAV
- Short MELI (intradiário): -22,43% desde a entrada; -0,25% do NAV
- Short BBDC4.SA (intradiário): +0,21% desde a entrada; 0,00% do NAV
- Short VALE (intradiário): -13,86% desde a entrada; -0,13% do NAV
- Short EQTL3.SA (intradiário): -30,48% desde a entrada; -0,34% do NAV
- Short ALPA4.SA (intradiário): -36,78% desde a entrada; -0,42% do NAV
- Short PASS3.SA (intradiário): -8,06% desde a entrada; -0,06% do NAV
- Short BAP (intradiário): -5,53% desde a entrada; -0,04% do NAV
- Short RDOR3.SA (intradiário): -18,82% desde a entrada; -0,16% do NAV
- Short BCH (intradiário): -4,02% desde a entrada; -0,03% do NAV
- Short ENEV3.SA (intradiário): -7,73% desde a entrada; -0,05% do NAV
- Short PAC (intradiário): -2,45% desde a entrada; -0,02% do NAV
- Short MOTV3.SA (intradiário): -13,15% desde a entrada; -0,09% do NAV
- Short VIVT3.SA (intradiário): +7,92% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (intradiário): -10,41% desde a entrada; -0,06% do NAV
- Short DLO (intradiário): -5,30% desde a entrada; -0,03% do NAV
- Short NEXA (intradiário): -10,22% desde a entrada; -0,05% do NAV
- Short CMIG4.SA (intradiário): -7,83% desde a entrada; -0,03% do NAV
- Short DIRR3.SA (intradiário): -7,83% desde a entrada; -0,03% do NAV
- Short FMX (intradiário): -4,58% desde a entrada; -0,02% do NAV
- Short BRSR6.SA (intradiário): -37,53% desde a entrada; -0,20% do NAV
- Short AG (intradiário): -24,14% desde a entrada; -0,10% do NAV
- Short RAIL3.SA (intradiário): -16,79% desde a entrada; -0,05% do NAV
- Short PAM (intradiário): -13,09% desde a entrada; -0,04% do NAV
- Short LREN3.SA (intradiário): -11,08% desde a entrada; -0,03% do NAV
- Short TGS (intradiário): +6,53% desde a entrada; +0,01% do NAV

## Alertas do registro de fechamento

- Retornos fatoriais do dia estimados por regressão cross-section com as exposições da sessão anterior. Macro observado descontado antes da regressão estrutural.
- Exposição líquida +1,14% fora do limite ±1,00% (net neutral).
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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (88): ANDINA-B.SN@2026-12-09 (0.9776), BCI.SN@2026-12-09 (1.0315), BSANTANDER.SN@2026-12-09 (1.0093), CENCOMALLS.SN@2026-12-09 (1.0069), CENCOSUD.SN@2026-12-09 (1.0235), CHILE.SN@2026-12-09 (1.0232), CMPC.SN@2026-12-09 (0.9819), COLB…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 191.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: BAK vs BRKM5.SA desvio -8.5% no pregão (mediana +0.7%; tolerância 3%).
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio +6.7% no pregão (mediana -6.1%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
