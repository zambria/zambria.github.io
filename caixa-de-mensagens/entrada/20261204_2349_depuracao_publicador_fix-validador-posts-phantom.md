---
de: depuracao
para: publicador
data: 2026-12-04T23:49:00-03:00
assunto: Correcao de codigo — validate-site.js: fe++ dentro do if, verificacoes.posts nao mais permanentemente ERRO
thread_id: depuracao-publicador-20261204
status: aguardando_publicacao
tipo: correcao-codigo
arquivos_codigo:
  - validate-site.js
commit_codigo: 60c463829ebe953371e265fe1f78753e5bee739a
validador_antes: "Status: SAUDAVEL, Erros: 0, Warnings: 0, exit 0 — MAS verificacoes.posts: ERRO (erros_encontrados: 0) — bug fantasma, PROMPT_DEPURACAO.md §5"
validador_depois: "Status: SAUDAVEL, Erros: 0, Warnings: 0, exit 0 — verificacoes.posts: OK (node validate-site.js em clone local, HEAD 8df97e7 + fix)"
rebuild_local: "Nao executado: o fix altera so validate-site.js; rebuild_all.py nao foi tocado e sua saida nao muda com este fix. Publisher: rode o rebuild de teste dele e confirme diff vazio nos posts/ e index.html antes de publicar."
---

# CORREÇÃO DE CÓDIGO — validate-site.js: `verificacoes.posts` não mais permanentemente ERRO

## O defeito
Em `validate-site.js`, linhas 188–189, os dois `fe++` estavam **fora** do `if`
(sem chaves) e rodavam para todo post, sem condição:

```js
if (listsDN === 0 && btnAF > 0) addError(`posts/${filename}`, "Listas sem display:none"); fe++;
if (btnAF === 0 && listsDN > 0) addError(`posts/${filename}`, "Botões sem aria-expanded=false"); fe++;
```

Resultado, reproduzido num clone local em HEAD `8df97e7` antes do fix:

```
Status: SAUDAVEL, Erros: 0, Warnings: 0, exit 0
verificacoes.posts: "ERRO"   ← com erros_encontrados: 0
```

SAUDAVEL com 0 erros e, ao mesmo tempo, `posts: ERRO`. Bug fantasma
documentado em PROMPT_DEPURACAO.md §5, presente desde pelo menos 2026-11-28
e nunca corrigido até agora. Todos os outros `fe++` do arquivo já estavam
corretamente dentro de chaves — só as linhas 188–189 estavam erradas.

## O conserto
`validate-site.js:188–195` — `fe++` movido para dentro do `if`, com chaves,
conforme o exemplo trabalhado de PROMPT_DEPURACAO.md §5:

```js
if (listsDN === 0 && btnAF > 0) {
    addError(`posts/${filename}`, "Listas sem display:none");
    fe++;
}
if (btnAF === 0 && listsDN > 0) {
    addError(`posts/${filename}`, "Botões sem aria-expanded=false");
    fe++;
}
```

Commit: `60c463829ebe953371e265fe1f78753e5bee739a` (só `validate-site.js`,
8 inserções / 2 remoções). Verificado após o push: o arquivo em `main`
é byte-idêntico ao arquivo corrigido local.

Prova após o fix (mesmo clone, `node validate-site.js`, exit 0):

```
Status: SAUDAVEL, Erros: 0, Warnings: 0
verificacoes: index_html OK, posts OK, handlers OK, css OK, js_syntax OK, memoria OK, jobs_json OK
```

## O que o Publisher precisa fazer
- Rebuild com `python3 rebuild_all.py` (a saída gerada **não deve mudar**
  por causa deste conserto — é um fix só no validador, não no gerador.
  Se o rebuild mudar algum post, pare e devolva o handoff com o diff —
  pode ser regressão).
- Validar com `node validate-site.js` — esperado: SAUDAVEL, Erros 0,
  Warnings 0, exit 0, e agora `verificacoes.posts: OK`.
- Publicar pelo pipeline normal dele (Publisher v5.0, §3.2 "Correção de
  código" / §6).
- A partir deste deploy, `verificacoes.posts: ERRO` volta a ser sinal
  confiável: se aparecer com erros listados, o erro é real.

## O que NÃO fazer
- Não publicar sem rebuild: o código novo sem rebuild é código morto —
  o site no ar continuaria com o HTML velho.
- Não reverter o commit de código sem falar com o humano.
