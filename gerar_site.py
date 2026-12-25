#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador do site O Insólito Presente (ZAMBRIA).

Fonte única da estrutura (substitui o rebuild_all.py, preservado em tools/):
  - O catálogo (categorias > séries > capítulos) mora em catalogo.js.
    Na primeira execução ele é extraído da sidebar antiga do index.html;
    depois disso, catalogo.js é a fonte e este script só o regrava.
  - O texto de cada capítulo mora no <main class="conteudo"> de posts/*.html
    e é preservado byte a byte (única exceção documentada abaixo).
  - Sidebar e comportamento moram em site.js (arquivo único, sem duplicação
    nas 127 páginas). Abas sempre recolhidas ao abrir; IDs só em ASCII.
  - Identidade preservada: foto de fundo bg-zambria.jpg, preto #0a0a0a,
    vermelho #ff3333 (style.css).

Uso:  python3 gerar_site.py        # regenera catalogo.js, index.html e posts/
      node validate-site.js        # confere o resultado antes de publicar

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
SITE_URL = "https://zambria.github.io"
GTAG_ID = "G-315ZM96F45"
ADSENSE_CLIENT = "ca-pub-4937131805632227"

# Séries com 6 capítulos são tratadas como concluídas; as demais, em andamento
# (sinalização discreta, sem promessa de continuação).
CAPITULOS_SERIE_COMPLETA = 6


def slugify(texto):
    mapa = str.maketrans("áàâãéèêíïóôõöúçñ", "aaaaeeeiiooooucn")
    s = texto.lower().translate(mapa)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def extrair_catalogo_da_sidebar_antiga():
    """Primeira execução: lê categorias/séries/capítulos da sidebar do index."""
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    aside = re.search(r"<aside.*?</aside>", index, re.S).group(0)
    catalogo = []
    categoria = None
    serie = None
    padrao = re.compile(
        r'id="(categoria|serie)-([^"]+)"[^>]*>([^<]+)</div>|href="posts/([^"]+)"'
    )
    for m in padrao.finditer(aside):
        if m.group(1) == "categoria":
            categoria = {"slug": m.group(2), "titulo": m.group(3).strip(), "series": []}
            catalogo.append(categoria)
        elif m.group(1) == "serie":
            serie = {"slug": m.group(2), "titulo": m.group(3).strip(), "capitulos": []}
            categoria["series"].append(serie)
        else:
            serie["capitulos"].append(m.group(4))
    return catalogo


def carregar_catalogo():
    arquivo = ROOT / "catalogo.js"
    if arquivo.exists():
        texto = arquivo.read_text(encoding="utf-8")
        m = re.search(r"window\.ZAMBRIA_CATALOGO\s*=\s*(\[.*\]);?\s*$", texto, re.S)
        if m:
            return json.loads(m.group(1))
    return extrair_catalogo_da_sidebar_antiga()


def status_serie(serie):
    return "concluida" if len(serie["capitulos"]) >= CAPITULOS_SERIE_COMPLETA else "em-andamento"


def gravar_catalogo(catalogo):
    for categoria in catalogo:
        for serie in categoria["series"]:
            serie["status"] = status_serie(serie)
    corpo = json.dumps(catalogo, ensure_ascii=False, indent=2)
    (ROOT / "catalogo.js").write_text(
        "// Catálogo do site: categorias > séries > capítulos.\n"
        "// Gerado por gerar_site.py — para adicionar capítulo/série, edite aqui\n"
        "// (ou a sidebar antiga) e rode: python3 gerar_site.py\n"
        f"window.ZAMBRIA_CATALOGO = {corpo};\n",
        encoding="utf-8",
    )


def texto_limpo(fragmento_html):
    sem_tags = re.sub(r"<[^>]+>", " ", fragmento_html)
    return re.sub(r"\s+", " ", html.unescape(sem_tags)).strip()


def descricao_do_capitulo(main_html, titulo):
    paragrafos = re.findall(
        r'<div class="cap-paragrafo">(.*?)</div>|<p[^>]*>(.*?)</p>', main_html, re.S
    )
    for a, b in paragrafos:
        texto = texto_limpo(a or b)
        if len(texto) >= 80:
            if len(texto) > 155:
                texto = texto[:155].rsplit(" ", 1)[0].rstrip(",;:") + "…"
            return texto
    return titulo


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
  <link rel="stylesheet" href="{prefixo}style.css">
  <style>
    body {{ background: linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0.55)), url('{prefixo}bg-zambria.jpg') !important; background-color: #0a0a0a !important; background-size: cover !important; background-position: center !important; background-repeat: no-repeat !important; background-attachment: scroll !important; }}
  </style>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>
</head>
"""


def pagina(titulo, descricao, url, prefixo, main_html, tipo="article"):
    return (
        head(titulo, descricao, url, prefixo, tipo)
        + f"""<body class="bg-black text-white font-sans leading-relaxed min-h-screen">
<div class="site-shell flex min-h-screen transition-all duration-300" id="site-shell">
<button class="btn-toggle-sidebar" id="btnToggleSidebar" aria-label="Esconder barra lateral">☰</button>
<aside class="sidebar" id="sidebar-zambria" data-prefixo="{prefixo}">
<noscript><div class="sidebar-header"><div class="site-title">ZAMBRIA</div><div class="site-subtitle">O Insólito Presente</div></div><p><a href="{prefixo}index.html">Ver todas as séries e capítulos</a></p></noscript>
</aside>
{main_html}
</div>
<footer class="site-footer">
  <p>ZAMBRIA — O Insólito Presente · <a href="{prefixo}privacidade.html">Política de Privacidade</a></p>
</footer>
<script src="{prefixo}catalogo.js"></script>
<script src="{prefixo}site.js"></script>
</body>
</html>
"""
    )


def main_index(catalogo):
    partes = [
        '<main class="conteudo">',
        '  <section class="hero">',
        "    <h1>ZAMBRIA</h1>",
        "    <p>O Insólito Presente</p>",
        "    <p>Curiosidades, ciências, arqueologia antiga, OVNIs, sobrenatural e mistérios. Um olhar sério sobre o que não se explica.</p>",
        "  </section>",
        '  <section class="catalogo">',
    ]
    for categoria in catalogo:
        partes.append(f'    <h2 class="catalogo-categoria">{html.escape(categoria["titulo"])}</h2>')
        for serie in categoria["series"]:
            rotulo = "concluída" if serie["status"] == "concluida" else "em andamento"
            n = len(serie["capitulos"])
            partes.append('    <div class="catalogo-serie">')
            partes.append(
                f'      <h3>{html.escape(serie["titulo"])} '
                f'<span class="serie-status serie-status-{serie["status"]}">{rotulo} · {n} capítulo{"s" if n != 1 else ""}</span></h3>'
            )
            partes.append('      <ul class="catalogo-capitulos">')
            for i, arquivo in enumerate(serie["capitulos"], 1):
                partes.append(
                    f'        <li><a href="posts/{arquivo}">Capítulo {i}</a></li>'
                )
            partes.append("      </ul>")
            partes.append("    </div>")
    partes.append("  </section>")
    partes.append("</main>")
    return "\n".join(partes)


def gerar():
    catalogo = carregar_catalogo()
    gravar_catalogo(catalogo)

    total_series = sum(len(c["series"]) for c in catalogo)
    total_capitulos = sum(len(s["capitulos"]) for c in catalogo for s in c["series"])
    print(f"Catálogo: {len(catalogo)} categorias, {total_series} séries, {total_capitulos} capítulos")

    # Index
    (ROOT / "index.html").write_text(
        pagina(
            "ZAMBRIA - O Insólito Presente",
            "Curiosidades, ciências, arqueologia antiga, OVNIs, sobrenatural e mistérios. Um olhar sério sobre o que não se explica.",
            SITE_URL + "/",
            "",
            main_index(catalogo),
            tipo="website",
        ),
        encoding="utf-8",
    )

    # Capítulos: preserva <main> e <title> originais
    gerados = 0
    for categoria in catalogo:
        for serie in categoria["series"]:
            for arquivo in serie["capitulos"]:
                caminho = POSTS_DIR / arquivo
                original = caminho.read_text(encoding="utf-8")
                titulo = html.unescape(
                    re.search(r"<title>(.*?)</title>", original, re.S).group(1).strip()
                )
                main_html = re.search(
                    r'<main class="conteudo">.*?</main>', original, re.S
                ).group(0)
                # Correção documentada no topo deste arquivo.
                main_html = main_html.replace("posts&amp;#x2F;", "posts/")
                descricao = descricao_do_capitulo(main_html, titulo)
                caminho.write_text(
                    pagina(
                        titulo,
                        descricao,
                        f"{SITE_URL}/posts/{arquivo}",
                        "../",
                        main_html,
                    ),
                    encoding="utf-8",
                )
                gerados += 1
    print(f"Páginas geradas: index.html + {gerados} capítulos")


if __name__ == "__main__":
    gerar()
