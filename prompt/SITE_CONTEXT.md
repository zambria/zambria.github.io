# SITE_CONTEXT v2.0 — Especificação do snapshot de estado do site

**Versão: 2.0 | 2026-12-04 | Dono único: Publisher (AGENT_CRON_PUBLISHER_DEPLOYER)**
**Cadência: após cada deploy + no máximo 1 vez por ciclo do Publisher (nunca mais que o Publisher roda).**
**ESTE ARQUIVO É A ESPECIFICAÇÃO. O snapshot gerado vive em `SITE_CONTEXT.md` (raiz do repo) e NÃO deve ser editado manualmente — regenere com o script.**

> Researcher e Writer apenas **leem** o snapshot. Nunca o escrevem.
> Quem escreve o snapshot é só o Publisher, com o script abaixo.

---

## Por que o Publisher é o único dono

- O Publisher roda **depois de cada deploy**, ou seja, regenera o contexto a partir do estado vivo do site — o snapshot nasce sempre pós-publicação, nunca antes.
- Na v1.0, Publisher, Researcher e Writer recebiam ordem de atualizar o mesmo arquivo: três escritores, nenhuma cadência, corrida garantida. Um dono elimina a corrida.
- O Publisher já é o guardião (gates, rollback, live check): o snapshot é mais um artefato de guarda, não um artefato de escrita.

---

## O gerador (script, não blob colado)

- **Script:** `scripts/atualizar-site-context.py` (stdlib apenas, Python 3)
- **Como rodar** (a partir da raiz do repo):
  ```bash
  python3 scripts/atualizar-site-context.py
  ```
- **Saída:** `SITE_CONTEXT.md` na raiz do repo (o snapshot gerado).
- O script deriva a raiz de `Path(__file__).resolve().parent` — **somente caminhos relativos, nenhum caminho absoluto Windows**.
- Saída do script: imprime linhas/bytes gerados e quantas seções falharam; **código de saída 1 se qualquer seção falhou** (o arquivo ainda é escrito, com os marcadores — ver "Falhas" abaixo).

---

## Seções do snapshot (o que cada uma contém)

| # | Seção | Conteúdo (resumos/contagens — nunca dumps) |
|---|-------|-------------------------------------------|
| 0 | Cabeçalho | Data/hora da geração, HEAD, gerador, dono, "não edite manualmente" |
| 1 | Saúde do site | `status` + `timestamp` lidos de `.validate-last-status` (rastreado). Modo degradado se o arquivo faltar ou for inválido — nunca outra fonte |
| 2 | Séries | `SERIES_CONFIG` lido de `rebuild_all.py` a cada execução: nº de séries, soma de `chapters`, nº de categorias, pares `key ≠ validator_slug` |
| 3 | Validador | **Todos** os checks `addError`/`addWarn` de `validate-site.js`, sem truncar em 30 (definições das funções excluídas da contagem) |
| 4 | Histórias Originais | `.md` por pasta + avulsos na raiz (contagem recursiva) + total |
| 5 | Posts + index.html | Nº de `capitulo-*.html` em `posts/`, tamanho total/menor/maior, nº de links de capítulos em `index.html`, alerta se divergirem |
| 6 | Sugestões de Tema | `.md` por categoria + total |
| 7 | Listas de controle | Os 3 JSONs de `agencia/axxa/listas/` resumidos em **contagens por status**; dicionários avulsos contam chaves, nunca despejam conteúdo |
| 8 | Caixa de mensagens | Existência + nº de arquivos por fila, com o rótulo correto de cada uma (ver abaixo) |
| 9 | BG imagem | Tamanho local de `bg-zambria.jpg` (o live check é tarefa do Publisher, não do snapshot) |
| 10 | Git | Últimos 5 commits |

### Rótulos corretos das filas (§8)

- `entrada/` — handoffs Escritor → Publisher (o Publisher cria se inexistente).
- `saida/` — **pautas do Researcher aguardando o Escritor** (a v1.0 dizia "respostas do publicador" — errado).
- `saída/` — diretório legado com acento, mesmo sentido de `saida/`.
- `rejeitados/` — itens rejeitados pelo Publisher.
- `arquivo/` e `arquivo-antigo/` — histórico de mensagens processadas.
- `prompts/` — backups de prompts (era AXXA), não é fila de trabalho.

---

## Regras duras (v2.0)

1. **Contagens, não dumps.** Nenhuma lista JSON é despejada. A v1.0 gerou um snapshot de **736 KB** (o `SITE_CONTEXT.md` da raiz) por despejar as 3 listas inteiras — e ele é publicado via Pages.
2. **Saúde só de `.validate-last-status`.** `agencia/integracao/status-site.json` é **PROIBIDO** como fonte: nunca foi rastreado (`.gitignore` lista `agencia/`) — a §3 da v1.0 era sempre "ARQUIVO NÃO ENCONTRADO". O script nunca o lê.
3. **Nunca inventar "Warnings: 0".** `.validate-last-status` só traz `status` + `timestamp`; campos ausentes são omitidos, não zerados.
4. **Números lidos a cada execução, nunca congelados.** `SERIES_CONFIG`, `posts/`, `index.html` e os JSONs são relidos a cada run. Nenhum número deste arquivo é uma meta nem um gate.
5. **`.md` contados recursivamente**, incluindo os avulsos na raiz de `HISTÓRIAS ORIGINAIS/` (o `ls "$d"/*.md` da v1.0 os perdia — são 164).
6. **Falhas viram marcador, nunca texto engolido.** Se uma seção falhar, o snapshot traz `⚠️ SECTION FAILED — <seção>: <motivo>` e as demais seções continuam válidas. Nada de `2>&1 >>` transformando erro em "contexto". JSON inválido numa lista isola só aquele arquivo.
7. **Sem truncar o validador.** A v1.0 lia só os 30 primeiros checks; o script lista todos.
8. **Este arquivo (a especificação) não é gerado pelo script.** Ele só muda por commit de revisão do design.

