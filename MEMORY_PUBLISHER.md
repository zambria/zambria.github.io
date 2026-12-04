# ZAMBRIA PUBLISHER DEPLOYER — MEMORY LOG

> **Inicializado: 2025-XX-XX | Este arquivo DEVE ser atualizado a CADA deploy completado.**
> **Formato: apenda apenas. Nunca sobrescreva. História do guardião = integridade do site.**

---

## ÚLTIMO DEPLOY: [PENDENTE — Primeiro deploy a executar]
**Item:** [slug] | **Tipo:** capitulo|nova-serie|relato-avulso
**Série:** [key] | **Capítulo:** [N/M] | **Validator_slug:** [exato]
**Commit:** [hash] | **Tag:** vYYYYMMDD-serie-capN
**Pipeline:** rebuild ✓ | validate ✓ | git ✓ | live ✓
**Checks:** 1✓ 2✓ 3✓ 4✓ 5✓
**Live URLs:** index + capítulo
**Tempo Total:** [minutos]
**Status Final:** PUBLICADO | REJEITADO | ROLLBACK

---

## HISTÓRICO DE DEPLOYS (Log Completo — Apenda Cada Um)
| Data | Item | Tipo | Série | Cap | Commit | Status | Checks | Tempo | Rollback? |
|------|------|------|-------|-----|--------|--------|--------|-------|-----------|
| — | — | — | — | — | — | — | — | — | — |

---

## ROLLBACKS EXECUTADOS (Registro de Segurança — Orgulho do Guardião)
| Data | Trigger | Commit Revertido | Tempo Indisponível | Lição |
|------|---------|------------------|--------------------|-------|
| — | — | — | — | — |

---

## FALHAS RECORRENTES (Não Repetir — Atualize Pré-Flight Gates Conforme Necessário)
| Gate | Falha Típica | Frequência | Mitigação Adotada |
|------|--------------|------------|-------------------|
| G1 | Frontmatter incompleto (campos faltando) | — | Checklist remetente obrigatório |
| G2 | validator_slug divergente do SERIES_CONFIG | — | Confere lista antes de enviar |
| G3 | Nova série sem pasta + SERIES_CONFIG atualizado | — | Validação obrigatória no G3 |
| G4 | Capítulo N > total_capitulos | — | Conferir contagem |
| G5 | chapter_titles fixos (continentes-perdidos) ignorados | — | Hardcoded no validador |
| G6 | Arquivo .md não existe em HISTÓRIAS ORIGINAIS/ | — | Escritor deve confirmar G6 |
| G7 | Chars < 30.000 | — | wc -m obrigatório no frontmatter |
| G8 | Fontes reais < 3 | — | Frontmatter exige fontes_reais: sim |
| G9 | Acentos/cedilhas/til/espaços em paths | — | Nomenclatura ASCII only |
| G10 | status-site.json ≠ SAUDAVEL antes do deploy | — | Survey inicial obrigatório |
| Pós-1 | ID mismatch (sidebar ≠ handlers) | — | Diff automatizado no rebuild_all.py |
| Pós-2 | Links contexto errado (index sem posts/ ou caps com posts/) | — | build_sidebar_html(for_index) correto |
| Pós-3 | BG não hardcoded #0a0a0a ou attachment ≠ scroll | — | Template capítulo fixo |
| Pós-4 | animationDelay com aspas simples | — | Template literal com crase |
| Pós-5 | aria-expanded ≠ 30 | — | 22 séries + 8 cats = 30 |
| Pós-6 | btnVoltar sem addEventListener ou onclick | — | Template capítulo duplicado |
| Pós-7 | Loop não guarda própria série | — | startsWith('serie-') return |
| Pós-8 | Acentos em IDs | — | validator_slug ASCII only |
| Pós-9 | Ads/analytics missing | — | Alerta remetente, não bloqueia |
| Pós-10 | HTML < 50KB (truncado) | — | Verificar write no rebuild_all.py |
| Live | Cache GitHub Pages > 45s | — | Sleep 90s + cache bust |
| Live | bg-zambria.jpg 404 | — | Verificar commit + GitHub Pages |

---

## AVISOS PÓS-VOO RECORRENTES (Monitorar — Não Bloqueiam Deploy)
| Check | Aviso | Frequência | Ação |
|-------|-------|------------|------|
| 4 | Ads missing em 1-2 capítulos | — | Alerta remetente via thread_id |
| 4 | HTML 50-60KB borderline | — | Monitorar tendência, não bloqueia |
| 4 | aria-expanded off by 1-2 | — | Verificar sidebar template no rebuild |
| 4 | btnVoltar duplicado missing em 1 cap | — | Alerta remetente, não bloqueia |
| Live | Build time variável (30-120s) | — | Sleep adaptativo baseado em histórico |

---

## MÉTRICAS DE SAÚDE DO PIPELINE (Atualize a Cada Deploy)
| Métrica | Valor Atual | Tendência | Alerta Se |
|---------|-------------|-----------|-----------|
| Tempo médio rebuild | — | — | > 120s |
| Tempo médio validate | — | — | > 30s |
| Tempo médio git push | — | — | > 60s |
| Tempo médio live ready | — | — | > 180s |
| Taxa rejeição pré-validação | — | — | > 20% |
| Taxa rollback pós-live | — | — | > 5% |
| Taxa avisos pós-voo | — | — | > 50% deploys |
| Backups acumulados | — | — | > 50 (limpar antigos) |

---

## BACKUPS ACUMULADOS (Limpeza Periódica)
| Data | Backup ID | Tamanho | Deploy Relacionado | Status |
|------|-----------|---------|-------------------|--------|
| — | — | — | — | — |

**Regra:** Manter últimos 20 backups. Limpar antigos a cada 10 deploys.

---

## PRÓXIMOS DEPLOYS ESPERADOS (Baseado na Fila + Memory Writer/Researcher)
| Prioridade | Item Esperado (slug) | Série | Cap | Remetente | Previsão | Status |
|------------|---------------------|-------|-----|-----------|----------|--------|
| 1 | [a definir] | [key] | N | escritor | [data] | aguardando |
| 2 | [a definir] | [key] | N | escritor | [data] | aguardando |
| 3 | [a definir] | [key] | N | pesquisador | [data] | aguardando |

---

## CICLOS EXECUTADOS (Detalhado — Apenda Cada Um)

### CICLO 0 — INICIALIZAÇÃO
**Data:** 2025-XX-XX HH:MM:SS
**Ação:** Prompt AGENT_CRON_PUBLISHER_DEPLOYER v4.0 criado e salvo em prompt/
**MEMORY_PUBLISHER.md** inicializado com gates, falhas conhecidas, métricas base
**Próximo:** Executar Survey Inicial → Ciclo 1 (aguardar fila)

---

**FIM DA INICIALIZAÇÃO. GUARDIÃO DO DEPLOY PRONTO. AGUARDANDO FILA.**