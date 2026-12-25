import re

for fname in ['posts/capitulo-1-ilha-queimada-grande.html', 'posts/capitulo-2-o-algoritmo-da-memoria.html', 'posts/capitulo-5-a-biblioteca-dos-nomes-apagados.html', 'posts/capitulo-6-a-hora-oficial.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        html = f.read()
    paras = re.findall(r'<div class="cap-paragrafo">(.*?)</div>', html, flags=re.DOTALL)
    print(f"\n{fname}: {len(paras)} paragraphs")
    for i, p in enumerate(paras[:10]):
        print(f"  P{i}: {len(p)} chars - {p[:80]}...")
    if paras:
        max_len = max(len(p) for p in paras)
        print(f"  Max paragraph length: {max_len} chars")
