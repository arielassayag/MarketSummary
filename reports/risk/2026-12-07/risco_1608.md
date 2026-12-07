# Risco — CDP — Cabra da Peste — 2026-12-07 16:08 (Brasília)

> Dados reais de mercado (Yahoo Finance, B3, FINRA, BCB); carteira simulada com execução hipotética no leilão de fechamento e custos do modelo.

- Modo: intradiário (cotações ao vivo)
- Status: ok
- Kill switch: desligado
- Base: registro de 2026-12-04 (semana vigente 2026-11-27; hash `8e2d8ec835cf`)
- Decisão da semana 2026-12-04 gravada, a executar no fechamento: vol ex-ante 3,36%, beta -0,002, gross 92,26%, net +1,00%, 46 longs / 52 shorts

## Ações recomendadas (determinísticas)

- revisar: FLRY3.SA: variação do fechamento -1.0% difere da do fechamento ajustado +0.3% — possível grupamento, desdobramento ou provento.

## Gatilhos

| Nível | Código | Motivo | Ação |
|---|---|---|---|
| SOFT | `possivel_evento_societario:FLRY3.SA` | FLRY3.SA: variação do fechamento -1.0% difere da do fechamento ajustado +0.3% — possível grupamento, desdobramento ou provento. | conferir o evento societário antes do próximo rebalanceamento |
| INFO | `idio_realizada_63d_abaixo_do_piso` | Fatia idiossincrática realizada (63 pregões) 84,0% abaixo do piso 85% | acompanhar: medida realizada com amostra curta; a decisão usa o modelo ex-ante |

## NAV e drawdown (último fechamento)

- NAV: USD 988,2 mil (pico USD 1,01 mm)
- Retorno do dia: +0,03%; acumulado: -1,18%
- Drawdown: -2,12% — estágio normal (soft -2,50%, hard -5,00%, stop-out -7,50%)

## Risco ex-ante (último fechamento)

- Vol ex-ante: 3,50% (alvo 5,00%; banda 3,00%–7,00%)
- Beta: 0,000 (limite ±0,050)
- Net: +0,07% (limite ±1,00%); gross 89,54%; long 44,81%; short -44,74%; 45 longs / 47 shorts
- VaR 99% 1d: 0,51% (limite 1,00%); ES 99% 1d: 0,64% (limite 1,25%)
- Vol realizada 21d: 3,88%; 63d: n/d

## Fatia idiossincrática (três medidas)

- Ex-ante (κ_F 1,45): 95,09%; realizada em 63 pregões: 83,97%; sem modelo (1 − R² ajustado): n/d
- Meta 90,00%; piso 85,00%; registros na janela: 41

## Intradiário (estimado, cotações atrasadas da fonte)

- P&L desde o fechamento: USD +1.545 (+0,16% do NAV)
- NAV estimado: USD 989,7 mil; drawdown estimado: -1,97% — estágio normal
- Net/gross estimados: +0,23% / 89,44%
- Cobertura do gross com cotação de hoje: 100,00%

| Ticker | Lado | Ret. local | Ret. USD | P&L (USD) | Contrib. |
|---|---|---|---|---|---|
| LILAK | SHORT | +2,87% | +2,87% | USD -747 | -0,08% |
| CX | SHORT | -3,39% | -3,39% | USD +610 | +0,06% |
| PBR | LONG | +2,18% | +2,18% | USD +455 | +0,05% |
| SUZB3.SA | LONG | -2,14% | -1,85% | USD -355 | -0,04% |
| AERO | LONG | -1,90% | -1,90% | USD -311 | -0,03% |

## Liquidez

- Máximo de fechamentos para liquidar: 0,2 fech.; gross liquidável em 1 fechamento: 100,00%

## Short squeeze

