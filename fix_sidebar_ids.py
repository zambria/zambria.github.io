import re
from pathlib import Path

POSTS_DIR = Path('posts')

# Mapping from series key to validator_slug
VALIDATOR_SLUGS = {
    'operacao-prato': 'operacao-prato',
    'varginha-1996': 'varginha-1996',
    'continentes-perdidos': 'continentes-perdidos',
    'mapinguari': 'mapinguari',
    'civilizacao-amazonica-pre-colombiana': 'civilizacao-amazonica-pre-colombiana',
    'arquivo-inga': 'arquivo-inga',
    'evento-tunguska-1908': 'evento-tunguska-1908',
    'luzes-hessdalen': 'luzes-hessdalen',
    'projeto-blue-book-eua': 'projeto-blue-book-eua',
    'o-algoritmo-da-memoria': 'o-algoritmo-da-memoria',
    'a-ultima-estacao': 'a-ultima-estacao',
    'o-homem-que-sonhava-numeros': 'o-homem-que-sonhava-numeros',
    'o-silencio-de-blackwood': 'o-silencio-de-blackwood',
    'a-biblioteca-dos-nomes-apagados': 'a-biblioteca-dos-nomes-apagados',
    'colares-prato': 'colares-1977',
    'hora-oficial': 'hora-oficial',
    'sinal-wow': '6equj5',
    'a-luz-que-chama-pelo-nome': 'a-luz-que-chama-pelo-nome',
    'o-cartorio-dos-vivos': 'o-cartorio-dos-vivos',
    'valensole-1965': 'valensole-1965',
    'noite-dos-discos-voadores': 'noite-dos-discos-voadores',
    'a-ultima-frequencia': 'a-ultima-frequencia',
}

# Series ID to list ID mapping
SERIES_LIST_IDS = {
    'operacao-prato': 'capitulos-operacao-prato',
    'varginha-1996': 'capitulos-varginha-1996',
    'continentes-perdidos': 'capitulos-continentes-perdidos',
    'mapinguari': 'capitulos-mapinguari',
    'civilizacao-amazonica-pre-colombiana': 'capitulos-civilizacao-amazonica-pre-colombiana',
    'arquivo-inga': 'capitulos-arquivo-inga',
    'evento-tunguska-1908': 'capitulos-evento-tunguska-1908',
    'luzes-hessdalen': 'capitulos-luzes-hessdalen',
    'projeto-blue-book-eua': 'capitulos-projeto-blue-book-eua',
    'o-algoritmo-da-memoria': 'capitulos-o-algoritmo-da-memoria',
    'a-ultima-estacao': 'capitulos-a-ultima-estacao',
    'o-homem-que-sonhava-numeros': 'capitulos-o-homem-que-sonhava-numeros',
    'o-silencio-de-blackwood': 'capitulos-o-silencio-de-blackwood',
    'a-biblioteca-dos-nomes-apagados': 'capitulos-a-biblioteca-dos-nomes-apagados',
    'colares-prato': 'capitulos-colares-prato',
    'hora-oficial': 'capitulos-hora-oficial',
    'sinal-wow': 'capitulos-sinal-wow',
    'a-luz-que-chama-pelo-nome': 'capitulos-a-luz-que-chama-pelo-nome',
    'o-cartorio-dos-vivos': 'capitulos-o-cartorio-dos-vivos',
    'valensole-1965': 'capitulos-valensole-1965',
    'noite-dos-discos-voadores': 'capitulos-noite-dos-discos-voadores',
    'a-ultima-frequencia': 'capitulos-a-ultima-frequencia',
}

def fix_sidebar_ids(html_file):
    """Fix sidebar IDs to use validator_slug."""
    content = html_file.read_text(encoding='utf-8')
    
    # Fix sidebar series IDs and list IDs
    for series_key, validator_slug in VALIDATOR_SLUGS.items():
        list_id = SERIES_LIST_IDS.get(series_key, f'capitulos-{series_key}')
        
        # Fix series button ID
        content = content.replace(
            f'id="serie-{series_key}"',
            f'id="serie-{validator_slug}"'
        )
        content = content.replace(
            f"id='serie-{series_key}'",
            f"id='serie-{validator_slug}'"
        )
        
        # Fix list ID
        content = content.replace(
            f'id="capitulos-{series_key.replace("-", "-")}"',
            f'id="{list_id}"'
        )
        content = content.replace(
            f'id="capitulos-{series_key}"',
            f'id="{list_id}"'
        )
    
    # Also fix any remaining serie-sinal-wow to serie-6equj5
    content = content.replace('id="serie-sinal-wow"', 'id="serie-6equj5"')
    content = content.replace('id="capitulos-sinal-wow"', 'id="capitulos-6equj5"')
    
    html_file.write_text(content, encoding='utf-8')

# Process all HTML files
POSTS_DIR = Path('posts')
for html_file in POSTS_DIR.glob('*.html'):
    fix_sidebar_ids(html_file)
    print(f'Fixed: {html_file.name}')

print('Done!')