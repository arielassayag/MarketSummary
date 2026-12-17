"""Calendário efetivamente colado no aplicativo, sem gate, rede, livro ou relógio real."""

from datetime import datetime
from unittest.mock import patch

import pytest
from dateutil.rrule import rrulestr

from cdp import rotinas as ro
from cdp.agendamento_codex import REVISAO, automacoes

ROT = ro.carregar()
AM, PM = automacoes(ROT)


def _rodar(item, agora, rot=ROT):
    # Executar o próprio trecho exportado com relógio injetado.
    programa = item["prompt"].split("<<'PY'\n", 1)[1].split("\nPY\n", 1)[0]
    saida = []
    with patch.object(ro, "carregar", return_value=rot):
        exec(programa.replace("datetime.now(rot.tz)", "instante"),
             {"instante": agora, "print": lambda *args: saida.append(args[0])})
    assert len(saida) == 1
    return saida[0]


def test_semana_virada_de_mes_ano_bissexto_e_revisao_independente():
    inicio = datetime(2026, 12, 14, tzinfo=ROT.tz)
    fim = datetime(2029, 1, 1, tzinfo=ROT.tz)
    esperados = {}
    for tid, t in ROT.tarefas.items():
        for dt in ro.Cron.ler(t.cron).disparos(inicio, fim, ROT.tz):
            esperados[dt] = tid
    for dt in ro.Cron.ler("37 10 * * 0").disparos(inicio, fim, ROT.tz):
        esperados[dt] = REVISAO
    vistos = {}
    for item in (AM, PM):
        for dt in rrulestr(item["agenda"], dtstart=inicio).between(inicio, fim):
            tid = _rodar(item, dt)
            if tid == "sem-janela":
                assert (dt.hour, dt.minute) == (9, 15) and dt.day != 1
                continue
            assert dt not in vistos
            vistos[dt] = tid
    assert vistos == esperados


@pytest.mark.parametrize(("item", "hora", "tid"), [
    (AM, "2026-12-21T09:10", "sem-janela"),  # não repetir o status das 08h30
    (AM, "2027-02-01T09:10", "cdp-calibracao"),
    (AM, "2027-02-01T09:20", "cdp-calibracao"),
    (AM, "2026-12-18T11:02", "cdp-semanal"),
    (AM, "2026-12-18T12:02", "cdp-semanal-b"),
    (AM, "2026-12-19T10:05", "cdp-dreaming"),
    (AM, "2026-12-20T10:32", REVISAO),
    (PM, "2026-12-16T13:25", "cdp-risco-1330"),
    (PM, "2026-12-16T14:16", "sem-janela"),
    (PM, "2026-12-16T16:07", "cdp-risco-1603"),
    (PM, "2026-12-16T19:17", "cdp-diario"),
    (PM, "2026-12-16T21:30", "cdp-diario"),
    (PM, "2026-12-16T22:32", "cdp-cobertura"),
    (PM, "2026-12-18T22:37", "sem-janela"),
    (PM, "2026-12-19T19:22", "sem-janela"),
])
def test_janelas_com_adiantamento_atraso_e_fim_de_semana(item, hora, tid):
    assert _rodar(item, datetime.fromisoformat(hora).replace(tzinfo=ROT.tz)) == tid


def test_divergencia_de_calendario_e_tarefa_nova_exigem_reexportar():
    from dataclasses import replace

    rot = ro.carregar()
    diario = rot.tarefa("cdp-diario")
    rot.tarefas[diario.id] = replace(diario, cron="25 19 * * 1-5")
    with pytest.raises(SystemExit, match="Agenda mudou"):
        _rodar(PM, datetime(2026, 12, 17, 19, 22, tzinfo=rot.tz), rot)
    rot.tarefas["nova"] = diario
    with pytest.raises(ro.ErroRotinas, match="exatamente um grupo"):
        automacoes(rot)


def test_ensaio_sem_revisao_de_desenvolvimento():
    for item in automacoes(ROT, ensaio=True):
        assert "--publicacao agente --ensaio" in item["prompt"]
        assert REVISAO not in item["tarefas"]


@pytest.mark.parametrize("item", [AM, PM])
def test_primeira_semana_incompleta_preserva_os_horarios(item):
    from datetime import timedelta

    segunda = datetime(2026, 12, 14, tzinfo=ROT.tz)
    fim = segunda + timedelta(days=7)
    integral = rrulestr(item["agenda"], dtstart=segunda)
    for dia in range(7):
        for hora in (0, 9, 14, 22):
            inicio = segunda + timedelta(days=dia, hours=hora, minutes=15)
            parcial = rrulestr(item["agenda"], dtstart=inicio)
            assert parcial.between(inicio, fim, inc=True) == integral.between(inicio, fim, inc=True)
