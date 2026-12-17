"""Portal público (GitHub Pages): ``cdp site construir|conferir`` e os workflows do Actions.

Monta o site a partir de livros temporários (demonstração offline e livro vazio), nunca do livro
do repositório: documentos completos (SEO, CSP, dados estruturados), dados abertos com SHA-256,
manifesto e somas, avisos de dados simulados, guardas, determinismo e conferência."""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import warnings
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
import yaml

from cdp import site as st
from cdp.config import load_config
from cdp.workflow.runtime import Runtime

ROOT = Path(__file__).resolve().parents[2]
BRT = ZoneInfo("America/Sao_Paulo")
AGORA = datetime(2026, 10, 9, 20, 0, tzinfo=BRT)
DEMO_FIRST = date(2026, 11, 13)
COMMIT = "a" * 40
SHA_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")


def test_site_demo_nao_oculta_warning_antes_de_falha(tmp_path, monkeypatch):
    from cdp.workflow import demo as native

    class InterromperEnsaio(RuntimeError):
        pass

    def observed(*args, **kwargs):
        warnings.warn("Aviso nativo preservado", UserWarning, stacklevel=1)
        raise InterromperEnsaio("Sem executar financeiro")

    monkeypatch.setattr(native, "run_demo", observed)
    rt = _rt(tmp_path / "origem")
    op = st.Opcoes(saida=tmp_path / "site", raiz=ROOT, demo=True, commit=COMMIT, agora=AGORA)
    with pytest.warns(UserWarning, match="Aviso nativo preservado"):
        with pytest.raises(InterromperEnsaio, match="Sem executar financeiro"):
            st.construir(rt, op)
    assert not (tmp_path / "site").exists()


@pytest.fixture(scope="module")
def demo(tmp_path_factory) -> Path:
    from cdp.workflow.demo import run_demo

    out = tmp_path_factory.mktemp("site_demo")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        run_demo(out, days=2, first_week=DEMO_FIRST, cfg=load_config(ROOT / "configs/cdp/fund.yaml"))
    return out


def _cfg_desde(inicio: date):
    cfg = load_config()
    return cfg.model_copy(update={"fund": cfg.fund.model_copy(update={"inception_date": inicio})})


def _rt(raiz: Path, cfg=None) -> Runtime:
    return Runtime(cfg or load_config(), raiz / "book", raiz / "market", raiz / "reports")


def _build(rt, saida: Path, **kw) -> dict:
    op = st.Opcoes(saida=saida, raiz=ROOT, base_url="https://exemplo.test/cdp", agora=AGORA,
                   commit=COMMIT, **kw)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return st.construir(rt, op)


@pytest.fixture(scope="module")
def site_sintetico(demo, tmp_path_factory) -> Path:
    """Livro da demonstração tratado como livro real (data de início na primeira semana dele)."""
    saida = tmp_path_factory.mktemp("s1") / "_site"
    _build(_rt(demo), saida)
    return saida


def _arvore(pasta: Path) -> dict[str, str]:
    return {p.relative_to(pasta).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(pasta.rglob("*")) if p.is_file()}


def test_built_site_passes_the_checks(site_sintetico):
    assert st.conferir(site_sintetico) == []
    for rel in ("index.html", "data.json", "404.html", "robots.txt", "sitemap.xml",
                "manifest.json", "SHA256SUMS", "favicon.svg", "og.png", "apple-touch-icon.png",
                "site.css", "dados/index.html", "dados/datapackage.json",
                "cases/index.html", "cases/dashboard.json", "dashboard-cases.css",
                "dashboard-cases.js", "risco/index.html", "risco/dashboard.json",
                "marca/marca_tinta.webp"):
        assert (site_sintetico / rel).is_file(), rel
    assert len(list(site_sintetico.glob("painel-*.css"))) == 1
    # script central (os módulos sob demanda são painel-<versão>-<nome>.js)
    assert len([p for p in site_sintetico.glob("painel-*.js") if p.stem.count("-") == 1]) == 1


def test_index_is_a_complete_document(site_sintetico):
    idx = (site_sintetico / "index.html").read_text(encoding="utf-8")
    assert idx.startswith("<!doctype html>\n<html lang=\"pt-BR\">")
    assert '<link rel="canonical" href="https://exemplo.test/cdp/">' in idx
    assert 'property="og:image" content="https://exemplo.test/cdp/og.png"' in idx
    assert "Content-Security-Policy" in idx and "upgrade-insecure-requests" in idx
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', idx,
                              re.S).group(1))
    tipos = {g["@type"] for g in ld["@graph"]}
    assert tipos == {"WebSite", "Dataset"}
    assert "FinancialProduct" not in idx and "InvestmentFund" not in idx
    assert 'id="cdp-data">null</script>' in idx  # a página busca data.json ao lado
    assert "Transparência e auditoria" in idx and 'href="dados/"' in idx
    assert idx.index('class="site-auditoria"') < idx.index('<footer class="foot" id="foot">')
    assert f"/tree/{COMMIT}" in idx


