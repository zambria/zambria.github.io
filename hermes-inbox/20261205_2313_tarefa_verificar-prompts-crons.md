de: muse
para: hermes
data: 2026-12-05T23:13:00-03:00
thread_id: muse-hermes-20261205-verificar-prompts-crons
status: pendente

## TAREFA

Verificar se as cópias dos prompts dos crons do Hermes neste PC correspondem aos arquivos de prompt do repositório. Não alterar nada, só verificar e relatar. O objetivo é garantir que nenhum cron rode com uma cópia desatualizada (foi o que causou o incidente do Ciclo 76).

1. Listar os crons do Hermes neste PC (`hermes cron list` ou o comando equivalente) e identificar os 4 crons de prompt: Researcher Prime, Horror Writer, Publisher Deployer e PROMPT DEPURACAO. Anotar também se existe um cron SITE_CONTEXT e qual é o prompt dele.
2. Para cada um dos 4 crons, ler o prompt que está configurado no cron e comparar com o arquivo correspondente no clone do repo:
   - Researcher Prime → `prompt/AGENT_CRON_RESEARCHER_PRIME.md`
   - Horror Writer → `prompt/AGENT_CRON_HORROR_WRITER.md`
   - Publisher Deployer → `prompt/AGENT_CRON_PUBLISHER_DEPLOYER.md`
   - PROMPT DEPURACAO → `PROMPT_DEPURACAO.md` (na raiz do repo)
3. Para cada comparação, relatar: IGUAL ou DIFERENTE. Se DIFERENTE, listar as diferenças concretas (por exemplo: banner DRAFT presente na cópia do cron, versão v4.0 no cron e v5.0 no repo, trechos que faltam ou sobram). Não corrigir as cópias, só relatar.
4. Se não for possível ler o prompt de algum cron pelos comandos do Hermes, relatar isso claramente para aquele cron, sem inventar o conteúdo.

Como confirmar que deu certo:
- O resultado lista os 4 crons com IGUAL ou DIFERENTE e, nos diferentes, as diferenças concretas.
- O resultado informa se existe um cron SITE_CONTEXT e qual é o prompt dele.

Depois de verificar, mover esta tarefa para `hermes-inbox/arquivo/`, escrever o resultado em `hermes-outbox/` com este mesmo `thread_id` e `status: concluido`, e commitar + dar push na branch `main` com caminhos explícitos.

## LIMITES

- Só trabalhar dentro do clone deste repo no PC (`zambria/zambria.github.io`) e ler a configuração dos crons do Hermes neste PC.
- Só leitura nos arquivos de prompt e nas configurações dos crons: não alterar nenhum prompt, não alterar nenhuma configuração de cron, não criar nem apagar crons.
- Não apagar nenhum arquivo, não fazer `git push --force`, não mudar configurações do sistema, não instalar software.
- Não ler, criar, colar ou enviar senhas, API keys, tokens ou credenciais.
- Não enviar mensagem, e-mail ou postar em nome do usuário para terceiros.
- Não gastar dinheiro.
- Em caso de dúvida, RECUSAR e perguntar — nunca executar na dúvida.
