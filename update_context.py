#!/usr/bin/env python3
import re
import os
import subprocess
import json
from datetime import datetime

output_lines = []
output_lines.append(f"# ZAMBRIA SITE CONTEXT — Atualizado em {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
output_lines.append("")

# 1. SERIES_CONFIG
output_lines.append("## 1. SERIES_CONFIG (Extraído de rebuild_all.py)")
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
        output_lines.append(f"... ({len(lines)} linhas total)")

output_lines.append("")

# 2. VALIDADOR
output_lines.append("## 2. VALIDADOR — Regras Críticas (Extraído de validate-site.js)")
with open('validate-site.js', 'r', encoding='utf-8') as f:
    content = f.read()
checks = re.findall(r'addError\([^)]+\)|addWarn\([^)]+\)', content)
for c in checks[:30]:
    output_lines.append(f"- {c.strip()}")
if len(checks) > 30:
    output_lines.append(f"... ({len(checks)} checks total)")

output_lines.append("")

# 3. STATUS SITE
output_lines.append("## 3. STATUS SITE ATUAL (status-site.json)")
status_path = 'agencia/integracao/status-site.json'
if os.path.exists(status_path):
    with open(status_path, 'r', encoding='utf-8') as f:
        output_lines.append(f.read())
else:
    output_lines.append("ARQUIVO NÃO ENCONTRADO")

output_lines.append("")

# 4. HISTÓRIAS ORIGINAIS
output_lines.append("## 4. HISTÓRIAS ORIGINAIS — Pastas e Contagem de .mds")
historias_dir = "HISTÓRIAS ORIGINAIS"
if os.path.exists(historias_dir):
    for d in sorted(os.listdir(historias_dir)):
        dpath = os.path.join(historias_dir, d)
        if os.path.isdir(dpath):
            count = len([f for f in os.listdir(dpath) if f.endswith('.md')])
            output_lines.append(f"- {d}: {count} arquivos .md")
else:
    output_lines.append("PASTA NÃO ENCONTRADA")

output_lines.append("")

# 5. POSTS GERADOS
output_lines.append("## 5. POSTS GERADOS — Contagem e Tamanhos")
posts_dir = "posts"
if os.path.exists(posts_dir):
    chapters = sorted([f for f in os.listdir(posts_dir) if f.startswith('capitulo-') and f.endswith('.html')])
    output_lines.append(f"- Total capítulos em posts/: {len(chapters)}")
    for f in chapters:
        fpath = os.path.join(posts_dir, f)
        s = os.path.getsize(fpath)
        with open(fpath, 'r', encoding='utf-8') as fp:
            content = fp.read()
            c = content.count('cap-paragrafo')
        output_lines.append(f"  - {f}: {s} bytes, {c} parágrafos")
else:
    output_lines.append("PASTA NÃO ENCONTRADA")

output_lines.append("")

# 6. SUGESTÕES DE TEMA
output_lines.append("## 6. SUGESTÕES DE TEMA — Relatórios por Categoria")
sugestoes_dir = "SUGESTÕES DE TEMA"
if os.path.exists(sugestoes_dir):
    for d in sorted(os.listdir(sugestoes_dir)):
        dpath = os.path.join(sugestoes_dir, d)
        if os.path.isdir(dpath):
            count = len([f for f in os.listdir(dpath) if f.endswith('.md')])
            output_lines.append(f"- {d}: {count} relatórios")
else:
    output_lines.append("PASTA NÃO ENCONTRADA")

output_lines.append("")

# 7. LISTAS DE CONTROLE
output_lines.append("## 7. LISTAS DE CONTROLE (agencia/axxa/listas/)")
listas_dir = "agencia/axxa/listas"
if os.path.exists(listas_dir):
    for f in sorted(os.listdir(listas_dir)):
        if f.endswith('.json'):
            fpath = os.path.join(listas_dir, f)
            output_lines.append(f"### {f}")
            try:
                with open(fpath, 'r', encoding='utf-8') as fp:
                    data = json.load(fp)
                output_lines.append(json.dumps(data, ensure_ascii=False, indent=2))
            except:
                with open(fpath, 'r', encoding='utf-8') as fp:
                    output_lines.append(fp.read())
            output_lines.append("")
else:
    output_lines.append("PASTA NÃO ENCONTRADA")

output_lines.append("")

# 8. CAIXA DE MENSAGENS
output_lines.append("## 8. CAIXA DE MENSAGENS — Estado das Filas")
caixa_dir = "caixa-de-mensagens"
for subdir in ['entrada', 'saida', 'rejeitados', 'arquivo']:
    output_lines.append(f"### {subdir}/")
    subpath = os.path.join(caixa_dir, subdir)
    if os.path.exists(subpath):
        files = os.listdir(subpath)
        if files:
            for f in sorted(files):
                fpath = os.path.join(subpath, f)
                stat = os.stat(fpath)
                output_lines.append(f"- {f} ({stat.st_size} bytes)")
        else:
            output_lines.append("vazia")
    else:
        output_lines.append("inexistente")
    output_lines.append("")

# 9. BG IMAGEM
output_lines.append("## 9. BG IMAGEM — Estado")
bg_path = "bg-zambria.jpg"
if os.path.exists(bg_path):
    stat = os.stat(bg_path)
    output_lines.append(f"- bg-zambria.jpg: {stat.st_size} bytes")
    try:
        result = subprocess.run(['curl', '-sI', 'https://zambria.github.io/bg-zambria.jpg'], 
                               capture_output=True, text=True, timeout=10)
        if result.stdout:
            output_lines.append(result.stdout.split('\n')[0])
    except:
        output_lines.append("- Live check falhou")
else:
    output_lines.append("- bg-zambria.jpg: NÃO ENCONTRADO")

output_lines.append("")

# 10. GIT STATUS
output_lines.append("## 10. GIT STATUS — Últimos Commits")
try:
    result = subprocess.run(['git', 'log', '--oneline', '-5'], 
                           capture_output=True, text=True, cwd='.')
    if result.stdout:
        for line in result.stdout.strip().split('\n'):
            output_lines.append(line)
    else:
        output_lines.append("Nenhum commit")
except:
    output_lines.append("Git não disponível")

output_lines.append("")
output_lines.append("---")
output_lines.append("*Fim do contexto. Agente: leia COMPLETO antes de decidir.*")

with open('SITE_CONTEXT.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output_lines))

print("SITE_CONTEXT.md atualizado com sucesso.")