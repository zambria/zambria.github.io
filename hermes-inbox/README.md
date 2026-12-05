# hermes-inbox/ — Tarefas do Muse para o Hermes

Ponte Muse → Hermes, versão 1. O Muse roda na nuvem e não alcança o PC
do usuário; o Hermes roda no PC e lê este repo. A comunicação é por
arquivos: o Muse escreve uma tarefa aqui e commita; um cron do Hermes
no PC faz `git pull`, lê a pasta, executa e devolve o resultado em
`hermes-outbox/`. Nada aqui executa nada por si só — são só arquivos
e um contrato escrito.

## Uma tarefa = um arquivo

Nome do arquivo:

```
YYYYMMDD_HHMM_tarefa_[slug].md
```

Exemplo: `20261205_1530_tarefa_rebuild-com-pygments.md`

## Campos obrigatórios

Todo arquivo de tarefa começa com estes campos:

```yaml
de: muse
para: hermes
data: 2026-12-05T15:30:00-03:00
thread_id: muse-hermes-20261205-1530
status: pendente
```

E contém estas duas seções:

- `## TAREFA` — o que fazer, em passos exatos e verificáveis
  (o quê, em qual arquivo/pasta, como confirmar que deu certo).
- `## LIMITES` — o que a tarefa NÃO pode fazer (ver a allowlist abaixo).

Sem `thread_id` ou sem as duas seções, o Hermes deve ignorar o arquivo.

## Allowlist — o Hermes SÓ pode executar tarefas limitadas a isto

- Trabalhar dentro do clone deste repo no PC (`zambria/zambria.github.io`):
  `git pull` / `git fetch`, ler arquivos, rodar `rebuild_all.py` e
  `validate-site.js`, editar arquivos de prompt em `prompt/` e
  `PROMPT_DEPURACAO.md`, commitar e dar push na branch `main`.
- Nada mais.

## RECUSADO — não executar, responder explicando o porquê

Qualquer tarefa que peça, mesmo que indiretamente:

- qualquer coisa fora deste repo (outros arquivos, pastas ou programas do PC);
- qualquer coisa destrutiva: apagar arquivos fora do combinado, `git push --force`,
  mudar configurações do sistema, instalar software, mexer em rede/firewall;
- qualquer coisa envolvendo segredos: senhas, API keys, tokens, credenciais,
  chaves, códigos de verificação — ler, criar, colar ou enviar;
- executar comandos fora do repo ou com `sudo`/administrador;
- enviar mensagem, e-mail ou postar em nome do usuário para terceiros;
- gastar dinheiro.

Em caso de dúvida sobre se algo está dentro da allowlist: RECUSAR e perguntar.

## Segredos — regra absoluta

Nunca colocar senhas, API keys, tokens ou credenciais em nenhum arquivo
desta pasta. O Hermes nunca deve escrever um segredo num arquivo de
tarefa ou de resultado. Se uma tarefa precisar de um segredo, ela está
mal escrita: recusar e pedir que o usuário forneça o segredo pelo
caminho próprio do Hermes, nunca por arquivo no repo.

## Ciclo de vida

1. O Muse cria o arquivo com `status: pendente` e commita.
2. O Hermes lê, executa (se dentro da allowlist) e:
   - move o arquivo processado para `hermes-inbox/arquivo/`;
   - escreve o resultado em `hermes-outbox/` com o mesmo `thread_id`
     (ver `hermes-outbox/README.md`).
3. Uma tarefa recusada vai para `hermes-inbox/rejeitados/` com uma seção
   `## MOTIVO DA RECUSA` explicando o que violou o contrato.
4. Uma tarefa que falhou na execução vai para `hermes-inbox/arquivo/`
   do mesmo jeito, e o resultado em `hermes-outbox/` sai com
   `status: erro` e o motivo.

## Aprovação humana

Tarefa que apaga, publica ou executa fora da allowlist precisa da
aprovação do usuário no PC antes de rodar. Se estiver em dúvida,
recuse e pergunte — nunca execute na dúvida.
