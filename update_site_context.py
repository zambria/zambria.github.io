#!/usr/bin/env python3
import os
import json
import re
import glob
import subprocess
from datetime import datetime

os.chdir("C:/Users/erico/zambria.github.io")

output_lines = []
output_lines.append(f"# ZAMBRIA SITE CONTEXT — Atualizado em {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
output_lines.append("")

# 1. SERIES_CONFIG
output_lines.append("## 1. SERIES_CONFIG (Extraído de rebuild_all.py)")
try:
    with open('rebuild_all.py', 'r', encoding='utf-8') as f:
        content = f.read()
    start = content.find('SERIES_CONFIG = {')
    if start != -1:
        brace_count = 0
        end = start
        for i, ch in enumerate(content[start:], start):
            if ch == '{': brace_count += 1
            elif ch == '}': brace_count -= 1
            if brace_count == 0:
                end = i + 1
                break
        config_str = content[start:end]
        lines = config_str.split('\n')
        for line in lines[:80]:
            output_lines.append(line)
        if len(lines) > 80:
            output_lines.append(f'... ({len(lines)} linhas total)')
    else:
        output_lines.append("SERIES_CONFIG não encontrado")
except Exception as e:
    output_lines.append(f"Erro: {e}")

output_lines.append("")

# 2. VALIDADOR
output_lines.append("## 2. VALIDADOR — Regras Críticas (Extraído de validate-site.js)")
try:
    with open('validate-site.js', 'r', encoding='utf-8') as f:
        content = f.read()
    checks = re.findall(r'addError\([^)]+\)|addWarn\([^)]+\)', content)
    for c in checks[:30]:
        output_lines.append(f'- {c.strip()}')
    if len(checks) > 30:
        output_lines.append(f'... ({len(checks)} checks total)')
except Exception as e:
    output_lines.append(f"Erro: {e}")

output_lines.append("")

# 3. STATUS SITE
output_lines.append("## 3. STATUS SITE ATUAL (status-site.json)")
try:
    with open('agencia/integracao/status-site.json', 'r', encoding='utf-8') as f:
        output_lines.append(f.read())
except Exception as e:
    output_lines.append(f"ARQUIVO NÃO ENCONTRADO: {e}")

output_lines.append("")

# 4. HISTÓRIAS ORIGINAIS
output_lines.append("## 4. HISTÓRIAS ORIGINAIS — Pastas e Contagem de .mds")
historias_path = "HISTÓRIAS ORIGINAIS"
if os.path.exists(historias_path):
    for d in sorted(glob.glob(os.path.join(historias_path, "*/"))):
        count = len(glob.glob(os.path.join(d, "*.md")))
        output_lines.append(f"- {os.path.basename(d.rstrip('/'))}: {count} arquivos .md")
else:
    output_lines.append("Pasta não encontrada")

output_lines.append("")

# 5. POSTS GERADOS
output_lines.append("## 5. POSTS GERADOS — Contagem e Tamanhos")
posts = sorted(glob.glob("posts/capitulo-*.html"))
output_lines.append(f"- Total capítulos em posts/: {len(posts)}")
for f in posts:
    try:
        s = os.path.getsize(f)
        with open(f, 'r', encoding='utf-8') as fp:
            content = fp.read()
        c = content.count('cap-paragrafo')
        output_lines.append(f"  - {os.path.basename(f)}: {s} bytes, {c} parágrafos")
    except Exception as e:
        output_lines.append(f"  - {os.path.basename(f)}: erro ao ler ({e})")

output_lines.append("")

# 6. SUGESTÕES DE TEMA
output_lines.append("## 6. SUGESTÕES DE TEMA — Relatórios por Categoria")
sugestoes_path = "SUGESTÕES DE TEMA"
if os.path.exists(sugestoes_path):
    for d in sorted(glob.glob(os.path.join(sugestoes_path, "*/"))):
        count = len(glob.glob(os.path.join(d, "*.md")))
        output_lines.append(f"- {os.path.basename(d.rstrip('/'))}: {count} relatórios")
else:
    output_lines.append("Pasta não encontrada")

output_lines.append("")

# 7. LISTAS DE CONTROLE
output_lines.append("## 7. LISTAS DE CONTROLE (agencia/axxa/listas/)")
listas_path = "agencia/axxa/listas"
if os.path.exists(listas_path):
    for f in sorted(glob.glob(os.path.join(listas_path, "*.json"))):
        output_lines.append(f"### {os.path.basename(f)}")
        try:
            with open(f, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
            output_lines.append(json.dumps(data, ensure_ascii=False, indent=2))
        except Exception as e:
            output_lines.append(f"Erro ao ler JSON: {e}")
        output_lines.append("")
else:
    output_lines.append("Pasta não encontrada")

output_lines.append("")

# 8. CAIXA DE MENSAGENS
output_lines.append("## 8. CAIXA DE MENSAGENS — Estado das Filas")
caixa_path = "caixa-de-mensagens"
for subdir in ["entrada", "saida", "rejeitados", "arquivo"]:
    output_lines.append(f"### {subdir}/")
    full_path = os.path.join(caixa_path, subdir)
    if os.path.exists(full_path):
        files = os.listdir(full_path)
        if files:
            for f in sorted(files):
                full_f = os.path.join(full_path, f)
                stat = os.stat(full_f)
                output_lines.append(f"  {f} ({stat.st_size} bytes)")
        else:
            output_lines.append("  (vazio)")
    else:
        output_lines.append("  inexistente")
    output_lines.append("")

# 9. BG IMAGEM
output_lines.append("## 9. BG IMAGEM — Estado")
if os.path.exists("bg-zambria.jpg"):
    stat = os.stat("bg-zambria.jpg")
    output_lines.append(f"- bg-zambria.jpg: {stat.st_size} bytes")
else:
    output_lines.append("- bg-zambria.jpg: NÃO ENCONTRADO")

# Try curl
try:
    result = subprocess.run(["curl", "-sI", "https://zambria.github.io/bg-zambria.jpg"], 
                          capture_output=True, text=True, timeout=10)
    if result.stdout:
        output_lines.append(result.stdout.split('\n')[0])
except Exception as e:
    output_lines.append(f"Erro ao verificar live: {e}")

output_lines.append("")

# 10. GIT STATUS
output_lines.append("## 10. GIT STATUS — Últimos Commits")
try:
    result = subprocess.run(["git", "log", "--oneline", "-5"], 
                          capture_output=True, text=True, cwd="C:/Users/erico/zambria.github.io")
    if result.stdout:
        output_lines.append(result.stdout.strip())
    else:
        output_lines.append("(sem commits ou erro)")
except Exception as e:
    output_lines.append(f"Erro git: {e}")

output_lines.append("")
output_lines.append("---")
output_lines.append("*Fim do contexto. Agente: leia COMPLETO antes de decidir.*")

# Write to file
with open("SITE_CONTEXT.md", "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))

print("SITE_CONTEXT.md atualizado com sucesso.")
print(f"Total lines: {len(output_lines)}")