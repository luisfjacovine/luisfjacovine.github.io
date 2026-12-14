"""Gera o site estático do portfólio a partir de src/ para docs/.

Uso:  python build.py
Cada case é um arquivo src/cases/*.md com frontmatter YAML e corpo em Markdown.
Saída: docs/index.html, docs/projetos/<slug>/index.html, assets, sitemap e 404.
"""
from __future__ import annotations

import html
import shutil
import sys
from datetime import date
from pathlib import Path

import markdown
import yaml

RAIZ = Path(__file__).resolve().parent
SRC = RAIZ / "src"
SAIDA = RAIZ / "docs"

avisos: list[str] = []


def versao(arquivo: str) -> str:
    import hashlib
    return hashlib.sha256((SRC / "assets" / arquivo).read_bytes()).hexdigest()[:10]


def esc(texto) -> str:
    return html.escape(str(texto or ""), quote=True)


def ler_case(arquivo: Path) -> dict:
    bruto = arquivo.read_text(encoding="utf-8")
    if not bruto.startswith("---"):
        raise SystemExit(f"{arquivo.name}: falta o frontmatter")
    _, fm, corpo = bruto.split("---", 2)
    dados = yaml.safe_load(fm) or {}
    for campo in ("slug", "titulo", "resumo", "frente", "ordem"):
        if campo not in dados:
            raise SystemExit(f"{arquivo.name}: falta o campo '{campo}'")
    dados["corpo_html"] = markdown.markdown(corpo.strip(), extensions=["extra", "sane_lists"])
    dados.setdefault("stack", [])
    dados.setdefault("imagens", [])
    dados.setdefault("links", [])
    dados.setdefault("publicar", True)
    return dados


def imagem_existe(src: str) -> bool:
    return (SRC / src).exists()


# ---------- pedaços de HTML ----------

def cabeca(site: dict, titulo: str, descricao: str, caminho: str, raiz: str) -> str:
    url = site["url"].rstrip("/") + "/" + caminho
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descricao)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descricao)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="{raiz}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{raiz}assets/style.css?v={versao('style.css')}">
</head>
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <div class="largura topo__linha">
    <a class="marca" href="{raiz}">{esc(site['nome_curto'])}</a>
    <nav class="menu" aria-label="Principal">
      <a href="{raiz}#projetos">Projetos</a>
      <a href="{raiz}#stack">Stack</a>
      <a href="{raiz}#contato">Contato</a>
    </nav>
  </div>
</header>
"""


def contatos(site: dict) -> str:
    itens = []
    for ln in site.get("contatos", []):
        if not ln.get("url"):
            avisos.append(f"contato sem URL: {ln.get('texto')}")
            continue
        externo = ln["url"].startswith("http")
        alvo = ' target="_blank" rel="noopener"' if externo else ""
        itens.append(f'<a class="botao botao--{esc(ln.get("estilo", "secundario"))}" href="{esc(ln["url"])}"{alvo}>{esc(ln["texto"])}</a>')
    return "\n".join(itens)


def rodape(site: dict, raiz: str = "") -> str:
    ano = date.today().year
    return f"""
<footer class="rodape" id="contato">
  <div class="largura">
    <h2>Vamos conversar?</h2>
    <p>{esc(site['chamada_contato'])}</p>
    <div class="botoes">{contatos(site)}</div>
    <p class="rodape__nota">© {ano} {esc(site['nome'])} · {esc(site['local'])}</p>
  </div>
