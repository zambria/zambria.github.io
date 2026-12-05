"""ZAMBRIA Pesquisador Autonomo — v5.1 (fix).

Reescrito 2026-12-04 para corrigir as falhas deterministicas da versao
anterior (ver Researcher Prime v5.0, prompt/AGENT_CRON_RESEARCHER_PRIME.md
§1, §2, §4):

- A versao antiga carregava agencia/integracao/status-site.json no topo
  do modulo, sem try/except. Esse arquivo NUNCA e versionado
  (.gitignore lista agencia/), entao o script morria com
  FileNotFoundError em qualquer checkout limpo / runner do Actions.
  Alem disso lia status['ultima_varredura'], chave que
  .validate-last-status nao tem.
  -> Health gate agora usa o arquivo versionado .validate-last-status.
     Se ele nao existir: modo degradado (continua, registra o fato).
     Se status != SAUDAVEL: encerra SEM selecionar tema.
     status-site.json e PROIBIDO aqui: nunca carregue esse arquivo.
- O filtro antigo exigia prioridade == 'ALTA' e status == 'pendente'.
  Ha 0 itens 'pendente' nas listas reais, entao o filtro devolvia
  0 candidatos sempre.
  -> Filtro da v5.0 §4.1: candidato esta em temas-potenciais.json,
     tem slug, o slug NAO esta em temas-ja-pesquisados.json (a lista
     negra e por presenca do slug, nao por status), o slug nao e
     serie/post ja publicado, e atende a elegibilidade minima
     (>= 3 capitulos estimados, >= 3 fontes conhecidas).
     O status 'aguardando_escritor' significa "na fila", nao
     "ja pesquisado" — a distincao e o arquivo de origem.
- O score antigo somava constantes (30+25+min(20, caps*4)+15+10),
  dando 84-100 para qualquer candidato: nenhuma ordenacao real.
  -> Pontuacao 0-100 por bandas com evidencia por criterio (§4.2):
     Misterio /30, Fontes /25, Serie /20, Tom /15, Originalidade /10.
     Minimo 70/100; abaixo disso o tema e descartado.
- A lista negra antiga so excluía status em ('concluido',
  'bloqueado_sem_fontes', 'rejeitado_baixo_tom'): 1 de 242 itens.
  -> Lista negra = qualquer slug presente em temas-ja-pesquisados.json
     (todo slug la ja foi pesquisado), mais os status de conclusao /
     bloqueio / rejeicao em temas-potenciais.json.
- BACKLOG LOCK (§2): se temas-ja-pesquisados.json tiver mais de 5
  itens 'aguardando_escritor', o lock esta LIGADO: nenhum tema novo
  e selecionado, nenhum relatorio/pauta e criado. O ciclo registra
  o backlog (5 pautas mais antigas aguardando) e encerra.

Contrato de saida (o workflow .github/workflows/zambria-pesquisador.yml
le estas chaves de pesquisador_outputs.json, sempre no repo root):
  slug, relatorio, pauta, padroes — sempre presentes (string vazia
  quando nada foi selecionado).
Chaves extras: selection ('winner' | 'none'), reason, score,
health, backlog_lock, backlog_count, candidates, top_candidate.
O arquivo e escrito em TODA execucao, inclusive quando nada e
selecionado, quando a saude falha, quando as listas nao existem
(runner do Actions nao tem agencia/, que e local e ignorada pelo
git) e quando o lock esta ligado. O script nunca sai antes de
escreve-lo.
"""

import json, os, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

REPO_ROOT = Path('.')
# Health gate: arquivo versionado, gerado por validate-site.js.
HEALTH_PATH = REPO_ROOT / '.validate-last-status'
# NUNCA carregar agencia/integracao/status-site.json: arquivo local,
# nunca versionado (.gitignore: agencia/). Proibido neste script.
POTENCIAIS_PATH = REPO_ROOT / 'agencia' / 'axxa' / 'listas' / 'temas-potenciais.json'
JA_PESQ_PATH = REPO_ROOT / 'agencia' / 'axxa' / 'listas' / 'temas-ja-pesquisados.json'
SERIES_PATH = REPO_ROOT / 'agencia' / 'axxa' / 'listas' / 'series-em-desenvolvimento.json'
POSTS_DIR = REPO_ROOT / 'posts'
SUGESTOES_ROOT = REPO_ROOT / 'SUGESTÕES DE TEMA'
CAIXA_SAIDA = REPO_ROOT / 'caixa-de-mensagens' / 'saida'
OUTPUTS_PATH = REPO_ROOT / 'pesquisador_outputs.json'

