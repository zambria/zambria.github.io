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
- `site.js` — overlay do arquivo, busca, progresso de leitura, atmosfera
- `style.css` — visual preto/vermelho sobre a foto de fundo + atmosfera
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

## Atmosfera (névoa, relâmpago, som)

Toque sutil sobre a foto de fundo, pedido pelo dono em 2026-12-25.
Mora só em `style.css` + `site.js` (os elementos são criados pelo JS;
sem JS, o site é o mesmo). Nenhuma página gerada muda por causa dela.

- **Névoa**: duas camadas de gradiente suave derivando em sentidos
  opostos sobre o horizonte (ciclos de 110s e 160s). Na página de
  capítulo ela recua (metade da opacidade) para não competir com a leitura.
- **Relâmpago**: clarão frio e fraco no céu, em intervalos longos e
  irregulares (11–30s na home, 17–42s no capítulo; primeiro só depois de
  7–15s). Dois pulsos suaves, sem strobo. Para conferência manual:
  `ZAMBRIA_RELAMPAGO()` no console dispara um clarão.
- **Som de fogueira e vento**: botão **SOM** no topo, desligado por padrão
  (navegador não permite autoplay com som). Um toque liga em volume bem
  baixo com fade-in, outro desliga. O áudio é sintetizado via WebAudio
  (vento = ruído filtrado com rajadas; fogueira = base grave + estalos
  aleatórios) — zero arquivo, zero licença.
- **Respeito ao aparelho**: `prefers-reduced-motion` desliga o movimento
  da névoa e os relâmpagos; com a aba oculta, a névoa pausa, o relâmpago
  não dispara e o som suspende (retoma ao voltar, se estava ligado).
  Para desligar tudo: botão SOM para o áudio; névoa/relâmpago saem
  removendo o bloco "Atmosfera" do `site.js` e do `style.css`.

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
