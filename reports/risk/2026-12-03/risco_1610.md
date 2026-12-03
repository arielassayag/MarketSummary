# Risco — CDP — Cabra da Peste — 2026-12-03 16:10 (Brasília)

> Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-02 (semana vigente 2026-11-27; hash `318404b6846a`)

## Ações recomendadas (determinísticas)

- revisar: Shorts com risco de squeeze HIGH: 1 no último fechamento

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `squeeze_high` | Shorts com risco de squeeze HIGH: 1 no último fechamento | reavaliar/reduzir no próximo rebalanceamento |
| INFO | `idio_realizada_63d_abaixo_do_piso` | Fatia idiossincrática realizada (63 pregões) 83,9% abaixo do piso 85% | acompanhar: medida realizada com amostra curta; a decisão usa o modelo ex-ante |

## NAV e drawdown (último fechamento)

- NAV: USD 989,9 mil (pico USD 1,01 mm)
- Retorno do dia: -0,31%; acumulado: -1,01%
- Drawdown: -1,95% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,60% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: +0,002 (limite ±0,050)
- Net: +0,27% (limite ±1,00%); gross 92,22%; long 46,25%; short -45,97%; 45 longs / 47 shorts
- VaR 99% 1d: 0,53% (limite 1,00%); ES 99% 1d: 0,66% (limite 1,25%)
- Vol realizada 21d: 3,89%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 96,17%; realizada em 63 pregões: 83,92%; sem modelo (1 − R² ajustado): n/d
- Meta 90,00%; piso 85,00%; registros na janela: 39

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD -1.417 (-0,14% do NAV)
- NAV estimado: USD 988,5 mil; drawdown estimado: -2,09% — estágio normal
- Net/gross estimados: +0,13% / 90,65%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| PAGS | LONG | -3,85% | -3,85% | USD -1.001 | -0,10% |
| TEO | LONG | -5,64% | -5,64% | USD -909 | -0,09% |
| PINE4.SA | LONG | -5,06% | -6,03% | USD -840 | -0,08% |
| TIGO | LONG | -4,22% | -4,22% | USD -757 | -0,08% |
| AUGO | SHORT | +4,11% | +4,11% | USD -744 | -0,08% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 1
- Short LILAK (fechamento): +17,76% desde a entrada; +0,40% do NAV
- Short PAX (fechamento): +3,26% desde a entrada; +0,08% do NAV
- Short FLRY3.SA (fechamento): +2,92% desde a entrada; +0,07% do NAV
- Short AURE3.SA (fechamento): -6,22% desde a entrada; -0,15% do NAV
- Short AUGO (fechamento): -11,29% desde a entrada; -0,23% do NAV
- Short CX (fechamento): -3,36% desde a entrada; -0,06% do NAV
- Short BBAS3.SA (fechamento): +8,08% desde a entrada; +0,12% do NAV
- Short ASR (fechamento): +16,99% desde a entrada; +0,20% do NAV
- Short BRAV3.SA (fechamento): -26,27% desde a entrada; -0,48% do NAV
- Short TIMS3.SA (fechamento): +15,03% desde a entrada; +0,17% do NAV
- Short EMBJ3.SA (fechamento): +8,30% desde a entrada; +0,10% do NAV
- Short ARCO (fechamento): -8,07% desde a entrada; -0,10% do NAV
- Short LAR (fechamento): -24,61% desde a entrada; -0,37% do NAV
- Short BPAC11.SA (fechamento): -2,11% desde a entrada; -0,02% do NAV
- Short NU (fechamento): -14,15% desde a entrada; -0,18% do NAV
- Short AGRO (fechamento): -19,07% desde a entrada; -0,25% do NAV
- Short INTR (fechamento): +4,09% desde a entrada; +0,04% do NAV
- Short BRAP4.SA (fechamento): -13,68% desde a entrada; -0,16% do NAV
- Short SAPR11.SA (fechamento): -19,78% desde a entrada; -0,25% do NAV
- Short ENGI11.SA (fechamento): -16,53% desde a entrada; -0,19% do NAV
- Short BMA (fechamento): -14,32% desde a entrada; -0,16% do NAV
- Short UGPA3.SA (fechamento): -20,59% desde a entrada; -0,24% do NAV
- Short MELI (fechamento): -18,17% desde a entrada; -0,21% do NAV
- Short BBDC4.SA (fechamento): +5,07% desde a entrada; +0,04% do NAV
- Short ALPA4.SA (fechamento): -27,39% desde a entrada; -0,32% do NAV
- Short EQTL3.SA (fechamento): -25,81% desde a entrada; -0,29% do NAV
- Short VALE (fechamento): -9,09% desde a entrada; -0,08% do NAV
- Short PASS3.SA (fechamento): +4,05% desde a entrada; +0,03% do NAV
- Short RDOR3.SA (fechamento): -12,66% desde a entrada; -0,11% do NAV
- Short BAP (fechamento): -3,46% desde a entrada; -0,03% do NAV
- Short ENEV3.SA (fechamento): -1,02% desde a entrada; -0,01% do NAV
- Short PAC (fechamento): +5,04% desde a entrada; +0,03% do NAV
- Short BCH (fechamento): -4,87% desde a entrada; -0,03% do NAV
- Short MOTV3.SA (fechamento): -4,89% desde a entrada; -0,03% do NAV
- Short VIVT3.SA (fechamento): +8,51% desde a entrada; +0,05% do NAV
- Short VBBR3.SA (fechamento): -12,45% desde a entrada; -0,07% do NAV
- Short NEXA (fechamento): +1,92% desde a entrada; +0,01% do NAV
- Short DLO (fechamento): -10,66% desde a entrada; -0,05% do NAV
- Short BRSR6.SA (fechamento): -30,66% desde a entrada; -0,17% do NAV
- Short DIRR3.SA (fechamento): -7,16% desde a entrada; -0,03% do NAV
- Short CMIG4.SA (fechamento): -7,42% desde a entrada; -0,03% do NAV
- Short AG (fechamento): -16,59% desde a entrada; -0,07% do NAV
- Short FMX (fechamento): -0,61% desde a entrada; 0,00% do NAV
- Short RAIL3.SA (fechamento): -6,62% desde a entrada; -0,02% do NAV
- Short LREN3.SA (fechamento): -4,93% desde a entrada; -0,01% do NAV
- Short PAM (fechamento): -20,29% desde a entrada; -0,06% do NAV
- Short TGS (fechamento): -3,99% desde a entrada; -0,01% do NAV
- Short LILAK (intradiário): +15,38% desde a entrada; +0,35% do NAV
- Short PAX (intradiário): +2,32% desde a entrada; +0,05% do NAV
- Short FLRY3.SA (intradiário): +1,91% desde a entrada; +0,04% do NAV
- Short AURE3.SA (intradiário): -6,06% desde a entrada; -0,14% do NAV
- Short AUGO (intradiário): -7,64% desde a entrada; -0,16% do NAV
- Short CX (intradiário): -3,54% desde a entrada; -0,07% do NAV
- Short BBAS3.SA (intradiário): +5,23% desde a entrada; +0,08% do NAV
- Short ASR (intradiário): +14,08% desde a entrada; +0,17% do NAV
- Short BRAV3.SA (intradiário): -29,66% desde a entrada; -0,53% do NAV
- Short TIMS3.SA (intradiário): +16,13% desde a entrada; +0,18% do NAV
- Short EMBJ3.SA (intradiário): +8,43% desde a entrada; +0,10% do NAV
- Short ARCO (intradiário): -10,79% desde a entrada; -0,14% do NAV
- Short LAR (intradiário): -22,81% desde a entrada; -0,34% do NAV
- Short BPAC11.SA (intradiário): -3,20% desde a entrada; -0,04% do NAV
- Short NU (intradiário): -16,76% desde a entrada; -0,21% do NAV
- Short AGRO (intradiário): -20,34% desde a entrada; -0,27% do NAV
- Short INTR (intradiário): -1,73% desde a entrada; -0,02% do NAV
- Short BRAP4.SA (intradiário): -13,83% desde a entrada; -0,16% do NAV
- Short SAPR11.SA (intradiário): -19,94% desde a entrada; -0,25% do NAV
- Short ENGI11.SA (intradiário): -17,95% desde a entrada; -0,21% do NAV
- Short BMA (intradiário): -16,32% desde a entrada; -0,18% do NAV
- Short UGPA3.SA (intradiário): -22,31% desde a entrada; -0,26% do NAV
- Short MELI (intradiário): -20,02% desde a entrada; -0,23% do NAV
- Short BBDC4.SA (intradiário): +2,89% desde a entrada; +0,02% do NAV
- Short ALPA4.SA (intradiário): -29,46% desde a entrada; -0,34% do NAV
- Short EQTL3.SA (intradiário): -26,56% desde a entrada; -0,30% do NAV
- Short VALE (intradiário): -9,14% desde a entrada; -0,08% do NAV
- Short PASS3.SA (intradiário): -0,38% desde a entrada; 0,00% do NAV
- Short RDOR3.SA (intradiário): -11,87% desde a entrada; -0,10% do NAV
- Short BAP (intradiário): -4,43% desde a entrada; -0,03% do NAV
- Short ENEV3.SA (intradiário): -1,57% desde a entrada; -0,01% do NAV
- Short PAC (intradiário): +2,76% desde a entrada; +0,02% do NAV
- Short BCH (intradiário): -5,38% desde a entrada; -0,04% do NAV
- Short MOTV3.SA (intradiário): -5,96% desde a entrada; -0,04% do NAV
- Short VIVT3.SA (intradiário): +6,91% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (intradiário): -14,03% desde a entrada; -0,08% do NAV
- Short NEXA (intradiário): +1,73% desde a entrada; +0,01% do NAV
- Short DLO (intradiário): -11,58% desde a entrada; -0,06% do NAV
- Short BRSR6.SA (intradiário): -33,23% desde a entrada; -0,18% do NAV
- Short DIRR3.SA (intradiário): -10,64% desde a entrada; -0,04% do NAV
- Short CMIG4.SA (intradiário): -7,67% desde a entrada; -0,03% do NAV
- Short AG (intradiário): -14,47% desde a entrada; -0,06% do NAV
- Short FMX (intradiário): +0,26% desde a entrada; 0,00% do NAV
- Short RAIL3.SA (intradiário): -8,72% desde a entrada; -0,03% do NAV
- Short LREN3.SA (intradiário): -7,25% desde a entrada; -0,02% do NAV
- Short PAM (intradiário): -22,33% desde a entrada; -0,07% do NAV
- Short TGS (intradiário): -5,83% desde a entrada; -0,01% do NAV

## Alertas do registro de fechamento

- Retornos fatoriais do dia estimados por regressão cross-section com as exposições da sessão anterior. Macro observado descontado antes da regressão estrutural.
- Short PASS3.SA (BR_COMPASS) com risco de squeeze HIGH (era LOW na decisão): reavaliar/reduzir.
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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (237): AC.MX@2026-11-23 (1.0026), ALPEKA.MX@2026-11-23 (1.0015), ALSEA.MX@2026-11-23 (1.0031), AMXB.MX@2026-11-23 (0.9979), ASURB.MX@2026-11-23 (0.9990), BAK@2026-11-23 (1.0005), BBAJIOO.MX@2026-11-23 (0.9993), BIMBOA.MX@2026-11-23 (…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 849.
- Limitação de dados: Barras tardias (datas anteriores não gravadas) NÃO aplicadas: 2.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio -8.6% no pregão (mediana -3.5%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
