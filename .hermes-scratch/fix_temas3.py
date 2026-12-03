import json

p = "C:/Users/erico/zambria.github.io/agencia/axxa/listas/temas-potenciais.json"

with open(p, "r", encoding="utf-8-sig") as f:
    data = json.load(f)

def get_slug(t):
    return t.get("slug") or t.get("tema")

slugs = [get_slug(t) for t in data["temas_potenciais"]]
print("slugs existentes com 'holmes':", [s for s in slugs if s and "holmes" in s.lower()])
print("total temas antes:", len(data["temas_potenciais"]))

nova = {
    "slug": "hh-holmes-castelo-assassinato",
    "titulo": "H.H. Holmes - O Castelo do Assassinato de Chicago (1893)",
    "categoria": "Conspiracoes Historicas",
    "prioridade": "ALTA",
    "fontes_conhecidas": [
        "Philadelphia Inquirer - execucao em Moyamensing, 07/05/1896, Murder Castle perto da Exposicao Mundial de 1893, confissao de 27 assassinatos",
        "HeinOnline Blog - julgamento 28/10/1895 Filadelfia, assassinato de Benjamin Pitezel, enforcamento 07/05/1896",
        "Concordia University digitalcommons.csp.edu - bolsa forense, 27 assassinatos na feira de 1893, confissao de 133 ao advogado",
        "Criminal Backstories - registro do julgamento (1897, HathiTrust), confissao New York Morning Journal 12/04/1896",
        "Wikipedia EN - executado 07/05/1896, Castelo do Assassinato com armadilhas, quartos secretos, camara de gas e forno crematório"
    ],
    "capitulos_estimados": 4,
    "status": "pendente",
    "adicionado_em": "2026-12-03",
    "observacao": "Tema novo detectado na varredura de dominios (conspiracos-historicas / crime historico). Nao constava em temas-ja-pesquisados.json nem em temas-potenciais.json. Pontuacao alta: mistério nao resolvido (numero real de vitimas nunca estabelecido; 27 confessados, 133 dito ao advogado, 200+ estimado em revistas dos anos 1940), fontes reais verificaveis (jornal Philadelphia Inquirer, HeinOnline, bolsa forense Concordia, registro do julgamento de 1897), potencial de 4 capitulos, tom sombrio intrinseco (predio projetado para matar, camara de gas, forno crematorio, engano sistematico). Padroes: Arquivo Sem Conclusao, Silencio Oficial (vitimas nunca contabilizadas), Eco Temporal (feira mundial como isca). Pauta entregue em caixa-de-mensagens/saida/; relatorio bruto em SUGESTOES DE TEMA / CONPIRACOES. Nao repetir pesquisa."
}

data["temas_potenciais"].append(nova)
data["ultima_atualizacao"] = "2026-12-03T08:45:00-02:00"

with open(p, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

with open(p, "r", encoding="utf-8-sig") as f:
    check = json.load(f)

print("JSON valido apos escrita.")
print("total temas depois:", len(check["temas_potenciais"]))
print("ultimo slug:", get_slug(check["temas_potenciais"][-1]))
print("ultima atualizacao:", check["ultima_atualizacao"])
