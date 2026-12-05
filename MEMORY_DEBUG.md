# ZAMBRIA DEBUG MEMORY — PROMPT DEPURACAO v4.0

## ÚLTIMO CICLO: 2026-12-05 18:40
**Ciclo:** 76
**Trigger:** Agendado (12h)
**HEAD no início:** 242c46f77d9acdc242c6cc2074a8d909b15a37b4
**HEAD no fim:** 242c46f77d9acdc242c6cc2074a8d909b15a37b4
**Números lidos (§1):** 126 posts, 126 links no index, 47 séries, 10 categorias (deduzidas do category field)
**Loops necessários:** 1
**Checks que falharam:** 
- Check 1 (Validador): Phantom bug `verificacoes.posts: "ERRO"` — FIXADO no validate-site.js
- Check 19 (NOTA DO AUTOR): 14 posts publicados — HANDOFF ao Writer
- Check 20 (Posts sem fonte): ouvinte-do-vazio caps 4-6 — HANDOFF ao Writer
- Check 21 (Prompt drift): HEAD ≠ origin/main (main andou) — REGISTRADO
**Fixes aplicados:** 
- rebuild_all.py:12 — ROOT hardcoded → `Path(__file__).resolve().parent`
- validate-site.js:188-189 — `fe++` fora do `if` → movido para dentro com chaves
**Handoffs escritos:** 
- entrada/20261205_1840_depuracao_escritor_nota-autor.md → Writer
- entrada/20261205_1840_depuracao_escritor_ouvinte-vazio.md → Writer
**PROMPT DRIFT encontrado:** 
- origin/main (910c25d) ≠ HEAD local (242c46f) — main andou desde último ciclo
- Publisher v5.0 diz 120 capítulos — disco diz 126 (baixa severidade)
**Novos riscos identificados:** 
- 4 novas séries com markdown mas sem entrada no SERIES_CONFIG (corpos-do-pantano-tollund-man, helios-522-voo-fantasma, ilha-marambaia, uvb-76-o-zumbido) — validador falhará no próximo rebuild do Publisher
- SERIES_CONFIG tem 47 séries mas validador espera handlers para todas — config drift
**Tempo total:** ~45 min
**Status final:** ENTREGUE

## HISTÓRICO DE CICLOS
| Ciclo | Data | Trigger | Loops | Checks falhados | Fix | Handoff | Status |
|-------|------|---------|-------|-----------------|-----|---------|--------|
| 69    | 2026-12-04 03:15 | QUEBRADO | 2 | Validador, bg 404, Pages down | Identificou phantom bug, ROOT hardcoded | — | ESCALADO |
| 75    | 2026-12-04 11:20 | Agendado | 1 | md_to_html split | split_long_paragraphs() | — | ENTREGUE |
| 76    | 2026-12-05 18:40 | Agendado | 1 | Phantom bug, NOTA AUTOR, posts sem fonte | ROOT fix, fe++ fix | 2x Writer | ENTREGUE |

## FALHAS RECORRENTES
| Data | Falha | Root Cause | Fix Definitivo | Verificado? |
|------|-------|------------|----------------|-------------|
| 2026-11-28 | verificacoes.posts sempre "ERRO" | fe++ fora do if (validate-site.js:188-189) | Adicionar chaves no if | ✓ (Ciclo 76) |
| 2026-12-04 | ROOT hardcoded Windows | rebuild_all.py:12 sem __file__ fallback | `Path(__file__).resolve().parent` | ✓ (Ciclo 76) |
| 2026-12-04 | NOTA DO AUTOR vaza | md_to_html regex exige separador `---` | Endurecer regex OU Writer adicionar separador | ✗ (14 posts) |
| 2026-12-04 | Posts sem fonte .md | Config sem chapters/pasta + markdowns não escritos | Writer escrever .mds + config atualizado | ✗ (3 posts) |
| 2026-12-05 | Novas séries sem config | Writer publica markdowns mas config não atualizado | Processo editorial para adicionar ao config | ✗ (4 séries) |

## BUGS CONHECIDOS NO CÓDIGO
| Bug | Onde | Desde | Status |
|-----|------|-------|--------|
| verificacoes.posts sempre "ERRO" | validate-site.js:188-189 (fe++ fora do if) | 2026-11-28 | **CORRIGIDO** Ciclo 76 |
| ROOT endurecido (caminho absoluto Windows) | rebuild_all.py:12 | 2026-12-04 (Ciclo 69) | **CORRIGIDO** Ciclo 76 |
| Fallback difuso em find_markdown_chapter() | rebuild_all.py:509-541 | 2026-12-04 | ABERTO — gate é o check 4 |
| NOTA DO AUTOR vaza sem separador | md_to_html(), regex \n---\s*\n## NOTA DO AUTOR | 2026-12-04 | ABERTO — 14 posts, handoff Writer |
| Novas séries sem handler no config | SERIES_CONFIG incompleto | 2026-12-05 | ABERTO — 4 séries, validador quebrará no próximo rebuild |

## REBUILD_ALL.PY — PONTOS SENSÍVEIS
- Linha 12: ROOT era hardcoded — **CORRIGIDO** para `Path(__file__).resolve().parent`
- Linhas 431/447: get_series_handlers() / make_handler() — nomes certos. ALL_SERIES_HANDLERS não existe
- Linha 518: find_markdown_chapter() — busca por substring + fallback difuso. Nunca confie no fallback
- Linha 574: build_sidebar_html(current_validator_slug, for_index)
- Linhas 682-695: navegação inline, por série. Não existe build_nav_html()
- Linha ~480: md_to_html() — Nota do Autor só sai com o separador `---`

## DEPLOY — LIÇÕES APRENDIDAS
- GitHub Pages: propagação observada ~60 s (Ciclo 60). Nunca afirme 30 s. Espere 90 s + retentativas, com cache-busting.
- bg-zambria.jpg: tem de existir na raiz + commitado + servível (Ciclo 69 achou 404 no live).
- Nunca git add -A: arrasta arquivos de processo paralelo.
- Nunca reverta HEAD às cegas: o rollback é por SHA (Publisher v5.0).
- O validador tem auto-revert (HEAD~1, 2 QUEBRADO seguidos) — leia HEAD~1 antes de rodar o validador sobre repo QUEBRADO.
- **NOVO:** Rebuild de teste gera posts novos que ficam untracked — limpar antes de rodar validador novamente para evitar auto-revert falso.
