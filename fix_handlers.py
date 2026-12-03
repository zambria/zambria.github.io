import re
from pathlib import Path

POSTS_DIR = Path('posts')

def make_handler(series_id, list_id):
    safe = series_id.replace('-', '').replace('ó','o').replace('á','a').replace('é','e').replace('í','i').replace('ú','u').replace('ã','a').replace('ç','c').replace('ê','e').replace('ô','o').replace('à','a').replace('õ','o')
    return '''  /* Handler da série {series_id} */
  const serieBtn{safe} = document.getElementById('{series_id}');
  const serieLista{safe} = document.getElementById('{list_id}');
  if (serieBtn{safe} && serieLista{safe}) {{
    const serieItens{safe} = Array.from(serieLista{safe}.querySelectorAll('li'));
    function abrirSerie{safe}() {{ serieLista{safe}.style.display = 'block'; serieLista{safe}.style.visibility = 'visible'; void serieLista{safe}.offsetHeight; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `\${{idx * 60}}ms`; }}); serieBtn{safe}.setAttribute('aria-expanded', 'true'); }}
    function fecharSerie{safe}() {{ const ultimo = serieItens{safe}.length - 1; serieItens{safe}.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `\${{idx * 50}}ms`; }}); setTimeout(() => {{ serieLista{safe}.style.display = 'none'; serieLista{safe}.style.visibility = 'hidden'; serieItens{safe}.forEach(li => {{ li.style.animation = 'none'; }}); }}, ultimo * 50 + 200); serieBtn{safe}.setAttribute('aria-expanded', 'false'); }}
    serieBtn{safe}.addEventListener('click', () => {{ const aberto = serieLista{safe}.style.display === 'block'; if (aberto) {{ fecharSerie{safe}(); }} else {{ abrirSerie{safe}(); }} }});
    serieBtn{safe}.addEventListener('keydown', (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); serieBtn{safe}.click(); }} }});
  }}'''.format(series_id=series_id, safe=safe, list_id=list_id)

all_series = [
    ('operacao-prato', 'capitulos-operacao-prato'),
    ('varginha-1996', 'capitulos-varginha-1996'),
    ('continentes-perdidos', 'capitulos-continentes-perdidos'),
    ('mapinguari', 'capitulos-mapinguari'),
    ('civilizacao-amazonica-pre-colombiana', 'capitulos-civilizacao-amazonica-pre-colombiana'),
    ('arquivo-inga', 'capitulos-arquivo-inga'),
    ('evento-tunguska-1908', 'capitulos-evento-tunguska-1908'),
    ('luzes-hessdalen', 'capitulos-luzes-hessdalen'),
    ('projeto-blue-book-eua', 'capitulos-projeto-blue-book-eua'),
    ('o-algoritmo-da-memoria', 'capitulos-o-algoritmo-da-memoria'),
    ('a-ultima-estacao', 'capitulos-a-ultima-estacao'),
    ('o-homem-que-sonhava-numeros', 'capitulos-o-homem-que-sonhava-numeros'),
    ('o-silencio-de-blackwood', 'capitulos-o-silencio-de-blackwood'),
    ('a-biblioteca-dos-nomes-apagados', 'capitulos-a-biblioteca-dos-nomes-apagados'),
    ('colares-prato', 'capitulos-colares-prato'),
    ('hora-oficial', 'capitulos-hora-oficial'),
    ('sinal-wow', 'capitulos-sinal-wow'),
    ('a-luz-que-chama-pelo-nome', 'capitulos-a-luz-que-chama-pelo-nome'),
    ('o-cartorio-dos-vivos', 'capitulos-o-cartorio-dos-vivos'),
    ('valensole-1965', 'capitulos-valensole-1965'),
    ('noite-dos-discos-voadores', 'capitulos-noite-dos-discos-voadores'),
    ('a-ultima-frequencia', 'capitulos-a-ultima-frequencia'),
]

handlers_js = '\n\n'.join(make_handler(sid, lid) for sid, lid in all_series)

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
    # Replace the sidebar.js script tag with full inline script
    pattern = r'<script src="\.\./sidebar\.js"></script>\s*</body>\s*</html>'
    replacement = full_js
    new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    if new_content != content:
        html_file.write_text(new_content, encoding='utf-8')
        print(f'Updated: {html_file.name}')
    else:
        print(f'No change: {html_file.name}')

print('Done!')