# Researcher Prime v5.0 §2: lock liga acima de 5 aguardando.
BACKLOG_LOCK_LIMIT = 5
# Researcher Prime v5.0 §4.2: minimo para selecionar um tema.
SCORE_MINIMO = 70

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
    return cat.lower().replace(' ', '-').replace('ã', 'a').replace('ç', 'c').replace('ó', 'o').replace('í', 'i').replace('ê', 'e').replace('ú', 'u')


def write_outputs(payload):
    """Escreve pesquisador_outputs.json SEMPRE, antes de qualquer exit."""
    base = {
        'slug': '',
        'relatorio': '',
        'pauta': '',
        'padroes': '',
        'selection': 'none',
        'reason': '',
        'score': None,
        'health': 'unknown',
        'backlog_lock': None,
        'backlog_count': None,
        'candidates': 0,
        'top_candidate': None,
    }
    base.update(payload)
    with open(OUTPUTS_PATH, 'w', encoding='utf-8') as f:
        json.dump(base, f, ensure_ascii=False, indent=2)
    return base


# ---------------------------------------------------------------------------
# Scoring (§4.2) — bandas com evidencia, nunca constantes somadas.
# ---------------------------------------------------------------------------
OFFICIAL_HINTS = (
    'oficial', 'militar', 'documento', 'relat', 'nature', 'science',
    'pnas', 'senado', 'congresso', 'aaro', 'fbi', 'cia', 'inpe',
    'iphan', 'hospital', 'polícia', 'policia', 'dcs', 'governo',
    'minist', 'arquivo nacional', 'diário oficial',
)
DARK_HINTS = (
    'mort', 'desaparec', 'demôn', 'demon', 'exorcismo', 'assassin',
    'terror', 'medo', 'maldi', 'sangue', 'suicíd', 'suicid',
    'tortura', 'ritual', 'possess', 'cadáver', 'cadaver',
)
MODERATE_HINTS = (
    'mistério', 'misterio', 'inexplic', 'estranh', 'silênc', 'silenc',
    'sombri', 'ocult', 'proibid',
)
SILENCE_HINTS = ('silênc', 'silenc', 'acobertament', 'apagad', 'arquivo sumid')
UNRESOLVED_HINTS = (
    'desconhecid', 'sem explica', 'inexplic', 'não resolv', 'nao resolv',
    'mistério', 'misterio', 'sem conclusão', 'sem conclusao',
)


def _contains(text, hints):
    return any(h in text for h in hints)


