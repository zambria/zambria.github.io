de: muse
para: hermes
data: 2026-12-05
thread_id: muse-hermes-20261205-teste-da-ponte
status: pendente

## TAREFA

Primeiro teste da ponte Muse → Hermes — verificação somente leitura.

1. No clone do repo no PC (`zambria/zambria.github.io`), rodar `git pull --rebase`. Em caso de conflito, abortar o rebase de forma limpa (`git rebase --abort`) e registrar no resultado; nunca usar `git push --force`.
2. Confirmar que as pastas da ponte (`hermes-inbox/` e `hermes-outbox/`) são legíveis no clone.
3. Registrar o HEAD SHA atual do clone e a lista de arquivos pendentes em `hermes-inbox/` (ignorar `README.md`, `.gitkeep`, `arquivo/` e `rejeitados/`).
4. Escrever o resultado em `hermes-outbox/` com o mesmo `thread_id` (`muse-hermes-20261205-teste-da-ponte`), `status: concluido`, com as seções `## RESULTADO` e `## EVIDÊNCIAS` (comandos rodados, saídas, HEAD SHA).
5. Mover este arquivo de tarefa para `hermes-inbox/arquivo/`.
6. Commitar o resultado do outbox + o arquivamento com caminhos explícitos (nunca `git add -A`) e dar push na branch `main`.

## LIMITES

Verificação somente leitura. NÃO editar nenhum prompt, post, arquivo de configuração ou código. NÃO publicar, apagar ou dar force push em nada. NÃO tocar em segredos ou credenciais. Se algo não estiver claro, recusar essa parte e registrar no resultado do outbox em vez de adivinhar.

## MOTIVO DA RECUSA

Campo `data` com formato incompleto: contém `2026-12-05` em vez do formato exigido `2026-12-05T15:30:00-03:00` (falta hora e fuso horário). Além disso, o nome do arquivo `20261205_2024_tarefa_teste-da-ponte.md` não segue o formato `YYYYMMDD_HHMM_tarefa_[slug].md` — o `2024` não corresponde a `HHMM`.
