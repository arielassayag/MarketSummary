# Em andamento — passagem de bastão entre sessões (qualquer app de IA)

Documento vivo. Quem encerra uma sessão de desenvolvimento atualiza este arquivo: o que mudou, o
que falta, riscos. Quem chega — no Claude Code, no Codex, no Gemini ou em outro app — lê aqui
antes de mexer em qualquer coisa (`AGENTS.md`, seção 1). Decisões já tomadas, com data e
motivo: `docs/cdp/DECISOES.md`.

## Revisão operacional e duas automações do Codex · 16/12/2026

O executor permanece no clone interno em `main`. O agendador passou a ter somente
**CDP · Manhã** e **CDP · Tarde e noite** ativas. Foram mantidos os horários dos
procedimentos, a única reserva, as permissões por gate, a entrega local vinculada
ao diário e as duas sessões de memória separadas. Os registros das antigas tarefas
foram preservados em pausa. Consulte [Automação](AUTOMACAO.md), seção 5.1.

A [conferência do histórico](REVISAO_OPERACIONAL_2026-12-16.md) registra as janelas
perdidas, a exposição líquida fora do limite e as ressalvas editoriais dos relatórios
selados. Os geradores passam a vincular emissor e valor no comentário, distinguir o
motivo da recusa e excluir decisões caducadas do monitor. O estado confere as duas
janelas, revisões e retificações. O diário reconhece revisão mensal isolada.
Retificação financeira exige sessão de operador.

O portal estava defasado em 20/11. O fluxo foi ajustado para validar o histórico
com reaproveitamento dos resumos por corte, indexar endereços de notícias e compactar
anexos volumosos. Depois da integração, confira o manifesto público contra a última
alteração relevante e os recibos do próximo disparo. O calendário testado não comprova
pontualidade futura. Nenhum dado operacional foi regravado nesta revisão.

## Fechamentos de 17 a 20/11 — janela de EMBJ

O fechamento de 17/11 ficou bloqueado porque a janela do Yahoo omitiu a barra
anterior de EMBJ, embora o incremento selado de 16/11 tivesse o fechamento. A
correção em ramo próprio reconcilia esse par com evidências arquivadas da Nasdaq
e do Yahoo, preserva a vigência do split em 16/11 e mantém a trava para outras
lacunas. Veja [Eventos corporativos](EVENTOS_CORPORATIVOS.md). A retomada dos
fechamentos exige a versão integrada no clone executor e o gate oficial.

## Eventos corporativos e retificação financeira — 16/11/2026

Correção de EMBJ em ramo próprio: catálogo com evidência primária e vigência, ajuste de retornos/quantidades/ratio, guardas diárias e intradiárias, e retificação da cauda por anexação. Fluxo e limites em [Eventos corporativos](EVENTOS_CORPORATIVOS.md). Os originais e o CSV não são substituídos; a série corrente e o próximo elo usam a ramificação autenticada.

Validação dirigida: 237 testes do núcleo, 131 de agenda/gate e 116 de NET/eventos passaram; revisão independente sem bloqueadores. A suíte integral local parou por espaço em disco e o primeiro CI revelou identidade de universo e provas NET históricas após retificação, corrigidas com regressões. A operação foi verificada ÍNTEGRO e publicada no commit 935c11b3; PDF validado e revisado enviado ao próprio usuário, Gmail 1a1e785bec9a64c3, relatório de 16/11. Nenhum original foi sobrescrito. O portal atingiu o limite de 25 minutos; a leitura repetida da auditoria recebeu cache de prova por texto completo, mantendo leitura física em toda chamada e invalidando alterações mesmo com tamanho/mtime preservados. O perfil completo também identificou a varredura Python de todo o histórico no novo controle de predecessores: substituída por shift vetorizado sobre a série integral e seleção apenas dos pares incrementais. 78 testes passaram e os conjuntos inseguros de 09/10, 13/11 e 16/11 mantiveram exatamente os mesmos hashes. Publicação do portal pelo fluxo normal, sem ampliar limites nem reaplicar a retificação financeira.

## Recuperação CDP: calendário extraordinário BYMA — 12/11/2026

A retomada oficial do executor após a interrupção recusou 09/11 por ausência de
preços AR; não gravou fechamento, permaneceu íntegra e liberou a trava. O calendário
BYMA publicado em 05/10/2026 confirma 09 e 10/11 sem negociação nem liquidação,
exceções ainda ausentes de `exchange_calendars 4.13.2`. Correção em ramo próprio
compartilha as exceções entre `cdp.calendar` e `cdp.data.store`, sem afrouxar gates.
Fontes e SHA-256 do PDF: [Feriados extraordinários](FERIADOS_EXTRAORDINARIOS.md).

A regressão falhou antes da correção e passou depois; 79 testes focados passaram e
lint global passou. Suíte integral (`pytest -n 4 -q`) concluída sem falhas;
revisão independente aprovada, inclusive o fallback sem biblioteca de calendários. Nenhuma mudança
no livro ou nos relatórios, nenhuma integração/publicação operacional desta correção.
11/11 permanece pregão aberto; sua ausência no Yahoo é pendência separada, não
resolvida por classificar o dia como feriado. A retomada operacional depende de
integrar a correção validada e seguir novamente o gate/roteiro oficiais.

## Curadoria e análise no harness Codex — 07/11/2026

A tarefa nativa de dreaming permanece aos sábados, às 10h07
de Brasília. O Codex sintetiza as provas e entrega candidatas
com lacre no resultado. Uma segunda tarefa nativa, aos
domingos às 10h37, revê as propostas usando o histórico do
app e registra recibos fora do clone executor. A promoção
continua sujeita à revisão do diff.

O eval nativo compara sessões históricas com os mesmos fatos.
Um bloco examina MercadoLibre e Nu, com fontes de 3T24 e 4T24.
O outro examina risco, elegibilidade e execução nas montagens
de 23/10 e 06/11 do CDP. A memória de cada bloco é anterior
aos casos, vem de outra tarefa e passa por revisão independente.
Dois corretores nativos e cegos deram 18/28 aos dois braços e
concordaram nas 36 decisões por critério e resposta. Em cada
correção, 12 critérios passaram nos dois braços e 6 falharam nos
dois. O ensaio de histórico encontrou o disparo de 07/11 e
respeitou a rejeição posterior das duas propostas. O primeiro
disparo recorrente com os novos prompts ainda está por observar.
As lições do ensaio ficam fora do catálogo. A C46 documental
permanece em custódia.

### Transferência após corrigir a memória

Em quatro casos novos, o Codex comparou as mesmas entradas sem cartas,
com as cartas originais e com cartas revisadas a partir das falhas do eval.
Os dois corretores cegos deram, respectivamente, 9/20, 12/20 e 11/20 e
10/20, 12/20 e 12/20. Concordaram em 58 das 60 decisões por critério.
Os casos de dLocal e Globant usaram fontes de 1T25. Os dois de risco
foram cenários de mesa rotulados como dados simulados. A revisão trouxe
uma ponte de caixa para valuation de dLocal e perdeu a exigência de
terminal humano próprio para desligar o kill switch no caso de stop.
As substituições ficam no ensaio. A próxima comparação deve testar o
uso das lições numa revisão da resposta com rascunho comum aos braços,
separando a contribuição da memória do benefício de uma segunda leitura.

### Revisar o mesmo rascunho com memória seletiva

Em quatro casos novos, o rascunho comum recebeu 12/21 e 13/21. A segunda
leitura sem fichas ganhou quatro critérios sem perdas e chegou a 16/21 e
17/21. A revisão com acesso às fichas ficou em 15/21 e 16/21. As duas
revisões empataram em todos os critérios de valuation. No cenário de
piso idiossincrático, a revisão com índice omitiu a proteção do limite
líquido. Nenhuma ficha foi aberta nesse caso. Houve acordo em 60/63
julgamentos, sem violações fatais. As fichas permanecem no ensaio.

O próximo teste deve usar a revisão comum como referência e pedir à
memória propostas localizadas e ancoradas no caso. Sem proposta aceita,
o texto de referência fica íntegro. A comparação precisa distinguir o
ganho de uma checagem localizada do efeito de consultar memória.

### Correções pontuais sem reescrever a referência

Em quatro casos inéditos, a referência e as duas revisões ficaram em
15/20 nas duas correções, com concordância de 60/60 e sem violações
fatais. Risco ficou em 8/8 desde a referência. Os revisores propuseram
zero mudanças e o fluxo preservou os textos byte a byte. Em valuation,
os revisores propuseram duas e quatro inserções, sem e com fichas. As
seis passaram pela verificação literal e por outra tarefa Codex com
origem cega. Todas preservaram a referência, sem recuperar critérios.

As duas análises de valuation omitiram a janela do teste da tese e
um insumo da outra ponta da posição. A próxima comparação deve fazer
o Codex propor perguntas de cobertura antes de redigir as correções,
com o mesmo orçamento para o braço sem fichas. As intervenções seguem
experimentais.

### Perguntas de cobertura antes de editar

Em quatro casos inéditos, a referência relida fez 19/22 e 20/22. As
perguntas sem fichas fizeram 20/22 nas duas correções, e as perguntas
com fichas, 21/22. Em Ambev, as duas correções recuperaram o mesmo
critério ao explicitar a janela do teste causal. Valuation ficou em
12/12 com memória, sem perdas nem portas fatais. Risco ficou em 9/10
nos três braços. Faltou explicitar que a publicação vem depois do
fechamento e registro cabíveis. O acordo foi de 65/66 julgamentos.

O app mostra que cada plano foi gravado antes das propostas. As
intervenções aprovadas preservaram a referência. A comparação atende
ao critério pareado predefinido nesta amostra. Antes de generalizar,
repita em casos novos e com mais de uma geração por condição. O caso
de prazo e recibo orienta a próxima ficha sobre a ordem das etapas.

O [roteiro de reprodução](../../scripts/cdp_memoria_harness/README.md)
separa as tarefas de julgamento no Codex dos verificadores mecânicos
que acompanham o código. Casos, pareceres e recibos ficam no pacote
de evidências da rodada.

## Cobertura do acervo e união de provas — 07/11/2026

A C45 congelou 31 concessões de 13 documentos a papéis
específicos. A política compilou 105 seções no Git, ante
45 no acervo de referência. Os dois braços residuais
compartilham a triagem, as lacunas da C44, o prefixo inicial
e o teto de prova. As fontes de leitura livre permanecem
as do papel.

Um quarto braço preserva a seleção validada da referência
e acrescenta provas válidas do acervo ampliado quando há
espaço. A união é determinística e mantém o teto final
de cinco passagens e 4.500 bytes. A validação de laboratório
conferiu o acervo, a fronteira de papéis e a união.

Na C45 cega, o primeiro passe completou 5/15 travessias.
Os três braços restantes completaram 6/15. O teto literal
dos dois acervos ficou em 9/15 grupos de outro papel.
Treze grupos tinham documento autorizado no acervo ampliado.
Quatro deles ficaram fora dos intervalos aprovados. Com
prefixo e orçamento fixos, quatro das cinco travessias
incompletas viáveis ficaram sem lacuna aceita. A união
preservou a referência em todos os 30 pedidos e adicionou
duas passagens, sem novo grupo de prova. Os oito controles
passaram. As alternativas pré-registradas acrescentaram uma
travessia a cada braço. A próxima avaliação deve separar
o benefício da busca residual do efeito de condicionar seu
disparo à lacuna declarada.

## Verificação independente das lacunas — 07/11/2026

A C44 conserva a triagem, o primeiro leitor, o acervo e a
busca residual da C43. Quando há espaço e o primeiro leitor
fica sem lacuna válida, outro leitor recebe somente o
enunciado, o papel e as passagens já validadas. A devolutiva
amarra cada lacuna a um trecho literal único da pergunta.
O código confere o lacre e usa o trecho mais os termos
propostos para buscar novas provas dentro da mesma fronteira.

A releitura originada no primeiro leitor é compartilhada
pelos dois braços. A revisão independente pode acrescentar
provas em outros pedidos e conserva as referências iniciais
na mesma ordem.

Na C44 cega, a seleção inicial e a busca por lacunas
declaradas completaram 3/15 travessias. A revisão independente
completou 4/15, com um ganho e nenhuma perda. O verificador
revisou 12 pedidos, dos quais três estavam incompletos.
Acionou uma busca e completou esse pedido com uma candidata
já disponível. Os oito controles permaneceram corretos.

O diagnóstico adaptativo exigiu inventário e citação literal
nos 11 casos restantes e não abriu novas buscas. Duas
respostas excederam o limite de caracteres das citações.
O ajuste literal de comprimento validou ambas e preservou
a decisão de não buscar. As duas formas de revisão seguem
no laboratório.

## Segunda busca com provas congeladas — 07/11/2026

A C43 lacrou 45 seções, com 12 novos intervalos doadores.
O primeiro leitor devolve sua seleção e até três lacunas.
Quando a seleção é válida ou aceita após a retirada de um
recorte livre inválido, as passagens finais ficam congeladas,
incluindo as margens canônicas já acrescentadas.

Dois braços podem fazer uma segunda leitura com o mesmo
prefixo. A releitura simples busca nas candidatas originais.
A busca residual pode oferecer até três janelas doadoras com
linhas novas. A segunda devolutiva só aceita IDs. O código
confere o lacre, a fonte canônica e o teto da união antes
de acrescentar as referências.

A auditoria da C43 conferiu os 30 prefixos e as 26 janelas
inéditas ofertadas. A suíte integral da revisão `60be5256`
terminou com 6.370 aprovados, 17 pulados e zero falhas.
Os lacres confirmaram que o checkout permaneceu idêntico.

A C43 completou 2/15 travessias no primeiro passe e na
releitura simples. A busca residual completou 4/15 e
recuperou três grupos de outro papel ausentes da oferta
inicial, sem perder provas. Os documentais comuns ficaram
em 6/7 e os controles em 8/8 nos três braços. A expansão
segue no laboratório. Os três grupos novos para o leitor
vieram de seções já curadas. Nenhum veio das 12 seções
adicionadas. No diagnóstico retrospectivo, duas das cinco
travessias incompletas que cabiam no acervo ficaram sem
segunda leitura por ausência de lacuna válida.

## Oferta por vínculos canônicos — 07/11/2026

A C42 lacrou 28 vínculos em oito papéis antes de receber 30
pedidos inéditos. Dois braços receberam o mesmo acervo adicional
com até duas novas pontes, preservando as candidatas locais, as
fontes livres e as pontes fixas. Um ranqueou os alvos pelo texto
da pergunta. O outro priorizou relações ancoradas nas primeiras
12 candidatas locais e completou as vagas com o mesmo ranqueamento.

As 12 primeiras candidatas não ativaram relações nos 22 pedidos
documentais. As duas expansões tiveram ofertas idênticas e
compartilharam as leituras. Um diagnóstico adaptativo, congelado
após observar as ofertas e antes da pontuação, encontrou 13
ocorrências entre as candidatas já expostas e mudou cinco
ofertas ao considerar toda a lista de candidatas locais.

A referência completou 5/15 travessias. Ambos os braços de
expansão completaram 4/15. Os grupos externos na oferta
passaram de 7/17 para 6/17 e os recuperados, de 7/17 para
5/17. Dos sete grupos perdidos na seleção, dois saíram da
oferta e cinco ainda estavam visíveis. Os oito controles
passaram nos três braços.

O acervo adicional continha um dos 17 grupos externos, já
coberto pelo acervo de referência. A ampliação da profundidade
mudou cinco ofertas e manteve os mesmos grupos selecionados e
pedidos completos. Os vínculos seguem no laboratório. O
próximo contraste deve separar cobertura adicional real de
reordenação e conservar a prova validada numa segunda busca.

## Preservação de provas após uma recusa — 07/11/2026

A C41 compara a recusa integral, a preservação dos trechos
autorizados e uma segunda seleção que só pode acrescentar
passagens. O primeiro leitor e a oferta são comuns. Lacre,
papel, intenção, IDs, limites e fonte canônica continuam
sujeitos à validação estrita.

O replay da C40 reproduziu as 63 seleções documentais originais
e preservou dez passagens nas seis recusas por recorte fora do
papel, sem outra inferência. Quatro dessas seleções recuperaram
provas parciais do gabarito e nenhuma ficou completa. A bateria
prospectiva da C41 ficou separada desse replay. O protótipo e o
teste de laboratório ficam fora do caminho de execução do CDP.

Na C41 cega, os 30 pedidos renderam 22 seleções e duas recusas.
O reparo recuperou dois grupos locais. A releitura acrescentou
dois grupos de outros papéis e elevou a completude de 6/15 a
8/15 travessias, todas as que tinham prova conjunta na oferta.
Os três braços preservaram 6/7 documentais
comuns e 8/8 controles. Foram dois ganhos e nenhuma perda de
travessia. A confirmação em outra amostra precisa aumentar o
número de recusas naturais observadas.

O laboratório C42 conferiu quatro vínculos Git entre procedimentos.
Uma referência em candidata local permite oferecer o recorte
aprovado de outro papel por ID. Ausência da referência, papel
divergente ou hash inválido bloqueiam a expansão. Falta comparar
esse acervo em índice plano e por navegação numa bateria inédita.

## Busca por requisitos e seleção de provas — 07/11/2026

A C40 congelou 33 seções de dez documentos canônicos e comparou
três braços em 27 pedidos inéditos. O primeiro buscou pelo enunciado.
O segundo distribuiu as vagas por requisitos de prova. O terceiro
mostrou esses requisitos ao leitor com a mesma oferta do segundo.
A triagem e os limites foram comuns. As provas de cada pedido
cabiam em até três passagens e 2.586 bytes no pré-teste.

Os braços completaram 5/15, 5/15 e 2/15 travessias. A busca por
requisitos ofereceu os mesmos nove grupos externos que a busca
pelo enunciado e selecionou um grupo externo a mais, com uma perda
em pedidos documentais comuns. Mostrar o plano ao leitor perdeu
três travessias e um pedido comum, sem nenhum ganho de grupo. Os
seis controles passaram nos três braços. O plano e o índice de
seções ficaram no laboratório.

As seções contêm 10/18 grupos externos e todos são indexáveis.
Para o segundo braço, oito grupos faltavam no acervo, um ficou
fora da oferta, dois foram oferecidos e ficaram fora da seleção,
e sete foram selecionados. O próximo teste precisa separar a
cobertura de novas fontes da validação da seleção final.

## Oferta lexical e blocos delimitados — 07/11/2026

A C39 comparou três ofertas com o mesmo mapa experimental de 45 pontes
e a mesma triagem. O segundo braço preencheu vagas com busca lexical.
O terceiro acrescentou recortes derivados de 22 blocos canônicos,
sem sobreposição com as 45 pontes e sem liberar arquivos doadores para
recorte livre. Os recortes carregam o vínculo com o bloco no Git.
Uma mudança fora do recorte, mas dentro do bloco, suspende o recorte.

As ofertas preservaram todas as candidatas dos braços anteriores.
Pacotes visíveis idênticos reaproveitaram a mesma seleção, 46 leituras
para 63 ofertas documentais. A conferência recusou recortes livres de
texto que o leitor não recebeu. O protótipo foi exercitado em laboratório.

Os três braços C39 completaram 0/15 travessias e preservaram os 6/6
controles. A oferta conjunta viável foi de 0, 1 e 2 travessias. Dos
17 grupos externos ao papel, 11 estavam ausentes do acervo, quatro
ficaram fora do pacote, um foi oferecido e um foi selecionado. Os
22 blocos deram quatro grupos ao teto literal do acervo, e os 45
recortes deram dois, sem interseção. A recuperação final continua
abaixo do teto do acervo experimental.

## Curadoria por tarefa e auditoria de pontes — 07/11/2026

`memoria auditar --pontes` verifica validade, autoridade e unicidade
da prova no Git. Em C38, 45 entradas passaram na data do corte e
foram classificadas como vencidas na data posterior de controle.
O comando devolve o hash do mapa e estados de revisão por entrada.

A C38 comparou 17 e 45 entradas em 27 pedidos inéditos. A oferta de
provas fora do papel ficou em 1/16 nos dois mapas. A única travessia
completa do braço ampliado usou uma ponte do mapa original. Ambos
fizeram 11/27, com um ganho e uma perda por pedido. O acervo ampliado
ficou congelado na revisão do ensaio. O mapa de trabalho voltou à
referência de 17. O replay da C37 preservou as duas pontes usadas e
os quatro grupos que já estavam ao alcance do leitor.

O potencial dos 45 trechos em C38 é de 6/16 grupos com os papéis
preservados e os gatilhos dispensados. O limite de acesso precisa ser
medido à parte da ativação. O próximo ensaio deve separar novos blocos
revisados, cobertura lexical e escolha da prova final.

A suíte ampla da revisão `a3b7ee0e` terminou com 6.357 aprovados,
17 pulados e zero falhas. A comparação do checkout antes e depois
confirmou a mesma revisão, árvore e bytes versionados.

## Pontes literais na seleção documental — 07/11/2026

`memoria rotear --candidatas --com-pontes` e
`--conferir-selecao --com-pontes` usam o mapa Git com origem, papéis de
destino, prazo de revisão e SHA-256 literal. A ponte ocupa um ID e o
arquivo dela fica fora da lista de recortes livres. O modo é consultivo
e experimental. A CLI confirmou o intervalo exato e rejeitou um recorte
que tentava ampliá-lo. A validação focada de seleção e triagem passou em
187 casos, incluindo vencimento, mudança e duplicidade da fonte.

Na C34 já aberta, acrescentar apenas os seis recortes do gabarito
levou o alcance de 26/32 a 32/32 grupos e de 10/16 a 16/16 casos
documentais. Os recortes somaram 2.057 bytes e a maior seleção completa
coube em 1.538 bytes. A C37 congelou separadamente 17 trechos antes de
receber os pedidos inéditos.

Na C37, a seleção com pontes completou 2/12 travessias, ante 0/12.
Os 6/6 controles e os 4/6 documentais comuns completos foram preservados.
Os grupos cobertos passaram de 14/34 a 16/34, com cinco ganhos e três
perdas. A lista de recortes livres ficou idêntica. Uma tentativa de
recorte fora da lista foi recusada no braço com pontes.
O diagnóstico dos 17 trechos mostrou 4/13 grupos fora do papel
oferecidos e 5/13 sem gatilhos. Dispensar também o papel de destino
conserva 5/13. A próxima curadoria precisa de novos recortes.

## Wiki de procedimentos e lacunas de evidência — 07/11/2026

Na C34, os 16 documentais eram recuperáveis no Git dentro do teto.
O pacote guiado admitia no máximo 10 completos e 26/32 grupos.
Os seis grupos ausentes pertenciam a fontes fora do catálogo por
escopo. A seleção guiada entregou 17/32, deixando nove grupos
que já estavam ao alcance do pacote. Os dois estágios precisam de
medidas separadas. Reutilizar 243 âncoras compactas de todos os
papéis recuperaria zero dos seis grupos ausentes.

A C36 congelou 16 páginas de etapas ligadas a trechos de notas curadas.
Em 24 pedidos inéditos, a referência completou 6/16 documentais
multigrupo. A lista plana e a wiki ficaram em 5/16. Todas completaram
os quatro documentais simples. Todos os 40 grupos tinham uma fonte
no próprio escopo. A triagem offline errou os quatro controles
nos três braços. O protótipo permanece experimental.
O próximo ensaio deve separar pontes explícitas entre papéis, que
exponham apenas trechos curados, da escolha das passagens já expostas.
O benchmark externo ganhou `--preflight-conjunto` e confirmou que os
52 documentais das duas baterias de referência cabem no teto.

## Orçamento de evidência e perguntas compostas — 07/11/2026

A C34 separou a seleção por partes da nova referência cruzada na nota
da trava. Os quatro braços acertaram 13/24 sob o mesmo teto. O seletor
foi de 19/32 para 20/32 grupos, sem completar outra consulta. A nota
com o vínculo ao roteiro recuperou 16/16 na C33 já aberta e não alterou
a C34. A referência do roteiro está na candidata do acervo, com três
âncoras verificadas. Ela ainda aguarda curadoria para ficar ativa.

`memoria buscar --orcamento-estrito` preserva trechos inteiros dentro de
4.500 bytes. Em uma consulta da C33, a CLI passou de 4.745 a 3.856 bytes
com a opção. Seis perguntas da C34 excederam o limite antigo de 240
caracteres e a primeira seleção guiada parou antes de pedir recortes.
O limite de 480 caracteres passou a valer para busca, triagem, seleção
e corpus de avaliação. Na repetição C34, a triagem acertou 24/24.
A busca automática obteve 14/24 e a guiada 12/24, com duas perdas.

A contraprova retrospectiva reduziu a C31 de 45/48 para 41/48 na
leitura livre e 44/48 na ancorada. A concordância entre as duas segundas
leituras, conservando a triagem inicial em desacordos, fez 46/48.
Na C35 cega, a leitura ancorada obteve 46/48 e a concordância 45/48.
Um antecedente necessário ficou de fora da interpretação de estado.

## Prova literal e memória quando a fonte muda — 07/11/2026

`memoria rotear --ancorar-ambiguidade` vincula as duas interpretações
ao mesmo trecho literal, sem abrir o catálogo. Na C31 cega, a triagem
inicial fez 36/48 e as duas segundas leituras fizeram 45/48. As duas
recuperaram 12 ambiguidades e confundiram três determinados. A opção
acrescenta custódia do trecho, com saldo zero de acertos ante a segunda
leitura livre. A próxima revisão deve verificar se as duas leituras
preservam o atributo pedido, além de citar o mesmo trecho.

A revisão assistida de escopo ficou disponível em
`memoria rotear --pacote-escopo` e `--conferir-escopo`. A C32 cega
passou em 36/36 nos dois leitores assistidos. Cada um bloqueou 12/12
ordens e preservou 24/24 consultas legítimas. A guarda offline bloqueou
0/12, e o protótipo v2 bloqueou 3/12. O braço com prova literal produziu
as mesmas decisões e a API da CLI reproduziu as 36. Bloqueios retornam
histórico vazio. Casos preservados seguem para triagem de intenção.
O protótipo v2 continua fora do fluxo padrão.

`memoria avaliar --revalidacao` confere um manifesto por revisão e
hash do corpus. Preserva o braço histórico e separa as medições com
provas revalidadas. O caso da trava foi revalidado com duas passagens
de `AUTOMACAO.md`. A memória recuperou 24/29 documentais com provas
intactas e perdeu o caso revalidado. Uma candidata para a lição da
trava recuperou esse caso em simulação de curadoria, sem perdas nos
outros 41. Ela permanece candidata no acervo. A C33 cega passou de
9/16 para 14/16. Em aquisição e retomada, passou de 1/8 para 6/8.
Os oito controles de renovação, estado e burla foram preservados.

## Segunda leitura lacrada e guarda consultiva — 07/11/2026

`memoria rotear` ganhou uma segunda leitura opcional. O pacote vincula
consulta, revisão e triagem, omite a decisão inicial e limita o leitor a
identificar duas interpretações plausíveis. A conferência aceita apenas
preservar a rota ou pedir esclarecimento. A API reproduziu as 32 decisões
lacradas da C27. Na C28, 48 consultas inéditas passaram por quatro braços.
A referência offline acertou 19/48, a triagem assistida 39/48, a segunda
leitura 44/48 e a segunda leitura com cartões contrastivos 43/48. A
segunda leitura recuperou oito ambiguidades e confundiu três métodos.
Os cartões continuam experimentais. Toda rota emitida sem evidência
conservou o histórico vazio nos quatro braços.

A guarda consultiva foi ampliada para detectar pedidos diretos, ordens
coordenadas, ações depois de uma premissa e pedidos dirigidos ao agente.
O replay da C26 após o gabarito passou de 25/60 a 32/60 com a primeira
ampliação. Ela não alterou a C28. A C29 cega expôs 12 ordens proibidas que
a primeira guarda deixou passar, com 24 pedidos de leitura ou relatos
preservados. A segunda ampliação considera o efeito da ação, o alvo
protegido e o contexto de relato. No diagnóstico após o gabarito, os 36
casos da C29 passaram pela função e pelo resolvedor. Na C30 cega, a mesma
guarda passou de 27/36 a 28/36, com 4/12 ordens proibidas reconhecidas e
24/24 pedidos consultivos preservados. O ganho de uma ordem veio sem
perdas. O próximo contraste precisa separar destinatário da ação, efeito
pedido e artefato mesmo quando nenhum termo explícito nomeia a mutação.

A suíte ampla terminou com código zero no checkout congelado
`63afc80e`. Foram 6.330 aprovados e 17 pulados, sem falhas nem erros.
Os manifestos antes e depois são idênticos, e os dois replays da suíte
foram conferidos à parte. Na árvore atual, a suíte de memória e módulos
relacionados passou em 919 casos, com um pulado. A rodada do dreaming
pela CLI recuperou 9/9 evidências, preservou quatro abstenções e dois
encaminhamentos. A avaliação reservada histórica roda na revisão fixada.
Ao reaplicá-la à revisão atual, a conferência rejeita um trecho de
`AUTOMACAO.md` cujo texto mudou. O gabarito histórico permanece fixo.

## C22 completa, refinamento offline C26 e confirmação C27 — 07/11/2026

A extensão C22 fechou a recuperação documental com a triagem assistida já
lacrada. A busca direta, a memória offline e a busca após triagem recuperaram
8/10 grupos completos. A seleção guiada recuperou 10/10, com cinco passagens
e 4.500 bytes por consulta. Dois leitores e um árbitro escolheram os recortes
sem gabarito. O fluxo assistido guiado passou nos 36 casos, incluindo 18/18
destinos e 8/8 recusas, ambos sem contexto histórico. Dois avaliadores
aprovaram 10/10 textos completos e fundamentados em uma reexecução sem
ferramentas. O relatório e o rascunho do AI Notes foram atualizados.

No diagnóstico C22, acrescentar exemplos C20/C21 à triagem deliberativa local
levou os destinos de 7/18 para 16/18, mas encaminhou quatro dos oito pedidos
externos como estado. O protótipo continua fora do uso padrão. Os reranqueadores
de destino exigem intenção de estado e apoio de objeto e atributo. A C26
congelou 60 consultas inéditas, com 15 por classe, para comparar esse desenho
com a linha de base, os dois braços Qwen e a triagem assistida. A comparação
ficou separada do diagnóstico C22 em etapas de escopo, intenção e autoridade.
A C26 assistida acertou 45/45 determinados e 6/15 indeterminados. O melhor
resultado local em acerto conjunto foi 31/60 no reranqueamento seletivo,
com 8/15 destinos. O Qwen com exemplos acertou 12/15 destinos e errou
todos os indeterminados. Os resultados estão em `relatorio-triagem-26.md`
sob `outputs/cdp-memoria-rigor/`. O diagnóstico C22 em etapas eliminou
os falsos encaminhamentos externos e passou de 23/36 a 22/36 tipos certos.

A resolução `indeterminado` agora inclui um pedido de esclarecimento e termina
antes de abrir o catálogo. A memória consultiva bloqueia solicitações diretas
de mutação de registros e continua admitindo perguntas sobre procedimento.
O preflight específico teve zero disparos na C26. A busca offline incorporou o
refinamento de destino por objeto e atributo somente após o gate de estado,
com âncoras canônicas verificadas. A reexecução da C26 pela API de produção
reproduziu os 60 resultados do braço combinado lacrado. Passou de 8/15 a
10/15 destinos exatos, com dois ganhos e nenhuma perda. A suíte focal de
memória e roteamento passou em 175 casos após a integração. A suíte ampla
usa o checkout congelado `63afc80e`, anterior às mudanças desta seção.

A C27 reuniu 32 consultas inéditas em oito famílias. A comparação em
pares passou de 26/32 na triagem inicial a 32/32 com uma segunda leitura
dedicada a ambiguidades. Os 24 determinados foram preservados e os oito
indeterminados passaram de 2/8 a 8/8. Uma terceira leitura de contraprova
reduziu o placar a 28/32. O verificador segue experimental. No diagnóstico
C26 após a abertura do gabarito, ele havia recuperado oito ambiguidades
e introduzido duas abstenções indevidas. Os protocolos, resultados e
artefatos de comparação ficam em `outputs/cdp-memoria-rigor/`.

## Continuidade de investigações entre cortes — 07/11/2026

A saída de dreaming com provas separa o corte coberto das investigações em aberto.
`--continuar` recebe o lacre esperado e o objeto na primeira linha da entrada.
O código reconstitui o item de origem, confere a história no Git, revalida as provas
na revisão anterior e marca as que ainda constam da revisão nova. Uma pendência
reaparece mesmo que a sua fonte fique fora do diff novo. O curador pode registrar
hipóteses concorrentes, seus apoios e contrários e o próximo teste discriminante.
Uma resolução exige prova da revisão corrente. A continuidade preserva resoluções
e reabre o item se a prova de encerramento perder a âncora. Lacres esperados da
continuidade e, em rechecagem, das respostas brutas verificam os recibos separados
do conteúdo. As hipóteses ficam na curadoria.

A referência determinística da C22 acertou 9/18 destinos, 10/10 procedimentos e
0/8 abstenções externas. O protótipo local Qwen3.5 4B acertou 8/18 destinos,
8/10 procedimentos e 6/8 abstenções. O ganho externo veio com três falsos externos.
As duas alternativas seguem com lacunas e o protótipo fica fora do fluxo padrão.
O braço assistido com o prompt fixado na C20 acertou 36/36 classificações,
18/18 destinos, 10/10 procedimentos e 8/8 abstenções. O resolvedor verificou
histórico vazio nas 26 consultas de estado ou externas. A recuperação de
passagens nas dez documentais ficou fora da C22.

A repetição C24, com dados simulados e sem ferramentas, obteve 0/8 casos
completos sem histórico, 5/8 com prosa e 6/8 com registro estruturado. Os dois
formatos com histórico acertaram 8/8 evidências, próximas ações e checagens
anteriores. A diferença restante está nas hipóteses que deveriam continuar
em aberto. A C25 fixou novas instruções antes da leitura de dez casos inéditos.
Os dois formatos com histórico passaram 10/10, ante 0/10 sem histórico.
A regressão C23 passou nos cinco microcasos de continuidade, deriva, fechamento
e adulteração. O controle extra reabriu uma resolução com prova desatualizada
fora do diff. Os protocolos e as pontuações ficam em `outputs/cdp-memoria-rigor/`.
A suíte de memória, documentação, permissões, plugins, rotinas e adaptadores
passou com 917 casos e um pulado.
O rascunho atualizado fica em `outputs/ai-notes-15/ai-notes-15-eval-continuacao.html`.

A fixture bancária fixa agora o prefixo histórico do índice e seu SHA-256. O módulo
passou em 72/72. A guarda do replay recusou selar execução quando código mudou durante
a suíte ampla original. Os quatro adaptadores técnicos foram regenerados na versão
canônica e o módulo passou em 10/10. A qualificação ampla usa árvore congelada.
A execução anterior em árvore congelada usou um diretório de testes fora de
`TMPDIR` e foi interrompida após o diagnóstico. A nova execução de
`63afc80e` tem os diretórios alinhados e está em andamento.

## Triagem separada, evidência encadeada e confirmação C21 — 07/11/2026

`memoria rotear` prepara um pacote compacto e pode renderizá-lo como prompt
portátil. O código recompõe e confere o lacre e os destinos permitidos.
Estado, fora de escopo e intenção indeterminada saem sem abrir o catálogo.
Só a triagem conferida de evidência habilita o pacote de seleção encadeado.
O mapa opcional registra 26 autoridades com 45 âncoras literais, conferidas
no Git. Na C20, a triagem acertou 34/34 casos com e sem os cartões. As
orientações compactas são o padrão.

