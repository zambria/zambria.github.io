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
    'colares-prato': 'capitulos-colares-1977',
    'hora-oficial': 'capitulos-hora-oficial',
    'sinal-wow': 'capitulos-6equj5',
    'a-luz-que-chama-pelo-nome': 'capitulos-a-luz-que-chama-pelo-nome',
    'o-cartorio-dos-vivos': 'capitulos-o-cartorio-dos-vivos',
    'valensole-1965': 'capitulos-valensole-1965',
    'noite-dos-discos-voadores': 'capitulos-noite-dos-discos-voadores',
    'a-ultima-frequencia': 'capitulos-a-ultima-frequencia',
}

# Filename to series_key mapping
FILENAME_TO_SERIES = {
    '6equj5': 'sinal-wow',
    'a-biblioteca-dos-nomes-apagados': 'a-biblioteca-dos-nomes-apagados',
    'a-hora-oficial': 'hora-oficial',
    'a-luz-que-chama-pelo-nome': 'a-luz-que-chama-pelo-nome',
    'a-ultima-estacao': 'a-ultima-estacao',
    'a-ultima-frequencia': 'a-ultima-frequencia',
    'arquivo-inga': 'arquivo-inga',
    'civilizacao-amazonica-pre-colombiana': 'civilizacao-amazonica-pre-colombiana',
    'colares-1977': 'colares-prato',
    'continentes-perdidos': 'continentes-perdidos',
    'evento-tunguska-1908': 'evento-tunguska-1908',
    'luzes-de-hessdalen': 'luzes-hessdalen',
    'mapinguari': 'mapinguari',
    'noite-dos-discos-voadores': 'noite-dos-discos-voadores',
    'o-algoritmo-da-memoria': 'o-algoritmo-da-memoria',
    'o-cartorio-dos-vivos': 'o-cartorio-dos-vivos',
    'o-homem-que-sonhava-numeros': 'o-homem-que-sonhava-numeros',
    'o-silencio-de-blackwood': 'o-silencio-de-blackwood',
    'operacao-prato': 'operacao-prato',
    'projeto-blue-book-eua': 'projeto-blue-book-eua',
    'valensole-1965': 'valensole-1965',
    'varginha-1996': 'varginha-1996',
}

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
    'colares-prato': 'capitulos-colares-1977',
    'hora-oficial': 'capitulos-hora-oficial',
    'sinal-wow': 'capitulos-6equj5',
    'a-luz-que-chama-pelo-nome': 'capitulos-a-luz-que-chama-pelo-nome',
    'o-cartorio-dos-vivos': 'capitulos-o-cartorio-dos-vivos',
    'valensole-1965': 'capitulos-valensole-1965',
    'noite-dos-discos-voadores': 'capitulos-noite-dos-discos-voadores',
    'a-ultima-frequencia': 'capitulos-a-ultima-frequencia',
}

def make_handler(validator_slug, list_id):
    safe = validator_slug.replace('-', '').replace('ó','o').replace('á','a').replace('é','e').replace('í','i').replace('ú','u').replace('ã','a').replace('ç','c').replace('ê','e').replace('ô','o').replace('à','a').replace('õ','o')
    return f'''  /* Handler da série {validator_slug} */
  const serieBtn{safe} = document.getElementById('{validator_slug}');
  const serieLista{safe} = document.getElementById('{list_id}');
  if (serieBtn{safe} && serieLista{safe}) {{
    const serieItens{safe} = Array.from(serieLista{safe}.querySelectorAll('li'));
    function abrirSerie{safe}() {{ serieLista{safe}.style.display = 'block'; serieLista{safe}.style.visibility = 'visible'; void serieLista{safe}.offsetHeight; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `\${{idx * 60}}ms`; }}); serieBtn{safe}.setAttribute('aria-expanded', 'true'); }}
    function fecharSerie{safe}() {{ const ultimo = serieItens{safe}.length - 1; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `\${{idx * 50}}ms`; }}); setTimeout(() => {{ serieLista{safe}.style.display = 'none'; serieLista{safe}.style.visibility = 'hidden'; serieItens{safe}.forEach(li => {{ li.style.animation = 'none'; }}); }}, ultimo * 50 + 200); serieBtn{safe}.setAttribute('aria-expanded', 'false'); }}
    serieBtn{safe}.addEventListener('click', () => {{ const aberto = serieLista{safe}.style.display === 'block'; if (aberto) {{ fecharSerie{safe}(); }} else {{ abrirSerie{safe}(); }} }});
    serieBtn{safe}.addEventListener('keydown', (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); serieBtn{safe}.click(); }} }});
  }}'''

def get_handler_for_file(filename):
    """Extract series key from filename and return appropriate handler."""
    match = re.match(r'capitulo-\d+-(.+)\.html', filename)
    if not match:
        return None
    slug = match.group(1)
    series_key = FILENAME_TO_SERIES.get(slug)
    if not series_key:
        return None
    validator_slug = VALIDATOR_SLUGS.get(series_key, series_key)
    list_id = SERIES_LIST_IDS.get(series_key, f'capitulos-{series_key}')
    return make_handler(validator_slug, SERIES_LIST_IDS.get(series_key, f'capitulos-{series_key}'))

