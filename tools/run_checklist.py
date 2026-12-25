import os
import re
import subprocess

print("=== CHECKLIST EXPANDIDO ===\n")

# 1. VALIDADOR LOCAL
result = subprocess.run(["node", "validate-site.js"], capture_output=True, text=True, cwd=r"C:/Users/erico/zambria.github.io")
for line in result.stdout.split('\n'):
    if "Status:" in line or "Erros:" in line or "Warnings:" in line:
        print(line)
print()

# 2. CONTEÚDO
low_count = 0
for f in sorted(os.listdir(r"C:/Users/erico/zambria.github.io/posts")):
    if f.endswith('.html'):
        filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
        with open(filepath, encoding='utf-8') as fp:
            content = fp.read()
        c = content.count('cap-paragrafo')
        if c < 50:
            print(f"  ⚠️ {f}: {c} parágrafos")
            low_count += 1
print(f"   Capítulos com <50 parágrafos: {low_count}")
print()

# 3. ARQUIVOS ÓRFÃOS
posts_files = sorted([f for f in os.listdir(r"C:/Users/erico/zambria.github.io/posts") if f.endswith('.html')])
with open(r"C:/Users/erico/zambria.github.io/index.html", encoding='utf-8') as f:
    index_content = f.read()
index_links = sorted(re.findall(r'capitulo-[^"]*\.html', index_content))
orphans = set(posts_files) - set(index_links)
print(f"3. ARQUIVOS ÓRFÃOS: {len(orphans)}")
print()

# 4. MARKDOWNS NOVOS
md_count = 0
for root, dirs, files in os.walk(r"C:/Users/erico/zambria.github.io/HISTÓRIAS ORIGINAIS"):
    for f in files:
        if f.endswith('.md'):
            md_count += 1
print(f"4. MARKDOWNS NOVOS: {md_count}")
print()

# 5. TAMANHOS HTML
small_count = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    size = os.path.getsize(filepath)
    if size < 51200:
        print(f"  ⚠️ {f}: {size} bytes")
        small_count += 1
print(f"   HTMLs <50KB: {small_count}")
print()

# 6. ID MISMATCH
mismatch_count = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    ids = sorted(re.findall(r'id="serie-([^"]*)"', content))
    handlers = sorted(re.findall(r"getElementById\('serie-([^']*)'\)", content))
    if ids != handlers:
        print(f"MISMATCH: {f}")
        mismatch_count += 1
print(f"6. ID MISMATCH: {mismatch_count}")
print()

# 7. LOOP EXCLUI PRÓPRIA SÉRIE
no_loop = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    if "startsWith('serie-')" not in content:
        no_loop += 1
print(f"7. SEM LOOP EXCLUSÃO: {no_loop}")
print()

# 8. IDs ASCII
acento_count = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    ids = re.findall(r'id="serie-([^"]*)"', content)
    for id_val in ids:
        if re.search(r'[áéíóúãõçêôà]', id_val):
            print(f"ACENTO EM ID: {f} - {id_val}")
            acento_count += 1
print(f"8. IDs COM ACENTO: {acento_count}")
print()

# 9. BTN VOLTAR
btn_issues = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    if content.count("btnVoltar.addEventListener") != 1:
        print(f"addEventListener faltando: {f}")
        btn_issues += 1
    if content.count("onclick.*index.html") != 1:
        # More precise check
        if 'onclick="window.location.href=\'../index.html\';"' not in content:
            print(f"onclick faltando: {f}")
            btn_issues += 1
print(f"9. BTN VOLTAR ISSUES: {btn_issues}")
print()

# 10. LINKS CONTEXTO
index_links_count = index_content.count('href="posts/capitulo-')
cap_posts_links = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    cap_posts_links += content.count('href="posts/capitulo-')
print(f"10. LINKS CONTEXTO:")
print(f"  Index posts/: {index_links_count}")
print(f"  Capítulos com posts/: {cap_posts_links}")
print()

# 11. NAVEGAÇÃO
print("11. NAVEGAÇÃO:")
for n in [1, 32, 65]:
    matching = [f for f in posts_files if f.startswith(f'capitulo-{n}-')]
    if matching:
        f = matching[0]
        filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
        with open(filepath, encoding='utf-8') as fp:
            content = fp.read()
        # Find nav-capitulos section
        nav_match = re.search(r'<nav class="nav-capitulos">.*?</nav>', content, re.DOTALL)
        if nav_match:
            print(f"  Cap {n}: {nav_match.group(0)[:200]}")
print()

# 12. SIDEBAR COLLAPSED
for f in ['index.html', 'posts/capitulo-1-6equj5.html']:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    count = content.count('aria-expanded="false"')
    print(f"12. {f}: {count} abas fechadas")
print()

# 13. BACKGROUND
bg_issues = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    if 'background-color: #0a0a0a' not in content:
        print(f"bg-color missing: {f}")
        bg_issues += 1
    if 'background-attachment: scroll' not in content:
        print(f"attachment missing: {f}")
        bg_issues += 1
print(f"13. BACKGROUND ISSUES: {bg_issues}")
print()

# 14. ANIMATION DELAY
anim_issues = 0
for f in posts_files:
    filepath = os.path.join(r"C:/Users/erico/zambria.github.io/posts", f)
    with open(filepath, encoding='utf-8') as fp:
        content = fp.read()
    if re.search(r"animationDelay.*'[0-9]*ms", content):
        anim_issues += 1
print(f"14. ANIMATION DELAY COM ASPAS SIMPLES: {anim_issues}")
print()

# 15. BG IMAGE LOCAL
bg_path = r"C:/Users/erico/zambria.github.io/bg-zambria.jpg"
print(f"15. BG IMAGE LOCAL: {'OK' if os.path.exists(bg_path) else 'MISSING'}")
print()

# 16. ADS
with open(r"C:/Users/erico/zambria.github.io/index.html", encoding='utf-8') as f:
    index_content = f.read()
with open(r"C:/Users/erico/zambria.github.io/posts/capitulo-1-6equj5.html", encoding='utf-8') as f:
    cap1_content = f.read()
print(f"16. ADS:")
print(f"  Index: {index_content.count('adsbygoogle')}")
print(f"  Cap 1: {cap1_content.count('adsbygoogle')}")