def score_candidate(c, ja_titles):
    """Retorna (total, breakdown dict, evidencias dict)."""
    obs = (c.get('observacao') or '').lower()
    titulo = (c.get('titulo') or '').lower()
    texto = obs + ' ' + titulo
    fontes = c.get('fontes_conhecidas') or []
    caps = c.get('capitulos_estimados') or 0

    # Misterio nao resolvido /30
    if _contains(obs, SILENCE_HINTS):
        misterio, ev_m = 30, 'lacuna + silencio oficial / documento apagado na observacao'
    elif _contains(obs, UNRESOLVED_HINTS):
        misterio, ev_m = 20, 'lacuna real documentada na observacao'
    elif len(obs) > 80:
        misterio, ev_m = 10, 'lacuna fraca: observacao descritiva sem lacuna explicita'
    else:
        misterio, ev_m = 0, 'sem lacuna real na observacao'

    # Fontes reais /25
    fontes_txt = ' '.join(str(f).lower() for f in fontes)
    if len(fontes) < 3:
        fontes_s, ev_f = 0, f'apenas {len(fontes)} fonte(s) conhecida(s)'
    elif len(fontes) == 3:
        fontes_s, ev_f = 10, '3 fontes conhecidas'
    elif _contains(fontes_txt, OFFICIAL_HINTS):
        fontes_s, ev_f = 25, f'{len(fontes)} fontes, incluindo fonte oficial'
    else:
        fontes_s, ev_f = 18, f'{len(fontes)} fontes conhecidas, nenhuma oficial identificada'

    # Potencial de serie /20
    if caps < 3:
        serie_s, ev_s = 0, f'{caps} capitulo(s) estimado(s) — abaixo do minimo'
    elif caps <= 5:
        serie_s, ev_s = 10, f'{caps} capitulos estimados'
    else:
        serie_s, ev_s = 20, f'{caps} capitulos estimados — serie longa'

    # Tom sombrio intrinseco /15
    if _contains(texto, DARK_HINTS):
        tom_s, ev_t = 15, 'tom sombrio intrinseco (morte/desaparecimento/demonio no tema)'
    elif _contains(texto, MODERATE_HINTS):
        tom_s, ev_t = 7, 'sombrio moderado, intrinseco'
    else:
        tom_s, ev_t = 0, 'precisaria de adjetivos para assustar'

    # Nao reaproveitamento /10 — o filtro ja garante slug inedito; aqui
    # mede proximidade de titulo com o que ja foi pesquisado.
    words = {w for w in titulo.split() if len(w) >= 4}
    max_overlap = 0.0
    for jt in ja_titles:
        jw = {w for w in jt.split() if len(w) >= 4}
        if words and jw:
            max_overlap = max(max_overlap, len(words & jw) / len(words))
    if max_overlap >= 0.5:
        orig_s, ev_o = 5, f'titulo proximo de tema ja pesquisado (sobreposicao {max_overlap:.0%})'
    else:
        orig_s, ev_o = 10, 'inedito no Zambria (slug e titulo ausentes das listas)'

    total = misterio + fontes_s + serie_s + tom_s + orig_s
    breakdown = {
        'misterio': misterio, 'fontes': fontes_s, 'serie': serie_s,
        'tom': tom_s, 'originalidade': orig_s,
    }
    evidencias = {
        'misterio': ev_m, 'fontes': ev_f, 'serie': ev_s,
        'tom': ev_t, 'originalidade': ev_o,
    }
    return total, breakdown, evidencias


def published_series_slugs():
    """Slugs de series/posts ja publicados: de posts/capitulo-N-<slug>.html
    e da lista series-em-desenvolvimento.json. Ausencia de posts/ nao e erro."""
    slugs = set()
    if POSTS_DIR.is_dir():
        for p in POSTS_DIR.glob('capitulo-*-*.html'):
            name = p.stem  # capitulo-<N>-<slug>
            parts = name.split('-', 2)
            if len(parts) == 3:
                slugs.add(parts[2])
    return slugs


