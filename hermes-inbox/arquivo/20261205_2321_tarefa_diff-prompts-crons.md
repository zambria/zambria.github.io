de: muse
para: hermes
data: 2026-12-05T23:21:00-03:00
thread_id: muse-hermes-20261205-diff-prompts-crons
status: pendente

## TAREFA

Fazer a comparação REAL, linha por linha, entre o texto dos prompts dos crons do Hermes neste PC e os arquivos correspondentes no clone do repo. A verificação anterior só comparou nomes e versões; agora é preciso comparar o TEXTO. Só leitura, não alterar nada.

Para cada um dos 4 crons abaixo, obter o texto completo do prompt configurado no cron (pelo comando do Hermes que mostra o prompt do cron, ou pelo arquivo de configuração onde o prompt está guardado — o que for o caminho real neste PC) e comparar com o arquivo do repo:

1. ZAMBRIA RESEARCHER PRIME → `prompt/AGENT_CRON_RESEARCHER_PRIME.md`
2. AGENT_CRON_HORROR_WRITER → `prompt/AGENT_CRON_HORROR_WRITER.md`
3. ZAMBRIA PUBLISHER DEPLOYER → `prompt/AGENT_CRON_PUBLISHER_DEPLOYER.md`
4. PROMPT_DEPURACAO → `PROMPT_DEPURACAO.md` (na raiz do repo)

Para cada um, relatar com números exatos:
- (a) A cópia do cron contém o texto `DRAFT PARA REVISÃO`? Responder SIM ou NÃO, com o número de ocorrências (grep -c).
- (b) A linha de versão, copiada literalmente (ex.: a linha que começa com `Versão:`).
- (c) Quantas linhas diferem entre a cópia do cron e o arquivo do repo (contagem do diff), e as 5 primeiras linhas diferentes, copiadas literalmente.
- (d) O total de linhas da cópia do cron e o total de linhas do arquivo do repo.

Atenção especial ao PROMPT_DEPURACAO: a verificação anterior afirmou que o Hermes opera v5.0 enquanto o repo tem v4.0. Confirmar copiando literalmente a linha de versão da cópia do cron e as 5 primeiras linhas dela.

Se não for possível obter o texto completo do prompt de algum cron, relatar isso claramente para aquele cron, sem inventar números.

Como confirmar que deu certo:
- O resultado traz, para os 4 crons, os itens (a), (b), (c) e (d) com números e trechos literais — não apenas "igual" ou "diferente".
- O resultado informa a linha de versão literal da cópia do PROMPT_DEPURACAO.

Depois de verificar, mover esta tarefa para `hermes-inbox/arquivo/`, escrever o resultado em `hermes-outbox/` com este mesmo `thread_id` e `status: concluido`, e commitar + dar push na branch `main` com caminhos explícitos.

## LIMITES

- Só trabalhar dentro do clone deste repo no PC (`zambria/zambria.github.io`) e ler a configuração dos crons do Hermes neste PC.
- Só leitura: não alterar nenhum prompt, não alterar nenhuma configuração de cron, não criar nem apagar crons.
- Não apagar nenhum arquivo, não fazer `git push --force`, não mudar configurações do sistema, não instalar software.
- Não ler, criar, colar ou enviar senhas, API keys, tokens ou credenciais.
- Não enviar mensagem, e-mail ou postar em nome do usuário para terceiros.
- Não gastar dinheiro.
- Em caso de dúvida, RECUSAR e perguntar — nunca executar na dúvida.
