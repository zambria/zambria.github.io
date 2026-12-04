#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rebuild all chapter HTML files with correct sidebar IDs and handlers.
Uses validator_slug for series button IDs to match validator expectations.
"""

import re
from pathlib import Path

ROOT = Path(r"C:/Users/erico/zambria.github.io")
POSTS_DIR = ROOT / "posts"
HISTORIAS_DIR = ROOT / "HISTÓRIAS ORIGINAIS"
INDEX_HTML = ROOT / "index.html"

# Series configuration with validator_slug (what validator expects from filename)
SERIES_CONFIG = {
    "operacao-prato": {
        "title": "Operação Prato",
        "category": "Operação Prato",
        "chapters": 6,
        "folder": "operacao-prato",
        "chapter_prefix": "capitulo-",
        "other_series": "continentes-perdidos",
        "validator_slug": "operacao-prato",
    },
    "varginha-1996": {
        "title": "Varginha 1996",
        "category": "Varginha 1996",
        "chapters": 1,
        "folder": "varginha-1996",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "varginha-1996",
    },
    "continentes-perdidos": {
        "title": "Continentes Perdidos",
        "category": "Continentes Perdidos",
        "chapters": 3,
        "folder": "continentes-perdidos",
        "chapter_prefix": "capitulo-",
        "chapter_titles": {
            1: "Atlântida — O Continente que Platão Disse Ter Existido",
            2: "Lemúria — Origem, Localização, Evidências e Teorias do Continente Hipotético do Índico",
            3: "Conexões, Comparações e Legado — Atlântida e Lemúria, o que Une e Separa os Dois Mitos",
        },
        "other_series": "operacao-prato",
        "validator_slug": "continentes-perdidos",
    },
    "mapinguari": {
        "title": "Mapinguari",
        "category": "Criptozoologia",
        "chapters": 2,
        "folder": "mapinguari",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "mapinguari",
    },
    "civilizacao-amazonica-pre-colombiana": {
        "title": "Civilização Amazônica Pré-Colombiana",
        "category": "Arqueologia Proibida",
        "chapters": 1,
        "folder": "civilizacao-amazonica-pre-colombiana",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "civilizacao-amazonica-pre-colombiana",
    },
    "arquivo-inga": {
        "title": "Arquivo Inga",
        "category": "Arqueologia Proibida",
        "chapters": 1,
        "folder": "arquivo-inga",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "arquivo-inga",
    },
    "evento-tunguska-1908": {
        "title": "Evento Tunguska 1908",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "evento-tunguska-1908",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "evento-tunguska-1908",
    },
    "luzes-hessdalen": {
        "title": "Luzes de Hessdalen",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "luzes-hessdalen",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "luzes-hessdalen",
    },
    "projeto-blue-book-eua": {
        "title": "Projeto Blue Book EUA",
        "category": "Ufologia Internacional",
        "chapters": 1,
        "folder": "projeto-blue-book-eua",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "projeto-blue-book-eua",
    },
    "o-algoritmo-da-memoria": {
        "title": "O Algoritmo da Memória",
        "category": "O Arquiteto do Medo",
        "chapters": 4,
        "folder": "o-algoritmo-da-memoria",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-algoritmo-da-memoria",
    },
    "a-ultima-estacao": {
        "title": "A Última Estação",
        "category": "O Arquiteto do Medo",
        "chapters": 3,
        "folder": "a-ultima-estacao",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "a-ultima-estacao",
    },
    "o-homem-que-sonhava-numeros": {
        "title": "O Homem que Sonhava Números",
        "category": "O Arquiteto do Medo",
        "chapters": 5,
        "folder": "o-homem-que-sonhava-numeros",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-homem-que-sonhava-numeros",
    },
    "o-silencio-de-blackwood": {
        "title": "O Silêncio de Blackwood",
        "category": "O Arquiteto do Medo",
        "chapters": 6,
        "folder": "o-silencio-de-blackwood",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-silencio-de-blackwood",
    },
    "a-biblioteca-dos-nomes-apagados": {
        "title": "A Biblioteca dos Nomes Apagados",
        "category": "O Arquiteto do Medo",
        "chapters": 6,
        "folder": "a-biblioteca-dos-nomes-apagados",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "a-biblioteca-dos-nomes-apagados",
    },
    "colares-prato": {
        "title": "Colares 1977",
        "category": "O Arquiteto do Medo",
        "chapters": 6,
        "folder": "colares-prato",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "colares-1977",
    },
    "hora-oficial": {
        "title": "A Hora Oficial",
        "category": "O Arquiteto do Medo",
        "chapters": 6,
        "folder": "hora-oficial",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "a-hora-oficial",
    },
    "luzes-hessdalen": {
        "title": "Luzes de Hessdalen",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "luzes-hessdalen",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "luzes-de-hessdalen",
    },
    "sinal-wow": {
        "title": "6EQUJ5",
        "category": "O Arquiteto do Medo",
        "chapters": 6,
        "folder": "sinal-wow",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "6equj5",
    },
    "a-luz-que-chama-pelo-nome": {
        "title": "A Luz que Chama pelo Nome",
        "category": "O Arquiteto do Medo",
        "chapters": 1,
        "folder": "a-luz-que-chama-pelo-nome",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "a-luz-que-chama-pelo-nome",
    },
    "o-cartorio-dos-vivos": {
        "title": "O Cartório dos Vivos",
        "category": "O Arquiteto do Medo",
        "chapters": 1,
        "folder": "o-cartorio-dos-vivos",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-cartorio-dos-vivos",
    },
    "valensole-1965": {
        "title": "Valensole 1965",
        "category": "O Arquiteto do Medo",
        "chapters": 2,
        "folder": "valensole-1965",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "valensole-1965",
    },
    "noite-dos-discos-voadores": {
        "title": "Noite dos Discos Voadores",
        "category": "O Arquiteto do Medo",
        "chapters": 1,
        "folder": "noite-dos-discos-voadores",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "noite-dos-discos-voadores",
    },
    "a-ultima-frequencia": {
        "title": "A Última Frequência",
        "category": "O Arquiteto do Medo",
        "chapters": 1,
        "folder": "a-ultima-frequencia",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "a-ultima-frequencia",
    },
    "forte-itaipu-1957": {
        "title": "Forte Itaipu 1957",
        "category": "Ufologia (Brasil)",
        "chapters": 1,
        "folder": "forte-itaipu-1957",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "forte-itaipu-1957",
    },
    "caso-guarapiranga-1988": {
        "title": "Caso Guarapiranga 1988",
        "category": "Sobrenatural Documentado",
        "chapters": 1,
        "folder": "caso-guarapiranga-1988",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "caso-guarapiranga-1988",
    },
    "ilha-da-trindade": {
        "title": "Ilha da Trindade",
        "category": "Ufologia (Brasil)",
        "chapters": 1,
        "folder": "ilha-da-trindade",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "ilha-da-trindade",
    },
    "pedra-da-gavea": {
        "title": "Pedra da Gávea",
        "category": "Arqueologia Proibida",
        "chapters": 3,
        "folder": "pedra-da-gavea",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "pedra-da-gavea",
    },
    "serrote-do-letreiro": {
        "title": "Serrote do Letreiro",
        "category": "Arqueologia Proibida",
        "chapters": 1,
        "folder": "serrote-do-letreiro",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "serrote-do-letreiro",
    },
    "uap-itaborai-rj": {
        "title": "UAP Itaboraí",
        "category": "Ufologia (Brasil)",
        "chapters": 4,
        "folder": "uap-itaborai-rj",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "uap-itaborai",
    },
    "mascaras-de-chumbo": {
        "title": "Máscaras de Chumbo",
        "category": "Ufologia (Brasil)",
        "chapters": 1,
        "folder": "mascaras-de-chumbo",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "mascaras-de-chumbo",
    },
    "ubatuba-1957": {
        "title": "O Fragmento de Ubatuba",
        "category": "Ufologia (Brasil)",
        "chapters": 1,
        "folder": "ubatuba-1957",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-fragmento-de-ubatuba",
    },
    "caso-pedro-de-toledo": {
        "title": "Caso Pedro de Toledo",
        "category": "Ufologia (Brasil)",
        "chapters": 1,
        "folder": "caso-pedro-de-toledo",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "caso-pedro-de-toledo",
    },
    "caso-vilas-boas-1957": {
        "title": "Caso Vilas-Boas 1957",
        "category": "Ufologia (Brasil)",
        "chapters": 1,
        "folder": "caso-vilas-boas-1957",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "caso-vilas-boas-1957",
    },
    "bruno-borges-quarto-cifrado": {
        "title": "Bruno Borges — Quarto Cifrado",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "bruno-borges-quarto-cifrado",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "bruno-borges-quarto-cifrado",
    },
    "uvb-76-o-zumbido": {
        "title": "UVB-76 — O Zumbido",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "uvb-76-o-zumbido",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "uvb-76-o-zumbido",
        "chapter_titles": {
            1: "O Zumbido que Nunca Para"
        },
    },
    "ilha-queimada-grande": {
        "title": "Ilha Queimada Grande",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "ilha-queimada-grande",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "ilha-queimada-grande",
    },
    "o-zumbidor-da-chapada": {
        "title": "O Zumbidor da Chapada",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "o-zumbidor-da-chapada",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-zumbidor-da-chapada",
    }
}

# Map filename slug to series key and validator_slug
FILENAME_SLUG_TO_CONFIG = {}
for series_key, config in SERIES_CONFIG.items():
    validator_slug = config["validator_slug"]
    FILENAME_SLUG_TO_CONFIG[validator_slug] = config

# All series for generating handlers (using validator_slug)
ALL_SERIES_HANDLERS = [
    ("operacao-prato", "capitulos-operacao-prato", "operacao-prato"),
    ("varginha-1996", "capitulos-varginha-1996", "varginha-1996"),
    ("continentes-perdidos", "capitulos-continentes-perdidos", "continentes-perdidos"),
    ("mapinguari", "capitulos-mapinguari", "mapinguari"),
    ("civilizacao-amazonica-pre-colombiana", "capitulos-civilizacao-amazonica-pre-colombiana", "civilizacao-amazonica-pre-colombiana"),
    ("arquivo-inga", "capitulos-arquivo-inga", "arquivo-inga"),
    ("evento-tunguska-1908", "capitulos-evento-tunguska-1908", "evento-tunguska-1908"),
    ("luzes-hessdalen", "capitulos-luzes-de-hessdalen", "luzes-de-hessdalen"),
    ("projeto-blue-book-eua", "capitulos-projeto-blue-book-eua", "projeto-blue-book-eua"),
    ("o-algoritmo-da-memoria", "capitulos-o-algoritmo-da-memoria", "o-algoritmo-da-memoria"),
    ("a-ultima-estacao", "capitulos-a-ultima-estacao", "a-ultima-estacao"),
    ("o-homem-que-sonhava-numeros", "capitulos-o-homem-que-sonhava-numeros", "o-homem-que-sonhava-numeros"),
    ("o-silencio-de-blackwood", "capitulos-o-silencio-de-blackwood", "o-silencio-de-blackwood"),
    ("a-biblioteca-dos-nomes-apagados", "capitulos-a-biblioteca-dos-nomes-apagados", "a-biblioteca-dos-nomes-apagados"),
    ("colares-prato", "capitulos-colares-1977", "colares-1977"),
    ("hora-oficial", "capitulos-a-hora-oficial", "a-hora-oficial"),
    ("sinal-wow", "capitulos-6equj5", "6equj5"),
    ("a-luz-que-chama-pelo-nome", "capitulos-a-luz-que-chama-pelo-nome", "a-luz-que-chama-pelo-nome"),
    ("o-cartorio-dos-vivos", "capitulos-o-cartorio-dos-vivos", "o-cartorio-dos-vivos"),
    ("valensole-1965", "capitulos-valensole-1965", "valensole-1965"),
    ("noite-dos-discos-voadores", "capitulos-noite-dos-discos-voadores", "noite-dos-discos-voadores"),
    ("a-ultima-frequencia", "capitulos-a-ultima-frequencia", "a-ultima-frequencia"),
    ("forte-itaipu-1957", "capitulos-forte-itaipu-1957", "forte-itaipu-1957"),
    ("caso-guarapiranga-1988", "capitulos-caso-guarapiranga-1988", "caso-guarapiranga-1988"),
    ("ilha-da-trindade", "capitulos-ilha-da-trindade", "ilha-da-trindade"),
    ("pedra-da-gavea", "capitulos-pedra-da-gavea", "pedra-da-gavea"),
    ("serrote-do-letreiro", "capitulos-serrote-do-letreiro", "serrote-do-letreiro"),
    ("uap-itaborai-rj", "capitulos-uap-itaborai", "uap-itaborai"),
    ("mascaras-de-chumbo", "capitulos-mascaras-de-chumbo", "mascaras-de-chumbo"),
    ("ubatuba-1957", "capitulos-o-fragmento-de-ubatuba", "o-fragmento-de-ubatuba"),
    ("caso-pedro-de-toledo", "capitulos-caso-pedro-de-toledo", "caso-pedro-de-toledo"),
    ("caso-vilas-boas-1957", "capitulos-caso-vilas-boas-1957", "caso-vilas-boas-1957"),
    ("bruno-borges-quarto-cifrado", "capitulos-bruno-borges-quarto-cifrado", "bruno-borges-quarto-cifrado"),
    ("uvb-76-o-zumbido", "capitulos-uvb-76-o-zumbido", "uvb-76-o-zumbido"),
    ("ilha-queimada-grande", "capitulos-ilha-queimada-grande", "ilha-queimada-grande"),
    ("o-zumbidor-da-chapada", "capitulos-o-zumbidor-da-chapada", "o-zumbidor-da-chapada"),
]

def make_handler(validator_slug, list_id):
    safe = validator_slug.replace('-', '').replace('ó','o').replace('á','a').replace('é','e').replace('í','i').replace('ú','u').replace('ã','a').replace('ç','c').replace('ê','e').replace('ô','o').replace('à','a').replace('õ','o')
    return f'''  /* Handler da série {validator_slug} */
  const serieBtn{safe} = document.getElementById('serie-{validator_slug}');
  const serieLista{safe} = document.getElementById('{list_id}');
  if (serieBtn{safe} && serieLista{safe}) {{
    const serieItens{safe} = Array.from(serieLista{safe}.querySelectorAll('li'));
    function abrirSerie{safe}() {{ serieLista{safe}.style.display = 'block'; serieLista{safe}.style.visibility = 'visible'; void serieLista{safe}.offsetHeight; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `\${{idx * 60}}ms`; }}); serieBtn{safe}.setAttribute('aria-expanded', 'true'); }}
    function fecharSerie{safe}() {{ const ultimo = serieItens{safe}.length - 1; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `\${{idx * 50}}ms`; }}); setTimeout(() => {{ serieLista{safe}.style.display = 'none'; serieLista{safe}.style.visibility = 'hidden'; serieItens{safe}.forEach(li => {{ li.style.animation = 'none'; }}); }}, ultimo * 50 + 200); serieBtn{safe}.setAttribute('aria-expanded', 'false'); }}
    serieBtn{safe}.addEventListener('click', () => {{ const aberto = serieLista{safe}.style.display === 'block'; if (aberto) {{ fecharSerie{safe}(); }} else {{ abrirSerie{safe}(); }} }});
    serieBtn{safe}.addEventListener('keydown', (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); serieBtn{safe}.click(); }} }});
  }}'''

def slugify(text):
    text = text.lower()
    text = re.sub(r'[àáâãä]', 'a', text)
    text = re.sub(r'[èéêë]', 'e', text)
    text = re.sub(r'[ìíîï]', 'i', text)
    text = re.sub(r'[òóôõö]', 'o', text)
    text = re.sub(r'[ùúûü]', 'u', text)
    text = re.sub(r'[ç]', 'c', text)
    text = re.sub(r'[ñ]', 'n', text)
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text

def md_to_html(md_text):
    html = md_text
    # Remove front matter YAML (delimiters --- no topo) para não vazar ao corpo HTML
    html = re.sub(r'^---\s*\n.*?\n---\s*\n', '', html, flags=re.DOTALL | re.MULTILINE)
    html = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
    html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)
    html = re.sub(r'__(.*?)__', r'<strong>\1</strong>', html)
    html = re.sub(r'_(.*?)_', r'<em>\1</em>', html)
    paragraphs = html.split('\n\n')
    result = []
    for p in paragraphs:
        p = p.strip()
        if not p:
            continue
        if p.startswith('<h') or p.startswith('<ul') or p.startswith('<ol') or p.startswith('<blockquote'):
            result.append(p)
        else:
            result.append(f'<div class="cap-paragrafo">{p}</div>')
    return '\n'.join(result)

def find_markdown_chapter(series_folder, chapter_num, chapter_prefix="capitulo-", series_title=""):
    search_terms = [
        f"{chapter_prefix}{chapter_num}",
        f"capitulo-{chapter_num}",
        f"capitulo_{chapter_num}",
        f"chapter-{chapter_num}",
        str(chapter_num),
    ]
    if series_title:
        search_terms.append(slugify(series_title))
        search_terms.append(series_title.lower().replace(' ', '-'))
    
    folder = HISTORIAS_DIR / series_folder
    if folder.exists():
        for f in folder.glob("*.md"):
            stem_lower = f.stem.lower()
            for term in search_terms:
                if term.lower() in stem_lower:
                    return f.read_text(encoding='utf-8')
    
    for f in HISTORIAS_DIR.glob("*.md"):
        stem_lower = f.stem.lower()
        for term in search_terms:
            if term.lower() in stem_lower:
                return f.read_text(encoding='utf-8')
    
    for f in HISTORIAS_DIR.rglob("*.md"):
        stem_lower = f.stem.lower()
        for term in search_terms:
            if term.lower() in stem_lower:
                return f.read_text(encoding='utf-8')
    
    return None

def read_markdown_chapter(series_folder, chapter_num, chapter_prefix="capitulo-", series_title=""):
    return find_markdown_chapter(series_folder, chapter_num, chapter_prefix, series_title)

def extract_sources(md_text):
    sources = []
    lines = md_text.split('\n')
    in_fontes = False
    for line in lines:
        if line.strip().lower().startswith('# font') or line.strip().lower().startswith('fontes') or line.strip().lower().startswith('referências'):
            in_fontes = True
            continue
        if in_fontes:
            if line.strip().startswith('-') or line.strip().startswith('*') or (line.strip() and line.strip()[0].isdigit() and '.' in line.strip()[:3]):
                src = re.sub(r'^[-*\d.\s]+', '', line.strip())
                if src:
                    sources.append(src)
            elif line.strip() == '':
                continue
            elif in_fontes and not (line.strip().startswith('-') or line.strip().startswith('*')):
                break
    return sources

def build_sidebar_html(current_validator_slug=None, for_index=False):
    """Build sidebar HTML with validator_slug as series button IDs."""
    html_parts = []
    prefix = "posts/" if for_index else ""
    
    categories = [
        ("Operação Prato", "operacao-prato", [
            ("Operação Prato", "operacao-prato"),
        ]),
        ("Varginha 1996", "varginha-1996", [
            ("Varginha 1996", "varginha-1996"),
        ]),
        ("Continentes Perdidos", "continentes-perdidos", [
            ("Continentes Perdidos", "continentes-perdidos"),
        ]),
        ("Criptozoologia", "criptozoologia", [
            ("Mapinguari", "mapinguari"),
        ]),
        ("Arqueologia Proibida", "arqueologia-proibida", [
            ("Civilização Amazônica Pré-Colombiana", "civilizacao-amazonica-pre-colombiana"),
            ("Arquivo Inga", "arquivo-inga"),
            ("Pedra da Gávea", "pedra-da-gavea"),
            ("Serrote do Letreiro", "serrote-do-letreiro"),
        ]),
        ("Fenômenos Inexplicáveis", "fenomenos-inexplicaveis", [
            ("Evento Tunguska 1908", "evento-tunguska-1908"),
            ("Luzes de Hessdalen", "luzes-de-hessdalen"),
            ("Bruno Borges — Quarto Cifrado", "bruno-borges-quarto-cifrado"),
            ("UVB-76 — O Zumbido", "uvb-76-o-zumbido"),
            ("Ilha Queimada Grande", "ilha-queimada-grande"),
            ("O Zumbidor da Chapada", "o-zumbidor-da-chapada"),
        ]),
        ("Ufologia Internacional", "ufologia-internacional", [
            ("Projeto Blue Book EUA", "projeto-blue-book-eua"),
            ("Forte Itaipu 1957", "forte-itaipu-1957"),
            ("Ilha da Trindade", "ilha-da-trindade"),
            ("UAP Itaboraí", "uap-itaborai"),
            ("Máscaras de Chumbo", "mascaras-de-chumbo"),
            ("O Fragmento de Ubatuba", "o-fragmento-de-ubatuba"),
            ("Caso Pedro de Toledo", "caso-pedro-de-toledo"),
            ("Caso Vilas-Boas 1957", "caso-vilas-boas-1957"),
        ]),
        ("O Arquiteto do Medo", "arquiteto-do-medo", [
            ("O Algoritmo da Memória", "o-algoritmo-da-memoria"),
            ("A Última Estação", "a-ultima-estacao"),
            ("O Homem que Sonhava Números", "o-homem-que-sonhava-numeros"),
            ("O Silêncio de Blackwood", "o-silencio-de-blackwood"),
            ("A Biblioteca dos Nomes Apagados", "a-biblioteca-dos-nomes-apagados"),
            ("Colares 1977", "colares-1977"),
            ("A Hora Oficial", "a-hora-oficial"),
            ("6EQUJ5", "6equj5"),
            ("A Luz que Chama pelo Nome", "a-luz-que-chama-pelo-nome"),
            ("O Cartório dos Vivos", "o-cartorio-dos-vivos"),
            ("Valensole 1965", "valensole-1965"),
            ("Noite dos Discos Voadores", "noite-dos-discos-voadores"),
            ("A Última Frequência", "a-ultima-frequencia"),
            ("Caso Guarapiranga 1988", "caso-guarapiranga-1988"),
        ]),
    ]
    
    for cat_title, cat_id, series_list in categories:
        html_parts.append(f'<!-- Categoria: {cat_title} -->')
        html_parts.append(f'<div class="categoria-grupo">')
        html_parts.append(f'  <div class="categoria-titulo" id="categoria-{cat_id}" role="button" tabindex="0" aria-expanded="false">{cat_title}</div>')
        html_parts.append(f'  <ul class="lista-topicos" id="lista-{cat_id}" style="display: none">')
        
        for series_title, series_validator_slug in series_list:
            config = SERIES_CONFIG.get(series_validator_slug.replace('-', '-'))
            actual_config = None
            for k, v in SERIES_CONFIG.items():
                if v["validator_slug"] == series_validator_slug:
                    actual_config = v
                    break
            
            if not actual_config:
                continue
            
            chapters = actual_config["chapters"]
            html_parts.append(f'    <li>')
            html_parts.append(f'      <div class="categoria-titulo nivel-2" id="serie-{series_validator_slug}" role="button" tabindex="0" aria-expanded="false">Série {series_title}</div>')
            html_parts.append(f'      <ul class="lista-topicos nivel-2" id="capitulos-{series_validator_slug}" style="display: none">')
            
            for ch in range(1, chapters + 1):
                active = ' class="ativo"' if (current_validator_slug == series_validator_slug) else ''
                chapter_title = actual_config.get("chapter_titles", {}).get(ch, f"Capítulo {ch}")
                html_parts.append(f'        <li><a href="{prefix}capitulo-{ch}-{slugify(actual_config["title"])}.html"{active}>{chapter_title}</a></li>')
            
            html_parts.append(f'      </ul>')
            html_parts.append(f'    </li>')
        
        html_parts.append(f'  </ul>')
        html_parts.append(f'</div>')
    
    return '\n'.join(html_parts)

def generate_chapter_html(series_key, chapter_num):
    config = SERIES_CONFIG[series_key]
    series_title = config["title"]
    category = config["category"]
    total_chapters = config["chapters"]
    folder = config["folder"]
    prefix = config.get("chapter_prefix", "capitulo-")
    other_series = config.get("other_series", "operacao-prato")
    validator_slug = config.get("validator_slug", series_key)
    
    if "chapter_titles" in config and chapter_num in config["chapter_titles"]:
        chapter_title = config["chapter_titles"][chapter_num]
    else:
        chapter_title = f"Capítulo {chapter_num}"
    
    md_content = read_markdown_chapter(folder, chapter_num, prefix, series_title)
    if md_content is None:
        return None
    
    sources = extract_sources(md_content)
    content_html = md_to_html(md_content)
    
    sources_html = ''
    for src in sources:
        sources_html += f'    <li>{src}</li>\n'
    if not sources_html:
        sources_html = '    <li>Fontes a confirmar</li>\n'
    
    nav_parts = []
    if chapter_num > 1:
        prev_file = f"capitulo-{chapter_num-1}-{slugify(series_title)}.html"
        nav_parts.append(f'<a href="{prev_file}" class="nav-anterior">← Capítulo Anterior</a>')
    else:
        nav_parts.append('<span class="nav-anterior" style="opacity: 0.5;">← Capítulo Anterior</span>')
    
    if chapter_num < total_chapters:
        next_file = f"capitulo-{chapter_num+1}-{slugify(series_title)}.html"
        nav_parts.append(f'<a href="{next_file}" class="nav-proximo">Próximo Capítulo →</a>')
    else:
        nav_parts.append('<span class="nav-proximo" style="opacity: 0.5;">Próximo Capítulo →</span>')
    
    nav_html = f'<nav class="nav-capitulos">{"".join(nav_parts)}</nav>'
    date_str = "2026-11-30"
    
    # Build sidebar HTML with current series marked as active
    sidebar_html = build_sidebar_html(current_validator_slug=validator_slug)
    
    # Build handlers for ALL series
    handlers = []
    for _, list_id, vslug in ALL_SERIES_HANDLERS:
        handlers.append(make_handler(vslug, list_id))
    
    handlers_js = '\n\n'.join(handlers)
    
    # Complete HTML template
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{series_title} — Capítulo {chapter_num}: {chapter_title} — ZAMBRIA</title>
  <link rel="stylesheet" href="../style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4937131805632227" crossorigin="anonymous"></script>
  <style>
    .cite {{ font-size: 0.75rem; color: var(--muted-foreground); font-style: italic; }}
    .fontes-lista {{ font-size: 0.7rem; color: var(--muted-foreground); margin-top: 2rem; padding-top: 1rem; border-top: 1px solid var(--border); }}
    .fontes-lista h3 {{ font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 0.5rem; }}
    .fontes-lista ul {{ list-style: none; padding: 0; }}
    .fontes-lista li {{ margin-bottom: 0.3rem; }}
    .btn-voltar {{ position: fixed; bottom: 2rem; left: 2rem; z-index: 100; background: var(--accent); color: var(--accent-foreground); border: none; padding: 0.75rem 1.25rem; border-radius: 0.5rem; font-weight: 600; cursor: pointer; box-shadow: 0 4px 12px rgba(0,0,0,0.3); transition: background-color 0.2s, transform 0.2s; }}
    .btn-voltar:hover {{ background-color: #e62e2e; transform: scale(1.05); }}
    .btn-voltar:focus {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
    body {{ background: linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0.55)), url('../bg-zambria.jpg') !important; background-color: #0a0a0a !important; background-size: cover !important; background-position: center !important; background-repeat: no-repeat !important; background-attachment: scroll !important; }}
  </style>
</head>
<body class="bg-black text-white font-sans leading-relaxed min-h-screen">
<div class="site-shell flex min-h-screen transition-all duration-300" id="site-shell">
<button class="btn-toggle-sidebar" id="btnToggleSidebar" aria-label="Esconder barra lateral">☰</button>
<aside class="sidebar" id="sidebar-zambria">
<div class="sidebar-header"><div class="site-title">ZAMBRIA</div><div class="site-subtitle">O Insólito Presente</div></div>
{sidebar_html}
</aside>
<main class="conteudo">
<article class="post">
<div class="post-meta"><span class="categoria">Ficção Original</span><span>Capítulo {chapter_num} de {total_chapters}</span><span>{date_str}</span></div>
<h1>{series_title} — Capítulo {chapter_num}</h1>
<h2>{chapter_title}</h2>
<div class="texto">
{content_html}
</div>
<div class="fontes-lista">
  <h3>Fontes</h3>
  <ul>
{sources_html}
  </ul>
</div>
{nav_html}
</article>
<button class="btn-voltar" id="btnVoltar" onclick="window.location.href='../index.html';">← Voltar ao início</button>
</main>
</div>
<script>
  /* Toggle sidebar principal */
  const btn = document.getElementById('btnToggleSidebar');
  const shell = document.querySelector('.site-shell');
  if (btn && shell) {{
    btn.addEventListener('click', () => {{
      shell.classList.toggle('sidebar-hidden');
      if (shell.classList.contains('sidebar-hidden')) {{
        btn.textContent = '≡';
        btn.setAttribute('aria-label', 'Mostrar barra lateral');
      }} else {{
        btn.textContent = '☰';
        btn.setAttribute('aria-label', 'Esconder barra lateral');
      }}
    }});
  }}

  /* Animação cascata das abas de categoria (nível 1) */
  const titulos = document.querySelectorAll('.categoria-titulo');
  titulos.forEach((titulo) => {{
    const lista = titulo.nextElementSibling;
    if (!lista || !lista.classList.contains('lista-topicos')) return;
    if (titulo.id.startsWith('serie-')) return;
    const itens = Array.from(lista.querySelectorAll('li'));
    function abrir() {{
      lista.style.display = 'block';
      lista.style.visibility = 'visible';
      void lista.offsetHeight;
      itens.forEach((li, i) => {{
        li.style.animation = 'none';
        li.offsetHeight;
        li.style.animation = 'slideFadeIn 0.3s ease forwards';
        li.style.animationDelay = `\${{i * 70}}ms`;
      }});
      titulo.setAttribute('aria-expanded', 'true');
    }}
    function fechar() {{
      const ultimo = itens.length - 1;
      itens.forEach((li, i) => {{
        li.style.animation = 'none';
        li.offsetHeight;
        li.style.animation = 'slideFadeOut 0.2s ease forwards';
        li.style.animationDelay = `\${{i * 60}}ms`;
      }});
      setTimeout(() => {{
        lista.style.display = 'none';
        lista.style.visibility = 'hidden';
        itens.forEach(li => {{ li.style.animation = 'none'; }});
      }}, ultimo * 60 + 250);
      titulo.setAttribute('aria-expanded', 'false');
    }}
    titulo.addEventListener('click', () => {{
      const aberto = lista.style.display === 'block';
      if (aberto) {{ fechar(); }} else {{ abrir(); }}
    }});
    titulo.addEventListener('keydown', (e) => {{
      if (e.key === 'Enter' || e.key === ' ') {{
        e.preventDefault();
        titulo.click();
      }}
    }});
  }});

{handlers_js}

  /* Botão Voltar */
  const btnVoltar = document.getElementById('btnVoltar');
  if (btnVoltar) {{
    btnVoltar.addEventListener('click', () => {{
      window.location.href = '../index.html';
    }});
  }}
</script>
</body>
</html>'''
    
    return html

def build_all():
    POSTS_DIR.mkdir(exist_ok=True)
    
    # Regenera apenas posts que possuem fonte .md em HISTÓRIAS ORIGINAIS/.
    # Posts publicados sem fonte .md (órfãos de builds anteriores por fuzzy match:
    # continentes-perdidos 1-3, mapinguari 1-2, o-algoritmo-da-memoria 1-4,
    # a-ultima-estacao 1-3, o-homem-que-sonhava-numeros 1-5) são PRESERVADOS
    # para não apagar conteúdo já no ar. Serão substituídos quando os .md
    # reais forem escritos em ciclos futuros. Motivo: evitar regressão de
    # capítulos publicados a cada rebuild.
    para_regenerar = set()
    for series_key, config in SERIES_CONFIG.items():
        for chapter_num in range(1, config["chapters"] + 1):
            if read_markdown_chapter(config["folder"], chapter_num, config.get("chapter_prefix", "capitulo-"), config["title"]) is not None:
                para_regenerar.add(f"capitulo-{chapter_num}-{slugify(config['title'])}.html")
    
    for f in POSTS_DIR.glob("*.html"):
        if f.name in para_regenerar:
            f.unlink()
    
    total = 0
    for series_key, config in SERIES_CONFIG.items():
        print(f"\n📚 {config['title']} ({config['chapters']} capítulos)")
        for chapter_num in range(1, config['chapters'] + 1):
            html = generate_chapter_html(series_key, chapter_num)
            if html:
                filename = f"capitulo-{chapter_num}-{slugify(config['title'])}.html"
                filepath = POSTS_DIR / filename
                filepath.write_text(html, encoding='utf-8')
                print(f"  ✅ {filename}")
                total += 1
            else:
                print(f"  ❌ Capítulo {chapter_num} - markdown não encontrado")
    
    print(f"\n🎉 Total: {total} arquivos gerados")

def rebuild_index():
    """Rebuild index.html completely with correct sidebar and handlers."""
    # Build sidebar HTML with posts/ prefix for index.html
    sidebar_html = build_sidebar_html(for_index=True)
    
    # Build handlers for index.html (only category level, not series level in head)
    handlers = []
    for _, list_id, vslug in ALL_SERIES_HANDLERS:
        handlers.append(make_handler(vslug, list_id))
    handlers_js = '\n\n'.join(handlers)
    
    # Complete index.html template
    index_html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZAMBRIA - O Insólito Presente</title>
  <link rel="stylesheet" href="style.css">
  <style>
    body {{ background: linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0.55)), url('bg-zambria.jpg') !important; background-color: #0a0a0a !important; background-size: cover !important; background-position: center !important; background-repeat: no-repeat !important; background-attachment: scroll !important; }}
  </style>
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4937131805632227" crossorigin="anonymous"></script>
</head>
<body class="bg-black text-white font-sans leading-relaxed min-h-screen">
<div class="site-shell flex min-h-screen transition-all duration-300" id="site-shell">
<button class="btn-toggle-sidebar" id="btnToggleSidebar" aria-label="Esconder barra lateral">☰</button>
<aside class="sidebar" id="sidebar-zambria">
<div class="sidebar-header"><div class="site-title">ZAMBRIA</div><div class="site-subtitle">O Insólito Presente</div></div>
{sidebar_html}
</aside>
<main class="conteudo">
  <section class="hero">
    <h1>ZAMBRIA</h1>
    <p>O Insólito Presente</p>
    <p>Curiosidades, ciências, arqueologia antiga, OVNIs, sobrenatural e mistérios. Um olhar sério sobre o que não se explica.</p>
  </section>
</main>
</div>
<script>
  /* Toggle sidebar principal */
  const btn = document.getElementById('btnToggleSidebar');
  const shell = document.querySelector('.site-shell');
  if (btn && shell) {{
    btn.addEventListener('click', () => {{
      shell.classList.toggle('sidebar-hidden');
      if (shell.classList.contains('sidebar-hidden')) {{
        btn.textContent = '≡';
        btn.setAttribute('aria-label', 'Mostrar barra lateral');
      }} else {{
        btn.textContent = '☰';
        btn.setAttribute('aria-label', 'Esconder barra lateral');
      }}
    }});
  }}

  /* Animação cascata das abas de categoria (nível 1) */
  const titulos = document.querySelectorAll('.categoria-titulo');
  titulos.forEach((titulo) => {{
    const lista = titulo.nextElementSibling;
    if (!lista || !lista.classList.contains('lista-topicos')) return;
    if (titulo.id.startsWith('serie-')) return;
    const itens = Array.from(lista.querySelectorAll('li'));
    function abrir() {{
      lista.style.display = 'block';
      lista.style.visibility = 'visible';
      void lista.offsetHeight;
      itens.forEach((li, i) => {{
        li.style.animation = 'none';
        li.offsetHeight;
        li.style.animation = 'slideFadeIn 0.3s ease forwards';
        li.style.animationDelay = `\${{i * 70}}ms`;
      }});
      titulo.setAttribute('aria-expanded', 'true');
    }}
    function fechar() {{
      const ultimo = itens.length - 1;
      itens.forEach((li, i) => {{
        li.style.animation = 'none';
        li.offsetHeight;
        li.style.animation = 'slideFadeOut 0.2s ease forwards';
        li.style.animationDelay = `\${{i * 60}}ms`;
      }});
      setTimeout(() => {{
        lista.style.display = 'none';
        lista.style.visibility = 'hidden';
        itens.forEach(li => {{ li.style.animation = 'none'; }});
      }}, ultimo * 60 + 250);
      titulo.setAttribute('aria-expanded', 'false');
    }}
    titulo.addEventListener('click', () => {{
      const aberto = lista.style.display === 'block';
      if (aberto) {{ fechar(); }} else {{ abrir(); }}
    }});
    titulo.addEventListener('keydown', (e) => {{
      if (e.key === 'Enter' || e.key === ' ') {{
        e.preventDefault();
        titulo.click();
      }}
    }});
  }});

{handlers_js}
</script>
</body>
</html>'''
    
    INDEX_HTML.write_text(index_html, encoding='utf-8')
    print("✅ index.html completely rebuilt")

if __name__ == "__main__":
    rebuild_index()
    build_all()