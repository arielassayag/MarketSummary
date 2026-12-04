# Risco — CDP — Cabra da Peste — 2026-12-04 16:07 (Brasília)

> Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-03 (semana vigente 2026-11-27; hash `d499170ad1ec`)
- Decisão da semana 2026-12-04 gravada, a executar no fechamento: vol ex-ante 3,36%, beta -0,002, gross 92,26%, net +1,00%, 46 longs / 52 shorts

## Ações recomendadas (determinísticas)

- nenhuma

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| INFO | `idio_realizada_63d_abaixo_do_piso` | Fatia idiossincrática realizada (63 pregões) 83,9% abaixo do piso 85% | acompanhar: medida realizada com amostra curta; a decisão usa o modelo ex-ante |

## NAV e drawdown (último fechamento)

- NAV: USD 987,9 mil (pico USD 1,01 mm)
- Retorno do dia: -0,20%; acumulado: -1,21%
- Drawdown: -2,15% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,53% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: -0,001 (limite ±0,050)
- Net: +0,06% (limite ±1,00%); gross 90,46%; long 45,26%; short -45,20%; 45 longs / 47 shorts
- VaR 99% 1d: 0,52% (limite 1,00%); ES 99% 1d: 0,65% (limite 1,25%)
- Vol realizada 21d: 3,87%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 95,55%; realizada em 63 pregões: 83,90%; sem modelo (1 − R² ajustado): n/d
- Meta 90,00%; piso 85,00%; registros na janela: 40

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD +572 (+0,06% do NAV)
- NAV estimado: USD 988,5 mil; drawdown estimado: -2,09% — estágio normal
- Net/gross estimados: +0,12% / 89,68%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| LABB.MX | LONG | -5,56% | -6,05% | USD -753 | -0,08% |
| LAR | SHORT | -5,71% | -5,71% | USD +668 | +0,07% |
| AURE3.SA | SHORT | -1,95% | -2,86% | USD +633 | +0,06% |
| BRAV3.SA | SHORT | -3,67% | -4,56% | USD +563 | +0,06% |
| PINE4.SA | LONG | -2,66% | -3,56% | USD -459 | -0,05% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +13,36% desde a entrada; +0,30% do NAV
- Short PAX (fechamento): +3,16% desde a entrada; +0,07% do NAV
- Short FLRY3.SA (fechamento): +2,48% desde a entrada; +0,06% do NAV
- Short AURE3.SA (fechamento): -5,68% desde a entrada; -0,13% do NAV
- Short AUGO (fechamento): -8,20% desde a entrada; -0,17% do NAV
- Short CX (fechamento): -3,36% desde a entrada; -0,06% do NAV
- Short BBAS3.SA (fechamento): +3,51% desde a entrada; +0,05% do NAV
- Short ASR (fechamento): +13,90% desde a entrada; +0,17% do NAV
- Short TIMS3.SA (fechamento): +15,14% desde a entrada; +0,17% do NAV
- Short EMBJ3.SA (fechamento): +9,46% desde a entrada; +0,11% do NAV
- Short BRAV3.SA (fechamento): -30,73% desde a entrada; -0,55% do NAV
- Short LAR (fechamento): -21,21% desde a entrada; -0,32% do NAV
- Short ARCO (fechamento): -11,36% desde a entrada; -0,15% do NAV
- Short BPAC11.SA (fechamento): -3,68% desde a entrada; -0,04% do NAV
- Short AGRO (fechamento): -20,24% desde a entrada; -0,27% do NAV
- Short NU (fechamento): -16,48% desde a entrada; -0,21% do NAV
- Short BRAP4.SA (fechamento): -14,15% desde a entrada; -0,16% do NAV
- Short INTR (fechamento): -1,03% desde a entrada; -0,01% do NAV
- Short SAPR11.SA (fechamento): -20,31% desde a entrada; -0,25% do NAV
- Short ENGI11.SA (fechamento): -18,36% desde a entrada; -0,21% do NAV
- Short BMA (fechamento): -16,44% desde a entrada; -0,18% do NAV
- Short UGPA3.SA (fechamento): -22,67% desde a entrada; -0,26% do NAV
- Short MELI (fechamento): -19,65% desde a entrada; -0,22% do NAV
- Short BBDC4.SA (fechamento): +2,46% desde a entrada; +0,02% do NAV
- Short VALE (fechamento): -8,82% desde a entrada; -0,08% do NAV
- Short EQTL3.SA (fechamento): -26,86% desde a entrada; -0,30% do NAV
- Short ALPA4.SA (fechamento): -30,70% desde a entrada; -0,36% do NAV
- Short PASS3.SA (fechamento): +0,42% desde a entrada; 0,00% do NAV
- Short RDOR3.SA (fechamento): -12,81% desde a entrada; -0,11% do NAV
- Short BAP (fechamento): -5,02% desde a entrada; -0,04% do NAV
- Short ENEV3.SA (fechamento): -1,94% desde a entrada; -0,01% do NAV
- Short PAC (fechamento): +3,30% desde a entrada; +0,02% do NAV
- Short BCH (fechamento): -5,46% desde a entrada; -0,04% do NAV
- Short MOTV3.SA (fechamento): -5,73% desde a entrada; -0,04% do NAV
- Short VIVT3.SA (fechamento): +7,18% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (fechamento): -15,15% desde a entrada; -0,09% do NAV
- Short NEXA (fechamento): +1,73% desde a entrada; +0,01% do NAV
- Short DLO (fechamento): -10,81% desde a entrada; -0,05% do NAV
- Short AG (fechamento): -14,62% desde a entrada; -0,06% do NAV
- Short BRSR6.SA (fechamento): -33,88% desde a entrada; -0,18% do NAV
- Short FMX (fechamento): +0,44% desde a entrada; 0,00% do NAV
- Short DIRR3.SA (fechamento): -12,38% desde a entrada; -0,05% do NAV
- Short CMIG4.SA (fechamento): -8,16% desde a entrada; -0,03% do NAV
- Short RAIL3.SA (fechamento): -8,72% desde a entrada; -0,03% do NAV
- Short LREN3.SA (fechamento): -8,26% desde a entrada; -0,02% do NAV
- Short PAM (fechamento): -22,38% desde a entrada; -0,07% do NAV
- Short TGS (fechamento): -5,85% desde a entrada; -0,01% do NAV
- Short LILAK (intradiário): +14,49% desde a entrada; +0,33% do NAV
- Short PAX (intradiário): +3,68% desde a entrada; +0,09% do NAV
- Short FLRY3.SA (intradiário): +2,13% desde a entrada; +0,05% do NAV
- Short AURE3.SA (intradiário): -7,52% desde a entrada; -0,18% do NAV
- Short AUGO (intradiário): -9,00% desde a entrada; -0,18% do NAV
- Short CX (intradiário): -3,13% desde a entrada; -0,06% do NAV
- Short BBAS3.SA (intradiário): +2,38% desde a entrada; +0,04% do NAV
- Short ASR (intradiário): +14,76% desde a entrada; +0,18% do NAV
- Short TIMS3.SA (intradiário): +13,10% desde a entrada; +0,15% do NAV
- Short EMBJ3.SA (intradiário): +8,88% desde a entrada; +0,10% do NAV
- Short BRAV3.SA (intradiário): -33,27% desde a entrada; -0,59% do NAV
- Short LAR (intradiário): -25,71% desde a entrada; -0,39% do NAV
- Short ARCO (intradiário): -12,06% desde a entrada; -0,15% do NAV
- Short BPAC11.SA (intradiário): -4,10% desde a entrada; -0,05% do NAV
- Short AGRO (intradiário): -20,34% desde a entrada; -0,27% do NAV
- Short NU (intradiário): -17,17% desde a entrada; -0,21% do NAV
- Short BRAP4.SA (intradiário): -14,10% desde a entrada; -0,16% do NAV
- Short INTR (intradiário): -2,20% desde a entrada; -0,02% do NAV
- Short SAPR11.SA (intradiário): -18,69% desde a entrada; -0,23% do NAV
- Short ENGI11.SA (intradiário): -19,67% desde a entrada; -0,22% do NAV
- Short BMA (intradiário): -12,59% desde a entrada; -0,14% do NAV
- Short UGPA3.SA (intradiário): -21,34% desde a entrada; -0,24% do NAV
- Short MELI (intradiário): -21,39% desde a entrada; -0,24% do NAV
- Short BBDC4.SA (intradiário): +2,04% desde a entrada; +0,02% do NAV
- Short VALE (intradiário): -8,69% desde a entrada; -0,08% do NAV
- Short EQTL3.SA (intradiário): -27,05% desde a entrada; -0,30% do NAV
- Short ALPA4.SA (intradiário): -32,70% desde a entrada; -0,38% do NAV
- Short PASS3.SA (intradiário): +1,22% desde a entrada; +0,01% do NAV
- Short RDOR3.SA (intradiário): -12,27% desde a entrada; -0,10% do NAV
- Short BAP (intradiário): -4,76% desde a entrada; -0,04% do NAV
- Short ENEV3.SA (intradiário): -3,40% desde a entrada; -0,02% do NAV
- Short PAC (intradiário): +4,09% desde a entrada; +0,03% do NAV
- Short BCH (intradiário): -5,13% desde a entrada; -0,04% do NAV
- Short MOTV3.SA (intradiário): -6,41% desde a entrada; -0,04% do NAV
- Short VIVT3.SA (intradiário): +6,32% desde a entrada; +0,03% do NAV
- Short VBBR3.SA (intradiário): -13,27% desde a entrada; -0,08% do NAV
- Short NEXA (intradiário): -0,09% desde a entrada; 0,00% do NAV
- Short DLO (intradiário): -10,45% desde a entrada; -0,05% do NAV
- Short AG (intradiário): -13,71% desde a entrada; -0,06% do NAV
- Short BRSR6.SA (intradiário): -33,45% desde a entrada; -0,18% do NAV
- Short FMX (intradiário): +1,11% desde a entrada; 0,00% do NAV
- Short DIRR3.SA (intradiário): -13,54% desde a entrada; -0,05% do NAV
- Short CMIG4.SA (intradiário): -7,50% desde a entrada; -0,03% do NAV
- Short RAIL3.SA (intradiário): -9,20% desde a entrada; -0,03% do NAV
- Short LREN3.SA (intradiário): -8,86% desde a entrada; -0,02% do NAV
- Short PAM (intradiário): -21,84% desde a entrada; -0,07% do NAV
- Short TGS (intradiário): -3,34% desde a entrada; -0,01% do NAV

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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (317): AC.MX@2026-11-23 (1.0026), ALPEKA.MX@2026-11-23 (1.0015), ALSEA.MX@2026-11-23 (1.0031), AMXB.MX@2026-11-23 (0.9979), ASURB.MX@2026-11-23 (0.9990), BAK@2026-11-23 (1.0005), BBAJIOO.MX@2026-11-23 (0.9993), BIMBOA.MX@2026-11-23 (…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 1016.
- Limitação de dados: Barras tardias (datas anteriores não gravadas) NÃO aplicadas: 3.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio -6.6% no pregão (mediana -4.1%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
