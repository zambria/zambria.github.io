import markdown
import re

with open('HISTÓRIAS ORIGINAIS/o-algoritmo-da-memoria/capitulo-2.md', 'r', encoding='utf-8') as f:
    md_text = f.read()

html = re.sub(r'^\s*---\s*\n.*?\n---\s*\n', '', md_text, flags=re.DOTALL)
html = re.sub(r'\n---\s*\n## NOTA DO AUTOR.*$', '', html, flags=re.DOTALL)

md = markdown.Markdown(extensions=['extra', 'codehilite', 'toc'])
html = md.convert(html)

# Test the split function
def split_long_paragraphs(match):
    content = match.group(1)
    if len(content) > 1500:
        sentences = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ú])', content)
        chunks = []
        current_chunk = ""
        for sent in sentences:
            if len(current_chunk) + len(sent) > 1000 and current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = sent
            else:
                current_chunk += (" " if current_chunk else "") + sent
        if current_chunk:
            chunks.append(current_chunk.strip())
        return ''.join(f'<div class="cap-paragrafo">{chunk}</div>' for chunk in chunks)
    else:
        return f'<div class="cap-paragrafo">{content}</div>'

# Apply the regex
new_html = re.sub(r'<p>(.*?)</p>', split_long_paragraphs, html, flags=re.DOTALL)

# Count cap-paragrafo
cap_count = new_html.count('cap-paragrafo')
print(f"cap-paragrafo count: {cap_count}")

# Also check what the regex matched
matches = re.findall(r'<p>(.*?)</p>', html, flags=re.DOTALL)
print(f"Regex matches: {len(matches)}")