</footer>
<script src="{raiz}assets/app.js?v={versao('app.js')}" defer></script>
</body>
</html>
"""


def card(c: dict) -> str:
    capa = c.get("capa")
    if capa and imagem_existe(capa):
        topo = f'<img class="card__capa" src="{esc(capa)}" alt="" loading="lazy">'
    else:
        if capa:
            avisos.append(f"{c['slug']}: capa não encontrada ({capa})")
        if c.get("capa_numero"):
            miolo = f'<strong>{esc(c["capa_numero"])}</strong><span>{esc(c.get("capa_rotulo", ""))}</span>'
        else:
            miolo = f'<strong>{esc(c["frente"])}</strong>'
        topo = f'<div class="card__capa card__capa--vazia">{miolo}</div>'
    chips = "".join(f"<li>{esc(s)}</li>" for s in c["stack"][:4])
    return f"""<article class="card" data-frente="{esc(c['frente'])}">
  <a class="card__link" href="projetos/{esc(c['slug'])}/">
    {topo}
    <div class="card__corpo">
      <p class="card__frente">{esc(c['frente'])}{' · ' + esc(c['contexto']) if c.get('contexto') else ''}</p>
      <h3>{esc(c['titulo'])}</h3>
      <p>{esc(c['resumo'])}</p>
      <ul class="chips">{chips}</ul>
    </div>
  </a>
</article>"""


def diagrama(c: dict) -> str:
    dg = c.get("diagrama")
    if not dg:
        return ""
    if not imagem_existe(dg["src"]):
        avisos.append(f"{c['slug']}: diagrama não encontrado ({dg['src']})")
        return ""
    src = "../../" + dg["src"]
    return (
        f'<section class="bloco"><h2>{esc(dg.get("titulo", "Arquitetura"))}</h2>'
        f'<figure class="diagrama"><a href="{esc(src)}" target="_blank" rel="noopener">'
        f'<img src="{esc(src)}" alt="{esc(dg.get("alt", dg.get("legenda", "")))}"></a>'
        f'<figcaption>{esc(dg.get("legenda", ""))}</figcaption></figure></section>'
    )


def fluxo(c: dict) -> str:
    passos = c.get("fluxo") or []
    if not passos:
        return ""
    itens = "".join(
        f'<li><strong>{esc(p["titulo"])}</strong><span>{esc(p.get("detalhe", ""))}</span></li>' for p in passos
    )
    titulo = esc(c.get("fluxo_titulo", "Como funciona"))
    return f'<section class="bloco"><h2>{titulo}</h2><ol class="fluxo">{itens}</ol></section>'


def metricas(c: dict) -> str:
    ms = c.get("metricas") or []
    if not ms:
        return ""
    cartoes = []
    for m in ms:
        if "antes" in m and "depois" in m:
            valor = f'<span class="metrica__antes">{esc(m["antes"])}</span><span aria-hidden="true">→</span><span class="metrica__depois">{esc(m["depois"])}</span>'
        else:
            valor = f'<span class="metrica__depois">{esc(m.get("valor", ""))}</span>'
        selo = f'<span class="metrica__selo">{esc(m["variacao"])}</span>' if m.get("variacao") else ""
        cartoes.append(f'<div class="metrica"><p class="metrica__nome">{esc(m["nome"])}</p><p class="metrica__valor">{valor}</p>{selo}</div>')
    nota = f'<p class="nota">{esc(c["metricas_nota"])}</p>' if c.get("metricas_nota") else ""
    titulo = esc(c.get("metricas_titulo", "Resultados"))
    return f'<section class="bloco"><h2>{titulo}</h2><div class="metricas">{"".join(cartoes)}</div>{nota}</section>'


def grafico(c: dict) -> str:
    g = c.get("grafico")
    if not g:
        return ""
    barras = g["barras"]
    maximo = max(b["valor"] for b in barras) or 1
    total = sum(b["valor"] for b in barras)
    linhas = []
    for b in barras:
        largura = round(100 * b["valor"] / maximo, 1)
        pct = f"{100 * b['valor'] / total:.0f}%" if g.get("percentual") else ""
        classe = " barra--destaque" if b.get("destaque") else ""
        linhas.append(
            f'<li class="barra{classe}"><span class="barra__rotulo">{esc(b["rotulo"])}</span>'
            f'<span class="barra__trilho"><span class="barra__valor" style="width:{largura}%"></span></span>'
            f'<span class="barra__numero">{esc(b["valor"])}{" · " + pct if pct else ""}</span></li>'
        )
    nota = f'<p class="nota">{esc(g["nota"])}</p>' if g.get("nota") else ""
    return f'<section class="bloco"><h2>{esc(g["titulo"])}</h2><ul class="barras">{"".join(linhas)}</ul>{nota}</section>'


def video(c: dict) -> str:
    v = c.get("video")
    if not v:
        return ""
    if not imagem_existe(v["src"]):
        avisos.append(f"{c['slug']}: vídeo não encontrado ({v['src']})")
        return ""
    poster = f' poster="../../{esc(v["poster"])}"' if v.get("poster") and imagem_existe(v["poster"]) else ""
    return (
        f'<section class="bloco"><h2>{esc(v.get("titulo", "Demonstração"))}</h2>'
        f'<figure class="video"><video controls preload="none" playsinline style="width:100%;max-width:100%;height:auto"{poster}>'
        f'<source src="../../{esc(v["src"])}" type="video/mp4"></video>'
        f'<figcaption>{esc(v.get("legenda", ""))}</figcaption></figure></section>'
    )


def galeria(c: dict) -> str:
    figs = []
    for im in c["imagens"]:
        if not imagem_existe(im["src"]):
            avisos.append(f"{c['slug']}: imagem não encontrada ({im['src']})")
            continue
        src = "../../" + im["src"]
        figs.append(
            f'<figure><a href="{esc(src)}" target="_blank" rel="noopener"><img src="{esc(src)}" alt="{esc(im.get("alt", im.get("legenda", "")))}" loading="lazy"></a>'
            f'<figcaption>{esc(im.get("legenda", ""))}</figcaption></figure>'
        )
    if not figs:
        return ""
    return f'<section class="bloco"><h2>Telas</h2><div class="galeria">{"".join(figs)}</div></section>'


def pagina_case(site: dict, c: dict, anterior: dict | None, proximo: dict | None) -> str:
    raiz = "../../"
    meta = [x for x in (c.get("contexto"), c.get("periodo")) if x]
    meta_html = "".join(f"<li>{esc(m)}</li>" for m in meta)
    stack = "".join(f"<li>{esc(s)}</li>" for s in c["stack"])
    links = "".join(
        f'<a class="botao botao--primario" href="{esc(l["url"])}" target="_blank" rel="noopener">{esc(l["texto"])}</a>' for l in c["links"]
    )
    links_html = f'<div class="botoes">{links}</div>' if links else ""
    nav = ['<nav class="navcase" aria-label="Outros projetos">']
    if anterior:
        nav.append(f'<a href="{raiz}projetos/{esc(anterior["slug"])}/">← {esc(anterior["titulo"])}</a>')
    else:
        nav.append("<span></span>")
    if proximo:
        nav.append(f'<a class="navcase__prox" href="{raiz}projetos/{esc(proximo["slug"])}/">{esc(proximo["titulo"])} →</a>')
    nav.append("</nav>")
    return (
        cabeca(site, f"{c['titulo']} · {site['nome_curto']}", c["resumo"], f"projetos/{c['slug']}/", raiz)
        + f"""
