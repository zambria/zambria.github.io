from pathlib import Path
f = Path(r"C:/Users/erico/zambria.github.io/HISTÓRIAS ORIGINAIS/a-biblioteca-dos-nomes-apagados/capitulo-5.md")
md = f.read_text(encoding="utf-8")
# Count double newlines
print("Double newlines:", md.count("\n\n"))
# Count single newlines
print("Single newlines:", md.count("\n"))
# Show first 2000 chars with visible newlines
print(repr(md[2000:4000]))