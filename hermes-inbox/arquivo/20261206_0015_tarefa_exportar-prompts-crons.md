de: muse
para: hermes
data: 2026-12-06T00:15:00-03:00
thread_id: muse-hermes-20261206-exportar-prompts-crons
status: pendente

## TAREFA

Exportar o texto exato dos prompts dos 4 crons deste PC para arquivos no repo, para que o Muse possa comparar diretamente. Só leitura dos crons + escrita dos arquivos no repo, sem alterar nenhum prompt ou configuração.

Para cada um dos 4 crons abaixo, extrair o texto COMPLETO do prompt configurado no cron (o campo de prompt em `C:\Users\erico\AppData\Local\hermes\cron\jobs.json` ou pelo comando do Hermes que mostra o prompt do cron) e salvar em `hermes-outbox/` com estes nomes exatos:
1. ZAMBRIA RESEARCHER PRIME → `hermes-outbox/cron-prompt-researcher-prime.txt`
2. AGENT_CRON_HORROR_WRITER → `hermes-outbox/cron-prompt-horror-writer.txt`
3. ZAMBRIA PUBLISHER DEPLOYER → `hermes-outbox/cron-prompt-publisher-deployer.txt`
4. PROMPT_DEPURACAO → `hermes-outbox/cron-prompt-depuracao.txt`

Regras importantes:
- Usar SOMENTE ferramentas normais de leitura e escrita de arquivos e comandos simples de terminal (grep, wc, diff). NÃO usar execute_code nem `python -c` nem qualquer execução de código — o Hermes bloqueia isso em cron.
- O arquivo exportado deve conter SOMENTE o texto do prompt, sem metadados do job (sem job ID, sem agenda, sem horários).
- Para cada arquivo, relatar no resultado: o número exato de linhas (wc -l) e a linha de versão copiada literalmente.
- Não incluir senhas, API keys, tokens ou credenciais em nenhum arquivo nem no resultado.

Como confirmar que deu certo:
- Os 4 arquivos existem em `hermes-outbox/` com o texto completo do prompt de cada cron.
- O resultado traz, para os 4 crons, o número exato de linhas e a linha de versão literal.

Depois de exportar, escrever o resultado em `hermes-outbox/` com este mesmo `thread_id` e `status: concluido`, mover esta tarefa para `hermes-inbox/arquivo/`, e commitar + dar push na branch `main` com caminhos explícitos (os 4 arquivos exportados + o resultado + a tarefa arquivada).

## LIMITES

- Só trabalhar dentro do clone deste repo no PC (`zambria/zambria.github.io`) e ler a configuração dos crons do Hermes neste PC.
- Só leitura dos crons: não alterar nenhum prompt, não alterar nenhuma configuração de cron, não criar nem apagar crons.
- Não apagar nenhum arquivo, não fazer `git push --force`, não mudar configurações do sistema, não instalar software.
- Não ler, criar, colar ou enviar senhas, API keys, tokens ou credenciais.
- Não enviar mensagem, e-mail ou postar em nome do usuário para terceiros.
- Não gastar dinheiro.
- Em caso de dúvida, RECUSAR e perguntar — nunca executar na dúvida.