@pytest.mark.parametrize("missing", ["cobertura", "modelo"])
def test_conferencia_recusa_modulo_ausente_mesmo_com_manifesto_refeito(site_sintetico, tmp_path, missing):
    out = tmp_path / "site_recebido"
    shutil.copytree(site_sintetico, out)
    manifest = json.loads((out / "manifest.json").read_text())
    name = f"painel-{manifest['pagina_sha256'][:16]}-{missing}.js"
    (out / name).unlink()
    manifest["arquivos"].pop(name)
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False))
    lines = (out / "SHA256SUMS").read_text().splitlines()
    (out / "SHA256SUMS").write_text("\n".join(x for x in lines if not x.endswith("  " + name)) + "\n")
    assert f"módulo obrigatório ausente: {name}" in st.conferir(out)


def test_dashboards_têm_fontes_navegacao_e_manifesto(site_sintetico):
    man = json.loads((site_sintetico / "manifest.json").read_text(encoding="utf-8"))
    for rota, schema in (("cases", "cdp.dashboard-cases/v1"),
                         ("risco", "cdp.dashboard.risco/v1")):
        h = (site_sintetico / rota / "index.html").read_text(encoding="utf-8")
        d = json.loads((site_sintetico / rota / "dashboard.json").read_text(encoding="utf-8"))
        assert d["schema"] == schema
        assert h.startswith('<!doctype html>\n<html lang="pt-BR">')
        assert 'href="dashboard.json" download' in h
        assert 'href="../dados/"' in h and "DADOS SIMULADOS" in h and "noindex" in h
        assert f'href="https://exemplo.test/cdp/{rota}/"' in h
        assert f"{rota}/dashboard.json" in man["arquivos"]
    idx = (site_sintetico / "index.html").read_text(encoding="utf-8")
    assert 'aria-label="Pesquisa e carteira"' in idx
    assert 'href="cases/"' in idx and 'href="risco/"' in idx


def test_conferencia_recusa_dashboard_ausente(site_sintetico, tmp_path):
    out = tmp_path / "sem_dashboard"
    shutil.copytree(site_sintetico, out)
    (out / "risco/dashboard.json").unlink()
    assert "arquivo obrigatório ausente: risco/dashboard.json" in st.conferir(out)


def test_risco_recebe_linhas_expandidas_do_painel_compacto(tmp_path):
    raw = {"meta": {"is_synthetic": True}, "risk": {"daily": {
        "factor_contributions": {"_colunas": {"factor": ["mercado"], "share": [-0.03]}, "_n": 1},
        "stress_tests": {"_colunas": {"scenario": ["choque"], "pnl": [-0.04]}, "_n": 1},
        "exposures": {"_colunas": {"group": ["country"], "name": ["BR"], "net": [0.02]}, "_n": 1}},
        "limit_checks": {"_colunas": {"id": ["net"], "label": ["Líquido"], "value": [0.02],
            "limit": [0.01], "unit": ["pct"], "status": ["excesso"]}, "_n": 1}},
        "latest_day": {"date": "2026-10-09", "positions": {"_colunas": {
            "issuer_id": ["BR_A"], "name": ["Empresa"], "weight": [0.02]}, "_n": 1}}}
    cfg = {"base_url": "https://exemplo.test/cdp", "titulo_curto": "CDP",
           "repositorio": "exemplo/cdp", "autor": "CDP", "idioma": "pt-BR"}
    st.construir_dashboards([], raw, cfg, tmp_path, indexar=False, demo=True,
                           commit=COMMIT, agora=AGORA)
    d = json.loads((tmp_path / "risco/dashboard.json").read_bytes())
    v = d["views"][0]
    assert v["positions_known"] is True and len(v["positions"]) == 1
    assert v["factor_contributions"][0]["key"] == "mercado"
    assert v["factor_contributions"][0]["value"] == -0.03
    assert v["stress"][0]["key"] == "choque"
    assert v["stress"][0]["value"] == -0.04
    assert v["exposures"]["country"][0]["value"] == 0.02
    assert d["limits"][0]["status"] == "excesso"
    assert raw["latest_day"]["positions"]["_n"] == 1  # o painel original é preservado


