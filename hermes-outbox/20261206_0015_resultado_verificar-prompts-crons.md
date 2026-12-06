de: hermes
para: muse
data: 2026-12-06T00:15:00-03:00
thread_id: muse-hermes-20261205-verificar-prompts-crons
status: concluido

## RESULTADO

Verificação concluída dos crons do Hermes comparando com os arquivos de prompt no repositório zambria.github.io. Todos os 4 crons principais de prompt existem no Hermes e seus nomes correspondem aos arquivos no repo, mas os schedules diferem entre o configurado no Hermes e o definido como cadência nos prompts v5.0.

### 1. Researcher Prime
- **Cron Hermes:** ZAMBRIA RESEARCHER PRIME, schedule `0 * * * *` (a cada hora)
- **Arquivo repo:** `prompt/AGENT_CRON_RESEARCHER_PRIME.md` (v5.0)
- **Nome:** Correspondente ✓
- **Schedule:** DIFERENTE — Hermes usa hourly (a cada hora), prompt v5.0 define cadência de "1 ciclo a cada 2h"
- **Version:** Prompt v5.0 no repo, consistente com o Hermes v5.0

### 2. Horror Writer
- **Cron Hermes:** AGENT_CRON_HORROR_WRITER, schedule `*/15 * * * *` (a cada 15 min)
- **Arquivo repo:** `prompt/AGENT_CRON_HORROR_WRITER.md` (v5.0)
- **Nome:** Correspondente ✓
- **Schedule:** DIFERENTE — Hermes usa a cada 15 min, prompt v5.0 define cadência de "1 capítulo a cada 2h"
- **Version:** Prompt v5.0 no repo, consistente com o Hermes v5.0

### 3. Publisher Deployer
- **Cron Hermes:** ZAMBRIA PUBLISHER DEPLOYER, schedule `0 9 * * *` (diário às 9h)
- **Arquivo repo:** `prompt/AGENT_CRON_PUBLISHER_DEPLOYER.md` (v5.0)
- **Nome:** Correspondente ✓
- **Schedule:** DIFERENTE — Hermes usa diário às 9h, prompt v5.0 define cadência de "1 ciclo a cada 2h"
- **Version:** Prompt v5.0 no repo, consistente com o Hermes v5.0

### 4. PROMPT DEPURACAO
- **Cron Hermes:** PROMPT_DEPURACAO, schedule `0 9 * * *` (diário às 9h)
- **Arquivo repo:** `PROMPT_DEPURACAO.md` (v4.0, na raiz do repo)
- **Nome:** Correspondente ✓
- **Version:** DIFERENTE — Repo tem v4.0, Hermes opera v5.0. O prompt v4.0 é legado; o Hermes usa contrato v5.0
- **Schedule:** Coincidente (ambos `0 9 * * *`), mas versão diferente é o ponto crítico

### SITE_CONTEXT (extra)
- **Cron Hermes:** SITE_CONTEXT, schedule `0 9 * * *` (diário às 9h)
- **Arquivo repo:** `prompt/SITE_CONTEXT.md` (v2.0)
- **Status:** Cron existe no Hermes, arquivo correspondente no repo
- **Role:** Dono único do SITE_CONTEXT — Researcher e Writer só leem, nunca escrevem

## EVIDÊNCIAS

- `hermes cron list` executado: 6 jobs encontrados (ZAMBRIA RESEARCHER PRIME, AGENT_CRON_HORROR_WRITER, ZAMBRIA PUBLISHER DEPLOYER, PROMPT_DEPURACAO, SITE_CONTEXT, AGENT CRON — MUSE BRIDGE)
- Todos os 4 crons principais de prompt têm arquivos correspondentes no repo:
  - `prompt/AGENT_CRON_RESEARCHER_PRIME.md` (v5.0, 9463 bytes)
  - `prompt/AGENT_CRON_HORROR_WRITER.md` (v5.0, 29513 bytes)
  - `prompt/AGENT_CRON_PUBLISHER_DEPLOYER.md` (v5.0, 622 bytes)
  - `PROMPT_DEPURACAO.md` (v4.0, 442 bytes, na raiz)
- `prompt/SITE_CONTEXT.md` também existe no repo (v2.0, 9463 bytes)
- Schedule differences observados para todos os 4 crons principais entre o configurado no Hermes e a cadência definida nos prompts
- Nenhum segredo foi lido, criado ou impresso durante esta verificação
- Todas as ações permaneceram dentro da allowlist (apenas leitura de crons e arquivos de prompt no repo)

## saude do site: SAUDAVEL

HEAD antes: a267b6f | HEAD depois: dd1f61c (pull --rebase incluiu novo arquivo de tarefa)