#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador do site O Insólito Presente (ZAMBRIA).

Redesign 2026-12-25 ("arquivo proibido", a pedido do Erico: cara nova,
sem sidebar, sem despejar 126 links na home):
  - Home em camadas: hero sobre a foto, portas dos 9 arquivos (categorias),
    dossiês concluídos em destaque e lista enxuta dos em andamento.
  - Páginas novas geradas: arquivos/<categoria>.html (9) e
    series/<serie>.html (45). São 100% geradas: apagar e regerar é seguro.
  - Navegação é o overlay "O Arquivo" (site.js), recolhido ao abrir,
    com busca (window.ZAMBRIA_BUSCA em catalogo.js).
  - Identidade intocada: foto bg-zambria.jpg, preto #0a0a0a,
    vermelho #ff3333. Tipografia: Cinzel + Spectral + IBM Plex Mono.

Fonte única da estrutura:
  - Catálogo (categorias > séries > capítulos) mora em catalogo.js.
  - Texto de cada capítulo mora no <main class="conteudo"> de posts/*.html
    e é preservado byte a byte (única exceção documentada abaixo).
    Trilha, topo e rodapé vivem FORA do <main>.
  - IDs e variáveis JS só em ASCII.

Uso:  python3 gerar_site.py        # regenera tudo
      node validate-site.js        # confere antes de publicar

Correção pontual aplicada ao texto (2026-12-25): em
capitulo-6-anomalia-do-atlantico-sul.html o exemplo de link dentro de <code>
renderizava "posts&#x2F;capitulo-6-...html" literal; a entidade escapada
volta a ser "/" para o exemplo aparecer como foi escrito.
"""

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSTS_DIR = ROOT / "posts"
ARQUIVOS_DIR = ROOT / "arquivos"
SERIES_DIR = ROOT / "series"
SITE_URL = "https://zambria.github.io"
GTAG_ID = "G-315ZM96F45"
ADSENSE_CLIENT = "ca-pub-4937131805632227"
FRASE = ("Curiosidades, ciências, arqueologia antiga, OVNIs, sobrenatural "
         "e mistérios. Um olhar sério sobre o que não se explica.")

# Séries com 6 capítulos são tratadas como concluídas; as demais, em andamento
# (sinalização discreta, sem promessa de continuação).
CAPITULOS_SERIE_COMPLETA = 6


def carregar_catalogo():
    texto = (ROOT / "catalogo.js").read_text(encoding="utf-8")
    m = re.search(r"window\.ZAMBRIA_CATALOGO\s*=\s*(\[.*?\]);\s*(?:window\.ZAMBRIA_BUSCA|\s*$)",
                  texto, re.S)
    if not m:
        raise SystemExit("catalogo.js sem ZAMBRIA_CATALOGO legível")
    return json.loads(m.group(1))


def status_serie(serie):
    return "concluida" if len(serie["capitulos"]) >= CAPITULOS_SERIE_COMPLETA else "em-andamento"


def rotulo_status(serie):
    return "concluída" if serie["status"] == "concluida" else "em andamento"


def plural(n, singular, plural_):
    return f"{n} {singular if n == 1 else plural_}"


def dois(n):
    return f"{n:02d}"


def texto_limpo(fragmento_html):
    sem_tags = re.sub(r"<[^>]+>", " ", fragmento_html)
    return re.sub(r"\s+", " ", html.unescape(sem_tags)).strip()


def descricao_do_capitulo(main_html, titulo):
    paragrafos = re.findall(
        r'<div class="cap-paragrafo">(.*?)</div>|<p[^>]*>(.*?)</p>', main_html, re.S
    )
    for a, b in paragrafos:
        texto = texto_limpo(a or b)
        if texto.startswith("▸"):
            continue
        if len(texto) >= 80:
            if len(texto) > 155:
                texto = texto[:155].rsplit(" ", 1)[0].rstrip(",;:") + "…"
            return texto
    return titulo


def ler_capitulo(arquivo):
    """Extrai título, subtítulo, descrição, tempo e o <main> intacto."""
    original = (POSTS_DIR / arquivo).read_text(encoding="utf-8")
    titulo = html.unescape(
        re.search(r"<title>(.*?)</title>", original, re.S).group(1).strip()
    )
    main_html = re.search(r'<main class="conteudo">.*?</main>', original, re.S).group(0)
    # Correção documentada no topo deste arquivo.
    main_html = main_html.replace("posts&amp;#x2F;", "posts/")
    h1 = re.search(r"<h1>(.*?)</h1>", main_html, re.S)
    subtitulo = None
    if h1:
        resto = main_html[h1.end():]
        h2 = re.match(r"\s*<h2>(.*?)</h2>", resto, re.S)
        if h2:
            subtitulo = texto_limpo(h2.group(1))
    palavras = len(texto_limpo(main_html).split())
    minutos = max(1, round(palavras / 200))
    primeiro = re.search(r'<div class="cap-paragrafo">(.*?)</div>', main_html, re.S)
    com_meta = bool(primeiro and texto_limpo(primeiro.group(1)).startswith("▸"))
    return {
        "arquivo": arquivo,
        "titulo": titulo,
        "subtitulo": subtitulo,
        "descricao": descricao_do_capitulo(main_html, titulo),
        "minutos": minutos,
        "com_meta": com_meta,
        "main": main_html,
    }


def head(titulo, descricao, url, prefixo, tipo="article"):
    titulo_e = html.escape(titulo, quote=True)
    descricao_e = html.escape(descricao, quote=True)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id={GTAG_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GTAG_ID}');
</script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{titulo_e}</title>
  <meta name="description" content="{descricao_e}">
  <meta property="og:type" content="{tipo}">
  <meta property="og:site_name" content="ZAMBRIA — O Insólito Presente">
  <meta property="og:title" content="{titulo_e}">
  <meta property="og:description" content="{descricao_e}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE_URL}/bg-zambria.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=IBM+Plex+Mono:wght@400;500&family=Spectral:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefixo}style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>
</head>
"""


def topo(prefixo):
    return f"""<header class="topo">
  <a class="topo-marca" href="{prefixo}index.html">
    <span class="marca-nome">ZAMBRIA</span>
    <span class="marca-sub">O Insólito Presente</span>
  </a>
  <nav class="topo-nav" aria-label="Navegação principal">
    <a href="{prefixo}index.html#arquivos">Arquivos</a>
    <a href="{prefixo}index.html#concluidos">Concluídos</a>
    <button type="button" data-abrir-arquivo="busca">Buscar</button>
    <button type="button" class="btn-arquivo" data-abrir-arquivo="arquivo">O Arquivo</button>
  </nav>
</header>"""


def rodape(prefixo, total_capitulos, total_series, total_categorias):
    return f"""<footer class="site-footer">
  <p class="footer-nome">ZAMBRIA</p>
  <p class="footer-sub">O Insólito Presente</p>
  <p class="footer-frase">Um olhar sério sobre o que não se explica.</p>
  <nav class="footer-links" aria-label="Links do rodapé">
    <a href="{prefixo}index.html#arquivos">Arquivos</a>
    <a href="{prefixo}index.html#concluidos">Dossiês concluídos</a>
    <a href="{prefixo}privacidade.html">Política de Privacidade</a>
  </nav>
  <p class="footer-meta">{total_capitulos} capítulos · {total_series} séries · {total_categorias} arquivos</p>
</footer>"""


def pagina(titulo, descricao, url, prefixo, corpo, totais, tipo="article", progresso=False):
    barra = '<div id="progresso-leitura" aria-hidden="true"></div>\n' if progresso else ""
    return (
        head(titulo, descricao, url, prefixo, tipo)
        + f"""<body data-prefixo="{prefixo}">
{barra}{topo(prefixo)}
{corpo}
{rodape(prefixo, *totais)}
<script src="{prefixo}catalogo.js"></script>
<script src="{prefixo}site.js"></script>
</body>
</html>
"""
    )


def selo(serie):
    return f'<span class="selo selo-{serie["status"]}">{rotulo_status(serie)}</span>'


def cartao_dossie(categoria, serie, numero, capitulos_info, prefixo=""):
    primeiro = capitulos_info[serie["capitulos"][0]]
    n = len(serie["capitulos"])
    minutos = sum(capitulos_info[a]["minutos"] for a in serie["capitulos"])
    return f"""      <a class="dossie revelar" href="{prefixo}series/{serie["slug"]}.html">
        <span class="dossie-topo"><span class="dossie-num">Dossiê nº {dois(numero)}</span>{selo(serie)}</span>
        <span class="dossie-titulo">{html.escape(serie["titulo"].removeprefix("Série "))}</span>
        <span class="dossie-categoria">{html.escape(categoria["titulo"])}</span>
        <span class="dossie-descricao">{html.escape(primeiro["descricao"])}</span>
        <span class="dossie-rodape"><span>{plural(n, "capítulo", "capítulos")} · ≈ {minutos} min</span><span class="dossie-abrir">Abrir dossiê →</span></span>
      </a>"""


def corpo_index(catalogo, capitulos_info, numeros_serie):
    total_series = sum(len(c["series"]) for c in catalogo)
    total_capitulos = sum(len(s["capitulos"]) for c in catalogo for s in c["series"])
    concluidas = [(c, s) for c in catalogo for s in c["series"] if s["status"] == "concluida"]
    andamento = [(c, s) for c in catalogo for s in c["series"] if s["status"] != "concluida"]

    partes = [f"""<section class="hero">
  <p class="hero-rotulo">Arquivo pessoal de <b>terror e mistérios</b></p>
  <h1>ZAMBRIA</h1>
  <div class="hero-linha" aria-hidden="true"></div>
  <p class="hero-subtitulo">O Insólito Presente</p>
  <p class="hero-frase">{FRASE}</p>
  <p class="hero-meta"><b>{total_capitulos}</b> capítulos · <b>{total_series}</b> séries · <b>{len(catalogo)}</b> arquivos</p>
  <a class="hero-rolar" href="#arquivos">Abrir o arquivo</a>
</section>
<div class="pagina">"""]

    # Portas dos arquivos
    partes.append("""<section class="secao" id="arquivos">
  <div class="secao-cabecalho revelar">
    <p class="secao-rotulo">Primeira camada</p>
    <h2 class="secao-titulo">Os Arquivos</h2>
    <p class="secao-descricao">Nove gavetas. Cada uma guarda os casos que ninguém conseguiu fechar — escolha uma porta.</p>
  </div>
  <div class="grade-arquivos">""")
    for i, categoria in enumerate(catalogo, 1):
        caps = sum(len(s["capitulos"]) for s in categoria["series"])
        partes.append(f"""    <a class="porta-arquivo revelar" href="arquivos/{categoria["slug"]}.html">
      <span class="porta-num">Arquivo {dois(i)} / {dois(len(catalogo))}</span>
      <span class="porta-nome">{html.escape(categoria["titulo"])}</span>
      <span class="porta-meta"><span>{plural(len(categoria["series"]), "série", "séries")} · {plural(caps, "capítulo", "capítulos")}</span><span class="porta-seta" aria-hidden="true">→</span></span>
    </a>""")
    partes.append("  </div>\n</section>")

    # Dossiês concluídos
    partes.append("""<section class="secao" id="concluidos">
  <div class="secao-cabecalho revelar">
    <p class="secao-rotulo">Leitura completa</p>
    <h2 class="secao-titulo">Dossiês Concluídos</h2>
    <p class="secao-descricao">Histórias fechadas, do primeiro registro à última página. Comece por aqui se quer o caso inteiro.</p>
  </div>
  <div class="grade-dossies">""")
    for categoria, serie in concluidas:
        partes.append(cartao_dossie(categoria, serie, numeros_serie[serie["slug"]], capitulos_info))
    partes.append("  </div>\n</section>")

    # Em andamento: lista enxuta agrupada, sem despejar capítulos
    partes.append("""<section class="secao" id="andamento">
  <div class="secao-cabecalho revelar">
    <p class="secao-rotulo">Casos abertos</p>
    <h2 class="secao-titulo">Em Andamento</h2>
    <p class="secao-descricao">Dossiês ainda recebendo páginas. O arquivo cresce sem avisar.</p>
  </div>
  <div class="lista-andamento">""")
    for categoria in catalogo:
        abertas = [s for s in categoria["series"] if s["status"] != "concluida"]
        if not abertas:
            continue
        partes.append(f'    <div class="andamento-grupo revelar">\n      <h3>{html.escape(categoria["titulo"])}</h3>')
        for serie in abertas:
            n = len(serie["capitulos"])
            partes.append(
                f'      <a class="andamento-item" href="series/{serie["slug"]}.html">'
                f'<span class="andamento-titulo">{html.escape(serie["titulo"].removeprefix("Série "))}</span>'
                f'<span class="andamento-meta">{plural(n, "capítulo", "capítulos")}</span></a>'
            )
        partes.append("    </div>")
    partes.append("  </div>\n</section>\n</div>")
    return "\n".join(partes)


def corpo_categoria(catalogo, indice, capitulos_info, numeros_serie):
    categoria = catalogo[indice]
    caps = sum(len(s["capitulos"]) for s in categoria["series"])
    partes = [f"""<div class="pagina">
  <section class="capa">
    <nav class="trilha" aria-label="Trilha"><a href="../index.html">Início</a><span class="trilha-sep">/</span><a href="../index.html#arquivos">Arquivos</a><span class="trilha-sep">/</span><span>{html.escape(categoria["titulo"])}</span></nav>
    <p class="capa-num">Arquivo {dois(indice + 1)} de {dois(len(catalogo))}</p>
    <h1>{html.escape(categoria["titulo"])}</h1>
    <div class="capa-meta"><span>{plural(len(categoria["series"]), "série", "séries")}</span><span>{plural(caps, "capítulo", "capítulos")}</span></div>
  </section>
  <section class="secao" style="padding-top:1rem">
    <div class="grade-dossies">"""]
    # Concluídas primeiro dentro do arquivo
    ordenadas = sorted(categoria["series"], key=lambda s: s["status"] != "concluida")
    for serie in ordenadas:
        partes.append(cartao_dossie(categoria, serie, numeros_serie[serie["slug"]],
                                     capitulos_info, prefixo="../"))
    partes.append("    </div>\n  </section>\n</div>")
    return "\n".join(partes)


def corpo_serie(categoria, serie, numero, capitulos_info):
    n = len(serie["capitulos"])
    minutos = sum(capitulos_info[a]["minutos"] for a in serie["capitulos"])
    primeiro = capitulos_info[serie["capitulos"][0]]
    nome = serie["titulo"].removeprefix("Série ")
    partes = [f"""<div class="pagina">
  <section class="capa">
    <nav class="trilha" aria-label="Trilha"><a href="../index.html">Início</a><span class="trilha-sep">/</span><a href="../arquivos/{categoria["slug"]}.html">{html.escape(categoria["titulo"])}</a><span class="trilha-sep">/</span><span>{html.escape(nome)}</span></nav>
    <p class="capa-num">Dossiê nº {dois(numero)} · {html.escape(categoria["titulo"])}</p>
    <h1>{html.escape(nome)}</h1>
    <p class="capa-descricao">{html.escape(primeiro["descricao"])}</p>
    <div class="capa-meta">{selo(serie)}<span>{plural(n, "capítulo", "capítulos")}</span><span>≈ {minutos} min de leitura</span></div>
    <a class="btn-comecar" href="../posts/{serie["capitulos"][0]}">Começar pelo capítulo 1</a>
  </section>
  <ol class="lista-capitulos">"""]
    for i, arquivo in enumerate(serie["capitulos"], 1):
        info = capitulos_info[arquivo]
        titulo_cap = info["subtitulo"] or f"Capítulo {i}"
        partes.append(f"""    <li><a class="capitulo-item revelar" href="../posts/{arquivo}">
      <span class="capitulo-num">{dois(i)}</span>
      <span class="capitulo-info"><span class="capitulo-rotulo">Capítulo {i} de {n}</span><span class="capitulo-titulo">{html.escape(titulo_cap)}</span></span>
      <span class="capitulo-tempo">≈ {info["minutos"]} min</span>
    </a></li>""")
    partes.append("  </ol>\n</div>")
    return "\n".join(partes)


def corpo_capitulo(categoria, serie, indice, info):
    n = len(serie["capitulos"])
    nome = serie["titulo"].removeprefix("Série ")
    classe = "leitura com-meta" if info["com_meta"] else "leitura"
    return f"""<div class="{classe}">
  <nav class="trilha" aria-label="Trilha"><a href="../index.html">Início</a><span class="trilha-sep">/</span><a href="../arquivos/{categoria["slug"]}.html">{html.escape(categoria["titulo"])}</a><span class="trilha-sep">/</span><a href="../series/{serie["slug"]}.html">{html.escape(nome)}</a><span class="trilha-sep">/</span><span>Capítulo {indice} de {n}</span></nav>
{info["main"]}
</div>"""


def gravar_catalogo(catalogo, busca):
    corpo = json.dumps(catalogo, ensure_ascii=False, indent=2)
    corpo_busca = json.dumps(busca, ensure_ascii=False, indent=2)
    (ROOT / "catalogo.js").write_text(
        "// Catálogo do site: categorias > séries > capítulos.\n"
        "// Gerado por gerar_site.py — para adicionar capítulo/série, edite\n"
        "// ZAMBRIA_CATALOGO aqui e rode: python3 gerar_site.py\n"
        "// ZAMBRIA_BUSCA é regenerado pelo gerador (não edite à mão).\n"
        f"window.ZAMBRIA_CATALOGO = {corpo};\n"
        f"window.ZAMBRIA_BUSCA = {corpo_busca};\n",
        encoding="utf-8",
    )


def gerar():
    catalogo = carregar_catalogo()
    for categoria in catalogo:
        for serie in categoria["series"]:
            serie["status"] = status_serie(serie)

    capitulos_info = {}
    numeros_serie = {}
    busca = []
    numero = 0
    for categoria in catalogo:
        busca.append({
            "titulo": categoria["titulo"],
            "detalhe": "Arquivo",
            "url": f"arquivos/{categoria['slug']}.html",
        })
        for serie in categoria["series"]:
            numero += 1
            numeros_serie[serie["slug"]] = numero
            nome = serie["titulo"].removeprefix("Série ")
            busca.append({
                "titulo": nome,
                "detalhe": f"{categoria['titulo']} · {rotulo_status(serie)}",
                "url": f"series/{serie['slug']}.html",
            })
            for i, arquivo in enumerate(serie["capitulos"], 1):
                info = ler_capitulo(arquivo)
                capitulos_info[arquivo] = info
                busca.append({
                    "titulo": f"{nome} — Capítulo {i}" + (f": {info['subtitulo']}" if info["subtitulo"] else ""),
                    "detalhe": categoria["titulo"],
                    "url": f"posts/{arquivo}",
                })
    gravar_catalogo(catalogo, busca)

    total_series = sum(len(c["series"]) for c in catalogo)
    total_capitulos = len(capitulos_info)
    totais = (total_capitulos, total_series, len(catalogo))
    print(f"Catálogo: {len(catalogo)} categorias, {total_series} séries, {total_capitulos} capítulos")

    # Home
    (ROOT / "index.html").write_text(
        pagina("ZAMBRIA - O Insólito Presente", FRASE, SITE_URL + "/", "",
               corpo_index(catalogo, capitulos_info, numeros_serie), totais,
               tipo="website"),
        encoding="utf-8",
    )

    # Páginas de arquivo e de série: 100% geradas, limpa antes de regerar
    for pasta in (ARQUIVOS_DIR, SERIES_DIR):
        pasta.mkdir(exist_ok=True)
        for antigo in pasta.glob("*.html"):
            antigo.unlink()

    for i, categoria in enumerate(catalogo):
        caps = sum(len(s["capitulos"]) for s in categoria["series"])
        (ARQUIVOS_DIR / f"{categoria['slug']}.html").write_text(
            pagina(
                f"{categoria['titulo']} — Arquivo {dois(i + 1)} — ZAMBRIA",
                f"{categoria['titulo']}: {plural(len(categoria['series']), 'série', 'séries')} "
                f"e {plural(caps, 'capítulo', 'capítulos')} no arquivo do Insólito Presente.",
                f"{SITE_URL}/arquivos/{categoria['slug']}.html",
                "../",
                corpo_categoria(catalogo, i, capitulos_info, numeros_serie),
                totais, tipo="website",
            ),
            encoding="utf-8",
        )

    for categoria in catalogo:
        for serie in categoria["series"]:
            nome = serie["titulo"].removeprefix("Série ")
            primeiro = capitulos_info[serie["capitulos"][0]]
            (SERIES_DIR / f"{serie['slug']}.html").write_text(
                pagina(
                    f"{nome} — {categoria['titulo']} — ZAMBRIA",
                    primeiro["descricao"],
                    f"{SITE_URL}/series/{serie['slug']}.html",
                    "../",
                    corpo_serie(categoria, serie, numeros_serie[serie["slug"]], capitulos_info),
                    totais, tipo="website",
                ),
                encoding="utf-8",
            )

    # Capítulos: <main> e <title> originais preservados
    gerados = 0
    for categoria in catalogo:
        for serie in categoria["series"]:
            for i, arquivo in enumerate(serie["capitulos"], 1):
                info = capitulos_info[arquivo]
                (POSTS_DIR / arquivo).write_text(
                    pagina(
                        info["titulo"],
                        info["descricao"],
                        f"{SITE_URL}/posts/{arquivo}",
                        "../",
                        corpo_capitulo(categoria, serie, i, info),
                        totais, progresso=True,
                    ),
                    encoding="utf-8",
                )
                gerados += 1
    print(f"Páginas geradas: index.html + {len(catalogo)} arquivos + "
          f"{total_series} séries + {gerados} capítulos")


if __name__ == "__main__":
    gerar()