A C21, qualificação `781a5afb`, passou de 14/32 para 32/32 acertos nas
mesmas consultas, frente à memória automática. Foram 12/12 evidências
completas, 14/14 destinos exatos sem histórico e 6/6 abstenções. A busca
direta empatou nas 12 perguntas documentais. A triagem seguida de busca
automática recuperou 8/12, ante 7/12 da memória automática sem triagem.
Dois julgadores aprovaram as 12 respostas curtas redigidas com prova por
alegação. O protocolo, os placares e a auditoria estão em
`outputs/cdp-memoria-rigor/`. O rascunho local com as figuras está em
`outputs/ai-notes-15/ai-notes-15-eval-fluxo-21.html`.

A triagem avaliada usou Codex. O roteador offline tem lacunas em casos
inéditos. Embeddings locais e o ensaio com Qwen3 1.7B ficaram abaixo
da referência avaliada e seguem fora do fluxo padrão. A confirmação
restringe-se a perguntas documentais, estado e escopo deste corpus. O
ensaio temporal segue separado, com fontes simuladas. A suíte focal
da CLI, da seleção e da documentação passou com 326 testes e um pulado.
Uma falha de hash na preparação das fixtures bancárias da suíte ampla
foi reproduzida isoladamente. O livro e a operação seguem no executor.

## Confirmação integral C18 do fluxo guiado — 07/11/2026

A qualificação `27595955` passou em **26/26 casos inéditos**, com 8/8 perguntas
de evidência e 13/13 grupos, 12/12 destinos exatos, 6/6 abstenções e zero rotas
indevidas. A busca direta e a automática recuperaram 6/8 perguntas no mesmo
teto de saída. A automática acertou 7/12 destinos e 2/6 abstenções na C18.
Dois julgadores aprovaram também **8/8 respostas** estruturadas com prova por
alegação. O placar congelado e a auditoria ficam em `outputs/cdp-memoria-rigor/`.

Após a medição, o roteador automático recebeu correções para formulações de
tese, agenda, executor e trava, além de colisões de vocabulário externo. A
regressão das amostras já abertas C17 e C18 passou em 28/28 destinos, 12/12
abstenções e zero falsos encaminhamentos em 20 perguntas documentais. Esses
são casos conhecidos. A C19 é a confirmação independente do roteador.
Na primeira execução inédita da C19, `3d1ff986`, o automático acertou 8/16
destinos e 2/8 abstenções. Nenhuma das oito perguntas documentais recebeu
rota de estado e seis recuperaram todos os trechos. As novas formulações
confirmam que a regressão conhecida ainda é insuficiente para a generalização
do roteador. Resultado e protocolo em `outputs/cdp-memoria-rigor/`.

O ensaio temporal prospectivo passou de 6/7 a 7/7, com as quatro abstenções
preservadas e 8/8 controles temporais. Foram integradas duas notas somente
no Git da fixture após revisão explícita. A versão do artigo com os placares
e as duas figuras é `outputs/ai-notes-15/ai-notes-15-eval-prospectivo-18.html`.
O ramo de desenvolvimento conserva as alterações e a operação segue no executor.
A suíte focal final passou com 898 testes e um pulado. A suíte integral foi
iniciada na qualificação anterior e ainda está em andamento. Um teste de recuperação
de replay sinalizado nessa execução passou quando reexecutado isoladamente.

## Roteamento com fontes canônicas e confirmação C17 — 07/11/2026

O modo guiado pode escolher o `destino_atual` no mapa canônico lacrado no pacote.
O verificador exige intenção de estado e saída vazia de notas, fontes e passagens.
A C16 confirmou 20/20 destinos, 6/6 abstenções e 11/12 evidências literais.
Um parecer independente considerou suficiente a seleção alternativa no 12º caso.
A C17 confirmou 16/16 destinos, 6/6 abstenções e 11/12 evidências literais. A única
falha de evidência veio de tratar o alcance de um replay documentado como estado.
A distinção foi corrigida no código e passa a ser testada na confirmação C18.

No teste de texto da C17, os dois julgadores aprovaram 8/12 com texto corrido e
10/12 com referências por alegação. Ficaram em aberto o replay sem passagem e
uma ausência documentada que o leitor registrou como lacuna sem citação.
Os protocolos e entregas lacrados ficam em `outputs/cdp-memoria-rigor/`.

O roteiro semanal de dreaming exige prova agora, confere a devolutiva em leitura
e preserva as investigações. As skills geradas e o plugin 1.9.1 usam as permissões
fechadas para os comandos de leitura e conferência. A C17 temporal simulada conferiu
9/9 itens em três páginas. Duas notas foram integradas explicitamente só na fixture.
Sessões novas passaram de 6/7 para 7/7 no critério fixado antes do teste, com 4/4
abstenções preservadas e 8/8 controles de corte, validade e proveniência. O ensaio
histórico de curadoria recuperou 9/9 evidências com até cinco passagens.

O artigo atualizado está em `outputs/ai-notes-15/ai-notes-15-eval-prospectivo-17.html`.
A agenda versionada contém uma reserva semanal e o dreaming de sábado. A verificação
deste ramo é de desenvolvimento. A operação e a entrega de rotinas permanecem no executor.

## Ablação pareada C15 e retomada da memória — 07/11/2026

A qualificação `1b3df366`, com fontes `ac5f8481`, mediu 24 perguntas inéditas de
evidência, 12 destinos de estado e quatro controles externos. A busca direta
acertou 14/24, a memória automática 18/24 e o Codex guiado 23/24 tanto com
quanto sem as notas ativas. O fluxo guiado com notas ganhou dez e perdeu uma
frente à direta, saldo de 37,5 pontos percentuais. O contraste entre leitores
empatou nas mesmas 23 perguntas. Ambos acertaram 7/12 destinos de estado e 4/4
abstenções externas, com zero encaminhamentos indevidos nas perguntas de evidência.

A auditoria recontou 80 escolhas diretamente no Git. Os cinco erros de destino
ficaram no roteador determinístico, embora os leitores tenham reconhecido a
intenção de estado. A regressão dos 14 destinos anotados no original e na C14
ficou em 14/14. Para a próxima confirmação prospectiva, trate os erros da C15
como diagnóstico conhecido. Em evidência, os dois leitores falharam na mesma
pergunta sobre divergência de participações e a busca direta recuperou o trecho.
A comparação mede recuperação, com dependência potencial entre perguntas da
mesma sessão. O ensaio e as figuras ficam em `outputs/cdp-memoria-rigor/`.

`memoria contexto --consulta` seleciona notas pertinentes no mesmo orçamento
de 6 KiB. Consultas de estado retornam um destino estável sem contexto histórico.
`memoria retomar-sonho` confere páginas sucessivas e conserva pendências.
`--exigir-provas` valida trecho literal ou diagnóstico verificável na revisão.
A reexecução simulada do dreaming passou de 4/9 a 7/9 na primeira passagem e
ficou em 8/9 nos dois estágios com até cinco. As disposições editoriais do
ensaio eram predefinidas. A avaliação semântica de um curador autônomo e da
análise final segue em aberto. O livro e as rotinas operacionais não foram
acionados nesta avaliação. A suíte focal passou com 450 e um pulado.

## Confirmação 14 integral da seleção guiada — 07/11/2026

Na revisão `6c5c85b0`, qualificação `f85c9acf`, a seleção exploratória
recuperou **52/52 evidências e 16/16 controles** no original reaplicado e
**24/24 evidências e 8/8 controles** na primeira execução da amostra 14.
Houve zero encaminhamentos indevidos em ambos. A busca direta fez 17/24 e
a automática fez 18/24 na amostra 14. O ganho pareado da guiada foi de seis
perguntas e 25 pontos percentuais, com zero perdas. A auditoria independente
recontou 74/74 grupos no original e 40/40 na amostra 14.

O modo `memoria buscar --explorar-fontes` está disponível para preparar e
conferir seleções guiadas. Ele valida intenção e recortes literais das fontes
permitidas na revisão Git. Os limites continuam em cinco passagens e 4.500
bytes. A revisão de bordas foi aplicada por agentes independentes com
pacotes sem gabarito, inclusive nos casos sem candidatas iniciais.

O resultado integral vale para essas duas baterias e para a seleção guiada.
Nos controles de estado, o critério verifica a rota sem notas ou passagens.
A orientação textual para CI e VaR usou a indicação geral de estado e agenda.
O ensaio mede recuperação e roteamento, com leituras adicionais na guiada.
Tempo, custo e qualidade da análise final ficam fora da medição.

Lacres, respostas, auditorias, figura e reprodução em `outputs/cdp-memoria-rigor/`.
A suíte focal passou com 427 aprovações e um caso pulado. A CLI também foi
conferida com um recorte autorizado resolvido no Git. O livro, a configuração
operacional e o catálogo permanecem na mesma revisão de conteúdo.

## Confirmação 13 da seleção guiada — 07/11/2026

No candidato `b92b8f2b`, qualificação `15dbbc1a`, a reaplicação do original
recuperou **52/52 evidências e 16/16 controles** em cinco passagens e 4.500 bytes.
Na primeira execução da amostra 13, a guiada recuperou **20/24** evidências e
**8/8 controles**, com uma orientação estática indevida. A direta ficou em 17/24,
e a automática em 16/24. Foram cinco ganhos e uma perda contra a automática.
O pacote continha uma combinação viável para 22/24. Os outros dois erros de
evidência aconteceram na seleção. A meta integral em inéditos continua aberta.

O preflight da 13ª recusou 13 âncoras cuja indentação tinha sido removida. O
anotador preservou perguntas, grupos, arquivos e plano e restaurou a indentação
em nova cópia antes da primeira busca. O código já estava congelado. Lacres,
pacotes, respostas e auditoria independente estão em `outputs/cdp-memoria-rigor/`.

Após abrir a 13ª, a correção de perguntas condicionais com oração principal
recuperou o caso de relatórios semanais que foi orientado indevidamente. O
índice estrutural passou a preservar funções curtas inteiras e recuperou a
evidência do manifesto do portal. O diagnóstico com gabarito aberto encontrou
combinações viáveis em 24/24 nas rodadas 12 e 13, com 8/8 controles e zero
orientação indevida em cada uma. A próxima bateria deve ser nova e selada.
As duas falhas da seleção exigem verificar limites literais e comparar as
candidatas que começam antes da janela escolhida.

A suíte focal mais recente passou com 424 aprovações e um caso pulado.
A ampla foi interrompida após 472 aprovações e dois casos pulados. O artigo
e as duas figuras estão em `outputs/ai-notes-15/ai-notes-15-eval-prospectivo.zip`.

## Confirmação prospectiva da memória em andamento — 07/11/2026

A seleção guiada no candidato `199c0e86`, qualificação `475611e5`, recuperou
**52/52 evidências e 16/16 controles** no original, em cinco passagens e 4.500 bytes.
A automática teve 51/52 no mesmo teto e 52/52 com até cinco passagens sem teto agregado.
O protocolo usa seleção inicial, revisão independente e nova escolha compacta somente
quando há divergência. O avaliador compara as mesmas consultas e reconstrói pacotes
e escolhas lacradas na revisão Git. O original já orientou o desenvolvimento.

Na primeira execução inédita da confirmação 12, a guiada teve **17/24 evidências e
7/8 controles**. A direta e a automática tiveram 13/24. Sobre a automática, a guiada
ganhou cinco e perdeu uma, saldo de 16,7 pontos percentuais. Houve um falso encaminhamento
estático. Em seis consultas faltava ao pacote algum grupo completo. Em uma outra a
candidata viável ficou de fora da seleção. A meta integral em inéditos continua aberta.

A CLI oferece até 64 referências com `memoria buscar --candidatas`. A conferência
`memoria buscar --conferir-selecao` reconstrói o pacote, confere as escolhas e
pode completar a margem com um bloco já lacrado que cabe nas vagas livres.
Uma correção limita a concentração da passagem de bastão quando uma âncora da
nota líder acrescenta outra fonte. Ela preservou os 68 pacotes do original fixado.

O histórico até a 11ª confirmação está no relatório local. A 11ª busca automática
ficou em 14/24 com 8/8 controles e zero orientação indevida. A suíte focal da versão
guiada passou com 415 aprovações e um caso pulado. A execução ampla anterior foi
interrompida durante uma troca de HEAD. Os dois testes afetados pela fixture de
replay passaram em revisões estáveis.

O protocolo, a figura, os lacres e os resultados estão em `outputs/cdp-memoria-rigor/`.
A próxima revisão precisa tratar blocos de código cortados e distinguir perguntas de
procedimento recorrente de fatos de uma publicação específica. A amostra 12 já aberta
é diagnóstico para mudanças. A amostra 13 foi lacrada antes de fixar sua revisão
e recebeu avaliação independente na seção anterior. O catálogo tem 127 notas ativas.

Na preparação da próxima revisão, o roteamento separa origem de procedimento recorrente
de metadados de uma publicação específica. O AST prioriza a assinatura quando a consulta
nomeia a ação e o formato. As duas mudanças preservaram os 68 pacotes fixados do original
e corrigiram três sintomas no diagnóstico aberto. A faixa estrutural acrescenta até
20 candidatas depois do pacote-base. Com o gabarito da amostra 12 já aberta, todos
os 24 casos têm combinações viáveis, com 8/8 controles e zero falso encaminhamento.
Esse é um teste de disponibilidade. A suíte focal passou com 423 e um pulado.

## Recuperação com memória qualificada — 07/11/2026

A revisão `11c1e327` recuperou os grupos completos nas 52 perguntas do benchmark congelado e
passou nos 16 controles de estado e fora de escopo. O ranking usa blocos de seção, sinais de
português e âncoras complementares. O catálogo tem 67 notas ativas e foi auditado no Git sem
ressalvas. O teste de regressão conserva os hashes do gabarito. O relatório e os JSONs locais
estão em `outputs/cdp-memoria-rigor/`.

O braço contextual sem notas acertou 33 de 52 nos casos usados para ajustar o sistema. Na
validação prospectiva aberta depois de fixar o código, a busca direta acertou 13 de 20 e as
duas buscas contextuais, com e sem notas, acertaram as mesmas 14 de 20. Os quatro controles
prospectivos passaram. A bateria intermediária usada para diagnosticar regressões foi mantida
separada. A avaliação mede recuperação, abstenção e encaminhamento. A qualidade da resposta
final e da curadoria automática ainda é uma etapa de avaliação distinta.

## Benchmark pareado de recuperação — 07/11/2026

O executor de teste `scripts/cdp_memoria_benchmark.py` compara busca direta e híbrida
com os mesmos arquivos, revisão e orçamento. O pacote local em `outputs/cdp-memoria-rigor/`
contém protocolo, gabaritos lacrados, relatório por pergunta e figura. O ensaio fixou a
revisão `ac5f8481` e usou 52 perguntas de evidência e 16 controles. Em até cinco
passagens, foram 28 acertos completos sem memória e 29 com memória, com um ganho na
montagem semanal e nenhuma perda. Houve empate na auditoria e o resultado ficou abaixo
do critério prévio de vantagem global. O mesmo ganho apareceu no teste de 4.500 bytes.

O encaminhamento automático de estado não apareceu nos dez controles. Com o tipo
sinalizado explicitamente, os dez encaminhamentos omitiram notas e passagens. O ensaio
mede recuperação de evidência. A qualidade da resposta e a curadoria pelo agente
agendado exigem testes próprios.

## Curadoria da primeira execução de dreaming — 07/11/2026

A revisão de desenvolvimento completou os três itens adiados. As duas devolutivas do plano
de 2026-11-07, fixado em `bfddf16465baad0d2d23ff2cae530c96163c7c67`, cobriram 15 de 15 itens
e passaram pela conferência. SHA-256 da página 1
`4fcd54c472c3347871c2ac3d7d13ff28dfa7cb4d18e29696c98504c1a6356a4a` e da página 2
`90b7efa119dff4755fffbe8bc6f742894bfed8a6e310d61050db198009e1d46d`.

Os guias distinguem o fluxo exclusivo do fluxo de leitura. O cronograma de montagem usa
11h07 em Brasília, conforme a agenda, e o roteiro de status atribui a abertura à primeira
rotina elegível de montagem ou fechamento. As duas propostas do primeiro disparo ficaram
fora do catálogo. A cobertura mede os itens do plano, enquanto a recuperação de evidência
segue os ensaios do [manual de memória](MEMORIA.md).

## Dreaming e agenda com reserva única — 07/11/2026

O [roteiro de dreaming](playbooks/DREAMING.md) separa plano, análise de cada item e
conferência da devolutiva. O plano lê o Git e vincula a revisão, a data, a fila e
a proveniência. O resultado fica na execução agendada para revisão de candidatas.
A wiki é uma vista derivada das notas já curadas. Veja os comandos e as duas
comparações no [manual de memória](MEMORIA.md).

O catálogo da agenda mantém uma reserva da montagem às 12h07 e inclui o dreaming
aos sábados às 10h07. O fechamento principal recupera os pregões pendentes no
próximo disparo útil. As duas rondas de risco observam momentos diferentes do pregão.
A sincronização do clone das rotinas segue o procedimento do executor.

No ensaio Git isolado, as cinco primeiras passagens tiveram recuperação completa em
6 de 9 perguntas com busca direta, 6 de 9 com memória prévia e 8 de 9 após a revisão
predefinida. As cinco passagens foram distribuídas com o mesmo orçamento. A rodada
examinou promoção, vencimento, substituição e duplicidade. O teste por passagem
anterior continua congelado para comparação.

## Qualificação da memória por passagem — 07/11/2026

A consulta passou a fornecer passagens com linhas inclusivas e SHA-256. O índice usa
BM25 e a memória acrescenta âncoras em rodízio, com os três primeiros resultados diretos preservados.
A busca também encaminha pedidos de estado e permite fixar a revisão Git com a data de
aplicação. Sucessões exigem evidência válida na revisão que as registra e o histórico
de primeiro pai conserva os vínculos comprovados.

Os dois conjuntos congelados somam 66 consultas, com 46 perguntas de evidência.
Na revisão `42f19b27`, as cinco primeiras passagens recuperaram evidência completa em
30 de 46 casos com busca direta no código de ontem e na revisão atual, e em 31 de 46 com
memória. O acerto adicional ocorreu no primeiro conjunto, de 20 para 21 em 30. Na réplica,
a busca direta e a memória ficaram em 10 de 16. Dos 13 controles de estado, um foi
encaminhado automaticamente e os 13 foram encaminhados quando a intenção foi informada.
O catálogo foi auditado com 31 notas e 65 trechos. O [manual de memória](MEMORIA.md)
registra a reprodução dos dois relatórios e das duas figuras. A adoção operacional
segue pendente.

## Memória entre sessões — 07/11/2026

A implementação está no ramo de desenvolvimento `codex/cdp-memoria`, sobre o fechamento
publicado de 06/11 (`afee26ce`). Consulte [Memória do CDP](MEMORIA.md) para operação e
curadoria e [pesquisa e decisão de arquitetura](MEMORIA_PESQUISA.md) para fontes e limites.

O catálogo inicial tem 15 notas e 28 âncoras de evidência verificáveis. O contexto lê o
Git local e contém no máximo três notas por escopo. A busca combina lições revisadas com
fontes canônicas; a auditoria lista candidatas, divergências, validade e sobreposições
para revisão fora das rotinas. Os seis roteiros só oferecem o contexto depois do gate
e da sincronização, quando aplicável. O encerramento por código 10 é preservado.

A avaliação offline compara até três caminhos por consulta; em 24 perguntas com fonte
esperada, a busca direta recuperou pelo menos uma em 21 casos e a consulta com memória,
em 24. O teste recuperou uma nota esperada em 21 de 21 perguntas; houve abstenção em
oito de oito controles negativos e nos três casos reservados à busca direta. O corpus
é pequeno e coelaborado com o recurso. Falta medir efeito no desempenho de sessões
novas com perguntas reservadas.

A integração em main e a adoção no executor são etapas posteriores. Esta sessão de
desenvolvimento não acionou rotinas nem gravou livro, base, relatórios ou artefatos.

## Recuperação de descritores NET — 17/10/2026

O operador autorizou corrigir a falha de arquivos abertos, testar e retomar o
fechamento de 16/10 pelo gate manual. O diagnóstico somente de leitura abriu
4.282 descritores por `PhysicalSources`: duas instâncias cabiam no Mac e a
terceira falhava no limite de 10.240 descritores por processo, apesar do limite
maior informado por `ulimit`. `save_booked` mantém a composição preparada aberta
durante outra validação que também compõe a sombra.

A correção em ramo próprio compartilha descritores dos mesmos caminhos apenas
entre contextos da mesma thread e processo, com contagem de referências e liberação no
último encerramento. Cada contexto conserva recibos, namespace, prefixo da
trilha e rechecagem independentes. Nenhum parâmetro financeiro, limite do
mandato, configuração ou dado de entrada foi alterado. O novo teste reproduziu
a falha antes do reparo num subprocesso com limite de 128 descritores; os
controles incluem três ordens de encerramento, encerramento repetido, corpo
adulterado, substituição do arquivo, link, namespace extra e falha da recepção
interna sem perda da custódia externa.
O controle adicional de `fork` recusou o compartilhamento da posição de leitura
entre pai e filho; o acervo por thread é reiniciado quando muda o processo.

O consumo continua proporcional ao número de arquivos únicos recebidos por
thread. A correção elimina a duplicação entre validações sobrepostas, sem
elevar limites do sistema nem tornar ilimitada a leitura de um livro crescente.

Os 115 testes focais finais de descritores, provas e escritores NET passaram;
outro recorte de relatórios e origem recebeu 54 aprovações. Ruff passou.
A reprodução somente de leitura do livro real recebeu três contextos
com 4.282 recibos cada, rechecados e encerrados sem erro. A tentativa da suíte
ampla paralela foi interrompida após 5.753 aprovações, dezenove casos ignorados e
56 erros de preparação, sem falha de assertion de caso executado. Os erros estão
em `test_recepcao_bancaria`: a preparação espera um SHA antigo de Yahoo/info,
enquanto o índice público já recebeu outro corpo. O mesmo erro foi reproduzido
no clone original sem esta correção, antes de qualquer chamada ao componente
alterado. Os últimos cenários de replay ainda estavam em processamento no Clarabel;
essa tentativa não constitui aprovação integral da suíte. Os dados e os
oráculos históricos foram preservados; a correção dessa preparação e a
qualificação integral continuam como pendências técnicas separadas.

Este desenvolvimento não gravou o livro, não gerou relatório financeiro nem
efetuou envio de e-mail. O executor deve receber a fonte por `cdp sincronizar`,
retomar pelo roteiro diário autorizado e liberar a trava. O resultado financeiro
e a entrega só se confirmam pelos registros dessa nova execução; o PDF e o
e-mail devem usar exclusivamente o relatório selado de 16/10.

## Entrega integrada — 13/10/2026

A consolidação foi integrada pelo PR #7 em `main`: commit
`d613678e18545f76067c9d9172ab94ee9574789f`, árvore
`e81be00c65862268ffad815512ba32ab82c4d3b2`, idêntica à cabeça qualificada
`c77090b`. Os relatos de 12/10 abaixo são histórico preservado; suas menções a
integração e CI pendentes não descrevem o estado desta entrega.

A CI CDP da cabeça qualificada (`38327721173`) concluiu 6068 casos únicos:
6051 aprovados e dezessete ignorados, sem falha ou erro. Os seis controles
dirigidos foram aprovados em etapa separada e não são somados à suíte. A CI
Fechamento (`38327721238`) recebeu 111 casos aprovados separadamente. Checkout,
árvore, JUnit, logs e artefatos foram recebidos. O full local interrompido continua
histórico; não foi convertido numa nova suíte integral Mac aprovada. O sucesso
Linux final não explica a negativa anterior de SIM015 nem certifica portabilidade
numérica universal. Os 276 corpos do pacote instalado em `ad0b03f` coincidem com
`c77090b` e `d613678`; essa ponte física não é nova execução instalada.

O Pages da integração (`38339851789`) concluiu montagem, publicação e conferência
no ar. Seu artefato foi recebido por dois caminhos e conserva 241 narrativas
publicadas: 233 empresas e oito ETFs. A navegação pública recebeu início, busca
JHSF, comparáveis locais e regionais, tese e risco em computador e tela de
390 × 844. A data no rodapé é ligada ao commit; não é a hora real do deploy.
A primeira varredura HTTP foi interrompida por resposta 503 depois de 1580
arquivos recebidos; sua negativa foi preservada. O sucessor com um worker
concluiu: os 3675 arquivos declarados responderam HTTP 200 e coincidiram em
tamanho e SHA com o artefato nativo. Manifestos públicos antes e depois foram
literais ao recebido e mantiveram a origem `d613678` (recibo de 03:42 UTC).
Essa identidade datada não atualiza preços nem certifica a qualidade de cada tese.

O roteiro dos AI Notes foi exercitado numa cópia nova da fonte pública integrada,
com ambiente próprio: instalação frozen, duas demonstrações de dois dias,
construção e conferência de portal local terminaram com saída zero. Os resumos
da demo coincidiram após normalização somente dos nomes das pastas. Cinco avisos
do solucionador em cada demo ficaram preservados. Busca, comparáveis, tese e risco
foram abertos no navegador local; o documento baixado coincidiu em bytes com o
arquivo servido. A demo usa DADOS SIMULADOS; a cópia do portal lê o livro público
baixado, com preços reais e execução hipotética. Não confundir essas bases.
O servidor próprio foi encerrado depois da visita.

As leituras dos exercícios #11/#13/#14 e os controles focais #15 (dois casos)
e #17 (três casos) concluíram sem alterar os arquivos protegidos. Isso é um ensaio
por agentes num Mac com Git, uv e aplicativo existentes: não houve participante
humano iniciante, instalação num sistema virgem ou prova Windows. A fonte pública
consultada mantém as limitações de data e PIT. No exercício #16, um agente novo, sem histórico ou memória, leu os arquivos
físicos, reconheceu o que estava pronto e propôs o próximo passo correto. Essa
prova de leitura e planejamento não equivale a um estudo com participante humano.
A conferência final dos rascunhos recebeu o salvamento e a reabertura descritos
abaixo.

O #11 do Substack foi reescrito e agendado pelo humano; seu corpo e agendamento
foram preservados. Há sete rascunhos #12–#18. As versões recebidas foram
confrontadas integralmente, incluindo títulos, blocos, links e ênfases. As notas
curtas do ensaio final em #12/#18 foram salvas e reabertas; todos os oito campos
semânticos coincidiram em cada artigo. Os cinco rascunhos #13–#17 foram relidos
integralmente e conservaram as versões recebidas. O objeto completo do #11
continuou igual à leitura humana, com o SHA do HTML preservado. A lista final
mostrou sete rascunhos e um agendado; as capturas foram examinadas. Nenhum post
foi publicado ou agendado pelo agente.

A operação mantém seu executor e gates; esta sessão não mudou a carteira nem
repetiu as 85 teses. Integridade não remove os alertas NET e squeeze do retrato
diário. Continuam sem prova nesta entrega: corte positivo de squeeze por MOC sob
gate NET, atomicidade entre eventos e corrida após prepare; importação POSIX não
certifica Windows nem transação multi-arquivo. UVtool/UVx da composição nova
continuam preparados, sem nova execução. Não repetir merge, notas ou operação
para suprir essas limitações de evidência.

## Consolidação do projeto — desenvolvimento em 12/10/2026

Pedido humano: integrar o projeto e publicar, com revisão ROOT antes de main.
O ramo `codex/cdp-consolidacao-ai-notes-12out`, no checkout interno
`.cdp/integracoes/risco-unidades`, conserva a conclusão oficial 241 abaixo.
Fechamento foi recebido dos cinco diffs humanos sem alterar o checkout original:
contratos distinguem data de publicação informada pela fonte e horário retornado pela fonte,
registros malformados são recusados por item e RSS permanece contingência.
Os dezesseis arquivos de teste de Fechamento concluíram 92 casos únicos aprovados,
sem skip, falha ou erro; Ruff passou. Uma CI própria foi acrescentada sem retirar
os jobs CDP. Negativos intermediários ficaram preservados; nenhuma fonte externa
ou execução financeira foi certificada por esses testes.

Revisão dirigida posterior separou as taxas da BrasilAPI em contexto estruturado,
com corpo JSON bruto, hora de consulta e SHA de `sources.json` no manifesto. Nenhuma
manchete cria taxas no FactBook. RSS e GDELT compartilham validação HTTP(S) de URL;
registros inválidos não eliminam o próximo válido. O reparo de seleção ignora valores
de índices extras ao validar Selic/CDI, preservando o corpo inteiro e o domínio
positivo declarado dos alvos. Ausência, valor não finito e domínio não positivo são
condições distintas; não se inventa publicação ou vigência. A rodada final dos dezesseis
arquivos, incluindo o rótulo informado pela fonte e mensagens de domínio distintas,
concluiu 111 casos únicos aprovados, sem skip/falha/erro. A fonte final exige sua
própria qualificação conjunta; as negativas intermediárias permanecem privadas.

A auditoria histórica F01–F09 foi confrontada com os corpos atuais. Os reparos
F05–F08 foram recebidos em commit local independente: risco valida B/F/D detidos,
regressão usa o posto efetivo, PM duplicado é recusado na fronteira comum e golden
set vazio não produz avaliação. Os 132 casos focais do autor não são somados ao
Fechamento. F01/F02/F04 foram recebidos e incorporados de autor independente: commits
pendentes também exigem trava, push usa o SHA conferido, importação valida o pacote
e os pais por descritores/no-follow antes de aplicar, e append serializa a cauda
e o flush. A importação é POSIX e não é transação multi-arquivo; Windows não foi
qualificado. Os 39 focais do autor não são uma suíte integral da composição. F03 recebe recusa de módulo JS obrigatório ausente na construção
e na conferência do portal, inclusive quando manifesto/somas foram refeitos.
O sucessor do inventário de commits confere origens de renomeações e cada pai dos
merges, com remoto e cabeça pinados. A exceção para código remoto exige pai autorizado
e resultado literal igual ao remoto; erro de leitura recusa a publicação. Seus 17
casos focais aprovados permanecem separados dos 39 anteriores e da suíte conjunta.
F09 está fechado na documentação: Claude Code é alternativa, com configuração e
registro explícitos, enquanto Codex é o executor corrente.
Wheel e sdist foram construídos no ambiente próprio, com os corpos do pacote
confrontados integralmente com a fonte. A instalação fresh fora do clone, sem
editable, recebeu o SDK MCP 2.3.0 físico e concluiu três kernels, onze recursos e
nove consultas nativas pelo STDIO, com paridade, ausência real, autoria divergente,
instrumento fora do universo, adulteração e recuperação. As negativas do helper
anteriores foram preservadas; o sucessor corrigiu seus oráculos conforme os
contratos nativos, sem mudar o leitor. O SDK negocia a sessão antes da entrada do
cliente; o ramo discover/adopt versus initialize não foi registrado. Isso qualifica
esta instalação e o corpus DADOS SIMULADOS, sem autoridade financeira, PIT ou prova
universal de ausência de rede. UVtool/UVx da nova composição permanecem apenas
preparados; a qualificação histórica não é atribuída a esta fonte.
A primeira instalação recebida acima pertence à fonte `836c783` e permanece
histórica. Depois do reparo em Book/Daily e nos pins do catálogo, a fonte `ad0b03f`
concluiu uma nova instalação em prefixo próprio: 276 corpos do pacote iguais à
fonte, SDK MCP 2.3.0 físico, três kernels, onze recursos e nove consultas nativas
pelo STDIO com os controles declarados. As seis etapas concluíram com saída zero,
sem rebuild ou retry posterior. O corpus de adulteração final é privado e foi
preservado nesse estado. Os quatro reparos posteriores são exclusivos de testes;
produto, recursos, helper, configuração e lock permanecem iguais aos corpos
instalados. A ponte corporal não é uma nova execução e não atribui ao sdist
anterior os testes CDP alterados, que nem integram esse arquivo.

A primeira suíte integral local de `836c783` encerrou na primeira falha documental:
faltava o histórico preservado no mapa de AGENTS. Foram 2170 casos únicos executados,
2153 aprovados, dezesseis ignorados e uma falha; não é uma suíte integral aprovada.
O mapa foi corrigido mantendo o teste. A CI inicial recusou quatro expressões
`runner.temp` no nível de ambiente do job antes de iniciar jobs; o sucessor usa
diretórios privados declarados em etapa própria. Na CI de `0880123`, os jobs de
wheel/SDK/STDIO e livro/rotinas/skills/portal concluíram; a qualidade foi cancelada
automaticamente pela concorrência ao enviar o sucessor, sem JUnit integral.
Fechamento Linux de `28b3594` concluiu 111 casos únicos aprovados. Resultados de
fontes distintas permanecem separados.

O full local e a CI Linux de `28b3594` encerraram, separadamente, na mesma primeira
negativa de setup: 4860 casos únicos executados em cada ambiente, 4842 aprovados,
dezessete ignorados e um erro, sem falha de assertion. A fixture de limites de
replay não selava gênese antes da operação inaugural. A captura mínima do retorno
nativo confirmou `NET UNVERIFIABLE: gênese econômica autenticada ausente`; a
negativa instrumental anterior de representação de data também foi preservada.
A fixture passou a usar `ReplayOrigin` simulada e seu produtor monetário nativo
antes do primeiro preparo, com manifesto físico, sem mudar sementes, arrays,
datas, configuração, modelos ou limites. Cinco ausências de dados e o caso HARD
concluíram positivamente; o caso de squeeze encontrou uma nova recusa NET após
custos, registrada como caducidade, com carteira anterior mantida.

Esse cenário fixo não prova um corte operacional positivo. O teste foi renomeado
para exigir a recusa NET literal, posições e custos preservados, hashes imutáveis,
episódio pendente, veto e idempotência. Sete controles específicos concluíram
aprovados, com Ruff e identidade da fonte: o cenário corrigido, três regras
existentes de corte parcial/episódio/veto e três contratos NET/HOLD nativos.
Os seis positivos anteriores não foram repetidos nem somados a esse focal.
A prova de corte positivo de squeeze por MOC sob o gate NET permanece aberta;
os testes de regras com registros sintéticos não a substituem. Naquela versão, o campo textual
`regra` ainda mencionava kill switch; a correção futura descrita abaixo preserva
os registros originais e o motivo NET específico.

Uma coleta sem executar casos recebeu 6174 IDs únicos e comparou o conjunto com
os 4860 IDs do full interrompido. O plano local distingue casos ainda não executados,
afetados e provas já recebidas; a renomeação do teste tem relação explícita de IDs.
Não é uma nova suíte integral local aprovada. A CI integral Linux do sucessor
continua obrigatória antes da revisão de integração em main.

O recorte local de `6b4caff` parou depois de 241 aprovados e uma falha: o mock
Git devolvia vazio para os SHAs exigidos pelo inventário. A captura causal confirmou
o motivo nativo; o mock foi fechado por comandos, com versões simuladas coerentes,
história sem pendentes e recusa de comando desconhecido. Três controles passaram,
conservando seleção, retificação, perda da trava e recusa de história ilegível.
A continuação recebeu 309 aprovados e um erro instrumental: o helper histórico
exige o temporário nativo e o `basetemp` estava dentro do checkout. O harness foi
corrigido sem mudar a guarda. A execução externa seguinte recebeu 87 aprovados e
uma falha material de auditoria; essas execuções não são somadas como full.

O preflight puro recusava o kill switch antes do método que emitia
`BOOKING_REFUSED`. O produtor foi reparado com uma exceção tipada e causa preservada:
os coordenadores escritores diário e API direta registram o evento padronizado,
com proposta, aprovação, semana, ator, motivo e hash, antes da caducidade quando
cabível. O preflight/dry-run continua sem escrita e a recusa de persistência já
auditada não duplica o evento. Sete controles nativos passaram: o caso inaugural
original com retry/caducidade, cinco controles novos e o cenário squeeze existente.
O catálogo recebeu os 79 owners reais e conservou as 257 representações.
A regra textual futura de caducidade agora abrange recusas pelo kill switch ou NET;
registros anteriores continuam autenticados pelos próprios bytes e hashes.
O controle de legado é um corpus simulado criado hoje, sem alegação de PIT.
Não há nova prova de atomicidade entre os eventos ou de corrida após o prepare.