<main id="conteudo" class="largura case">
  <a class="voltar" href="{raiz}#projetos">← Todos os projetos</a>
  <p class="case__frente">{esc(c['frente'])}</p>
  <h1>{esc(c['titulo'])}</h1>
  <p class="case__lead">{esc(c['resumo'])}</p>
  <ul class="case__meta">{meta_html}</ul>
  <ul class="chips chips--grande">{stack}</ul>
  {links_html}
  {metricas(c)}
  {diagrama(c)}
  {fluxo(c)}
  <section class="bloco texto">{c['corpo_html']}</section>
  {grafico(c)}
  {video(c)}
  {galeria(c)}
  {''.join(nav)}
</main>
"""
        + rodape(site, raiz)
    )


def pagina_inicial(site: dict, cases: list[dict]) -> str:
    frentes = []
    for c in cases:
        if c["frente"] not in frentes:
            frentes.append(c["frente"])
    filtros = '<button class="filtro ativo" data-filtro="todos" aria-pressed="true">Todos</button>' + "".join(
        f'<button class="filtro" data-filtro="{esc(f)}" aria-pressed="false">{esc(f)}</button>' for f in frentes
    )
    pilares = "".join(
        f'<div class="pilar"><h3>{esc(p["titulo"])}</h3><p>{esc(p["texto"])}</p></div>' for p in site["pilares"]
    )
    stack = "".join(
        f'<div class="stack__grupo"><h3>{esc(g["grupo"])}</h3><ul class="chips">{"".join(f"<li>{esc(i)}</li>" for i in g["itens"])}</ul></div>'
        for g in site["stack"]
    )
    cards = "\n".join(card(c) for c in cases)
    sobre = "".join(f"<p>{esc(p)}</p>" for p in site["sobre"])
    return (
        cabeca(site, f"{site['nome']} · {site['titulo']}", site["descricao"], "", "")
        + f"""
