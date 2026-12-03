import json

p = "C:/Users/erico/zambria.github.io/agencia/axxa/listas/temas-potenciais.json"

with open(p, "r", encoding="utf-8-sig") as f:
    data = json.load(f)

print("top-level keys:", list(data.keys()))
tp = data.get("temas_potenciais")
print("type(temas_potenciais):", type(tp))
if isinstance(tp, list):
    print("len:", len(tp))
    print("first item keys:", list(tp[0].keys()) if tp else "empty")
    print("first slug:", tp[0].get("slug") if tp else None)
elif isinstance(tp, dict):
    print("dict keys (first 5):", list(tp.keys())[:5])
