# Risco — CDP — Cabra da Peste — 2026-12-02 16:03 (Brasília)

> Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-01 (semana vigente 2026-11-27; hash `ac4b25189347`)

## Ações recomendadas (determinísticas)

- nenhuma

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| INFO | `idio_realizada_63d_abaixo_do_piso` | Fatia idiossincrática realizada (63 pregões) 83,7% abaixo do piso 85% | acompanhar: medida realizada com amostra curta; a decisão usa o modelo ex-ante |

## NAV e drawdown (último fechamento)

- NAV: USD 993,0 mil (pico USD 1,01 mm)
- Retorno do dia: -0,22%; acumulado: -0,70%
- Drawdown: -1,65% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,65% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: +0,007 (limite ±0,050)
- Net: +0,59% (limite ±1,00%); gross 93,03%; long 46,81%; short -46,22%; 45 longs / 47 shorts
- VaR 99% 1d: 0,53% (limite 1,00%); ES 99% 1d: 0,66% (limite 1,25%)
- Vol realizada 21d: 3,81%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 95,18%; realizada em 63 pregões: 83,70%; sem modelo (1 − R² ajustado): n/d
- Meta 90,00%; piso 85,00%; registros na janela: 38

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD -3.421 (-0,34% do NAV)
- NAV estimado: USD 989,6 mil; drawdown estimado: -1,99% — estágio normal
- Net/gross estimados: +0,25% / 93,02%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| TEND3.SA | LONG | -5,65% | -5,35% | USD -941 | -0,09% |
| PAGS | LONG | -2,37% | -2,37% | USD -641 | -0,06% |
| AURE3.SA | SHORT | -2,59% | -2,28% | USD +526 | +0,05% |
| AUGO | SHORT | +2,84% | +2,84% | USD -496 | -0,05% |
| LAR | SHORT | +4,62% | +4,62% | USD -490 | -0,05% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +17,64% desde a entrada; +0,40% do NAV
- Short PAX (fechamento): +4,95% desde a entrada; +0,11% do NAV
- Short FLRY3.SA (fechamento): +4,01% desde a entrada; +0,09% do NAV
- Short AURE3.SA (fechamento): -2,38% desde a entrada; -0,06% do NAV
- Short CX (fechamento): -3,08% desde a entrada; -0,06% do NAV
- Short AUGO (fechamento): -14,24% desde a entrada; -0,29% do NAV
- Short BBAS3.SA (fechamento): +13,58% desde a entrada; +0,21% do NAV
- Short ASR (fechamento): +16,76% desde a entrada; +0,20% do NAV
- Short BRAV3.SA (fechamento): -25,20% desde a entrada; -0,46% do NAV
- Short TIMS3.SA (fechamento): +13,83% desde a entrada; +0,16% do NAV
- Short EMBJ3.SA (fechamento): +4,67% desde a entrada; +0,06% do NAV
- Short ARCO (fechamento): -7,05% desde a entrada; -0,09% do NAV
- Short BPAC11.SA (fechamento): -3,19% desde a entrada; -0,04% do NAV
- Short INTR (fechamento): +9,21% desde a entrada; +0,09% do NAV
- Short NU (fechamento): -11,40% desde a entrada; -0,14% do NAV
- Short AGRO (fechamento): -18,58% desde a entrada; -0,24% do NAV
- Short LAR (fechamento): -28,61% desde a entrada; -0,43% do NAV
- Short BRAP4.SA (fechamento): -13,20% desde a entrada; -0,15% do NAV
- Short SAPR11.SA (fechamento): -19,65% desde a entrada; -0,24% do NAV
- Short BMA (fechamento): -12,11% desde a entrada; -0,13% do NAV
- Short ENGI11.SA (fechamento): -15,87% desde a entrada; -0,18% do NAV
- Short UGPA3.SA (fechamento): -19,54% desde a entrada; -0,23% do NAV
- Short MELI (fechamento): -16,72% desde a entrada; -0,19% do NAV
- Short BBDC4.SA (fechamento): +8,59% desde a entrada; +0,07% do NAV
- Short ALPA4.SA (fechamento): -24,03% desde a entrada; -0,28% do NAV
- Short EQTL3.SA (fechamento): -25,06% desde a entrada; -0,28% do NAV
- Short VALE (fechamento): -9,36% desde a entrada; -0,09% do NAV
- Short PASS3.SA (fechamento): +5,49% desde a entrada; +0,04% do NAV
- Short RDOR3.SA (fechamento): -11,01% desde a entrada; -0,10% do NAV
- Short BAP (fechamento): -2,99% desde a entrada; -0,02% do NAV
- Short ENEV3.SA (fechamento): -0,44% desde a entrada; 0,00% do NAV
- Short BCH (fechamento): -3,88% desde a entrada; -0,03% do NAV
- Short PAC (fechamento): +1,61% desde a entrada; +0,01% do NAV
- Short MOTV3.SA (fechamento): -1,85% desde a entrada; -0,01% do NAV
- Short VIVT3.SA (fechamento): +6,35% desde a entrada; +0,03% do NAV
- Short VBBR3.SA (fechamento): -10,71% desde a entrada; -0,06% do NAV
- Short NEXA (fechamento): +0,46% desde a entrada; 0,00% do NAV
- Short DLO (fechamento): -8,77% desde a entrada; -0,04% do NAV
- Short BRSR6.SA (fechamento): -28,72% desde a entrada; -0,15% do NAV
- Short DIRR3.SA (fechamento): -3,19% desde a entrada; -0,01% do NAV
- Short CMIG4.SA (fechamento): -6,92% desde a entrada; -0,03% do NAV
- Short AG (fechamento): -16,93% desde a entrada; -0,07% do NAV
- Short FMX (fechamento): -0,99% desde a entrada; 0,00% do NAV
- Short RAIL3.SA (fechamento): -6,14% desde a entrada; -0,02% do NAV
- Short LREN3.SA (fechamento): -0,30% desde a entrada; 0,00% do NAV
- Short PAM (fechamento): -20,08% desde a entrada; -0,06% do NAV
- Short TGS (fechamento): -2,46% desde a entrada; -0,01% do NAV
- Short LILAK (intradiário): +18,53% desde a entrada; +0,42% do NAV
- Short PAX (intradiário): +3,42% desde a entrada; +0,08% do NAV
- Short FLRY3.SA (intradiário): +3,53% desde a entrada; +0,08% do NAV
- Short AURE3.SA (intradiário): -4,91% desde a entrada; -0,12% do NAV
- Short CX (intradiário): -2,66% desde a entrada; -0,05% do NAV
- Short AUGO (intradiário): -11,80% desde a entrada; -0,24% do NAV
- Short BBAS3.SA (intradiário): +10,66% desde a entrada; +0,16% do NAV
- Short ASR (intradiário): +17,57% desde a entrada; +0,21% do NAV
- Short BRAV3.SA (intradiário): -24,80% desde a entrada; -0,45% do NAV
- Short TIMS3.SA (intradiário): +15,87% desde a entrada; +0,18% do NAV
- Short EMBJ3.SA (intradiário): +7,88% desde a entrada; +0,09% do NAV
- Short ARCO (intradiário): -8,43% desde a entrada; -0,11% do NAV
- Short BPAC11.SA (intradiário): -2,07% desde a entrada; -0,02% do NAV
- Short INTR (intradiário): +4,56% desde a entrada; +0,05% do NAV
- Short NU (intradiário): -13,50% desde a entrada; -0,17% do NAV
- Short AGRO (intradiário): -18,63% desde a entrada; -0,25% do NAV
- Short LAR (intradiário): -25,31% desde a entrada; -0,38% do NAV
- Short BRAP4.SA (intradiário): -13,20% desde a entrada; -0,15% do NAV
- Short SAPR11.SA (intradiário): -18,90% desde a entrada; -0,24% do NAV
- Short BMA (intradiário): -13,87% desde a entrada; -0,15% do NAV
- Short ENGI11.SA (intradiário): -15,53% desde a entrada; -0,18% do NAV
- Short UGPA3.SA (intradiário): -19,85% desde a entrada; -0,23% do NAV
- Short MELI (intradiário): -17,60% desde a entrada; -0,20% do NAV
- Short BBDC4.SA (intradiário): +6,20% desde a entrada; +0,05% do NAV
- Short ALPA4.SA (intradiário): -26,09% desde a entrada; -0,31% do NAV
- Short EQTL3.SA (intradiário): -24,87% desde a entrada; -0,28% do NAV
- Short VALE (intradiário): -8,69% desde a entrada; -0,08% do NAV
- Short PASS3.SA (intradiário): +5,40% desde a entrada; +0,04% do NAV
- Short RDOR3.SA (intradiário): -10,97% desde a entrada; -0,10% do NAV
- Short BAP (intradiário): -3,00% desde a entrada; -0,02% do NAV
- Short ENEV3.SA (intradiário): -0,14% desde a entrada; 0,00% do NAV
- Short BCH (intradiário): -4,72% desde a entrada; -0,03% do NAV
- Short PAC (intradiário): +4,99% desde a entrada; +0,03% do NAV
- Short MOTV3.SA (intradiário): -2,59% desde a entrada; -0,02% do NAV
- Short VIVT3.SA (intradiário): +8,73% desde a entrada; +0,05% do NAV
- Short VBBR3.SA (intradiário): -11,18% desde a entrada; -0,07% do NAV
- Short NEXA (intradiário): +1,92% desde a entrada; +0,01% do NAV
- Short DLO (intradiário): -10,37% desde a entrada; -0,05% do NAV
- Short BRSR6.SA (intradiário): -30,06% desde a entrada; -0,16% do NAV
- Short DIRR3.SA (intradiário): -5,32% desde a entrada; -0,02% do NAV
- Short CMIG4.SA (intradiário): -6,60% desde a entrada; -0,03% do NAV
- Short AG (intradiário): -16,89% desde a entrada; -0,07% do NAV
- Short FMX (intradiário): -0,15% desde a entrada; 0,00% do NAV
- Short RAIL3.SA (intradiário): -5,54% desde a entrada; -0,02% do NAV
- Short LREN3.SA (intradiário): -2,42% desde a entrada; -0,01% do NAV
- Short PAM (intradiário): -19,94% desde a entrada; -0,06% do NAV
- Short TGS (intradiário): -2,42% desde a entrada; -0,01% do NAV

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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (217): AC.MX@2026-11-23 (1.0026), ALPEKA.MX@2026-11-23 (1.0015), ALSEA.MX@2026-11-23 (1.0031), AMXB.MX@2026-11-23 (0.9979), ASURB.MX@2026-11-23 (0.9990), BAK@2026-11-23 (1.0005), BBAJIOO.MX@2026-11-23 (0.9993), BIMBOA.MX@2026-11-23 (…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 712.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: Aluguel B3 sem publicação nova entre 2026-12-01 e 2026-12-01 (BDI publica em D+1).
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio -9.5% no pregão (mediana -2.6%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
