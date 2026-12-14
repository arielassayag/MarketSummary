# Risco — CDP — Cabra da Peste — 2026-12-14 16:03 (Brasília)

> Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-08 (semana vigente 2026-11-27; hash `012c244ec0de`)
- Decisão da semana 2026-12-04 gravada, a executar no fechamento: vol ex-ante 3,36%, beta -0,002, gross 92,26%, net +1,00%, 46 longs / 52 shorts

## Ações recomendadas (determinísticas)

- revisar: Último registro diário é de 2026-12-08; o pregão de 2026-12-11 não foi fechado

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `registro_defasado` | Último registro diário é de 2026-12-08; o pregão de 2026-12-11 não foi fechado | rodar o fechamento diário pendente (skill diario) |
| INFO | `idio_realizada_63d_abaixo_do_piso` | Fatia idiossincrática realizada (63 pregões) 84,6% abaixo do piso 85% | acompanhar: medida realizada com amostra curta; a decisão usa o modelo ex-ante |

## NAV e drawdown (último fechamento)

- NAV: USD 987,3 mil (pico USD 1,01 mm)
- Retorno do dia: -0,27%; acumulado: -1,27%
- Drawdown: -2,21% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,40% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: -0,004 (limite ±0,050)
- Net: -0,06% (limite ±1,00%); gross 88,16%; long 44,05%; short -44,11%; 45 longs / 47 shorts
- VaR 99% 1d: 0,50% (limite 1,00%); ES 99% 1d: 0,64% (limite 1,25%)
- Vol realizada 21d: 3,97%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 95,73%; realizada em 63 pregões: 84,56%; sem modelo (1 − R² ajustado): n/d
- Meta 90,00%; piso 85,00%; registros na janela: 43

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD +5.233 (+0,53% do NAV)
- NAV estimado: USD 992,5 mil; drawdown estimado: -1,70% — estágio normal
- Net/gross estimados: +0,46% / 85,18%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| BRAV3.SA | SHORT | -13,84% | -15,17% | USD +1.828 | +0,19% |
| PAX | SHORT | -7,23% | -7,23% | USD +1.649 | +0,17% |
| AERO | LONG | +10,37% | +10,37% | USD +1.627 | +0,16% |
| PAGS | LONG | -5,93% | -5,93% | USD -1.439 | -0,15% |
| BBAS3.SA | SHORT | -6,81% | -8,25% | USD +1.304 | +0,13% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +21,56% desde a entrada; +0,49% do NAV
- Short PAX (fechamento): -0,32% desde a entrada; -0,01% do NAV
- Short FLRY3.SA (fechamento): -2,76% desde a entrada; -0,06% do NAV
- Short AURE3.SA (fechamento): -10,36% desde a entrada; -0,24% do NAV
- Short AUGO (fechamento): -9,78% desde a entrada; -0,20% do NAV
- Short CX (fechamento): -8,40% desde a entrada; -0,16% do NAV
- Short BBAS3.SA (fechamento): +7,02% desde a entrada; +0,10% do NAV
- Short ASR (fechamento): +10,37% desde a entrada; +0,13% do NAV
- Short EMBJ3.SA (fechamento): +10,00% desde a entrada; +0,12% do NAV
- Short TIMS3.SA (fechamento): +13,10% desde a entrada; +0,15% do NAV
- Short BRAV3.SA (fechamento): -31,86% desde a entrada; -0,57% do NAV
- Short ARCO (fechamento): -14,90% desde a entrada; -0,19% do NAV
- Short LAR (fechamento): -30,41% desde a entrada; -0,46% do NAV
- Short NU (fechamento): -17,51% desde a entrada; -0,22% do NAV
- Short BPAC11.SA (fechamento): -9,82% desde a entrada; -0,11% do NAV
- Short BRAP4.SA (fechamento): -13,99% desde a entrada; -0,16% do NAV
- Short AGRO (fechamento): -22,98% desde a entrada; -0,30% do NAV
- Short BMA (fechamento): -12,78% desde a entrada; -0,14% do NAV
- Short INTR (fechamento): -4,52% desde a entrada; -0,05% do NAV
- Short SAPR11.SA (fechamento): -23,60% desde a entrada; -0,29% do NAV
- Short UGPA3.SA (fechamento): -21,26% desde a entrada; -0,24% do NAV
- Short MELI (fechamento): -20,58% desde a entrada; -0,23% do NAV
- Short ENGI11.SA (fechamento): -22,32% desde a entrada; -0,25% do NAV
- Short VALE (fechamento): -9,00% desde a entrada; -0,08% do NAV
- Short BBDC4.SA (fechamento): -1,41% desde a entrada; -0,01% do NAV
- Short EQTL3.SA (fechamento): -29,91% desde a entrada; -0,33% do NAV
- Short PASS3.SA (fechamento): -1,98% desde a entrada; -0,02% do NAV
- Short ALPA4.SA (fechamento): -36,25% desde a entrada; -0,42% do NAV
- Short RDOR3.SA (fechamento): -15,83% desde a entrada; -0,14% do NAV
- Short BAP (fechamento): -4,75% desde a entrada; -0,04% do NAV
- Short BCH (fechamento): -5,23% desde a entrada; -0,04% do NAV
- Short ENEV3.SA (fechamento): -6,47% desde a entrada; -0,05% do NAV
- Short PAC (fechamento): +0,72% desde a entrada; 0,00% do NAV
- Short MOTV3.SA (fechamento): -9,22% desde a entrada; -0,06% do NAV
- Short VIVT3.SA (fechamento): +6,60% desde a entrada; +0,03% do NAV
- Short VBBR3.SA (fechamento): -13,89% desde a entrada; -0,08% do NAV
- Short DLO (fechamento): -10,52% desde a entrada; -0,05% do NAV
- Short NEXA (fechamento): -5,29% desde a entrada; -0,02% do NAV
- Short AG (fechamento): -14,15% desde a entrada; -0,06% do NAV
- Short FMX (fechamento): -0,23% desde a entrada; 0,00% do NAV
- Short BRSR6.SA (fechamento): -36,03% desde a entrada; -0,19% do NAV
- Short CMIG4.SA (fechamento): -8,90% desde a entrada; -0,03% do NAV
- Short DIRR3.SA (fechamento): -17,21% desde a entrada; -0,07% do NAV
- Short RAIL3.SA (fechamento): -15,29% desde a entrada; -0,05% do NAV
- Short LREN3.SA (fechamento): -10,67% desde a entrada; -0,03% do NAV
- Short PAM (fechamento): -23,69% desde a entrada; -0,07% do NAV
- Short TGS (fechamento): -4,18% desde a entrada; -0,01% do NAV
- Short LILAK (intradiário): +18,41% desde a entrada; +0,42% do NAV
- Short PAX (intradiário): -7,53% desde a entrada; -0,17% do NAV
- Short FLRY3.SA (intradiário): -5,39% desde a entrada; -0,12% do NAV
- Short AURE3.SA (intradiário): -10,13% desde a entrada; -0,23% do NAV
- Short AUGO (intradiário): -14,15% desde a entrada; -0,29% do NAV
- Short CX (intradiário): -13,62% desde a entrada; -0,26% do NAV
- Short BBAS3.SA (intradiário): -0,26% desde a entrada; 0,00% do NAV
- Short ASR (intradiário): +9,44% desde a entrada; +0,11% do NAV
- Short EMBJ3.SA (intradiário): +10,17% desde a entrada; +0,12% do NAV
- Short TIMS3.SA (intradiário): +12,89% desde a entrada; +0,14% do NAV
- Short BRAV3.SA (intradiário): -41,29% desde a entrada; -0,72% do NAV
- Short ARCO (intradiário): -18,45% desde a entrada; -0,23% do NAV
- Short LAR (intradiário): -32,81% desde a entrada; -0,49% do NAV
- Short NU (intradiário): -13,84% desde a entrada; -0,17% do NAV
- Short BPAC11.SA (intradiário): -11,23% desde a entrada; -0,13% do NAV
- Short BRAP4.SA (intradiário): -20,78% desde a entrada; -0,23% do NAV
- Short AGRO (intradiário): -20,88% desde a entrada; -0,27% do NAV
- Short BMA (intradiário): -7,25% desde a entrada; -0,08% do NAV
- Short INTR (intradiário): -8,02% desde a entrada; -0,08% do NAV
- Short SAPR11.SA (intradiário): -24,35% desde a entrada; -0,29% do NAV
- Short UGPA3.SA (intradiário): -21,69% desde a entrada; -0,24% do NAV
- Short MELI (intradiário): -23,37% desde a entrada; -0,26% do NAV
- Short ENGI11.SA (intradiário): -24,90% desde a entrada; -0,28% do NAV
- Short VALE (intradiário): -14,22% desde a entrada; -0,13% do NAV
- Short BBDC4.SA (intradiário): -4,23% desde a entrada; -0,03% do NAV
- Short EQTL3.SA (intradiário): -31,98% desde a entrada; -0,35% do NAV
- Short PASS3.SA (intradiário): -8,19% desde a entrada; -0,06% do NAV
- Short ALPA4.SA (intradiário): -36,36% desde a entrada; -0,41% do NAV
- Short RDOR3.SA (intradiário): -19,56% desde a entrada; -0,16% do NAV
- Short BAP (intradiário): -4,58% desde a entrada; -0,03% do NAV
- Short BCH (intradiário): -6,93% desde a entrada; -0,05% do NAV
- Short ENEV3.SA (intradiário): -7,56% desde a entrada; -0,05% do NAV
- Short PAC (intradiário): -0,28% desde a entrada; 0,00% do NAV
- Short MOTV3.SA (intradiário): -10,79% desde a entrada; -0,07% do NAV
- Short VIVT3.SA (intradiário): +7,74% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (intradiário): -14,57% desde a entrada; -0,08% do NAV
- Short DLO (intradiário): -9,68% desde a entrada; -0,05% do NAV
- Short NEXA (intradiário): -11,86% desde a entrada; -0,06% do NAV
- Short AG (intradiário): -19,43% desde a entrada; -0,08% do NAV
- Short FMX (intradiário): -6,47% desde a entrada; -0,02% do NAV
- Short BRSR6.SA (intradiário): -37,85% desde a entrada; -0,20% do NAV
- Short CMIG4.SA (intradiário): -9,56% desde a entrada; -0,03% do NAV
- Short DIRR3.SA (intradiário): -16,83% desde a entrada; -0,06% do NAV
- Short RAIL3.SA (intradiário): -18,41% desde a entrada; -0,06% do NAV
- Short LREN3.SA (intradiário): -11,88% desde a entrada; -0,03% do NAV
- Short PAM (intradiário): -17,51% desde a entrada; -0,05% do NAV
- Short TGS (intradiário): +1,44% desde a entrada; 0,00% do NAV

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
- Limitação de dados: Barras sintéticas do Yahoo (volume 0) em mercados fechados pelo calendário oficial descartadas: CO (9).
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (169): ANDINA-B.SN@2026-11-30 (1.0335), BCI.SN@2026-11-30 (1.0259), BSANTANDER.SN@2026-11-30 (1.0004), CENCOMALLS.SN@2026-11-30 (0.9682), CENCOSUD.SN@2026-11-30 (1.0543), CHILE.SN@2026-11-30 (1.0256), CMPC.SN@2026-11-30 (1.0063), COL…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 643.
- Limitação de dados: Barras tardias (datas anteriores não gravadas) NÃO aplicadas: 6.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio -6.9% no pregão (mediana -6.1%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- P&L intradiário contra o fechamento de 2026-12-08 (há pregões sem fechamento registrado no meio).
- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
