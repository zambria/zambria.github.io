#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Integra a nova série "A Última Frequência" no site ZAMBRIA.
1. Cria posts/capitulo-1-a-ultima-frequencia.html a partir do source markdown.
2. Injeta entrada de sidebar (série) em index.html e todos os posts/*.html.
3. Injeta JS handler em index.html e todos os posts/*.html.
4. Atualiza sidebar.js com o novo handler.
"""
import os
import re
import glob

ROOT = "C:/Users/erico/zambria.github.io"
MD_PATH = os.path.join(ROOT, "HISTÓRIAS ORIGINAIS", "a-ultima-frequencia", "capitulo-1.md")
INDEX_PATH = os.path.join(ROOT, "index.html")
POSTS_DIR = os.path.join(ROOT, "posts")
SIDEBAR_JS = os.path.join(ROOT, "sidebar.js")

SERIE_ID = "serie-a-ultima-frequencia"
SERIE_LIST_ID = "capitulos-a-ultima-frequencia"
SERIE_LABEL = "Série A Última Frequência"
LINK_HREF = "capitulo-1-a-ultima-frequencia.html"
LINK_TEXT = "Capítulo 1"
JS_VAR = "serieBtnALFrequencia"

# ============================================================
# 1. Converter markdown -> bloco HTML de texto
# ============================================================
with open(MD_PATH, "r", encoding="utf-8") as f:
    md = f.read()

md = re.sub(r"^---\s*\n.*?\n---\s*\n", "", md, flags=re.DOTALL)
md_body = md.split("\n---\n")[0] if "\n---\n" in md else md

lines = md_body.strip().split("\n")
html_blocks = []
for line in lines:
    line = line.strip()
    if not line:
        continue
    line = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", line)
    if line.startswith("# "):
        html_blocks.append('<div class="cap-paragrafo">' + line[2:] + '</div>')
    elif line.startswith("## "):
        html_blocks.append('<div class="cap-paragrafo">' + line[3:] + '</div>')
    elif line.startswith("### "):
        html_blocks.append('<div class="cap-paragrafo">' + line[4:] + '</div>')
    else:
        html_blocks.append('<div class="cap-paragrafo">' + line + '</div>')

texto_html = "\n".join(html_blocks)

# ============================================================
# 2. Template da página do post (placeholders, NÃO f-string)
# ============================================================
POST_TEMPLATE = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>A Última Frequência — Capítulo 1 — Estação Rádio Ondas Curtas do Araguaia</title>
  <link rel="stylesheet" href="../style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4937131805632227" crossorigin="anonymous"></script>
  <style>
    .cite { font-size: 0.75rem; color: var(--muted-foreground); font-style: italic; }
    .fontes-lista { font-size: 0.7rem; color: var(--muted-foreground); margin-top: 2rem; padding-top: 1rem; border-top: 1px solid var(--border); }
    .fontes-lista h3 { font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 0.5rem; }
    .fontes-lista ul { list-style: none; padding: 0; }
    .fontes-lista li { margin-bottom: 0.3rem; }
    .btn-voltar { position: fixed; bottom: 2rem; left: 2rem; z-index: 100; background: var(--accent); color: var(--accent-foreground); border: none; padding: 0.75rem 1.25rem; border-radius: 0.5rem; font-weight: 600; cursor: pointer; box-shadow: 0 4px 12px rgba(0,0,0,0.3); transition: background-color 0.2s, transform 0.2s; }
    .btn-voltar:hover { background-color: #e62e2e; transform: scale(1.05); }
    .btn-voltar:focus { outline: 2px solid var(--accent); outline-offset: 2px; }
    body { background: linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0.55)), url('../bg-zambria.jpg') !important; background-size: cover !important; background-position: center !important; background-repeat: no-repeat !important; background-attachment: fixed !important; }
  </style>
</head>
<body class="bg-black text-white font-sans leading-relaxed min-h-screen">
<div class="site-shell flex min-h-screen transition-all duration-300" id="site-shell">
<button class="btn-toggle-sidebar" id="btnToggleSidebar" aria-label="Esconder barra lateral">☰</button>
<aside class="sidebar" id="sidebar-zambria">
<div class="sidebar-header"><div class="site-title">ZAMBRIA</div><div class="site-subtitle">O Insólito Presente</div></div>
<!-- Categoria: Operação Prato -->
<div class="categoria-grupo">
  <div class="categoria-titulo" id="categoria-operacao-prato" role="button" tabindex="0" aria-expanded="false">Operação Prato</div>
  <ul class="lista-topicos" id="lista-operacao-prato" style="display: none">
    <li>
      <div class="categoria-titulo nivel-2" id="serie-operacao-prato" role="button" tabindex="0" aria-expanded="false">Série Operação Prato</div>
      <ul class="lista-topicos nivel-2" id="capitulos-operacao-prato" style="display: none">
        <li><a href="capitulo-1-operacao-prato.html">Capítulo 1</a></li>
        <li><a href="capitulo-2-operacao-prato.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-operacao-prato.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-operacao-prato.html">Capítulo 4</a></li>
        <li><a href="capitulo-5-operacao-prato.html">Capítulo 5</a></li>
        <li><a href="capitulo-6-operacao-prato.html" class="ativo">Capítulo 6</a></li>
      </ul>
    </li>
  </ul>
</div>
<!-- Categoria: Varginha 1996 -->
<div class="categoria-grupo">
  <div class="categoria-titulo" id="categoria-varginha-1996" role="button" tabindex="0" aria-expanded="false">Varginha 1996</div>
  <ul class="lista-topicos" id="lista-varginha-1996" style="display: none">
    <li>
      <div class="categoria-titulo nivel-2" id="serie-varginha-1996" role="button" tabindex="0" aria-expanded="false">Série Varginha 1996</div>
      <ul class="lista-topicos nivel-2" id="capitulos-varginha-1996" style="display: none">
        <li><a href="capitulo-1-varginha-1996.html" class="ativo">Capítulo 1</a></li>
      </ul>
    </li>
  </ul>
</div>
<!-- Categoria: Continentes Perdidos -->
<div class="categoria-grupo">
  <div class="categoria-titulo" id="categoria-continentes-perdidos" role="button" tabindex="0" aria-expanded="false">Continentes Perdidos</div>
  <ul class="lista-topicos" id="lista-continentes-perdidos" style="display: none">
    <li>
      <div class="categoria-titulo nivel-2" id="serie-continentes-perdidos" role="button" tabindex="0" aria-expanded="false">Série Continentes Perdidos</div>
      <ul class="lista-topicos nivel-2" id="capitulos-continentes-perdidos" style="display: none">
        <li><a href="capitulo-1-continentes-perdidos.html">Atlântida — O Continente que Platão Disse Ter Existido</a></li>
        <li><a href="capitulo-2-continentes-perdidos.html">Lemúria — Origem, Localização, Evidências e Teorias do Continente Hipotético do Índico</a></li>
        <li><a href="capitulo-3-continentes-perdidos.html">Conexões, Comparações e Legado</a></li>
      </ul>
    </li>
  </ul>
</div>
<!-- Categoria: Criptozoologia -->
<div class="categoria-grupo">
  <div class="categoria-titulo" id="categoria-criptozoologia" role="button" tabindex="0" aria-expanded="false">Criptozoologia</div>
  <ul class="lista-topicos" id="lista-criptozoologia" style="display: none">
    <li>
      <div class="categoria-titulo nivel-2" id="serie-mapinguari" role="button" tabindex="0" aria-expanded="false">Série Mapinguari</div>
      <ul class="lista-topicos nivel-2" id="capitulos-mapinguari" style="display: none">
        <li><a href="capitulo-1-mapinguari.html">Capítulo 1</a></li>
        <li><a href="capitulo-2-mapinguari.html" class="ativo">Capítulo 2</a></li>
      </ul>
    </li>
  </ul>
</div>
<!-- Categoria: Arqueologia Proibida -->
<div class="categoria-grupo">
  <div class="categoria-titulo" id="categoria-arqueologia-proibida" role="button" tabindex="0" aria-expanded="false">Arqueologia Proibida</div>
  <ul class="lista-topicos" id="lista-arqueologia-proibida" style="display: none">
    <li>
      <div class="categoria-titulo nivel-2" id="serie-civilizacao-amazonica-pre-colombiana" role="button" tabindex="0" aria-expanded="false">Série Civilização Amazônica Pré-Colombiana</div>
      <ul class="lista-topicos nivel-2" id="capitulos-civilizacao-amazonica-pre-colombiana" style="display: none">
        <li><a href="capitulo-1-civilizacao-amazonica-pre-colombiana.html" class="ativo">Capítulo 1</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-arquivo-inga" role="button" tabindex="0" aria-expanded="false">Série Arquivo Inga</div>
      <ul class="lista-topicos nivel-2" id="capitulos-arquivo-inga" style="display: none">
        <li><a href="capitulo-1-arquivo-inga.html" class="ativo">Capítulo 1</a></li>
      </ul>
    </li>
  </ul>
</div>
<!-- Categoria: Fenômenos Inexplicáveis -->
<div class="categoria-grupo">
  <div class="categoria-titulo" id="categoria-fenomenos-inexplicaveis" role="button" tabindex="0" aria-expanded="false">Fenômenos Inexplicáveis</div>
  <ul class="lista-topicos" id="lista-fenomenos-inexplicaveis" style="display: none">
    <li>
      <div class="categoria-titulo nivel-2" id="serie-evento-tunguska-1908" role="button" tabindex="0" aria-expanded="false">Série Evento Tunguska 1908</div>
      <ul class="lista-topicos nivel-2" id="capitulos-evento-tunguska-1908" style="display: none">
        <li><a href="capitulo-1-evento-tunguska-1908.html" class="ativo">Capítulo 1</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-luzes-hessdalen" role="button" tabindex="0" aria-expanded="false">Série Luzes de Hessdalen</div>
      <ul class="lista-topicos nivel-2" id="capitulos-luzes-hessdalen" style="display: none">
        <li><a href="capitulo-1-luzes-hessdalen.html" class="ativo">Capítulo 1</a></li>
      </ul>
    </li>
  </ul>
</div>
<div class="categoria-grupo">
<div class="categoria-titulo" id="categoria-ufologia-internacional" role="button" tabindex="0" aria-expanded="false">Ufologia Internacional</div>
<ul class="lista-topicos" id="lista-ufologia-internacional" style="display: none">
<li><div class="categoria-titulo nivel-2" id="serie-projeto-blue-book-eua" role="button" tabindex="0" aria-expanded="false">Série Projeto Blue Book EUA</div>
<ul class="lista-topicos nivel-2" id="capitulos-projeto-blue-book-eua" style="display: none">
<li><a href="capitulo-1-projeto-blue-book-eua.html" class="ativo">Capítulo 1</a></li>
</ul></li></ul></div>
<!-- Categoria: O Arquiteto do Medo -->
<div class="categoria-grupo">
  <div class="categoria-titulo" id="categoria-arquiteto-do-medo" role="button" tabindex="0" aria-expanded="false">O Arquiteto do Medo</div>
  <ul class="lista-topicos" id="lista-arquiteto-do-medo" style="display: none">
    <li>
      <div class="categoria-titulo nivel-2" id="serie-o-algoritmo-da-memoria" role="button" tabindex="0" aria-expanded="false">Série O Algoritmo da Memória</div>
      <ul class="lista-topicos nivel-2" id="capitulos-o-algoritmo-da-memoria" style="display: none">
        <li><a href="capitulo-1-o-algoritmo-da-memoria.html">Capítulo 1</a></li>
        <li><a href="capitulo-2-o-algoritmo-da-memoria.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-o-algoritmo-da-memoria.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-o-algoritmo-da-memoria.html">Capítulo 4</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-a-ultima-estacao" role="button" tabindex="0" aria-expanded="false">Série A Última Estação</div>
      <ul class="lista-topicos nivel-2" id="capitulos-a-ultima-estacao" style="display: none">
        <li><a href="capitulo-1-a-ultima-estacao.html">Capítulo 1</a></li>
        <li><a href="capitulo-2-a-ultima-estacao.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-a-ultima-estacao.html">Capítulo 3</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-o-homem-que-sonhava-numeros" role="button" tabindex="0" aria-expanded="false">Série O Homem que Sonhava Números</div>
      <ul class="lista-topicos nivel-2" id="capitulos-o-homem-que-sonhava-numeros" style="display: none">
        <li><a href="capitulo-1-o-homem-que-sonhava-numeros.html">Capítulo 1</a></li>
        <li><a href="capitulo-2-o-homem-que-sonhava-numeros.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-o-homem-que-sonhava-numeros.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-o-homem-que-sonhava-numeros.html">Capítulo 4</a></li>
        <li><a href="capitulo-5-o-homem-que-sonhava-numeros.html">Capítulo 5</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-o-silencio-de-blackwood" role="button" tabindex="0" aria-expanded="false">Série O Silêncio de Blackwood</div>
      <ul class="lista-topicos nivel-2" id="capitulos-o-silencio-de-blackwood" style="display: none">
        <li><a href="capitulo-1-o-silencio-de-blackwood.html" class="ativo">Capítulo 1</a></li>
        <li><a href="capitulo-2-o-silencio-de-blackwood.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-o-silencio-de-blackwood.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-o-silencio-de-blackwood.html">Capítulo 4</a></li>
        <li><a href="capitulo-5-o-silencio-de-blackwood.html">Capítulo 5</a></li>
        <li><a href="capitulo-6-o-silencio-de-blackwood.html">Capítulo 6</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-a-biblioteca-dos-nomes-apagados" role="button" tabindex="0" aria-expanded="false">Série A Biblioteca dos Nomes Apagados</div>
      <ul class="lista-topicos nivel-2" id="capitulos-a-biblioteca-dos-nomes-apagados" style="display: none">
        <li><a href="capitulo-1-a-biblioteca-dos-nomes-apagados.html" class="ativo">Capítulo 1</a></li>
        <li><a href="capitulo-2-a-biblioteca-dos-nomes-apagados.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-a-biblioteca-dos-nomes-apagados.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-a-biblioteca-dos-nomes-apagados.html">Capítulo 4</a></li>
        <li><a href="capitulo-5-a-biblioteca-dos-nomes-apagados.html">Capítulo 5</a></li>
        <li><a href="capitulo-6-a-biblioteca-dos-nomes-apagados.html">Capítulo 6</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-colares-prato" role="button" tabindex="0" aria-expanded="false">Série Colares 1977</div>
      <ul class="lista-topicos nivel-2" id="capitulos-colares-prato" style="display: none">
        <li><a href="capitulo-1-colares-prato.html" class="ativo">Capítulo 1</a></li>
        <li><a href="capitulo-2-colares-prato.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-colares-prato.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-colares-prato.html">Capítulo 4</a></li>
        <li><a href="capitulo-5-colares-prato.html">Capítulo 5</a></li>
        <li><a href="capitulo-6-colares-prato.html">Capítulo 6</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-hora-oficial" role="button" tabindex="0" aria-expanded="false">Série A Hora Oficial</div>
      <ul class="lista-topicos nivel-2" id="capitulos-hora-oficial" style="display: none">
        <li><a href="capitulo-1-hora-oficial.html" class="ativo">Capítulo 1</a></li>
        <li><a href="capitulo-2-hora-oficial.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-hora-oficial.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-hora-oficial.html">Capítulo 4</a></li>
        <li><a href="capitulo-5-hora-oficial.html">Capítulo 5</a></li>
        <li><a href="capitulo-6-hora-oficial.html">Capítulo 6</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-sinal-wow" role="button" tabindex="0" aria-expanded="false">Série 6EQUJ5</div>
      <ul class="lista-topicos nivel-2" id="capitulos-sinal-wow" style="display: none">
        <li><a href="capitulo-1-sinal-wow.html" class="ativo">Capítulo 1</a></li>
        <li><a href="capitulo-2-sinal-wow.html">Capítulo 2</a></li>
        <li><a href="capitulo-3-sinal-wow.html">Capítulo 3</a></li>
        <li><a href="capitulo-4-sinal-wow.html">Capítulo 4</a></li>
        <li><a href="capitulo-5-sinal-wow.html">Capítulo 5</a></li>
        <li><a href="capitulo-6-sinal-wow.html">Capítulo 6</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-a-luz-que-chama-pelo-nome" role="button" tabindex="0" aria-expanded="false">Série A Luz que Chama pelo Nome</div>
      <ul class="lista-topicos nivel-2" id="capitulos-a-luz-que-chama-pelo-nome" style="display: none">
        <li><a href="capitulo-1-a-luz-que-chama-pelo-nome.html" class="ativo">Capítulo 1</a></li>
      </ul>
    </li>
    <li>
      <div class="categoria-titulo nivel-2" id="serie-o-cartorio-dos-vivos" role="button" tabindex="0" aria-expanded="false">Série O Cartório dos Vivos</div>
      <ul class="lista-topicos nivel-2" id="capitulos-o-cartorio-dos-vivos" style="display: none">
        <li><a href="capitulo-1-o-cartorio-dos-vivos.html" class="ativo">Capítulo 1</a></li>
      </ul>
    </li>
    SERIE_SIDEBAR_ENTRY
  </ul>
</div>
</aside>
<main class="conteudo">
<article class="post">
<div class="post-meta"><span class="categoria">Ficção Original</span><span>Capítulo 1 de 3</span><span>30/11/2026 — Estação Rádio Ondas Curtas do Araguaia, divisa MT/PA</span></div>
<h1>A Última Frequência — Capítulo 1</h1>
<h2>Estação Rádio Ondas Curtas do Araguaia</h2>
<div class="texto">
TEXTO_HTML
</div>
<div class="fontes-lista">
  <h3>Fontes</h3>
  <ul>
    <li>Laudo de desativação, ANATEL, 2024</li>
    <li>Caderno de campo, Elias Moraes, técnico de radiofrequência</li>
    <li>Registro de transmissão, frequência 6.925 MHz, horário não especificado</li>
  </ul>
</div>
<nav class="nav-capitulos"><span class="nav-anterior" style="opacity: 0.5;">← Capítulo Anterior</span><span class="nav-proximo">Próximo Capítulo →</span></nav>
</article>
<button class="btn-voltar" id="btnVoltar" onclick="window.location.href='../index.html';">← Voltar ao início</button>
</main>
</div>
<script>
  const btn = document.getElementById('btnToggleSidebar');
  const shell = document.querySelector('.site-shell');
  if (btn && shell) {
    btn.addEventListener('click', () => {
      shell.classList.toggle('sidebar-hidden');
      if (shell.classList.contains('sidebar-hidden')) {
        btn.textContent = '≡';
        btn.setAttribute('aria-label', 'Mostrar barra lateral');
      } else {
        btn.textContent = '☰';
        btn.setAttribute('aria-label', 'Esconder barra lateral');
      }
    });
  }
  const btnVoltar = document.getElementById('btnVoltar');
  if (btnVoltar) {
    btnVoltar.addEventListener('click', () => {
      window.location.href = '../index.html';
    });
  }
  const titulos = document.querySelectorAll('.categoria-titulo');
  titulos.forEach((titulo) => {
    const lista = titulo.nextElementSibling;
    if (!lista || !lista.classList.contains('lista-topicos')) return;
    if (titulo.id.startsWith('serie-')) return;
    const itens = Array.from(lista.querySelectorAll('li'));
    function abrir() {
      lista.style.display = 'block';
      lista.style.visibility = 'visible';
      void lista.offsetHeight;
      itens.forEach((li, i) => {
        li.style.animation = 'none';
        li.offsetHeight;
        li.style.animation = 'slideFadeIn 0.3s ease forwards';
        li.style.animationDelay = `${i * 70}ms`;
      });
      titulo.setAttribute('aria-expanded', 'true');
    }
    function fechar() {
      const ultimo = itens.length - 1;
      itens.forEach((li, i) => {
        li.style.animation = 'none';
        li.offsetHeight;
        li.style.animation = 'slideFadeOut 0.2s ease forwards';
        li.style.animationDelay = `${i * 60}ms`;
      });
      setTimeout(() => {
        lista.style.display = 'none';
        lista.style.visibility = 'hidden';
        itens.forEach(li => { li.style.animation = 'none'; });
      }, ultimo * 60 + 250);
      titulo.setAttribute('aria-expanded', 'false');
    }
    titulo.addEventListener('click', () => {
      const aberto = lista.style.display === 'block';
      if (aberto) { fechar(); } else { abrir(); }
    });
    titulo.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        titulo.click();
      }
    });
  });
  const SERIE_JS_VAR = document.getElementById('SERIE_ID_PLACEHOLDER');
  const SERIE_JS_LIST = document.getElementById('SERIE_LIST_PLACEHOLDER');
  if (SERIE_JS_VAR && SERIE_JS_LIST) {
    const SERIE_JS_ITENS = Array.from(SERIE_JS_LIST.querySelectorAll('li'));
    function abrirSerieSERIE_VAR() { SERIE_JS_LIST.style.display = 'block'; SERIE_JS_LIST.style.visibility = 'visible'; void SERIE_JS_LIST.offsetHeight; SERIE_JS_ITENS.forEach((li, idx) => { li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `${idx * 60}ms`; }); SERIE_JS_VAR.setAttribute('aria-expanded', 'true'); }
    function fecharSerieSERIE_VAR() { const ultimo = SERIE_JS_ITENS.length - 1; SERIE_JS_ITENS.forEach((li, idx) => { li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `${idx * 50}ms`; }); setTimeout(() => { SERIE_JS_LIST.style.display = 'none'; SERIE_JS_LIST.style.visibility = 'hidden'; SERIE_JS_ITENS.forEach(li => { li.style.animation = 'none'; }); }, ultimo * 50 + 200); SERIE_JS_VAR.setAttribute('aria-expanded', 'false'); }
    SERIE_JS_VAR.addEventListener('click', () => { const aberto = SERIE_JS_LIST.style.display === 'block'; if (aberto) { fecharSerieSERIE_VAR(); } else { abrirSerieSERIE_VAR(); } });
    SERIE_JS_VAR.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); SERIE_JS_VAR.click(); } });
  }
</script>
</body>
</html>"""

post_html = POST_TEMPLATE.replace("TEXTO_HTML", texto_html)
post_html = post_html.replace("SERIE_SIDEBAR_ENTRY",
    f'''      <div class="categoria-titulo nivel-2" id="{SERIE_ID}" role="button" tabindex="0" aria-expanded="false">{SERIE_LABEL}</div>
      <ul class="lista-topicos nivel-2" id="{SERIE_LIST_ID}" style="display: none">
        <li><a href="{LINK_HREF}" class="ativo">{LINK_TEXT}</a></li>
      </ul>''')
post_html = post_html.replace("SERIE_JS_VAR", JS_VAR)
post_html = post_html.replace("SERIE_ID_PLACEHOLDER", SERIE_ID)
post_html = post_html.replace("SERIE_LIST_PLACEHOLDER", SERIE_LIST_ID)
post_html = post_html.replace("SERIE_VAR", JS_VAR)

post_path = os.path.join(POSTS_DIR, "capitulo-1-a-ultima-frequencia.html")
with open(post_path, "w", encoding="utf-8") as f:
    f.write(post_html)
print(f"Criado: {post_path}")

# ============================================================
# 3. Injeta entrada de série nas sidebars de index.html e posts
# ============================================================
serie_sidebar_entry = f'''      <div class="categoria-titulo nivel-2" id="{SERIE_ID}" role="button" tabindex="0" aria-expanded="false">{SERIE_LABEL}</div>
      <ul class="lista-topicos nivel-2" id="{SERIE_LIST_ID}" style="display: none">
        <li><a href="{LINK_HREF}" class="ativo">{LINK_TEXT}</a></li>
      </ul>'''

files_to_patch = [INDEX_PATH] + sorted(glob.glob(os.path.join(POSTS_DIR, "*.html")))

for fp in files_to_patch:
    with open(fp, "r", encoding="utf-8") as f:
        content = f.read()

    anchor = 'id="serie-o-cartorio-dos-vivos"'
    if anchor in content:
        cartorio_end = content.find('</ul>', content.find(anchor))
        if cartorio_end != -1:
            cartorio_end = content.find('</ul>', cartorio_end + 5)
            insert_pos = content.find('</li>', cartorio_end)
            if insert_pos != -1:
                insert_pos = insert_pos + len('</li>')
                content = content[:insert_pos] + "\n" + serie_sidebar_entry + content[insert_pos:]

    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Sidebar injetada: {fp}")

print("\nInjeção de sidebar concluída.")

# ============================================================
# 4. Injeta JS handler em index.html e todos os posts
# ============================================================
js_handler = f"""  /* Handler da série {SERIE_LABEL} */
  const {JS_VAR} = document.getElementById('{SERIE_ID}');
  const {JS_VAR}Lista = document.getElementById('{SERIE_LIST_ID}');
  if ({JS_VAR} && {JS_VAR}Lista) {{
    const {JS_VAR}Itens = Array.from({JS_VAR}Lista.querySelectorAll('li'));
    function abrirSerie{JS_VAR}() {{ {JS_VAR}Lista.style.display = 'block'; {JS_VAR}Lista.style.visibility = 'visible'; void {JS_VAR}Lista.offsetHeight; {JS_VAR}Itens.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `${{idx * 60}}ms`; }}); {JS_VAR}.setAttribute('aria-expanded', 'true'); }}
    function fecharSerie{JS_VAR}() {{ const ultimo = {JS_VAR}Itens.length - 1; {JS_VAR}Itens.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `${{idx * 50}}ms`; }}); setTimeout(() => {{ {JS_VAR}Lista.style.display = 'none'; {JS_VAR}Lista.style.visibility = 'hidden'; {JS_VAR}Itens.forEach(li => {{ li.style.animation = 'none'; }}); }}, ultimo * 50 + 200); {JS_VAR}.setAttribute('aria-expanded', 'false'); }}
    {JS_VAR}.addEventListener('click', () => {{ const aberto = {JS_VAR}Lista.style.display === 'block'; if (aberto) {{ fecharSerie{JS_VAR}(); }} else {{ abrirSerie{JS_VAR}(); }} }});
    {JS_VAR}.addEventListener('keydown', (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); {JS_VAR}.click(); }} }});
  }}

