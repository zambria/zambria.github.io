import re
html = open('posts/capitulo-1-6equj5.html', encoding='utf-8').read()
slug = '6equj5'
otherSlug = 'continentes-perdidos' if slug == 'operacao-prato' else 'operacao-prato'
print('Own handler:', bool(re.search(r'getElementById\([\'"]serie-' + slug + r'[\'"]\)', html)))
print('Other handler:', bool(re.search(r'getElementById\([\'"]serie-' + otherSlug + r'[\'"]\)', html)))
print('Excl own:', 'startsWith' in html)