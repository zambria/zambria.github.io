#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Corrige erros do validate-site.js:
1. Adiciona handler serie-operacao-prato ao novo post (a-ultima-frequencia).
2. Corrige noite-dos-discos-voadores.html e o-cartorio-dos-vivos.html (pré-existentes):
   - btnVoltar com onclick fallback + listener JS
   - nav-capitulos
   - links sem prefixo posts/
   - handler da própria série
   - exclusão da própria série no loop genérico
   - handler operacao-prato
"""
import os
import re
import glob

ROOT = "C:/Users/erico/zambria.github.io"
POSTS_DIR = os.path.join(ROOT, "posts")

NEW_POST = os.path.join(POSTS_DIR, "capitulo-1-a-ultima-frequencia.html")

# ============================================================
# 1. Novo post: adicionar handler serie-operacao-prato
# ============================================================
with open(NEW_POST, "r", encoding="utf-8") as f:
    content = f.read()

# Verificar se já tem handler operacao-prato
if "getElementById(\"serie-operacao-prato\")" not in content and "getElementById('serie-operacao-prato')" not in content:
    # Inserir antes do fechamento do último </script>
    body_end = content.rfind("</body>")
    script_end = content.rfind("</script>", 0, body_end)
    op_handler = """  /* Handler da série Operação Prato (outra série) */
  const serieBtnOp = document.getElementById('serie-operacao-prato');
  const serieListaOp = document.getElementById('capitulos-operacao-prato');
  if (serieBtnOp && serieListaOp) {
    const serieItensOp = Array.from(serieListaOp.querySelectorAll('li'));
    function abrirSerieOp() { serieListaOp.style.display = 'block'; serieListaOp.style.visibility = 'visible'; void serieListaOp.offsetHeight; serieItensOp.forEach((li, idx) => { li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `${idx * 60}ms`; }); serieBtnOp.setAttribute('aria-expanded', 'true'); }
    function fecharSerieOp() { const ultimo = serieItensOp.length - 1; serieItensOp.forEach((li, idx) => { li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `${idx * 50}ms`; }); setTimeout(() => { serieListaOp.style.display = 'none'; serieListaOp.style.visibility = 'hidden'; serieItensOp.forEach(li => { li.style.animation = 'none'; }); }, ultimo * 50 + 200); serieBtnOp.setAttribute('aria-expanded', 'false'); }
    serieBtnOp.addEventListener('click', () => { const aberto = serieListaOp.style.display === 'block'; if (aberto) { fecharSerieOp(); } else { abrirSerieOp(); } });
    serieBtnOp.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); serieBtnOp.click(); } });
  }

"""
    if script_end != -1:
        content = content[:script_end] + op_handler + content[script_end:]
    else:
        content = content.replace("</body>", op_handler + "</body>")
    with open(NEW_POST, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Handler operacao-prato adicionado: {NEW_POST}")
else:
    print(f"Handler operacao-prato já existe: {NEW_POST}")

# ============================================================
# 2. Corrigir arquivos pré-existentes quebrados
# ============================================================
BROKEN = [
    os.path.join(POSTS_DIR, "capitulo-1-noite-dos-discos-voadores.html"),
    os.path.join(POSTS_DIR, "capitulo-1-o-cartorio-dos-vivos.html"),
]

for fp in BROKEN:
    with open(fp, "r", encoding="utf-8") as f:
        content = f.read()
    orig = content

    # Extrair slug do nome do arquivo
    m = re.search(r"capitulo-\d+-(.+)\.html", os.path.basename(fp))
    slug = m.group(1) if m else ""
    serie_id = f"serie-{slug}"
    serie_list_id = f"capitulos-{slug}"
    js_var = "serieBtn" + "".join(w.capitalize() for w in slug.split("-"))

    # 2a. Corrigir links com prefixo posts/ -> remover prefixo
    content = content.replace('href="posts/', 'href="')

    # 2b. Adicionar btnVoltar com onclick fallback se não existir
    if "btnVoltar" not in content:
        # Inserir antes de </main>
        content = content.replace("</main>",
            '<button class="btn-voltar" id="btnVoltar" onclick="window.location.href=\'../index.html\';">← Voltar ao início</button>\n</main>')

    # 2c. Adicionar nav-capitulos se não existir (antes do </article>)
    if "nav-capitulos" not in content:
        content = content.replace("</article>",
            '<nav class="nav-capitulos"><span class="nav-anterior" style="opacity: 0.5;">← Capítulo Anterior</span><span class="nav-proximo" style="opacity: 0.5;">Próximo Capítulo →</span></nav>\n</article>')

    # 2d. Adicionar listener JS para btnVoltar se não existir
    if "btnVoltar.*addEventListener" not in content and "btnVoltar.addEventListener" not in content:
        body_end = content.rfind("</body>")
        script_end = content.rfind("</script>", 0, body_end)
        btn_listener = """
  const btnVoltar = document.getElementById('btnVoltar');
  if (btnVoltar) {
    btnVoltar.addEventListener('click', () => {
      window.location.href = '../index.html';
    });
  }
