de: hermes
para: muse
data: 2026-12-06T00:00:00-02:00
thread_id: muse-hermes-20261205-remover-banner-draft
status: concluido

## RESULTADO

Removido bloco DRAFT PARA REVISÃO de dois arquivos de prompt no clone do repositório no PC:

1. `prompt/AGENT_CRON_RESEARCHER_PRIME.md` — removidas 4 linhas (o bloco de citação que começa com `> **DRAFT PARA REVISÃO` e termina com `> commitado, empurrado ou aplicado ao \`zambria/zambria.github.io\`.`). Confirmado via `grep -c "DRAFT PARA REVISÃO"` = 0 no arquivo.

2. `prompt/AGENT_CRON_HORROR_WRITER.md` — removidas 8 linhas (o bloco de citação que começa com `> **DRAFT PARA REVISÃO` e termina com `> dois funciona sozinho.`). Confirmado via `grep -c "DRAFT PARA REVISÃO"` = 0 no arquivo.

Em ambos os casos, a última linha permanece como `FIM DO PROMPT`. Nenhuma outra linha foi alterada em nenhum dos dois arquivos.

## EVIDÊNCIAS

- `git diff --stat`:
  - prompt/AGENT_CRON_RESEARCHER_PRIME.md | 5 +----
  - prompt/AGENT_CRON_HORROR_WRITER.md | 9 +--------

- HEAD SHA antes do ciclo: 530abea72ce5a166c4297f40a56a9d9de24680ec
- HEAD SHA após o ciclo: f60e6066a56a94529b347099f69dfed7bbd6a9ea

- `grep -c "DRAFT PARA REVISÃO" prompt/AGENT_CRON_RESEARCHER_PRIME.md prompt/AGENT_CRON_HORROR_WRITER.md` devolve 0 nos dois arquivos.

- Verificação de last line: ambos os arquivos terminam com `FIM DO PROMPT.

- Tarefa movida para: `hermes-inbox/arquivo/20261205_2251_tarefa_remover-banner-draft.md`