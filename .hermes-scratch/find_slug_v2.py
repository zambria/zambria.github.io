import json
from collections import Counter

p = "C:/Users/erico/zambria.github.io/agencia/axxa/listas/temas-potenciais.json"

with open(p, "r", encoding="utf-8-sig") as f:
    data = json.load(f)

tp = data["temas_potenciais"]
missing = []
for i, t in enumerate(tp):
    if not isinstance(t, dict) or "slug" not in t:
        missing.append((i, type(t).__name__, list(t.keys()) if isinstance(t, dict) else repr(t)[:120]))

print("total items:", len(tp))
print("items SEM slug:", len(missing))
for i, typ, info in missing:
    print(f"  indice {i}: type={typ}, keys/info={info}")

slugs = [t["slug"] for t in tp if isinstance(t, dict) and "slug" in t]
dups = [s for s, c in Counter(slugs).items() if c > 1]
print("slugs duplicados:", dups)
print("total com slug:", len(slugs))