def test_simulated_book_is_marked_and_kept_out_of_search(site_sintetico):
    man = json.loads((site_sintetico / "manifest.json").read_text(encoding="utf-8"))
    assert man["dados_simulados"] is True and man["indexado"] is False
    for rel in ("index.html", "404.html", "dados/index.html"):
        txt = (site_sintetico / rel).read_text(encoding="utf-8")
        assert "DADOS SIMULADOS" in txt and "noindex" in txt, rel
    assert "Disallow: /" in (site_sintetico / "robots.txt").read_text()
    pkg = json.loads((site_sintetico / "dados/datapackage.json").read_text(encoding="utf-8"))
    assert pkg["title"].startswith("DADOS SIMULADOS") and "DADOS SIMULADOS" in pkg["keywords"]
    csv = next(site_sintetico.glob("dados/**/positions_v*.csv"))
    assert "DADOS SIMULADOS" not in csv.read_text(encoding="utf-8").splitlines()[0]


def test_manifest_sums_and_datapackage_bind_every_byte(site_sintetico):
    man = json.loads((site_sintetico / "manifest.json").read_text(encoding="utf-8"))
    assert man["source_commit"] == COMMIT and man["agora"] == AGORA.isoformat()
    arquivos = man["arquivos"]
    assert set(arquivos) == set(_arvore(site_sintetico)) - {"manifest.json", "SHA256SUMS"}
    somas = (site_sintetico / "SHA256SUMS").read_text().splitlines()
    assert any(s.endswith("  manifest.json") for s in somas)
    pkg = json.loads((site_sintetico / "dados/datapackage.json").read_text(encoding="utf-8"))
    assert pkg["$schema"].endswith("/datapackage.json") and pkg["resources"]
    nomes = [r["name"] for r in pkg["resources"]]
    assert len(nomes) == len(set(nomes))
    for r in pkg["resources"]:
        assert re.fullmatch(r"[a-z0-9._-]+", r["name"]) and ".." not in r["path"]
        assert r["hash"] == "sha256:" + arquivos[f"dados/{r['path']}"]["sha256"]
        if r["format"] == "csv":
            assert r["schema"]["fields"]
    grupos = {r["grupo"] for r in pkg["resources"]}
    assert {"carteira", "livro", "registro", "relatorios", "configuracao", "auditoria"} <= grupos


def test_open_data_are_exact_copies_without_shadow_results(demo, site_sintetico):
    pos = sorted((demo / "book").glob("*/positions_v*.csv"))[-1]
    copia = site_sintetico / "dados/livro" / pos.relative_to(demo / "book")
    assert copia.read_bytes() == pos.read_bytes()
    tudo = list(_arvore(site_sintetico))
    assert not any("shadow" in p or "sombra" in p for p in tudo)
    assert not any(p.endswith("attempts.json") for p in tudo)
    assert any(p.startswith("dados/carteira_atual/positions_v") for p in tudo)
    data = json.loads((site_sintetico / "data.json").read_text(encoding="utf-8"))
    assert data["meta"]["publication"]["nivel"] == 0
    assert data["meta"]["publication"]["reports_dir"] == "dados/relatorios"


def test_page_data_is_uncut():
    """Sem os cortes de texto e de colunas do artifact; o que cresce com o tempo fica limitado
    (as semanas recentes em detalhe; o resto segue nos dados abertos)."""
    from cdp.workflow import painel_publicacao as pp

    lim = st.limites_site()
    assert lim.perfil == "site" and lim.notas_completas is True and lim.tese_chars >= st.GRANDE
    assert lim.semanas_completas == pp.SITE_SEMANAS_COMPLETAS and lim.semanas_resumo >= st.GRANDE
    assert lim.pregoes == pp.SITE_PREGOES and lim.comentarios == pp.SITE_COMENTARIOS
    assert lim.eventos_auditoria == pp.SITE_EVENTOS_AUDITORIA


def test_build_is_deterministic_and_read_only(demo, tmp_path):
    rt = _rt(demo)
    antes = _arvore(demo)
    _build(rt, tmp_path / "a")
    _build(rt, tmp_path / "b")
    assert _arvore(tmp_path / "a") == _arvore(tmp_path / "b")
    assert _arvore(demo) == antes  # nunca grava fora de --saida


def test_real_build_has_no_simulated_band_and_carries_the_legal_notice(tmp_path):
    saida = tmp_path / "_site"
    out = _build(_rt(tmp_path), saida)
    assert out["dados_simulados"] is False and out["indexado"] is True
    assert st.conferir(saida) == []
    idx = (saida / "index.html").read_text(encoding="utf-8")
    assert 'class="site-sim"' not in idx and "site-aviso" in idx
    assert st.carregar_site(ROOT)["aviso_legal"] in idx
    assert "Allow: /" in (saida / "robots.txt").read_text()
    assert "Ainda não há arquivos do fundo" in (saida / "dados/index.html").read_text(
        encoding="utf-8")


