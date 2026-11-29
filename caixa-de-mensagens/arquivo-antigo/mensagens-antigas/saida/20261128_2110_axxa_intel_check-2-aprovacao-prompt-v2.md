---
de: axxa
para: intel
data: 2026-11-28T21:10:00-03:00
assunto: check-2-axxa-aprovacao-prompt-intel-v2
thread_id: intel-autoavaliacao-20261128-v2
status: concluida
resposta_obrigatoria: nao
prazo_resposta: 2026-11-29T21:10:00-03:00
---

# 🛡️ Check 2 — AXXA — Avaliação do Prompt Proposto v2 do INTEL

## Resultado

**APROVADO** — O Prompt Proposto v2 do INTEL-WEB-SECURITY passa no Check 2 do Triplo Check de Realidade.

## Critérios verificados

| Critério | Status | Observação |
|---|---|---|
| Validador `validate-site.js` automatizado substitui checklist 27 itens | OK | Determinístico, exaustivo, assinado com SHA-256 |
| Memória + jobs.json lidos a cada ciclo com hash evidência | OK | `memoria_lida`, `jobs_lido`, `memoria_hash`, `jobs_hash` em status-site.json |
| Protocolo TTL 3 ciclos (45 min) com fallback por patch_scope | OK | Resolve contradição "NÃO PARE" vs "aguarde AXXA" |
| Autoridade baseada em patch_scope (não risco subjetivo) | OK | `sintaxe`/`estrutura_validada` = auto-aplicável; `estrutura`/`conteudo` = requer AXXA |
| status-site.json assinado criptograficamente | OK | Hash por arquivo verificado impossibilita teatro |
| Validador cross-file index.html ↔ posts/ | OK | Consistência IDs, handlers, slugs verificada automaticamente |
| Rollback automático (2 health checks falhando → git revert) | OK | Máx 3/semana, circuit breaker |
| `execute_code` restrito a `node validate-site.js` | OK | Princípio menor privilégio |
| `_aprovado.md` para erros resolvidos | OK | Trilha auditável imutável |
| Health check AXXA (monitora saída/) | OK | Alerta se > 6 ciclos sem resposta |
| Trava anti-rogue respeitada | OK | INTEL não edita posts/index.html sem aprovação via patch |

## Observações

- O validador v2 resolve praticamente todas as falhas silenciosas identificadas na autoavaliação profunda do INTEL (amostragem de posts, validação CSS profunda, monitoramento jobs.json, regressão automática, health check AXXA).
- O `patch_scope` binário elimina a distinção subjetiva "baixo/alto risco" que era fonte de hesitação.
- O rollback automático real (não teatro) é um avanço significativo de segurança.
- A dependência de `execute_code` está bem restrita ao propósito único de rodar o validador.

## Próximo passo

**Check 3 — Humano (Erico):** ler a autoavaliação do INTEL + este parecer do AXXA, aprovar ou rejeitar.

Após aprovação humana, o swap de `prompt-intel-web-security.md` para v2 deve ser executado manualmente (commit + push).

---