- Shorts HIGH no último fechamento: 0
- Short LILAK (fechamento): +15,74% desde a entrada; +0,36% do NAV
- Short PAX (fechamento): +3,68% desde a entrada; +0,09% do NAV
- Short FLRY3.SA (fechamento): +1,43% desde a entrada; +0,03% do NAV
- Short AURE3.SA (fechamento): -8,90% desde a entrada; -0,21% do NAV
- Short AUGO (fechamento): -8,04% desde a entrada; -0,16% do NAV
- Short CX (fechamento): -3,73% desde a entrada; -0,07% do NAV
- Short BBAS3.SA (fechamento): +1,52% desde a entrada; +0,02% do NAV
- Short ASR (fechamento): +14,46% desde a entrada; +0,17% do NAV
- Short EMBJ3.SA (fechamento): +9,39% desde a entrada; +0,11% do NAV
- Short TIMS3.SA (fechamento): +12,36% desde a entrada; +0,14% do NAV
- Short BRAV3.SA (fechamento): -33,61% desde a entrada; -0,60% do NAV
- Short ARCO (fechamento): -11,99% desde a entrada; -0,15% do NAV
- Short LAR (fechamento): -28,01% desde a entrada; -0,42% do NAV
- Short BPAC11.SA (fechamento): -5,51% desde a entrada; -0,06% do NAV
- Short AGRO (fechamento): -19,85% desde a entrada; -0,26% do NAV
- Short NU (fechamento): -17,65% desde a entrada; -0,22% do NAV
- Short BRAP4.SA (fechamento): -14,73% desde a entrada; -0,17% do NAV
- Short INTR (fechamento): -2,43% desde a entrada; -0,02% do NAV
- Short SAPR11.SA (fechamento): -19,65% desde a entrada; -0,24% do NAV
- Short BMA (fechamento): -12,93% desde a entrada; -0,14% do NAV
- Short UGPA3.SA (fechamento): -21,49% desde a entrada; -0,25% do NAV
- Short ENGI11.SA (fechamento): -20,52% desde a entrada; -0,23% do NAV
- Short MELI (fechamento): -20,56% desde a entrada; -0,23% do NAV
- Short BBDC4.SA (fechamento): +0,99% desde a entrada; +0,01% do NAV
- Short VALE (fechamento): -8,82% desde a entrada; -0,08% do NAV
- Short EQTL3.SA (fechamento): -28,00% desde a entrada; -0,31% do NAV
- Short ALPA4.SA (fechamento): -32,05% desde a entrada; -0,37% do NAV
- Short PASS3.SA (fechamento): +1,60% desde a entrada; +0,01% do NAV
- Short RDOR3.SA (fechamento): -13,13% desde a entrada; -0,11% do NAV
- Short BAP (fechamento): -4,69% desde a entrada; -0,04% do NAV
- Short ENEV3.SA (fechamento): -3,91% desde a entrada; -0,03% do NAV
- Short PAC (fechamento): +3,76% desde a entrada; +0,02% do NAV
- Short BCH (fechamento): -5,08% desde a entrada; -0,04% do NAV
- Short MOTV3.SA (fechamento): -6,97% desde a entrada; -0,05% do NAV
- Short VIVT3.SA (fechamento): +6,51% desde a entrada; +0,03% do NAV
- Short VBBR3.SA (fechamento): -13,89% desde a entrada; -0,08% do NAV
- Short NEXA (fechamento): -0,27% desde a entrada; 0,00% do NAV
- Short DLO (fechamento): -10,63% desde a entrada; -0,05% do NAV
- Short AG (fechamento): -14,56% desde a entrada; -0,06% do NAV
- Short FMX (fechamento): +1,30% desde a entrada; 0,00% do NAV
- Short BRSR6.SA (fechamento): -33,77% desde a entrada; -0,18% do NAV
- Short CMIG4.SA (fechamento): -7,83% desde a entrada; -0,03% do NAV
- Short DIRR3.SA (fechamento): -14,60% desde a entrada; -0,06% do NAV
- Short RAIL3.SA (fechamento): -10,28% desde a entrada; -0,03% do NAV
- Short LREN3.SA (fechamento): -9,87% desde a entrada; -0,03% do NAV
- Short PAM (fechamento): -21,86% desde a entrada; -0,07% do NAV
- Short TGS (fechamento): -3,11% desde a entrada; -0,01% do NAV
- Short LILAK (intradiário): +19,06% desde a entrada; +0,43% do NAV
- Short PAX (intradiário): +3,47% desde a entrada; +0,08% do NAV
- Short FLRY3.SA (intradiário): +0,08% desde a entrada; 0,00% do NAV
- Short AURE3.SA (intradiário): -8,44% desde a entrada; -0,20% do NAV
- Short AUGO (intradiário): -8,86% desde a entrada; -0,18% do NAV
- Short CX (intradiário): -7,00% desde a entrada; -0,13% do NAV
- Short BBAS3.SA (intradiário): +1,79% desde a entrada; +0,03% do NAV
- Short ASR (intradiário): +12,76% desde a entrada; +0,15% do NAV
- Short EMBJ3.SA (intradiário): +7,19% desde a entrada; +0,09% do NAV
- Short TIMS3.SA (intradiário): +14,41% desde a entrada; +0,16% do NAV
- Short BRAV3.SA (intradiário): -32,48% desde a entrada; -0,58% do NAV
- Short ARCO (intradiário): -12,38% desde a entrada; -0,16% do NAV
- Short LAR (intradiário): -29,51% desde a entrada; -0,44% do NAV
- Short BPAC11.SA (intradiário): -7,12% desde a entrada; -0,08% do NAV
- Short AGRO (intradiário): -21,52% desde a entrada; -0,28% do NAV
- Short NU (intradiário): -16,59% desde a entrada; -0,21% do NAV
- Short BRAP4.SA (intradiário): -15,31% desde a entrada; -0,17% do NAV
- Short INTR (intradiário): -2,20% desde a entrada; -0,02% do NAV
- Short SAPR11.SA (intradiário): -19,51% desde a entrada; -0,24% do NAV
- Short BMA (intradiário): -13,08% desde a entrada; -0,15% do NAV
- Short UGPA3.SA (intradiário): -20,34% desde a entrada; -0,23% do NAV
- Short ENGI11.SA (intradiário): -21,03% desde a entrada; -0,24% do NAV
- Short MELI (intradiário): -20,99% desde a entrada; -0,24% do NAV
- Short BBDC4.SA (intradiário): -0,42% desde a entrada; 0,00% do NAV
- Short VALE (intradiário): -8,65% desde a entrada; -0,08% do NAV
- Short EQTL3.SA (intradiário): -28,00% desde a entrada; -0,31% do NAV
- Short ALPA4.SA (intradiário): -33,65% desde a entrada; -0,39% do NAV
- Short PASS3.SA (intradiário): +1,01% desde a entrada; +0,01% do NAV
- Short RDOR3.SA (intradiário): -13,60% desde a entrada; -0,12% do NAV
- Short BAP (intradiário): -5,86% desde a entrada; -0,04% do NAV
- Short ENEV3.SA (intradiário): -5,31% desde a entrada; -0,04% do NAV
- Short PAC (intradiário): +3,63% desde a entrada; +0,02% do NAV
- Short BCH (intradiário): -5,86% desde a entrada; -0,04% do NAV
- Short MOTV3.SA (intradiário): -5,90% desde a entrada; -0,04% do NAV
- Short VIVT3.SA (intradiário): +7,59% desde a entrada; +0,04% do NAV
- Short VBBR3.SA (intradiário): -12,18% desde a entrada; -0,07% do NAV
- Short NEXA (intradiário): +1,19% desde a entrada; +0,01% do NAV
- Short DLO (intradiário): -10,70% desde a entrada; -0,05% do NAV
- Short AG (intradiário): -14,76% desde a entrada; -0,06% do NAV
- Short FMX (intradiário): +0,97% desde a entrada; 0,00% do NAV
- Short BRSR6.SA (intradiário): -34,36% desde a entrada; -0,18% do NAV
- Short CMIG4.SA (intradiário): -6,51% desde a entrada; -0,02% do NAV
- Short DIRR3.SA (intradiário): -13,64% desde a entrada; -0,05% do NAV
- Short RAIL3.SA (intradiário): -13,40% desde a entrada; -0,04% do NAV
- Short LREN3.SA (intradiário): -9,37% desde a entrada; -0,03% do NAV
- Short PAM (intradiário): -23,64% desde a entrada; -0,07% do NAV
- Short TGS (intradiário): -4,37% desde a entrada; -0,01% do NAV