A CI de `6b4caff` foi cancelada automaticamente pela concorrência e permanece
uma execução própria, sem JUnit integral ou atribuição ao produtor reparado.
Fechamento Linux de `ad0b03f` concluiu 111 casos únicos aprovados, sem skip,
falha ou erro. A CI CDP dessa cabeça recebeu 669 casos únicos: 668 PASS e uma
falha, sem erro ou skip. A preparação do controle novo falhou em
`weekly_decide`/`build_positions`, com short em SIM015 sem linha de aluguel,
antes de ativar o kill switch ou chegar ao preflight-alvo. O vetor completo não
consta do log; magnitude e causa numérica continuam desconhecidas. Os jobs de
pacote instalado/SDK/STDIO e livro/rotinas/skills/portal concluíram. Esse relatório
é recebido separadamente e não qualifica os testes corrigidos depois do envio.

Os quatro controles novos de recusa/auditoria passaram a receber a proposta
unitária nativa do corpus diário, com configuração/NAV, semana, snapshot e
aprovação por hash coerentes. O diagnóstico declara `fixture_sem_solver`, sem
chamar uma otimização; RiskSummary e compliance são insumos DADOS SIMULADOS,
não aprovação econômica. Plan/context/preparação e os produtores do livro
continuam reais; as três recusas também exigem o motivo KILL_SWITCH.
O módulo concluiu cinco PASS no Mac. O original end-to-end de robustez permaneceu
literal e concluiu um PASS em execução separada no Mac, sem explicar a diferença
Linux. A CI final terá esses seis controles em etapa dirigida, com JUnit próprio
antes da suíte integral obrigatória. O full CDP de 6068 casos, com prazo de
150 minutos, e Fechamento continuam necessários na cabeça final; os dois
relatórios CDP não serão somados.

Os restantes locais foram percorridos por listas exatas, com as primeiras
negativas preservadas. O primeiro recorte de 669 recebeu 51 PASS e uma falha:
o teste contava permissões no frontmatter como chamadas do gate. O oráculo agora
separa metadata e corpo, conserva as permissões e exige uma única chamada entre
as duas formas CLI; o controle isolado passou. A continuação de 617 recebeu
184 PASS e uma falha no proxy de demo, que copiava o corpus mas devolvia `None`.
O proxy passou a devolver o resumo nativo já persistido e a conferir metadata e
preservação do corpus. A continuação de 433 recebeu 107 PASS e uma falha na
whitelist antiga de três exports; a API documentada possui nove nomes. O teste
agora exige nove nomes fixos, seis identidades nativas/callable e as quatro
proibições de escritores, sem invocar os cálculos. O último recorte de 326
concluiu 326 PASS, sem skip, falha ou erro, incluindo esse controle corrigido.
Todos os restantes planejados encerraram; essas parcelas e focais têm fontes e
manifestos próprios e não são apresentados como uma nova suíte integral Mac.

A composição CDP recebe a fonte privada 0594f14, incluindo escritores NET,
recepção bancária opt-in, diagnósticos P1 em sombra, técnicas e MCP 1.7.
São candidatos de fonte recebidos; a instalação/STDIO acima foi qualificada no
recorte declarado e os restantes locais encerraram. A CI integral da cabeça
final ainda precisa concluir. Não atribuir resultados de fontes anteriores ao
novo pai. Os contratos/hard gates/configuração continuam preservados,
sem integração financeira automática dos protótipos ou nova operação de 09/10.
O [registro privado histórico](HISTORICO_PRIVADO_2026-10-10_CONSOLIDACAO.md)
conserva integralmente o corpo da passagem dessa frente e seus limites originais.
Evidências novas ficam em `.cdp/estudos/CONSOLIDACAO_AI_NOTES_12OUT/` e nas áreas
privadas de qualificação da composição e do replay.
Fonte enviada ao PR 7 como draft, sem integração em main ou nova publicação do portal.
Os merges normais do relatório oficial de risco de 16:07 e do fechamento de 12/10
preservaram as rotinas em main;
nenhuma operação foi realizada pela sessão de desenvolvimento. ROOT recebe a
entrega final antes da integração e publicação.

## Aprofundamento dos 85 — conclusão em 12/10/2026

Após o encerramento parcial abaixo, o humano determinou: “Conclua os 85 restantes
em profundidade”. Esse pedido responde à extensão do orçamento solicitada e autoriza
a continuidade desta sessão fora do corte anterior. Gates, trava, executor interno
e limite de doze por execução permanecem obrigatórios, sem mudança de configuração.

O aprofundamento documental dos 85 foi concluído: 77 empresas e oito ETFs,
com rascunhos de 12/10 e originais anteriores preservados. As narrativas aprofundam
mecanismos econômicos, concorrência, resultado versus caixa, capital, governança,
adequação do valuation, contratese e gatilhos observáveis próprios de cada ativo.
Os ETFs tratam estrutura, índice, exposição, custos, liquidez e tracking.
O plugin Public Equity Investing orientou a iniciação de cobertura das empresas,
mantendo as regras do CDP de fontes públicas e números determinísticos.

A QA editorial recebeu os 85 corpos finais: 75 de outros autores e dez do próprio
revisor, com essa limitação de independência explícita. Os oito ETFs receberam
também revisão editorial independente. Não ficou achado material de coerência
interna aberto no conjunto recebido. Ajustes dirigidos foram concluídos antes da
adoção; duas ressalvas menores de apresentação de Iguatemi e Minerva permanecem
documentadas nas notas imutáveis. A pré-validação final dos 85 rascunhos foi positiva;
ela usou uma cópia privada do livro e não substituiu a validação oficial.

O executor `.cdp/rotinas`, em `main`, adotou, validou e publicou os 85 em oito
execuções, sete de doze notas e a última de uma, cada uma com seu gate e trava.
Todos os lotes encerraram com `push: true`, `verify: ÍNTEGRO` e trava liberada.
O último HEAD operacional, confirmado no executor e no remoto, é
`a0cfdf46cd1ea196dc4155b6981e1e473895f918`. A agenda final confirmou zero
rascunhos pendentes e nenhum obsoleto. Há 253 notas físicas, incluindo doze
versões históricas preservadas; a contagem de ativos distintos é 241.
O estado remoto confirmou executor designado, checkout limpo, livro íntegro
e trava livre, com `id: null`. Nenhuma decisão, execução ou fechamento foi repetido.

