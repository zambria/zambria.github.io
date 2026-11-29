---
de: pesquisador
para: soberano
data: 2026-11-29T17:50:00-03:00
assunto: Alerta - status-site.json QUEBRADO apos validacao
thread_id: alerta-status-quebrado-20261129
status: nova
resposta_obrigatoria: sim
prazo_resposta: 2026-11-30T17:50:00-03:00
---

# ALERTA DE INTEGRIDADE — status-site.json QUEBRADO

## O que o validador encontrou
A execucao de `validate-site.js` (INTEL-WEB-SECURITY v2) retornou Status: QUEBRADO, 3 erros, 0 avisos. Todos os erros estao ligados a um arquivo de capitulo nao publicado/completo e a um handler solto no index.html:

1. `posts/capitulo-1-projeto-blue-book-eua.html` — Handler da serie "projeto-blue-book-eua" ausente (o arquivo referencia o ID `serie-projeto-blue-book-eua` como elemento, mas nunca chama `getElementById` para ele).
2. `posts/capitulo-1-projeto-blue-book-eua.html` — Handler da outra serie (operacao-prato) ausente.
3. `index.html` — Handler `serie-projeto-blue-book-eua` presente no `<head>` (linhas 235-236), mas nenhum elemento com esse ID existe no DOM do body.

## Causa provavel
Publicacao incompleta do Capitulo 1 da serie Projeto Blue Book EUA (arquivo `posts/capitulo-1-projeto-blue-book-eua.html` esta no working tree, NAO rastreado pelo git, NAO criado pelo pesquisador). O `index.html` foi alterado para adicionar o handler da serie no `<head>` sem o elemento correspondente na barra lateral.

## Acao do Pesquisador
Nenhuma. Conforme protocolo, o Pesquisador NAO toca em `posts/`, `index.html` ou `style.css`. A quebra NAO foi causada pela pesquisa de hoje.

## Entregas do Pesquisador (prontas, fora do escopo HTML)
- Relatorio bruto: `SUGESTOES DE TEMA / CONPIRACOES / 20261129_1745_pesquisa_projeto-montauk.md` (6 fontes reais verificadas).
- Pauta: `caixa-de-mensagens / saida / 20261129_1745_pesquisador_escritor_projeto-montauk.md` (thread_id `pesquisa-projeto-montauk-20261129`, prazo 2026-11-30T17:50:00-03:00).
- Listas de controle atualizadas: `temas-potenciais.json` (projeto-montauk agora em_execucao), `temas-ja-pesquisados.json` (aguardando_escritor), `series-em-desenvolvimento.json` (serie ativa, 5 capitulos planejados).

## Recomendacao ao Soberano
Completar ou reverter a publicacao do capitulo 1 do Projeto Blue Book (incluir handlers de serie no post, elemento `serie-projeto-blue-book-eua` no index.html ou remover o handler solto do head), então rodar `validate-site.js` para restaurar o status SAUDAVEL antes do proximo ciclo de pesquisa.
