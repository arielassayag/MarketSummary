# Risco — CDP — Cabra da Peste — 2026-12-15 16:04 (Brasília)

> Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-11 (semana vigente 2026-11-27; hash `565d80be8f17`)
- Decisão da semana 2026-12-04 gravada, a executar no fechamento: vol ex-ante 3,36%, beta -0,002, gross 92,26%, net +1,00%, 46 longs / 52 shorts

## Ações recomendadas (determinísticas)

- revisar: Último registro diário é de 2026-12-11; o pregão de 2026-12-14 não foi fechado
- revisar: ISAE4.SA: variação do fechamento -0.9% difere da do fechamento ajustado +0.3% — possível grupamento, desdobramento ou provento.

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `registro_defasado` | Último registro diário é de 2026-12-11; o pregão de 2026-12-14 não foi fechado | rodar o fechamento diário pendente (skill diario) |
| SOFT | `possivel_evento_societario:ISAE4.SA` | ISAE4.SA: variação do fechamento -0.9% difere da do fechamento ajustado +0.3% — possível grupamento, desdobramento ou provento. | conferir o evento societário antes do próximo rebalanceamento |

## NAV e drawdown (último fechamento)

- NAV: USD 992,1 mil (pico USD 1,01 mm)
- Retorno do dia: +0,08%; acumulado: -0,79%
- Drawdown: -1,74% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,32% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: +0,001 (limite ±0,050)
- Net: +0,39% (limite ±1,00%); gross 86,03%; long 43,21%; short -42,82%; 45 longs / 47 shorts
- VaR 99% 1d: 0,49% (limite 1,00%); ES 99% 1d: 0,62% (limite 1,25%)
- Vol realizada 21d: 4,40%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 96,16%; realizada em 63 pregões: 86,15%; sem modelo (1 − R² ajustado): 93,62% (desvio de amostragem sob a nula 12,36%)
- Meta 90,00%; piso 85,00%; registros na janela: 46

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD +3.874 (+0,39% do NAV)
- NAV estimado: USD 996,0 mil; drawdown estimado: -1,35% — estágio normal
- Net/gross estimados: +0,77% / 84,85%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| PAGS | LONG | -5,63% | -5,63% | USD -1.361 | -0,14% |
| LILAK | SHORT | -4,29% | -4,29% | USD +1.160 | +0,12% |
| AUGO | SHORT | -5,50% | -5,50% | USD +1.013 | +0,10% |
| SUZB3.SA | LONG | -4,27% | -4,41% | USD -809 | -0,08% |
| CX | SHORT | -4,51% | -4,51% | USD +741 | +0,07% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +20,25% desde a entrada; +0,46% do NAV
- Short PAX (fechamento): -6,32% desde a entrada; -0,15% do NAV
- Short AURE3.SA (fechamento): -10,97% desde a entrada; -0,25% do NAV
- Short FLRY3.SA (fechamento): -6,74% desde a entrada; -0,15% do NAV
- Short AUGO (fechamento): -9,51% desde a entrada; -0,19% do NAV
- Short CX (fechamento): -12,03% desde a entrada; -0,23% do NAV
- Short BBAS3.SA (fechamento): +1,32% desde a entrada; +0,02% do NAV
- Short ASR (fechamento): +9,78% desde a entrada; +0,12% do NAV
- Short EMBJ3.SA (fechamento): +10,87% desde a entrada; +0,13% do NAV
- Short TIMS3.SA (fechamento): +12,73% desde a entrada; +0,14% do NAV
- Short NU (fechamento): -13,32% desde a entrada; -0,17% do NAV
- Short BRAV3.SA (fechamento): -38,86% desde a entrada; -0,68% do NAV
- Short ARCO (fechamento): -17,82% desde a entrada; -0,23% do NAV
- Short BMA (fechamento): -8,20% desde a entrada; -0,09% do NAV
- Short BPAC11.SA (fechamento): -9,04% desde a entrada; -0,10% do NAV
- Short AGRO (fechamento): -23,28% desde a entrada; -0,31% do NAV
- Short LAR (fechamento): -33,01% desde a entrada; -0,49% do NAV
- Short BRAP4.SA (fechamento): -17,15% desde a entrada; -0,19% do NAV
- Short INTR (fechamento): -6,85% desde a entrada; -0,07% do NAV
- Short UGPA3.SA (fechamento): -20,93% desde a entrada; -0,23% do NAV
- Short SAPR11.SA (fechamento): -24,76% desde a entrada; -0,30% do NAV
- Short MELI (fechamento): -21,81% desde a entrada; -0,25% do NAV
- Short ENGI11.SA (fechamento): -24,11% desde a entrada; -0,27% do NAV
- Short VALE (fechamento): -10,16% desde a entrada; -0,09% do NAV
- Short BBDC4.SA (fechamento): -3,03% desde a entrada; -0,02% do NAV
- Short EQTL3.SA (fechamento): -31,35% desde a entrada; -0,34% do NAV
- Short BAP (fechamento): -3,14% desde a entrada; -0,02% do NAV
- Short ALPA4.SA (fechamento): -36,42% desde a entrada; -0,41% do NAV
- Short PASS3.SA (fechamento): -7,51% desde a entrada; -0,06% do NAV
- Short RDOR3.SA (fechamento): -18,66% desde a entrada; -0,16% do NAV
- Short BCH (fechamento): -6,02% desde a entrada; -0,04% do NAV
- Short PAC (fechamento): -0,97% desde a entrada; -0,01% do NAV
- Short ENEV3.SA (fechamento): -7,25% desde a entrada; -0,05% do NAV
- Short MOTV3.SA (fechamento): -10,62% desde a entrada; -0,07% do NAV
- Short VIVT3.SA (fechamento): +7,65% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (fechamento): -11,91% desde a entrada; -0,07% do NAV
- Short DLO (fechamento): -8,98% desde a entrada; -0,05% do NAV
- Short NEXA (fechamento): -7,03% desde a entrada; -0,03% do NAV
- Short AG (fechamento): -17,54% desde a entrada; -0,07% do NAV
- Short BRSR6.SA (fechamento): -35,87% desde a entrada; -0,19% do NAV
- Short CMIG4.SA (fechamento): -9,73% desde a entrada; -0,04% do NAV
- Short FMX (fechamento): -6,01% desde a entrada; -0,02% do NAV
- Short DIRR3.SA (fechamento): -15,38% desde a entrada; -0,06% do NAV
- Short RAIL3.SA (fechamento): -17,55% desde a entrada; -0,05% do NAV
- Short PAM (fechamento): -20,54% desde a entrada; -0,06% do NAV
- Short LREN3.SA (fechamento): -11,78% desde a entrada; -0,03% do NAV
- Short TGS (fechamento): -0,98% desde a entrada; 0,00% do NAV
- Short LILAK (intradiário): +15,09% desde a entrada; +0,34% do NAV
- Short PAX (intradiário): -8,26% desde a entrada; -0,19% do NAV
- Short AURE3.SA (intradiário): -9,67% desde a entrada; -0,22% do NAV
- Short FLRY3.SA (intradiário): -7,75% desde a entrada; -0,17% do NAV
- Short AUGO (intradiário): -14,48% desde a entrada; -0,29% do NAV
- Short CX (intradiário): -16,00% desde a entrada; -0,30% do NAV
- Short BBAS3.SA (intradiário): -0,60% desde a entrada; -0,01% do NAV
- Short ASR (intradiário): +9,75% desde a entrada; +0,12% do NAV
- Short EMBJ3.SA (intradiário): +9,98% desde a entrada; +0,12% do NAV
- Short TIMS3.SA (intradiário): +12,41% desde a entrada; +0,14% do NAV
- Short NU (intradiário): -13,02% desde a entrada; -0,16% do NAV
- Short BRAV3.SA (intradiário): -42,53% desde a entrada; -0,74% do NAV
- Short ARCO (intradiário): -18,77% desde a entrada; -0,24% do NAV
- Short BMA (intradiário): -6,28% desde a entrada; -0,07% do NAV
- Short BPAC11.SA (intradiário): -11,28% desde a entrada; -0,13% do NAV
- Short AGRO (intradiário): -18,82% desde a entrada; -0,25% do NAV
- Short LAR (intradiário): -34,71% desde a entrada; -0,52% do NAV
- Short BRAP4.SA (intradiário): -20,57% desde a entrada; -0,23% do NAV
- Short INTR (intradiário): -8,93% desde a entrada; -0,09% do NAV
- Short UGPA3.SA (intradiário): -21,69% desde a entrada; -0,24% do NAV
- Short SAPR11.SA (intradiário): -22,03% desde a entrada; -0,26% do NAV
- Short MELI (intradiário): -24,12% desde a entrada; -0,27% do NAV
- Short ENGI11.SA (intradiário): -23,39% desde a entrada; -0,26% do NAV
- Short VALE (intradiário): -14,57% desde a entrada; -0,13% do NAV
- Short BBDC4.SA (intradiário): -4,58% desde a entrada; -0,04% do NAV
- Short EQTL3.SA (intradiário): -31,23% desde a entrada; -0,34% do NAV
- Short BAP (intradiário): -4,98% desde a entrada; -0,04% do NAV
- Short ALPA4.SA (intradiário): -38,02% desde a entrada; -0,43% do NAV
- Short PASS3.SA (intradiário): -5,53% desde a entrada; -0,04% do NAV
- Short RDOR3.SA (intradiário): -18,96% desde a entrada; -0,16% do NAV
- Short BCH (intradiário): -5,21% desde a entrada; -0,04% do NAV
- Short PAC (intradiário): +0,18% desde a entrada; 0,00% do NAV
- Short ENEV3.SA (intradiário): -7,08% desde a entrada; -0,05% do NAV
- Short MOTV3.SA (intradiário): -12,48% desde a entrada; -0,08% do NAV
- Short VIVT3.SA (intradiário): +7,92% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (intradiário): -14,38% desde a entrada; -0,08% do NAV
- Short DLO (intradiário): -11,25% desde a entrada; -0,06% do NAV
- Short NEXA (intradiário): -14,23% desde a entrada; -0,07% do NAV
- Short AG (intradiário): -19,16% desde a entrada; -0,08% do NAV
- Short BRSR6.SA (intradiário): -40,11% desde a entrada; -0,21% do NAV
- Short CMIG4.SA (intradiário): -7,83% desde a entrada; -0,03% do NAV
- Short FMX (intradiário): -4,34% desde a entrada; -0,01% do NAV
- Short DIRR3.SA (intradiário): -15,18% desde a entrada; -0,06% do NAV
- Short RAIL3.SA (intradiário): -18,19% desde a entrada; -0,06% do NAV
- Short PAM (intradiário): -15,19% desde a entrada; -0,05% do NAV
- Short LREN3.SA (intradiário): -11,18% desde a entrada; -0,03% do NAV
- Short TGS (intradiário): +2,76% desde a entrada; +0,01% do NAV

## Alertas do registro de fechamento

- Retornos fatoriais do dia estimados por regressão cross-section com as exposições da sessão anterior. Macro observado descontado antes da regressão estrutural.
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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (150): AC.MX@2026-12-01 (1.0019), ALPEKA.MX@2026-12-01 (0.9993), ALSEA.MX@2026-12-01 (1.0029), AMXB.MX@2026-12-01 (1.0008), ASURB.MX@2026-12-01 (1.0002), BAK@2026-12-01 (1.0004), BBAJIOO.MX@2026-12-01 (1.0023), BIMBOA.MX@2026-12-01 (…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 623.
- Limitação de dados: Barras tardias (datas anteriores não gravadas) NÃO aplicadas: 6.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: LTM vs LTM.SN desvio +8.3% no pregão (mediana -0.5%; tolerância 3%).
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio -2.0% no pregão (mediana -6.1%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- P&L intradiário contra o fechamento de 2026-12-11 (há pregões sem fechamento registrado no meio).
- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
