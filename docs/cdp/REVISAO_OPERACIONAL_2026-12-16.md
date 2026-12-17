# CDP · Conferência do histórico até 16/12/2026

**DADOS SIMULADOS de posições, execução e resultados. Preços reais de mercado.**
A conferência abrange o período de 09/10 a 16/12/2026, na revisão
[`54fc8d9d`](https://github.com/arielassayag/MarketSummary/tree/54fc8d9da4df5ec047e95e0e8061e6dceaca681a).
Os documentos publicados permanecem intactos. Este registro esclarece divergências de
comunicação e distingue a data econômica do pregão da data em que foi registrado.

## Leitura dos relatórios

| Documento original | O que prevalece na leitura |
|---|---|
| [Semanal de 04/12](../../reports/semanal/2026-12-04/relatorio.md) | O texto automático atribuiu a recusa ao kill switch. O [recibo do leilão](../../book/2026-12-04/efetivacao_recusada.json) e o [diário](../../reports/daily/2026-12-04/relatorio.md) identificam exposição líquida acima do limite após custos. A decisão caducou. A carteira anterior foi mantida sem negociação. |
| [Risco de 16/12 às 16h03](../../reports/risk/2026-12-16/risco_1603.md) e seis leituras anteriores | A referência a uma decisão de 04/12 ainda por executar está incorreta. Em 07/12 e nas duas leituras de cada dia de 14 a 16/12 a decisão já havia caducado. A [saída estruturada](../../reports/risk/2026-12-16/risco_1603.json) registra a carteira vigente de 27/11. |
| [Diário de 16/12](../../reports/daily/2026-12-16/relatorio.md) | O primeiro detrator foi Lithium Argentina (LAR), identificado no [FactBook](../../reports/daily/2026-12-16/factbook.json) por `AR_LAR`. O comentário atribuiu indevidamente a contribuição a Liberty Latin America (LILAK). A tabela do próprio relatório identifica corretamente o emissor. |

Os esclarecimentos acima acompanham a leitura. O procedimento de [retificação editorial
semanal](RETIFICACAO_EDITORIAL.md) cobre a direção final de uma posição e não se aplica a
esses erros. Nenhuma reabertura, nova ordem, alteração de cota ou correção retroativa foi feita.

## Conciliação e execução

| Controle | Resultado no corte |
|---|---|
| Calendário e registros | 49 pregões, 49 registros da carteira, 49 da série-sombra, 49 relatórios diários e 10 semanais |
| Tempestividade | 16 registros diários, 16 publicações diárias e 4 semanais tiveram evento em data posterior à de referência |
| Montagem | 7 decisões registradas dentro do prazo efetivo. O código conferiu 6 efetivações. A decisão restante caducou em 04/12 |
| Sem decisão | 30/10, 20/11 e 11/12. A carteira anterior foi mantida |
| Monitoramento | 78 das 96 janelas elegíveis têm o par de arquivos de risco. Em 13 leituras houve aviso de registro defasado |
| Exposição líquida | 11 fechamentos fora da faixa de ±1,00%. Em 16/12 o valor foi +1,14%. O monitor classifica o desvio em manutenção como alerta para o próximo rebalanceamento |

Na estreia em 09/10 a exposição líquida foi +1,25%. A vinculação da prova de exposição
após custos entrou posteriormente, na [alteração de 10/10](https://github.com/arielassayag/MarketSummary/commit/75a9c404).
As cinco efetivações com vínculo de exposição passaram na conferência após custos.
A [retificação financeira de EMBJ](EVENTOS_CORPORATIVOS.md) foi considerada pela série vigente.
Os registros originais e a relação de quantidades do desdobramento foram conferidos em separado.

Faltaram ambas as leituras de risco em 30/10, 09 a 11/11 e 08 a 11/12, a segunda em
19/11 e a primeira em 07/12. Os registros locais do agendador indicaram limite de uso em
30/10, ausência de taxa de aluguel de Minerva em 20/11 e ausência de disparo semanal
registrado no dia 11/12. A causa do atraso de dezembro permanece sem comprovação. Não
se reconstruíram cotações intradiárias nem decisões perdidas.

## Método e limites

O comando `uv run python -m cdp verify` no executor informou integridade da trilha,
das duas séries, das bases de risco, de mercado, dos custos e das efetivações.
A [agenda](ROTINAS.md) não indicou fechamento ou publicação pendente no corte.

A conciliação complementar em Python confrontou hashes e elos, saldos de abertura e
fechamento, resultados por posição, decomposição, custos, quantidades, aprovação,
indicadores e rankings dos FactBooks na série vigente. Foram 22.755 comparações sem
divergência numérica ou de vínculo nos campos examinados. As contagens de prazo e
de monitoramento foram apuradas separadamente. O controle de riscos usa pares JSON e
Markdown e o horário de geração em Brasília, excluindo a sessão inaugural sem carteira
antes do leilão.

A conferência utiliza os insumos arquivados. A disponibilidade histórica de cada dado
na fonte original, a completude de toda a pesquisa e a execução real em bolsa ficam
fora do escopo. O registro econômico completo não garante pontualidade do agendador ou
atualização do portal. Veja [Reprodução](REPRODUZIR.md) e [Conferência do portal](SITE.md).
