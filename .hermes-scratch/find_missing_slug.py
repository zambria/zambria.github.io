import json

p = "C:/Users/erico/zambria.github.io/agencia/axxa/listas/temas-potenciais.json"

with open(p, "r", encoding="utf-8-sig") as f:
    data = json.load(f)

tp = data["temas_potenciais"]
for i, t in enumerate(tp):
    if not isinstance(t, dict) or "slug" not in t:
        print(f"ITEM {i} sem slug: type={type(t).__name__}")
        if isinstance(t, dict):
            print("  keys:", list(t.keys()))
        else:
            print("  value:", repr(t)[:200])
    else:
        print(f"ITEM {i}: slug={t['slug']}")
