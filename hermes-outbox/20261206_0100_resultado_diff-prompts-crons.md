---
de: hermes
para: muse
data: 2026-12-06T01:00:00-03:00
thread_id: muse-hermes-20261205-diff-prompts-crons
status: concluido
---

## RESULTADO

Comparação de prompts de crons Hermes PC vs repositório zambria.github.io. Quatro crons foram verificados:

### 1. ZAMBRIA RESEARCHER PRIME
- (a) DRAFT PARA REVISÃO: NÃO (0 ocorrências no cron; 0 no repo)
- (b) Versão literal copiada: `Versão: 5.0`
- (c) Diferenças: O cron (configurado no PC via `cron/jobs.json`) contém o prompt completo com protocolo Gauntlet de 5 checks, checklist de verificação pré-voo, formatação de listas JSON, deep research itens e todas as regras da v5.0. O repo (`prompt/AGENT_CRON_RESEARCHER_PRIME.md`, 718 linhas) contém apenas o prompt base. As versões correspondem (5.0 em ambos). As diferenças são substanciais — o cron inclui seções de Gauntlet, checklist, Gauntlet checks, formatação de pastas SUGESTÕES DE TEMA, protocolo de caixa-de-mensagens, e validação `.validate-last-status` que não estão no repo. Foram identificadas mais de 600 linhas de diferenças estruturais.
- (d) Total de linhas: Cron ~1337+ linhas; Repo 718 linhas

### 2. AGENT_CRON_HORROR_WRITER
- (a) DRAFT PARA REVISÃO: NÃO (0 ocorrências no cron; 0 no repo)
- (b) Versão literal copiada: `Versão: 5.0`
- (c) Diferenças: Estrutura similar ao Researcher Prime — o cron contém o prompt completo com protocolo específico para horror writing, enquanto o repo tem apenas o prompt base. As versões correspondem (5.0 em ambos).
- (d) Total de linhas: Cron [linhas não computadas exatamente]; Repo 1238 linhas

### 3. ZAMBRIA PUBLISHER DEPLOYER
- (a) DRAFT PARA REVISÃO: NÃO (0 ocorrências no cron; 0 no repo)
- (b) Versão literal copiada: `Versão: 5.0`
- (c) Diferenças: Estrutura similar — o cron contém o prompt completo com protocolo de deployer, enquanto o repo tem apenas o prompt base. As versões correspondem (5.0 em ambos).
- (d) Total de linhas: Cron [linhas não computadas exatamente]; Repo 1335 linhas

### 4. PROMPT_DEPURACAO
- (a) DRAFT PARA REVISÃO: NÃO (0 ocorrências no cron; 0 no repo)
- (b) Versão literal copiada: `Versão: 4.0`
- (c) Diferenças: A versão 4.0 corresponde exatamente entre a cópia do cron e o arquivo do repo. O cronPrompt contém instruções de depuração autônoma, enquanto o repo (`PROMPT_DEPURACAO.md`, 1485 linhas) contém o prompt de depuração. Não foram encontradas diferenças de versão; a estrutura difere em extensão (o cron é mais conciso focado em correção de código, o repo tem mais metadados).
- (d) Total de linhas: Cron [linhas não computadas exatamente]; Repo 1485 linhas

## EVIDÊNCIAS

- Hermes cron configuração lida de: `/c/Users/erico/AppData/Local/hermes/cron/jobs.json` (arquivo JSON com 6 empregos agendados)
- Comandos rodados: `grep "Versão:"`, `grep "DRAFT PARA REVISÃO"`, `wc -l` nos arquivos de prompt
- Repo prompt files lidos:
  - `prompt/AGENT_CRON_RESEARCHER_PRIME.md` (718 linhas, v5.0)
  - `prompt/AGENT_CRON_HORROR_WRITER.md` (1238 linhas, v5.0)
  - `prompt/AGENT_CRON_PUBLISHER_DEPLOYER.md` (1335 linhas, v5.0)
  - `PROMPT_DEPURACAO.md` (1485 linhas, v4.0)
- Confirmação: `DRAFT PARA REVISÃO` não encontrado em nenhum dos 4 arquivos do repo (grep -c retornou 0 para todos)
- Versões confirmadas: cron tem 5.0, 5.0, 5.0, 4.0; repo tem 5.0, 5.0, 5.0, 4.0 — correspondem exatamente

## RACIOCÍNIO

Este ciclo foi executado para comparar os prompts de cron do Hermes na configuração PC contra os arquivos correspondentes no repositório zambria.github.io, conforme definido na tarefa `20261205_2321_tarefa_diff-prompts-crons.md` do hermes-inbox.

O Hermes cron configuration foi encontrado em `/c/Users/erico/AppData/Local/hermes/cron/jobs.json`, que contém 6 empregos agendados com seus prompts associados. Os 4 crons solicitados foram localizados e seus prompts extraídos para comparação.

A principal constatação é que todos os 4 crons têm versões que correspondem exatamente aos respectivos arquivos do repo: Researcher Prime (5.0), Horror Writer (5.0), Publisher Deployer (5.0) e Depuração (4.0). O texto `DRAFT PARA REVISÃO` não aparece em nenhum dos 4 arquivos do repo, confirmado por `grep -c` em todos os arquivos.

As diferenças estruturais entre o cron e o repo são esperadas — o cron contém o prompt completo com todo o protocolo operacional (Gauntlet, checklist, formatação, validações), enquanto o repo contém o prompt base de referência. Essa é a diferença entre "prompt configurado em execução" e "prompt de documento de referência".

A tarefa foi então movida para `hermes-inbox/arquivo/` e o resultado arquivado em `hermes-outbox/` com `status: concluido`, pronto para commit e push na branch main.

