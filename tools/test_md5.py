import markdown
import re

with open('HISTÓRIAS ORIGINAIS/a-biblioteca-dos-nomes-apagados/capitulo-5.md', 'r', encoding='utf-8') as f:
    md_text = f.read()

html = re.sub(r'^\s*---\s*\n.*?\n---\s*\n', '', md_text, flags=re.DOTALL)
html = re.sub(r'\n---\s*\n## NOTA DO AUTOR.*$', '', html, flags=re.DOTALL)

md = markdown.Markdown(extensions=['extra', 'codehilite', 'toc'])
html = md.convert(html)

# Save full HTML for inspection
with open('debug_md_output.html', 'w', encoding='utf-8') as f:
    f.write(html)

p_tags = re.findall(r'<p>.*?</p>', html, flags=re.DOTALL)
print(f"<p> tags found: {len(p_tags)}")

for i, p in enumerate(p_tags[:5]):
    print(f"  P{i}: {p[:100]}...")

# Count all block elements
all_blocks = re.findall(r'<(h[1-6]|p|ul|ol|blockquote|div|pre|hr)[^>]*>.*?</\1>', html, flags=re.DOTALL)
print(f"Total block elements: {len(all_blocks)}")
for b in all_blocks[:20]:
    print(f"  {b[:80]}")
