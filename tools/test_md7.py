import markdown
import re

with open('HISTÓRIAS ORIGINAIS/ilha-queimada-grande/capitulo-1.md', 'r', encoding='utf-8') as f:
    md_text = f.read()

html = re.sub(r'^\s*---\s*\n.*?\n---\s*\n', '', md_text, flags=re.DOTALL)
html = re.sub(r'\n---\s*\n## NOTA DO AUTOR.*$', '', html, flags=re.DOTALL)

md = markdown.Markdown(extensions=['extra', 'codehilite', 'toc'])
html = md.convert(html)

p_tags = re.findall(r'<p[^>]*>(.*?)</p>', html, flags=re.DOTALL)
print(f"<p> tags found: {len(p_tags)}")
for i, p in enumerate(p_tags):
    print(f"  P{i}: {len(p)} chars")
    if len(p) > 1000:
        print(f"    -> LONG: {p[:100]}...")

# Also check total block elements
all_blocks = re.findall(r'<(h[1-6]|p|ul|ol|blockquote|div|pre|hr)[^>]*>.*?</\1>', html, flags=re.DOTALL)
print(f"\nTotal block elements: {len(all_blocks)}")
for b in all_blocks:
    print(f"  {b[:80]}")