# Build all handlers
all_series = [
    ('operacao-prato', 'capitulos-operacao-prato', 'operacao-prato'),
    ('varginha-1996', 'capitulos-varginha-1996', 'varginha-1996'),
    ('continentes-perdidos', 'capitulos-continentes-perdidos', 'continentes-perdidos'),
    ('mapinguari', 'capitulos-mapinguari', 'mapinguari'),
    ('civilizacao-amazonica-pre-colombiana', 'capitulos-civilizacao-amazonica-pre-colombiana', 'civilizacao-amazonica-pre-colombiana'),
    ('arquivo-inga', 'capitulos-arquivo-inga', 'arquivo-inga'),
    ('evento-tunguska-1908', 'capitulos-evento-tunguska-1908', 'evento-tunguska-1908'),
    ('luzes-hessdalen', 'capitulos-luzes-hessdalen', 'luzes-hessdalen'),
    ('projeto-blue-book-eua', 'capitulos-projeto-blue-book-eua', 'projeto-blue-book-eua'),
    ('o-algoritmo-da-memoria', 'capitulos-o-algoritmo-da-memoria', 'o-algoritmo-da-memoria'),
    ('a-ultima-estacao', 'capitulos-a-ultima-estacao', 'a-ultima-estacao'),
    ('o-homem-que-sonhava-numeros', 'capitulos-o-homem-que-sonhava-numeros', 'o-homem-que-sonhava-numeros'),
    ('o-silencio-de-blackwood', 'capitulos-o-silencio-de-blackwood', 'o-silencio-de-blackwood'),
    ('a-biblioteca-dos-nomes-apagados', 'capitulos-a-biblioteca-dos-nomes-apagados', 'a-biblioteca-dos-nomes-apagados'),
    ('colares-prato', 'capitulos-colares-1977', 'colares-1977'),
    ('hora-oficial', 'capitulos-hora-oficial', 'hora-oficial'),
    ('sinal-wow', 'capitulos-6equj5', '6equj5'),
    ('a-luz-que-chama-pelo-nome', 'capitulos-a-luz-que-chama-pelo-nome', 'a-luz-que-chama-pelo-nome'),
    ('o-cartorio-dos-vivos', 'capitulos-o-cartorio-dos-vivos', 'o-cartorio-dos-vivos'),
    ('valensole-1965', 'capitulos-valensole-1965', 'valensole-1965'),
    ('noite-dos-discos-voadores', 'capitulos-noite-dos-discos-voadores', 'noite-dos-discos-voadores'),
    ('a-ultima-frequencia', 'capitulos-a-ultima-frequencia', 'a-ultima-frequencia'),
]

def make_handler(validator_slug, list_id):
    safe = validator_slug.replace('-', '').replace('ó','o').replace('á','a').replace('é','e').replace('í','i').replace('ú','u').replace('ã','a').replace('ç','c').replace('ê','e').replace('ô','o').replace('à','a').replace('õ','o')
    return f'''  /* Handler da série {validator_slug} */
  const serieBtn{safe} = document.getElementById('{validator_slug}');
  const serieLista{safe} = document.getElementById('{list_id}');
  if (serieBtn{safe} && serieLista{safe}) {{
    const serieItens{safe} = Array.from(serieLista{safe}.querySelectorAll('li'));
    function abrirSerie{safe}() {{ serieLista{safe}.style.display = 'block'; serieLista{safe}.style.visibility = 'visible'; void serieLista{safe}.offsetHeight; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `\${{idx * 60}}ms`; }}); serieBtn{safe}.setAttribute('aria-expanded', 'true'); }}
    function fecharSerie{safe}() {{ const ultimo = serieItens{safe}.length - 1; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `\${{idx * 50}}ms`; }}); setTimeout(() => {{ serieLista{safe}.style.display = 'none'; serieLista{safe}.style.visibility = 'hidden'; serieItens{safe}.forEach(li => {{ li.style.animation = 'none'; }}); }}, ultimo * 50 + 200); serieBtn{safe}.setAttribute('aria-expanded', 'false'); }}
    serieBtn{safe}.addEventListener('click', () => {{ const aberto = serieLista{safe}.style.display === 'block'; if (aberto) {{ fecharSerie{safe}(); }} else {{ abrirSerie{safe}(); }} }});
    serieBtn{safe}.addEventListener('keydown', (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); serieBtn{safe}.click(); }} }});
  }}'''

all_handlers = [make_handler(vslug, lid) for _, lid, vslug in all_series]
handlers_js = '\n\n'.join(all_handlers)

# Base JS template
base_js = r'''  /* Toggle sidebar principal */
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

{handlers}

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

full_js = base_js.format(handlers=handlers_js)

POSTS_DIR = Path('posts')
for html_file in POSTS_DIR.glob('*.html'):
    content = html_file.read_text(encoding='utf-8')
    # Replace the script section at the end
    pattern = r'<script src="\.\./sidebar\.js"></script>\s*</body>\s*</html>'
    replacement = full_js
    new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    if new_content != content:
        html_file.write_text(new_content, encoding='utf-8')
        print(f'Updated: {html_file.name}')
    else:
        print(f'No change: {html_file.name}')

print('Done!')