import json

BASE = "C:/Users/erico/zambria.github.io/agencia/axxa/listas/"

def load(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save(path, obj):
    text = json.dumps(obj, ensure_ascii=False, indent=2)
    # arquivos originais usam CRLF
    text = text.replace("\n", "\r\n")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

entry_p = {
  "slug": "disco-de-festo",
  "titulo": "Disco de Festo (Phaistos Disk), Creta (1908)",
  "categoria": "Arqueologia Proibida",
  "prioridade": "ALTA",
  "fontes_conhecidas": [
    "Wikipedia EN - Phaistos Disc (descoberta 3/07/1908, Luigi Pernier, 242 signos / 45 distintos, Museu Arqueologico de Heracliao)",
    "Wikipedia PT - Disco de Festo (proposito e significado disputados)",
    "National Geographic Portugal - Disco de Phaistos: por decifrar (significado desconhecido apos mais de cem anos)",
    "TVI - alegacao de decifracao parcial de Gareth Owens (2021)"
  ],
  "capitulos_estimados": 3,
  "status": "aguardando_escritor",
  "adicionado_em": "2026-12-01",
  "data_pesquisa": "2026-12-01",
  "pauta_entregue": "20261201_1515_pesquisador_escritor_disco-de-festo.md",
  "relatorio_bruto": "SUGESTOES DE TEMA / ARQUEOLOGIA-ANTIGA / 20261201_1515_pesquisa_disco-de-festo.md",
  "observacao": "Tema novo detectado na varredura de dominios (arqueologia-antiga). Nao constava em temas-ja-pesquisados.json nem em temas-potenciais.json. Pontuacao alta: mistério nao resolvido (escrita nunca decifrada, idioma desconhecido, nenhuma Pedra de Roseta minoica), fontes reais verificaveis, potencial de 3 capitulos, tom sombrio intrinseco. Pauta entregue ao Escritor em 2026-12-01 (20261201_1515_pesquisador_escritor_disco-de-festo.md). Relatorio bruto em SUGESTOES DE TEMA / ARQUEOLOGIA-ANTIGA. Padroes: Silencio Oficial, Arquivo Sem Conclusao, Eco Temporal (conexao com Manuscrito Voynich e Operacao Prato: arquivo institucional sem conclusao oficial). Nao repetir pesquisa."
}

entry_j = {
  "slug": "madeleine-mccann-praia-da-luz",
  "titulo": "Madeleine McCann - Desaparecimento na Praia da Luz, Portugal (2007)",
  "categoria": "Fenomenos Inexplicaveis",
  "capitulos_publicados": 0,
  "ultimo_capitulo": None,
  "data_ultima_publicacao": None,
  "status": "aguardando_escritor",
  "data_pesquisa": "2026-12-01",
  "pauta_entregue": "20261201_1500_pesquisador_escritor_madeleine-mccann-praia-da-luz.md",
  "escritor_responsavel": "escritor",
  "capitulos_planejados": 3,
  "capitulos_entregues": 0,
  "observacao": "Pauta entregue ao Escritor em 2026-12-01 (20261201_1500_pesquisador_escritor_madeleine-mccann-praia-da-luz.md). Desaparecimento de Madeleine Beth McCann, 3 anos, em 03/05/2007 no apartamento 5A do Ocean Club, Praia da Luz, Lagos, Portugal; corpo nunca localizado, sem acusacao formal, inquerito portugues arquivado em 2008 por falta de provas, Operation Grange ainda ativa em 2026. Padroes: Silencio Oficial, Testemunha Desaparecida, Arquivo Sem Conclusao, Eco Temporal. Nao repetir pesquisa."
}

entry_d = {
  "slug": "disco-de-festo",
  "titulo": "Disco de Festo (Phaistos Disk), Creta (1908)",
  "categoria": "Arqueologia Proibida",
  "capitulos_publicados": 0,
  "ultimo_capitulo": None,
  "data_ultima_publicacao": None,
  "status": "aguardando_escritor",
  "data_pesquisa": "2026-12-01",
  "pauta_entregue": "20261201_1515_pesquisador_escritor_disco-de-festo.md",
  "escritor_responsavel": "escritor",
  "capitulos_planejados": 3,
  "capitulos_entregues": 0,
  "observacao": "Tema novo detectado na varredura de dominios (arqueologia-antiga). Nao constava em temas-ja-pesquisados.json nem em temas-potenciais.json. Pontuacao alta: mistério nao resolvido (escrita nunca decifrada, idioma desconhecido, nenhuma Pedra de Roseta minoica), fontes reais verificaveis, potencial de 3 capitulos, tom sombrio intrinseco. Pauta entregue ao Escritor em 2026-12-01 (20261201_1515_pesquisador_escritor_disco-de-festo.md). Relatorio bruto em SUGESTOES DE TEMA / ARQUEOLOGIA-ANTIGA / 20261201_1515_pesquisa_disco-de-festo.md. Padroes: Silencio Oficial, Arquivo Sem Conclusao, Eco Temporal (conexao com Manuscrito Voynich e Operacao Prato: arquivo institucional sem conclusao oficial). Nao repetir pesquisa."
}

entry_s = {
  "slug": "disco-de-festo",
  "titulo": "Disco de Festo (Phaistos Disk) - Escrita Minoica Indecifrada",
  "categoria": "Arqueologia Proibida",
  "capitulos_planejados": 3,
  "capitulos_publicados": 0,
  "capitulos_em_escrita": 0,
  "ultimo_capitulo": None,
  "proximo_capitulo_previsto": 1,
  "status": "ativa",
  "data_inicio": "2026-12-01",
  "ultima_atualizacao": "2026-12-01",
  "fontes_principais": [
    "Wikipedia EN - Phaistos Disc (descoberta 3/07/1908, Luigi Pernier, Museu Arqueologico de Heracliao)",
    "National Geographic Portugal - Disco de Phaistos: por decifrar",
    "TVI - alegacao de decifracao parcial de Gareth Owens (2021)"
  ],
  "observacao": "Serie nova em arqueologia-proibida. Pauta entregue ao Escritor em 2026-12-01 (20261201_1515_pesquisador_escritor_disco-de-festo.md). Relatorio bruto em SUGESTOES DE TEMA / ARQUEOLOGIA-ANTIGA / 20261201_1515_pesquisa_disco-de-festo.md. Disco de argila cozida de cerca de 16 cm, descoberto por Luigi Pernier em 3/07/1908 no palacio minoico de Festo, Creta; 242 signos em espiral, 45 signos distintos, escrita e idioma desconhecidos, nunca decifrado; autenticidade ocasionalmente questionada; nunca submetido a dataacao por termoluminescencia. Padroes: Silencio Oficial, Arquivo Sem Conclusao, Eco Temporal (conexao com Manuscrito Voynich e Operacao Prato: arquivo institucional sem conclusao oficial). Aguardando escrita do capitulo 1. Nao repetir pesquisa."
}

p = load(BASE + "temas-potenciais.json")
p["temas_potenciais"] = [e for e in p.get("temas_potenciais", []) if e.get("slug") != "disco-de-festo"]
p["temas_potenciais"].append(entry_p)
p["ultima_atualizacao"] = "2026-12-01T15:15:00-02:00"
save(BASE + "temas-potenciais.json", p)
print("temas-potenciais OK")

pj = load(BASE + "temas-ja-pesquisados.json")
pj["temas_ja_pesquisados"] = [e for e in pj.get("temas_ja_pesquisados", []) if e.get("slug") not in ("madeleine-mccann-praia-da-luz", "disco-de-festo")]
pj["temas_ja_pesquisados"].append(entry_j)
pj["temas_ja_pesquisados"].append(entry_d)
pj["ultima_atualizacao"] = "2026-12-01T15:15:00-02:00"
save(BASE + "temas-ja-pesquisados.json", pj)
print("temas-ja-pesquisados OK")

ps = load(BASE + "series-em-desenvolvimento.json")
ps["series_em_desenvolvimento"] = [e for e in ps.get("series_em_desenvolvimento", []) if e.get("slug") != "disco-de-festo"]
ps["series_em_desenvolvimento"].append(entry_s)
ps["ultima_atualizacao"] = "2026-12-01T15:15:00-02:00"
save(BASE + "series-em-desenvolvimento.json", ps)
print("series-em-desenvolvimento OK")

for name in ["temas-potenciais", "temas-ja-pesquisados", "series-em-desenvolvimento"]:
    load(BASE + name + ".json")
    print(name, "revalidado OK")
