import markdown
import re
from pathlib import Path

HISTORIAS_DIR = Path(r"C:/Users/erico/zambria.github.io/HISTÓRIAS ORIGINAIS")

# Test capitulo-5 a-biblioteca-dos-nomes-apagados
f = HISTORIAS_DIR / "a-biblioteca-dos-nomes-apagados" / "capitulo-5.md"
md = f.read_text(encoding="utf-8")

# Remove front matter
html = re.sub(r"^\s*---\s*\n.*?\n---\s*\n", "", md, flags=re.DOTALL)
# Remove trailing notes
html = re.sub(r"\n---\s*\n## NOTA DO AUTOR.*$", "", html, flags=re.DOTALL)

print("=== FIRST 2000 CHARS OF CLEANED MARKDOWN ===")
print(repr(html[:2000]))

# Convert with markdown
md_parser = markdown.Markdown(extensions=['extra', 'codehilite', 'toc'])
result = md_parser.convert(html)

print("\n=== FIRST 3000 CHARS OF HTML OUTPUT ===")
print(result[:3000])

print("\n=== P TAG COUNT ===")
print(result.count("<p>"))

print("\n=== BR TAG COUNT ===")
print(result.count("<br"))