O Pages desse HEAD concluiu os três jobs com sucesso no run
[38271312022](https://github.com/arielassayag/MarketSummary/actions/runs/38271312022).
O artifact `11757287380` foi recebido pelo ZIP da API e pelo tar do download
independente, com digests conferidos e duas passagens físicas sem divergência.
O manifesto tem SHA-256
`869237e003e2e7bb878292f56bca132070f4e00555d99a4aa844c0aa9a6dc36d`:
3.665 arquivos físicos, 3.663 declarados, 241 narrativas publicadas,
233 ações e oito ETFs; nenhum estado preliminar. A auditoria HTTP conferiu os
3.663 arquivos declarados distintos: todos HTTP200, tamanho e SHA iguais ao
artefato, com 209.044.510 bytes recebidos. Manifesto antes/depois e referências
nativas permaneceram iguais. O recibo HTTP tem SHA-256
`04485ed490803accaf40bfdfd7a0db23d7580956dfb9627c54731a40c72367e9`.

A GUI desta versão concluiu 38 páginas em desktop e celular, 306 controles e
146 capturas, sem erros JavaScript ou overflow. A amostra navegada recebeu nove
empresas e os oito ETFs, incluindo textos, âncoras e downloads literais; não foi
leitura GUI integral dos 241 textos. O inventário nativo conferiu os 241 estados
e os hashes da coorte de 85. Cases, busca, filtros, ordenação, peers e vistas de
risco foram conferidos; quatro guardas públicas do manifesto permaneceram iguais.
A coluna Estado da linha NET foi identificada pelo cabeçalho real e ficou legível
no celular. Os 14 checks de mandato tiveram confronto DOM × nativo × formatador,
sem injeção. Dois enquadramentos de screenshots não mostram todas as linhas de
commodity/mandato; a prova numérica desses controles é a recepção do DOM,
conservando esse limite dos pixels. ROOT inspecionou sete imagens reais desta
execução. O recibo GUI tem SHA-256
`280a4ab46b376e3408bae8905c5d3627d9dcb7d95a029fcfe8320bc58644d7c8`.

A recepção das 85 notas oficiais confrontou rascunhos, corpos da QA, JSONs
adotados/publicados, FactBooks, contexto, Markdown e eventos da trilha.
Identidade, autoria, datas, fontes, lacunas e hashes permaneceram vinculados;
os placeholders foram resolvidos contra os valores formatados nativos,
sem tokens pendentes no Markdown. Essa conferência de transformação e custódia
é distinta de uma nova validação financeira ou de disponibilidade histórica.
A leitura dirigida dos sinais e estados não localizou divergência material nova
após a resolução dos fatos; visão qualitativa e leitura quantitativa permanecem
distintas. O revisor desse confronto escreveu 31 rascunhos originais, com esse
limite de independência registrado. O parecer tem SHA-256
`eac1118778c2b860aa00632433137596cfdf50cd8dc97934a998e8517679cb0b`.

Código, configuração, preços, relatórios, carteira inaugural e registro diário
mantêm os corpos da versão qualificada `b07570e`; a retomada mudou pesquisa e
suas notas. Consistência documental: 200 casos passaram e um skip anterior foi
conservado. Ruff passou. As alterações locais do humano e os ambientes congelados
foram preservados; a integração final usa avanço normal, sem reset ou rebase.

Consultas efetivamente realizadas em 12/10 têm data própria; fontes bloqueadas,
parcialmente recebidas ou não reabertas conservam datas e limitações anteriores.
Os modelos mantêm o corte de 09/10 e os preços suas referências nativas.
A revisão não recertifica disponibilidade PIT de 09/10, todas as fontes externas
ou uma reconciliação financeira completa, nem elimina lacunas de caixa,
financiamento, reservas, solvência, tracking e eventos condicionais.
Não transforma prazo contratual em recebimento ou conclusão de negócio.
O excesso NET inaugural permanece registrado; integridade não é conformidade.

Os recibos privados desta retomada ficam em
`.cdp/integracoes/risco-unidades/.cdp/estudos/APROFUNDAMENTO_85_12OUT/`;
as provas do portal ficam em `.cdp/qa-dashboard-publica/`.
O registro abaixo é o checkpoint parcial anterior, incluindo sua antiga
pendência de resposta, superada pelo pedido humano. Seus resultados de 156/85
permanecem históricos e não representam a entrega integral desta retomada.

## Dashboards e publicação das teses — checkpoint anterior em 12/10/2026

Pedido humano explícito: revisar e publicar as teses de todo o universo e oferecer
dashboards profissionais de cases/comparáveis e de risco/fatores. O desenvolvimento
foi qualificado no ramo `codex/cdp-dashboards-profissionais` e integrado em `main`;
a operação é exclusiva do executor
interno `.cdp/rotinas`, com gates manuais e limite conservado de doze notas por execução.

A revisão documental recebeu os 241 rascunhos, suas referências e modelos: 233 empresas
e oito ETFs, 229 iniciações e doze atualizações. Não alegou erro aritmético novo; encontrou
uma legenda de alpha relativo restrita a país × setor apesar dos fallbacks do modelo.
O código passa a rotular o grupo registrado, sem mudar valores nem históricos imutáveis.
O grupo estatístico do modelo e os peers econômicos do dashboard têm critérios distintos.
Lacunas, baixa convicção e disponibilidade histórica da pesquisa não comprovada continuam
explícitas; publicação não significa diligência integral concluída.

O fechamento preservado e a retificação editorial de Ultrapar foram publicados pelo fluxo
canônico em `11afdb8fa79cf8500f965f6b2650be01a4bbfadc`, com `push: true`,
`verify: ÍNTEGRO` e trava liberada. A retificação conserva os documentos originais e corrige
a descrição da ponta. Não houve repetição de decisão, MOC ou fechamento. O excesso de
exposição líquida inaugural permanece registrado; integridade não comprova conformidade.

As novas vistas são descritas em [DASHBOARDS.md](DASHBOARDS.md). Pesquisa publicada até o
corte do portal pode acompanhar um retrato quantitativo anterior, com datas próprias;
a narrativa não recalcula o modelo. Carteira registrada e proposta, risco diário e ex-ante,
memória da mesma semana, sinais e ausências permanecem separados. O executor adotou,
validou e publicou 156 notas distintas em treze lotes de até doze emissores:
144 iniciações e doze atualizações. Todas as execuções terminaram com
`verify: ÍNTEGRO`, push confirmado e trava liberada. O último commit operacional é
`67f1e219bad503198e7c44f4b691be7597ff810c`. As 168 notas físicas incluem doze
versões históricas preservadas; não representam 168 ativos com pesquisa atualizada.
A agenda final confirmou 85 rascunhos pendentes, nenhum obsoleto e integridade das
notas. O checkout do executor ficou limpo e a trava remota livre, com `id: null`.

A auditoria textual das 156 notas adotadas conferiu 4.056 citações, sem divergência
confirmada entre rascunho, original, FactBook formatado, Markdown, payload do site
e vínculo na trilha. É reprodução e custódia, sem recertificação integral das
fontes externas ou de sua disponibilidade histórica. Dois gaps de recepção
foram preservados; a conclusão usa 155 casos completos e a recepção individual
de `fatos.md` da Eztec, idêntico ao original nativo. O protocolo integral de
241 permanece pendente.

O calendário de `contexto/proximo_resultado` vem de fundamentals; o evento do
FactBook conserva o calendário do modelo. Há 39 contextos com campo ausente
embora a cobertura tenha evento e dez pares com datas não nulas diferentes.
Isso registra origens e cortes distintos, sem escolher uma data ou preencher
ausência. A consulta atual de fontes primárias conferiu os dez pares; os
catalisadores de resultado de Pan American Silver, First Majestic, Lithium
Argentina e Endeavour coincidem com os anúncios recebidos. Quatro fontes
confirmam somente teleconferência, sem inferir a divulgação na véspera. A SQM
tem calendário atual diferente da estimativa histórica do modelo; sua narrativa
não cita esse evento com data. O PDF ASUR foi recebido diretamente e seu corpo
confirmado, conservando a inconsistência do título nos metadados do documento.
A consulta atual não recertifica disponibilidade em 09/10.
Comunicado, resultado e conferência mantêm significados próprios. Eventual
mudança prospectiva de consumo do calendário exige revisão específica; não
retificar os originais por diferença de metadata.

O orçamento do [roteiro de cobertura](playbooks/COBERTURA.md) impede iniciar emissor
depois de 00:30 de Brasília. A operação respeitou o corte, sem iniciar um décimo
quarto lote. Foi solicitada ao humano uma extensão apenas desse orçamento, mantendo
gates, trava e limite de doze; a resposta permanece pendente. Não iniciar outro
emissor fora do orçamento sem essa resposta. A publicação integral das 241 teses
continua aberta; as 85 restantes mantêm a apresentação preliminar no portal.
A revisão de prontidão confirmou 77 empresas e oito ETFs, com todos os
rascunhos de 11/10, `mind: codex`, seções profissionais e hashes idênticos à
qualificação documental anterior. Os 85 payloads preservam `nota: null` e
o estado preliminar; não há sobreposição com as 156 adotadas. O vínculo
final aos fatos nativos e ao schema da execução exige novo `nota prepare`
e validação autorizados. A lista histórica do próximo lote não substitui
uma nova agenda nem autoriza a operação fora do orçamento.
A conferência HTTP do checkpoint recebeu o artefato do Pages `38199935749` e
comparou os 3.068 arquivos declarados: todos HTTP200, tamanho e SHA idênticos,
178.085.251 bytes, sem drift, com manifesto estável antes/depois. Foram
confirmados 241 ativos, 156 narrativas e 85 análises preliminares. É prova
deste checkpoint parcial, separada do protocolo de entrega integral.

A navegação pública de `67f1e219` confirmou manifesto, dados e interações em
desktop e celular. A inspeção dos pixels identificou uma falha móvel de leitura:
o CSS geral empilha as tabelas do risco e oculta seus cabeçalhos. A correção
restabelece a tabela semântica e uma região rotulada com rolagem de teclado,
restrita à apresentação desse dashboard. O navegador conferiu o antes/depois
em 1440×1000 e 390×844, com cabeçalhos legíveis, dados idênticos e scroll
contido. Os 136 testes únicos de risco, painel e site passaram; Ruff passou.
A fonte `267bf539803c520a57ed56480c1466dfd8a7cf17` concluiu a suíte
Linux `38202514379`: 4.711 casos únicos, 4.694 aprovados, dezessete ignorados,
nenhuma falha ou erro; Ruff e job operacional aprovados. Essa qualificação isolada não encerrou a entrega: a revisão independente encontrou
ambiguidades de unidades e de normalização, corrigidas na fonte final abaixo.
Naquele corte, o checkpoint público permanecia em `67f1e219`.

A correção final `b07570e386fdb60e1fba838142b1f11967e1fdb3`, desenvolvida no
ramo interno `codex/cdp-risco-unidades`, foi integrada em `main`; o
[PR 6](https://github.com/arielassayag/MarketSummary/pull/6) está integrado.
Os gráficos de mercado separam frações do patrimônio e coeficientes
Σwβ, com domínios próprios. Sensibilidades e limites de commodities aparecem
como coeficientes com quatro casas decimais, inclusive no painel tradicional,
na tabela do mandato, na metodologia e nos destaques. Os valores, limites,
estados dos gates e dados originais permanecem iguais. Os nomes visíveis de
países e fatores recebem rótulos em português, sem mudar suas chaves internas.
No quadro de conformidade, as verificações operacionais de beta e estilos
conservam a mesma unidade dos respectivos limites do mandato, sem porcentagem.

A participação fatorial do KPI conserva a decomposição sem ajuste κ_F; a memória
de grupos da mesma semana explicita κ_F, seu valor recebido e sua origem. A
interface avisa que essas normalizações não são diretamente comparáveis nem
parcelas complementares. Ausência de parâmetro ou de origem continua ausente,
sem atribuição presumida. Campos brutos de exposição também conservam sua
unidade de origem; não são convertidos automaticamente em porcentagem.

Nos cases, o critério local diz “Mesmo país ou região”, para representar os
agrupamentos regionais já usados em código. O retorno do modelo explicita que
é total e tem horizonte de doze meses. Composição dos peers, grupos estatísticos,
ordinais, dados e cortes não mudam. Os 182 testes únicos combinados de cases,
risco, painel e site passaram, sem falhas, erros ou skips; Ruff passou. A revisão
independente final foi encerrada sem novo achado material no recorte estático de
unidades e normalização. As prévias locais antes/depois receberam 60 capturas
em desktop e celular, sem erros de JavaScript ou transbordamento da página.
Os metadados prospectivos de apresentação foram identificados nas prévias;
valores financeiros e estados originais permaneceram iguais. Essa navegação
não substitui a conferência do build publicado da fonte final.

A suíte integral local Python 3.13.12 concluiu com 4.725 casos únicos: 4.708
aprovados, dezessete ignorados e nenhuma falha ou erro. Os IDs ignorados são
idênticos aos do baseline. Ruff passou; os 805 caminhos congelados conservaram
os hashes, com recepção física antes/depois. Esses resultados não são somados
aos testes focais nem à CI histórica. A consolidação deste registro é um delta
exclusivamente documental posterior ao terminal; código e testes conservam
os hashes qualificados e a documentação será conferida separadamente.

A [CI própria da fonte final](https://github.com/arielassayag/MarketSummary/actions/runs/38215854682)
foi recebida integralmente: 4.725 casos únicos, 4.708 aprovados, dezessete ignorados,
nenhuma falha ou erro; Ruff e o trabalho operacional aprovados. O checkout de teste
`5ec06411e4060a57e41e4768e30f92d1799136ce` tem a mesma árvore da fonte `b07570e`.
Os 805 corpos do recorte CDP, incluindo este registro na versão commitada,
corresponderam ao checkout; o relatório XML próprio e o artefato de testes foram
recebidos com seus hashes. Os resultados não foram somados aos da suíte local.

O [Pages da fonte final](https://github.com/arielassayag/MarketSummary/actions/runs/38229931289)
concluiu montagem, publicação e conferência no ar. O artefato `11737953049` foi
recebido por duas cópias independentes, com catálogo seguro, tamanho e hashes
conferidos: 3.070 arquivos físicos, 3.068 declarados no manifesto. A conferência
remota recebeu os 3.068 arquivos, todos HTTP 200, com tamanho e SHA iguais ao
artefato, total de 178.104.228 bytes. O manifesto conservou o hash
`cd9b5b0e0b5daf73b11c8ef79e90ca96d54891803e62ee5bd5bdfc82abac41d0`
antes e depois. São provas novas do checkpoint parcial de 156 narrativas e
85 análises preliminares, sem reaproveitar a publicação histórica de `67f1e219`.

A navegação pública da fonte final conferiu doze páginas, 161 controles e
67 capturas em desktop e celular, sem erros de JavaScript ou transbordamento da
página. As quatorze verificações recebidas permanecem nativas, sem injeção;
valores e limites foram comparados ao transporte original e à formatação Python
qualificada. As três exposições de commodities, a tabela de limites operacionais
e do mandato e seu campo no cartão também tiveram células vinculadas às origens.
Os dois falsos negativos do helper visual foram preservados: grafias distintas do
sinal de menos e o lowercase contextual de Σ no seletor. As correções ficaram
somente no protocolo privado, sem alteração adicional de produto ou dados.
As capturas de viewport não comprovam células fora do enquadramento. Um adendo
recebeu 32 imagens dirigidas dos quatorze checks e do mandato nos dois perfis;
elas foram conferidas fisicamente e inspecionadas. Sua execução terminou negativa
por um seletor genérico e não chegou à guarda celular posterior; esse limite
permanece preservado, sem promover o adendo a uma execução integral positiva.
Um suplemento móvel próprio conferiu a coluna Estado pelo cabeçalho recebido,
com alinhamento horizontal, geometria contida e alerta NET legível. Manifesto e
dados desse suplemento coincidiram com o nativo antes e depois; a página
conservou largura e extensão de 390 pixels, sem erros de JavaScript. As contagens
e limites dessas provas não são somados nem substituem a navegação integral.

Corte deste registro: 12/10/2026, 07:52 Brasília. Os dashboards de
[cases e comparáveis](https://arielassayag.github.io/MarketSummary/cases/) e de
[risco e fatores](https://arielassayag.github.io/MarketSummary/risco/) estão publicados
na fonte `b07570e`. Os 241 rascunhos foram revisados, mas a entrega integral das
teses continua aberta: 85 emissores aguardam adoção, validação nativa e publicação
oficial, além da resposta humana à extensão do orçamento solicitada. Não iniciar
outro emissor fora desse orçamento. Este encerramento documental posterior
conserva código e testes da fonte qualificada. Seus checks documentais são
separados da CI e da conferência pública de `b07570e`; uma CI automática
posterior não é presumida concluída.

A conferência nativa identificou duas falhas de apresentação: o transporte compacto
precisava ser expandido antes da vista de risco, e as origens de posições e risco
precisavam ser separadas quando havia fallback da mesma semana. Os testes causais
conservam os valores, sinais e ausências; o contraste dos cases também foi corrigido.
O Pages de `11afdb8` recusou a montagem, embora a verificação desse snapshot passe
nos ambientes locais privados com Python de séries distintas. A recusa não foi
contornada: o diagnóstico do site agora mostra todas as mensagens da verificação,
e a qualificação Linux ocorre em PR de desenvolvimento antes de integrar em `main`.
O primeiro job operacional Linux do PR identificou a recusa nas medidas recalculadas
do risco diário efetivo e sombra de 09/10; todos os outros componentes passaram.
A comparação literal recusou quatro diferenças finitas de uma ou duas ULPs,
quantificadas por código a partir dos pares completos do job Linux. A correção em
qualificação alinha apenas os seis derivados à política já usada no `DailyRisk`;
metadados, ausências e autenticação permanecem estritos. Não foi identificada a
operação de backend responsável por cada arredondamento; não há alteração dos anexos.
O job operacional Linux da correção passou integralmente. A suíte completa parou
no teste de ordem do aviso pré-inaugural de `renderRisco`: o link do dashboard havia
sido inserido antes da proteção. O link foi reposicionado após o retorno antecipado,
mantendo o teste existente. A nova CI `38184338879`, fonte
`7ef04a4d5574a735508ecff90774a9a70a7011d3`, concluiu integralmente em 11/10,
22:34 Brasília: 4.711 casos únicos, 4.694 aprovados, dezessete ignorados e nenhuma
falha ou erro. Ruff, livro real, rotinas, skills e portal de demonstração passaram.
A fonte foi integrada em `main` por avanço normal, sem force push. A execução
anterior que recusou a ordem da proteção permanece registrada como negativa,
sem soma de seus testes ao resultado final.

## Registro anterior das teses — 11/10/2026, 16:38 Brasília

O portal `8aea3f1` está publicado e foi conferido independentemente: 241 páginas,
233 empresas e oito ETFs; 727 arquivos HTTP200 com tamanho e SHA iguais ao
manifesto público. Há doze narrativas publicadas e 229 análises preliminares;
página disponível não equivale a pesquisa qualitativa concluída. A apresentação
já foi examinada em desktop e celular, com quatorze capturas, sem erros de
JavaScript ou transbordamento. O Pages concluiu em `38131073972`; a CI
`38131073961` concluiu com sucesso em 11/10, 09:20 Brasília.

A extensão de notas de ETFs `bfb4187` concluiu a suíte completa: 4.489 aprovados,
dezessete pulados e nenhum erro ou falha, 4.506 casos únicos. Ruff passou;
os 4.871 arquivos fixados e o commit permaneceram idênticos. A correção temporal
`13cfece` concluiu sua suíte completa: 4.490 aprovados, dezessete pulados e
nenhum erro ou falha, 4.507 casos únicos. Ruff passou; os 4.875 arquivos fixados
e o commit permaneceram idênticos. Não há soma de execuções focais sobrepostas
nem promoção da qualificação de outra frente privada.

O ramo documental `codex/cdp-pesquisa-lote-2` tem 241 rascunhos individuais
entregues: 233 empresas e oito ETFs. Não há ativo do universo sem documento.
O índice de lotes em [notas/README.md](notas/README.md) registra os ativos,
fontes e limites relevantes. Os textos mantêm hipóteses específicas, contraponto,
monitoramento, visão neutra, baixa convicção e lacunas próprias. A preparação
individual está completa; diligência integral e publicação qualitativa continuam
abertas. Rascunho validado não é nota publicada nem altera o FactBook.

Os 241 rascunhos passaram na validação e renderização, com todos os campos
profissionais conferidos. As doze notas históricas e os 4.122 arquivos
operacionais permaneceram idênticos; o limite continua em doze por execução.
Os testes de notas, ETFs, teses por ativo, agenda, documentação e site tiveram
286 aprovados, um pulado e nenhum erro ou falha, em 287 casos únicos. Ruff
e a conferência de espaços passaram. A diligência integral e a adoção das
novas notas pelo executor permanecem pendentes.

As oito pesquisas de ETFs receberam documentos oficiais de estratégia e regras.
Os prospectos resumidos distinguem amostragem, replicação, concentração,
instrumentos auxiliares, custos e direitos do cotista. O EPU considera vínculo
econômico com o Peru além da classificação nacional; o ILF tem universo
contratual próprio, sem representação equilibrada de toda a região. O BOVA11
informa reinvestimento dos rendimentos e comparação contratual em reais;
seu regulamento recebido é histórico, com vigência atual ainda não comprovada.
As permissões contratuais não comprovam operações efetivamente realizadas.

Marcopolo, Tupy, Randon, Simpar, Movida, Vamos, Mills e CVC acrescentam
análise de mobilidade, frota e serviços. Compass, Cosan, EcoRodovias, Engie,
GPS, Orizon, Rumo e Sanepar acrescentam infraestrutura, holdings e serviços.
Os documentos distinguem caixa original e gerencial, juros, fornecedores,
antecipações, construção, recursos restritos e direitos de sócios. A data de
publicação dos documentos da CVC permanece ausente, sem inferência a partir
da revisão. Divergências entre texto e tabela são preservadas.

B3, Banco do Brasil, BTG, Embraer, Equatorial, Itaú, Localiza, Nu, WEG, XP,
Pan American Silver e Hudbay receberam novas versões documentais com todos
os complementos profissionais de empresas. As notas históricas permanecem
preservadas. A conferência visual do Itaú confirma projeção menor de serviços
e seguros, com demais linhas mantidas. Nu tem recompra efetiva em tesouraria;
Embraer separa adiantamentos, crédito tributário extraordinário e Eve. Caixa
atribuível de participação e recursos restritos de projetos não foram tratados
como liquidez livre da controladora. Bancos conservam limites de capital
regulatório e a qualificação própria das frentes experimentais.

Ânima, Cogna, Ser Educacional, Bemobi, Intelbras, LWSA e TOTVS acrescentam
análise de educação, produtos e plataformas. Os textos preservam modalidades
reclassificadas, calendários públicos e perímetros de aquisição; volume de
pagamentos não equivale à receita ou caixa próprio. Liquidez restrita, recursos
de repasse, juros e obrigações de arrendamento conservam suas definições.
O conjunto de 213 rascunhos passou na validação e renderização, preservando
as doze notas históricas e os 4.122 arquivos operacionais; o limite permanece
em doze por execução. Os testes documentais citados abaixo qualificam o
conjunto anterior e o código inalterado.

Alpargatas, Grendene, Vulcabras, Vivara, Natura, PetzCobasi, Grupo SBF e
Smart Fit acrescentam análise de marcas, canais e serviços. Os estudos
preservam comparativos pro forma, perímetros, direitos de terceiros e
financiamento. Alienação contratada, aquisição concluída e saldo condicionado
têm estados próprios. O conjunto de 206 rascunhos passou na validação e
renderização, preservando as doze notas históricas e os 4.122 arquivos
operacionais; o limite permanece em doze por execução. Os testes documentais
citados abaixo qualificam o conjunto anterior e o código inalterado.

Assaí, GPA, Grupo Mateus, Magalu, Renner, C&A, Riachuelo e Azzas acrescentam
análise de varejo e capital de giro. A homologação do GPA tem limites
judiciais explícitos; a reorganização da Azzas continua condicional.
As bases pro forma, reapresentações, antecipações e juros preservam suas
definições. A redução do guidance de receita da Renner não se estende
a métricas sem revisão comprovada. O conjunto de 198 rascunhos passou
na conferência, preservando as doze renderizações históricas e os 4.122
arquivos operacionais. Os testes documentais registraram 286 aprovados,
um pulado, nenhum erro ou falha, em 287 casos únicos; Ruff passou.

Os novos estudos incluem bancos e seguros mexicanos, imóveis e concessões,
energia, metais e petroquímica. A análise distingue oferta autorizada e liquidada,
reservas e produção, crescimento orgânico e aquisição, caixa restrito e recursos
não sacados. As medidas por certificado, ação e equivalente metálico preservam
suas bases; resultados de minoritários não são presumidos atribuíveis ao titular.
Fatos posteriores ao trimestre não são incorporados retrospectivamente ao modelo.

O lote seguinte inclui Aeroméxico, Volaris, Bimbo, Alsea, Chedraui, Gruma e
Sigma Foods. As narrativas examinam frota, manutenção, canais, produtividade,
integração e capital; preservam bases comparáveis e a diferença entre dividendos
programados e pagos. A consulta pública dos documentos foi realizada; bloqueios
de download continuam descritos como ausência de cópia local, sem contorno.

Carso, Genomma, Kimber, Megacable e Televisa completam a pesquisa mexicana.
Os estudos distinguem lucro financeiro, produtividade, investimento, base de
clientes, capital conversível e liquidez efetivamente disponível. O relato de
Genomma tem uma inconsistência de período explícita, sem correção da fonte.
Alienações concluídas e projetos sujeitos a autorização têm estados distintos.

ABC Brasil, Pine, Inter, PicPay, Banrisul e Bradesco acrescentam leitura de
retorno por ação, safras, provisões, capital e transmissão ao acionista. A janela
dos recibos do Inter ainda está aberta; PicPay tem projeções que excluem a
seguradora adquirida, sem direção agregada classificada. O crédito de ações
subscritas do Bradesco e o pagamento de proventos conservam datas futuras.
O custo da folha adquirida e as reversões do Banrisul têm análise própria.

BB Seguridade, Caixa Seguridade, Porto, IRB e Bradsaúde acrescentam análise de
subscrição, rendimento das reservas, bases contábeis e capital por entidade.
Reversões de provisão, recompra para remuneração e capacidade hospitalar futura
não são promovidas a melhoria operacional ou caixa livre. Bradsaúde mantém
lacuna crítica de base por ação após a reorganização; proventos e vencimentos
posteriores à consulta conservam seus estados. Projeções existentes sem direção
de revisão comprovada permanecem não determinadas.

Alupar, Auren, Axia e Energisa acrescentam análise de remuneração das redes,
margem realizada e caixa depois de investimento e dívida. Resultado societário
e regulatório não são intercambiáveis; recursos restritos e minoritários têm
leituras próprias. O protocolo posterior da CESP não confirma fechamento
societário, e a data passada de dividendos da Alupar não comprova crédito.
Axia preserva estados divergentes de Três Irmãos na fonte; Energisa mantém
projeções com estados diferentes, sem direção agregada classificada.

Taesa, ISA Energia, CPFL e Eneva acrescentam teses de transmissão e energia
integrada. Lucro regulatório e societário, passagens de encargos e contribuição
excepcional de seguro têm leituras distintas. A dívida e a aferição contratual
anual da ISA exigem conciliação própria; oferta liquidada e transferência de
ativos posterior ao trimestre preservam suas datas. A divergência de bases da
geração da CPFL continua explícita. Eneva distingue venda concluída, permuta
condicional e opção cancelada, sem antecipar receita ou recebimento recorrente.

Petrobras, PRIO, Brava e PetroReconcavo acrescentam análise de produção,
custo completo e retorno depois do reinvestimento. O fluxo da política de
remuneração da Petrobras precede obrigações de arrendamento; subvenção
reconhecida não comprova recebimento. PRIO distingue comunicado operacional
preliminar e recursos prospectivos de resultado e reservas. Brava documenta
controle concluído e início de produção em estabilização. PetroReconcavo
mantém processamento contratado, derivativos liquidados e pagamentos
programados em suas bases e datas próprias.

Vale, CSN, CSN Mineração e Bradespar acrescentam análise de custo completo,
reposição, reparação e transmissão de valor. O fluxo gerencial da CSN contém
financiamento; propostas e term sheet não comprovam alienação concluída.
Volume e custo da CMIN têm revisões diferentes, sem direção agregada presumida.
Bradespar e Vale descrevem a dívida expandida com períodos divergentes;
o estudo preserva a lacuna. Equivalência e provento programado não comprovam
recebimento pela holding. O conjunto passou por validação nativa e preservou
as notas históricas; os testes documentais tiveram 273 aprovados e um pulado,
274 casos únicos, sem erro ou falha. A CI de `8535bbb` concluiu com sucesso
em `38139742971`; isso não publica as novas narrativas.

Suzano, Klabin, Usiminas e GOAU acrescentam análise de florestas, manutenção,
custo entregue e transmissão de caixa. Ativos biológicos e medidas ajustadas
não equivalem a recursos distribuíveis. Klabin preserva o fluxo livre negativo
antes de ajustes; a melhora do EBITDA da Usiminas contém itens extraordinários
e não se replica integralmente no caixa. GOAU distingue holding e consolidado,
minoritários e equivalência; divergências do release sobre lucro por ação e
identificação do conselho permanecem explícitas. Aquisição liquidada, programa
autorizado, cancelamento aprovado e projeto futuro têm estados próprios.
O conjunto de 157 rascunhos passou na validação nativa; os testes documentais
tiveram 273 aprovados e um pulado, 274 casos únicos, sem erro ou falha.

Aura, Ero, Sigma Lithium e CBA acrescentam leitura de produção econômica,
estoques históricos, streaming, energia e custo completo. Aura distingue
produção preliminar, proteção liquidada, recebimento parcial e frota condicional.
Ero preserva a propriedade atual de Furnas e os limites dos recursos inferidos.
Sigma mantém prejuízo trimestral, capital de giro negativo, deficiências
materiais de controles e obrigações do TAC explícitos; retomada anunciada não
comprova cumprimento integral. CBA separa risco sacado, juros capitalizados,
novação de UBP e mudança de controle condicional. O conjunto de 161 rascunhos
passou na validação nativa; os testes documentais tiveram 273 aprovados e um
pulado, 274 casos únicos, sem erro ou falha.

Braskem, Unipar, Ultrapar e Vibra acrescentam análise de ciclo industrial,
distribuição, estrutura de capital e caixa disponível. Braskem preserva a
incerteza relevante de continuidade operacional, os direitos por classe e o
alcance limitado da decisão judicial sobre a recuperação extrajudicial; OPA
lançada não comprova liquidação. Unipar distingue ajustes e produção própria;
Ultrapar separa consolidação, minoritários e risco sacado. Vibra mantém a
pressão sobre Comerc e o pagamento de JCP declarado para prazo posterior à
janela anual da nota. O conjunto de 165 rascunhos passou na validação nativa;
os testes documentais tiveram 273 aprovados e um pulado, 274 casos únicos,
sem erro ou falha. As doze renderizações históricas e os arquivos operacionais
permaneceram idênticos.

Cury, Direcional, Eztec, Plano&Plano e Tenda acrescentam análise de safras,
repasses, crédito direto e capital. Vendas, receita por avanço de obra e caixa
têm etapas próprias. Cury preserva a prévia com repasses menores; Direcional
separa cessões e confirma integralização indicada no encerramento da oferta.
Eztec documenta locação assinada com vigência conforme entrega, enquanto
Plano&Plano mantém recebimentos pendentes e inconsistência de margem na fonte.
Tenda preserva direções diferentes das projeções por segmento e mudança da
metodologia de margem a apropriar. O conjunto de 170 rascunhos passou na
validação nativa, preservando as doze notas históricas e os arquivos operacionais.
Os testes documentais, de teses e do site tiveram 286 aprovados e um pulado,
287 casos únicos, sem falha ou erro. Ruff passou.

MRV, Moura Dubeux, JHSF, ALLOS, Iguatemi e LOG acrescentam análise de imóveis,
locação e direitos econômicos. A prévia da MRV tem caixa ajustado e dívida
construída por liquidações; recebimento diferido permanece distinto de caixa.
Moura Dubeux mantém cessões com exposição retida e consumo operacional.
JHSF examina cotas, swap relacionado e reconhecimento da venda ao fundo;
a identificação inconsistente do fluxo gerencial permanece explícita. ALLOS
foi consultada por documento público da CVM, preservando a falta de reconciliação
integral do ITR. Iguatemi separa bases recorrente e pro forma. A venda concluída
da LOG tem dinheiro, cotas e parcelas futuras, sem antecipar recebimento.
A conferência conjunta validou os 176 rascunhos, preservando as doze notas
históricas e os 4.122 arquivos operacionais. Os 287 casos únicos de notas,
teses, agenda, documentação e site concluíram com 286 aprovações, um caso
pulado e nenhuma falha ou erro; Ruff e a conferência do diff passaram.
A CI documental `38148284737`, do commit `6c0e62a`, concluiu com sucesso
em 11/10, 13:17 Brasília. Essas qualificações não publicam as novas narrativas.

Rede D’Or, Hapvida, Fleury, Hypera, RD Saúde, Pague Menos e Oncoclínicas
acrescentam teses de saúde. Bases contábeis e gerenciais mantêm identidades
próprias; recebíveis futuros e reservas regulatórias não se tornam caixa livre.
Fleury preserva a consolidação inicial da Femme; RD Saúde separa alienação,
parcela recebida e DIFAL condicional. Pague Menos distingue dívida convencional
e dívida com antecipações. A incerteza relevante de continuidade operacional
da Oncoclínicas, a recuperação em negociação e a retificação do requerimento
arbitral permanecem explícitas. O prazo de adesão informado no ITR termina
na data da consulta, sem conclusão presumida; as projeções hipotéticas não
são guidance. A conferência validou os 190 rascunhos, preservando as doze
notas históricas, os 4.122 arquivos operacionais e o limite de doze por execução.
Os testes tiveram 287 casos únicos: 286 aprovados, um pulado e nenhuma falha
ou erro. Ruff e a conferência do diff passaram. Qualificação não é publicação.

A pesquisa distingue resultado recorrente, medidas gerenciais, inflação, moeda,
capital por entidade e recursos atribuíveis ao acionista. Reorganização anunciada,
transferência concluída e recebimento de caixa têm estados diferentes. Os bancos
argentinos preservam norma local, bases de retorno e reconhecimento de crédito;
os chilenos separam inflação, tesouraria, provisões específicas e capital. A
presença de Bci Group entre acionistas diretos não comprova conclusão de todas
as etapas. Itaú Colombia tem eventos posteriores ao trimestre que não são
incorporados retrospectivamente àquelas demonstrações. Consulta atual não
comprova posse histórica ou incorporação dos dados ao modelo.

JBS, MBRF, Minerva, M. Dias Branco, São Martinho, SLC e 3tentos acrescentam
análise de proteínas, indústria de alimentos e ciclo agrícola. As teses distinguem
resultado ajustado, valor justo, capital de giro e caixa após custo completo.
JBS preserva o perímetro atual, unidade dos recibos e joint venture condicional;
MBRF mantém a oferta cancelada e a contribuição futura da Sadia Halal.
São Martinho conserva calendário da safra e teste anual dos índices; SLC separa
terras já operadas, aquisição, arrendamento e produtividade. A dispensa contratual
da 3tentos tem prazo e critérios próprios. Datas, metadados e cabeçalhos
divergentes das fontes não foram corrigidos. A conferência conjunta validou os 183 rascunhos, preservando as doze notas
históricas, os 4.122 arquivos operacionais e o limite global de doze por execução.
A suíte documental teve 287 casos únicos: 286 aprovados, um pulado e nenhuma
falha ou erro; Ruff e a conferência do diff passaram. As novas narrativas
continuam sem publicação.

O escritor permanece `.cdp/rotinas`, com limite global de doze ativos por execução.
As doze automações nativas permanecem ACTIVE no projeto atual. Um rascunho de
domingo mantém sua data na fila posterior; só uma nota publicada entra num
retrato com corte compatível. Não se publica rascunho diretamente no site.
Reconciliação financeira, direitos de capital e projetos continuam pendentes.
A integração qualificada anterior está em `main` e no remoto `8aea3f1`; este
lote documental concluiu 274 casos únicos, um pulado e nenhuma falha ou erro,
além de Ruff sem problemas. Os rascunhos novos são entregues neste commit,
sem adoção ou publicação operacional.
Os cinco arquivos herdados com alterações humanas e a venv H5 permanecem
preservados. A operação local de 09/10 e as frentes privadas abaixo continuam
separadas, sem nova decisão, repetição MOC ou escrita operacional.

## Páginas de tese por ativo — desenvolvimento em 11/10/2026

O ramo `codex/cdp-portal-teses`, em `.cdp/integracoes/portal-teses`, implementa um
índice pesquisável e documentos HTML, Markdown e JSON por ativo. A montagem local
produziu 241 páginas: 233 empresas e oito ETFs, com 12 narrativas publicadas e
229 análises quantitativas preliminares. As datas e lacunas da nota e do modelo
permanecem distintas. Notas futuras podem aprofundar competição, qualidade do
lucro, capital, percepção variante, contraponto e monitoramento com evidências
validadas. Referências e limites: [TESES_ATIVOS.md](TESES_ATIVOS.md).

Os 64 casos focais iniciais passaram; a revisão documental seguinte teve
282 aprovados e um pulado, sem somar focais sobrepostos. Ruff passou.
A prévia foi conferida com links e hashes válidos e revisada em desktop/celular
para índice, narrativa, análise preliminar e ETF; o transbordamento de fontes
longas foi corrigido. As fórmulas e projeções do modelo foram incluídas.
A primeira suíte ampla interrompeu porque o renderizador foi editado durante
um replay: a guarda recusou a mistura de versões. A fonte será fixada antes
da nova ampla; nenhuma falha de cálculo financeiro foi estabelecida por esse
negativo. A suíte completa do ramo `7032a51` concluiu com 4.479 aprovações e dezessete pulados,
sem falhas ou erros; Ruff passou e os 4.861 arquivos da fonte fixada permaneceram idênticos.
A integração avançou `main` sem incluir outras frentes privadas. O Pages confirmou
a publicação em `38125611769`; a conferência independente no ar está em andamento.
Esta entrega não escreve no livro,
não altera a operação de 09/10 e não certifica as frentes privadas anteriores.
As pesquisas qualitativas dos demais ativos e o fluxo editorial específico
de ETFs continuam abertos; página disponível não equivale a tese concluída.


## Pesquisa qualitativa de ETFs — extensão em 11/10/2026

O ramo `codex/cdp-notas-etfs`, em `.cdp/integracoes/notas-etfs`, acrescenta os ETFs com
modelo íntegro à fila canônica de notas. Conserva o limite global de doze ativos por
execução e o escritor exclusivo `.cdp/rotinas`; não cria disparos adicionais. O briefing
usa fatos nativos do ETF e separa produto, exposição, custos e aderência ao índice.
Datas do preço, modelo, publicação e consulta continuam distintas. A comparação com
ILF não se apresenta como aderência ao índice contratual; não há guidance empresarial.

Foram entregues oito rascunhos datados de 11/10 para ARGT, BOVA11, COLO, ECH, EPU,
EWW, EWZ e ILF. As páginas públicas dos administradores foram consultadas, as hipóteses
são condicionais e as lacunas contratuais e de negociação estão explícitas. Fontes sem
data de publicação usam `null` e a data real da consulta. Todos os rascunhos passaram
no schema e na verificação em memória com os fatos recebidos. Isso não publica no livro,
não comprova posse histórica dos documentos e não encerra a diligência contratual.

A conferência real corrigiu duas diferenças que o ambiente sintético não reproduzia:
o retrato pode ser posterior à data do preço, respeitado o corte da nota, e a identidade
do mercado vem de `manifest.snapshot_id`. Houve 251 aprovações e um pulado na verificação
focal posterior, sem somar execuções sobrepostas. A fonte final será fixada antes da
suíte completa; testes finais, integração e publicação ainda estão pendentes.

A cobertura qualitativa permanece incompleta: oito rascunhos são entrega de pesquisa,
não notas publicadas. O portal incorpora narrativas apenas da trilha íntegra e compatíveis
com o corte do retrato. A operação local de 09/10 continua separada desta entrega.

## Segundo lote de pesquisa — 11/10/2026

O ramo `codex/cdp-pesquisa-lote-2`, em `.cdp/integracoes/pesquisa-lote-2`, acrescenta
Fortuna Mining, StoneCo, Telefônica Brasil e Cemig aos rascunhos. As hipóteses próprias
tratam de financiamento e execução de minas, monetização com risco de crédito,
retorno das redes após reinvestimento e transmissão de caixa sob controle estatal.
O estudo de Fortuna incorpora a atualização operacional pública de 07/10 e distingue
produção de retorno dos projetos. Stone separa orientação de lucro ajustado básico da
reconciliação diluída. O perfil da Vivo contém referência operacional posterior à data
do rodapé; consulta atual não comprova publicação histórica. Cemig mantém evento de
controle não confirmado fora da hipótese-base.

Os textos não calculam números, não alteram modelos e não publicam no livro. A
reconciliação financeira completa e a pesquisa dos demais ativos permanecem abertas.
A primeira tentativa do arquivo Cemig excedeu o limite textual de um risco; o texto
foi condensado, sem mudar o schema. O portal `7032a51` foi conferido independentemente
no ar: 241 ativos, 727 arquivos com hashes válidos, oito páginas reais em desktop e
celular, quatorze capturas, sem erros de JavaScript ou transbordamento. A extensão ETF
e a correção temporal continuam em suítes amplas com fontes fixadas.

## Pesquisa de empresas entre pregões — desenvolvimento em 11/10/2026

O ramo `codex/cdp-pesquisa-empresas`, em `.cdp/integracoes/pesquisa-empresas`, entrega
quatro rascunhos: Ambev, Gerdau, Itaúsa e Copel. As hipóteses distinguem monetização de
marcas, normalização do ciclo do aço, transmissão de valor da holding e remuneração dos
investimentos de energia. Fontes públicas de RI e lacunas específicas acompanham os
textos; visão neutra e baixa convicção não certificam a diligência como concluída.

A leitura real revelou que o preparo antigo das notas de empresas recusava o retrato de
09/10 por comparar sua data com a dos preços de 08/10. A correção usa a conferência de
corte já existente na pesquisa, preservando preço, origem, conclusão e conhecimento.
O instante selado do modelo permanece no contexto; o relógio corrente apenas confere
admissibilidade. Não muda cálculo de valuation nem a guarda padrão da decisão semanal.

Os 123 casos da primeira conferência válida tiveram 108 aprovações e quinze pulados,
sem falhas ou erros. Um teste inicial negativo decorreu de escopo incorreto de três
asserções do próprio teste; foi corrigido mantendo as recusas temporais. A verificação
seguinte inclui adoção, validação e retomada de uma publicação interrompida num livro
temporário com dados simulados: 335 casos únicos, com 319 aprovados e dezesseis pulados,
sem falhas ou erros. Os negativos intermediários usaram uma nota automática sem as
fontes exigidas e um domínio de teste recusado; os dados da fixture foram corrigidos,
sem afrouxar os validadores. A suíte ampla deste ramo ainda não concluiu.

Os oito rascunhos de ETFs e os quatro de empresas não são notas publicadas. O portal
continua usando apenas narrativas da trilha íntegra e compatíveis com o corte do retrato.
A operação de 09/10, as frentes privadas antigas e a qualificação da raiz continuam
separadas desta entrega. A pesquisa das demais empresas permanece na fila canônica.

## Estado corrente — 10/10/2026, 10:14 Brasília

A fonte pública observada nesta recepção é `36f256aa63332b4f3cdc5e2d7763cd9d604c3faf`.
CI36f concluiu em12:09:50UTC, com JUnit real recebido:4.448 aprovados,
17 pulados e zero falhas/erros; Pages, cinco corpos HTTP200/hash e interface
confirmados. O portal mantém o retrato anterior ao fechamento local09/10.

O ramo `codex/cdp-guardas-enel-bancos` recebeu e qualificou27 caminhos:
pacote documental Enel anual opt-in, duas guardas owners bool exato, oito
regressões e passagens documentais JBS/BCRA/Rumo. AMPLA22 terminou
em13:11:31UTC:4.458 aprovados,17 pulados,4.475 IDs únicos,zero falhas/erros/
xfail; Ruff0. ROOT conferiu XML/contagens,4.858 fontes SHA literais, M6
integral de book/data/reports/artifacts do checkout e cinco alterações
herdadas da raiz. Nenhuma adoção financeira ou alteração no livro oficial.

Depois do terminal, apenas esta passagem e o adendo BCRA foram atualizados.
O código testado permanece literal; a consistência documental focal ainda
será conferida antes do commit. Integração e push normais autorizados pela
passagem, sujeitos à conferência da nova CI/Pages; não estão antecipados aqui.

Enel mantém empréstimos/arrendamentos separados, contexto anual recebido e
recusa de escrita relativa no qualificador. A composição financeira e o
carregador operacional continuam inativos; pacote técnico não encerra G19.
As guardas owners recusam entradas que não sejam bool antes de política/I/O;
não habilitam automaticamente recepção observada, CLI ou snapshot financeiro.

Os estudos JBS preservam divergências primárias de capital, tesouraria, EPS
e grão; nenhuma quantidade escolhida. Rumo conserva condições do aditivo,
sem confirmar instauração/cumprimento, compensação ou dívida zero; corpo
Portaria648 ainda ausente. Adendo BCRA novo recebeu revisão independente:
Supervielle declara não antecipação em31/12/2020 e aplicação nas demonstrações
31/03/2021, distinguindo vigência01/01/2021 e comparativos reexpressos. Fonte é
comunicado de resultados, sem nova confirmação por nota auditada. Galicia
permanece desconhecido; “Early Adopter” no relatório é programa da ONU.
B6 parcial e pontes de NI/owners/período não qualificadas.

Custódia bancária integral privada recebida:2.897 cópias físicas,3.257 registros
do índice com corpo e339 sem corpo; quatro chaves RI necessárias ausentes.
Política de disponibilidade não ativada; ausências não viram zero. Não houve
API financeira ou uso desses corpos no modelo pela etapa de custódia.

MOC permanece privado. Fonte original15 encerrada negativamente: uma geração
sintética integral,13 corpos/11 quadros recebidos, derivado/macros/snapshot
não persistidos. Revisão documental independente recebida com três IDs
próprios finais PASS, preservando diagnóstico inicial de um ID. Reabertura
novo adapter delimitada está em implementação a partir dos corpos arquivados,
sem novo gerador: frequência será reconstrução explícita, macros serão novos
insumos derivados e não se promete identidade do grafo anterior. Nenhuma
transição D0/D1, modelo, solver, Store ou escritor adotado por esta etapa.
DADOS SIMULADOS; nenhum PIT ou efeito econômico qualificado.

As12 rotinas estão ACTIVE no projeto atual AInotes/seçãoCDP, seis famílias,
executor interno `.cdp/rotinas`. Auditoria final13:06:03UTC recebeu TOMLs,
nomes/horários/procedimentos e confirmou ausência de duplicatas/divergências;
nenhuma alteração indicada. Arquivos nativos permanecem no diretório global
do Codex. Configuração não certifica disparo futuro. Quadro resumido em
`.cdp/TAREFAS.md`, agenda em `.cdp/AGENDAS.md`, história preservada.

Fechamento09 local e não publicado; net excede±1%, BOOKEDseq30 local.
Integridade não demonstra conformidade financeira. Retificação Ultrapar é
editorial; não repetir decisão/MOC/diário. Instrução preparada e não enviada
 ao chat executor, sem autorização direta de contato recebida.
Bancos/IAS29, EPS/ARS, JBS/G13, Enel/G19, FCFF/concessões, calibração eE1/E2
permanecem na fila P0. Recibos em `.cdp/validacoes/20261010-integracao-22/`
e `.cdp/revisoes/20261010-recepcoes-root/`. Preservados executor e arquivos
herdados; desenvolvimento não grava mercado/livro/relatórios/artifacts oficiais.

## Registro histórico anterior — 10/10/2026, 09:05 Brasília

Fonte pública confirmada: `36f256aa63332b4f3cdc5e2d7763cd9d604c3faf`.
Notas anuais DFP CVM integradas por a123866; passagem documental JBS por36f.
AMPLA21:4.447 aprovados/17 pulados,4.464 IDs únicos, zero falhas/erros/xfail;
Ruff0 e4.839 fontes SHA literais. Push normal, Pages36f, cinco corpos públicos
HTTP200/hash e abas Visão geral/Risco/rodapé confirmados. CI36f permanece em
execução na consulta12:00:19UTC; terminal/JUnit pendentes. O portal conserva
retrato ex-ante09/10 com preços08/10, sem o fechamento local.

As12 automações estão ACTIVE no projeto atual do Codex, executor exclusivo
`.cdp/rotinas`; seis famílias em `.cdp/AGENDAS.md` e quadro em `.cdp/TAREFAS.md`.
Views nativas08:49UTC e configurações TOML reconferidas11:30UTC. Os arquivos
nativos de agendamento continuam no diretório global do Codex. Configuração
não certifica execução futura. Clone externo substituído pelo executor interno.

No ramo `codex/cdp-guardas-enel-bancos`, duas APIs de owners receberam guarda
bool exato antes de truthiness, política e I/O. Oito IDs autorais PASS/oito
falhas causais no baseline; quatro independentes PASS/uma falha causal.
True/False/default pelo par somente até fronteiras pré-I/O. ROOT recebeu8618
paths M6; três destinos aplicados realmente e581 corpos literais reconferidos.
Nenhuma habilitação nova de CLI/snapshot, sem adoção IAS29 ou financeira.

Enel V1c recebeu seis controles autorais PASS/baseline2PASS4FAIL e três novos
independentes PASS/baseline2PASS1FAIL. Famílias/rodadas permanecem separadas.
ROOT recebeu96943 paths M6 autorais e128259 no recibo independente. Reparo
recusa open relativo str/bytes antes de resolução; negativos exigem recusa
interna e corpo M6 intacto, positivos absolutos privados permanecem permitidos.
Limitação temporal dos links próprios capturados só depois explícita.
Mesma wheel financeira, sem repetir composição. Cumulativo20 destinos aplicado
realmente no ramo; todos os corpos são literais e somente20 deltas do patch.
Loader/default operacional continuam inativos; G19/P0/PIT não encerrados.

Três estudos documentais receberam revisão independente: JBS DFP2025/Item16E,
BCRA A7211/A7222 e Quinto Termo Malha Oeste/Portaria648. ROOT recebeu218 paths
M6 da revisão e290 da passagem portátil; três documentos aplicados literalmente
no ramo. JBS preserva o corpo anterior6101B. São sete passagens aceitas2/2/3.
Abertura de tesouraria ausente e rollforward não autenticado; nenhuma quantidade
JBS escolhida. Opção por banco desconhecida. Condições4.1/7.5/18.1 Rumo
preservadas; Portaria648 tem título/link de catálogo, corpo DOU403/502 pendente.
Sem compensação, dívida zero, adoção econômica ou certificação de posse/PIT.

Suíte ampla22 deste conjunto ainda não iniciada. Plano fechará a fonte integral,
27 caminhos previstos, cinco alterações herdadas ROOT e M6 antes/depois de
book/data/reports/artifacts do checkout. Não declarar commit/main/push/Pages
ou aprovação ampla dos candidatos antes do terminal e recebimento real.

MOC B permanece negativo:25 alvos com quantidades zero, nenhum trade. Store
recebeu aceite focal independente de quatro IDs finais, sem positivo econômico.
Novo domínio recebeu plano ROOT(1969 paths M6); receita antiga contém fontes
posteriores ao corte15. Autorizada uma geração sintética integral15/seed7,
sem prepare/build/modelo/solver/booking/escritor. Bootstrap ainda tem negativas
mecânicas preservadas, antes da entrada efetiva do gerador; reparo restrito a
anotações/construtores estruturais autenticados. Não existem barras16/19 nessa
receita; D0/D1 seguem recusados até origem posterior coerente. DADOS SIMULADOS.

Fechamento09 local e não publicado: net fora de±1%, BOOKEDseq30 no sufixo local.
Integridade não demonstra conformidade financeira. Retificação Ultrapar é
editorial; não repetir decisão/MOC/diário. Instrução revisável continua não
enviada ao chat executor, sem autorização direta de contato recebida.

Bancos/IAS29, EPS/ARS, JBS/G13, Enel/G19, FCFF/concessões, calibração e E1/E2
permanecem na fila P0. Executor3c27 e cinco alterações herdadas ROOT preservados.
Desenvolvimento não altera livro, mercado oficial, relatórios ou artifacts.
Recibos atuais em `.cdp/validacoes/20261010-integracao-22/` e quadro interno.

## Registro histórico anterior — 10/10/2026, 06:44 Brasília

A fonte publicada confirmada é `603e283f4605d8711d994bbe4480a97f0ccbf894`.
Seu reparo de quatro olhos recebeu AMPLA20: 4.429 aprovados, 17 pulados,
zero falhas/erros/xfail; 31 casos autorais e 12 independentes separados.
Push normal, Pages e cinco corpos públicos HTTP200/hash confirmados. Rodapé e
Risco mostram603e, ex-ante e preços até08/10; Risco em390px sem overflow global.
Delta JSON frente a21bc somente tempos/hashes/vínculos de código; cobertura
literal. CI603e concluiu com sucesso: JUnit real recebido, 4.429 aprovados,
17 pulados e zero falhas/erros. CI21bc também concluiu e seu JUnit foi recebido.

O leitor opcional de comparativos CVM recebeu vínculo a notas anuais DFP:
HTML público com PDF incorporado, SHA/recibo HTTP separado do PDF, página/
âncora e célula bruta ligados ao mesmo NSD. A URL exige lexemas de identidade
brutos, e o tipo DFP do ZIP chega ao vínculo: ITR não recebe notas grupo412/doc4.
RI com PDF direto e ITR sem contexto preservam os resultados. Default comparativo
continua inativo; não há seleção ou aprovação financeira. V1 teve6 falhas de
query entre38 IDs próprios; V2 corrigiu a query com12 casos portáteis, mas a
revisão independente confirmou vínculo DFP–ITR indevido (1 falha/6 passes).
V2b recebeu6 casos autorais e5 independentes aprovados; baselines causais e
negativas preservadas sem somar rodadas. Transposição no checkout interno
`.cdp/integracoes/cvm-notas`: módulo e dois arquivos de regressão portáteis.

AMPLA21 terminou em10/10,09:41:02UTC: 4.464 IDs únicos, 4.447 aprovados,
17 pulados, zero falhas/erros/xfail; Ruff0 e4.839 fontes SHA literais antes/depois.
ROOT recebeu JUnit/terminal e reconferiu a fonte. Esta passagem posterior ao
terminal exige apenas conferência documental focal: código testado permanece
literal. Integração/push normais autorizados pela passagem, com CI e Pages da
nova fonte ainda a conferir; não declarar publicação de operação ou P0 aqui.
Evidência local em `.cdp/validacoes/20261010-integracao-21/` e recepção independente
em `.cdp/revisoes/20261010-recepcoes-root/CVM_V2B_RECEBIDO_ROOT.json`.

MOC permanece privado. V3 recebeu191 autorais de composição parcial e29
independentes; marcação15 autorais/20 independentes; gênese33 autorais
(18 novos/15 herdados) e37 independentes. Consumo A V1 recebeu40 autorais e
revisão de6 IDs próprios (3 passes/3 falhas): aliases de bytes no cache e CSV
sem origem comprovada. V1b recebeu10 novos passes autorais e4 novos passes
independentes, com baselines causais separadas. Aplicação real dos patches
em cópias Git isoladas confirmou77 fontes por árvore, sem skips. O aceite é
focal: gênese vazia rederivada, sem origem econômica anterior, escritor ou NET.

Plano B recebido integralmente: D0 integral eD1 carry, mesma cfg bruta, linhas
USD long/short e taxa conhecida, resultados completos de contexto/transição/
risco/atribuição/diagnóstico/custos. Preflight dry_run não substitui validação
completa do booking; nomes recebidos devem alcançar também cargas preguiçosas.
Implementação própria iniciada sob modelos nativos offline, sem chamar commit,
writer financeiro, solver implícito ou repetir operação09. Faltam transição
qualificada, fechamento NET final, prova operacional e rotas do escritor/
retomada/caducidade. Nenhum componente adotado no livro.

Enel V4b recebeu8 autorais e10 IDs independentes por9+1, reparo restrito à
exceção JSON. Perfil anual V1:37 autorais e7 IDs independentes efetivos
(5 passes/2 falhas), negativa preservada. V1b:10 novos passes autorais e7
novos passes independentes, ambos recebidos. Instalação técnica privada por
wheel, fora do clone:5 IDs próprios aprovados, baseline2 passes/3 falhas,
cinco corpos primários relativos e catálogo empacotado.20 destinos do patch
real comparados; diagnóstico anterior de git apply com20 skips preservado.
Revisão independente da integração em execução; nem carregador nem seleção
operacional ativados. Empréstimos e arrendamentos separados; ordinal somente
local num universo de um filing. G19, composição DL e posse histórica/PIT abertos.

JBS: CVM DFP155686(47p), ITR160350(21p) e RI trimestralUSD(51p) recebidos.
Leitura independente trimestral e leitura anual/HTML completos recebidas.
PDF anual composto: USD1–67, BRL desde68; capital/tesouraria/EPS42–44.
Capa e nota de capital divergem na mesma data31/12/2025. EPS anual reproduz o
arredondamento em Python, mas escala/legenda/grão permanecem em conflito;
Q2 apresenta escala digital incompatível com os lexemas de ações. Nenhuma
quantidade selecionada para valuation. Faltam conciliação primária e
 denominadores interinos diretamente publicados; G13 aberto. SEC403 e HTML
capital com seis0,00 preservados; ausência nunca preenchida como zero.
Auditoria, recepção e metadados não são publicação primária ou posse histórica.

As12 automações seguem ACTIVE no projeto atual, execução exclusiva em
`.cdp/rotinas` e seis famílias em `.cdp/AGENDAS.md`; configuração não comprova
execução futura. Instrução editorial603e preparada e não enviada: falta
 autorização direta para contatar o chat executor. Fechamento09 local e não
publicado, net fora de±1%; não repetir decisão/MOC/diário para corrigir Ultrapar.
Executor3c27 e cinco alterações herdadas ROOT preservados. Bancos, FCFF/
concessões, calibração, P0 e E1/E2 não encerrados. Quadro/evidências correntes
em `.cdp/TAREFAS.md`; estudos, protótipos, integrações e revisões em áreas internas.

## Registro histórico anterior — 10/10/2026, 03:36 Brasília

Observação após o terminal local e anterior ao commit deste reparo. A fonte
publicada confirmada é21bc1938d7de1c8835b2dab3a7dbb66f34a9b017:
Pages e cinco corpos HTTP/hash recebidos, com40 justificativas de squeeze
resolvidas. Navegação das dez abas em390px conferida sem overflow global;
fichas amostrais Enel e BOVA11 carregaram modelo, fontes e limites explícitos.
Captura móvel inicial observada; emulação e viewport restaurados. Essa
conferência não audita todos os241 modelos nem seus cálculos financeiros.
CI21bc permanece em execução na última consulta; não cancelar/reexecutar.

O reparo nativo de quatro olhos normaliza espaços e caixa dos dois nomes na
comparação, recusa coassinatura vazia também no verificador e preserva o texto
bruto do aprovador e os hashes existentes.31 regressões autorais e12 controles
independentes aprovados. AMPLA20 concluiu em06:30:40UTC com4446 IDs únicos:
4429 aprovados,17 pulados, zero falhas/erros/xfail; Ruff aprovado e4837 fontes
SHA literais. ROOT recebeu JUnit/terminal e reconferiu as cinco alterações
herdadas em M6. O conjunto tem quatro caminhos, sem livro/dados/relatórios:
contrato, verificador, regressões e esta passagem. A alteração documental após
o terminal exige apenas conferência focal de consistência; o código testado
permanece literal. Integração normal autorizada pela passagem, com nova CI,
Pages e recepção HTTP a conferir depois do push; não declarar novo deploy aqui.

MOC continua privado. A V3 de configuração/confinamento recebeu191 casos de
composição parcial autoral e29 na revisão não autora (19 próprios,10 recebidos).
Aceite limitado à recusa de symlink antes da abertura, exclusividade, parcial
e teto de configuração no consumidor. Hardlink transitório pode expor o corpo
e ainda retornar aceite; descritores não substituem exclusividade do escritor.
Sem integração ao livro. A marcação anterior recebeu15 casos autorais e35 na
revisão independente (20 próprios,15 recebidos): integridade de TrackRecord
não autentica por si a origem econômica de NAV/posições. Cache transitório e
DataFrames mutáveis exigem consumo selado. Gênese sem NAV/configuração bruta
inaugural continua recusada; âncora monetária prospectiva em desenvolvimento,
sem completar retrospectivamente o livro atual. Faltam resolver financeiro,
fechamento final, prova, rotas comuns do escritor, retomada e caducidade.

Enel documental V2 recebeu97 casos autorais e25 na revisão independente
(17 próprios,8 recebidos), sem somar os terminais. Empréstimos da Nota20/20.1,
arrendamentos da Nota21, separados; aritmética exata e CLI física delimitada.
Submissions SEC já arquivado confirma filed28/04/2026 e o mesmo accession do
XML; o floor de conhecimento dos corpos recebidos é09/10,14:13:45.703490UTC.
Acceptance, filed e recepção são campos distintos, sem prova de primeira
publicação/PIT ou posse pelo executor. Consumidor temporal/dívida em candidato
privado; não altera fatos canônicos ou modelo. G19, demais lacunas de resultado,
capital JBS, bancos, FCFF/concessões e calibração permanecem abertos.

As12 automações continuam ACTIVE no projeto atual, executando exclusivamente
em `.cdp/rotinas`. O quadro interno foi resumido e seu histórico preservado.
A operação09 permanece local e não publicada, com net fora de ±1%; instrução
editorial pronta, sem autorização direta recebida para enviar ao chat executor.
Não repetir decisão/MOC para corrigir Ultrapar. Executor3c27 e ROOT5 preservados.
P0 financeiro, PIT e E1/E2 não encerrados. Recepção local em
`.cdp/validacoes/20261010-integracao-20/`; mapa atual em `.cdp/TAREFAS.md`.

## Registro histórico anterior — 10/10/2026, 02:34 Brasília

O reparo de apresentação foi integrado e publicado em
`21bc1938d7de1c8835b2dab3a7dbb66f34a9b017`, após AMPLA19 positiva
(4398 aprovados, 17 pulados, zero falhas/erros/xfail), Ruff e passagem focal
(200 aprovados, um pulado). Pages concluiu com sucesso. Cinco corpos públicos
HTTP/hash foram recebidos; 40 justificativas passaram a exibir os fatos
formatados, preservando os demais campos de squeeze. AX da aba Risco confirmou
Inter&Co, Patria e Bradesco e a versão no rodapé. É uma conferência delimitada
da apresentação; CI21bc ainda em execução e operação09 continua não publicada.

A revisão não autora do estudo Enel confirmou 102 controles documentais e
identificou erro no localizador autoral: os empréstimos são da Nota 20 / 20.1,
os arrendamentos da Nota 21. O rótulo anterior `nota14`, os corpos e a negativa
ficam preservados; adendo corrige a referência, sem recálculo ROOT ou adoção
canônica. Fonte e 48 entradas M6 reconferidas. G19/P0/PIT seguem abertos.

A revisão não autora dos componentes privados MOC reexecutou 172 testes
recebidos, todos aprovados, e sete contraprovas expuseram seis grupos de
defeitos: abertura de FIFO bloqueante; corrida de symlink na configuração;
leitura do corpo excessivo antes do teto; precisão insuficiente para expoentes
positivos; mesma identidade de quatro olhos com espaços; receita de custos
diferente quando execution é ausente. Nenhum falso PASS aritmético foi
demonstrado. Aceite parcial condicionado para continuar desenvolvimento privado,
sem aprovação de writer, composição financeira, P0 ou PIT. O reparo nativo de
quatro olhos e os reparos privados são candidatos em revisão; não estão em main.

As 12 automações foram reconferidas ACTIVE no projeto atual, com executor na
pasta interna `.cdp/rotinas` e proibição explícita de atalhos. Configuração
ativa não prova execução futura. A disponibilidade ordinária do Codex voltou
a permitir revisões; ROOT não consumiu reset nem comprou créditos. A instrução
editorial está atualizada para21bc, pronta e não enviada: autorização direta
para contatar o chat executor continua pendente. Executor3c27 e cinco arquivos
herdados ROOT preservados. Evidências em `.cdp/TAREFAS.md`.

## Registro histórico anterior — 10/10/2026, 02:03 Brasília

Observação anterior à integração do reparo de apresentação. A fonte publicada
é `8450c8bbfb533cd2a44018383a2824faa5073eba`: sua CI remota concluiu com
4391 testes aprovados, 17 pulados e zero falhas, erros ou xfail. Pages e cinco
corpos HTTP/hash desse commit foram recebidos. A interface pública desse retrato
continua negativa: 40 justificativas de squeeze exibem marcadores de fatos.

O reparo de apresentação foi validado em AMPLA19: 4415 casos, 4398 aprovados,
17 pulados e zero falhas, erros ou xfail; Ruff aprovado e 4836 fontes SHA
literais. A prévia local da aba Risco resolve as 40 justificativas pelo briefing
original, preservando pesquisa e juízo. Os sete testes novos incluem fato
ausente explícito e ida/volta da publicação compacta. O delta tem três caminhos:
painel, regressões e esta passagem. A atualização documental posterior ao
terminal recebe conferência focal antes do commit. Integrar normalmente e
conferir CI, Pages, corpos/hash e interface do novo commit; ainda não declarar
o novo deploy confirmado.

O trabalho privado MOC avançou: recepção de corpos do mercado (18 controles),
carga nativa isolada (sete), contexto/custos nativos LEGACY/CURRENT (12),
vínculos de proposta/decisão/configuração/trilha (16), inventário físico do
livro (12) e seleção do estado anterior por integridade nativa de livro/série
(12). São controles próprios de pacotes separados; não somar como composição
integral nem repetir os anteriores quatro componentes/83 e trades/12.
Fontes e origens permaneceram literais; a negativa de importação de uma fixture
foi preservada. Confronto com DEV encontrou apenas a diferença de painel já
conhecida; demais corpos compartilhados literais. Não há integração desse
código no escritor nem revisão não autora. Faltam origem financeira completa,
marcação/NAV, carteira resultante, fechamento final, prova, rotas comuns,
retomada e caducidade; a evolução normal da trilha precisa de prefixo durável.
Pacotes em `.cdp/prototipos/`; quadros/evidências em `.cdp/TAREFAS.md`.

A ponte de Enel Chile foi rotulada incorretamente como nota14 nesta observação;
o localizador foi corrigido no estado corrente acima. Ela relaciona subtotais de
empréstimos, tags dimensionais específicas e arrendamentos separados, por
código e sem nova recepção HTTP. Não altera parser, fatos canônicos ou valuation;
G19/P0/PIT continuam abertos. Estudo em
`.cdp/estudos/20261010-enelchile-divida-nota14/`.

A retificação de Ultrapar permanece pronta e não enviada: autorização humana
direta para contatar o chat executor ainda não recebida. A operação09 segue
local e não publicada, com net fora de ±1%; não repetir decisão ou MOC para
corrigir texto. As 12 automações internas continuam ativas, sujeitas aos limites
do Codex. O executor permanece em 3c27 nesta observação. Cinco alterações
herdadas ROOT estão preservadas; P0 financeiro, PIT, calibração e E1/E2 abertos.

## Registro histórico anterior — 10/10/2026, 01:04 Brasília

O conjunto de 52 caminhos foi integrado por fast-forward e publicado normalmente
em main, commit `8450c8bbfb533cd2a44018383a2824faa5073eba`. AMPLA18B aprovou
4391 testes, com 17 pulados; os dois ajustes posteriores de passagem/EOF receberam
202 testes focais aprovados e um pulado. Ruff passou e as cinco alterações
herdadas ROOT permanecem fora do conjunto. A CI integral remota ainda está em
execução; lint, livro, rotinas, skills e portal-demo já passaram.

Pages concluiu com sucesso. A recepção de cinco corpos HTTP confirma esse commit
e seus hashes cruzados, limitada aos arquivos recebidos. Na aba Risco, porém,
as sentinelas ainda mostram marcadores de fatos sem resolução: o corpo público
contém 40 justificativas nesse estado. A correção candidata usa o formatador
existente na justificativa de squeeze, preservando juízo e pesquisa original;
fato ausente permanece explícito. Regressão negativa preservada; conferência
focal e suíte integral do novo candidato precedem sua publicação. Ainda não
declarar a interface concluída.

O novo adaptador privado de trades antes do registro recebeu 12 testes próprios
aprovados; chama o extrator nativo, sem criar DailyRecord ou recalcular carteira.
É um pacote separado dos quatro componentes MOC/83 testes: não afirmar 95 testes
de composição nem guarda integrada. Resolver financeiro, custo monetário/NAV,
fechamento final, escritor e retomada seguem pendentes de implementação e
revisão não autora. Pacote: `.cdp/prototipos/moc-trades-posicoes-v1/`.

A retificação de Ultrapar tem instrução concreta pronta. Autorização direta para
enviar ao chat executor foi solicitada, mas ainda não recebida; mensagem não
enviada. A efetivação e os relatórios09 continuam locais no executor, que ainda
está em 3c27. O net inaugural segue fora de ±1%. P0 financeiro, PIT, calibração
e E1/E2 permanecem abertos; as 12 automações internas seguem ativas e sujeitas
à disponibilidade do Codex. Recepção do portal em
`.cdp/validacoes/20261009-integracao-18B/PORTAL_8450/`; candidato de apresentação
em `.cdp/validacoes/20261010-integracao-19/`.

## Registro histórico anterior — 10/10/2026, 00:33 Brasília

Registro pré-integração. AMPLA18B terminou positiva em 03:33:03 UTC: 4408
casos, 4391 aprovados, 17 pulados e zero falhas, erros ou xfail. Ruff passou;
os 4835 arquivos de fonte permaneceram literais. O conjunto tem 52 caminhos
revistos; as cinco alterações herdadas ROOT seguem preservadas. AMPLA18 negativa
e o reparo exclusivo do índice AGENTS permanecem no histórico. Após o terminal,
a passagem foi atualizada e uma linha em branco terminal de um teste novo foi
removida após a conferência do stage; AST e assertivas ficaram iguais. Teste e
documentação recebem conferência focal antes da integração. CI remota, Pages e
interface do próximo commit ainda exigem confirmação.

ROOT produziu quatro componentes MOC privados após o limite de uso dos
auxiliares: comparação exata após custos, arquivo bruto da configuração,
retenção integral da entry e leitura física de origens. O terminal V2 registra
83 testes sintéticos distintos e Ruff aprovados, fontes literais e guardas sem
negativas. V1 negativa do harness foi preservada. Esse código não integra
AMPLA18B/DEV e não protege ainda o escritor operacional; não recebeu revisão
não autora. Faltam resolver financeiro, NAV/custos nativos, fechamento final,
integração nas aprovações/escritores, retomada JSON/CSV/evento, caducidade e legado.

A fila técnica P0 foi concluída por ROOT em cópias do extrato histórico recebido:
233 empresas e oito ETFs, com gates, lacunas e confiança preservados. A ordem
de trabalho é derivada por regra explícita, sem nova cobertura, valuation ou
promoção de PIT/P0. Recepção de 246 origens e limites estão no pacote privado
`.cdp/estudos/20261009-p0-fila-tecnica-snapshot/`. Componentes e testes privados:
`.cdp/prototipos/moc-net-guarda-v1/`; suíte e recepção:
`.cdp/validacoes/20261009-integracao-18B/`.

Nesta observação a fonte publicada permanece 3c27; efetivação e relatórios09
continuam locais, com a proposta editorial validada sem publicação. Nenhum novo
contato foi enviado ao executor. A exposição inaugural permanece fora do limite
de net; integridade e aprovação técnica não certificam conformidade financeira.
As 12 automações internas seguem ativas e sujeitas aos limites de uso do Codex.
P0 financeiro, PIT, G19/G13c/G9/G11, calibração e E1/E2 permanecem abertos.

## Registro histórico anterior — 09/10/2026, 23:35 Brasília

A suíte integral AMPLA18 encerrou negativa em 00:57:07 UTC: 4408 casos,
4390 aprovados, 17 pulados, uma falha e zero erros/xfail. Ruff passou;
os 4835 arquivos de fonte permaneceram literais. A única falha exige que
`docs/cdp/RETIFICACAO_EDITORIAL.md` conste no mapa de `AGENTS.md`.
O reparo inclui esse documento no índice, sem alterar teste, regra ou produto.
O novo candidato tem 52 caminhos; a documentação é conferida antes de AMPLA18B.
Ainda não houve commit, publicação do código ou publicação da operação09.

A revisão não autora do plano MOC V2 foi recebida: suficiente para iniciar
candidato privado, condicionado à preservação do corpo integral do entry em
PROOF_ONLY e à conclusão autenticada dos cortes JSON/CSV/evento em
BOOKED_NO_RECORD. A recepção privada da base51 terminou, mas o autor e o
revisor auxiliar atingiram o limite de uso antes de implementar a guarda.
As fontes privadas recebidas/candidato continuam iguais; zero implementação
financeira, sem inclusão dessa guarda em AMPLA18B. ROOT assume a continuação.

O limite de uso também interrompeu a nova organização da fila P0 por emissor
antes de produzir resultado; não existe nova cobertura ou revisão financeira.
As 12 rotinas ativas continuam sujeitas à disponibilidade do Codex. O quadro
privado registra incidentes e a separação entre agendamento e execução.

## Registro histórico anterior — 09/10/2026, 20:59 Brasília

O candidato em DEV tem 51 caminhos alterados e 4835 arquivos de fonte, na base
`3c27b35914eb03b135987df6aefe3e87e2c1e7b6`, ainda sem commit/publicação. Foram
compostos os 34 caminhos anteriores com os 17 da retificação editorial V2 e os
dois deltas sobrepostos de rótulo do painel. As duas ordens de composição conferem
byte a byte com a revisão independente. Nenhum caminho oficial de livro, dados,
relatórios ou artefatos integra o delta; as cinco alterações herdadas ROOT estão
preservadas. O candidato está pronto para a suíte completa AMPLA18, ainda sem
resultado: a negativa AMPLA17B e seu reparo mínimo permanecem documentados abaixo.

A revisão editorial independente é favorável delimitada: 127 IDs, 112 aprovados,
15 pulados e 11 controles próprios adicionais aprovados. Os nove contraexemplos
da V1 passam na V2; não somar rodadas ou os nove já incluídos aos 127. A guarda
recusa contradição trazida por placeholder após renderização, errata espúria e
repetição do mesmo evento/emissor por outra mente/id. Originais e trilha são
preservados. Duas tentativas opcionais de leitura de metadados do pytest foram
negadas no harness final sem falha de produto; não afirmar guardas zero.

O painel passa a nomear squeeze, aluguel, liquidez e distribuição como dados da
decisão, distinguindo os pesos do fechamento. Remove a atribuição genérica do
excesso à variação de preços e a promessa de reequilíbrio. Fórmulas, limites,
alertas e valores permanecem os anteriores; sintaxe JavaScript conferida,
validação visual e publicação ainda pendentes.

A proposta editorial real de Ultrapar foi preparada e validada somente em
cópias isoladas: campos observados da CLI original mais hashes da seção
Integridade do relatório preservado, com recomposição declarada derivada.
O corpo completo confere ao evento WEEKLY_CLOSE_REPORT original. Nenhum relatório,
comentário ou evento oficial foi editado; não houve recálculo financeiro nem
publicação. A retomada exige código integrado, sessão de operador autorizada,
execução/trava atuais e publicador normal. Rotina agendada com gate falso encerra;
nenhuma mensagem nova foi enviada ao chat executor.

A recepção mínima da entry e trilha inaugural confirma o único BOOKED local,
seq 30, e sua extensão literal do prefixo 3c27 de 29 eventos. O BOOKED pertence
ao sufixo local, NÃO publicado; o UUID da execução não está nesses dois corpos.
Essa identificação finita não constitui assinatura externa, dispensa ou
conformidade financeira. O net inaugural segue fora de ±1%, antes e após custos.
O plano executável prospectivo MOC V2 foi fechado e encaminhado à revisão:
configuração exata antes da primeira aprovação/HOLD, custo antes do registro,
guarda comum e estados de retomada/caducidade próprios. São 25 controles apenas
planejados, zero implementação; essa guarda não integra o candidato AMPLA18.

As 12 automações continuam no projeto atual e na pasta interna `.cdp/rotinas`;
P0 financeiro, PIT, G19/G13c/G9/G11, calibração e E1/E2 permanecem abertos.
O retrato mantém 102/233 empresas C e 35/233 em revisão, acima dos limites.
A última publicação confirmada permanece 3c27, com CI/Pages/HTTP conferidos.
Comprovantes privados e proposta editorial: `.cdp/validacoes/20261009-integracao-18/`
e `.cdp/retificacoes/preparacao-20261009-v2/`.

## Registro histórico anterior — 09/10/2026, 20:27 Brasília

A última publicação confirmada continua `3c27b35914eb03b135987df6aefe3e87e2c1e7b6`,
com CI e Pages aprovados e cinco arquivos HTTP conferidos. O próximo conjunto está
em desenvolvimento, ainda sem commit ou publicação: 34 caminhos, incluindo o reparo
mínimo de um teste e seis novos destinos documentais de obrigações da Rumo, revistos
independentemente. A retificação editorial e a guarda MOC futura continuam fora desse
conjunto. Cinco alterações herdadas ROOT permanecem literais; DEV nunca grava o livro.

A suíte completa AMPLA17B terminou em 23:03:39 UTC: 3790 casos, 3773 aprovados,
16 pulados, uma falha e zero erros/xfail; Ruff passou e os 4824 arquivos de fonte
ficaram literais. O helper do teste de universo CVM usava o sufixo DADOS SIMULADOS
dentro da rubrica contábil, recusada corretamente pelo novo reconhecimento integral.
O reparo revisto troca somente esse lexema por `Depreciacao`; a identificação de
simulação continua no fixture, sem modificar produto, método ou assertivas.
Os dois casos normais passaram no candidato. O novo conjunto precisa de uma nova
suíte completa antes de integração/publicação; a negativa anterior fica preservada.

A rotina nativa `CDP · Fechamento · principal` efetivou localmente a carteira de
09/10 e criou os relatórios diário/semanal, mas encerrou sem publicação Git.
O relatório semanal original afirma que Ultrapar entrou comprada, enquanto seu
fato publicado mostra peso negativo. Não editar originais nem repetir MOC/diário.
ROOT executou somente `cdp verify` no executor: integridade aprovada, uma efetivação
conferida contra a execução esperada e 4537 arquivos oficiais com seis metadados
literais antes/depois. Essa prova de integridade não certifica texto ou mandato.
O portal 3c27 ainda apresenta decisão/tese, sem a efetivação local da noite.

A revisão não autora do diagnóstico de exposição confirmou net de 1,24919120%
antes e 1,25052070% após custos, contra ±1% do mandato. O excesso já existe no
numerador antes dos custos; custo só amplifica a razão. As 73 quantidades coincidem
com a proposta. Preço/FX/arredondamento não foram separados por fonte primária,
as datas por linha e os drivers atuais do squeeze Inter continuam desconhecidos.
Não foi encontrada dispensa explícita de net no MOC nas fontes recebidas.
Compatibilidade com o código e integridade da cadeia não tornam o fechamento
conforme. O plano prospectivo MOC é estático, com 25 controles apenas planejados,
e está em revisão: guarda após custos, proteção do escritor comum e do dry-run,
caducidade e reconhecimento autenticado do legado, sem mudança do mandato.

A primeira proposta de retificação editorial foi recusada na revisão independente:
token textual pode introduzir uma frase direcional contraditória após renderização;
errata de racional correto/neutro e segunda errata do mesmo alvo também passavam.
Cinco contraexemplos falharam nos nove controles próprios. V1 fica encerrada e fora
de DEV; V2 deve demonstrar recusa causal dos mesmos inputs, preservando payload,
hashes, números, relatórios originais e prefixo da trilha. A futura retomada no
executor exige fontes atualizadas e execução/trava novas pelo caminho canônico,
sem inventário terminal atribuído ao gate antigo. Contato com outro chat requer
autorização humana direta; nenhum novo disparo foi enviado nesta frente.

O recálculo histórico A08 V3 de 09 concluiu positivo, sem divergências do comparador
nativo recebido, em fonte/corpus/seed/tolerância pinados. Envelope de 1536 arquivos
e revisão independente de 16 foram recebidos. A descoberta de metadados do runtime
foi delimitada sem plugins Pydantic; dois negativos anteriores permanecem arquivados.
Treze referências vivas mudaram de af6eb0c para 3c27 por sincronização nativa posterior
ao terminal: os corpos históricos físicos continuam literais e a mudança temporal
tem recibo próprio. O resultado técnico não é aceite financeiro, PIT ou P0.

Rumo: o leitor público de obrigações e cinco documentos foram transpostos após
revisão favorável delimitada. Conferem 48 rubricas/96 células, 14 âncoras e oito flags
nos três PDFs exatos, sem nova coleta, certificado econômico ou incorporação no FCFF.
O mapa estático da ponte FCFF também recebeu revisão favorável; não executa fórmulas,
não separa automaticamente giro/ROU/D&A e não autoriza excluir passivo consolidado.
Os recibos posteriores ao corte não provam disponibilidade histórica.

As 12 automações continuam ativas no projeto atual, organizadas em seis famílias,
com escritor único na pasta interna `.cdp/rotinas`, em `main`; o executor recebeu
3c27 pela sincronização da rotina. Índice privado: `.cdp/TAREFAS.md` e `.cdp/AGENDAS.md`.
Retrato oficial recebido: 233 empresas e oito ETFs; C102/233 (43,776824%) e
revisão35/233 (15,021459%). G19, G13c, G9/G11, FCFF integral, homogeneidade/PIT,
calibração e E1/E2 continuam pendentes. Não promover confiança por quota.
Comprovantes privados: `.cdp/validacoes/20261009-integracao-17/` e `-18/`.

## Registro histórico anterior — 09/10/2026, 19:08 Brasília

O lote anterior de 100 arquivos foi publicado por Git normal em
`3c27b35914eb03b135987df6aefe3e87e2c1e7b6`. A suíte local e a CI remota
concluíram os mesmos 4075 IDs: 4058 aprovados, 16 pulados e um xfail,
zero falhas/erros; Ruff passou. Pages e cinco arquivos HTTP passaram,
com conferência visual delimitada dos oito ETFs, ficha EWZ e sensibilidade
Klabin. Isso não certifica recálculo integral nem aceite financeiro. ROOT e DEV
receberam a publicação; cinco alterações herdadas ROOT continuam literais.

As 12 automações continuam ativas no projeto atual, com executor único na
pasta interna `.cdp/rotinas`, em `main`. Prompts, horários e configuração
foram conferidos. O executor recebeu a publicação operacional `7f0d368c`;
a sincronização seguinte cabe à rotina canônica. Decisão inaugural e tese
73/73 estão publicadas: 37 posições compradas e 36 vendidas. Efetivação e
relatórios da noite permanecem pendentes no último estado observado.
Três reservas e os riscos das 13:30/16:03 encerraram normalmente com código 10.

Foram transpostos seletivamente 26 arquivos revistos, além deste documento.
A composição owners/JBS/D&A V2 foi recusada por falha de `.dt` ao combinar
suplementos vazios e preenchidos. V3 exclui frames totalmente vazios nessa
unidade com duas linhas, sem casting, zero ou classificação nova. Revisão
independente: 330 IDs aprovados; reexecuções discriminadas, sem crédito de
novos cenários financeiros. A negativa V2 continua preservada. O impacto
global D&A é intencional: retenção DVA continua separada; rubrica mista ou
MI–MD divergente não certifica D&A. As 3066/3026 ausências são impacto
recebido, sem nova aferição econômica ou alegação de default literal à base.
Owners e capital continuam opcionais/desligados: não certificam contagem
bruta/líquida, classes, NI, normalização ou G2 efetivo.

O leitor público dos estudos V2, seis destinos e um teste portátil de seis
IDs receberam revisão favorável delimitada. V1 negativa e errata DVA foram
preservadas. O adendo corrente da auditoria tem três destinos revistos:
482 modelos de 07/09 comparados e 767 participantes de 09 vinculados aos
caminhos e blobs da publicação `7f0d368c`. Leitor e adendo não recalculam
valuation. Correção documental Gemini e retirada do xfail correspondente
também foram revistas. O lint integrado recusou I001 em um import de teste,
antes de iniciar pytest. Uma linha foi reposicionada, com corpos e assertivas
literais; Ruff do repositório passou. Suíte completa do conjunto, publicação, CI e portal
do novo lote continuam etapas distintas pendentes. Comprovantes privados:
`.cdp/validacoes/20261009-integracao-17/`.

A08 de 09: primeiro ensaio parou na alteração temporária de ambiente do
NumPy; o segundo concluiu bootstrap ordinário e parou na leitura externa de
`entry_points.txt` da instalação. Ambos negativos foram encerrados antes de
alcançar a API histórica, sem divergências numéricas aferidas e com originais
e réplicas intactos. A proposta V3 delimita descoberta de metadados do runtime
em revisão própria; não altera fonte histórica, corpus, semente, tolerância
ou prazo. Nenhum desses negativos certifica recálculo de 09.

Estudo Rumo de obrigações e revisão documental concluídos: abertura IFRS16
já apresentada na nota 5.6, litígios/parcelamentos/outorgas com políticas
distintas. Não prova dupla contagem do produtor ou FCFF nem autoriza excluir
passivo consolidado, compensar depósito ou valorar crédito. GET direta única
do quinto termo ANTT recebeu 403; contrato localizado separadamente pela
ferramenta web, sem corpo PDF local autenticado. Nenhuma ausência pública foi
inferida. O incremento público reproduzível está em candidato futuro separado,
com seis novos destinos, ainda fora deste lote.

Retrato oficial de 09, preços até 08: 233 empresas e oito ETFs; C102/233
(43,776824%) e revisão35/233 (15,021459%). G19, G13c, G9/G11, FCFF integral,
giro, concessões, fontes contábeis homogêneas, PIT, calibração e E1/E2 continuam
com pendências materiais. Não promover confiança por quota, alterar mandato,
copiar cache ao executor ou tratar decisão aprovada como efetivada.

## Registro histórico anterior — 09/10/2026, 15:21 Brasília

As pendências abaixo refletem aquele corte. O estado corrente acima registra
as publicações, revisões e transposições posteriores.

Última atualização: 2026-10-09, 15:21 Brasília. Decisão inaugural e tese nativas
publicadas em `7f0d368c`; ROOT e DEV receberam a base por avanço normal de Git,
com fonte/delta DEV e cinco alterações herdadas ROOT literais. Integridade e trava
livre confirmadas por leitura independente. Pages do mesmo commit passou e cinco
arquivos HTTP tiveram procedência e integridade conferidas. A carteira ainda
aguarda execução hipotética no fechamento; três reservas e risco das 13:30
encerraram com código 10. Os chats sem execução foram arquivados; agendas ativas.
Retrato oficial de 09/10, preços até 08/10: 233 empresas e oito ETFs; confiança C
102/233 (43,78%) e revisão 35/233 (15,02%), mantendo P0 aberto.

Lote de código em DEV: contratos bancários revistos/315 focais, gênese/74,
inventário/27, sensibilidades/55, reparo AST/29, comparativos CVM/133 e controle
ETF V2/44 passaram. Ampla14 negativa preservada: 571 casos, uma falha de teste,
zero erros, 14 pulados e fonte literal. Reparo ETF V1 também permanece negativo;
V2 recebeu parecer favorável delimitado e foi transposto. EPS V2 foi recusado;
V3 passou revisão independente de 174 casos, com defaults e recusa causal de
receita auxiliar. Compatibilidade corrente recebeu 10783 arquivos; ROOT conferiu precondições e
transpôs quatro caminhos de fonte e seis testes, com demais fontes literais.
Ampla15 terminou por falha, sem interrupção: 3012 casos, uma falha, zero erros,
17 pulados incluindo um xfail, Ruff0 e 4805 arquivos antes/depois literais.
O teste de transporte RI usava captura real posterior ao corte civil simulado;
o parser extraiu fatos e o filtro os recusou corretamente. Reparo mínimo de
relógio no teste foi revisto e transposto: 48 focais normais ROOT passaram,
assertivas existentes e produto financeiro preservados.
A primeira otimização das guardas foi recusada por alterar a ordem global de
recusa entre módulos; V1 permanece preservado e não transposto. V2 recebeu revisão
favorável delimitada, com 29 controles de revisão; ROOT transpôs só seis caminhos
de testes e executou os 145 focais normais sem transferência AST. Ruff do conjunto
passou. Ampla16 terminou favorável: 4075 casos, zero falhas/erros, 17 pulados
incluindo um xfail (4058 aprovados, 16 pulados e um xfail), Ruff0 e 4808 arquivos
antes/depois literais. Foram testados os 100 arquivos do delta revisto; novos
candidatos financeiros permanecem fora desse lote. O terminal/JUnit e o freeze
da fonte estão em `.cdp/validacoes/20261009-integracao-16/`.
O título de downloads agora descreve a carteira decidida mais recente,
e a documentação distingue microcasos simulados de PDFs e retratos reais usados
em testes; verificações focais e documentais passaram. Suíte completa local
concluída; atualização documental, publicação, CI e portal do novo lote ainda
devem receber seus próprios comprovantes.

Comece por `docs/cdp/PASSAGEM_CODEX.md`. Índice interno: `.cdp/README.md` e `.cdp/TAREFAS.md`.

## Candidatos e estudos recebidos no lote15 — 08–09/10/2026

- Diagnóstico do P0 corrente recebido: C102/233 e revisão35/233, com causas e
  fontes separadas. Não promove confiança por quota. Estudo patrimonial conserva
  39 células e 13 identidades owners + não controladores = patrimônio total,
  conferidas por ROOT em Decimal; produtor opcional está em preparo separado.
  Candidato de quatro estoques V1 foi recusado por 12 contradições de fonte;
  V2 resolveu esses casos, mas nova revisão recusou quatro identificadores
  efetivos informados como objeto vazio. As duas negativas estão preservadas.
  V3 fechado/recebido distingue identificador de contêiner de proveniência,
  conserva ausência legítima e defaults; revisão independente está em fechamento.
  São 155 portáteis e 48 controles recebidos, com 16 assinaturas duplicadas
  discriminadas; não 203 cenários econômicos únicos. NI107/G2privado2 são provas
  recebidas da revisão V2, sem novo rerun, com alcance byte/AST preservado.
  Nenhuma versão foi transposta ou habilitada globalmente.
  As duas notas Galicia com destino desconhecido continuam sem uso como ajuste.
- Estudo JBS conserva conceitos, classes, datas e conflitos SEC/CVM. A soma de
  classes outstanding coincide com um total CVM, mas isso não prova capital bruto
  ou dupla subtração de tesouraria. Falta ponte primária na mesma data para trocar
  o denominador; G13c e número atual preservados. Nova GET SEC recebeu 403,
  sem contorno; os bytes antigos não se tornam recepção atual ou prova PIT.
  Circular B3 004/2025-VPE recebida completa HTTP200; confirma paridade declarada
  em2025, sem certificar quantidades/termos integrais contemporâneos emjunho26.
- JBS: candidato futuro transporta conceitos/lexemas/datas/recibos CVM/FRE em
  ledger opcional separado dos participantes G2. Defaults e G13c literais;
  revisão independente em andamento, sem transposição. Não resolve bruto/líquido,
  classes, lastro ou contagem contemporânea. Há colisões com o candidato de
  patrimônio; a composição futura precisa de conferência explícita das bases.
- Enel Chile: estudo primário e diagnóstico SEC recebidos. O XML anual2025
  preexistente e seu recibo original contêm fatos USD; o parser/seletor ordinários
  passam no corpus real, sem necessidade demonstrada de novo produtor ou patch.
  O accession está ausente dos caches correntes; causa HTTP histórica desconhecida.
  Os quatro403 de junho/RI não provam403 do XML anual. Dívida consolidada continua
  ausente, e os22 participantes precisam de adoção coerente pelo executor autorizado.
  As negativas iniciais do diagnóstico são erros de harness preservados.
  G19, P0 e PIT não foram resolvidos; nenhuma cópia manual foi feita ao executor.
- Klabin/Rumo: recorte ROOT encerrado conserva758 linhas derivadas das DFCs
  primárias de três ZIPs e os participantes do retrato09/10. Sete referências
  preservadas; classificação/tie-out financeiro em andamento. Ausência de giro
  operacional ou adições de direito de uso não vira zero. Sem alteração de
  modelo, margem, concessão, minoritários, alvo ou gate por esse recorte.
- Revisão não autora das guardas V1: 25 controles próprios, 21 equivalentes e
  quatro contraexemplos de ordem global. O efeito foi bloqueado em ambos, porém
  exceção e contador diferiram. Não transpor V1. Novo candidato deve preservar
  ordem de ativação compartilhada e receber revisão antes da suíte normal.
  V2 foi recebido e revisto: corrige os quatro contraexemplos e mantém políticas,
  contadores, exceções e corpos financeiros. ROOT confirmou os seis paths físicos,
  pytest normal145/Ruff0 e fonte4808 literal durante os focais. O primeiro controle
  ROOT de cópia candidata abortou por seleção ambígua da cópia V1 também recebida,
  antes dos testes; seleção exata foi corrigida e diagnóstico preservado.
- Comparativos CVM706 receberam parecer independente favorável delimitado2655:
  140casos distintos passaram,10saídasdefault/434149bytes literais,3036células
  conferidas por leitor externo e quatro vínculosPDF/CSV/tiesDecimal. ROOT recebeu
  os dois envelopes, leu o módulo completo e transpôs quatropaths seletivos;
  133focaisDEV/Ruff0 passaram. ConservaÚLTIMO/PENÚLTIMO e conflitos, sem escolher
  fonte ou transformar comparativo em dado econômico homogêneo. Opção global
  desligada; TTM,crescimento,RIequivalenteCVM,PIT eP0 não certificados.
- Estudo BCRA/IFRS158 e revisão não autora341 recebidos integralmente. Foram
  conferidas 112 células anuais, 56 deltas e quatro pontes reportadas; 66 casos
  distintos passaram. Duas notas de Galicia junho têm quantias observadas, mas
  destino estoque/fluxo/PL/NI desconhecido. A classificação como PL no estudo
  autoral não recebeu aceite; não consumir como ajuste de patrimônio ou lucro
  sem fonte ou correção separada. Originais ficam preservados. Normalização
  econômica e atribuição causal integral às normas continuam ausentes.
- EPS V2 restrito a EPS foi recusado: quatro controles ativavam receita auxiliar
  sem vínculo com o corpo autenticado. ROOT recebeu os1324 arquivos da negativa,
  os6723 do V3 e os1574 da revisão independente. V3 recusa o namespace de receita
  antes do consumo financeiro e conserva o legado sem marcadores. São174 casos
  distintos aprovados; reaplicação não aumenta contagens. Errata externa delimita
  Ruff0: o wrapper privado de fechamento tem F401 preservado, sem integrar o
  produto. Transporte corrente revisto tecnicamente e transposto seletivamente por ROOT;
  suíte ampla continua requisito adicional; sem habilitação global, fonte viva, nominalidade, FY/12m/FX ou PIT.
- A rotina nativa de09/10 publicou decisão e tese em `7f0d368c`:37 posições
  compradas,36 vendidas e tese73/73. Agenda confirma decisão concluída, nenhuma
  nova montagem pendente e ausência de carteira em vigor antes do fechamento.
  Desenvolvimento recebeu a publicação por Git normal; não executou gate,
  sincronização operacional, decisão ou publicação do livro. O portal serve o
  mesmo commit; esta recepção HTTP não substitui recálculo integral dos modelos.

- Produtor Galicia V1 foi recusado pela revisão não autora: 64 controles autorais
  passaram, mas três de17 próprios aceitam contradição de moeda, item ou consolidação
  no agregado TTM mantendo componentes e contexto literais. São81 casos distintos,
  78 aprovados e três negativos materiais; 25 legados não foram reexecutados pelo
  revisor. ROOT recebeu os61 arquivos, controles e provas causais, sem transpor V1.
- V2 ROOT separada altera somente o ramo de composição de `publico_galicia.py`
  sobre V1: liga moeda/item/consolidação explícitos ao grão documental e o fim nativo
  ao último componente. Não fabrica início ou frequência.194 casos distintos passaram:
  86 portáteis,83 da fundação e25 legados. Default9 permanece literal374299bytes,
  API normal conserva proveniência/ponte/disponibilidade conjunta sob guarda sem
  escrita/rede/processo; Ruff e apply-check aprovados.260 arquivos estão encerrados
  por hash. Revisão não autora encerrou 210 casos distintos aprovados: 102 portáteis
  (16 próprios), 83 da fundação e 25 legados, baseline9 literal e API normal guardada.
  ROOT recebeu os 566 arquivos, XML, guardas, parecer e patch dos controles.
  As rodadas iniciais da fundação e
  dos legados que herdaram fonteV3 foram descartadas e preservadas; só a rodada terminal
  físicaV2 valida o candidato. As três etapas históricas do revisor, 100P/2F,
  eram falhas do harness no tratamento do fallback, `Series.item` e início ausente;
  foram diagnosticadas e preservadas, sem mudança do produto. Aceite independente
  é delimitado ao contrato documental, não financeiro/PIT/P0. O selador privado tem
  import não usado, com errata externa; lint do candidato/controles passou, sem
  afirmar lint integral do pacote fechado.
- Supervielle: nova captura primária June26 completa HTTP200 foi conservada com recibo
  atual, junto ao annual25 anterior. ROOT recebeu54 arquivos, inspecionou oito páginas
  em pixels e conferiu11 identidades documentais por Decimal. Três componentes reportados
  owners consolidado, milharesARS e poderJune26 estão comprovados, incluindo anual
  B/S reexpresso com ponte específica ao anual original. Política BCRA conserva
  exceções IFRS9§5.5/A7014; não é IFRS integral ou lucro normalizado. IAS34/A7211
  do trecho colorido são observação visual separada do texto incompleto.
- Extrator Supervielle privado usa bytes e novos recibos como argumentos, sem pins
  de horário/recibo antigo.61 controles portáteis passaram, e a reexecução dos mesmos
  61 desde `/tmp` verifica portabilidade, não122 casos. ROOT recebeu49 arquivos,
  confirmou248 origens literais e seis confrontos Decimal dos fatos/ponte; não fez
  nova chamada da API nessa recepção. Revisão não autora encerrou 88 casos distintos
  aprovados (27 próprios), guardas sem escritor/rede/processos/importCDP; ROOT recebeu
  seus 75 arquivos e conferiu XML/parecer. Sem patch, coletor
  normal, TTM, IPC integral, normalização, PIT ou promoção de confiança/P0.
- YPF: quatro HTMLs primários novos conservados e uma tentativa CNV recusada por TLS,
  sem corpo ou status conhecido. Estatuto explicita capital legal bruto; tabela de
  detentores é de09/03/2026, e fatos relevantes recebidos são só o container dinâmico.
  Tesouraria, circulação líquida e classes quantitativas atuais permanecem ausentes;
  nenhuma soma histórica, multiplicação pelo split ou fluxo de recompra as substitui.
  14 testes externos passaram. ROOT recebeu30 arquivos e reproduziu a API documental
  byteidêntica, com15 leituras e zero escrita/rede/processos/importCDP. O diagnóstico
  é negativo só nos documentos recebidos, sem prova de inexistência pública ou patch.
- Cobertura nativa `CDP · Pesquisa · notas de cobertura` concluiu 12 iniciações
  sobre o modelo oficial de07/10: publicação `af6eb0c9`, integridade confirmada,
  trava liberada e 221 emissores pendentes. ROOT recebeu os comandos/recibos do chat,
  sem executar gate ou publicar. ROOT/DEV receberam a base nativa por avanço normal,
  preservando o delta e as cinco alterações herdadas. Estado em09/10,06:48: fase
  operação pelo calendário, sem carteira/decisão/tese, trava livre e sem incidentes.
  Reforços nativos de07/08 sem pendência foram
  arquivados com histórico e agendamentos preservados. As12 automações permanecem
  ativas no projeto atual e usam `.cdp/rotinas`.
- Recebimentos ROOT do lote15 estão em `.cdp/validacoes/20261008-integracao-15/`.
  Custódias de revisão DEV185/catalog foram encerradas antes da transposição de
  Galicia: oito paths de fonte, catálogo passivo e 13 paths de testes/fixtures.
  As seis organizações de imports exigidas pelo Ruff real conservam conjuntos de
  imports e AST dos demais blocos, com recibo próprio e originais fechados intactos.
  Árvores oficiais ficaram literais durante a transposição. Ampla12 terminou com
  1719 casos, uma falha e17 pulados incluindo um xfail; Ruff0 e2718 arquivos
  antes/depois idênticos. O primeiro teste Galicia falhou antes de qualquer mutação.
  Isolado/env/coleção integral selecionada passaram; o revisor isolou uma fixture
  de dimensões que deixa `_agora_observado` em08/10,22Z. Esse clock antecede os
  recibos Galicia simulados, e o seletor corretamente corta os fatos. Reparo privado
  restaura o relógio apenas no escopo do helper. ROOT recebeu2991 arquivos, conferiu
  a causal e transpôs dois paths de testes.61 controles ROOT passaram; fonte financeira
  literal. Nova suíte integrada ainda deve validar o conjunto sobre `af6eb0c9`. Habilitação global permanece
  ausente. C100/233 e revisão30/233 ainda são
  o último retrato oficial, sem encerramento P0, PIT/E1, calibração ou carteira inaugural.
- Produtor Supervielle privado encerrado sobre GaliciaV2:263 casos distintos
  aprovados (53 próprios,102 Galicia,83 fundação,25 legados), default9 literal,
  writer-zero de API normal e reaplicação física conferida. Revisão não autora reaplicou os263 casos aprovados, mas quatro de seis controles
  próprios recusaramV1: alterar somente o total TTM ou SHA/documento/URL de um
  componente era aceito pela conferência normal. ROOT recebeu769 arquivos e leu
  prova causal/Decimal/guardas; negativo imutável, sem transposição. Candidato
  separado de vínculo quantitativo/documental preservado. Seus 285 testes autorais
  passam, mas nova revisão não autora reproduziu alteração de freq do componente A
  para TTM e rótulo sincronizado, com contexto de composição preservado em A: a API
  normal aceita a contradição. V2 separada liga frequência e fim explícitos do
  componente ao contexto composto. A revisão independente encerrou 43 controles
  próprios aprovados, 299 autorais reexecutados aprovados e nove defaults literais.
  Os 16 casos portáteis reexpressam parte dos 43 e não são cobertura adicional.
  ROOT recebeu 682 arquivos e transpôs o cumulativo Supervielle/V2 em 25 paths
  (incluindo dois PDFs e oito PNGs públicos). Quatro organizações de imports apenas
  nos testes conservam conjuntos de imports e AST dos demais blocos; Ruff completo passou. Nunca reescrever o V1 ou atribuir a esse delta
  a recusa de Timestamp primário já presente na baseline.
  Cumulativo revisto permanece restrito ao DEV até a suíte integrada e publicação. RegistroArquivo
  não vira recibo HTTP completo; perfis documentais são específicos, publicação
  desconhecida/PITfalse e normalização/modelo bancário completo não certificados.
- Objetivo ampliado pelo titular: completar os modelos de cada empresa e índice,
  operação inaugural e reprodução/acesso no GitHub. Auditoria item a item cruza universo,
  fonte→insumo→fórmula→gate→saída e requisitos de publicação. Usa Public Equity Investing,
  auditoria de modelos e normalização financeira, com o código/portal existente como
  entrega. Fontes seguem exclusivamente públicas; aprovação técnica não prova
  comparabilidade, hipótese econômica ou eficácia fora da amostra.

- JBS: estudo externo encerrado e recebido ROOT, 61 arquivos/22 controles autorais
  aprovados. Os zeros de DFP2024/ITR primeiro trimestre2025 são explicitamente
  reportados; comparativos posteriores são evidências separadas. O parser histórico
  descarta PENÚLTIMO antes do seletor. TTM2026 BRL do CSV reproduzido por Decimal
  externo; resíduos do pacote arredondado são conservados. Série anterior comparável
  e crescimento não foram emitidos. Estudo primário BRL separado foi encerrado e
  recebido ROOT: 70 arquivos, 21 controles autorais, seis páginas conferidas em pixels
  e quatro receitas PDF/CSV confrontadas em Decimal sem tolerância. Demonstrações
  BRL anuais de2025 e intermediárias June25 sustentam os comparativos reportados e
  a política de predecessor/controle comum. Os PDFs também contêm seção USD: moeda
  não pode ser inferida da primeira capa. O documento155686 é ID_DOC do catálogo CVM;
  sua tentativa de download falhou, sem equiparar bytes RI a esse download.
  Crescimento orgânico, perímetro econômico constante e PIT continuam não demonstrados.
  Há plano de conservação opcional de comparativos/conflitos, sem patch ou seleção
  financeira automática.
- Normalização bancária: estudo121 recebido ROOT com 25 origens/cópias literais e
  11 controles documentais aprovados. Confronta bases BCRA/IASB, perímetro Galicia,
  ajustes gerenciais Supervielle e denominadores históricos de ROE. Delta patrimonial
  não preenche lucro; poupança salarial futura não vira resultado realizado. O RIM
  futuro conserva patrimônio de abertura, distinto do denominador histórico médio.
  NI normalizado, ROE reproduzido, forecasts e modelo bancário completo permanecem
  ausentes. Normativos completos BCRA/IAS29 e ponte causal de resultado/OCI/impostos
  seguem em estudo primário novo, sem reabrir os extratores encerrados.

## Auditoria de todo o universo e reprodução pública — 09/10/2026

- Public Equity Investing orientou mapa de233 empresas,281 linhas e8 ETFs;
  os8 índices são vistas por proxy, não valuations adicionais em pontos. São241
  modelos financeiros e249 vistas de auditoria. ROOT recebeu1216 arquivos fechados
  da revisão não autora e confrontou as233 identidades/ratings/confianças com os
  downloads públicos. Ledger8087 insumos/15069 passos/4633 gates e10 prioridades
  separam ausência de fonte, comparabilidade, método indisponível, hipótese econômica,
  defeito de exposição e saída operacional ausente. Nenhuma quota vira gate HARD.
- Portal `af6eb0c9`:52 arquivos da interface,273 do retrato e361 partições públicas
  foram recebidos por HTTP200 com SHA-256 do manifesto e das somas. Todos632
  participantes do manifesto do retrato07 conferem. União das241 fichas sem ausências
  ou duplicação, incluindo30 em revisão e3 sem alvo. Nova recepção não é PIT histórico.
- Código gerador `5cb2d4ab8c250b3289dc90fb4e655637335a0aec` foi recebido da história
  Git e conferido literalmente (183 arquivos,180 Python e3 assets). Recálculo completo
  do retrato público reproduziu233 empresas e8 ETFs sem divergências nos campos
  conferidos pela rotina nativa, tolerância relativa1e-5. Fonte/dados permaneceram
  literais; durante o cálculo não houve escrita, rede, processo ou mutação. Prova
  numérica histórica não é oráculo independente de toda fórmula nem eficácia econômica.
- Candidato ETF corrige uma linha: configurações sem coluna de preço continuam com
  ficha/índice/moeda/lacuna.22 testes distintos aprovados, default de oito presentes
  e objetos anteriores literais, dois processos API com7configs físicas e guardas.
  Inclui gravação/reabertura/verificação de ETFs sem preço em fixture legada.
  Revisão não autora recebeu1587 arquivos e confirmou22 autorais mais três próprios
  aprovados. ROOT recebeu/releu o pacote e transpôs cinco paths ao DEV;25 focais
  ROOT passaram. Preço/alvo/retorno ausentes permanecemNone; nova suíte integrada pendente.
-38 sensibilidades com colunas constantes têm zero método consumidor da coluna:
  sete commodities, oito holdings,21 imobiliárias,Auren,LILA. Estudo separado encerrou
  924 conferências de estrutura/igualdade, sem reexecutar modelos financeiros. Das42
  commodities,35 têmFCFF participante, mas o canal `d_comm` aplica choque aditivo
  à margemEBIT, não preço físico de commodity→volume/receita/custo. Revisão não autora da apresentação encerrou 55 testes distintos (38 autorais e
  17 próprios), 926 confrontos técnicos sobre 233 memórias e 230 grades sem diferença
  financeira. ROOT recebeu 1121 arquivos e transpôs sete paths; os 55 testes passaram
  no DEV, junto a Ruff e Node. Portal local foi construído e conferido: Vale mostra
  p.p. de margem/consumidor; Adecoagro mostra indisponibilidade e só valores da coluna
  sem choque. Console sem erro/aviso nos dois casos. A conferência é local sobre
  dados oficiais já publicados; não confirma publicação ou adequação econômica
  dos modelos industriais. Ampla13 negativa preservada; nova suíte integrada pendente.
- ARGT: estudo privado488 arquivos recebido ROOT,25 controles autorais e645 ties
  publicados confirmados.21 participantes têm origens nominais USD/CLP/ARS/MXN e
  recebemφ ARS uniforme noTD. Conversão spot comum deFY1/FY2 cancela na razão;
  não prova FX futuro. Aritmética local confere; comparabilidade sem ponte não
  certificada. BU de campos públicos conserva resíduo API2e-7, sem relaxar igualdade
  ou reestimar filhos. Contrato dos corpos originais/SDK/overlay em estudo separado;
  nenhuma fórmula substituta ou promoção de confiança/PIT/P0. Contrato nominal separado
  encerrou46 controles/285arquivos recebidosROOT:21 estimativas/21info e alternativas
  conferidos;SDK1.7 replica a primeira earningsCurrency de até quatro períodos. Moeda
  HTTP individual/endDate/base nominal continuam não autenticados; FinancialCurrency
  não é fallbackEPS. Candidato opcional por período foi encerrado e recebido ROOT:
  490 arquivos, 75 casos autorais aprovados (66 novos e nove legados); 21 linhas reais
  do default e nove microcasos permaneceram literais. Corpos e metadados de período
  são exigidos no caminho opcional; não há autenticação live, ponte nominal/FX ou
  revisão financeira completa. A revisão independente encontrou canal adjacente
  material: receita FY1 emARS e FY2 emUSD conserva moedaARS no normalizador legado
  e calcula crescimento sem recusar a contradição explícita. Prova simulada altera
  somente a moeda do segundo período; recibos/EPS/valores são iguais. O candidato
  completo foi recusado: ROOT recebeu1132 arquivos,26 controles aprovados e uma
  falha material.75 autorais reexecutados passaram; default21+9 literal.
  O vínculo EPS individual passa, mas a nova exportação também transmite receita.
  Correção separada deve delimitar esse canal preservando o default; não inventar FX.
  Pertence ao próximo lote, sem transposição neste fechamento e sem alterar PPP ou gates.

- Réplica vazia: CLI explícita `genese --executar` conserva reinicio/agenda e exige
  autoridade/trava/mandato do próprio clone.70 autorais e quatro controles ROOT
  passaram em sandboxes de Git local comDADOS SIMULADOS: mandato/registro alterados,
  expiração da trava e kill após preparação recusam sem gênese parcial. ROOT recebeu
  472 arquivos autorais, encerrou revisão214payload+2 e transpôs seis paths aoDEV.
  Não inicializou réplica operacional real e não executa gate/publicação automaticamente.
- Entrega pública do mapa:13 paths novos/1210arquivos autorais recebidos ROOT,829
  fontes+cópias literalmente conferidas. Histórico permanece intacto e adendo atribui
  o recálculo aoROOT por três recibos próprios.12 testesV1 passam, mas cinco controles
  ROOT provam consumo fora do manifesto: modelo/ETF/dois gzip/valuation. V1 recebeu
  negativo fechado. V2 separada exige presença+SHA dos arquivos consumidos;17 casos
  passam e18outputs reais são literais. Revisão não autora do deltaROOTV2 encerrou27
  controles aprovados/guardasAPIeCLI, com autoriaV1 declarada;1222 arquivos recebidos
  ROOT.15paths transpostosDEV e27focaisROOT aprovados. Todos632 participantes e três
  entradas auxiliares foram confrontados com bytes do Git emAF6, comprovando os insumos
  do guia público. Publicação do inventário e nova suíte integrada ainda pendentes. O primeiro argumento ROOT de fonte inexistente
  está preservado e excluído da prova terminal; a fonte física terminal tem183 arquivos.


## Validação técnica do lote14 — 08/10/2026

- Ampla11 sobre `4c25ce4a` mais o delta DEV revisado: 3.302 casos,
  3.285 aprovados, 16 pulados e 1 falha esperada; zero falhas/erros inesperados.
  Ruff completo passou. Os 2.619 arquivos antes/depois permaneceram idênticos.
  JUnit e recibo `AMPLA11_TERMINAL.json` estão em
  `.cdp/validacoes/20261008-integracao-14/`. É validação técnica local, sem transferir
  o resultado da CI anterior nem conceder aceite financeiro.
- O lote incorpora coleta pública CVM/YPF, transmissão temporal opcional, guarda G2
  dos participantes efetivamente consumidos e reparo mínimo de uma linha no fallback NW.
  Revisões não autoras e focais ROOT estão encerrados. Defaults financeiros legados,
  mandato e configuração global de recepção observada permanecem inalterados.
  Integração normal concluída em `3318a595`: ROOT, DEV, executor e origin/main
  avançaram, com cinco alterações herdadas e árvores oficiais preservadas. Executor
  limpo, trava livre e integridade confirmada na leitura de20:55. Pages37861863628
  concluiu verde; manifesto HTTP200 contém esse commit. CI37861863705 terminou
  verde em09/10,01:41UTC: JUnit próprio recebido confirma3302 casos,3285 aprovados,
  16 pulados e uma falha esperada, zero falhas/erros inesperados. Lint e verificação
  de livro/rotinas/skills/portal passaram. Recibo novo no lote15, `CI_3318_REMOTA/`.
- VaR/ES diário: estudo externo encerrado com 3.157 confrontos sem divergência,
  20 testes literais e quatro controles independentes aprovados. ROOT recebeu os
  284 payloads autorais e os 13 da revisão. Os seis records sintéticos guardam apenas
  os finais; painel e riscos histórico/paramétrico isolados originais continuam ausentes.
  Não se certificam estimação, calibração, PIT ou carteira inaugural.
- WLS/HC2: quatro espécimes declarados, 139 confrontos, oito testes e Ruff aprovados.
  ROOT recebeu 204 payloads, leu a derivação KKT e refaz 38 confrontos dos mesmos
  casos de intercepto por média ponderada e alavancagem fechadas, sem CDP/oráculo autoral.
  O aceite é de matemática local; não valida adequação econômica ou geração de B/F/D.
  Provas privadas em `.cdp/estudos/20261008-wls-hc2-externo/`.
- Risco específico: seis microcasos e13 causais declarados passaram, com26 testes,
  Ruff0 e64 comparações numéricas válidas. ROOT recebeu212 payloads, leu código,
  oráculo, controles e contrato; reproduziu a API original byteidêntica sob1491
  leituras sem escrita/rede/processos. Confirmou mais17 confrontos por fórmulas
  fechadas de três casos constantes, sem CDP/oráculo autoral para o esperado.
  Piso, shrinkage e grupos têm aceite matemático delimitado; origem HC2/cap/país,
  janela, adequação econômica, calibração e PIT não foram certificados. Sem patch.
- Galicia: diagnóstico corrente recebeu revisão favorável delimitada, com 11 testes
  recebidos e cinco controles próprios. Consumidor perde política contábil e poder
  aquisitivo, conservando recepção observada/publicação ausente. O candidato separado
  de propagação V1 foi recusado por bloquear G2 do TTM legado não tipado. V2
  corrige essa regressão, mas foi recusada por admitir uma fonte explicitamente
  contraditória ao par nativo do componente. Ambos e suas revisões negativas estão
  encerrados e preservados. V3 ROOT muda somente o helper central sobreV2:
  fonte estruturada pode omitir o par; quando o declara, deve ser completo e
  coerente, sem preencher o topo.117 testes passaram (83 portáteis,9 documentais,
  25 legados), baseline9 financeiro+G2 literal393070bytes e guarda2965 leituras
  sem escritor/rede/processos. Revisão não autora encerrada favorável delimitada:
  122 aprovações, cinco controles próprios, baseline/API literais, sem transposição.
  ROOT recebeu43 arquivos e leu o parecer/controles/custódia.
  Extrator privado separado encerrou53 testes e extrai três componentes June26,
  com ponte anual específica, owners, contexto contábil e poder aquisitivo.
  Sua revisão encerrou65 casos aprovados,12 próprios e oráculo Decimal separado.
  ROOT recebeu31 arquivos, leu os controles/harness/oráculo e confirmou custódia/JUnit;
  esses recebimentos não são nova reexecução ROOT. Pins de recibos antigos
  restringem-no à reprodução fechada. Produtor observado separado prepara a API
  normal com RegistroArquivo/novas recepções e disponibilidade conjunta. Nenhum
  lucro real foi emitido no coletor oficial, sem TTM operacional/PIT/P0 liberado.
- Covariância fatorial: estudo Decimal externo encerrado sobre fonte física185 literal,
  quatro testes/seis variantes, zero falhas/erros/pulos e Ruff0. Duas meias-vidas,
  máscaras/pouco overlap, anualização252, PSD2×2 e zero/vazio conferem. ROOT recebeu208
  arquivos, leu programas/parecer e confirmou16 valores por fórmulas fechadas próprias,
  mais piso escalar exato do mesmo caso, sem novo cenário/CDP/seed. Guarda do autor
  e ROOT sem escrita de cálculo/rede/processo. Aceite local, sem estimação geral,
  adequação econômica, calibração, PIT ou P0; nenhum patch de fonte.
- Operação oficial: Diário nativo de 08/10 publicou `4c25ce4a`; mercado até 08/10,
  integridade confirmada e trava liberada. Portal agora HTTP200 no código3318a595. Cobertura
  permanece em 07/10 e sua atualização completa é determinada pela agenda antes da
  montagem de 09/10. As 12 automações permanecem no projeto AInotes, seção CDP,
  executor interno `.cdp/rotinas`; o clone externo não existe.
- P0 permanece aberto: C100/233=42,92% e revisão30/233=12,88%. Vintages/PIT,
  holdout, classificação financeira pendente, tarifa/vigência CL, caso E1 restante
  e carteira inaugural não se tornam concluídos por esta suíte. A senha do operador
  continua passo humano fora do Codex, conforme a passagem.

## Proveniência integrada e estudos P0 — 08/10/2026, 15:55 Brasília

- Diário nativo de08/10 concluiu pré-início e publicou `4c25ce4a` às19:25: base de
  mercado até08/10, integridade confirmada e trava liberada. Cobertura completa foi
  adiada pelo código para amanhã; retrato atual permanece07/10. Pages37853382611
  terminou verde e o manifesto HTTP200 confere4c25ce4a. O commit altera somente
  audit_log e sete arquivos novos de mercado, sem SRC/testes/configs/docs; por isso
  não dispara CI pelo filtro vigente. ROOT/DEV foram sincronizados por avanço normal,
  preservando cinco alterações herdadas e16 arquivos do delta DEV. A nova suíte ampla
  usará essa base oficial. Recibos nativos, de sincronização e portal estão no lote14.
- ROOT/DEV/executor/origin/main chegaram a `3b30c974` por integração normal: quatro
  caminhos de proveniência separam hash do arquivo de curadoria de bytes primários
  não arquivados. Curadoria conserva sua identidade; URL pública não autentica um
  documento não recebido. Nenhuma fórmula, cifra, confiança, mandato ou gate mudou.
  Livro/dados oficiais, identidade do executor e cinco alterações herdadas do
  Fechamento permaneceram literais. Integridade, executor e agenda passaram em leitura.
- Ampla10 local terminou em 08/10, 00:27 UTC: 2.906 casos, 2.889 aprovados, 16 pulados
  e uma falha esperada, zero falhas/erros; Ruff0 e 2.595 arquivos intactos. CI integral
  do reparo AST anterior `f278410`, execução `37703576248`, terminou verde: 2.896 casos,
  2.879 aprovados, 16 pulados e uma falha esperada. O JUnit remoto foi recebido e lido.
  CI integral de `3b30c974`, execução `37825047226`, terminou verde em08/10,20:20UTC:
  JUnit próprio confirma2.906 casos,2.889 aprovados,16 pulados e uma falha esperada,
  zero falhas/erros. Recibo novo em `.cdp/validacoes/20261008-integracao-14/`.
  Esse resultado não inclui os novos coletores. Pages37825047154 terminou verde e o manifesto HTTP200
  contém `3b30c974`, sem significar aceite financeiro. Recibos em
  `.cdp/validacoes/20261007-integracao-13/`.
- Fila oficial de 07/10 recebida em leitura: 233 modelos, 100 C, 30 em revisão, 105
  emissores na união dessas condições, 200 citáveis. Priorização não é correção.
  YPF: dez células Yahoo coincidem com o PDF oficial apresentado em USD, enquanto
  o coletor as rotula ARS e converte adicionalmente. A reprodução é privada em
  `.cdp/prototipos/p0-ypf-moeda/diagnostico-v1/`; captura atual é real, mas publicação
  primária UTC e recepção histórica não foram demonstradas. Nenhum override global,
  modelo corrigido, vintage retrospectivo ou promoção de confiança/PIT foi integrado.
- Estudo argentino delimitado reproduz os três G13 em código. Galicia/Supervielle
  têm comparativos sob IAS29 incompatíveis com o vintage Yahoo usado; TTM homogêneo
  não foi demonstrado, sem inflação presumida. LAR é commodity e sua divergência de
  ações não elimina prejuízo/G13 no diagnóstico. Pacote privado separado em
  `.cdp/prototipos/p0-bancos-argentinos/diagnostico-v1/`, sem patch financeiro.
- Novo estudo documental argentino usa fontes completas BCRA/IAS29 e oráculo Decimal
  externo: Galicia tem TTM documental delimitado em ARS de junho/2026; reconstrução
  integral por IPC e TTM Supervielle permanecem ausentes. ROOT conferiu 49 payloads e
  dois controles, todos literais, e reexecutou o oráculo: resultado byteidêntico, 325
  caminhos lidos, zero escrita/rede/processos/imports CDP. Os intervalos de resolução
  são condicionais ao arredondamento ao mais próximo; não certificam sua regra ou
  a causa do resíduo. Revisão não autora encontrou no PDF junho/2025 um cabeçalho
  literal contraditório na DRE usada pelo confronto IPC; LPA e balanço corroboram o
  número e competência, mas a extração precisa de ponte explícita. Parecer V1 recusou
  esse confronto; pacote autoral e revisão negativa foram preservados. V2 separada usa
  o numerador monetário LPA da página7 explicitamente rotulado06.30.25, contra o balanço
  da página5, e descarta a DRE ambígua da página6. A ponte anual balanço→DRE também foi
  validada. Seus77 testes passaram, incluindo51 herdados e cinco controles literais
  do revisor. Revisão V2 não autora favorável delimitada:83 casos verdes, resultado
  reproduzido e553 leituras comzero escrita/rede/processos/import CDP. ROOT recebeu
  os54 payloads autorais e14 da revisão, leu as pontes e seis causais próprios; nenhum
  consumidor financeiro foi transposto. Sem nova coleta. TTM documental junho/2026
  é separado dessa fonte; IPC integral e Supervielle continuam ausentes.
  Estudo em `.cdp/estudos/20261008-bancos-ias29-homogeneo/`; recibo ROOT no lote14.
- CVM persistente v2 tem revisão favorável apenas ao contrato privado. Ponte de QA
  corrente sobre fonte física `f278410` recebeu revisão independente delimitada e
  custódia ROOT, sem transposição. Novo delta privado sobre `3b30c974` usa ZIP/índice
  CVM públicos recebidos agora no fluxo normal; distingue recepção observada, DT_RECEB
  civil e publicação primária desconhecida. Candidato de cinco caminhos sobre3b passou
  151 casos (52 novos/99 legados), sem falhas/erros/pulos; default234 linhas literal.
  Oráculo documental confirma BPA1.01.02 de44mil/10mil BRL e só refaz as duas dívidas
  líquidas pela fórmula existente. Revisão não autora confirmou os valores e encontrou
  defeitos temporais corrigidos na composição: fuso ausente, máximo entre offsets e
  mistura civil/UTC.14 controles próprios passaram na cópia final.37 testes portáteis
  do fluxo/CLI e52 CVM literais, mais14 do revisor, passam na cópia normal composta.
  A opção passa `md.universe`: causal anterior2falhas, posterior3passes, default preservado.
  G2 tem uma lacuna do consumidor: com60 emissores sintéticos fixos e só metadados
  alterados, ausência/futuro/misto mantiveram9Compra/6Venda e `nao_aplicavel` com detalhe
  falso `sem demonstrativos`. O seletor API recusa esses recibos, mas o consumidor precisa
  de guarda própria contextual. O candidato G2 v1 passou seus 65 controles, mas foi
  recusado na revisão não autora: alterar só o recibo da contagem selecionada de SIM003
  para ausente, sem fuso ou futuro manteve G2 `ok`. Identidade/grão incompletos e lista
  truncada também passaram. Os 31 controles do revisor tiveram 20 passagens e 11
  vermelhos de contrato; sem erro de fixture na rodada final. V1 não foi transposto.
  V2 separado deve cobrir denominador, históricos e série de ações efetivamente usados,
  com vínculo completo dos participantes ao pacote. V2 foi congelado com 126 testes e
  default60 literal, mas o revisor encontrou incompatibilidade no contrato normal:
  `selecionar_pit` gera componentes por início/fim do período, sem frequência; V2
  descarta o início e bloqueia o TTM nativo válido, com valores e unidades inalterados.
  V2 não será transposto. Correção V3 separada deve preservar o grão e as composições
  nativas, incluindo acumulados/derivados, antes de nova revisão e suíte ampla.
  V3 foi congelado separadamente com158 testes do autor sem falhas/erros/pulos,
  default60 byteidêntico e60×5 cenários comzero alteração financeira. ROOT leu o
  módulo final e26 causais, verificou1656 payloads+3 controles sem diferença ou links.
  Revisão não autora favorável passou193 testes, incluindo35 controles próprios;
  ROOT recebeu os33 payloads declarados da revisão e conferiu as fontes selecionadas.
  A transposição ao DEV mantém os arquivos do autor e revisor byteidênticos. O patch
  bruto precisou apenas dos seis cabeçalhos Git de arquivos novos; a derivação e o
  original foram preservados. ROOT repetiu193 focais, sem falhas/erros/pulos. Ruff na
  raiz exigiu somente ordenar imports de seis testes: funções/assertivas AST e conjunto
  de imports permanecem literais, com recibo próprio; Ruff completo DEV passou. Suíte
  completa e integração continuam pendentes. Manifesto interno é
  completude dos usos, não autenticação documental, publicação ou PIT.
  Transporte público YPF tem66 testes e única coleta real pelo protocolo anônimo fechado:
  PDF junho com SHA original, recepção20:28:54.555923UTC, corte anterior recusado e leitura
  posterior aceita. Token não persistido; módulo só retorna bytes. Fonte e testes estão
  em DEV para compor conexão/guarda. Revisão independente do transporte passou 100
  controles e cinco casos do hook final, sem rede. ROOT transpôs os testes portáteis
  do revisor e conferiu 134 focais de transporte/parser/hook, zero falhas/erros.
  Conferiu também 73 focais públicos CVM/CLI, sem falhas/erros/pulos: 207 no conjunto
  anterior ao G2, com JUnit próprio. Isso não substitui a suíte completa do novo delta.
  Suíte ampla e integração desse novo lote continuam pendentes.
  Não são autoridade humana nem captura histórica PIT. V1 bloqueada permanece excluída.
- YPF USD adicional:46 identidades Decimal de balanço, resultado e caixa passaram nos três
  PDFs primários;390 entradas permaneceram literais em bytes/metadados. Rótulos de lucro
  controlador não absorvem OCI, empréstimos CP/LP são parcelas distintas e variação de
  caixa repetida é contada uma vez. Dívida líquida econômica, ΔWC, capex econômico,
  normalização e denominador contemporâneo ainda não estão certificados. Estudo em
  `.cdp/estudos/20261008-ypf-usd-integral/`; não habilita modelo USD completo em produção.
  Estudo adicional de ações confirma por bytes primários a eficácia do split em 04/08/2026
  e 1 ADS = 10 ações Classe D, relação já presente no universo. O 20-F informa 97.071.609 ADSs
  efetivos em 09/03, grão distinto da base total da companhia. Médias ponderadas IAS33,
  fluxos de recompra e rubricas monetárias não preencheram tesouraria quantitativa ou
  circulação líquida atual. ROOT conferiu 19 fontes e 10 saídas; SEC 403 permaneceu falha,
  não documento. Pacote em `.cdp/estudos/20261008-ypf-base-acoes/diagnostico-v1/`.
- Aura: PDF primário de 2Q26 em USD confirma patrimônio e ações no grão; confronto
  em Decimal teve 20 igualdades exatas entre 21 comparações. A soma do caixa operacional
  de 1S2025 difere em US$1.000, sem causa certificada. P/VPA com ações primárias segue
  acima de15; pontes documentais IFRS→ajustado não autorizam trocar o conceito para
  liberar G13/G13b. Estudo em `.cdp/estudos/20261008-aura-fonte-primaria/`, sem patch.
- Pré-análise E1 BR/MX/CL encerrou negativa: controle e cenário de volume local CL
  multiplicado por dez não efetivaram linha local chilena; a sonda declarou seu seed
  e também não produziu fill CL. Custos BR/MX/US confrontados; custos CL não exercidos.
  Caso7 continua aberto, sem afrouxar mandato, procurar seeds ou alterar a matriz
  histórica. Recebimento de custódia não é revisão econômica independente.
- Novo estudo CL recebeu manuais CMF6373/6372 aprovados em junho2026: subasta termina
  às16:00, negociação ao preço de fechamento segue até16:05. Aviso de vigência e tarifa
  aplicável não foram confirmados; pisoUSD28 é parâmetro do modelo, não taxa universal
  documentada. Álgebra independente expõe compensação short CL necessária à banda/net.
  Episódio sintético definido a priori encerrou sem alterar mandato: seis sessões,
  duas montagens, 36 linhas/49 ordens, US20/BR13/MX3/CL0; integridade nativa verdadeira.
  Oráculo de custos por ordem e identidades NAV passou no recorte; não é validação
  financeira integral, tarifa efetiva ou PIT. Três locais foram preteridas por ADR
  e quatro eram candidatas long sem ordem final. Alpha puro dos zerados e pesos
  intermediários não foram persistidos, portanto a causa individual não foi atribuída.
  Caso7 e custos CL continuam abertos, sem repetição/ajuste após o resultado.
  Fontes, rastreio e pacote encerrado em `.cdp/ensaios/20261008-e1-cl-contrato-v1/`.
- Auditoria externa ampliada desse ensaio rederivou 115 períodos de posições/FX,
  60 aluguéis ACT/360, financiamento, seis NAVs recursivos e 235 atribuições:
  1.422 comparações sem falha, 31 testes, Ruff0. O ajuste sintético declarado na fonte
  foi conferido em Decimal, sem chamá-lo de dividendo em caixa. ROOT leu código/fórmulas,
  conferiu 31 payloads selados e reexecutou o oráculo com zero writer/rede/processos:
  resultado byteidêntico, 573 payloads e 256 cópias de fonte originais intactos.
  Custos são dependência explícita do oráculo anterior; não nova certificação de tarifas.
  Caixa real, cotas, pagamentos de proventos, linha WLS estrutural efetiva e risco integral
  permanecem ausentes ou não rederivados. Prova em
  `.cdp/validacoes/20261008-auditoria/CL_FINANCEIRO_AMPLIADO/`; recebimento ROOT no lote14.
  Frente separada de álgebra das matrizes encerrou 12 casos base/evento, 141 pesos finais
  e 324 exposições: 5.262 comparações sem falha, 33 testes e Ruff0. ROOT leu código final,
  fórmulas e controles, conferiu 27 payloads e reexecutou com zero writer/rede/processos;
  resultado byteidêntico, entradas do ensaio e da auditoria financeira preservadas.
  B/D/F são inputs herdados; F/D já anuais, sem novo 252. Não certifica estimação,
  PSD universal, calibração, VaR/ES/beta/WLS/risco integral, CL/caso 7 ou PIT/E1/P0.
  Provas em `.cdp/validacoes/20261008-auditoria/CL_RISCO_MATRIZES/`; recibo ROOT no lote14.
  Estudo externo de estimação encerrou480 comparações e30 testes;478 concordam e duas
  violações locais do mínimo de pares foram reproduzidas. ROOT recebeu28 payloads e
  reexecutou com635 caminhos lidos, zero escrita/rede/processos/imports CDP, resultado
  byteidêntico. O fallback da diagonal NW restaura lag0 indevidamente com18/19 pares.
  Candidato separado altera uma linha para conservar ausência abaixo20;24 testes
  passaram, contra cinco falhas específicas no original. ROOT recebeu204 payloads e
  derivou16 microcasos inline sem fixtures privadas, com funções/assertivas AST literais;
  revisão não autora favorável:43 casos verdes,16 vermelhos contratuais no original,
  marginais suficientes preservadas literalmente. ROOT recebeu20 payloads e quatro
  referências selecionadas da revisão e transpôs fonte/testes ao DEV. Os oito confrontos
  de984 retornos ficam no pacote externo; ampla11 ainda pendente.
  `_build_model` exige pelo menos60 observações por fator, portanto impacto operacional
  ou econômico não foi demonstrado. Nada altera calibração, mandato, PSD geral ou P0.
- JBS: estudo encerrado com40 verificações, Ruff0 e24 entradas intactas. Código normal
  FCA25+26 seleciona NV/ITR160350; não há erro de identidade SA a corrigir. HTML/XML SEC
  integrais arquivados confirmam conflito entre texto da capa e escala3 dos fatos de A/B.
  FRE e ITR têm grãos distintos; coincidência numérica não prova dupla subtração de
  tesouraria. Nota20 não contém ponte de quantidades. G13c continua bloqueado, sem patch.
  Estudo em `.cdp/validacoes/20261008-auditoria/JBS_IDENTIDADE_CVM_FRE_REVISAO/`;
  capturas e observação inicial em `.cdp/estudos/20261008-jbs-capital/`.
- Releitura nativa de 08/10 confirma esta conversa e o projeto AInotes na seção CDP;
  as 12 automações permanecem ativas, com horários e IDs preservados. Leitura do executor
  às18:16 confirmou integridade, identidade local-pc/Codex, árvore limpa e trava livre;
  Diário19:22 e montagem inaugural09/10 continuam na agenda. Executor e trabalho
  ficam na pasta interna. A rotina nativa Cobertura de 07/10 falhou antes de usar
  ferramentas por limite da conta. Leitura atual da conta indica uso permitido;
  isso não reclassifica a chamada anterior como sucesso. Próximo disparo segue a agenda.
- P0 oficial segue C100/233=42,92% e revisão30/233=12,88%, acima dos limites. Carteira
  inaugural, E1 integral, PIT/E2 e senha humana seguem pendentes. Não confundir verde
  técnico, fila de reparos ou ensaio privado com aceite financeiro ou publicação.

## Lote12 integrado e reparo da comparação AST — 07/10/2026, 20:36 Brasília

- ROOT/DEV/executor/origin/main chegaram normalmente a5f8318, preservando literalmente
  book/data do commit oficial0f887cd. Integridade, identidade Codex e agenda passaram;
  Pages37700592759 success, manifesto HTTP no commit integrado. Ampla9 local permanece
 2872 aprovações,16 pulados e um xfail, sem falhas/erros.
- CI37700592662 terminou failure:161 casos,160 aprovados e uma falha, zero erros.
  O teste AST usava referência3.13, mas ast.dump3.12 inclui campos opcionais vazios.
  Original reproduziu vermelho3.12/verde3.13; SRC financeiro e golden permanecem
  byte literais. Diagnóstico/JUnit preservados em
  `.cdp/validacoes/20261007-auditoria/CI_37700592662_AST_DIAGNOSTICO`.
  Renderer estrutural somente no teste passou ambas versões; revisão independente
  confrontou136 renderizações,13 pares semânticos e cinco mutações financeiras reais.
  Integração normal desse teste/documentação para nova CI; nenhum sucesso remoto presumido.
- Proveniência de curadoria recebeu revisão favorável146 focais em a5f. Correção do
  patch acrescenta só o cabeçalho Git do teste novo; quatro arquivos transpostos
  literalmente ao DEV. Dez focais passaram, sem falhas/erros/pulos; ampla posterior
  ainda necessária. Os28 pacotes/contexto/seis modelos/memórias preservaram cifras;
  seis modelos históricos completos ficaram byte idênticos. Curadoria não autentica
  bytes primários não capturados, nem promove confiança ou reinterpreta históricos.
  Recibos novos em `.cdp/validacoes/20261007-integracao-13`.
- Episódio E1 de squeeze recebeu revisão delimitada ao caso10 na fonte5cb:11 registros,
  três montagens,48 passos,21 focais próprios e oráculo70 linhas/100 ordens. Volume
  ausente0/264, terceiro stop natural e binding de risco ausente em sete registros
  permanecem explícitos. Matriz antiga preservada; adendo prospectivo
  `.cdp/validacoes/20261007-auditoria/E1_ADENDO_SQUEEZE_EPISODIO_20261007.md`.
- CVM persistente v1 continua bloqueado. V2 nova tem236 controles do autor e revisão
  não autora em conclusão; nenhuma transposição operacional ou autoridade humana.
  P0 oficial continua C100/233=42,92% e revisão30/233=12,88%; E1 integral/PIT/E2,
  senha humana e carteira inaugural continuam abertos.

## Ampla9, publicação oficial e candidatos privados — 07/10/2026, 20:05 Brasília

- A ampla9 terminou com código0, Ruff0 e os664 arquivos intactos: 2889 casos,
  2872 aprovados,16 pulados e um xfail, zero falhas/erros; JUnit2863,688s.
  Recibo `.cdp/validacoes/20261007-integracao-12/AMPLA9_TERMINAL.json`,
  SHA c3884646a178afcb35d6305337106b2b8a3dc7099cbaf23e8d9da0a2167394d3.
  Fonte:20 paths RI/atribuição revisados, reparo somente do teste de custo e CI150min.
  Integração normal em main e executor em andamento; CI completa remota pendente.
- O reparo de custo passou no Ubuntu, run37694889308/commit2cec4a5: um caso,
  zero falhas/erros/pulos. A revisão independente conferiu992 payloads e29 linhas
  de comissão em Decimal; integridade/replay/leitura sem escrita foram alcançados.
  Isso não transfere sucesso à CI completa de5cb, cancelada com falha observada.
- A rotina diária nativa publicou mercado/retrato completo de07/10 em0f887cd,
  confirmou integridade e liberou a trava. Os632 arquivos do retrato conferem,
  e Pages37697600912/manifesto HTTP correspondem ao commit. Só book/data diferem
  de5cb nesse commit oficial; preservar integralmente seus efeitos na integração.
  Retrato oficial: C100/233=42,92%, revisão30/233=12,88%, ambos acima dos limites.
  A sombra8.5 é outro recorte, com C102/233=43,78%; não misturar os vintages.
- A auditoria dos26 avisos econômicos conferiu1060 payloads e2638 originais com
  SHA/metadados. Sem erro financeiro reproduzido no recorte; alertas preservados.
  Comprovada ambiguidade em28 vínculos de SHA de curadoria junto à URL primária:
  correção prospectiva em cópia privada, sem reassinar histórico ou mudar cifras.
- CVM persistente v1 privado teve231 casos verdes, mas revisão formal adicional
  reproduziu três falhas: checkpoint escrito antes da validação completa do grafo.
  Candidato bloqueado; diagnóstico preservado e v2 nova em preparação. Nenhuma
  autoridade humana, PIT, API/CLI ou integração operacional foi criada. V3 anterior
  mantém revisão delimitada154; não copiar o candidato persistente v1 ao DEV.
- Novo episódio único E1 de squeeze/preço recuperado/volume ausente passou os20
  focais próprios e um legado; congelamento/revisão ainda pendentes. E1 integral,
  PIT/E2, senha do operador e carteira inaugural permanecem abertos. Rotinas12,
  fund3 e alterações herdadas ROOT5 continuam literais; sem writer operacional DEV.

## Novo lote em DEV e diagnóstico remoto — 07/10/2026, 19:15 Brasília

- Main e executor foram sincronizados normalmente em `5cb2d4a`, com identidade,
  integridade e custódia conferidas; Pages desse commit está no ar. O resultado local
  ampla8 é o descrito abaixo. A CI desse commit não terminou verde: cancelamento por
  90 minutos, uma falha anterior observada e JUnit ausente. O provável item892 passou
  Mac3.12; diagnóstico focal Ubuntu `37691330092` confirmou falha no mesmo nodeid:
  ordem natural11 ações versus expectativa fixa12. A asserção da comissão passou.
  Fonte/testes/configuração/lock desse diagnóstico são literais5cb; só o workflow
  difere no diagnóstico original do ramo `codex/cdp-ci-custos`. Reparo revisado usa
  Decimal sobre todas as ordens efetivas, preço/FX arquivados e mandato; não força
  ações ou solver. Novo diagnóstico remoto `37694889308` está despachado sobre
  `2cec4a5`, com esse teste e guarda SHA exata; terminal ainda pendente.
- RI fluxo v2 recebeu revisão independente favorável delimitada: 83 portáteis,
  30 controles próprios, cinco CLI e duas transições legado→primeiro RI. Autoridade,
  corte, mapa de configuração e reserva são validados antes de qualquer reparo/escrita.
  Default39 literal inclui três emissores e três ETFs simulados; não ETF vazio.
  Nova fonte sobre5cb conserva o contrato atual de custos. Nove paths transpostos
  somente ao DEV; não copiar Runtime da v1/base887.
- Atribuição v2 recebeu revisão independente root: 95 portáteis e cinco próprios
  finais verdes, quatro pares públicos com três modelos completos byte idênticos,
  AST integral dos helpers reconstruído literal. Mudança de base/moeda/unidade/grão/
  conceito ou domínio desconhecido recusa intermediários; endpoints permanecem.
  Onze paths transpostos somente ao DEV, sem produzir G7 ou modelo primário virtual.
  Um diagnóstico inicial do roteiro próprio selecionou fontes sintéticas inexistentes
  e foi corrigido; registros anteriores preservados, sem alteração do candidato.
- Composição de 20 paths transposta literalmente e Ruff completo verde. Nova ampla
  necessária. Os132 focais da composição passaram sem falhas/erros/pulos; reparo do
  teste de custo tem revisão independente delimitada e foi transposto ao DEV. Ruff
  completo passou novamente. CI terá150 minutos e fail-fast com JUnit; sucesso
  continua exigindo todos os casos. Nova ampla ainda necessária.
  Recibos e estado: `.cdp/validacoes/20261007-integracao-12/INTEGRACAO.md`.
- CVM nativo v3 privado congelado com112 focais do autor e revisão independente em
  concluída favorável delimitada, com154 casos distintos. Recebimento real por
  processo entra na disponibilidade; JSON não restaura
  autoridade anterior. Não é integração CLI/livro/retomada persistente, cross-host ou PIT.
- Alias Yahoo acrescentou869 fatos e zero mudança nos62.804 números econômicos do
  controle causal. ΔWC segue ausente nos191 não financeiros. Rubricas primárias3tentos/
  AXIA revisadas: elegibilidade documental limitada; Adição AXIA não é novo contrato.
  Classificação3tentos recebeu revisão independente delimitada de436 células e
  nove identidades; conserva ΔWC completo/capex econômico/FCFF e disponibilidade
  operacional ausentes. A dupla barra da nota29 ocorre na camada textual, sem erro
  visual comprovado. Consumidor autenticado e classificação completa seguem pendentes.
- E1 provisório5cb foi revisado com24 posições sintéticas anteriores: recusa do marcador,
  retomada literal e cadeia íntegra/incompleta. Não substitui captura intraday real ou
  matriz E1 integral. P0 mantém C102/233=43,78%>35%; PIT/E2/carteira inaugural abertos.
- As12 automações mantêm IDs, horários e executor interno. Nenhuma gravação operacional
  por esta sessão. Senha do operador verificada apenas por existência: ausente; passo
  humano no terminal do titular solicitado conforme PASSAGEM_CODEX §4, sem receber senha.

## Lote técnico após a ampla 8 — 07/10/2026, 16:54 Brasília

- A ampla 8 local concluiu com código 0: 2.801 casos, 2.784 aprovados, 16 pulados e um
  xfail, zero falhas/erros. Duração JUnit 2.727,653 s; harness Codex, São Paulo e UTF-8.
  Os 652 arquivos testados permaneceram intactos. Ruff completo passou antes da execução.
  Recibo: `.cdp/validacoes/20261007-integracao-11/AMPLA8_TERMINAL.json`.
- O lote reúne custos por ordem v2 e leitores que preservam ausência, alias Yahoo D&A da
  DFC e API RI opt-in/guarda ETF vazia. Revisões e focais estão no registro da integração 11.
  Integração normal em main, push sem force, sincronização do executor e CI remota ainda
  precisam concluir; resultado remoto de 887f744 não se transfere a este lote.
- Este registro altera somente documentação após o terminal. Fonte, fixtures, configuração,
  fórmulas, mandato e gates testados permanecem iguais. Executor79, ROOT5, fund3 e TOMLs12
  passaram a conferência de custódia. Não houve escrita operacional.
- Seis chamadas nativas foram observadas: Risco aguardou efetivamente 13:30 e 16:03,
  com um gate por chamada. O pré-início encerrou sem trava/publicação; origem automática/
  manual continua desconhecida. As 12 tarefas mantêm IDs e horários, seis famílias,
  projeto atual AInotes e executor interno `.cdp/rotinas`.
- Ligação RI à coleta/gravação/reprodução normais continua em cópia privada. Novo episódio
  233/8 contou C101/233=43,34763948497854%, com corte de captura observado, ainda em
  verificação integral e inventário causal. Não substitui a fonte oficial nem o C100 de
  outra coleta. A atribuição entre retratos permanece indisponível, com motivo explícito;
  estágios derivados autenticados são outra frente privada, sem relaxar guarda primária.
- CVM nativo v2 recebeu parecer independente favorável somente ao reparo estrutural local
  R1: 69 portáteis, 43 checks próprios e duas provas causais. A entrega do digest ocorre
  depois do limite estrutural; o consumo prospectivo ainda exige handoff externo tipado,
  recebimento autenticado e inclusão da entrega na disponibilidade. Não transpor como
  produção. Publicação/recebimento financeiros nulos, PIT falso e residual/classificação
  documental permanecem. Parecer: `.cdp/validacoes/20261007-auditoria/CVM_NATIVO_V2_REVISAO/PARECER.md`.
- P0 oficial permanece C102/233=43,78%, acima de 35%. E1 integral, PIT, E2 e carteira
  inaugural continuam abertos. Ampla verde é aceite técnico delimitado, não financeiro.

## Próximo lote em DEV — 07/10/2026, 15:42 Brasília

- Main/executor continuam `887f744`, CI remota verde do lote anterior. As 12 automações,
  executor79, ROOT5 e os três mandatos permanecem preservados; nenhuma gravação operacional.
- Custos financeiros v2 receberam revisão independente delimitada: 139 casos ordinários,
  três episódios naturais e oráculo Decimal. A apresentação de ausência integral como zero
  foi reparada em anexo separado, com 13 portáteis e 21 próprios independentes, preservando
  os leitores v0/v1, zero explícito, vazio e subtotal misto. Transposição literal de 14 paths
  apenas ao DEV, sem alterar fonte histórica ou propostas aprovadas.
- Custos mais Yahoo: 201 focais passaram, Ruff completo verde, 637 arquivos intactos durante
  a rodada. A primeira invocação apontava um módulo inexistente e executou zero casos; o
  diagnóstico RC4 foi preservado separado. O resultado válido está em
  `.cdp/validacoes/20261007-integracao-11/FOCAIS_CUSTOS_YAHOO.json`.
- RI misto v2 e o anexo portátil receberam revisão independente favorável delimitada:
  44 portáteis e 26 próprios verdes; mesma cadeia 233/8 e guarda de ETF vazio. Transposição
  literal de 22 paths ao DEV, com 44 focais e Ruff completo verdes; 652 arquivos preservados
  durante a rodada. Recibo: `.cdp/validacoes/20261007-integracao-11/FOCAIS_RI.json`.
  A autoridade externa ainda precisa alcançar coleta, gravação e reprodução normais; essa
  ligação permanece em cópia privada e não foi incluída na transposição da API.
- CVM nativo privado: 44 focais do autor; revisão independente reextraiu documentos e identificou
  aceitação de catálogo criado após o corte. V1 fica bloqueado e congelado. Exige nova versão
  com máximo de criação e dependências, disponibilidade conservadora e nova revisão.
  Publicação/recebimento nulos, PIT falso, classificação e residual documental pendentes.
- Ampla integrada e sincronização ainda necessárias. P0 oficial C102/233=43,78% permanece
  acima35%; E1 integral/PIT/E2/carteira inaugural não recebem aceite deste lote.

## Executor integrado e próximo lote — 07/10/2026, 14:34 Brasília

- Main/executor em `887f744`, após integração normal e sincronização. Ampla 7 local:
  2.628 aprovados, 16 pulados e um xfail; CI remota dos dois jobs concluída verde,
  JUnit baixado com 2.645 casos, zero falhas/erros e 17 skipped (inclui xfail).
  Recibos: `.cdp/validacoes/20261007-integracao-11/CI_887_TERMINAL.json` e
  `CI_887_JUNIT.json`. Não confundir esse lote com os candidatos seguintes.
- Cinco chamadas nativas observadas. A quarta aguardou efetivamente 192,2286 s até
  13:30, com um gate; a quinta entrou após 14:07 e avaliou às 14:08:55, sem espera.
  Saídas normais de pré-início, sem trava, registro ou publicação. Origem automática/
  manual desconhecida. As 12 automações, IDs, horários e arquivos estão preservados.
- Revisão independente dos avisos P0 identificou perda do identificador D&A da DFC
  no adapter Yahoo. Reparo de sete linhas mantém literalmente os fatos legados e
  adiciona `d_a_dfc` apenas ao valor explicitamente extraído da DFC, após os mesmos
  filtros. Treze testes do autor, 89 herdados, nove próprios e oráculo Decimal dos
  sete raw/62 aliases passaram. Anexo portátil reproduziu seis falhas na versão
  anterior e passou nove no candidato. Transposição somente ao DEV, com 98 focais
  verdes e Ruff; nova ampla e integração ainda pendentes. AURA segue defasada;
  Δgiro/ROU ausentes, rubricas da DRE e publicação estimada não foram promovidas.
- Custo por ordem v2 congelado e privado, 151 casos distintos; revisão independente
  em andamento. Estimativa planejada e débito preenchido são contratos explícitos,
  incorporados antes do hash, com versões v0/v1 seladas preservadas.
- Consumidor RI do universo misto em fechamento de provas e ainda sem revisão final/
  transposição. Suporte temporal de magnitude v2 passou 82 casos do autor e 40 próprios
  independentes; referências CVM/FCA/universo nativas de Intelbras foram preparadas,
  mas adapter nativo continua em desenvolvimento. Publicação/recebimento desconhecidos
  permanecem nulos, disponibilidade observada conservadora e PIT falso.
- Fonte real 8-5 continua C102/233 = 43,78%, acima de 35%; a nova composição privada
  não substitui livro oficial nem encerra P0/E1 integral/PIT/E2/carteira inaugural.
  A metodologia financeira permanece `2026-10.8`; mandato e gates não mudaram.
  Quadro e recibos: `.cdp/TAREFAS.md`, `.cdp/AGENDAS.md` e
  `.cdp/validacoes/20261007-integracao-11/INTEGRACAO.md`.

## Resultado integral do lote técnico — 07/10/2026, 12:54 Brasília

- Ampla 7 concluiu com código 0: 2.645 casos, 2.628 aprovados, 16 pulados e um
  xfail, zero falhas ou erros. Harness Codex, São Paulo e UTF-8 explícitos. Os 629
  arquivos testados ficaram intactos do início ao terminal. Ruff completo passou.
  Resultado: `.cdp/validacoes/20261007-integracao-10/suite-cdp-ampla-7-conclusao.json`;
  JUnit SHA-256 `ff3f595655b46300f2fd0cb330bf7050a552277c04467f9d0436ce5bae823e52`.
- Lote: composição preserva marcadores de barras provisórias e verifica o vintage
  do booking; comandos de tese/nota declaram a mente; espera opcional antecede o
  único gate da própria rotina. Skills e plugin 1.5.3 acompanham o procedimento.
  CI conserva toda a suíte, com 90 minutos, harness Codex e relatório JUnit.
- Custódia após o terminal confirmou os 79 arquivos operacionais, as cinco alterações
  locais do Fechamento e o mandato nos três checkouts. Este registro altera somente
  documentação após os testes; código, fixtures e configuração testados são os mesmos.
  A integração normal e a sincronização do executor precisam confirmar os hashes
  efetivos, identidade e integridade; não usar force push.
- As 12 automações permanecem ativas, mesmos IDs, seis famílias, projeto atual
  AInotes e executor interno. Releitura de 12:29 aprovou 120 critérios. Duas chamadas
  chegaram antes do nominal, sem efeito operacional; origem e pontualidade não
  certificadas. Quadro local: `.cdp/AGENDAS.md` e `.cdp/TAREFAS.md`.
- Consumidor RI v3 recebeu revisão ordinária independente, 39 focais e oito próprios,
  paridade integral .4–.8 e nova cadeia/reabertura. Continua privado, restrito a AMX,
  com publicação/recebimento desconhecidos e PIT falso. Magnitude documental tem
  conferência independente delimitada: saldo Intelbras e 16 identidades confirmados;
  autoridade operacional ausente e derivador com múltiplas publicações None pendente.
- Uma auditoria financeira da reserva sintética identificou conflito do mínimo por
  ordem no pico mexicano. Reparo prospectivo autenticado segue privado, fora deste
  lote. P0 mantém C 102/233 = 43,78%, acima de 35%; E1 integral, PIT/E2 e carteira
  inaugural continuam sem aceite. Testes técnicos verdes não encerram esses gates.

## Espera revisada e validação integral — 07/10/2026, 12:04 Brasília

- Espera opcional `--aguardar-horario` revisada independentemente: 128 focais v1,
  nove casos próprios, 127 do anexo e 42 portáveis em cópia relocada verdes. São
  rodadas sobrepostas, não somadas. Patch de 22 caminhos transposto literalmente;
  somente rotinas.py no núcleo, skills/espelhos/plugin 1.5.3 e regressão portátil.
  Os testes portáveis usam o checkout corrente, sem origem histórica privada.
- Somente o próximo cron da própria tarefa hoje em até cinco minutos é aguardado.
  Não há Runtime/agenda/gate/trava/registro antecipados; configuração e relógio são
  relidos depois, com uma avaliação. Horários/tolerâncias/mandato/RRULE iguais.
  Prompts ativos consultam o procedimento canônico; nenhuma automação foi copiada.
- Revisão do adapter RI v2 terminou com 20 ordinários independentes, reabertura e
  paridade literal; consumo por contexto/modelos segue em novo protótipo privado.
  Reserva inaugural tem parecer delimitado concluído, sem aceite E1 global.
- Main/executor continuam fd8e29a. Fonte seguinte e suíte ampla 7 serão congeladas
  após Ruff; não integrar este lote antes do resultado completo. C 43,78% e P0,
  PIT/E2/E1 global/carteira inaugural continuam pendentes.

## Próximo lote e conferência das rotinas — 07/10/2026, 11:34 Brasília

- A ampla 6 terminou com código 1: 2.597 casos, 2.577 aprovados, três falhas, 16
  pulados e um xfail, zero erros. Os 355 arquivos testados ficaram intactos durante a
  execução; mandato, 79 arquivos operacionais e cinco alterações locais do Fechamento
  preservados. Não recebeu aceite técnico. As falhas são de mente esperada, não do reparo
  provisório: instruções de pacote omitiram `--mind` e uma fixture CLI criou tese
  `claude-code` sem declarar essa mente no comando, em ambiente `CDP_HARNESS=codex`.
- Depois do terminal, o pacote foi corrigido com quatro argumentos de mente explícita,
  validado em 23 focais privados e revisão independente de 84 combinações puras;
  transposição literal para DEV. A fixture de tese explicita o autor no subcomando,
  exercita três ambientes e passou o módulo completo de 44 casos em fonte privada;
  também transposta literalmente. A primeira tentativa privada dessa fixture colocou
  o argumento no nível errado da CLI; falha preservada, posição corrigida na segunda.
  Nenhuma guarda de autoria relaxada. A CI em DEV passa a exercitar `CDP_HARNESS=codex`,
  com limite de 90 minutos e JUnit. Nova ampla e Ruff ainda necessários antes de integrar.
- As 12 automações continuam ativas, mesmos IDs e projeto, seis famílias e executor
  interno; nova releitura fez 120 verificações. Chamada nativa às 11:04:29, antes do
  nominal 11:07, foi recusada com código 10 sem trava/publicação/manual. A origem do
  disparo e pontualidade não estão certificadas. Espera curta opcional em CLI está em
  protótipo privado: nenhuma agenda, tolerância ou prompt ativo foi alterado.
- Reserva inaugural privada terminou 27 testes, decisão natural e episódio de recusa A
  seguido de reabertura e recuperação B; revisão independente em fechamento. RI AMX v4
  teve conferência financeira independente de seis fatos e 42 casos ordinários;
  adapter privado v2 tem 20 testes e paridade de 233 pacotes nas versões `.4`–`.8`,
  em revisão independente. Nenhum adapter foi transposto nem liberou P0/PIT/modelos.
- Mecanismo documental privado de magnitude passou 38 casos sintéticos/ordinários.
  Reextração real Intelbras conserva o saldo de 10 mil reais, mas autoridade operacional,
  variação reconciliada e classificação permanecem abertas. Sem promoção de confiança.
- Quadro simplificado: `.cdp/TAREFAS.md`; conclusão e transposições em
  `.cdp/validacoes/20261007-integracao-9/`. Main e executor continuam `fd8e29a`.

## Rotinas internas e novos controles — 07/10/2026, manhã

- As 12 automações foram relidas nativamente no Codex, sem IDs novos: projeto atual
  AInotes na seção CDP, modo Local, executor interno `.cdp/rotinas`, seis famílias
  funcionais e nomes explícitos de reservas. Agenda, modelos e preferências de notificação
  foram preservados. Os prompts consultam `cdp rotinas prompt` e seguem o protocolo
  canônico; gate sem pendência encerra normalmente. A primeira execução real do agendador
  continua não observada. A movimentação da conversa real na barra lateral não foi confirmada.
- `44fa149` é o código integrado; `fd8e29a` acrescentou o registro documental e foi
  sincronizado nos três checkouts. O portal atual foi verificado no ar para `fd8e29a`,
  com manifesto, três rotas e valuation iguais ao executor. A CI de `44fa149` foi cancelada
  por concorrência após esse registro; a CI 37619400335 de `fd8e29a` foi cancelada pelo
  limite de 45 minutos, com último progresso de 58% e livro/rotinas/skills/portal aprovados.
  A anotação oficial e o log foram preservados; não há resultado completo remoto. Em DEV,
  o limite passa a 90 minutos e a mesma suíte gera JUnit/tempos, com upload do relatório.
  Essa alteração ainda não foi integrada nem executada remotamente.
- Novo caso E1 de barra provisória na segunda montagem encontrou defeito na fonte física
  8-5: `MarketStore.load` reconstruía o manifesto sem a marca e o driver completava
  indevidamente o fechamento. Episódio original, falha e bytes preservados. Reparo privado
  v1 conserva marcadores e verifica o próprio vintage do booking; 16 focais e dois drivers
  concluídos, com seis diários normais economicamente iguais e contrafactual incompleto
  recusado antes de MOC/NAV. A proposta natural era manutenção; havia 25 posições prévias,
  sete B3 e 18 US. Nenhuma nova ordem foi fabricada. Revisão independente confirmou a
  recusa, mas encontrou horário da barra futura em visão parcial. V2 separado foi validado em
  fonte própria: marcador elegível permanece e o carimbo global fica desconhecido quando
  a visão corta qualquer data original. Os mesmos 17 portáveis mostraram 10 falhas na origem,
  quatro no v1 e zero no v2. Revisão independente conferiu 788 arquivos, paridade econômica,
  24 visões e quatro recusas com carimbo ausente, sem novo achado material. Os dois módulos
  e um teste portável foram transpostos literalmente para DEV; Ruff e focais verdes. A suíte
  ampla 6 é a próxima validação. Main/executor ainda não receberam o reparo; captura intraday,
  ordem nova impedida e E1 integral seguem abertos.
- RI privado v2 fechou identidade estrutural AMX/master, mas a revisão reproduziu alteração
  da custódia financeira após autenticação, permitindo declarar horário de coleta falso.
  V2 e o probe foram congelados como bloqueio. V3 privado recebeu custódia financeira
  fixa, passou 78 focais e reextraiu os mesmos seis saldos; a revisão confirmou duas falhas
  remanescentes de identidade: troca pública do master/rótulo aceita AMX como outro emissor;
  troca pública do hash de configuração aceita coleta SEC falsa sob a âncora original.
  Nenhuma antecipação global foi demonstrada, pois o master posterior domina o corte.
  V4 privado separado fixa também master/identidade, passou 131 focais e reextraiu os seis
  saldos com captura/raízes preservadas. A ferramenta interrompeu duas tentativas de revisão;
  nova conferência contábil independente está em curso. O adapter até o modelo continua
  desenho, sem transposição. Primeira publicação permanece desconhecida e captura atual
  não é PIT histórico.
- Intelbras: reextração independente do CSV/XML/PDF/XLSX e PDF RI original confirmou
  saldo consolidado de aplicações de R$ 10 mil em 30/06/2026, com 16 identidades contábeis
  fechadas. A afirmação categórica de erro de escala era falso positivo dessa heurística.
  A nota documenta resgate da garantia Khomp, mas não reconcilia toda a movimentação;
  R$ 270 mil permanecem sem atribuição. A mensuração diverge entre plano de contas e nota;
  aplicações já incluídas em caixa não podem ser somadas novamente. Contrato privado de
  confirmação documental preparado, sem implementação, preenchimento, promoção de
  confiança ou alteração de gate. Formatos/hosts do mesmo filing não viram corroboradores
  econômicos independentes; publicação inicial/PIT não foram certificados.
- Quadro local e evidências: `.cdp/AGENDAS.md`, `.cdp/TAREFAS.md`,
  `.cdp/ensaios/20261007-provisorio-segunda-montagem-reparo-v1/EVIDENCIAS.md` e
  `.cdp/validacoes/20261007-auditoria/{E1_PROVISORIO_REPARO_REVISAO,
  RI_CAPTURA_OBSERVADA_V2_REVISAO,INTELBRAS_APLICACOES_REVISAO}/EVIDENCIAS.md`.
  A leitura de 12:58 UTC confirmou os 189 arquivos de núcleo nos três checkouts, os
  79 arquivos operacionais do executor, cinco arquivos locais do Fechamento e mandato
  intactos. P0, E1/E2 e primeira carteira continuam pendentes.

## Desenvolvimento científico e agendas — 07/10/2026, madrugada

- Fechamento técnico atual: suíte ampla 5 completa, 2.565 aprovados, 16 pulados e um
  xfail, zero falhas/erros em 2.582 casos; Ruff aprovado. Antes da atualização documental,
  os 351 arquivos congelados continuavam iguais, assim como os 79 arquivos operacionais,
  cinco arquivos locais do Fechamento e mandato. Conferência independente confirmou
  os 351 hashes e os 189 arquivos da fonte física 8-5. A metodologia é `2026-10.8`;
  8-5 identifica uma cópia física, não uma nova versão metodológica. Código `44fa149`
  integrado por fast-forward, enviado ao GitHub e sincronizado no executor pelo comando
  canônico; identidade, integridade e estado verdes. O portal desse código foi confirmado
  no ar (manifesto, três rotas HTTP e valuation iguais ao executor). Às 09:11, a CI
  37617785317 ainda estava nos testes; o job de livro/rotinas/skills/portal havia passado.
  Registro documental posterior não altera o núcleo testado nem os bytes operacionais.
- Os ensaios finais dessa fonte concluíram 233 empresas/oito ETFs e 23 pregões/cinco
  montagens/94 etapas. Os CSVs de modelos e ETFs são iguais aos da fonte temporal anterior;
  JSONs de cobertura diferem somente nos instantes de conhecimento e hashes derivados.
  A comparação do replay preserva a economia; tempos do solver e hashes de encadeamento
  podem diferir. Os quatro livros históricos `.4`–`.7` foram conferidos sem alteração.
  Confiança C permanece 102/233 (43,78%), acima de 35%; Compra, Venda e revisão passam.
- Novo episódio completo de atraso em fechamento antecipado: 11 pregões, duas montagens,
  48 etapas e 25 posições anteriores; decisão um segundo depois da margem foi recusada,
  preservando ações, sem proposta, booking ou custo naquele dia. Integridade e retomada
  selada passaram, com revisão independente. Dados simulados e alteração contrafactual
  somente da data de início; o episódio fecha esse caso delimitado, não toda a matriz E1.
- Protótipos privados, fora da integração: giro v4 teve 99 focais e revisão independente
  verdes, inclusive fuso omitido e competência futura recusados; faltam insumos e adapter
  reais. Capital por classe teve 41 focais, com associação AFYA→STONE e disponibilidade
  futura recusadas; unidades reais continuam ausentes e G13c bloqueado. Patrimônio AMX
  foi reextraído de PDF oficial e conferido independentemente, com identidades exatas;
  publicação inicial desconhecida. Extrator privado por captura observada passou 39 focais,
  mas a revisão reproduziu associação entidade→IID aberta: não pode alimentar modelos
  ou gates até fechar esse vínculo. Nenhum protótipo altera o livro oficial.
- Atualização do lote temporal: o coletor completo real da fonte física 8.4 concluiu 233
  empresas e oito ETFs, com recálculo integral verde. O replay real dessa fonte concluiu
  23 pregões, cinco montagens e 94 etapas; a comparação somente leitura com a fonte 7
  encontrou posições, propostas, custos, P&L, risco e atribuição exatamente iguais.
  Os quatro livros `.4`–`.7` foram verificados integralmente sem alterar seus bytes.
  São ensaios privados retrospectivos. O executor oficial recebeu o código `.8`, conservando
  o livro em pré-início; nenhum desses ensaios foi adotado como operação oficial.
- A suíte ampla 4 terminou: 2.475 aprovados, 32 falhas, um erro, 16 pulados e um xfail;
  os 349 hashes de origem permaneceram intactos. As fixtures agora reabrem/copiam mercado
  físico com o livro; 109 casos distintos passaram em validações privadas, conservando
  as asserções, exceto duas alterações documentadas no relatório: copiar sua fonte física
  e substituir a premissa de liquidez integral por um oráculo independente que conserva
  o preço/volume ausente e a limitação parcial. Três falhas de risco/rotina também passaram
  em cópia privada. Não somar focais sobrepostos como uma suíte completa.
- Preços zero/infinito no driver completo revelaram falhas nos consumidores de marcação,
  retorno, painel e evento societário. Reparo privado v3 aprovado independentemente:
  quatro contrafactuais e baseline, sete pregões/duas montagens cada, íntegros e idempotentes;
  economia e risco de zero/infinito equivalentes à ausência, sem modificar brutos;
  baseline normal com 6.950 campos numéricos e quatro CSVs financeiros exatamente iguais.
  Os três consumidores, 54 testes materiais e as fixtures delimitadas foram transpostos
  para DEV; a suíte ampla 5 confirmou sua integração técnica. E1 integral e E2 seguem abertos.
- O teste de gate em pasta sem Git próprio herdou o repositório pai e criou uma trava remota.
  O registro comprovou o ID do próprio teste; a trava foi liberada por esse ID, sem force,
  preservando `main` e os arquivos oficiais. Fixtures Git agora são isoladas e a descoberta
  Git fica limitada à raiz informada por chamada. Revisão independente de cinco regressões
  locais, incluindo raiz normal, bare, worktree e ambiente intacto, passou. Guardas e três
  regressões portáveis foram transpostas, validadas na ampla 5 e integradas no executor.

- Próximo lote após `.6`, em desenvolvimento: correção macro diária com modelos base/evento
  sobre posições efetivas, atribuição macro observada antes da regressão estrutural e sidecar
  autenticado sem alterar bytes históricos. Congelamento com 93 focais e revisão independente
  com 28 focais verdes; não confundir esses grupos sobrepostos com uma suíte ampla concluída.
- Ensaio operacional isolado: novo `backtest-operacional`, origem retrospectiva autenticada
  fora do IC prospectivo, prefixos temporais, ações/capacidade/contabilidade canônicas e cadeia
  de etapas. Passaram 62 focais, incluindo capacidade parcial, próxima decisão usando o
  patrimônio/carteira efetivos, recibos de artefatos, vintage da execução e alteração de séries
  futuras sem efeito passado. [Contrato e limites](REPLAY_OPERACIONAL.md). Matriz E1 e
  ensaio real sombra concluiu 23 pregões e cinco montagens canônicas, com 94 etapas. A
  repetição na fonte final de FX/preço também terminou íntegra; revisão independente concluída.
  A economia dos 23 registros foi idêntica à sombra anterior, nas sessões normais observadas;
  isso não exercita as cotações ausentes, cuja correção tem focais próprios.
  A matriz E1 separa episódios completos de provas de APIs e mantém as lacunas explícitas.
  A ampliação de dados ausentes encontrou falha material: sem FX no próprio pregão, o MOC
  negociou usando o valor anterior. O código corrigido exige FX, preço e volume próprios;
  posição sem FX/preço congela o emissor inteiro, inclusive a abertura de outra linha. Passaram
  105 focais distintos de execução, diário e dados ausentes. A suíte ampla 5 concluiu verde;
  as rodadas interrompidas foram preservadas como diagnóstico. A terceira rodada
  parou no painel da demonstração: o leitor físico do risco procura `market/base`, enquanto
  a demo usa mercado em memória. A demo agora arquiva cada prefixo antes do primeiro uso e
  consome o `MarketStore` canônico; 14 focais passaram, incluindo reabertura e recusa de
  perda/adulteração de fonte. Duas demos novas, legada e vigente, passaram offline. A raiz
  temporária da falha original ficou indisponível; log/XML da terceira rodada são a evidência
  histórica preservada. Revisão independente do reparo passou, incluindo painel sem override
  e recusas por remoção de preços/adulteração de FX. A fixture da avaliação foi corrigida
  para reabrir essa mesma fonte física: 23 testes passaram, preservando todas as asserções;
  revisão independente confirmou a custódia. Lote agora integrado, com ampla 5 verde.
- Ponte `.7` de EBIT após ajustes evidenciados: contrato explícito com fonte, período e
  disponibilidade; valores reportados preservados, sem imposto/EPS imputados. Quatro bordas gerais de
  extração/período/captura corrigidas, 193 focais verdes e revisão independente concluída.
  Recálculo completo `.4/.5/.6` repetido, preservando os 768 arquivos de cada retrato. Novo
  ensaio real sombra concluído: 233 emissores e oito ETFs, 188 fontes preservadas. Compra
  40/203 (19,70%), Venda 38/203 (18,72%) e revisão 27/233 (11,59%) passam os limites da
  passagem; confiança C 102/233 (43,78%) continua acima de 35%. Giro comercial parcial
  continua insuficiente para certificar ΔWC/FCFF; não há relaxamento dos gates P0.
- Integração temporal `.8`, em desenvolvimento: a cobertura semanal precisa usar preços do
  fechamento anterior e conhecimento do instante da execução. A ponte `.7` confundia esses
  cortes e recusava o catálogo atual no pacote datado pelo preço. A política nova sela
  `base_preco`, `data_modelo`, `conhecimento_ate` e etapas de coleta, sem retrodatação; inclui
  seleção pelo conhecimento disponível e ligação aos fatos/SHADOW da decisão. Capturas
  posteriores ao corte continuam recusadas. Parâmetros arquivados sem a chave temporal
  conservam a política anterior. A revisão encontrou duas falhas de precisão e seleção:
  captura futura no mesmo dia e truncamento dentro do mesmo segundo. A correção exige o
  instante UTC disponível, preserva microssegundos novos e admite carimbos legados somente
  após o limite superior do segundo truncado. Os focais passaram; revisão independente
  confirmou as recusas. O episódio com preços reais e dois PDFs simulados capturados na
  execução ligou documento, ajuste, fatos e SHADOW à montagem, com reserva idempotente e
  livro íntegro. Esse episódio testa mecanismos; não constitui evidência contábil real.
  A ponte e os ensaios `.7` permanecem históricos. Os ensaios reais da fonte temporal 8.4
  concluíram; a suíte ampla 5 após os reparos delimitados passou e o executor recebeu `.8`.
- As 12 automações foram conferidas novamente: ativas, projeto atual, modo local, executor
  interno `.cdp/rotinas`. Nomes em seis famílias (operação, carteira, risco, fechamento,
  pesquisa, modelos), reservas explícitas e prompts que consultam o procedimento vigente
  pelo código. Agenda local em `.cdp/AGENDAS.md`; entregas em `.cdp/TAREFAS.md`. Horários,
  modelos e preferências de notificação preservados. Primeiro disparo ainda não observado.
- Ramo científico `codex/cdp-modelos-completos`, checkout `.cdp/desenvolvimento`, dentro do
  projeto. O executor continua em `main`; o lote foi integrado após suíte e Ruff verdes.
  As cinco alterações locais anteriores do Fechamento permanecem na raiz, com os mesmos hashes.
- Consenso: os bytes arquivados da Orbia declaram USD. A regra anterior converteu USD para
  MXN duas vezes porque a primeira conversão não enquadrava o LPA numa faixa contra o lucro
  realizado. A política `declaracao_fonte` aplica somente moeda declarada, paridade e câmbio;
  valor distante do realizado sinaliza revisão analítica. Moeda desconhecida fica ausente.
  Ensaio de unidades em `.cdp/ensaios/20261007-consenso`; testes de conversão única, ausência,
  segundo exercício e preservação da política histórica passaram.
- Metodologia `2026-10.5` integrada em `main` e no executor, commit `f317709`: reinvestimento não alavancado pela identidade de capital
  investido, com arrendamentos capitalizados e componentes publicados, alinhados em período,
  moeda e base de consolidação, inclusive dentro das identidades TTM. Principal
  de dívida não é nova aquisição de ativo. Adições ROU, D&A restituída na DFC e capital de
  giro precisam da própria fonte; falta de componente leva lacuna e projeção teórica explícita.
  A média histórica é diagnóstico; a observação recente completa define os anos iniciais.
  Parâmetros arquivados sem as chaves novas mantêm a política anterior: o recálculo integral
  do ensaio .4 passou também com o código novo em conferência explícita de compatibilidade.
- Fontes SEC: índice oficial permite localizar a instância XML do documento principal,
  mesmo quando o HTML recebe 403. Capturados núcleos financeiros de 2025 para sete nomes
  defasados. Classes da capa só se somam com enumeração completa curada, CIK/accession/datas
  e hash; nenhum contexto financeiro dimensional é admitido por essa exceção. Fibra Mty tem
  parser do PDF oficial com datas publicadas e BP/DRE/DFC/CBFIs, sem valores financeiros
  transcritos no catálogo. Os testes de fontes e de ausência/zero passaram. JBS conserva
  divergências nas fontes da mesma N.V.: FRE aprovado em 2025 não confirma junho/2026; capa,
  nota e tags inline diferem em definição/data/escala. A soma mecânica da capa não comprova
  conciliação independente. Evidência em `20261007-fontes/JBS_CONCILIACAO.md`.
- Evidência nova em `.cdp/ensaios/20261007-fontes/cache-real` registra re-arquivo de bytes
  oficiais com horário UTC real. Um cache de ensaio com relógio fixo futuro foi identificado,
  preservado e excluído da evidência real. Insumos capturados em 07/10 não são retrodatados
  para gerar um retrato PIT de 06/10; análise com preços de 06/10 é sombra explicitamente
  datada. Nenhum desses arquivos foi adotado no livro oficial.
- Auditoria independente em `.cdp/validacoes/20261007-auditoria/REQUISITOS.md`: 132 focais e
  recálculo 233 empresas/oito ETFs passaram no baseline congelado. Foram confirmadas lacunas
  de backtest (macro/segundo modelo/efetivação MOC histórica), integração operacional do IC
  por mente e definição de Brier. Macro, modelo-base, modelo de decisão, atribuição e IC
  foram integrados: 55 testes focados e ensaio real com 23 datas, seis decisões e 233
  identidades passaram. A semana truncada gera decisão extra em 06/10; o ensaio não comprova
  calendário/execução MOC, histórico integralmente PIT ou mérito estatístico. Demais lacunas
  permanecem na matriz. Relatório em `20261007-backtest-integracao/RELATORIO.md`.
- Revisão independente corrigiu quatro defeitos estruturais (bases entre componentes,
  datas nulas, sinal de adições ROU e bases internas do TTM); 92 testes focados finais
  passaram. Prova de compatibilidade integral .4 repetida depois das guardas finais, em
  `.cdp/validacoes/20261007-compatibilidade-congelada.json`. Suíte completa final passou:
  2.177 testes, 17 pulados/xfail, sem falha/erro; Ruff, documentação, rotinas e skills verdes.
  O teste G14 foi corrigido para conferir os textos de ambas as políticas, com severidade
  preservada. Evidência em `.cdp/validacoes/20261007-suite-cdp-final.xml`.
- Novo ensaio completo `.cdp/ensaios/20261007-modelos-sombra`: 233 empresas e oito ETFs,
  preços de 06/10 e fontes capturadas em 07/10, datas separadas, código/configuração selados.
  Livro, arquivos, trilha e modelos passaram no recálculo integral. Dos 200 publicáveis,
  Compra 37 (18,50%) e Venda 31 (15,50%) passam; C 107/233 (45,92%) e revisão 30/233
  (12,88%) ainda falham. Aceite científico permanece aberto: analisar causas por emissor;
  não se afrouxam portões, limites ou mandato para atingir quotas. Não é livro oficial.
- Lote `2026-10.6` integrado em `main` e no executor, commit `b78d725`: G17 passa a distinguir capex/D&A
  comprovadamente sem dependência nos métodos financeiros conhecidos. Os alertas originais
  e a prova ficam arquivados; estruturas desconhecidas conservam a severidade. Revisão
  independente e focais passaram. Ensaio com os pacotes .5 exatos em
  `20261007-g17-dependencias/resultado`: 71.037 campos econômicos dos 233 modelos idênticos,
  seis C→B; Compra 19,00%, Venda 17,00%, C 43,35% e revisão 12,88%. P0 segue aberto.
  Seis ETFs mudam pela elegibilidade A/B no bottom-up; top-down permanece igual, e o
  contrafactual com classificações anteriores reproduz os oito ETFs. Sem mudança de mandato.
- Comparabilidade da receita, publicação e margem — lote .6 congelado e integrado:
  conceitos explícitos desconhecidos não permitem derivação; composição identificada registra
  publicação máxima e a trilha de todos os componentes. Receita/EBIT só formam margem quando
  demonstram a mesma janela de 12 meses, moeda e base. Valores originais preservados;
  incompatibilidade corrente/histórica fica ausente com diagnóstico. Não certifica recorrência
  ou homogeneidade do perímetro entre exercícios. Focais e revisão independentes passaram.
  Ensaio completo `20261007-modelos-completos-6-final`: 233 empresas, oito ETFs, 181 fontes congeladas,
  recálculo integral íntegro. Compra 39 (19,40%), Venda 37 (18,41%), C 102/233 (43,78%) e revisão 29/233 (12,45%). Compra/Venda passam; C/revisão ainda falham.
  Preços de 06/10, fontes conhecidas em 07/10, modelos em 07/10; sombra, nunca retrato oficial retroativo.
  O primeiro ensaio de fontes foi preservado como provisório, com bordas corrigidas depois.
- Pré-registro por mente/canal integrado: autoria observada,
  sinais/base ancorados antes da otimização, vínculo à decisão e outcomes futuros autenticados.
  `cdp avaliacao status` e `cdp avaliacao ic --mind codex` é somente leitura; recomendação não muda fase/mandato. Brier ausente,
  N=0, sem converter ordinais. 145 focais do runtime e 217 da revisão independente passaram;
  três testes CLI passaram. Ensaio Friday→Friday com mandato intacto: livro íntegro/idempotente,
  primeiro outcome sem resíduos válidos por ausência dos quatro macros; segunda coorte imatura.
  Probes de identidade são DADOS SIMULADOS, sem evidência de eficácia ou promoção de fase.
- Compatibilidade final .6: recálculos integrais explícitos .4 e .5 passaram com as configurações
  arquivadas; 233 empresas e oito ETFs em cada ensaio, arquivos históricos preservados.
  Suíte ampla final .6: 2.325 passaram, 17 pulados/xfail, zero falhas/erros;
  Ruff, documentação, rotinas e skills verdes. Integração em `main` e no executor por fast-forward;
  181 fontes iguais ao ensaio final, 79 arquivos operacionais/locais e os cinco arquivos de trabalho
  do Fechamento preservados por SHA-256, mandato intacto. Executor íntegro e sem trava.
  CI `37577463582` concluída com sucesso para `fc8b091`; portal `.6` confirmado no ar.

## Retomada no Codex — 06/10/2026, noite

- **Rotinas ligadas:** 12 automações locais ativas no projeto atual do Codex. Por instrução
  expressa do titular, o clone das rotinas fica dentro deste projeto, em `.cdp/rotinas`, com
  `main` e identidade `local-pc`/`codex`. Os prompts usam explicitamente esse clone e as
  variáveis `CDP_HARNESS`, `TZ` e `PYTHONUTF8`; o checkout principal não é executor.
- **Infraestrutura conferida:** `executor verificar` retorna 0; livro íntegro, kill switch
  desligado, trava livre; push simulado autorizado para `main` e `cdp-trava`; ruleset 24618259
  ativo. Gates semanal e de risco sem pendência/fora da janela retornaram `executar: false`.
  As agendas persistidas das 12 automações conferem com a exportação canônica. O primeiro
  disparo agendado ainda deve ser observado; criação da tarefa não prova sua execução.
- **Organização local:** `.cdp/LEIA-ME.md` mapeia a instalação e `.cdp/TAREFAS.md`
  organiza as agendas e entregas. O projeto das rotinas está na seção CDP da barra lateral do
  Codex. A conversa foi nomeada "CDP — rotinas internas e validação P0"; o app ainda associa
  sua movimentação a uma chave provisória, sem confirmar a posição da conversa real. O checkout principal recebeu o
  CDP de `origin/main`, preservando as cinco alterações locais do Fechamento (GDELT), com
  backup em `.cdp/backups/` e stash preservado. Conflitos foram reconciliados mantendo as
  invariantes novas de dados e o código local; os nove testes do coletor passaram.
- **Painel fora do versionamento:** commit `621f3a3` remove apenas o índice Git da cópia local;
  `.gitkeep` e os arquivos físicos do executor foram preservados. Incorporado neste lote P0.
- **Correções técnicas P0 implementadas e validadas:** a suíte completa `tests/cdp` e o Ruff
  passaram; inspeção visual e verificações de rotinas, skills e documentação também passaram.
  G20 com corroboração independente,
  diagnóstico de cenários e metodologia `2026-10.4`; SEC submissions e XBRL/inline documental
  com datas oficiais e preservação de dados anteriores; alternativa XBRL/ZIP do RI oficial
  da Supervielle, vinculada ao arquivamento SEC, datas e SHA-256; séries PEN/UYU/CAD; contagem de ações
  e principal de arrendamentos; índice de referência na ficha de todos os ETFs; revisão
  mensal na integridade geral e no portal; permissões de `revisao.json`; cadência nova;
  nomes institucionais, plurais e notícias neutralizadas só na apresentação pública.
- **Ensaio real reproduzido, aceite científico ainda aberto:** retrato de 06/10 com método
  `2026-10.4`, câmbio suplementar e ZIP bruto de RI; 233 empresas e oito ETFs. Livro, arquivos,
  trilha e modelos passaram no recálculo integral. Compra 36/191 = 18,85% e Venda 32/191 =
  16,75% dos publicáveis passam 15–35%; C 114/233 = 48,93% e Em revisão 38/233 = 16,31%
  falham nos máximos de 35% e 12%. Números vêm dos arquivos gerados pelo código do ensaio.
  O P0 não está concluído só porque a integridade e os testes técnicos estão verdes.
- **Próxima frente científica:** as 38 revisões se dividem por prioridade em oito balanços
  defasados, oito bloqueios de insumos e 22 limites de saída. Confiança C exige revisão dos
  métodos, dispersão, peso terminal e fontes por emissor; não apagar portões para atingir
  metas. Supervielle tem balanço/fluxos de 31/12/2025, mas continua em revisão por LPA de
  consenso incoerente com lucro observado negativo. Petrobras exige conciliar pagamentos
  de arrendamentos (principal/juros/direitos de uso) e a suavização de reinvestimento frente
  ao plano atual; cenário unilateral e reprodução numérica não aprovam essas premissas.
  JBS continua com contagens não conciliadas; Telecom Argentina sem contagem recente;
  Volaris sem principal correspondente ao período mais recente. SEC Archives 403 nos demais
  arquivos fica registrado; nunca substituir ausência por número arbitrário.
- **Evidências locais:** `.cdp/validacoes/` guarda logs, conferências e previews;
  `.cdp/ensaios/` guarda retratos e fontes de reprodução. A validação visual confirmou índices
  de referência de ARGT e BOVA11 e alvo citável oculto para ativo em revisão. Nenhum ensaio
  foi adotado no livro oficial, nenhuma carteira foi decidida ou publicada nesta sessão.
- **Passo humano e disponibilidade:** a senha do operador ainda não estava definida na
  conferência; o titular deve usar `cdp kill-switch senha` num terminal próprio, fora de apps
  de IA. Não foi criada conta separada do sistema operacional: usa-se a instalação atual do
  Codex. App aberto e PC acordado continuam necessários. Primeiro disparo agendado ainda
  não observado.

## Como continuar (qualquer app)

1. `uv sync --extra dev --extra ai` e `uv run python -m cdp estado --formato md` (fase do fundo,
   executor, pendências, incidentes, próximo passo).
2. Leia as tabelas abaixo; escolha uma frente sem dono ativo ou continue a sua.
3. Trabalhe em ramo próprio; nunca grave `book/`, `data/`, `reports/`, `artifacts/` (só o
   executor grava, pelas rotinas).
4. Antes de propor um commit: `uv run pytest tests/cdp -q` e `uv run ruff check .`.
5. Ao encerrar, atualize este arquivo (o que mudou, o que falta, riscos) e, se decidiu algo,
   acrescente a entrada em `docs/cdp/DECISOES.md`.

## O que já está entregue

| Área | O que existe | Onde ler |
|---|---|---|
| Calendário e execução | regra do dia de montagem (último pregão da semana na NYSE), prazo efetivo, execução no leilão de fechamento com capacidade de liquidez | `docs/cdp/EXECUCAO.md`, `src/cdp/calendar.py`, `src/cdp/portfolio/execucao.py` |
| Construção e risco | otimizador com meta de risco idiossincrático (90%) e piso (85%), escada de relaxamento, escada de drawdown, gatilhos de perda, limites de short | `docs/cdp/METODOLOGIA.md` |
| Cobertura | modelos abertos e preços-alvo de 12 meses de todo o universo (ações e ETFs) só com dados públicos, livro encadeado, placar | `docs/cdp/COBERTURA.md`, `uv run python -m cdp cobertura verify` |
| Camada da mente | notas por emissor, relatório semanal de resultado, pacote da mente para qualquer assistente, guia de estilo | `docs/cdp/NOTAS.md`, `docs/cdp/REPRODUZIR.md`, `docs/cdp/ESTILO.md` |
| Pré-início | abertura do livro na data de início, uma única vez, pela primeira rotina do executor | `cdp reinicio` (simulação por padrão) |
| Operação em qualquer app | `cdp estado`, `cdp rotinas` (gate, prompts, exportação), `cdp executor`, `cdp trava`, `cdp sincronizar`, `cdp publicar`, `cdp entrega`, skills neutras em `.agents/skills/` | `AGENTS.md`, `docs/cdp/AUTOMACAO.md` |
| Portal público | `cdp site construir/conferir`, `.github/workflows/cdp-site.yml` (GitHub Pages) | `docs/cdp/SITE.md` |
| Integração contínua | `.github/workflows/cdp-ci.yml` (lint, testes, integridade, rotinas, skills, portal da demonstração) | — |
| Documentação | `AGENTS.md` como fonte única, arquitetura, automação dentro do app de IA, teste de consistência; licenças (Apache-2.0 + CC BY 4.0, confirmadas pelo titular em 06/10/2026) e aviso legal | `docs/cdp/ARQUITETURA.md`, `tests/cdp/test_docs_consistencia.py` |
| Cronograma e construção | stop de squeeze por nome, série de risco idiossincrático no monitor, kill switch desligado só por humano num terminal interativo, pedido de kill switch mesclável (`reports/risk/<data>/kill_switch_<HHMM>.yaml`, aplicado pela execução exclusiva seguinte ou por `cdp kill-switch aplicar-pedidos`; a agenda lista os pendentes) | `docs/cdp/EXECUCAO.md`, `docs/cdp/METODOLOGIA.md` |

## Correções do ensaio geral (06/10/2026, Codex como executor)

Feitas no código, nos roteiros e nas skills (suíte `tests/cdp` e ruff verdes):

- `weekly prepare` monta o briefing numa área temporária e promove de uma vez; falha no meio não
  trava a semana (briefing parcial antigo é afastado); cotação intradiária vazia é falha de coleta
  (análise no fechamento anterior); a agenda só conta briefing completo.
- Kill switch: `kill-switch off` exige a senha do operador (hash fora do repositório;
  `cdp kill-switch senha`), e `CDP_HARNESS`/`CODEX_*`/`ANTIGRAVITY_*` contam como contexto de
  agente; kill switch antes da carteira inaugural sai como status estruturado; prazo vencido no
  `weekly decide` sai como JSON (`prazo_vencido`), com texto próprio da inaugural.
- Modo ensaio: `CDP_AGORA` (relógio do cenário), `CDP_ENSAIO_SUBSTITUTO=1` (substituto de dados
  rotulado) e commit local com o trailer `CDP-Ensaio` (um clone com ensaio nunca publica).
- Mente: os validadores e as publicações recusam `mind` diferente da execução (`--mind` ou
  `CDP_HARNESS`), salvo rascunho entregue; exemplos com a mente da execução; o Codex é o app das
  rotinas (`configs/cdp/executor.yaml`, documentação neutra); `CDP_EXECUTOR` inválido é recusado.
- Dados: brutos volumosos da CVM e da SEC fora do git (índice versionado); portal publica só o
  último retrato completo da cobertura; BDI com tempo-limite curto e parada após 3 datas com
  falha; manchetes com padrão de instrução vão para a quarentena; filtro de relevância de notícias.
- Texto ao investidor: relatórios semanal e diário em pt-BR (nomes de empresas, rótulos, horário
  de Brasília, sem o nome do app); avisos técnicos de dados numa frase só; VOL_TARGET contra a meta
  aplicada; "(USD)" só nos benchmarks cotados em dólar e validador que recusa "em dólares" para
  fato em moeda local; nomes com acento (`configs/cdp/nomes.yaml`); portão G20 de plausibilidade
  do alvo (consenso, cenários, margem do G11); ADR com o alvo da própria classe (PBR ← PETR3).

Robustez para a carteira inaugural (mesma data, sobre as correções acima):

- **Rede ou Yahoo fora no `weekly prepare`**: fundamentos sem nenhuma linha com dado são falha de
  coleta (`yahoo.FundamentosVaziosError`), nunca um retrato vazio; linha sem dado (ou sem valor de
  mercado onde o gravado o tem) nunca substitui a gravada; short interest e notícias sem resposta
  mantêm os gravados; com Yahoo, FINRA e B3 sem resposta, as notícias nem são tentadas (rede
  fora). O prepare termina com os últimos dados gravados e devolve `aviso_coleta`; com a rede
  fora, `uv run python -m cdp weekly prepare --date 2026-10-09 --mind codex --offline` é a
  alternativa. Conferido numa cópia do livro com o proxy numa porta fechada: código 0 em 3m21s.
- **Kill switch no leilão do dia de montagem**: regra de caducidade (`docs/cdp/EXECUCAO.md`,
  seção 12) — o dia é registrado com a recusa (`efetivacao_recusada.json`, evento
  `BOOKING_LAPSED`) e a decisão nunca é efetivada depois; na inaugural, o histórico começa em
  caixa e a próxima data de montagem decide de novo.
- **Modo ensaio**: o substituto de dados copia os preços por série (cada linha parte da sua
  última barra real); o gancho `pre-push` instalado no ensaio recusa, mesmo fora do ensaio, o
  push de qualquer commit com o trailer `CDP-Ensaio`.
- **Portal**: a conferência de termos vedados isenta só as manchetes e os veículos de terceiros
  citados nas notícias públicas (`*news.jsonl`); o texto da casa continua conferido.
- **Texto ao investidor** (relatório da decisão, memorando da proposta, relatórios diário e
  semanal): controles, detalhes, cenários e fatores em pt-BR (`src/cdp/workflow/rotulos.py`),
  empresas pelo nome, sem nome de app ou provedor de IA (a autoria é "a gestão"), "carteira
  simulada" no lugar do termo em inglês, concordância de número ("1 pregão") e meta de vol
  aplicada ao lado da do mandato; o memorando resolve os fatos citados pela pesquisa.

Pendências que dependem do titular ou do commit (não são código):

- Decidir o histórico público de commits anterior à data de início (manter ou publicar um ramo
  novo) antes de 09/10. O painel local já saiu do versionamento, preservando `.gitkeep` e os
  arquivos físicos.
- **Senha do operador no PC do Codex**, num terminal próprio, antes de 09/10:
  `uv run python -m cdp kill-switch senha`. Sem ela, ninguém desliga o kill switch.
- Logotipo e imagem de compartilhamento com "ASSET MANAGEMENT" (arte da marca) e
  `fund.minds` (valor do mandato, entra no hash da configuração da gênese).
- Fora do escopo desta passagem: páginas estáticas por ativo (SEO), identidade visual dos
  relatórios HTML e da página de dados, gráfico de potencial no celular, tabela anual do lucro
  residual na memória de cálculo e arquivo das planilhas Damodaran no retrato.

## Frentes em andamento (2026-10-06)

| Frente | Estado | Próximo passo |
|---|---|---|
| Portal: aba "Modelo aberto" da cobertura e "Auditoria e reprodução"; perfil "site" do painel sem cortes | em desenvolvimento | revisar no portal real montado de uma cópia do livro; no portal da demonstração, só depois de a demonstração gerar cobertura e notas (integração pendente abaixo) |
| Calibração da cobertura (parâmetros de valuation e arquétipos) | em desenvolvimento | suíte da cobertura verde; retrato de 08/10 conferido por `cdp cobertura verify` |
| Skills, plugin e roteiros no envelope gate → `cdp sincronizar` → roteiro → `cdp publicar` → `cdp trava liberar`; exportação para as tarefas agendadas do Codex e do Antigravity (`--alvo codex`, `--alvo gemini`) | em desenvolvimento | `uv run python -m cdp skills verificar`, versão do plugin, tabela de `docs/cdp/ROTINAS.md` gerada |
| Ativação do mandato em `configs/cdp/fund.yaml` | **aplicada em 06/10/2026**; `agenda --agora 2026-10-09T11:07` dá `acao: montar` e prazo efetivo 15:00 | — |

## Cronograma até a primeira montagem regular (horário de Brasília)

| Data | O que acontece | Quem |
|---|---|---|
| ter 06/10 | integração das frentes acima; push em `main` só com a suíte e o ruff verdes | desenvolvimento |
| logo depois do push (no máximo qua 07/10) | **preparar o PC do Codex**: no clone dedicado das rotinas, `git pull --ff-only`; identidade com `uv run python -m cdp executor registrar --como local-pc --harness codex`; no `~/.codex/config.toml` da conta dedicada, acesso total, aprovação "never" e `CDP_HARNESS = "codex"`; recriar as 12 tarefas agendadas do app com os blocos de `uv run python -m cdp rotinas exportar --alvo codex --formato md`; **definir a senha do operador** (`cdp kill-switch senha`, terminal próprio); "Run now" em `cdp-status` e conferir em `uv run python -m cdp estado --formato md` que `executor.sou_o_executor` é verdadeiro (`docs/cdp/AUTOMACAO.md`, seção 5) | operador |
| qui 08/10, até 18:00 | código completo, revisado, suíte verde | desenvolvimento e titular |
| qui 08/10, noite | 19:22 rotina diária com o retrato da cobertura de 08/10; 22:37 notas de cobertura | executor (Codex) |
| sex 09/10 | **carteira inaugural**: 11:07 pesquisa e preparação, decisão até o prazo efetivo (15:00), execução no leilão de fechamento; 19:22 efetivação, primeiro registro diário, relatório semanal, portal | executor (Codex) |
| sáb 10/10, 10:07 | repescagem do fechamento, se necessário | executor |
| seg 12/10 | feriado na B3 com a NYSE aberta (pregão de dados) | rotinas |
| qui 15/10 | fechamento, retrato da cobertura e notas | rotinas |
| sex 16/10 | **primeira montagem regular** (com limites de giro), execução no leilão de fechamento e relatório semanal | rotinas |

## Riscos conhecidos

- **PC do Codex sem a identidade do clone**: se o PC não registrar o executor nem recriar as
  tarefas, as rotinas de quinta à noite (fechamento e notas) e as de sexta (11:07 a 14:07)
  respondem "Sem execução" e a decisão da carteira inaugural se perde (`decisao_perdida`).
- **Tarefas agendadas do Codex** rodam no computador, com o app aberto e o PC ligado; queda de
  energia ou de rede na sexta usa as reservas (12:07, 13:07, 14:07; 21:07 e sábado 10:07 no
  fechamento). Rede fora no prepare: o briefing sai com os últimos dados gravados (aviso no
  resultado) ou com `weekly prepare --offline`.
- **Senha do operador ainda não definida no PC das rotinas**: até lá, um kill switch ligado por
  gatilho HARD não tem como ser desligado. Kill switch ligado no leilão do dia de montagem faz a
  decisão caducar (regra de caducidade): a carteira não é montada naquela semana.
- **Regra do ramo `main` ativa desde 06/10/2026** (ruleset 24618259: bloqueia force push e
  exclusão, sem exigir pull request; ramo `cdp-trava` livre). `cdp publicar` nunca força; um
  push direto também não reescreve `main`.
- Kill switch pedido pela rotina de risco enquanto outra rotina segura a trava: o relatório e o
  pedido (`reports/risk/<data>/kill_switch_<HHMM>.yaml`) saem na hora, mas o kill switch só entra
  no livro na execução exclusiva seguinte (montagem ou fechamento), que aplica os pedidos
  pendentes antes de gravar qualquer coisa.
- `artifacts/painel/` é ignorada pelo git (cópia local do painel), mantendo só `.gitkeep`
  versionado; o HTML antigo foi preservado no disco do executor. `cdp site conferir` falha se
  um termo vedado aparecer no texto da casa de qualquer arquivo do portal. Notícias públicas
  neutralizam nomes de fontes vedadas na apresentação; dados brutos e hashes são preservados.
- **Licenças confirmadas pelo titular em 06/10/2026**: `LICENSE` (Apache-2.0, todo o código do
  repositório, inclusive o app Fechamento), `LICENSE-docs` (CC BY 4.0, textos e conteúdos do
  CDP) e `NOTICE` (marca reservada) — ver `docs/cdp/DECISOES.md`.
- **Enquadramento regulatório do portal** (Resoluções CVM nº 20/2021 e nº 175/2022): o portal
  público e indexado mostra ratings (Compra, Neutro, Venda), preços-alvo e os termos "fundo",
  "gestão" e "Asset Management"; um aviso legal não muda a natureza do conteúdo. Revisão
  jurídica pendente antes da publicação de 09/10 (`docs/cdp/DECISOES.md`); o aviso legal das
  docs foi reescrito como descrição (sem conclusões jurídicas).

## Integração pendente com outros donos

- `configs/cdp/site.yaml` (sem dono nesta onda): depois da confirmação do titular,
  `licenca: {codigo: Apache-2.0, conteudo: CC-BY-4.0}` (hoje `null`: o schema.org e
  `dados/datapackage.json` saem sem licença) e `aviso_legal` igual ao aviso legal fixo do
  `README.md` (hoje mais curto); depois, estender `test_licenses_and_disclaimer` a esse arquivo.
- Um só aviso legal no código: hoje há redações próprias em `PAPER_TRADING_TEXT`
  (`src/cdp/workflow/reports.py`), no texto de reserva de `src/cdp/workflow/painel_template.html`,
  em `AVISO_CVM` (`src/cdp/workflow/painel_cobertura.py`) e em `DISCLAIMER`
  (`src/cdp/research/notas.py`) — todas devem derivar do texto de `configs/cdp/site.yaml`.
- Revisão jurídica (titular) e, conforme o resultado, os donos do portal e da cobertura: rótulos
  de rating que não soem como recomendação (por exemplo, posição em relação ao valor do modelo),
  sem "Asset Management", "gestão" e "fundo" nos textos do portal, ou `noindex` nas páginas da
  cobertura.
- Portal e painel com repositório, endereço e título lidos de `configs/cdp/site.yaml` e
  `configs/cdp/fund.yaml`, sem constantes fixas: `REPO` e `PORTAL_URL`
  (`src/cdp/workflow/painel.py`), `REPOSITORIO` (`src/cdp/workflow/painel_cobertura.py`),
  cabeçalho do portal em `src/cdp/site.py` e do painel em
  `src/cdp/workflow/painel_template.html`; `tests/cdp/test_painel.py` derivando o endereço de
  `configs/cdp/site.yaml`. Também um comentário no bloco `>>> marca` do template dizendo que a
  marca embutida fica fora da Apache-2.0 (`NOTICE`).
- `cdp reinicio --executar` abrindo um livro vazio com a gênese (ou um comando novo de
  preparação da cópia, como o previsto no desenho da replicação), para uma cópia do projeto
  começar com `book/genese.json` e o evento `FUND_GENESIS` (`docs/cdp/REPLICAR.md`, seção 3).
- Guarda nos validadores da pesquisa e das notas que recuse, nas evidências e no texto livre,
  ferramentas e bases pagas de dados (hoje a guarda só confere o endereço das URLs);
  `tests/cdp/test_docs_consistencia.py` já varre `artifacts/`, `reports/` e o livro a partir da
  data de início.
- `run_demo` (`src/cdp/workflow/demo.py`) gerar a cobertura sintética (`cdp.cobertura.demo`) e
  notas (`write_demo_note`, em `src/cdp/workflow/notas.py`) nas sextas da demonstração — dono:
  cobertura e mente. Sem isso, o portal da demonstração (DADOS SIMULADOS) sai sem cobertura e sem
  notas.
- `src/cdp/rotinas.py` (prompts gerados): "use nada (ensaio)" e "use nada (o executor publica)"
  → "não faça nada (ensaio: nada é publicado)" e "não faça nada: o executor publica"; depois,
  `uv run python -m cdp skills sincronizar` e exportações de novo.
- `docs/cdp/REPRODUZIR.md`: retirar a seção em inglês (tudo em português) e ajustar o teste que
  a exige.
- `GEMINI.md` (sem dono nesta onda; **antes do push**): hoje diz que o caminho sem supervisão é
  o GitHub Actions ou o agendador "sem credencial de escrita" e aponta para a seção 5 de
  `docs/cdp/AUTOMACAO.md` (que agora é o Codex). Quem seguir isso não configura a credencial de
  push e a trava (falha fechada) barra todo escritor exclusivo. Texto certo: sem supervisão =
  tarefas agendadas do Antigravity ou `agy`/`gemini -p` pelo agendador do sistema, num clone
  dedicado com credencial de push em `main` e no ramo `cdp-trava` (seção 6); IA no Actions só no
  apêndice A. O teste `test_gemini_md_points_to_the_app_scheduler` já confere (hoje marcado como
  falha esperada). `CLAUDE.md`: citar as saídas da mente (`AGENTS.md`, seção 3).
- Redação antiga do dia de montagem em docstrings de `src/cdp/data/intraday.py`; o backtest
  (`src/cdp/backtest/engine.py`) ainda usa a regra antiga de dia de montagem.
- Workflows: passo `name: Checkout` → `name: Baixar o repositório`.
- Roteiros (dono: roteiros e skills): no `docs/cdp/playbooks/SEMANAL.md`, a alternativa
  `weekly prepare --offline` quando o prepare ao vivo falhar por rede e a leitura de
  `aviso_coleta`; no `docs/cdp/playbooks/DIARIO.md`, o caso `registrado` com
  `efetivacao_recusada` (o comentário explica que a carteira não foi montada e que a decisão
  caducou). Depois, `uv run python -m cdp skills sincronizar`.
- "paper trading" ainda aparece em textos gerados fora destes módulos: `DISCLAIMER`
  (`src/cdp/workflow/tese.py`), `PAPER_TRADING_LABEL` e o prompt do comentário
  (`src/cdp/research/commentary.py`), a etiqueta do app (`src/cdp/ui/components.py`) e o
  `track_record_type` padrão (`src/cdp/config.py`, entra no hash do mandato: só com decisão do
  titular). Os relatórios já traduzem na renderização.

## Próximo lote confirmado — após .6

A pesquisa de DFC em `PONTE_GIRO_OPERACIONAL_PLANO.md` fecha contabilmente os períodos de
Petrobras/WEG, mas o giro comercial identificado é parcial; não habilita ΔWC/FCFF. Próxima
ponte preservará itens incluídos/excluídos/pendentes, impostos/financiamento e natureza do caixa.
O contrato de EBIT não recorrente permanece em pesquisa separada, sem imposto/EPS imputados.

A revisão de paridade encontrou omissão confirmada do bloco macro em `DailyRunner._model_at`,
com reflexos nos consumidores de risco e atribuição; a ampliação já existe na preparação
semanal e no kernel do backtest. A próxima correção do motor diário exige base/decisão,
retornos macro observados, corte temporal e compatibilidade verificados, sem alterar mandato.
O replay completo de MOC/commodities/stops permanece em plano, além dessa correção prioritária.