## Alertas do registro de fechamento

- Efetivação recusada: a decisão da semana de 04/12/2026 não foi executada no leilão de fechamento de 04/12/2026 (NET FAIL: exposição resultante excede o limite após custos). A decisão caducou; a carteira anterior é mantida e a próxima data de montagem decide de novo.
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
- Limitação de dados: Revisões de fechamento do Yahoo em datas anteriores NÃO aplicadas (338): AC.MX@2026-11-24 (0.9968), ALPEKA.MX@2026-11-24 (1.0014), ALSEA.MX@2026-11-24 (1.0027), AMXB.MX@2026-11-24 (0.9992), ASURB.MX@2026-11-24 (1.0005), BAK@2026-11-24 (0.9996), BBAJIOO.MX@2026-11-24 (0.9998), BIMBOA.MX@2026-11-24 (…
- Limitação de dados: Revisões de volume em datas anteriores NÃO aplicadas: 1019.
- Limitação de dados: Barras tardias (datas anteriores não gravadas) NÃO aplicadas: 4.
- Limitação de dados: Benchmarks sem barra no pregão: ^MERV.
- Limitação de dados: Aluguel B3 indisponível: RuntimeError('Fonte de aluguel B3 (BDI) indisponível: 2026-12-03: Falha de rede em POST https://arquivos.b3.com.br/bdi/table/BTBLoanBalance/2026-12-03/2026-12-03/4/1000: ReadTimeout(ReadTimeoutError("HTTPSConnectionPool(host=\'arquivos.b3.com.br\', port=443): Read timed out…
- Limitação de dados: Aluguel B3 (BDI) ausente para pregões já fechados: 2026-12-03 (nova tentativa nos próximos incrementos enquanto estiverem na janela D-21).
- Limitação de dados: QA paridade ADR: SID vs CSNA3.SA desvio -5.4% no pregão (mediana -4.8%; tolerância 3%).
- Limitação de dados: EMBJ em 17/11/2026: predecessor selado reconciliado com Nasdaq e eventos Yahoo consultados retrospectivamente.

## Limitações

- NAV intradiário estimado sem accrual de financiamento/aluguel do dia; risco ex-ante e beta são os do último fechamento.

_Relatório gerado por código (`cdp risk`); nenhum número foi calculado por IA. Carteira simulada: o kill switch só bloqueia risco novo e nunca afrouxa limites._
