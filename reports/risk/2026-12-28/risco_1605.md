# Risco — CDP — Cabra da Peste — 2026-12-28 16:05 (Brasília)

> DADOS SIMULADOS de posições, execução e resultados — Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-18 (semana vigente 2026-12-18; hash `bccf90552ba4`)

## Ações recomendadas (determinísticas)

- revisar: Último registro diário é de 2026-12-18; o pregão de 2026-12-24 não foi fechado
- revisar: ABEV3.SA: variação do fechamento -2.9% difere da do fechamento ajustado -0.2% — possível grupamento, desdobramento ou provento.

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `registro_defasado` | Último registro diário é de 2026-12-18; o pregão de 2026-12-24 não foi fechado | rodar o fechamento diário pendente (skill diario) |
| SOFT | `possivel_evento_societario:ABEV3.SA` | ABEV3.SA: variação do fechamento -2.9% difere da do fechamento ajustado -0.2% — possível grupamento, desdobramento ou provento. | conferir o evento societário antes do próximo rebalanceamento |

## NAV e drawdown (último fechamento)

- NAV: USD 997,3 mil (pico USD 1,01 mm)
- Retorno do dia: -0,25%; acumulado: -0,27%
- Drawdown: -1,22% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,29% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: -0,009 (limite ±0,050)
- Net: +0,84% (limite ±1,00%); gross 86,89%; long 43,86%; short -43,03%; 46 longs / 51 shorts
- VaR 99% 1d: 0,55% (limite 1,00%); ES 99% 1d: 0,63% (limite 1,25%)
- Vol realizada 21d: 4,25%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 92,78%; realizada em 63 pregões: 86,27%; sem modelo (1 − R² ajustado): 88,14% (desvio de amostragem sob a nula 10,90%)
- Meta 90,00%; piso 85,00%; registros na janela: 51

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD +1.097 (+0,11% do NAV)
- NAV estimado: USD 998,4 mil; drawdown estimado: -1,11% — estágio normal
- Net/gross estimados: +0,94% / 86,79%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| MOVI3.SA | LONG | -8,74% | -9,16% | USD -1.764 | -0,18% |
| ALPA4.SA | SHORT | -11,81% | -12,22% | USD +885 | +0,09% |
| VAMO3.SA | LONG | +7,14% | +6,65% | USD +835 | +0,08% |
| PAGS | LONG | +5,72% | +5,72% | USD +693 | +0,07% |
| BBAS3.SA | SHORT | -4,36% | -4,80% | USD +607 | +0,06% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,3 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short CSAN3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short EMBJ3.SA (fechamento): +9,54% desde a entrada; +0,11% do NAV
- Short INTR (fechamento): -3,60% desde a entrada; -0,05% do NAV
- Short ASR (fechamento): +6,96% desde a entrada; +0,08% do NAV
- Short AURE3.SA (fechamento): -8,90% desde a entrada; -0,12% do NAV
- Short PAX (fechamento): -3,37% desde a entrada; -0,04% do NAV
- Short BRAV3.SA (fechamento): -36,35% desde a entrada; -0,73% do NAV
- Short BRAP4.SA (fechamento): -16,03% desde a entrada; -0,24% do NAV
- Short BBAS3.SA (fechamento): +0,20% desde a entrada; 0,00% do NAV
- Short MGLU3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short ARCO (fechamento): -15,71% desde a entrada; -0,24% do NAV
- Short TIMS3.SA (fechamento): +12,41% desde a entrada; +0,14% do NAV
- Short FLRY3.SA (fechamento): -4,60% desde a entrada; -0,06% do NAV
- Short AGRO (fechamento): -15,77% desde a entrada; -0,23% do NAV
- Short CX (fechamento): -17,07% desde a entrada; -0,26% do NAV
- Short AUGO (fechamento): -14,56% desde a entrada; -0,21% do NAV
- Short VLRS (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short BMA (fechamento): +1,61% desde a entrada; +0,02% do NAV
- Short NU (fechamento): -12,36% desde a entrada; -0,15% do NAV
- Short LAR (fechamento): -27,21% desde a entrada; -0,41% do NAV
- Short BPAC11.SA (fechamento): -10,15% desde a entrada; -0,11% do NAV
- Short UGPA3.SA (fechamento): -19,29% desde a entrada; -0,22% do NAV
- Short SAPR11.SA (fechamento): -22,87% desde a entrada; -0,28% do NAV
- Short MELI (fechamento): -21,79% desde a entrada; -0,24% do NAV
- Short ENGI11.SA (fechamento): -23,22% desde a entrada; -0,26% do NAV
- Short BBDC4.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short VALE (fechamento): -13,90% desde a entrada; -0,13% do NAV
- Short EQTL3.SA (fechamento): -31,23% desde a entrada; -0,35% do NAV
- Short ALPA4.SA (fechamento): -37,01% desde a entrada; -0,43% do NAV
- Short BAP (fechamento): -5,07% desde a entrada; -0,04% do NAV
- Short RDOR3.SA (fechamento): -18,66% desde a entrada; -0,16% do NAV
- Short PASS3.SA (fechamento): -11,01% desde a entrada; -0,08% do NAV
- Short BCH (fechamento): -5,59% desde a entrada; -0,04% do NAV
- Short PAC (fechamento): +0,35% desde a entrada; 0,00% do NAV
- Short ENEV3.SA (fechamento): -8,58% desde a entrada; -0,06% do NAV
- Short MOTV3.SA (fechamento): -11,75% desde a entrada; -0,08% do NAV
- Short VIVT3.SA (fechamento): +8,85% desde a entrada; +0,05% do NAV
- Short PAAS (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short VBBR3.SA (fechamento): -13,19% desde a entrada; -0,08% do NAV
- Short DLO (fechamento): -6,10% desde a entrada; -0,03% do NAV
- Short BRSR6.SA (fechamento): -30,75% desde a entrada; -0,21% do NAV
- Short GLOB (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short NEXA (fechamento): -9,58% desde a entrada; -0,04% do NAV
- Short SMFT3.SA (fechamento): 0,00% desde a entrada; 0,00% do NAV
- Short DIRR3.SA (fechamento): -9,67% desde a entrada; -0,04% do NAV
- Short CMIG4.SA (fechamento): -7,50% desde a entrada; -0,03% do NAV
- Short FMX (fechamento): -3,94% desde a entrada; -0,01% do NAV
- Short RAIL3.SA (fechamento): -14,75% desde a entrada; -0,05% do NAV
- Short PAM (fechamento): -12,04% desde a entrada; -0,04% do NAV
- Short LREN3.SA (fechamento): -9,87% desde a entrada; -0,03% do NAV
- Short TGS (fechamento): +7,94% desde a entrada; +0,02% do NAV
- Short CSAN3.SA (intradiário): -3,43% desde a entrada; -0,04% do NAV
- Short EMBJ3.SA (intradiário): +12,44% desde a entrada; +0,15% do NAV
- Short INTR (intradiário): -5,44% desde a entrada; -0,07% do NAV
- Short ASR (intradiário): +7,49% desde a entrada; +0,09% do NAV
- Short AURE3.SA (intradiário): -10,74% desde a entrada; -0,15% do NAV
- Short PAX (intradiário): -3,53% desde a entrada; -0,05% do NAV
- Short BRAV3.SA (intradiário): -33,62% desde a entrada; -0,67% do NAV
- Short BRAP4.SA (intradiário): -16,43% desde a entrada; -0,25% do NAV
- Short BBAS3.SA (intradiário): -4,17% desde a entrada; -0,05% do NAV
- Short MGLU3.SA (intradiário): +3,24% desde a entrada; +0,04% do NAV
- Short ARCO (intradiário): -14,47% desde a entrada; -0,22% do NAV
- Short TIMS3.SA (intradiário): +14,09% desde a entrada; +0,16% do NAV
- Short FLRY3.SA (intradiário): -6,04% desde a entrada; -0,08% do NAV
- Short AGRO (intradiário): -13,76% desde a entrada; -0,20% do NAV
- Short CX (intradiário): -15,21% desde a entrada; -0,23% do NAV
- Short AUGO (intradiário): -16,02% desde a entrada; -0,23% do NAV
- Short VLRS (intradiário): +3,70% desde a entrada; +0,04% do NAV
- Short BMA (intradiário): -1,78% desde a entrada; -0,02% do NAV
- Short NU (intradiário): -9,52% desde a entrada; -0,12% do NAV
- Short LAR (intradiário): -26,67% desde a entrada; -0,40% do NAV
- Short BPAC11.SA (intradiário): -9,77% desde a entrada; -0,11% do NAV
- Short UGPA3.SA (intradiário): -18,39% desde a entrada; -0,21% do NAV
- Short SAPR11.SA (intradiário): -23,56% desde a entrada; -0,29% do NAV
- Short MELI (intradiário): -18,47% desde a entrada; -0,21% do NAV
- Short ENGI11.SA (intradiário): -25,30% desde a entrada; -0,29% do NAV
- Short BBDC4.SA (intradiário): +0,49% desde a entrada; 0,00% do NAV
- Short VALE (intradiário): -13,81% desde a entrada; -0,13% do NAV
- Short EQTL3.SA (intradiário): -32,26% desde a entrada; -0,36% do NAV
- Short ALPA4.SA (intradiário): -44,45% desde a entrada; -0,51% do NAV
- Short BAP (intradiário): -7,43% desde a entrada; -0,06% do NAV
- Short RDOR3.SA (intradiário): -18,03% desde a entrada; -0,15% do NAV
- Short PASS3.SA (intradiário): -8,90% desde a entrada; -0,07% do NAV
- Short BCH (intradiário): -5,13% desde a entrada; -0,04% do NAV
- Short PAC (intradiário): +0,46% desde a entrada; 0,00% do NAV
- Short ENEV3.SA (intradiário): -9,56% desde a entrada; -0,07% do NAV
- Short MOTV3.SA (intradiário): -11,07% desde a entrada; -0,07% do NAV
- Short VIVT3.SA (intradiário): +11,04% desde a entrada; +0,06% do NAV
- Short PAAS (intradiário): -1,15% desde a entrada; -0,01% do NAV
- Short VBBR3.SA (intradiário): -12,48% desde a entrada; -0,07% do NAV
- Short DLO (intradiário): -6,46% desde a entrada; -0,03% do NAV
- Short BRSR6.SA (intradiário): -27,27% desde a entrada; -0,18% do NAV
- Short GLOB (intradiário): +1,03% desde a entrada; 0,00% do NAV
- Short NEXA (intradiário): -7,53% desde a entrada; -0,04% do NAV
- Short SMFT3.SA (intradiário): +3,04% desde a entrada; +0,01% do NAV
- Short DIRR3.SA (intradiário): -10,54% desde a entrada; -0,04% do NAV
- Short CMIG4.SA (intradiário): -11,21% desde a entrada; -0,04% do NAV
- Short FMX (intradiário): -4,88% desde a entrada; -0,02% do NAV
- Short RAIL3.SA (intradiário): -15,88% desde a entrada; -0,05% do NAV
- Short PAM (intradiário): -10,57% desde a entrada; -0,03% do NAV
- Short LREN3.SA (intradiário): -15,81% desde a entrada; -0,04% do NAV
- Short TGS (intradiário): +11,10% desde a entrada; +0,02% do NAV

## Alertas do registro de fechamento

- Retornos fatoriais do dia estimados por regressão cross-section com as exposições da sessão anterior. Macro observado descontado antes da regressão estrutural.
- Ordens abaixo da banda de não-negociação (0,10% do NAV ou do custo fixo mínimo por ordem do mercado): LAR, ALPA4.SA, ALUP11.SA, ABEV3.SA, BBDC4.SA, SAUD3.SA, BPAC11.SA, CMIG4.SA (+26).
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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (196): ANDINA-B.SN@2026-12-09 (0.9776), BCI.SN@2026-12-09 (1.0315), BSANTANDER.SN@2026-12-09 (1.0093), CENCOMALLS.SN@2026-12-09 (1.0069), CENCOSUD.SN@2026-12-09 (1.0235), CHILE.SN@2026-12-09 (1.0232), CMPC.SN@2026-12-09 (0.9819), COL…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 486.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: QA paridade ADR: BAK vs BRKM5.SA desvio -7.5% no pregão (mediana +0.7%; tolerância 3%).
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio +0.8% no pregão (mediana -5.7%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- P&L intradiário contra o fechamento de 2026-12-18 (há pregões sem fechamento registrado no meio).
- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
