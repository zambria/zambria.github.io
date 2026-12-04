import markdown
import re

with open('HISTÓRIAS ORIGINAIS/o-algoritmo-da-memoria/capitulo-2.md', 'r', encoding='utf-8') as f:
    md_text = f.read()

html = re.sub(r'^\s*---\s*\n.*?\n---\s*\n', '', md_text, flags=re.DOTALL)
html = re.sub(r'\n---\s*\n## NOTA DO AUTOR.*$', '', html, flags=re.DOTALL)

md = markdown.Markdown(extensions=['extra', 'codehilite', 'toc'])
html = md.convert(html)

# Check <p> tags
p_tags = re.findall(r'<p[^>]*>(.*?)</p>', html, flags=re.DOTALL)
print(f"<p> tags found: {len(p_tags)}")
for i, p in enumerate(p_tags):
    print(f"  P{i}: {len(p)} chars")
    if len(p) > 1500:
        print(f"    -> LONG: {p[:100]}...")
