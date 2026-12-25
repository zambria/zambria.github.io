import re
import os

POSTS_DIR = r"C:/Users/erico/zambria.github.io/posts"

for filename in sorted(os.listdir(POSTS_DIR)):
    if not filename.endswith('.html'):
        continue
    filepath = os.path.join(POSTS_DIR, filename)
    html = open(filepath, encoding='utf-8').read()
    
    m = re.match(r'capitulo-\d+-(.+)\.html', filename)
    if not m:
        continue
    slug = m.group(1)
    otherSlug = 'continentes-perdidos' if slug == 'operacao-prato' else 'operacao-prato'
    
    own = bool(re.search(r'getElementById\([\'"]serie-' + re.escape(slug) + r'[\'"]\)', html))
    other = bool(re.search(r'getElementById\([\'"]serie-' + re.escape(otherSlug) + r'[\'"]\)', html))
    excl = 'startsWith' in html
    
    if not (own and other and excl):
        print(f"FAIL: {filename} - own={own}, other={other}, excl={excl}")

print("Done checking all chapters")