---

## Exemplo curto (números reais de UMA execução — exemplo, nunca gates)

Execução de exemplo: **2026-12-04, HEAD `3dfaff01`** (verificado antes da v2.0). Na próxima execução os números serão outros — e é assim que deve ser.

```
# ZAMBRIA SITE CONTEXT — snapshot gerado
Gerado em: 2026-12-04 | HEAD: 3dfaff01

## 1. SAÚDE DO SITE
status: SAUDAVEL
timestamp: 2026-12-05T01:55:05.129Z

## 2. SÉRIES
séries: 44 | capítulos: 126 | categorias: 10 | key ≠ validator_slug: 11

## 3. VALIDADOR
checks: 28 (25 addError + 3 addWarn)

## 4. HISTÓRIAS ORIGINAIS
pastas: 94 | .md avulsos na raiz: 164 | .md total: 339

## 5. POSTS + index.html
posts/: 126 capítulos | links em index.html: 126

## 6. SUGESTÕES DE TEMA
categorias: 9 | relatórios .md: 260

## 7. LISTAS DE CONTROLE
- series-em-desenvolvimento: 152 itens (ativa: 143, ativo: 4, em_execucao: 4, concluida: 1)
- temas-ja-pesquisados: 243 itens (aguardando_escritor: 213, em_execucao: 21, ativo: 8, concluido: 1)
- temas-potenciais: 111 itens (aguardando_escritor: 102, concluido: 4, em_execucao: 4, em_andamento: 1)

## 8. CAIXA DE MENSAGENS
entrada/: inexistente | saida/: 45 | saída/: 288 | rejeitados/: inexistente
arquivo/: 3 | arquivo-antigo/: 54 | prompts/: 7

## 9. BG IMAGEM
bg-zambria.jpg: 1778150 bytes

## 10. GIT
3dfaff01 chore(prompts): update Depuração §8.1 note — Publisher v5.0 amendment is live
```

---

## O que a v2.0 corrige (v1.0 → v2.0)

| Problema da v1.0 | Correção na v2.0 |
|---|---|
| Comando colado em bash + script solto na raiz (`update_site_context.py`, `update_context.py`), ambos com caminho absoluto Windows fixo | Um script só, `scripts/atualizar-site-context.py`, caminhos relativos via `__file__` |
| §3 lia `agencia/integracao/status-site.json` (inexistente) | Saúde só de `.validate-last-status`, com modo degradado |
| Despejava as 3 listas inteiras (`json.tool`) → snapshot de 736 KB na raiz, publicado via Pages | Só contagens por status; snapshot estimado em ~8 KB |
| `SERIES_CONFIG` truncado em 80 linhas; validador em 30 checks | Séries resumidas em totais; validador lido por completo |
| `ls "$d"/*.md` perdia os 164 `.md` avulsos | Contagem recursiva (`rglob`) com avulsos separados |
| Exemplo com 65 capítulos, 21 pastas, ~20 `.md`, datas 2025, listas como arrays com `pendente` | Exemplo com números reais verificados em 2026-12-04 / HEAD `3dfaff01`; listas reais são dicts aninhados e `pendente = 0` |
| "este arquivo não existe ainda" (falso — existia) e "já incluí nos 3 prompts" (falso — nenhum prompt v5.0 roda o comando) | Afirmações removidas; este arquivo existe e é a especificação |
| §8 chamava `saida/` de "respostas do publicador" | Rótulo correto: pautas do Researcher aguardando o Escritor |
| Três agentes mandados a atualizar o mesmo arquivo, sem cadência | Um dono (Publisher), cadência definida |
| `2>&1 >>` engolia stderr como "contexto" | `SECTION FAILED` explícito por seção; exit 1 se houver falha |

Nota de precisão: o arquivo de **736 KB** era o `SITE_CONTEXT.md` **da raiz** (o snapshot gerado pela v1.0); o template em `prompt/SITE_CONTEXT.md` tinha 9.881 bytes. A v2.0 mantém essa separação: especificação pequena aqui, snapshot gerado na raiz.

---

## Itens fora do escopo desta revisão (não feitos aqui, de propósito)

- **Scripts legados da raiz** (`update_site_context.py`, `update_context.py`): continuam no repo, **não devem mais ser executados** — têm os mesmos defeitos da v1.0 (caminhos Windows fixos, `status-site.json`, dumps). A remoção deles é decisão separada; nada foi apagado nesta tarefa.
- **Espelhar a propriedade única no prompt do Publisher v5.0**: esta especificação declara o Publisher como dono, mas o texto de `prompt/AGENT_CRON_PUBLISHER_DEPLOYER.md` ainda não contém a instrução de rodar o script — isso é revisão de prompt, fora desta tarefa. Até lá, o Publisher deve ser instruído no Hermes.
- **O snapshot da raiz** (`SITE_CONTEXT.md`, 736 KB) só é substituído pela versão pequena na **próxima execução do script pelo Publisher**. Não foi apagado nem reescrito aqui.

---

— FIM DO SITE_CONTEXT v2.0 —
