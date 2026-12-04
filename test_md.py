import re
from pathlib import Path

HISTORIAS_DIR = Path(r"C:/Users/erico/zambria.github.io/HISTÓRIAS ORIGINAIS")

# Test capitulo-5 a-biblioteca-dos-nomes-apagados
f = HISTORIAS_DIR / "a-biblioteca-dos-nomes-apagados" / "capitulo-5.md"
md = f.read_text(encoding="utf-8")
print("=== MD LENGTH:", len(md))

# Test md_to_html
html = md
html = re.sub(r"^\s*---\s*\n.*?\n---\s*\n", "", html, flags=re.DOTALL)
print("=== AFTER FRONT MATTER REMOVAL:", len(html))
paragraphs = html.split("\n\n")
print("=== PARAGRAPH COUNT:", len(paragraphs))
for i, p in enumerate(paragraphs[:10]):
    print(f"  Para {i}: {repr(p[:100])}")

# Now test the actual md_to_html logic
html = md
html = re.sub(r"^\s*---\s*\n.*?\n---\s*\n", "", html, flags=re.DOTALL)
html = re.sub(r"^### (.*?)$", r"<h3>\1</h3>", html, flags=re.MULTILINE)
html = re.sub(r"^## (.*?)$", r"<h2>\1</h2>", html, flags=re.MULTILINE)
html = re.sub(r"^# (.*?)$", r"<h1>\1</h1>", html, flags=re.MULTILINE)
html = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", html)
html = re.sub(r"\*(.*?)\*", r"<em>\1</em>", html)
html = re.sub(r"__(.*?)__", r"<strong>\1</strong>", html)
html = re.sub(r"_(.*?)_", r"<em>\1</em>", html)
paragraphs = html.split("\n\n")
result = []
for p in paragraphs:
    p = p.strip()
    if not p:
        continue
    if p.startswith("<h") or p.startswith("<ul") or p.startswith("<ol") or p.startswith("<blockquote"):
        result.append(p)
    else:
        result.append(f'<div class="cap-paragrafo">{p}</div>')
print("=== FINAL cap-paragrafo COUNT:", len([r for r in result if "cap-paragrafo" in r]))