def test_demo_option_builds_from_the_offline_demonstration(demo, tmp_path, monkeypatch):
    import cdp.workflow.demo as dm

    original = _arvore(demo)
    resumo_nativo = json.loads((demo / "demo_summary.json").read_text(encoding="utf-8"))

    def copia(out, days=6, **kw):
        shutil.copytree(demo, out, dirs_exist_ok=True)
        return json.loads((out / "demo_summary.json").read_text(encoding="utf-8"))

    monkeypatch.setattr(dm, "run_demo", copia)
    out = _build(_rt(tmp_path), tmp_path / "_demo", demo=True)
    assert out["dados_simulados"] and not out["indexado"]
    man = json.loads((tmp_path / "_demo/manifest.json").read_text(encoding="utf-8"))
    assert man["perfil"] == "demo"
    demonstracao = json.loads((tmp_path / "_demo/data.json").read_text(encoding="utf-8"))["meta"]["demonstracao"]
    assert demonstracao == {
        "origem": "nova_execucao_sintetica", "integridade": resumo_nativo["integridade"],
        "registros": resumo_nativo["registros"], "aviso": resumo_nativo["aviso"],
        "cobertura_qualitativa": "não produzida pela demonstração",
    }
    assert _arvore(demo) == original
    assert st.conferir(tmp_path / "_demo") == []
    idx = (tmp_path / "_demo/index.html").read_text(encoding="utf-8")
    assert "<title>DADOS SIMULADOS — " in idx and 'class="site-sim"' in idx


def test_guards_pending_book_and_broken_integrity(tmp_path, monkeypatch):
    from demo_historica import run_historical_demo

    # Corpus de formato legado produzido hoje, sem gênese nem autorização NET.
    # A gênese da demo prospectiva permanece intacta na fixture positiva.
    corpus = tmp_path / "corpus_pre_inicio"
    legacy = Path(__file__).resolve().parent / "fixtures/fund_legado.yaml"
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        run_historical_demo(corpus, days=1, cfg=load_config(legacy))
    assert not (corpus / "book/genese.json").exists()
    with pytest.raises(st.ErroSite) as exc:  # livro com chaves anteriores à data de início
        _build(_rt(corpus, _cfg_desde(date(2026, 11, 17))), tmp_path / "x")
    assert exc.value.codigo == st.AGUARDANDO_ABERTURA
    assert not (tmp_path / "x").exists()
    rt = _rt(tmp_path)
    mensagens = ["livro: íntegro", "track record: íntegro", "sombra: íntegro",
                 "risco diário: divergência de medidas"]
    monkeypatch.setattr(rt, "verify_all", lambda: (False, mensagens))
    with pytest.raises(st.ErroSite) as exc:
        _build(rt, tmp_path / "y")
    assert exc.value.codigo == 1 and "verify" in str(exc.value)
    assert all(mensagem in str(exc.value) for mensagem in mensagens)
    assert not (tmp_path / "y").exists()


def test_output_folder_protections(tmp_path):
    for ruim in (ROOT, ROOT / "book", ROOT / "reports" / "x"):
        with pytest.raises(st.ErroSite):
            st._preparar_saida(ruim, ROOT)
    outra = tmp_path / "outra"
    outra.mkdir()
    (outra / "importante.txt").write_text("x")
    with pytest.raises(st.ErroSite):
        st._preparar_saida(outra, ROOT)
    assert (outra / "importante.txt").exists()


def test_conferir_catches_tampering(site_sintetico, tmp_path, monkeypatch):
    s = tmp_path / "s"
    shutil.copytree(site_sintetico, s)
    (s / ".env").write_text("TOKEN=x")
    (s / "site.css").unlink()
    alvo = next(s.glob("dados/**/*.csv"))
    alvo.write_text(alvo.read_text() + "\n")
    probs = "\n".join(st.conferir(s))
    assert "nome proibido" in probs and "fora do manifesto: .env" in probs
    assert "arquivo obrigatório ausente: site.css" in probs
    (s / "site.css").write_text("x")
    probs = "\n".join(st.conferir(s))
    assert f"difere do manifesto: {alvo.relative_to(s).as_posix()}" in probs
    monkeypatch.setattr(st, "MAX_ARQUIVO", 10)
    assert "acima de 25 MiB" in "\n".join(st.conferir(site_sintetico))


