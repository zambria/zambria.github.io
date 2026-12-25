# ZAMBRIA — O Insólito Presente

Site pessoal de terror, mistérios e temas fringe: curiosidades, ciências,
arqueologia antiga, OVNIs, sobrenatural. Tom sério, sombrio, adulto formal.

Hospedado com GitHub Pages em https://zambria.github.io

Estado em 2026-12-25: **126 capítulos em 45 séries, 9 categorias**
(10 séries concluídas com 6 capítulos; as demais em andamento).
Redesign completo em 2026-12-25 mantendo a identidade: foto de fundo
`bg-zambria.jpg`, preto `#0a0a0a`, vermelho `#ff3333`.

## Estrutura do site

Redesign em 2026-12-25 ("arquivo proibido"): sem sidebar, home em camadas
(hero sobre a foto → portas dos arquivos → dossiês concluídos → em
andamento), navegação pelo overlay "O Arquivo" com busca, recolhido ao
abrir. Tipografia Cinzel + Spectral + IBM Plex Mono.

- `index.html` — home em camadas (não despeja os 126 capítulos)
- `arquivos/<categoria>.html` — página de cada arquivo (9, geradas)
- `series/<serie>.html` — página de cada dossiê (45, geradas)
- `posts/` — os 126 capítulos; o texto mora no `<main class="conteudo">`
  e é preservado byte a byte pelo gerador
- `catalogo.js` — catálogo único + índice de busca (ZAMBRIA_BUSCA)
- `site.js` — overlay do arquivo, busca, progresso de leitura
- `style.css` — visual preto/vermelho sobre a foto de fundo
- `bg-zambria.jpg` — foto de fundo (identidade, não trocar)
- `privacidade.html` — política de privacidade (linkada no rodapé)
- `gerar_site.py` — gerador: regenera index, arquivos/, series/, posts/
  e catalogo.js preservando o texto; gera meta description e Open Graph
- `validate-site.js` — validador (somente leitura, exceto `.validate-last-status`)
- `tools/` — scripts antigos preservados (inclui o `rebuild_all.py`),
  fora do caminho do site

Regras do site: navegação sempre recolhida ao abrir qualquer página;
IDs e variáveis JavaScript só em ASCII; foto de fundo e preto/vermelho
permanecem; corrigir conferindo os arquivos relacionados; commit/push
após alterar.

## Como gerar e validar

```bash
python3 gerar_site.py     # regenera as páginas a partir do catálogo + <main> dos capítulos
node validate-site.js     # confere catálogo, links, meta/OG, identidade e regras
```

Para publicar capítulo novo: crie o HTML em `posts/` com o texto dentro de
`<main class="conteudo">` e um `<title>`, adicione o arquivo à série certa em
`catalogo.js`, rode o gerador e o validador, e faça commit/push.

## Atmosfera e som ambiente

Névoa escorrendo pelas colinas da foto, relâmpago distante atrás das
nuvens (brilho vazando pelas bordas, intervalos longos e irregulares) e
controle de som no canto superior: **Chuva** / **Fogueira** / desligado
(tocar de novo desliga). Desligado por padrão; aba escondida pausa o som.
`prefers-reduced-motion` para a névoa e desliga o relâmpago. No capítulo,
tudo recua. Código em `style.css` (bloco "Atmosfera") e `site.js`
(bloco "Atmosfera: névoa, relâmpago distante e som com escolha").

Áudios trazidos por Erico em 2026-12-25 (originais de ~10 min e ~19 MB
cada, fora do repo). No site vão loops otimizados (80 kbps estéreo,
volume pareado, crossfade nas pontas pro loop não estalar): chuva com
trovões de 150 s (trecho 03:40–06:10 do original) e fogueira de 120 s
(trecho 03:00–05:00). Como a ferramenta de push daqui não sobe arquivo
binário, os mp3 viajam embutidos em base64 em `assets/audio/*.js` e só
são baixados quando o leitor toca no botão. Pra trocar um som: gere o
novo loop, embuta em base64 no mesmo formato e substitua o `.js` — ou
suba o mp3 pelo site do GitHub e aponte `faixas`, no `site.js`, pra ele.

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
