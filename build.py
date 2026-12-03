#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, re, shutil
from pathlib import Path

ROOT = Path(r"C:/Users/erico/zambria.github.io")
POSTS_DIR = ROOT / "posts"
HISTORIAS_DIR = ROOT / "HISTÓRIAS ORIGINAIS"
SIDEBAR_JS = ROOT / "sidebar.js"
INDEX_HTML = ROOT / "index.html"
STYLE_CSS = ROOT / "style.css"

SERIES_CONFIG = {
    "operacao-prato": {"title": "Operação Prato", "category": "Operação Prato", "chapters": 6, "folder": "operacao-prato", "chapter_prefix": "capitulo-", "other_series": "continentes-perdidos", "validator_slug": "operacao-prato"},
    "varginha-1996": {"title": "Varginha 1996", "category": "Varginha 1996", "chapters": 1, "folder": "varginha-1996", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "varginha-1996"},
    "continentes-perdidos": {"title": "Continentes Perdidos", "category": "Continentes Perdidos", "chapters": 3, "folder": "continentes-perdidos", "chapter_prefix": "capitulo-", "chapter_titles": {1: "Atlântida — O Continente que Platão Disse Ter Existido", 2: "Lemúria — Origem, Localização, Evidências e Teorias do Continente Hipotético do Índico", 3: "Conexões, Comparações e Legado — Atlântida e Lemúria, o que Une e Separa os Dois Mitos"}, "other_series": "operacao-prato", "validator_slug": "continentes-perdidos"},
    "mapinguari": {"title": "Mapinguari", "category": "Criptozoologia", "chapters": 2, "folder": "mapinguari", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "mapinguari"},
    "civilizacao-amazonica-pre-colombiana": {"title": "Civilização Amazônica Pré-Colombiana", "category": "Arqueologia Proibida", "chapters": 1, "folder": "civilizacao-amazonica-pre-colombiana", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "civilizacao-amazonica-pre-colombiana"},
    "arquivo-inga": {"title": "Arquivo Inga", "category": "Arqueologia Proibida", "chapters": 1, "folder": "arquivo-inga", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "arquivo-inga"},
    "evento-tunguska-1908": {"title": "Evento Tunguska 1908", "category": "Fenômenos Inexplicáveis", "chapters": 1, "folder": "evento-tunguska-1908", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "evento-tunguska-1908"},
    "luzes-hessdalen": {"title": "Luzes de Hessdalen", "category": "Fenômenos Inexplicáveis", "chapters": 1, "folder": "luzes-hessdalen", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "luzes-hessdalen"},
    "projeto-blue-book-eua": {"title": "Projeto Blue Book EUA", "category": "Ufologia Internacional", "chapters": 1, "folder": "projeto-blue-book-eua", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "projeto-blue-book-eua"},
    "o-algoritmo-da-memoria": {"title": "O Algoritmo da Memória", "category": "O Arquiteto do Medo", "chapters": 4, "folder": "o-algoritmo-da-memoria", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "o-algoritmo-da-memoria"},
    "a-ultima-estacao": {"title": "A Última Estação", "category": "O Arquiteto do Medo", "chapters": 3, "folder": "a-ultima-estacao", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "a-ultima-estacao"},
    "o-homem-que-sonhava-numeros": {"title": "O Homem que Sonhava Números", "category": "O Arquiteto do Medo", "chapters": 5, "folder": "o-homem-que-sonhava-numeros", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "o-homem-que-sonhava-numeros"},
    "o-silencio-de-blackwood": {"title": "O Silêncio de Blackwood", "category": "O Arquiteto do Medo", "chapters": 6, "folder": "o-silencio-de-blackwood", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "o-silencio-de-blackwood"},
    "a-biblioteca-dos-nomes-apagados": {"title": "A Biblioteca dos Nomes Apagados", "category": "O Arquiteto do Medo", "chapters": 6, "folder": "a-biblioteca-dos-nomes-apagados", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "a-biblioteca-dos-nomes-apagados"},
    "colares-prato": {"title": "Colares 1977", "category": "O Arquiteto do Medo", "chapters": 6, "folder": "colares-prato", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "colares-1977"},
    "hora-oficial": {"title": "A Hora Oficial", "category": "O Arquiteto do Medo", "chapters": 6, "folder": "hora-oficial", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "hora-oficial"},
    "sinal-wow": {"title": "6EQUJ5", "category": "O Arquiteto do Medo", "chapters": 6, "folder": "sinal-wow", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "6equj5"},
    "a-luz-que-chama-pelo-nome": {"title": "A Luz que Chama pelo Nome", "category": "O Arquiteto do Medo", "chapters": 1, "folder": "a-luz-que-chama-pelo-nome", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "a-luz-que-chama-pelo-nome"},
    "o-cartorio-dos-vivos": {"title": "O Cartório dos Vivos", "category": "O Arquiteto do Medo", "chapters": 1, "folder": "o-cartorio-dos-vivos", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "o-cartorio-dos-vivos"},
    "valensole-1965": {"title": "Valensole 1965", "category": "O Arquiteto do Medo", "chapters": 2, "folder": "valensole-1965", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "valensole-1965"},
    "noite-dos-discos-voadores": {"title": "Noite dos Discos Voadores", "category": "O Arquiteto do Medo", "chapters": 1, "folder": "noite-dos-discos-voadores", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "noite-dos-discos-voadores"},
    "a-ultima-frequencia": {"title": "A Última Frequência", "category": "O Arquiteto do Medo", "chapters": 1, "folder": "a-ultima-frequencia", "chapter_prefix": "capitulo-", "other_series": "operacao-prato", "validator_slug": "a-ultima-frequencia"},
}}
print("Config written")