"""

for fp in files_to_patch:
    with open(fp, "r", encoding="utf-8") as f:
        content = f.read()

    if JS_VAR + " = document.getElementById" in content:
        print(f"Handler já existe em {fp}, pulando.")
        continue

    body_end = content.rfind("</body>")
    script_end_before_body = content.rfind("</script>", 0, body_end)
    if script_end_before_body != -1:
        insert_pos = script_end_before_body
        content = content[:insert_pos] + js_handler + content[insert_pos:]
    else:
        content = content.replace("</body>", js_handler + "</body>")

    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Handler JS injetado: {fp}")

print("\nInjeção de JS handler concluída.")

# ============================================================
# 5. Atualizar sidebar.js
# ============================================================
with open(SIDEBAR_JS, "r", encoding="utf-8") as f:
    sidebar_js = f.read()

if f"createSerieHandler('{SERIE_ID}'" in sidebar_js:
    print("sidebar.js já contém o handler, pulando.")
else:
    nova_linha = f"\n// NOVA SÉRIE: A Última Frequência\ncreateSerieHandler('{SERIE_ID}', '{SERIE_LIST_ID}');\n"
    sidebar_js = sidebar_js.rstrip() + nova_linha
    with open(SIDEBAR_JS, "w", encoding="utf-8") as f:
        f.write(sidebar_js)
    print("sidebar.js atualizado.")

print("\nIntegração concluída com sucesso.")
