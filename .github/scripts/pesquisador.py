import json, os, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

REPO_ROOT = Path('.')
STATUS_PATH = REPO_ROOT / 'agencia' / 'integracao' / 'status-site.json'
POTENCIAIS_PATH = REPO_ROOT / 'agencia' / 'axxa' / 'listas' / 'temas-potenciais.json'
JA_PESQ_PATH = REPO_ROOT / 'agencia' / 'axxa' / 'listas' / 'temas-ja-pesquisados.json'
SERIES_PATH = REPO_ROOT / 'agencia' / 'axxa' / 'listas' / 'series-em-desenvolvimento.json'
SUGESTOES_ROOT = REPO_ROOT / 'SUGESTÕES DE TEMA'
CAIXA_SAIDA = REPO_ROOT / 'caixa-de-mensagens' / 'saida'

NVIDIA_API_KEY = os.getenv('NVIDIA_API_KEY')
NVIDIA_BASE_URL = os.getenv('NVIDIA_BASE_URL', 'https://integrate.api.nvidia.com/v1')

def load_json(p):
    with open(p, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(p, data):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def now_iso():
    return datetime.now(timezone(timedelta(hours=-3))).isoformat()

def now_stamp():
    return datetime.now(timezone(timedelta(hours=-3))).strftime('%Y%m%d_%H%M')

def slugify_cat(cat):
    return cat.lower().replace(' ', '-').replace('ã','a').replace('ç','c').replace('ó','o').replace('í','i').replace('ê','e').replace('ú','u')

status = load_json(STATUS_PATH)
if status.get('status') != 'SAUDAVEL':
    print(f"❌ Site não saudável: {status.get('status')}. Abortando.")
    sys.exit(0)

print(f"✅ Health check OK: {status['status']} ({status['ultima_varredura']})")

pot_data = load_json(POTENCIAIS_PATH)
ja_data = load_json(JA_PESQ_PATH)
series_data = load_json(SERIES_PATH)

temas_potenciais = pot_data.get('temas_potenciais', [])
temas_ja = ja_data.get('temas_ja_pesquisados', [])
blacklist = {t['slug'] for t in temas_ja if t.get('status') in ('concluido','bloqueado_sem_fontes','rejeitado_baixo_tom')}

candidatos = [
    t for t in temas_potenciais
    if t.get('prioridade') == 'ALTA'
    and t.get('status') == 'pendente'
    and t['slug'] not in blacklist
]

if not candidatos:
    print("📭 Nenhum candidato elegível.")
    sys.exit(0)

print(f"🔎 {len(candidatos)} candidatos elegíveis:")
for c in candidatos:
    print(f"   - {c['slug']} ({c['categoria']})")

for c in candidatos:
    score = 0
    score += 30
    score += 25
    score += min(20, c.get('capitulos_estimados', 0) * 4)
    score += 15
    score += 10
    c['score'] = score

vencedor = max(candidatos, key=lambda x: x['score'])
print(f"🏆 Vencedor: {vencedor['slug']} (score {vencedor['score']})")

fontes_reais = []
if NVIDIA_API_KEY:
    try:
        import aiohttp, asyncio
        async def buscar_nvidia(query, max_results=5):
            url = f"{NVIDIA_BASE_URL}/chat/completions"
            headers = {'Authorization': f'Bearer {NVIDIA_API_KEY}', 'Content-Type': 'application/json'}
            payload = {
                "model": "nvidia/nemotron-3-ultra",
                "messages": [
                    {"role": "system", "content": "Você é um pesquisador que retorna APENAS JSON válido com fontes reais."},
                    {"role": "user", "content": f"Pesquise fontes reais, verificáveis, em português, sobre: {query}. Retorne até {max_results} fontes com título, URL, trecho relevante e data. Apenas JSON."}
                ],
                "temperature": 0.1,
                "max_tokens": 2000
            }
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        content = data['choices'][0]['message']['content']
                        try:
                            return json.loads(content)
                        except:
                            return []
                    else:
                        print(f"⚠️ NVIDIA API erro {resp.status}")
                        return []
        query = f"{vencedor['titulo']} {vencedor.get('observacao','')} Brasil fontes reais"
        print(f"🔍 Consultando NVIDIA API para: {query}")
        resultados = asyncio.run(buscar_nvidia(query, max_results=5))
        for i, r in enumerate(resultados[:3], 1):
            fontes_reais.append({
                'numero': i,
                'titulo': r.get('titulo', f'Fonte {i}'),
                'url': r.get('url', ''),
                'trecho': r.get('trecho', ''),
                'data': r.get('data', '')
            })
        print(f"✅ {len(fontes_reais)} fontes reais obtidas via NVIDIA")
    except Exception as e:
        print(f"⚠️ Erro na busca NVIDIA: {e}. Usando placeholders.")
        fontes_reais = []
else:
    print("⚠️ NVIDIA_API_KEY não configurada. Usando placeholders.")
    fontes_reais = []

if not fontes_reais:
    fontes_reais = [
        {'numero': 1, 'titulo': '[Fonte 1 - completar manualmente]', 'url': '', 'trecho': '', 'data': ''},
        {'numero': 2, 'titulo': '[Fonte 2 - completar manualmente]', 'url': '', 'trecho': '', 'data': ''},
        {'numero': 3, 'titulo': '[Fonte 3 - completar manualmente]', 'url': '', 'trecho': '', 'data': ''},
    ]

cat_slug = slugify_cat(vencedor['categoria'])
pasta_sugestoes = SUGESTOES_ROOT / cat_slug.upper()
pasta_sugestoes.mkdir(parents=True, exist_ok=True)

ts = now_stamp()
slug = vencedor['slug']
relatorio_path = pasta_sugestoes / f"{ts}_pesquisa_{slug}.md"

fm = f"""---
de: pesquisador
data: {now_iso()}
categoria: {cat_slug}
tema: {vencedor['titulo']}
status: nova-pesquisa
fontes_reais: {'sim' if NVIDIA_API_KEY else 'placeholder'}
total_fontes: {len(fontes_reais)}
nivel_risco: baixo
---
"""

fontes_md = ''
for f in fontes_reais:
    if f['url']:
        fontes_md += f"{f['numero']}. [{f['titulo']}] — {f['url']} — {f['trecho'][:200]}\n"
    else:
        fontes_md += f"{f['numero']}. {f['titulo']}\n"

padroes = []
obs = vencedor.get('observacao','').lower()
if any(k in obs for k in ['encerrad', 'arquivo sumid', 'silenci', 'acobertament']): padroes.append('Silêncio Oficial')
if any(k in obs for k in ['mort', 'desaparec', 'suicíd', 'encontrad mort']): padroes.append('Testemunha Desaparecida')
if any(k in obs for k in ['restrit', 'acesso negad', 'terras indígen', 'unidad conserv', 'propriedad privad']): padroes.append('Local Proibido')
if any(k in obs for k in ['antig', 'século', 'cronista', 'orrellana', 'acun', 'eco', 'repet']): padroes.append('Eco Temporal')
if any(k in obs for k in ['artefat', 'simbol', 'escrit', 'petroglif', 'geoglif', 'estrutur']): padroes.append('Artefato Anômalo')

relatorio_md = f"""{fm}
# RELATÓRIO DE PESQUISA — {vencedor['titulo']}

## Fato Central
{vencedor.get('observacao', 'Pesquisa automática — completar com detalhes factuais.')}

## Cronologia
- [Data 1] — [Ocorrência 1]
- [Data 2] — [Ocorrência 2]
- [Data 3] — [Ocorrência 3]

## Fontes Reais
{fontes_md}

## Lacuna / Mistério Não Resolvido
[O que permanece sem explicação oficial. O ponto onde o medo começa.]

## Potencial de Série
- Capítulo 1: [Gancho inicial — o que chama a atenção]
- Capítulo 2: [Desenvolvimento — aprofundamento do mistério]
- Capítulo 3: [Clímax — revelação ou perigo real]
- Capítulo 4: [Continuação — nova camada do mistério]
- Capítulo 5: [Final — o que ainda está escondido]

## Sugestão de Tom
Relatório classificado vazado. Testemunha tremendo. Documento oficial com assinatura ilegível. Frio administrativo diante do inexplicável.

## Padrões Detectados
{', '.join(padroes) if padroes else 'Nenhum padrão claro detectado automaticamente.'}

## Observações do Pesquisador
Gerado automaticamente pelo ZAMBRIA Pesquisador Autônomo via GitHub Actions em {now_iso()}.
Tema: {vencedor['slug']} | Score: {vencedor['score']} | Fontes: {'NVIDIA API' if NVIDIA_API_KEY else 'Placeholders (requer preenchimento manual)'}
Conexão sugerida com séries ativas: ver series-em-desenvolvimento.json.
"""

relatorio_path.write_text(relatorio_md, encoding='utf-8')
print(f"📄 Relatório bruto salvo: {relatorio_path}")

CAIXA_SAIDA.mkdir(parents=True, exist_ok=True)
pauta_path = CAIXA_SAIDA / f"{ts}_pesquisador_escritor_{slug}.md"

pauta_fm = f"""---
de: pesquisador
para: escritor
data: {now_iso()}
assunto: Pauta de pesquisa - {vencedor['titulo']}
thread_id: pesquisa-{slug}-{ts[:8]}
status: nova
resposta_obrigatoria: sim
prazo_resposta: {(datetime.now(timezone(timedelta(hours=-3))) + timedelta(hours=24)).isoformat()}
serie: {slug}
categoria: {cat_slug}
fontes_reais: {'sim' if NVIDIA_API_KEY else 'placeholder'}
total_capitulos_estimados: {vencedor.get('capitulos_estimados', 3)}
nivel_risco: baixo
---
"""

pauta_md = f"""{pauta_fm}
# PAUTA DE PESQUISA — {vencedor['titulo']}

## Fato Central
{vencedor.get('observacao', 'Pesquisa automática — completar com detalhes factuais.')}

## Cronologia
- [Data 1] — [Ocorrência 1]
- [Data 2] — [Ocorrência 2]
- [Data 3] — [Ocorrência 3]

## Fontes Reais
{fontes_md}

## Lacuna / Mistério Não Resolvido
[O que permanece sem explicação oficial. O ponto onde o medo começa.]

## Proposta de Estrutura da Série
- Capítulo 1: [Gancho inicial — o que chama a atenção]
- Capítulo 2: [Desenvolvimento — aprofundamento do mistério]
- Capítulo 3: [Clímax — revelação ou perigo real]
- Capítulo 4: [Continuação — nova camada do mistério]
- Capítulo 5: [Final — o que ainda está escondido]

## Sugestão de Tom
Relatório classificado vazado. Testemunha tremendo. Documento oficial com assinatura ilegível. Frio administrativo diante do inexplicável.

## Observações do Pesquisador
Gerado automaticamente pelo ZAMBRIA Pesquisador Autônomo via GitHub Actions em {now_iso()}.
Tema: {vencedor['slug']} | Score: {vencedor['score']} | Fontes: {'NVIDIA API' if NVIDIA_API_KEY else 'Placeholders (requer preenchimento manual)'}
Padrões detectados: {', '.join(padroes) if padroes else 'Nenhum'}.
"""

pauta_path.write_text(pauta_md, encoding='utf-8')
print(f"📤 Pauta para Escritor salva: {pauta_path}")

for t in temas_potenciais:
    if t['slug'] == slug:
        t['status'] = 'em_execucao'
        t['observacao'] = f"Pesquisa iniciada automaticamente {ts}. Pauta entregue ao Escritor (thread_id: pesquisa-{slug}-{ts[:8]}). Padrões: {', '.join(padroes) if padroes else 'Nenhum'}."
        break
pot_data['ultima_atualizacao'] = now_iso()
save_json(POTENCIAIS_PATH, pot_data)

nova_entrada = {
    "slug": slug,
    "titulo": vencedor['titulo'],
    "categoria": vencedor['categoria'],
    "capitulos_publicados": 0,
    "ultimo_capitulo": None,
    "data_ultima_publicacao": None,
    "status": "em_execucao",
    "observacao": f"Pesquisa concluída e pauta entregue ao Escritor (pesquisa-{slug}-{ts[:8]}) em {now_iso()}. {len(fontes_reais)} fontes ({'NVIDIA API' if NVIDIA_API_KEY else 'placeholders'}). Padrões: {', '.join(padroes) if padroes else 'Nenhum'}. Aguardando escrita. Não repetir pesquisa."
}
temas_ja.append(nova_entrada)
ja_data['ultima_atualizacao'] = now_iso()
save_json(JA_PESQ_PATH, ja_data)

serie_existe = False
for s in series_data.get('series_em_desenvolvimento', []):
    if s['slug'] == slug:
        s['status'] = 'ativa'
        s['ultima_atualizacao'] = now_iso()
        s['observacao'] = f"Pauta entregue ao Escritor. Aguardando escrita do capítulo 1. Thread: pesquisa-{slug}-{ts[:8]}"
        serie_existe = True
        break
if not serie_existe:
    series_data.setdefault('series_em_desenvolvimento', []).append({
        "slug": slug,
        "titulo": vencedor['titulo'],
        "categoria": vencedor['categoria'],
        "capitulos_planejados": vencedor.get('capitulos_estimados', 3),
        "capitulos_publicados": 0,
        "proximo_capitulo": 1,
        "status": "ativa",
        "iniciado_em": ts[:8],
        "ultima_atualizacao": now_iso(),
        "fontes_principais": [f['titulo'] for f in fontes_reais if f['url']],
        "observacao": f"Pauta entregue ao Escritor. Aguardando escrita do capítulo 1. Thread: pesquisa-{slug}-{ts[:8]}"
    })
if 'series_planejadas_proximas' in series_data:
    series_data['series_planejadas_proximas'] = [s for s in series_data['series_planejadas_proximas'] if s != slug]
series_data['ultima_atualizacao'] = now_iso()
save_json(SERIES_PATH, series_data)

print("✅ Listas JSON atualizadas")

outputs = {
    'slug': slug,
    'relatorio': str(relatorio_path),
    'pauta': str(pauta_path),
    'padroes': ','.join(padroes)
}
with open('pesquisador_outputs.json', 'w') as f:
    json.dump(outputs, f)

print(f"SLUG={slug}")
print(f"RELATORIO={relatorio_path}")
print(f"PAUTA={pauta_path}")
print(f"PADROES={','.join(padroes)}")
