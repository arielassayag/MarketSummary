"""Duas automações locais. Cada ocorrência seleciona no máximo um roteiro do CDP."""

from __future__ import annotations

from itertools import product
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .rotinas import Rotinas

# Agrupar não altera o cron, a reserva, a identidade ou as permissões de cada gate.
GRUPOS = {
    "Manhã": ("cdp-status", "cdp-calibracao", "cdp-dreaming", "cdp-semanal", "cdp-semanal-b"),
    "Tarde e noite": ("cdp-risco-1330", "cdp-risco-1603", "cdp-diario", "cdp-cobertura"),
}
# A revisão independente é uma sessão local de desenvolvimento, fora do executor.
REVISAO = "revisao-memoria"
DIAS = ("MO", "TU", "WE", "TH", "FR", "SA", "SU")


def _agenda(crons: dict[str, str]) -> str:
    """Fixa os pares (dia, hora, minuto) na semana, sem produto cruzado de disparos."""
    from .rotinas import Cron, ErroRotinas

    pontos = set()
    for expr in crons.values():
        cron = Cron.ler(expr)
        # Para o dia 1, o aplicativo acorda diariamente e o seletor confere o dia do mês.
        dias = cron.dias_semana if cron.dias_mes is None else None
        for d in dias or range(7):
            ponto = ((d - 1) % 7, cron.hora, cron.minuto)
            if ponto in pontos:
                raise ErroRotinas("horários coincidentes no mesmo grupo do Codex")
            pontos.add(ponto)
    dias_semana, horas, minutos = (sorted(set(xs)) for xs in zip(*pontos, strict=True))
    grade = product(dias_semana, horas, minutos)
    # A primeira semana pode começar no meio da grade. Contar do fim preserva
    # a posição dos dias restantes mesmo se o agendador descartar os anteriores.
    tamanho = len(dias_semana) * len(horas) * len(minutos)
    posicoes = [i - tamanho for i, p in enumerate(grade) if p in pontos]
    if tamanho > 366:
        raise ErroRotinas("a grade semanal excede o limite de posições da regra de recorrência")
    return ("RRULE:FREQ=WEEKLY;WKST=MO;BYDAY=" + ",".join(DIAS[d] for d in dias_semana)
            + ";BYHOUR=" + ",".join(map(str, horas))
            + ";BYMINUTE=" + ",".join(map(str, minutos))
            + ";BYSETPOS=" + ",".join(map(str, posicoes)))


def _seletor(crons: dict[str, str]) -> str:
    """Programa portátil para o prompt. Usa o calendário do próprio clone, sem abrir o livro."""
    return f"""from datetime import datetime
from cdp.rotinas import Cron, carregar

rot = carregar()
agora = datetime.now(rot.tz)
janelas = {crons!r}
escolhas = []
for tid, previsto in janelas.items():
    revisao = tid == "{REVISAO}"
    tarefa = None if revisao else rot.tarefa(tid)
    if tarefa and tarefa.cron != previsto:
        raise SystemExit("Agenda mudou. Gere de novo as duas automações.")
    cron = Cron.ler(previsto)
    inicio = agora.replace(hour=cron.hora, minute=cron.minuto, second=0, microsecond=0)
    atraso = (agora - inicio).total_seconds()
    limite = 180 if tid in ("cdp-diario", "cdp-cobertura") else 45
    if tarefa:
        limite = min(limite, tarefa.atraso_max_min)
    ativa = cron.casa(agora.date())
    if -300 <= atraso < limite * 60:
        escolhas.append((inicio, ativa, tid, tarefa.skill if tarefa else "desenvolvimento"))
if escolhas and max(escolhas)[1]:
    _, _, tid, skill = max(escolhas)
    print(tid, skill)
else:
    print("sem-janela")"""


def automacoes(rot: Rotinas, *, ensaio: bool = False) -> list[dict]:
    from .rotinas import ErroRotinas

    ids = [tid for grupo in GRUPOS.values() for tid in grupo]
    if len(ids) != len(set(ids)) or set(ids) != set(rot.tarefas):
        raise ErroRotinas("cada rotina deve pertencer a exatamente um grupo do Codex")
    saida = []
    for nome, grupo in GRUPOS.items():
        crons = {tid: rot.tarefa(tid).cron for tid in grupo}
        revisao = ""
        if "cdp-dreaming" in grupo and not ensaio:
            crons[REVISAO] = "37 10 * * 0"
            revisao = (
                "Se a saída for revisao-memoria, faça só a revisão independente em "
                "desenvolvimento do último cdp-dreaming concluído. Confira a revisão Git, "
                "os hashes, as fontes e eventuais decisões posteriores. Sem evidência, relate "
                "a lacuna. Sem gate, promoção, sincronização ou publicação.\n")
        modo = " --ensaio" if ensaio else ""
        identidade = ("Ensaio em clone isolado, sem publicação remota. " if ensaio else
                      "Confirme a identidade com uv run python -m cdp executor verificar. "
                      "Em falha, pare sem registrar ou trocar executor. ")
        prompt = (
            f"CDP · {nome}. Use o clone dedicado em {rot.ramo}, CDP_HARNESS=codex, "
            f"TZ={rot.fuso} e PYTHONUTF8=1. Na entrada rode apenas uma vez o seletor de "
            "horário em leitura.\n\n"
            "uv run python - <<'PY'\n" + _seletor(crons) + "\nPY\n\n"
            "Com sem-janela ou erro, encerre sem operar e explique. Não escolha outra janela.\n"
            + revisao +
            "Para a única rotina indicada, leia AGENTS.md e .agents/skills/<skill>/SKILL.md "
            f"do clone. Confira git branch --show-current e pare fora de {rot.ramo}. "
            f"{identidade}Obtenha o procedimento com "
            "uv run python -m cdp rotinas prompt --tarefa <ID> --harness codex "
            f"--publicacao agente{modo} e siga-o integralmente. Uma entrada, um gate com espera "
            "da própria janela. Código 10 encerra a operação sem sincronizar, repetir o gate, "
            "operar trava ou publicar. Sempre libere a própria trava adquirida, mesmo em falha. "
            "Não use --manual, --sem-trava ou --force. Nunca altere configurações. Diante de "
            "impedimento, pare e relate. Informe resultado, integridade, publicação e pendências "
            "com números dos relatórios do código.\n")
        saida.append({"nome": f"CDP · {nome}", "tarefas": list(crons),
                      "quando": "Brasília, por janela de " + ", ".join(crons),
                      "agenda": _agenda(crons), "projeto": "raiz do clone dedicado às rotinas",
                      "modo": "Local (sem worktree)", "permissoes": "Acesso total",
                      "prompt": prompt})
    return saida
