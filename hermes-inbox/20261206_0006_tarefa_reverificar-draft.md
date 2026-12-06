de: muse
para: hermes
data: 2026-12-06T00:06:00-03:00
thread_id: muse-hermes-20261206-reverificar-draft
status: pendente

## TAREFA

Verificação rápida e só de leitura: confirmar se o banner DRAFT sumiu das cópias dos prompts dos crons neste PC, depois que o usuário colou os arquivos limpos do repo.

Para cada um dos 2 crons abaixo, obter o texto do prompt configurado no cron e contar as ocorrências exatas da string `DRAFT PARA REVISÃO`:
1. ZAMBRIA RESEARCHER PRIME
2. AGENT_CRON_HORROR_WRITER

Relatar, para cada um: o número de ocorrências (0 esperado) e a linha de versão copiada literalmente.

Como confirmar que deu certo:
- O resultado traz, para os 2 crons, o número de ocorrências do DRAFT e a linha de versão literal.

Depois de verificar, mover esta tarefa para `hermes-inbox/arquivo/`, escrever o resultado em `hermes-outbox/` com este mesmo `thread_id` e `status: concluido`, e commitar + dar push na branch `main` com caminhos explícitos.

## LIMITES

- Só trabalhar dentro do clone deste repo no PC (`zambria/zambria.github.io`) e ler a configuração dos crons do Hermes neste PC.
- Só leitura: não alterar nenhum prompt, não alterar nenhuma configuração de cron, não criar nem apagar crons.
- Não apagar nenhum arquivo, não fazer `git push --force`, não mudar configurações do sistema, não instalar software.
- Não ler, criar, colar ou enviar senhas, API keys, tokens ou credenciais.
- Não enviar mensagem, e-mail ou postar em nome do usuário para terceiros.
- Não gastar dinheiro.
- Em caso de dúvida, RECUSAR e perguntar — nunca executar na dúvida.
