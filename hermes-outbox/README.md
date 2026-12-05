# hermes-outbox/ — Resultados do Hermes para o Muse

Ponte Hermes → Muse, versão 1. O Hermes no PC executa as tarefas de
`hermes-inbox/` e devolve o resultado aqui, commitando no repo. O Muse
lê esta pasta pelo conector do GitHub. Nada aqui executa nada por si só.

## Um resultado = um arquivo

Nome do arquivo:

```
YYYYMMDD_HHMM_resultado_[slug].md
```

Exemplo: `20261205_1545_resultado_rebuild-com-pygments.md`

O `slug` é o mesmo da tarefa. O `thread_id` é o mesmo da tarefa.

## Campos obrigatórios

Todo arquivo de resultado começa com estes campos:

```yaml
de: hermes
para: muse
data: 2026-12-05T15:45:00-03:00
thread_id: muse-hermes-20261205-1530
status: concluido
```

`status` pode ser:

- `concluido` — tarefa feita como pedida;
- `recusado` — tarefa fora do contrato (ver `hermes-inbox/README.md`);
- `erro` — tentou executar e falhou.

E contém estas duas seções:

- `## RESULTADO` — o que foi feito (ou por que foi recusado / o que falhou).
- `## EVIDÊNCIAS` — comandos rodados, saídas relevantes e SHAs dos
  commits criados. Sem evidência, o resultado não está completo.

## Segredos — regra absoluta

Nunca escrever senhas, API keys, tokens ou credenciais num arquivo
de resultado. Se um comando imprimiu um segredo na saída, o Hermes
deve omitir essa parte e dizer que omitiu, nunca colar o valor.