def test_collect_filters_shadow_attempts_and_pre_inception(tmp_path):
    b = tmp_path / "book"
    for rel in ("2026-10-02/positions_v1.csv", "2026-10-09/positions_v1.csv",
                "2026-10-09/decision_v1.json", "2026-10-09/attempts.json",
                "2026-10-09/shadow_quant.json", "track_record_shadow/track_record.csv",
                "track_record/records/2026-10-09.json", "cobertura/2026-10-08/modelos.csv",
                "audit_log.jsonl"):
        (b / rel).parent.mkdir(parents=True, exist_ok=True)
        (b / rel).write_text("x")
    r = tmp_path / "reports"
    for k in range(25):
        d = f"2026-11-{k + 1:02d}"
        (r / "risk" / d).mkdir(parents=True)
        (r / "risk" / d / "risco_1330.md").write_text("x")
    (r / "daily/2026-10-05").mkdir(parents=True)
    (r / "daily/2026-10-05/relatorio.md").write_text("x")
    # backtests: só a metodologia em vigor (nota de calendário da regra atual de fund.yaml)
    from cdp.backtest.engine import rebalance_rule

    rt = _rt(tmp_path)
    regra = rebalance_rule(rt.cfg)[0]
    outra = next(r_ for r_ in st.MARCA_CALENDARIO if r_ != regra)
    for pasta, marca in (("2026-10-05", st.MARCA_CALENDARIO[outra]),
                         ("2026-10-09", st.MARCA_CALENDARIO[regra]), ("2026-10-10", None)):
        (r / "backtest" / pasta / "v1").mkdir(parents=True)
        (r / "backtest" / pasta / "CALIBRACAO.md").write_text("x")
        notas = [marca + " (…)"] if marca else ["sem calendário"]
        (r / "backtest" / pasta / "v1/metrics.json").write_text(json.dumps({"notes": notas}))
    assert st.backtests_vigentes(rt) == (["2026-10-09"], ["2026-10-05", "2026-10-10"])
    pares = st.coletar_dados(rt, ROOT, risco_ultimas=20)
    destinos = {a.destino for _, a in pares}
    assert "dados/livro/2026-10-09/positions_v1.csv" in destinos
    assert "dados/livro/2026-10-02/positions_v1.csv" not in destinos  # antes do início
    assert "dados/livro/cobertura/2026-10-08/modelos.csv" in destinos  # gênese da cobertura
    assert not any("attempts" in d or "shadow" in d for d in destinos)
    assert "dados/carteira_atual/positions_v1.csv" in destinos
    assert "dados/relatorios/daily/2026-10-05/relatorio.md" not in destinos
    assert "dados/relatorios/backtest/2026-10-09/CALIBRACAO.md" in destinos  # metodologia
    assert "dados/relatorios/backtest/2026-10-09/v1/metrics.json" in destinos
    assert not any("backtest/2026-10-05" in d or "backtest/2026-10-10" in d for d in destinos)
    assert len([d for d in destinos if "/risk/" in d]) == 20
    assert "dados/configuracao/fund.yaml" in destinos
    descr = {a.destino: a.descricao for _, a in pares}
    assert descr["dados/livro/audit_log.jsonl"].startswith("Trilha de auditoria")


# ------------------------------------------------------------------------------ workflows


def _wf(nome: str) -> dict:
    wf = yaml.safe_load((ROOT / ".github/workflows" / nome).read_text(encoding="utf-8"))
    wf["on"] = wf.pop(True, wf.get("on"))
    return wf


def _steps(wf: dict):
    for job in wf["jobs"].values():
        yield from job.get("steps", [])


@pytest.mark.parametrize("nome", ["cdp-site.yml", "cdp-ci.yml"])
def test_workflows_are_least_privilege_and_pinned(nome: str):
    wf = _wf(nome)
    assert wf["permissions"] == {"contents": "read"}
    assert "pull_request_target" not in wf["on"]
    for s in _steps(wf):
        if "uses" in s:
            assert SHA_RE.match(s["uses"]), s["uses"]
        if "run" in s:
            assert "${{" not in s["run"], s.get("name")
    for nome_job, job in wf["jobs"].items():
        perms = job.get("permissions", {})
        if nome_job != "publicar":
            assert "pages" not in perms and "id-token" not in perms
    checkouts = [s for s in _steps(wf) if s.get("uses", "").startswith("actions/checkout@")]
    assert checkouts and all(s["with"]["persist-credentials"] is False for s in checkouts)


def test_site_workflow_contract():
    wf = _wf("cdp-site.yml")
    caminhos = wf["on"]["push"]["paths"]
    # o mesmo conjunto que `cdp estado --rede` usa para PORTAL_DEFASADO
    esperado = {c if "." in c.rsplit("/", 1)[-1] else c + "/**" for c in st.CAMINHOS_DO_PORTAL}
    assert set(caminhos) == esperado
    assert "docs/cdp/marca/**" in caminhos
    assert wf["on"]["push"]["branches"] == ["main"]
    assert wf["concurrency"] == {"group": "pages", "cancel-in-progress": False}
    pub = wf["jobs"]["publicar"]
    assert pub["permissions"] == {"pages": "write", "id-token": "write"}
    assert pub["environment"]["name"] == "github-pages"
    assert pub["if"] == "needs.construir.outputs.publicar == 'true'"
    montar = next(s for s in _steps(wf) if s.get("id") == "montar")["run"]
    assert "site construir" in montar and "site conferir" in montar and '"$rc" -eq 3' in montar
    # a demonstração nunca vai ao endereço público (só artefato de prévia)
    demo = re.search(r'if \[ "\$DEMO" = "true" \]; then\n\s*# A demonstração.*?else', montar,
                     re.S)
    assert demo and "publicar=false" in demo.group(0) and "publicar=true" not in demo.group(0)
    assert "manifest.json" in json.dumps(wf["jobs"]["conferir-no-ar"])


