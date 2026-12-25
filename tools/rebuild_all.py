#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rebuild all chapter HTML files with correct sidebar IDs and handlers.
Uses validator_slug for series button IDs to match validator expectations.
"""

import re
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSTS_DIR = ROOT / "posts"
HISTORIAS_DIR = ROOT / "HISTÓRIAS ORIGINAIS"
INDEX_HTML = ROOT / "index.html"

# Series configuration with validator_slug (what validator expects from filename)
SERIES_CONFIG = {
    "operacao-prato": {
        "title": "Operação Prato",
        "category": "Ufologia Brasileira",
        "chapters": 6,
        "folder": "operacao-prato",
        "chapter_prefix": "capitulo-",
        "other_series": "continentes-perdidos",
        "validator_slug": "operacao-prato",
    },
    "varginha-1996": {
        "title": "Varginha 1996",
        "category": "Ufologia Brasileira",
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
        "chapters": 6,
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
        "validator_slug": "luzes-de-hessdalen",
    },
    "anomalia-atlantico-sul": {
        "title": "Anomalia do Atlântico Sul",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 6,
        "folder": "anomalia-atlantico-sul",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "anomalia-do-atlantico-sul",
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
        "category": "Ufologia Brasileira",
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
        "category": "Ufologia Brasileira",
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
        "category": "Ufologia Brasileira",
        "chapters": 4,
        "folder": "uap-itaborai-rj",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "uap-itaborai",
    },
    "mascaras-de-chumbo": {
        "title": "Máscaras de Chumbo",
        "category": "Ufologia Brasileira",
        "chapters": 1,
        "folder": "mascaras-de-chumbo",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "mascaras-de-chumbo",
    },
    "ubatuba-1957": {
        "title": "O Fragmento de Ubatuba",
        "category": "Ufologia Brasileira",
        "chapters": 1,
        "folder": "ubatuba-1957",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-fragmento-de-ubatuba",
    },
    "caso-pedro-de-toledo": {
        "title": "Caso Pedro de Toledo",
        "category": "Ufologia Brasileira",
        "chapters": 1,
        "folder": "caso-pedro-de-toledo",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "caso-pedro-de-toledo",
    },
    "caso-vilas-boas-1957": {
        "title": "Caso Vilas-Boas 1957",
        "category": "Ufologia Brasileira",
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
        "validator_slug": "o-zumbidor-da-chapada"
    },
    "sobradinho": {
        "title": "Barragem de Sobradinho",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 1,
        "folder": "sobradinho",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "barragem-de-sobradinho"
    },
    "a-fenda-no-espelho-do-ceu": {
        "title": "A Fenda no Espelho do Céu",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 4,
        "folder": "a-fenda-no-espelho-do-ceu",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "a-fenda-no-espelho-do-ceu"
    },
    "madeira-mamore": {
        "title": "Madeira-Mamoré: A Ferrovia do Diabo",
        "category": "Histórico-Amazônico",
        "chapters": 4,
        "folder": "madeira-mamore",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "madeira-mamore-a-ferrovia-do-diabo"
    },
    "jal-1628-voo-fantasma": {
        "title": "JAL 1628 — O Radar que Sangra",
        "category": "O Arquiteto do Medo",
        "chapters": 5,
        "folder": "jal-1628-voo-fantasma",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "jal-1628-o-radar-que-sangra"
    },
    "operacao-silencio": {
        "title": "Operação Silêncio",
        "category": "Ufologia Brasileira",
        "chapters": 6,
        "folder": "operacao-silencio",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "operacao-silencio"
    },
    "o-operador-da-estacao-de-numeros": {
        "title": "O Operador da Estação de Números",
        "category": "O Arquiteto do Medo",
        "chapters": 6,
        "folder": "o-operador-da-estacao-de-numeros",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-operador-da-estacao-de-numeros"
    },
    "ouvinte-do-vazio": {
        "title": "O Ouvinte do Vazio",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 3,
        "folder": "ouvinte-do-vazio",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "o-ouvinte-do-vazio"
    },
    "villisca-assassinatos-do-chao": {
        "title": "Villisca — Assassinatos do Machado 1912",
        "category": "Fenômenos Inexplicáveis",
        "chapters": 3,
        "folder": "villisca-assassinatos-do-chao",
        "chapter_prefix": "capitulo-",
        "other_series": "operacao-prato",
        "validator_slug": "villisca-assassinatos-do-machado-1912"
    }
}

# Map filename slug to series key and validator_slug
FILENAME_SLUG_TO_CONFIG = {}
for series_key, config in SERIES_CONFIG.items():
    validator_slug = config["validator_slug"]
    FILENAME_SLUG_TO_CONFIG[validator_slug] = config

def get_series_handlers():
    """Return list of (series_key, list_id, validator_slug) for series with markdown content."""
    handlers = []
    for series_key, config in SERIES_CONFIG.items():
        # Check if this series has any markdown chapters
        has_content = False
        for chapter_num in range(1, config["chapters"] + 1):
            if read_markdown_chapter(config["folder"], chapter_num, config.get("chapter_prefix", "capitulo-"), config["title"]) is not None:
                has_content = True
                break
        if has_content:
            validator_slug = config["validator_slug"]
            list_id = f"capitulos-{validator_slug}"
            handlers.append((series_key, list_id, validator_slug))
    return handlers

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

import markdown

def md_to_html(md_text):
    """Convert markdown to HTML with cap-paragrafo divs for paragraphs."""
    # Remove front matter YAML at the start (delimiters --- at top)
    html = re.sub(r'^\s*---\s*\n.*?\n---\s*\n', '', md_text, flags=re.DOTALL)
    # Remove trailing author notes section starting with --- followed by ## NOTA DO AUTOR
    html = re.sub(r'\n---\s*\n## NOTA DO AUTOR.*$', '', html, flags=re.DOTALL)
    
    # Configure markdown with extensions
    md = markdown.Markdown(extensions=['extra', 'codehilite', 'toc'])
    html = md.convert(html)
    
    # Split long paragraphs into multiple cap-paragrafo divs
    # Target: ensure chapters have sufficient paragraph granularity
    def split_long_paragraphs(match):
        content = match.group(1)
        # If paragraph is long (>900 chars), split at sentence boundaries
        if len(content) > 900:
            # Split on sentence endings followed by space and capital letter
            sentences = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ú])', content)
            # Group sentences into chunks of ~700 chars
            chunks = []
            current_chunk = ""
            for sent in sentences:
                if len(current_chunk) + len(sent) > 700 and current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = sent
                else:
                    current_chunk += (" " if current_chunk else "") + sent
            if current_chunk:
                chunks.append(current_chunk.strip())
            # Wrap each chunk in cap-paragrafo
            return '\n'.join(f'<div class="cap-paragrafo">{chunk}</div>' for chunk in chunks)
        else:
            return f'<div class="cap-paragrafo">{content}</div>'
    
    # Wrap paragraphs in cap-paragrafo divs, splitting long ones
    html = re.sub(r'<p>(.*?)</p>', split_long_paragraphs, html, flags=re.DOTALL)
    
    # Also handle headers - they should remain as-is (h1, h2, h3)
    # The markdown library already produces proper header tags
    
    return html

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
    
    # Category order (must match validator expectations) — usa categorias REAIS do SERIES_CONFIG
    category_order = [
        "Ufologia Brasileira",
        "Ufologia Internacional",
        "Continentes Perdidos",
        "Criptozoologia",
        "Arqueologia Proibida",
        "Fenômenos Inexplicáveis",
        "Sobrenatural Documentado",
        "O Arquiteto do Medo",
        "Histórico-Amazônico",
    ]
    
    # Group series by category from SERIES_CONFIG
    categories_map = {}
    for series_key, config in SERIES_CONFIG.items():
        cat = config["category"]
        if cat not in categories_map:
            categories_map[cat] = []
        categories_map[cat].append((config["title"], config["validator_slug"], config["chapters"], config))
    
    # Only include categories that have series with actual markdown chapters
    # Check which series have markdown content
    series_with_content = set()
    for series_key, config in SERIES_CONFIG.items():
        for chapter_num in range(1, config["chapters"] + 1):
            # Try read_markdown_chapter first (handles fuzzy matching)
            md_content = read_markdown_chapter(config["folder"], chapter_num, config.get("chapter_prefix", "capitulo-"), config["title"])
            # Fallback: direct file check using try/except open (most robust on Windows with accents)
            if md_content is None:
                chapter_prefix = config.get("chapter_prefix", "capitulo-")
                md_path_str = os.path.join(str(HISTORIAS_DIR), config["folder"], f"{chapter_prefix}{chapter_num}.md")
                try:
                    with open(md_path_str, 'r', encoding='utf-8') as f:
                        md_content = f.read()
                except (OSError, IOError):
                    pass
            if md_content is not None:
                series_with_content.add(config["validator_slug"])
                break
    
    for cat_title in category_order:
        if cat_title not in categories_map:
            continue
        series_list = categories_map[cat_title]
        # Filter to only series with content
        filtered_series = [(title, vslug, ch, cfg) for title, vslug, ch, cfg in series_list if vslug in series_with_content]
        if not filtered_series:
            continue
            
        cat_id = slugify(cat_title)
        html_parts.append(f'<!-- Categoria: {cat_title} -->')
        html_parts.append(f'<div class="categoria-grupo">')
        html_parts.append(f'  <div class="categoria-titulo" id="categoria-{cat_id}" role="button" tabindex="0" aria-expanded="false">{cat_title}</div>')
        html_parts.append(f'  <ul class="lista-topicos" id="lista-{cat_id}" style="display: none">')
        
        for series_title, series_validator_slug, chapters, actual_config in filtered_series:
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

def extract_chapter_name(md_text, chapter_num):
    """Nome real do capítulo a partir do front matter `titulo` do .md.

    Formatos observados no repo:
      "Série — Capítulo N: Nome do Capítulo"
      "Série: Capítulo N — Nome do Capítulo"
    O separador após "Capítulo N" pode ser ":" ou "—". O número pode
    ser arábico ("Capítulo 2") ou romano ("Capítulo II", como em
    Madeira-Mamoré e Operação Prato caps 3–6 — sem o romano o nome
    se perdia: o template não renderizava o <h2> e o strip removia
    o H1 do corpo, e o nome não aparecia em lugar nenhum da página.
    Retorna o nome ou None quando o front matter não traz nome real
    (nesse caso o template não renderiza o <h2> e não repete
    "Capítulo N" no <title>).
    """
    m = re.search(r'^titulo:\s*["\']?(.*?)["\']?\s*$', md_text, flags=re.MULTILINE)
    if not m:
        return None
    titulo = m.group(1).strip()
    roman = _to_roman(chapter_num)
    m2 = re.search(r'Cap[ií]tulo\s+(?:%d(?!\d)|%s(?![IVXLCDM\d]))\s*(.*)$' % (chapter_num, roman), titulo)
    if not m2:
        return None
    name = re.sub(r'^[:\-—\s]+', '', m2.group(1).strip()).strip()
    return name or None


def extract_chapter_name_from_heading(md_text, chapter_num):
    """Nome real do capítulo a partir do H1 inicial do corpo.

    Fallback para capítulos sem front matter `titulo` (ex.: Operação
    Prato cap 2, cujo .md começa direto com "# Operação Prato —
    Capítulo II: O Dossiê Precisa de uma Leitora"): o nome só existe
    nesse H1, que o strip remove — sem este fallback o nome não
    aparecia em lugar nenhum da página.

    Só aceita o H1 quando ele traz "Capítulo <n>" (arábico ou romano)
    seguido de separador e nome. H1s que são só o nome do capítulo
    (ex.: "# O Dente no Campo Magnético") NÃO viram H2: eles continuam
    intactos no corpo, que é onde o nome aparece nessas páginas.
    """
    m = re.match(r'^\s*---\s*\n.*?\n---\s*\n', md_text, flags=re.DOTALL)
    body_start = m.end() if m else 0
    body = md_text[body_start:]
    for line in body.splitlines():
        if not line.strip():
            continue
        if not line.startswith("# "):
            return None
        heading = line[2:].strip()
        roman = _to_roman(chapter_num)
        m2 = re.search(r'Cap[ií]tulo\s+(?:%d(?!\d)|%s(?![IVXLCDM\d]))\s*[:\-—]\s*(.+)$'
                       % (chapter_num, roman), heading)
        if not m2:
            return None
        return m2.group(1).strip() or None
    return None


def _to_roman(n):
    """Converte inteiro 1-3999 em numeral romano."""
    table = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
             (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
             (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = []
    for value, numeral in table:
        while n >= value:
            out.append(numeral)
            n -= value
    return "".join(out)


def strip_leading_title_heading(md_text, chapter_num, chapter_title, series_title):
    """Remove a primeira linha do corpo quando ela é um H1 de título.

    O template já renderiza H1 "Série — Capítulo N" + H2 (nome real)
    acima do corpo; quando o .md também começa com "# Série —
    Capítulo N: Nome", essa linha vira um segundo <h1> dentro de
    <div class="texto"> e o título aparece duas vezes na página.

    Remove SOMENTE a primeira linha não-vazia do corpo, e só quando:
      (a) o heading contém "Capítulo <n>" (arábico ou romano);
      (b) chapter_title não é None e está contido no heading;
      (c) o heading é EXATAMENTE o título da série.
    Nos demais casos (ex.: H1-título de capítulo sem chapter_title,
    que é o único lugar onde o nome aparece na página) devolve o
    texto intacto. O resto do .md sai byte-idêntico.
    """
    m = re.match(r'^\s*---\s*\n.*?\n---\s*\n', md_text, flags=re.DOTALL)
    body_start = m.end() if m else 0
    body = md_text[body_start:]
    # primeira linha não-vazia do corpo
    pos = 0
    line = None
    for line in body.splitlines(keepends=True):
        if line.strip():
            break
        pos += len(line)
    else:
        return md_text
    if not line.startswith("# "):
        return md_text
    heading = line[2:].strip()
    roman = _to_roman(chapter_num)
    if re.search(r'Cap[ií]tulo\s+(%d(?!\d)|%s(?![IVXLCDM\d]))' % (chapter_num, roman),
                 heading, flags=re.IGNORECASE):
        pass
    elif chapter_title is not None and chapter_title in heading:
        pass
    elif series_title is not None and heading == series_title.strip():
        pass
    else:
        return md_text
    # remove só essa linha (com a quebra de linha, se houver)
    return md_text[:body_start + pos] + md_text[body_start + pos + len(line):]


def generate_chapter_html(series_key, chapter_num):
    config = SERIES_CONFIG[series_key]
    series_title = config["title"]
    category = config["category"]
    total_chapters = config["chapters"]
    folder = config["folder"]
    prefix = config.get("chapter_prefix", "capitulo-")
    other_series = config.get("other_series", "operacao-prato")
    validator_slug = config.get("validator_slug", series_key)
    
    md_content = read_markdown_chapter(folder, chapter_num, prefix, series_title)
    if md_content is None:
        return None

    # Nome real do capítulo: primeiro do front matter `titulo` do .md,
    # depois do chapter_titles do config. Sem nome real, chapter_title é
    # None: o <title> não repete "Capítulo N" e o <h2> não é renderizado
    # (o padrão antigo gerava "...— Capítulo 2: Capítulo 2 — ZAMBRIA"
    # e um H2 "Capítulo 2" duplicando o H1).
    chapter_title = extract_chapter_name(md_content, chapter_num)
    if chapter_title is None and "chapter_titles" in config and chapter_num in config["chapter_titles"]:
        chapter_title = config["chapter_titles"][chapter_num]
    if chapter_title is None:
        # Capítulos sem front matter `titulo` (ex.: Operação Prato 2–6):
        # o nome está no H1 inicial do corpo; promove para H2 do
        # template (o strip abaixo remove o H1 do corpo, então o nome
        # passa a aparecer uma vez, como H2, em vez de zero vezes).
        chapter_title = extract_chapter_name_from_heading(md_content, chapter_num)
    
    sources = extract_sources(md_content)
    # O .md pode começar com um H1 de título ("# Série — Capítulo N:
    # Nome") que o template já renderiza como H1+H2 acima do corpo:
    # sem o strip, o título apareceria duas vezes na página.
    content_html = md_to_html(strip_leading_title_heading(
        md_content, chapter_num, chapter_title, series_title))
    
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
    
    # Build handlers for ALL series with content
    handlers = []
    for _, list_id, vslug in get_series_handlers():
        handlers.append(make_handler(vslug, list_id))
    
    handlers_js = '\n\n'.join(handlers)
    
    # Título da página e H2 só existem com nome real de capítulo.
    if chapter_title:
        page_title = f"{series_title} — Capítulo {chapter_num}: {chapter_title}"
        h2_html = f"<h2>{chapter_title}</h2>"
    else:
        page_title = f"{series_title} — Capítulo {chapter_num}"
        h2_html = ""

    # Complete HTML template
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-315ZM96F45"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-315ZM96F45');
</script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{page_title} — ZAMBRIA</title>
  <link rel="stylesheet" href="../style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4937131805632227" crossorigin="anonymous"></script>
  <style>
    /* === TEMPLATE v2.1 - btn-voltar CSS MOVED TO style.css === */
    .cite {{ font-size: 0.75rem; color: var(--muted-foreground); font-style: italic; }}
    .fontes-lista {{ font-size: 0.7rem; color: var(--muted-foreground); margin-top: 2rem; padding-top: 1rem; border-top: 1px solid var(--border); }}
    .fontes-lista h3 {{ font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 0.5rem; }}
    .fontes-lista ul {{ list-style: none; padding: 0; }}
    .fontes-lista li {{ margin-bottom: 0.3rem; }}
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
{h2_html}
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
    for _, list_id, vslug in get_series_handlers():
        handlers.append(make_handler(vslug, list_id))
    handlers_js = '\n\n'.join(handlers)
    
    # Complete index.html template
    index_html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-315ZM96F45"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-315ZM96F45');
</script>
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
