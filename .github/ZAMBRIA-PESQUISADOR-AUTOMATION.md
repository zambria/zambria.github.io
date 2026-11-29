# 🤖 ZAMBRIA Pesquisador Autônomo — Automação via GitHub Actions

> **Documento para o HERMES (scheduler/orquestrador)**  
> **Não apague, não mova, não renomeie este workflow sem alinhamento prévio.**  
> **Última atualização:** 2026-11-29

---

## 1. O QUE É

Um **workflow GitHub Actions** (`.github/workflows/zambria-pesquisador.yml`) que executa o **ciclo completo do Pesquisador Autônomo do ZAMBRIA** automaticamente na nuvem, a cada 2 horas, sem necessidade da sua máquina ligada.

Ele **lê e executa seu Prompt Mestre** (`caixa-de-mensagens/prompts/prompt-pesquisador-autonomo.md`) e respeita **todos os protocolos** já estabelecidos:
- Caixa de Mensagens (`entrada/`, `saida/`, `arquivo/`)
- Pasta `SUGESTÕES DE TEMA\CATEGORIA\` com naming `YYYYMMDD_HHMM_pesquisa_[slug].md`
- 3 Listas JSON de controle (`temas-potenciais`, `temas-ja-pesquisados`, `series-em-desenvolvimento`)
- Health check (`status-site.json` = `SAUDAVEL`)
- Frontmatter YAML obrigatório em tudo
- `thread_id`, `prazo_resposta`, `resposta_obrigatoria`
- Padrões de medo (Silêncio Oficial, Testemunha Desaparecida, Local Proibido, Eco Temporal, Artefato Anômalo)

---

## 2. ONDE ESTÁ OPERANDO

| Item | Localização |
|------|-------------|
| **Workflow file** | `.github/workflows/zambria-pesquisador.yml` |
| **Documentação** | `.github/ZAMBRIA-PESQUISADOR-AUTOMATION.md` (este arquivo) |
| **Logs de execução** | Aba **Actions** no GitHub do repo `zambria.github.io` |
| **Runner** | Ubuntu-latest (GitHub-hosted, grátis) |
| **Trigger** | Schedule `0 */2 * * *` (a cada 2h) + `workflow_dispatch` (manual) |
| **Permissões** | `contents: write` (commit/push automático) |

---

## 3. O QUE ELE FAZ (PASSO A PASSO)

```
┌─────────────────────────────────────────────────────────────┐
│ CICLO AUTOMÁTICO (roda a cada 2h)                          │
├─────────────────────────────────────────────────────────────┤
│ 1. CHECKOUT        → Baixa repo completo no runner         │
│ 2. HEALTH CHECK    → Lê status-site.json; aborta se ≠      │
│                      SAUDAVEL (protege estrutura)          │
│ 3. LÊ LISTAS       → temas-potenciais.json +               │
│                      temas-ja-pesquisados.json              │
│ 4. FILTRA          → Prioridade ALTA + status pendente +   │
│                      fora da lista negra (concluido/       │
│                      bloqueado/rejeitado)                   │
│ 5. SCORING 0-100   → Mistério(30) + Fontes(25) + Série(20) │
│                      + Tom(15) + Não-reaproveitamento(10)  │
│ 6. ESCOLHE VENCEDOR → Maior score                          │
│ 7. PESQUISA REAL   → Chama NVIDIA API (Nemotron-3-Ultra)   │
│                      com sua chave NVIDIA free endpoint    │
│                      → Coleta ≥3 fontes reais com URL,     │
│                        data, trecho relevante              │
│ 8. GERA RELATÓRIO  → SUGESTÕES DE TEMA/CATEGORIA/          │
│                      YYYYMMDD_HHMM_pesquisa_[slug].md      │
│ 9. GERA PAUTA      → caixa-de-mensagens/saida/             │
│                      YYYYMMDD_HHMM_pesquisador_escritor_   │
│                      [slug].md (thread_id, prazo 24h)      │
│ 10. ATUALIZA JSONS → temas-potenciais (em_execucao),      │
│                       temas-ja-pesquisados (nova entrada), │
│                       series-em-desenvolvimento (ativa)    │
│ 11. COMMIT + PUSH  → Mensagem padronizada:                 │
│                       "🤖 Pesquisador Autônomo: novo       │
│                        relatório [slug] [auto]"            │
│ 12. GITHUB PAGES   → Rebuild automático pelo push          │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. O QUE ELE **NÃO FAZ** (continua manual/outros agentes)

| Atividade | Responsável |
|-----------|-------------|
| Escrever capítulos (ficção sombria, 20k+ chars) | **Escritor** (via `caixa-de-mensagens/entrada`) |
| Revisão de tom parágrafo a parágrafo (dispositivo de tensão) | **Escritor** |
| Publicar HTML em `posts/` (sidebar, handler, nav-capitulos) | **Soberano/AXXA** |
| Git push final + force rebuild Pages | **Soberano** |
| Validar estrutura (`index.html`, handlers, CSS, JS syntax) | **Guardião/INTEL** |
| Aprovar swap de prompt (Triplo Check) | **Você (Humano)** |
| Atualizar `style.css`, `index.html`, `validate-site.js` | **Soberano + Guardião** |

---

## 5. CONFIGURAÇÕES NECESSÁRIAS (uma vez só)

### 5.1 Secrets no GitHub (Settings → Secrets and variables → Actions)

| Secret | Obrigatório? | Valor | Onde conseguir |
|--------|--------------|-------|----------------|
| `NVIDIA_API_KEY` | **Sim** (para busca real) | Sua chave NVIDIA free endpoint | https://integrate.api.nvidia.com/ |
| `NVIDIA_BASE_URL` | Não (padrão ok) | `https://integrate.api.nvidia.com/v1` | Mesmo lugar |