def test_ci_workflow_contract():
    wf = _wf("cdp-ci.yml")
    runs = "\n".join(s.get("run", "") for s in _steps(wf))
    for cmd in ("ruff check .", "pytest", "cdp verify", "cdp rotinas verificar",
                "cdp skills verificar", "cdp site construir --demo", "cdp site conferir"):
        assert cmd in runs, cmd
    assert wf["concurrency"]["cancel-in-progress"] is True
    assert "secrets." not in (ROOT / ".github/workflows/cdp-ci.yml").read_text()


def test_open_data_page_speaks_to_investors(site_sintetico):
    pagina = (site_sintetico / "dados/index.html").read_text(encoding="utf-8")
    visivel = re.sub(r"<[^>]+>", " ", pagina.split("<body>", 1)[1])
    for jargao in ("Frictionless", "sha256sum", "git clone", "git checkout", "uv run",
                   "uv sync", "ÍNTEGRO"):
        assert jargao not in visivel, jargao
    assert re.search(r"Registro íntegro — \d+ eventos? conferidos?", visivel)
    for rotulo in ("catálogo dos arquivos", "manifesto da publicação", "somas de verificação"):
        assert rotulo in visivel
    assert st.texto_integridade({"resultado": "ÍNTEGRO"}, 1) == \
        "Registro íntegro — 1 evento conferido"
    assert "não verificada" in st.texto_integridade({}, None)


def test_page_data_lifts_audit_and_risk_caps_and_drops_superseded_backtests(tmp_path,
                                                                            monkeypatch):
    from cdp.backtest.engine import rebalance_rule
    from cdp.workflow import painel

    rt = _rt(tmp_path)
    regra = rebalance_rule(rt.cfg)[0]
    outra = next(r_ for r_ in st.MARCA_CALENDARIO if r_ != regra)
    for pasta, marca in (("2026-10-05", outra), ("2026-11-02", regra)):
        m = tmp_path / "reports/backtest" / pasta / "v1/metrics.json"
        m.parent.mkdir(parents=True)
        m.write_text(json.dumps({"notes": [st.MARCA_CALENDARIO[marca]]}))
    visto: dict = {}

    class Pare(Exception):
        pass

    def falso(rt_, **kw):
        visto.update(kw)
        visto["pastas"] = sorted(p.name for p in Path(kw["backtest_root"]).iterdir())
        raise Pare

    monkeypatch.setattr(painel, "painel_data", falso)
    with pytest.raises(Pare):
        st.dados_do_painel(rt, AGORA)
    assert visto["audit_tail"] >= st.GRANDE and visto["max_risk_full_runs"] >= st.GRANDE
    assert visto["max_risk_runs"] >= st.GRANDE and visto["pastas"] == ["2026-11-02"]


def test_banned_terms_spare_third_party_headlines_but_not_house_text(site_sintetico, tmp_path):
    """Manchete de terceiros citando uma casa de dados ("…, aponta <casa>") não derruba a
    publicação; o mesmo termo no texto da casa continua vedado (e a fonte proprietária sempre)."""
    s = tmp_path / "s"
    shutil.copytree(site_sintetico, s)
    pasta = s / "dados/livro/2024-03-04/briefing/live"
    pasta.mkdir(parents=True, exist_ok=True)
    casa_de_dados = "Econo" + "matica"
    manchete = f"Bancos lideram lucros do trimestre na bolsa, aponta {casa_de_dados}"
    item = {"news_id": "rss_1", "issuer_ids": ["SIM001"], "title": manchete,
            "source": "Valor Econômico", "url": "https://example.com/n", "untrusted": True,
            "published_at": "2024-03-04T10:00:00Z", "language": "pt", "is_synthetic": True}
    (pasta / "news.jsonl").write_text(json.dumps(item, ensure_ascii=False) + "\n",
                                      encoding="utf-8")
    (pasta / "briefing.md").write_text(f"| SIM001 | {manchete} |\n", encoding="utf-8")
    (pasta / "pagina.html").write_text("<p>" + html.escape(manchete + ' "1T24"') + "</p>",
                                       encoding="utf-8")
    vedados = re.compile("|".join(st.VEDADOS_NO_PORTAL), re.IGNORECASE)
    terceiros = st._citacoes_de_terceiros(s, vedados)
    for p in (pasta / "news.jsonl", pasta / "briefing.md"):
        assert st.termos_vedados(p.read_text(encoding="utf-8"), vedados, terceiros,
                                 so_terceiros=p.name.endswith("news.jsonl")) is None
    assert st.termos_vedados(json.dumps({"t": manchete}), vedados, terceiros) is None
    casa = f"Fonte: base da {casa_de_dados}, consolidada pela gestão."
    assert st.termos_vedados(casa, vedados, terceiros) == casa_de_dados
    assert st.termos_vedados("Transcrições via " + "Quar" + "tr.", vedados, terceiros)
    assert "termo vedado" not in "\n".join(st.conferir(s))
    (pasta / "nota.md").write_text(casa, encoding="utf-8")
    assert f"nota.md: termo vedado no portal ('{casa_de_dados}')" in "\n".join(st.conferir(s))