def main():
    # --- §1 Health gate via .validate-last-status (versionado) -----------
    health = 'unknown'
    degraded = False
    try:
        hdata = load_json(HEALTH_PATH)
        health = str(hdata.get('status', 'unknown'))
    except FileNotFoundError:
        degraded = True
        health = 'missing'
        print('⚠️ .validate-last-status ausente — modo degradado, continuando.')
    except Exception as e:
        degraded = True
        health = 'unreadable'
        print(f'⚠️ .validate-last-status ilegível ({e}) — modo degradado, continuando.')

    if health != 'SAUDAVEL' and not degraded:
        print(f'❌ Site não saudável: {health}. Abortando sem selecionar tema.')
        write_outputs({
            'reason': 'site_unhealthy', 'health': health,
            'backlog_lock': None, 'backlog_count': None,
        })
        return 0

    print(f"✅ Health check: {health}" + (' (degradado: arquivo ausente/ilegivel)' if degraded else ''))

    # --- Listas (nested dicts, nao arrays no topo) -------------------------
    try:
        pot_data = load_json(POTENCIAIS_PATH)
        ja_data = load_json(JA_PESQ_PATH)
        series_data = load_json(SERIES_PATH)
    except FileNotFoundError as e:
        # Runner do Actions / checkout limpo nao tem agencia/ (gitignored,
        # material local). Nao e erro fatal: registra e encerra sem pauta.
        print(f'📭 Listas indisponíveis ({e.filename}) — agencia/ e local, '
              'nao versionada. Encerrando sem selecionar tema.')
        write_outputs({
            'reason': 'lists_missing', 'health': health,
            'backlog_lock': None, 'backlog_count': None,
        })
        return 0

    temas_potenciais = pot_data.get('temas_potenciais', []) or []
    temas_ja = ja_data.get('temas_ja_pesquisados', []) or []
    series_list = series_data.get('series_em_desenvolvimento', []) or []

    # --- §2 BACKLOG LOCK ----------------------------------------------------
    aguardando = [t for t in temas_ja if t.get('status') == 'aguardando_escritor']
    backlog_count = len(aguardando)
    lock = backlog_count > BACKLOG_LOCK_LIMIT
    print(f'📋 Backlog: {backlog_count} aguardando_escritor em temas-ja-pesquisados '
          f'— lock {"LIGADO" if lock else "desligado"} (limite {BACKLOG_LOCK_LIMIT}).')

    # --- §4.1 Filtro ---------------------------------------------------------
    blacklist = {t.get('slug') for t in temas_ja if t.get('slug')}
    ja_titles = [(t.get('titulo') or '').lower() for t in temas_ja]
    series_slugs = {s.get('slug') for s in series_list if s.get('slug')}
    published = published_series_slugs()
    already_done = blacklist | series_slugs | published

    TERMINAL_STATUS = (
        'concluido', 'bloqueado_sem_fontes', 'bloqueado',
        'rejeitado_baixo_tom', 'rejeitado',
    )
    IN_PROGRESS_STATUS = ('em_execucao', 'em_andamento')

    candidatos = []
    descartados = {'sem_slug': 0, 'lista_negra': 0, 'status_terminal': 0,
                   'em_execucao': 0, 'sem_titulo_categoria': 0,
                   'elegibilidade': 0}
    for t in temas_potenciais:
        slug = t.get('slug')
        if not slug:
            descartados['sem_slug'] += 1
            continue
        if slug in blacklist:
            descartados['lista_negra'] += 1
            continue
        if slug in series_slugs or slug in published:
            descartados['lista_negra'] += 1
            continue
        if (t.get('status') or '') in TERMINAL_STATUS:
            descartados['status_terminal'] += 1
            continue
        if (t.get('status') or '') in IN_PROGRESS_STATUS:
            descartados['em_execucao'] += 1
            continue
        if not t.get('titulo') or not t.get('categoria'):
            descartados['sem_titulo_categoria'] += 1
            continue
        # Elegibilidade §5: >= 3 capitulos, >= 3 fontes acessiveis.
        caps = t.get('capitulos_estimados') or 0
        fontes = t.get('fontes_conhecidas') or []
        if caps < 3 or len(fontes) < 3:
            descartados['elegibilidade'] += 1
            continue
        candidatos.append(t)

    print(f"🔎 {len(candidatos)} candidato(s) apos filtro "
          f"(descartes: {descartados}).")

    # --- §4.2 Pontuacao -------------------------------------------------------
    ranked = []
    for c in candidatos:
        total, breakdown, evidencias = score_candidate(c, ja_titles)
        ranked.append({
            'slug': c['slug'], 'titulo': c.get('titulo'),
            'categoria': c.get('categoria'), 'score': total,
            'breakdown': breakdown, 'evidencias': evidencias,
        })
        print(f"   - {c['slug']}: {total}/100 "
              f"(M{breakdown['misterio']}/30 F{breakdown['fontes']}/25 "
              f"S{breakdown['serie']}/20 T{breakdown['tom']}/15 "
              f"O{breakdown['originalidade']}/10)")
    ranked.sort(key=lambda x: x['score'], reverse=True)
    top = ranked[0] if ranked else None

    oldest = sorted(
        aguardando,
        key=lambda t: (t.get('data_pesquisa') or t.get('adicionado_em') or '9999'),
    )[:5]
    oldest_slugs = [
        {'slug': t.get('slug'), 'data': t.get('data_pesquisa') or t.get('adicionado_em')}
        for t in oldest
    ]

    if lock:
        print('🔒 BACKLOG LOCK ligado — nenhum tema novo neste ciclo. '
              '5 pautas mais antigas aguardando:')
        for o in oldest_slugs:
            print(f"   - {o['slug']} ({o['data']})")
        write_outputs({
            'reason': 'backlog_lock', 'health': health,
            'backlog_lock': True, 'backlog_count': backlog_count,
            'candidates': len(ranked),
            'top_candidate': top,
            'backlog_oldest': oldest_slugs,
        })
        return 0

    if not ranked:
        print('📭 0 candidatos apos filtro. Encerrando sem pauta.')
        write_outputs({
            'reason': 'no_candidates', 'health': health,
            'backlog_lock': False, 'backlog_count': backlog_count,
            'candidates': 0, 'top_candidate': None,
            'backlog_oldest': oldest_slugs,
        })
        return 0

    vencedor = None
    for r in ranked:
        if r['score'] >= SCORE_MINIMO:
            vencedor = r
            break
        print(f"   ✗ {r['slug']}: score {r['score']}/100 — abaixo do minimo "
              f"({SCORE_MINIMO}), descartado.")
    if vencedor is None:
        print(f'📭 Nenhum candidato atingiu {SCORE_MINIMO}/100. '
              'Encerrando sem pauta.')
        write_outputs({
            'reason': 'below_minimum', 'health': health,
            'backlog_lock': False, 'backlog_count': backlog_count,
            'candidates': len(ranked),
            'top_candidate': top,
            'backlog_oldest': oldest_slugs,
        })
        return 0

    tema = next(c for c in candidatos if c['slug'] == vencedor['slug'])
    print(f"🏆 Vencedor: {vencedor['slug']} (score {vencedor['score']}/100) — "
          f"Misterio {vencedor['breakdown']['misterio']}/30, "
          f"Fontes {vencedor['breakdown']['fontes']}/25, "
          f"Serie {vencedor['breakdown']['serie']}/20, "
          f"Tom {vencedor['breakdown']['tom']}/15, "
          f"Originalidade {vencedor['breakdown']['originalidade']}/10.")

    # --- Fontes reais via NVIDIA (opcional; placeholders se ausente) --------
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
                            except Exception:
                                return []
                        print(f"⚠️ NVIDIA API erro {resp.status}")
                        return []
            query = f"{tema['titulo']} {tema.get('observacao', '')} Brasil fontes reais"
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

    # --- Relatorio bruto + pauta (inalterados em formato) --------------------
    cat_slug = slugify_cat(tema['categoria'])
    pasta_sugestoes = SUGESTOES_ROOT / cat_slug.upper()
    pasta_sugestoes.mkdir(parents=True, exist_ok=True)

    ts = now_stamp()
    slug = tema['slug']
    relatorio_path = pasta_sugestoes / f"{ts}_pesquisa_{slug}.md"

    fm = f"""---
de: pesquisador
data: {now_iso()}
categoria: {cat_slug}
tema: {tema['titulo']}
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
    obs = (tema.get('observacao') or '').lower()
    if any(k in obs for k in ['encerrad', 'arquivo sumid', 'silenci', 'acobertament']):
        padroes.append('Silêncio Oficial')
    if any(k in obs for k in ['mort', 'desaparec', 'suicíd', 'encontrad mort']):
        padroes.append('Testemunha Desaparecida')
    if any(k in obs for k in ['restrit', 'acesso negad', 'terras indígen', 'unidad conserv', 'propriedad privad']):
        padroes.append('Local Proibido')
    if any(k in obs for k in ['antig', 'século', 'cronista', 'orrellana', 'acun', 'eco', 'repet']):
        padroes.append('Eco Temporal')
    if any(k in obs for k in ['artefat', 'simbol', 'escrit', 'petroglif', 'geoglif', 'estrutur']):
        padroes.append('Artefato Anômalo')

    relatorio_md = f"""{fm}
