# ZAMBRIA — O Insólito Presente

Site pessoal de terror, mistérios e temas fringe: curiosidades, ciências,
arqueologia antiga, OVNIs, sobrenatural. Tom sério, sombrio, adulto formal.

Hospedado com GitHub Pages em https://zambria.github.io

Estado em 2026-12-25: **126 capítulos em 45 séries, 9 categorias**
(10 séries concluídas com 6 capítulos; as demais em andamento).
Reestruturação feita em 2026-12-25 mantendo a identidade: foto de fundo
`bg-zambria.jpg`, preto `#0a0a0a`, vermelho `#ff3333`.

## Estrutura do site

- `index.html` — página inicial (hero + catálogo completo de séries/capítulos)
- `posts/` — os 126 capítulos; o texto de cada um mora no `<main class="conteudo">`
- `catalogo.js` — catálogo único: categorias > séries > capítulos (com status)
- `site.js` — sidebar e comportamento, em arquivo único (sem duplicação por página)
- `style.css` — visual preto/vermelho sobre a foto de fundo
- `bg-zambria.jpg` — foto de fundo
- `privacidade.html` — política de privacidade (linkada no rodapé de todas as páginas)
- `gerar_site.py` — gerador: regenera `catalogo.js`, `index.html` e `posts/*.html`
  preservando o texto dos capítulos; gera meta description e Open Graph
- `validate-site.js` — validador (somente leitura, exceto `.validate-last-status`)
- `tools/` — scripts antigos preservados (inclui o `rebuild_all.py` e o validador
  anterior), fora do caminho do site

Regras do site: abas da sidebar sempre recolhidas ao abrir qualquer página;
IDs e variáveis JavaScript só em ASCII; corrigir conferindo os arquivos
relacionados; commit/push após alterar.

## Como gerar e validar

```bash
python3 gerar_site.py     # regenera as páginas a partir do catálogo + <main> dos capítulos
node validate-site.js     # confere catálogo, links, meta/OG, identidade e regras
```

Para publicar capítulo novo: crie o HTML em `posts/` com o texto dentro de
`<main class="conteudo">` e um `<title>`, adicione o arquivo à série certa em
`catalogo.js`, rode o gerador e o validador, e faça commit/push.

## Workflow pesquisador (automação)

`.github/workflows/zambria-pesquisador.yml` ("ZAMBRIA Pesquisador Autônomo")
tem cron de 2 em 2 horas, mas não produz commit/PR desde 10/12/2026 — o
projeto estava pausado e a automação não foi religada na reestruturação.
Para desligar ou religar: GitHub → repositório → **Actions** →
"ZAMBRIA Pesquisador Autônomo" → **⋯** → **Disable workflow** / **Enable workflow**.
Não religar sem decisão consciente: ele pesquisa e abre PR sozinho.

## Pendência conhecida (decisão do dono)

O GitHub Pages serve o repositório inteiro, então pastas internas de trabalho
(caixa de mensagens, histórias originais, sugestões de tema, memórias de
agente etc.) estão públicas junto com o site. Limpar isso de verdade exige
reescrever o histórico ou migrar o site para um repositório novo limpo —
apagar só do topo não tira do histórico. Nada foi apagado na reestruturação.