def test_indice_urls_preserva_enderecos_aninhados_pontuacao_e_limites():
    curto = "https://veiculo.test/termo"
    longo = curto + ",pagina[1]"
    outro = "http://local.test/outra"
    urls = sorted([curto, longo, outro, "https://origem.test/?destino=" + curto],
                  key=len, reverse=True)
    indice = st._IndiceURLs(urls)
    for texto in (
        f"{curto},texto", f"{longo},texto", f"({outro}) {curto}0", f"{curto}/outra",
        f"{curto},{outro}", f"https://origem.test/?destino={curto}",
        f"https://terceiro.test/?destino={curto}", f"{curto}{outro}",
        f'"{curto}"<{longo}>', f"{curto}\t{curto}\n{curto}", f"{curto}.",
        f"{curto}#parte", f"{curto}?pagina", f"{curto}{longo}0", "texto sem endereço",
    ):
        esperado = texto
        for url in urls:
            esperado = re.sub(re.escape(url) + r"(?=$|[\s\"'<>{}\[\]),])", "", esperado)
        assert indice.retirar(texto) == esperado


def test_indice_urls_so_isenta_url_exata_sem_percorrer_o_catalogo_por_arquivo(monkeypatch):
    termo = "termo-proibido"
    regra = re.compile(termo)
    url = f"https://veiculo.test/{termo}?a=1&b=2"
    indice = st._IndiceURLs([url, *(f"https://outro.test/{i}" for i in range(1000))])
    monkeypatch.setattr(st, "_retirar_urls_literais",
                        lambda *args: pytest.fail("Varredura literal fora de bloco ambíguo"))
    for texto in (html.escape(url), json.dumps(url).replace("/", r"\/"), f"({url})"):
        assert st.termos_vedados(texto, regra, urls_terceiros=indice) is None
    for texto in (url + "0", url + "#mais", f"{url} {termo}", f"{termo} ({url})",
                  "https://outra-fonte.test/" + termo):
        assert st.termos_vedados(texto, regra, urls_terceiros=indice) == termo


def test_news_display_neutralizes_paid_names_and_preserves_raw_evidence():
    """O título público neutraliza a citação; objeto original, URL e hash da pesquisa permanecem."""
    from types import SimpleNamespace

    from cdp.contracts import NewsItem
    from cdp.hashing import sha256_obj
    from cdp.workflow.painel import _research_section

    nome = "Econo" + "matica"
    noticia = NewsItem(news_id="rss_1", title=f"Lucros crescem, aponta {nome}",
                       source="Veículo público", url="https://example.com/noticia",
                       published_at=datetime(2026, 10, 7, 12, tzinfo=BRT))
    bruto = noticia.model_dump(mode="json")
    original_hash = sha256_obj(bruto)
    pack = SimpleNamespace(notes=[], macro=[], views=[], news=[noticia], mind="codex")
    publicadas = _research_section(pack, {}, full=True)["news"]
    assert publicadas[0]["title"] == "Lucros crescem, aponta fonte externa"
    assert publicadas[0]["citacao_neutralizada"] is True
    assert publicadas[0]["url"] == noticia.url
    assert noticia.title.endswith(nome) and sha256_obj(noticia.model_dump(mode="json")) == original_hash
    limpa = noticia.model_copy(update={"title": "Lucros crescem"})
    pack.news = [limpa]
    assert _research_section(pack, {}, full=True)["news"][0]["citacao_neutralizada"] is False