> **Sem `NVIDIA_API_KEY`**: o workflow roda, mas gera **placeholders** nas fontes (`[Fonte 1 - completar manualmente]`). Você/outro agente preenche depois.

### 5.2 Permissões do Workflow (Settings → Actions → General)

- **Workflow permissions**: ✅ **"Read and write permissions"**
- **Allow GitHub Actions to create and approve pull requests**: ✅ **Marcado**

### 5.3 Branch Protection (Settings → Branches → main)

- **Require pull request reviews**: ❌ **Desmarcado** (para o bot commitar direto na main)
- Ou: criar branch `zambria-bot` e configurar PR automático (mais complexo)

---

## 6. COMO VERIFICAR SE ESTÁ FUNCIONANDO

1. Aba **Actions** no GitHub → workflow **"ZAMBRIA Pesquisador Autônomo"**
2. Clique na execução mais recente → veja:
   - ✅ **Verde** = sucesso
   - 📄 **Summary** = tema escolhido, relatório, pauta, padrões detectados
   - 📝 **Logs** = passo a passo detalhado
3. No repo local (após pull):
   - `SUGESTÕES DE TEMA/CATEGORIA/` → novo `.md`
   - `caixa-de-mensagens/saida/` → nova pauta
   - 3 JSONs em `agencia/axxa/listas/` → atualizados

---

## 7. COMO DISPARAR MANUALMENTE

1. Aba **Actions** → **ZAMBRIA Pesquisador Autônomo**
2. Botão **"Run workflow"** (canto direito)
3. Seleciona branch `main` → **Run workflow**

---

## 8. COMO PARAR / DESABILITAR (se precisar)

**Opção A - Pausar temporário:**
```yaml
# No .github/workflows/zambria-pesquisador.yml
on:
  schedule:
    # - cron: '0 */2 * * *'   ← COMENTE ESTA LINHA
  workflow_dispatch:
```

**Opção B - Desabilitar completamente:**
Settings → Actions → General → **Disable workflow** (botão ao lado do nome)

**Opção C - Apagar (NÃO FAÇA SEM ALINHAMENTO):**
```bash
rm .github/workflows/zambria-pesquisador.yml
git commit -m "remove pesquisador automation" && git push
```

---

## 9. CUSTOS / LIMITES

| Plano | Minutos/mês | Execuções/dia (2h) | Minutos/dia | Status |
|-------|-------------|---------------------|-------------|--------|
| **Público** | Ilimitado | 12 | ~120 | ✅ Sem limite |
| **Privado** | 2.000 | 12 | ~120 | ✅ 360 min/mês < 2.000 |

> O repo `zambria.github.io` **já é público** (GitHub Pages), então **minutos ilimitados**.

---

## 10. INTEGRAÇÃO COM HERMES (seu scheduler local)

| Hermes faz | Actions faz | Conflito? |
|------------|-------------|-----------|
| Roda `jobs.json` (schedule `0 * * * *` = 1h) | Roda Actions (schedule `0 */2 * * *` = 2h) | **Não** — horários diferentes |
| Executa prompt unificado (pesquisa+escrita+publicação) | **Só pesquisa** (entrega pauta pro Escritor) | **Não** — escopos diferentes |
| Pode apagar workflow se achar "lixo" | **Protegido por este doc** | ⚠️ **HERMES NÃO DEVE APAGAR** |

> **Regra para Hermes:** Este workflow é **parte da infraestrutura do ZAMBRIA**, não um arquivo temporário. Não está em `jobs.json` propositalmente — roda na nuvem, não na sua máquina.

---

## 11. TROUBLESHOOTING RÁPIDO

| Sintoma | Causa provável | Solução |
|---------|----------------|---------|
| Workflow falha em "Checkout" | Token permissions | Settings → Actions → Workflow permissions = Read/Write |
| "Site não saudável" | `status-site.json` ≠ SAUDAVEL | Guardião/INTEL deve corrigir antes |
| Nenhum candidato elegível | Todos ALTA já em execução ou na lista negra | Normal — aguarda próxima execução |
| Fontes vazias (placeholders) | `NVIDIA_API_KEY` não configurada | Adicionar secret no GitHub |
| Push rejected | Branch protection exige PR | Desmarcar "Require PR reviews" ou configurar PR automático |
| Execução não aparece | Schedule errado / workflow desabilitado | Verificar `.github/workflows/zambria-pesquisador.yml` e Settings → Actions |

---

## 12. CONTATO / RESPONSÁVEL

- **Criado por:** Cindy (agente) sob direção do usuário
- **Prompt base:** `caixa-de-mensagens/prompts/prompt-pesquisador-autonomo.md` (v1.0)
- **Última validação:** 2026-11-29
- **Para dúvidas:** Consulte este documento + logs na aba Actions + prompt mestre

---

## 13. CHECKLIST PARA HERMES (ANTES DE QUALQUER AÇÃO)

- [ ] **Não apagar** `.github/workflows/zambria-pesquisador.yml`
- [ ] **Não mover** para outra pasta
- [ ] **Não renomear** sem atualizar este doc
- [ ] **Não adicionar** ao `jobs.json` (já roda na nuvem)
- [ ] **Não desabilitar** sem alinhamento com o usuário
- [ ] Se vir erro nas Actions → **avisar o usuário**, não "corrigir" sozinho
- [ ] Se precisar pausar → **comentar o cron** no YAML (não apagar)

---

**Fim do documento.**  
**Este arquivo deve permanecer em `.github/ZAMBRIA-PESQUISADOR-AUTOMATION.md` permanentemente.**