# RELATÓRIO DE PESQUISA — {tema['titulo']}

## Fato Central
{tema.get('observacao', 'Pesquisa automática — completar com detalhes factuais.')}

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
Tema: {tema['slug']} | Score: {vencedor['score']}/100 (Mistério {vencedor['breakdown']['misterio']}/30, Fontes {vencedor['breakdown']['fontes']}/25, Série {vencedor['breakdown']['serie']}/20, Tom {vencedor['breakdown']['tom']}/15, Originalidade {vencedor['breakdown']['originalidade']}/10) | Fontes: {'NVIDIA API' if NVIDIA_API_KEY else 'Placeholders (requer preenchimento manual)'}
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
assunto: Pauta de pesquisa - {tema['titulo']}
thread_id: pesquisa-{slug}-{ts[:8]}
status: nova
resposta_obrigatoria: sim
prazo_resposta: {(datetime.now(timezone(timedelta(hours=-3))) + timedelta(hours=24)).isoformat()}
serie: {slug}
categoria: {cat_slug}
fontes_reais: {'sim' if NVIDIA_API_KEY else 'placeholder'}
total_capitulos_estimados: {tema.get('capitulos_estimados', 3)}
nivel_risco: baixo
---
"""

    pauta_md = f"""{pauta_fm}
