# Risco — CDP — Cabra da Peste — 2026-11-30 13:30 (Brasília)

> Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-11-27 (semana vigente 2026-11-27; hash `d215bec790ad`)

## Ações recomendadas (determinísticas)

- nenhuma

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| INFO | `idio_realizada_63d_abaixo_do_piso` | Fatia idiossincrática realizada (63 pregões) 84,0% abaixo do piso 85% | acompanhar: medida realizada com amostra curta; a decisão usa o modelo ex-ante |

## NAV e drawdown (último fechamento)

- NAV: USD 992,4 mil (pico USD 1,01 mm)
- Retorno do dia: +0,37%; acumulado: -0,76%
- Drawdown: -1,71% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,68% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: +0,005 (limite ±0,050)
- Net: +0,57% (limite ±1,00%); gross 93,82%; long 47,19%; short -46,62%; 45 longs / 47 shorts
- VaR 99% 1d: 0,54% (limite 1,00%); ES 99% 1d: 0,67% (limite 1,25%)
- Vol realizada 21d: 3,69%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 94,88%; realizada em 63 pregões: 84,04%; sem modelo (1 − R² ajustado): n/d
- Meta 90,00%; piso 85,00%; registros na janela: 36

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD +1.517 (+0,15% do NAV)
- NAV estimado: USD 993,9 mil; drawdown estimado: -1,56% — estágio normal
- Net/gross estimados: +0,72% / 94,60%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| PAGS | LONG | +4,11% | +4,11% | USD +1.064 | +0,11% |
| PSSA3.SA | LONG | +5,59% | +5,52% | USD +1.052 | +0,11% |
| PAX | SHORT | +3,27% | +3,27% | USD -782 | -0,08% |
| EMBJ3.SA | SHORT | +5,44% | +5,37% | USD -642 | -0,06% |
| ARCO | SHORT | +4,44% | +4,44% | USD -503 | -0,05% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +15,62% desde a entrada; +0,35% do NAV
- Short AURE3.SA (fechamento): +0,91% desde a entrada; +0,02% do NAV
- Short PAX (fechamento): +4,53% desde a entrada; +0,10% do NAV
- Short FLRY3.SA (fechamento): +6,19% desde a entrada; +0,14% do NAV
- Short AUGO (fechamento): -12,50% desde a entrada; -0,25% do NAV
- Short CX (fechamento): -5,41% desde a entrada; -0,10% do NAV
- Short BBAS3.SA (fechamento): +11,92% desde a entrada; +0,18% do NAV
- Short ASR (fechamento): +17,46% desde a entrada; +0,21% do NAV
- Short BRAV3.SA (fechamento): -24,01% desde a entrada; -0,44% do NAV
- Short TIMS3.SA (fechamento): +15,03% desde a entrada; +0,17% do NAV
- Short EMBJ3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short BPAC11.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short ARCO (fechamento): -10,09% desde a entrada; -0,13% do NAV
- Short NU (fechamento): -11,33% desde a entrada; -0,14% do NAV
- Short INTR (fechamento): +8,52% desde a entrada; +0,09% do NAV
- Short BRAP4.SA (fechamento): -11,84% desde a entrada; -0,14% do NAV
- Short AGRO (fechamento): -19,75% desde a entrada; -0,26% do NAV
- Short LAR (fechamento): -30,41% desde a entrada; -0,46% do NAV
- Short SAPR11.SA (fechamento): -18,58% desde a entrada; -0,23% do NAV
- Short UGPA3.SA (fechamento): -16,94% desde a entrada; -0,20% do NAV
- Short ENGI11.SA (fechamento): -15,58% desde a entrada; -0,18% do NAV
- Short BMA (fechamento): -12,04% desde a entrada; -0,13% do NAV
- Short ALPA4.SA (fechamento): -19,19% desde a entrada; -0,23% do NAV
- Short BBDC4.SA (fechamento): +13,17% desde a entrada; +0,11% do NAV
- Short MELI (fechamento): -17,70% desde a entrada; -0,20% do NAV
- Short EQTL3.SA (fechamento): -24,22% desde a entrada; -0,27% do NAV
- Short VALE (fechamento): -8,47% desde a entrada; -0,08% do NAV
- Short PASS3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short RDOR3.SA (fechamento): -10,97% desde a entrada; -0,10% do NAV
- Short ENEV3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short BAP (fechamento): -2,33% desde a entrada; -0,02% do NAV
- Short BCH (fechamento): -3,29% desde a entrada; -0,02% do NAV
- Short PAC (fechamento): +4,38% desde a entrada; +0,03% do NAV
- Short MOTV3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short VIVT3.SA (fechamento): +7,92% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (fechamento): -7,10% desde a entrada; -0,04% do NAV
- Short DLO (fechamento): -6,14% desde a entrada; -0,03% do NAV
- Short NEXA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short DIRR3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short BRSR6.SA (fechamento): -26,63% desde a entrada; -0,14% do NAV
- Short CMIG4.SA (fechamento): -6,68% desde a entrada; -0,03% do NAV
- Short AG (fechamento): -16,52% desde a entrada; -0,07% do NAV
- Short FMX (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short RAIL3.SA (fechamento): -4,20% desde a entrada; -0,01% do NAV
- Short LREN3.SA (fechamento): +4,73% desde a entrada; +0,01% do NAV
- Short PAM (fechamento): -20,49% desde a entrada; -0,06% do NAV
- Short TGS (fechamento): -5,16% desde a entrada; -0,01% do NAV
- Short LILAK (intradiário): +15,92% desde a entrada; +0,36% do NAV
- Short AURE3.SA (intradiário): +2,29% desde a entrada; +0,05% do NAV
- Short PAX (intradiário): +7,95% desde a entrada; +0,18% do NAV
- Short FLRY3.SA (intradiário): +6,37% desde a entrada; +0,14% do NAV
- Short AUGO (intradiário): -13,50% desde a entrada; -0,27% do NAV
- Short CX (intradiário): -6,44% desde a entrada; -0,12% do NAV
- Short BBAS3.SA (intradiário): +13,51% desde a entrada; +0,21% do NAV
- Short ASR (intradiário): +15,25% desde a entrada; +0,18% do NAV
- Short BRAV3.SA (intradiário): -25,65% desde a entrada; -0,47% do NAV
- Short TIMS3.SA (intradiário): +17,65% desde a entrada; +0,20% do NAV
- Short EMBJ3.SA (intradiário): +5,44% desde a entrada; +0,07% do NAV
- Short BPAC11.SA (intradiário): +2,65% desde a entrada; +0,03% do NAV
- Short ARCO (intradiário): -6,10% desde a entrada; -0,08% do NAV
- Short NU (intradiário): -11,44% desde a entrada; -0,14% do NAV
- Short INTR (intradiário): +11,78% desde a entrada; +0,12% do NAV
- Short BRAP4.SA (intradiário): -11,73% desde a entrada; -0,13% do NAV
- Short AGRO (intradiário): -18,29% desde a entrada; -0,24% do NAV
- Short LAR (intradiário): -31,91% desde a entrada; -0,48% do NAV
- Short SAPR11.SA (intradiário): -18,40% desde a entrada; -0,23% do NAV
- Short UGPA3.SA (intradiário): -16,65% desde a entrada; -0,19% do NAV
- Short ENGI11.SA (intradiário): -14,12% desde a entrada; -0,16% do NAV
- Short BMA (intradiário): -9,32% desde a entrada; -0,10% do NAV
- Short ALPA4.SA (intradiário): -18,24% desde a entrada; -0,21% do NAV
- Short BBDC4.SA (intradiário): +12,39% desde a entrada; +0,10% do NAV
- Short MELI (intradiário): -17,96% desde a entrada; -0,20% do NAV
- Short EQTL3.SA (intradiário): -22,92% desde a entrada; -0,26% do NAV
- Short VALE (intradiário): -8,38% desde a entrada; -0,08% do NAV
- Short PASS3.SA (intradiário): -0,21% desde a entrada; 0,00% do NAV
- Short RDOR3.SA (intradiário): -9,42% desde a entrada; -0,08% do NAV
- Short ENEV3.SA (intradiário): +2,38% desde a entrada; +0,02% do NAV
- Short BAP (intradiário): -2,68% desde a entrada; -0,02% do NAV
- Short BCH (intradiário): -2,41% desde a entrada; -0,02% do NAV
- Short PAC (intradiário): +3,31% desde a entrada; +0,02% do NAV
- Short MOTV3.SA (intradiário): +2,08% desde a entrada; +0,01% do NAV
- Short VIVT3.SA (intradiário): +9,90% desde a entrada; +0,05% do NAV
- Short VBBR3.SA (intradiário): -6,96% desde a entrada; -0,04% do NAV
- Short DLO (intradiário): -6,43% desde a entrada; -0,03% do NAV
- Short NEXA (intradiário): +1,00% desde a entrada; 0,00% do NAV
- Short DIRR3.SA (intradiário): +0,19% desde a entrada; 0,00% do NAV
- Short BRSR6.SA (intradiário): -25,82% desde a entrada; -0,14% do NAV
- Short CMIG4.SA (intradiário): -5,36% desde a entrada; -0,02% do NAV
- Short AG (intradiário): -16,79% desde a entrada; -0,07% do NAV
- Short FMX (intradiário): -1,00% desde a entrada; 0,00% do NAV
- Short RAIL3.SA (intradiário): -3,12% desde a entrada; -0,01% do NAV
- Short LREN3.SA (intradiário): +6,65% desde a entrada; +0,02% do NAV
- Short PAM (intradiário): -19,19% desde a entrada; -0,06% do NAV
- Short TGS (intradiário): -4,20% desde a entrada; -0,01% do NAV

## Alertas do registro de fechamento

- Retornos fatoriais do dia estimados por regressão cross-section com as exposições da sessão anterior. Macro observado descontado antes da regressão estrutural.
- Ordens abaixo da banda de não-negociação (0,10% do NAV ou do custo fixo mínimo por ordem do mercado): AGRO, CEPU, IRS, LAR, BMA, PAM, TEO, TGS (+51).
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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (310): AC.MX@2026-11-17 (1.0022), ALPEKA.MX@2026-11-17 (1.0038), ALSEA.MX@2026-11-17 (1.0024), AMXB.MX@2026-11-17 (0.9996), ASURB.MX@2026-11-17 (1.0019), BAK@2026-11-17 (0.9999), BBAJIOO.MX@2026-11-17 (1.0025), BIMBOA.MX@2026-11-17 (…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 809.
- Limitação de dados: Barras tardias (datas anteriores não gravadas) NÃO aplicadas: 1.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio -9.8% no pregão (mediana -0.8%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.
- Carteira-sombra só-quant não processada: NET FAIL: exposição resultante excede o limite após custos

## Limitações

- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