"""
        if script_end != -1:
            content = content[:script_end] + btn_listener + content[script_end:]
        else:
            content = content.replace("</body>", btn_listener + "</body>")

    # 2e. Garantir que o loop genérico exclui séries (startsWith 'serie-')
    if "startsWith('serie-')" not in content and 'startsWith("serie-")' not in content:
        # Adicionar a exclusão no loop genérico de categorias
        # Procurar por if (!lista || !lista.classList.contains('lista-topicos')) return;
        if "if (!lista || !lista.classList.contains('lista-topicos')) return;" in content:
            content = content.replace(
                "if (!lista || !lista.classList.contains('lista-topicos')) return;",
                "if (!lista || !lista.classList.contains('lista-topicos')) return;\n    if (titulo.id.startsWith('serie-')) return;"
            )

    # 2f. Adicionar handler da própria série se não existir
    if f"getElementById(\"{serie_id}\")" not in content and f"getElementById('{serie_id}')" not in content:
        body_end = content.rfind("</body>")
        script_end = content.rfind("</script>", 0, body_end)
        own_handler = f"""  /* Handler da série {slug} */
  const {js_var} = document.getElementById('{serie_id}');
  const {js_var}Lista = document.getElementById('{serie_list_id}');
  if ({js_var} && {js_var}Lista) {{
    const {js_var}Itens = Array.from({js_var}Lista.querySelectorAll('li'));
    function abrirSerie{js_var}() {{ {js_var}Lista.style.display = 'block'; {js_var}Lista.style.visibility = 'visible'; void {js_var}Lista.offsetHeight; {js_var}Itens.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `${{idx * 60}}ms`; }}); {js_var}.setAttribute('aria-expanded', 'true'); }}
    function fecharSerie{js_var}() {{ const ultimo = {js_var}Itens.length - 1; {js_var}Itens.forEach((li, idx) => {{ li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `${{idx * 50}}ms`; }}); setTimeout(() => {{ {js_var}Lista.style.display = 'none'; {js_var}Lista.style.visibility = 'hidden'; {js_var}Itens.forEach(li => {{ li.style.animation = 'none'; }}); }}, ultimo * 50 + 200); {js_var}.setAttribute('aria-expanded', 'false'); }}
    {js_var}.addEventListener('click', () => {{ const aberto = {js_var}Lista.style.display === 'block'; if (aberto) {{ fecharSerie{js_var}(); }} else {{ abrirSerie{js_var}(); }} }});
    {js_var}.addEventListener('keydown', (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); {js_var}.click(); }} }});
  }}

"""
        if script_end != -1:
            content = content[:script_end] + own_handler + content[script_end:]
        else:
            content = content.replace("</body>", own_handler + "</body>")

    # 2g. Adicionar handler operacao-prato se não existir
    if "getElementById(\"serie-operacao-prato\")" not in content and "getElementById('serie-operacao-prato')" not in content:
        body_end = content.rfind("</body>")
        script_end = content.rfind("</script>", 0, body_end)
        op_handler = """  /* Handler da série Operação Prato (outra série) */
  const serieBtnOp = document.getElementById('serie-operacao-prato');
  const serieListaOp = document.getElementById('capitulos-operacao-prato');
  if (serieBtnOp && serieListaOp) {
    const serieItensOp = Array.from(serieListaOp.querySelectorAll('li'));
    function abrirSerieOp() { serieListaOp.style.display = 'block'; serieListaOp.style.visibility = 'visible'; void serieListaOp.offsetHeight; serieItensOp.forEach((li, idx) => { li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeIn 0.3s ease forwards'; li.style.animationDelay = `${idx * 60}ms`; }); serieBtnOp.setAttribute('aria-expanded', 'true'); }
    function fecharSerieOp() { const ultimo = serieItensOp.length - 1; serieItensOp.forEach((li, idx) => { li.style.animation = 'none'; li.offsetHeight; li.style.animation = 'slideFadeOut 0.2s ease forwards'; li.style.animationDelay = `${idx * 50}ms`; }); setTimeout(() => { serieListaOp.style.display = 'none'; serieListaOp.style.visibility = 'hidden'; serieItensOp.forEach(li => { li.style.animation = 'none'; }); }, ultimo * 50 + 200); serieBtnOp.setAttribute('aria-expanded', 'false'); }
    serieBtnOp.addEventListener('click', () => { const aberto = serieListaOp.style.display === 'block'; if (aberto) { fecharSerieOp(); } else { abrirSerieOp(); } });
    serieBtnOp.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); serieBtnOp.click(); } });
  }

"""
        if script_end != -1:
            content = content[:script_end] + op_handler + content[script_end:]
        else:
            content = content.replace("</body>", op_handler + "</body>")

    if content != orig:
        with open(fp, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Corrigido: {fp}")
    else:
        print(f"Sem alterações: {fp}")

print("\nCorreções concluídas.")