# PAUTA DE PESQUISA — {tema['titulo']}

## Fato Central
{tema.get('observacao', 'Pesquisa automática — completar com detalhes factuais.')}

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
Tema: {tema['slug']} | Score: {vencedor['score']}/100 | Fontes: {'NVIDIA API' if NVIDIA_API_KEY else 'Placeholders (requer preenchimento manual)'}
Padrões detectados: {', '.join(padroes) if padroes else 'Nenhum'}.
"""

    pauta_path.write_text(pauta_md, encoding='utf-8')
    print(f"📤 Pauta para Escritor salva: {pauta_path}")

    # --- Atualizacao das listas (somente quando ha vencedor) ----------------
    for t in temas_potenciais:
        if t.get('slug') == slug:
            t['status'] = 'em_execucao'
            t['observacao'] = (
                f"Pesquisa iniciada automaticamente {ts}. "
                f"Pauta entregue ao Escritor (thread_id: pesquisa-{slug}-{ts[:8]}). "
                f"Score {vencedor['score']}/100. "
                f"Padrões: {', '.join(padroes) if padroes else 'Nenhum'}."
            )
            break
    pot_data['ultima_atualizacao'] = now_iso()
    save_json(POTENCIAIS_PATH, pot_data)

    nova_entrada = {
        "slug": slug,
        "titulo": tema['titulo'],
        "categoria": tema['categoria'],
        "capitulos_publicados": 0,
        "ultimo_capitulo": None,
        "data_ultima_publicacao": None,
        "status": "em_execucao",
        "observacao": f"Pesquisa concluída e pauta entregue ao Escritor (pesquisa-{slug}-{ts[:8]}) em {now_iso()}. {len(fontes_reais)} fontes ({'NVIDIA API' if NVIDIA_API_KEY else 'placeholders'}). Score {vencedor['score']}/100. Padrões: {', '.join(padroes) if padroes else 'Nenhum'}. Aguardando escrita. Não repetir pesquisa."
    }
    temas_ja.append(nova_entrada)
    ja_data['ultima_atualizacao'] = now_iso()
    save_json(JA_PESQ_PATH, ja_data)

    serie_existe = False
    for s in series_list:
        if s.get('slug') == slug:
            s['status'] = 'ativa'
            s['ultima_atualizacao'] = now_iso()
            s['observacao'] = f"Pauta entregue ao Escritor. Aguardando escrita do capítulo 1. Thread: pesquisa-{slug}-{ts[:8]}"
            serie_existe = True
            break
    if not serie_existe:
        series_list.append({
            "slug": slug,
            "titulo": tema['titulo'],
            "categoria": tema['categoria'],
            "capitulos_planejados": tema.get('capitulos_estimados', 3),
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

    write_outputs({
        'slug': slug,
        'relatorio': str(relatorio_path),
        'pauta': str(pauta_path),
        'padroes': ','.join(padroes),
        'selection': 'winner',
        'reason': 'selected',
        'score': vencedor['score'],
        'score_breakdown': vencedor['breakdown'],
        'health': health,
        'backlog_lock': False,
        'backlog_count': backlog_count,
        'candidates': len(ranked),
        'top_candidate': top,
        'backlog_oldest': oldest_slugs,
    })

    print(f"SLUG={slug}")
    print(f"RELATORIO={relatorio_path}")
    print(f"PAUTA={pauta_path}")
    print(f"PADROES={','.join(padroes)}")
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:
        # Nunca sair sem escrever pesquisador_outputs.json: o workflow
        # depende dele no passo seguinte (if: always()).
        print(f'❌ Erro inesperado: {e}')
        try:
            write_outputs({'reason': 'error', 'error': str(e)})
        except Exception:
            pass
        sys.exit(1)
