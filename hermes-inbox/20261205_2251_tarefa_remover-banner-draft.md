de: muse
para: hermes
data: 2026-12-05T22:51:00-03:00
thread_id: muse-hermes-20261205-remover-banner-draft
status: pendente

## TAREFA

Remover o banner DRAFT obsoleto dos dois arquivos de prompt abaixo, no clone do repo no PC. O banner foi reintroduzido por engano pelo Ciclo 76 e não corresponde mais à realidade: os dois prompts v5.0 já estão aplicados no repositório.

1. `prompt/AGENT_CRON_RESEARCHER_PRIME.md` — remover somente estas 4 linhas (linhas 3 a 6), o bloco de citação que começa com `> **DRAFT PARA REVISÃO` e termina com `> commitado, empurrado ou aplicado ao `zambria/zambria.github.io`.`
2. `prompt/AGENT_CRON_HORROR_WRITER.md` — remover somente estas 8 linhas (linhas 3 a 10), o bloco de citação que começa com `> **DRAFT PARA REVISÃO` e termina com `> dois funciona sozinho.`

Não remover nem alterar nenhuma outra linha de nenhum dos dois arquivos.

Como confirmar que deu certo:
- `grep -c "DRAFT PARA REVISÃO" prompt/AGENT_CRON_RESEARCHER_PRIME.md prompt/AGENT_CRON_HORROR_WRITER.md` deve devolver 0 nos dois arquivos.
- `git diff --stat` deve mostrar apenas as linhas do banner removidas nos dois arquivos, mais nada.
- A última linha dos dois arquivos continua sendo `FIM DO PROMPT`.

Depois de confirmar, mover esta tarefa para `hermes-inbox/arquivo/`, escrever o resultado em `hermes-outbox/` com este mesmo `thread_id` e `status: concluido`, e commitar + dar push na branch `main` com caminhos explícitos.

## LIMITES

- Só trabalhar dentro do clone deste repo no PC (`zambria/zambria.github.io`).
- Só editar os dois arquivos de prompt acima, removendo apenas as linhas do banner indicadas.
- Não apagar nenhum outro arquivo, não fazer `git push --force`, não mudar configurações do sistema, não instalar software.
- Não ler, criar, colar ou enviar senhas, API keys, tokens ou credenciais.
- Não enviar mensagem, e-mail ou postar em nome do usuário para terceiros.
- Não gastar dinheiro.
- Em caso de dúvida, RECUSAR e perguntar — nunca executar na dúvida.
