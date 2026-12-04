import re
from pathlib import Path

HISTORIAS_DIR = Path(r"C:/Users/erico/zambria.github.io/HISTÓRIAS ORIGINAIS")

# Test capitulo-5 a-biblioteca-dos-nomes-apagados
f = HISTORIAS_DIR / "a-biblioteca-dos-nomes-apagados" / "capitulo-5.md"
md = f.read_text(encoding="utf-8")

# Step 1: Remove front matter
html = md
html = re.sub(r"^\s*---\s*\n.*?\n---\s*\n", "", html, flags=re.DOTALL)
print("=== AFTER FRONT MATTER REMOVAL ===")
print(f"Length: {len(html)}")
print(f"First 500: {repr(html[:500])}")
print(f"Last 500: {repr(html[-500:])}")

# Check for --- in remaining content
print(f"\n--- count in remaining: {html.count('---')}")
# Find positions of ---
for i, m in enumerate(re.finditer(r'\n---\s*\n', html)):
    print(f"  --- at pos {m.start()}: {repr(html[m.start():m.start()+100])}")

# Step 2: Remove trailing
html2 = re.sub(r"\n---\s*\n## NOTA DO AUTOR.*$", "", html, flags=re.DOTALL)
print(f"\n=== AFTER NOTA DO AUTOR REMOVAL ===")
print(f"Length: {len(html2)}")

html3 = re.sub(r"\n---\s*\n.*$", "", html2, flags=re.DOTALL)
print(f"=== AFTER GENERIC TRAILING REMOVAL ===")
print(f"Length: {len(html3)}")
print(f"Last 500: {repr(html3[-500:])}")

# Now process normally
html3 = re.sub(r"^### (.*?)$", r"<h3>\1</h3>", html3, flags=re.MULTILINE)
html3 = re.sub(r"^## (.*?)$", r"<h2>\1</h2>", html3, flags=re.MULTILINE)
html3 = re.sub(r"^# (.*?)$", r"<h1>\1</h1>", html3, flags=re.MULTILINE)
html3 = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", html3)
html3 = re.sub(r"\*(.*?)\*", r"<em>\1</em>", html3)
html3 = re.sub(r"__(.*?)__", r"<strong>\1</strong>", html3)
html3 = re.sub(r"_(.*?)_", r"<em>\1</em>", html3)
paragraphs = html3.split("\n\n")
result = []
for p in paragraphs:
    p = p.strip()
    if not p:
        continue
    if p.startswith("<h") or p.startswith("<ul") or p.startswith("<ol") or p.startswith("<blockquote"):
        result.append(p)
    else:
        result.append(f'<div class="cap-paragrafo">{p}</div>')
print(f"\n=== FINAL cap-paragrafo COUNT: {len([r for r in result if 'cap-paragrafo' in r])}")
print(f"=== TOTAL RESULT ITEMS: {len(result)}")
for i, r in enumerate(result):
    if 'cap-paragrafo' in r:
        print(f"  Para {i}: {r[:100]}...")
    else:
        print(f"  Header {i}: {r[:100]}...")