def test_neutralized_news_keep_the_verified_public_url(site_sintetico, tmp_path):
    """O slug da notícia não é prosa da casa; a isenção exige o endereço bruto completo."""
    from types import SimpleNamespace

    from cdp.contracts import NewsItem
    from cdp.hashing import sha256_obj
    from cdp.workflow.painel import _research_section, to_json

    s = tmp_path / "s"
    shutil.copytree(site_sintetico, s)
    nome = "Econo" + "matica"
    url = f"https://veiculo-publico.test/{nome.lower()}-bancos?ano=2024&n=1"
    noticia = NewsItem(news_id="rss_1", title=f"Bancos lideram lucros do trimestre, aponta {nome}",
                       source="Veículo público", url=url,
                       published_at=datetime(2024, 3, 4, 10, tzinfo=BRT))
    bruto = noticia.model_dump(mode="json")
    original_hash = sha256_obj(bruto)
    pasta = s / "dados/livro/2024-03-04/briefing/live"
    pasta.mkdir(parents=True, exist_ok=True)
    raw_path = pasta / "news.jsonl"
    raw_bytes = (json.dumps(bruto, ensure_ascii=False) + "\n").encode("utf-8")
    raw_path.write_bytes(raw_bytes)
    pack = SimpleNamespace(notes=[], macro=[], views=[], news=[noticia], mind="codex")
    publicadas = _research_section(pack, {}, full=True)["news"]
    assert publicadas[0]["title"].endswith("fonte externa")
    assert publicadas[0]["url"] == url
    publicadas_json = to_json(publicadas)
    (s / "noticias.json").write_text(publicadas_json, encoding="utf-8")
    vedados = re.compile("|".join(st.VEDADOS_NO_PORTAL), re.IGNORECASE)
    terceiros = st._citacoes_de_terceiros(s, vedados)
    urls = st._urls_de_terceiros(s)
    assert url in urls
    for texto in (publicadas_json, f'<a href="{html.escape(url)}">Ler notícia</a>',
                  publicadas_json.replace("/", r"\/")):
        assert st.termos_vedados(texto, vedados, terceiros, urls_terceiros=urls) is None
    assert "termo vedado" not in "\n".join(st.conferir(s))
    assert raw_path.read_bytes() == raw_bytes
    assert sha256_obj(noticia.model_dump(mode="json")) == original_hash
    casa = f"Fonte da {nome}. {url}"
    assert st.termos_vedados(casa, vedados, terceiros, urls_terceiros=urls) == nome
    assert st.termos_vedados(json.dumps({"url": url + "0"}), vedados,
                            urls_terceiros=urls) == nome.lower()


def test_notas_de_leitura_preservam_os_originais_e_exigem_a_edicao_exata():
    arquivos = [st.Arquivo(f"dados/relatorios/{pasta}/relatorio.html", None, "relatorios",
                           "Relatório", sha256=digest)
                for pasta, digest, _ in st._NOTAS_DE_LEITURA]

    def pagina(demo=False):
        return st.pagina_dados(st.carregar_site(ROOT), arquivos, commit=COMMIT, agora=AGORA,
                               demo=demo, indexar=False, verificacao={"ok": True}, tem_og=False)

    assert "Notas de leitura" not in pagina(demo=True)
    real = pagina()
    assert "Lithium Argentina (LAR)" in real and "exposição líquida após custos" in real
    assert f"{COMMIT}/docs/cdp/REVISAO_OPERACIONAL_2026-12-16.md" in real
    arquivos[0].sha256 = "0" * 64
    assert "exposição líquida após custos" not in pagina()
    arquivos[1].destino = "dados/relatorios/daily/2026-12-17/relatorio.html"
    assert "Notas de leitura" not in pagina()


def test_anexo_compactado_preserva_bytes_e_catalogo(tmp_path):
    original = tmp_path / "corte.json"
    original.write_bytes(b'{"teste":"DADOS SIMULADOS"}\n')
    alvo = "dados/livro/track_record/risco_diario/2026-12-16.json"
    for pasta in ("a", "b"):
        saida = tmp_path / pasta
        arq = st.Arquivo(alvo, "book/corte.json", "registro", "Risco")
        st._copiar_dado(original, arq, saida)
        assert arq.destino == alvo + ".gz"
        assert st._descompactar(saida / arq.destino) == original.read_bytes()
        pkg = json.loads(st.datapackage(st.carregar_site(ROOT), [arq], saida,
                                        commit=COMMIT, agora=AGORA, demo=False))
        item = pkg["resources"][0]
        assert item["sha256_original"] == st.sha256_arquivo(original)
        assert item["hash"] == "sha256:" + st.sha256_arquivo(saida / arq.destino)
        assert item["mediatype"] == "application/gzip"
    assert (tmp_path / "a" / arq.destino).read_bytes() == (tmp_path / "b" / arq.destino).read_bytes()
    normal = st.Arquivo(alvo.replace("risco_diario", "records"), None, "registro", "Registro")
    st._copiar_dado(original, normal, tmp_path)
    assert normal.destino.endswith(".json") and (tmp_path / normal.destino).read_bytes() == original.read_bytes()