<main id="conteudo">
  <section class="hero">
    <div class="largura">
      <p class="hero__sobre">{esc(site['local'])} · {esc(site['disponibilidade'])}</p>
      <h1>{esc(site['nome'])}</h1>
      <p class="hero__titulo">{esc(site['titulo'])}</p>
      <p class="hero__texto">{esc(site['chamada'])}</p>
      <div class="botoes"><a class="botao botao--primario" href="#projetos">Ver projetos</a>{contatos(site)}</div>
    </div>
  </section>

  <section class="largura secao">
    <h2>O que eu faço</h2>
    <div class="pilares">{pilares}</div>
  </section>

  <section class="largura secao" id="projetos">
    <h2>Projetos</h2>
    <p class="secao__intro">{esc(site['intro_projetos'])}</p>
    <div class="filtros" role="group" aria-label="Filtrar projetos">{filtros}</div>
    <div class="cards">{cards}</div>
  </section>

  <section class="largura secao" id="stack">
    <h2>Stack</h2>
    <div class="stack">{stack}</div>
  </section>

  <section class="largura secao sobre">
    <h2>Sobre</h2>
    {sobre}
  </section>
</main>
"""
        + rodape(site)
    )


def pagina_404(site: dict) -> str:
    return (
        cabeca(site, f"Página não encontrada · {site['nome_curto']}", site["descricao"], "404.html", "/")
        + """
<main id="conteudo" class="largura case">
  <h1>Página não encontrada</h1>
  <p class="case__lead">O endereço pode ter mudado.</p>
  <div class="botoes"><a class="botao botao--primario" href="/">Ir para o início</a></div>
</main>
"""
        + rodape(site, "/")
    )


def main() -> int:
    site = yaml.safe_load((SRC / "site.yaml").read_text(encoding="utf-8"))
    todos = [ler_case(a) for a in sorted((SRC / "cases").glob("*.md"))]
    slugs = [c["slug"] for c in todos]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("slug repetido entre os cases")
    cases = sorted((c for c in todos if c["publicar"]), key=lambda c: c["ordem"])
    fora = [c["slug"] for c in todos if not c["publicar"]]

    SAIDA.mkdir(exist_ok=True)
    for item in SAIDA.iterdir():
        shutil.rmtree(item) if item.is_dir() else item.unlink()
    shutil.copytree(SRC / "assets", SAIDA / "assets")
    if (SRC / "img").exists():
        shutil.copytree(SRC / "img", SAIDA / "img")
    (SAIDA / ".nojekyll").write_text("", encoding="utf-8")

    (SAIDA / "index.html").write_text(pagina_inicial(site, cases), encoding="utf-8")
    for i, c in enumerate(cases):
        destino = SAIDA / "projetos" / c["slug"]
        destino.mkdir(parents=True)
        ant = cases[i - 1] if i > 0 else None
        prox = cases[i + 1] if i + 1 < len(cases) else None
        (destino / "index.html").write_text(pagina_case(site, c, ant, prox), encoding="utf-8")
    (SAIDA / "404.html").write_text(pagina_404(site), encoding="utf-8")

    base = site["url"].rstrip("/")
    urls = [f"{base}/"] + [f"{base}/projetos/{c['slug']}/" for c in cases]
    (SAIDA / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
        + "</urlset>\n",
        encoding="utf-8",
    )
    (SAIDA / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")

    print(f"{len(cases)} cases publicados em docs/")
    if fora:
        print("fora da publicação (publicar: false): " + ", ".join(fora))
    for a in dict.fromkeys(avisos):
        print("AVISO: " + a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
