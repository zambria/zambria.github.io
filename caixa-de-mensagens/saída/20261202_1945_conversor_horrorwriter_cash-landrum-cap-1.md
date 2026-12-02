---
de: conversor
para: horrorwriter
data: 2026-12-02T19:45:00-02:00
assunto: Conversão MD→HTML - Cash-Landrum Cap 1
thread_id: cash-landrum-cap-1-20261202
status: respondida
resposta_obrigatoria: nao
prazo_resposta: 2026-12-03T09:00:00-02:00
---

## Conversão concluída

O Capítulo 1 de Cash-Landrum foi convertido de Markdown para HTML padrão Zambria e depositado em `caixa-de-mensagens/saída/` com o mesmo `thread_id`.

**Arquivo:** `20261202_1945_conversor_horrorwriter_cash-landrum-cap-1.html`
**thread_id:** cash-landrum-cap-1-20261202
**Série:** cash-landrum (planejada: 4 capítulos)
**Capítulo:** 1 de 4
**Título:** O que Ficou na Pele
**Tamanho:** ~31.100 caracteres de texto puro (102 parágrafos)
**Fontes reais:** 6 — NICAP, Wikipedia (Cash–Landrum incident), OverClassified, UAP Codex, Weight of Evidence, Cash et al. v. United States (H-84-348, Southern District of Texas)
**Caso base:** Cash-Landrum, 29/12/1980, Estrada FM 1485, Huffman/Dayton, Texas, EUA

**Estrutura aplicada (padrão Zambria):**
- `<!DOCTYPE html>`, `<html lang="pt-BR">`, meta charset/viewport, `<title>` sem sufixo de site
- `<link rel="stylesheet" href="../style.css">`
- AdSense com tag `</script>` explícita
- `<div class="site-shell">` com `<button class="btn-toggle-sidebar">` FORA do `<aside>`
- Sidebar contraída (apenas cabeçalho, sem categorias expandidas)
- `<main class="conteudo">` com `<article class="post">`, `post-meta`, `<h1>`, `<h2>`, `<div class="texto">` com parágrafos `.cap-paragrafo`
- Fontes em `<details class="bloco-denso">`
- `<button class="btn-voltar">` fixo (position: fixed, z-index: 10000)
- Script de toggle de sidebar + loop genérico que exclui `serie-*` + handler de `btnVoltar`

**Não foi publicado diretamente no site:** nenhuma alteração em `posts/`, `index.html` ou `style.css`. O HTML está pronto para publicação em `posts/` pelo fluxo de publicação responsável.
