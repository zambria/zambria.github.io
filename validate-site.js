// validate-site.js — validador do site ZAMBRIA (O Insólito Presente)
// Uso: node validate-site.js
// Somente leitura, exceto .validate-last-status (registro do resultado).
// Arquitetura conferida (redesign 2026-12-25, "arquivo proibido"):
// catalogo.js (dados + busca) + site.js (overlay do arquivo, recolhido ao
// abrir) + gerar_site.py (index, arquivos/, series/ e posts/ preservando
// o <main> de cada capítulo). Sem sidebar.

const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");

const ROOT = process.cwd();
const errors = [];
const warnings = [];
function addError(arquivo, msg) { errors.push(`[${arquivo}] ${msg}`); }
function addWarn(arquivo, msg) { warnings.push(`[${arquivo}] ${msg}`); }
function ler(rel) { return fs.readFileSync(path.join(ROOT, rel), "utf-8"); }
function existe(rel) { return fs.existsSync(path.join(ROOT, rel)); }

function carregarCatalogo() {
  const texto = ler("catalogo.js");
  const m = texto.match(/window\.ZAMBRIA_CATALOGO\s*=\s*(\[[\s\S]*?\]);\s*window\.ZAMBRIA_BUSCA/);
  if (!m) { addError("catalogo.js", "ZAMBRIA_CATALOGO não encontrado"); return []; }
  if (!/window\.ZAMBRIA_BUSCA\s*=\s*\[/.test(texto)) {
    addError("catalogo.js", "ZAMBRIA_BUSCA não encontrado");
  }
  try { return JSON.parse(m[1]); }
  catch (e) { addError("catalogo.js", `JSON inválido: ${e.message}`); return []; }
}

function conferirLinks(arquivo, html, pastaBase) {
  for (const m of html.matchAll(/(?<!&lt;a )href="([^"#]+)"/g)) {
    const href = m[1].split("#")[0];
    if (!href || /^(https?:|mailto:|data:)/.test(href)) continue;
    const alvo = path.normalize(path.join(ROOT, pastaBase, href));
    if (!fs.existsSync(alvo)) addError(arquivo, `link quebrado: ${m[1]}`);
  }
  for (const m of html.matchAll(/id="([^"]+)"/g)) {
    if (!/^[\x00-\x7F]+$/.test(m[1])) addError(arquivo, `id não-ASCII: ${m[1]}`);
  }
  if (/class="sidebar|btn-toggle-sidebar|sidebar-hidden/.test(html)) {
    addError(arquivo, "sidebar antiga presente (redesign matou a sidebar)");
  }
}

function conferirMeta(arquivo, html) {
  if (!html.includes('name="description"')) addError(arquivo, "meta description ausente");
  ["og:title", "og:description", "og:url", "og:image"].forEach((prop) => {
    if (!html.includes(`property="${prop}"`)) addError(arquivo, `${prop} ausente`);
  });
  if (!html.includes("bg-zambria.jpg")) addError(arquivo, "foto de fundo ausente");
}

function validar() {
  console.log("=== VALIDADOR ZAMBRIA ===");
  console.log(`Root: ${ROOT}`);

  ["index.html", "style.css", "catalogo.js", "site.js", "gerar_site.py",
   "bg-zambria.jpg", "privacidade.html"].forEach((f) => {
    if (!existe(f)) addError(f, "arquivo ausente");
  });
  const css = existe("style.css") ? ler("style.css") : "";
  if (!css.includes("bg-zambria.jpg")) addError("style.css", "foto de fundo bg-zambria.jpg ausente");
  if (!css.includes("#0a0a0a")) addError("style.css", "preto #0a0a0a ausente");
  if (!css.includes("#ff3333")) addError("style.css", "vermelho #ff3333 ausente");
  if (/\.sidebar\b/.test(css)) addError("style.css", "CSS da sidebar antiga ainda presente");
  if (existe("sidebar.js")) addWarn("sidebar.js", "arquivo morto ainda presente");

  ["site.js", "catalogo.js"].forEach((f) => {
    if (!existe(f)) return;
    try { execSync(`node --check "${path.join(ROOT, f)}"`, { stdio: "ignore" }); }
    catch (e) { addError(f, `sintaxe JS inválida: ${e.message}`); }
    const vars = ler(f).matchAll(/\b(?:const|let|var)\s+([^\s=;,(]+)/g);
    for (const v of vars) {
      if (!/^[A-Za-z_$][A-Za-z0-9_$]*$/.test(v[1])) addError(f, `variável não-ASCII: ${v[1]}`);
    }
  });
  const siteJs = existe("site.js") ? ler("site.js") : "";
  if (!siteJs.includes('aria-expanded="false"')) {
    addError("site.js", "arquivo não nasce recolhido (aria-expanded=false)");
  }
  if (/aria-expanded="true"/.test(siteJs.replace(/setAttribute\("aria-expanded", aberta \? "true" : "false"\)/g, ""))) {
    addError("site.js", "categoria nasce aberta (aria-expanded=true no HTML gerado)");
  }

  const catalogo = carregarCatalogo();
  const series = catalogo.flatMap((c) => c.series || []);
  const capitulos = series.flatMap((s) => s.capitulos || []);
  console.log(`Catálogo: ${catalogo.length} categorias, ${series.length} séries, ${capitulos.length} capítulos`);
  [catalogo, series].forEach((nivel) => {
    const slugs = new Set();
    nivel.forEach((item) => {
      if (!/^[a-z0-9-]+$/.test(item.slug || "")) addError("catalogo.js", `slug não-ASCII: ${item.slug}`);
      if (slugs.has(item.slug)) addError("catalogo.js", `slug duplicado: ${item.slug}`);
      slugs.add(item.slug);
    });
  });
  if (new Set(capitulos).size !== capitulos.length) addError("catalogo.js", "capítulo duplicado no catálogo");
  capitulos.forEach((arq) => {
    if (!existe(path.join("posts", arq))) addError("catalogo.js", `capítulo sem arquivo: posts/${arq}`);
  });
  const arquivosPosts = fs.readdirSync(path.join(ROOT, "posts")).filter((f) => f.endsWith(".html"));
  arquivosPosts.forEach((arq) => {
    if (!capitulos.includes(arq)) addError(`posts/${arq}`, "capítulo fora do catálogo");
  });

  // Home: portas dos arquivos + dossiês, sem despejar os capítulos
  const index = existe("index.html") ? ler("index.html") : "";
  if (!index.trim().endsWith("</html>")) addError("index.html", "não termina com </html>");
  conferirMeta("index.html", index);
  conferirLinks("index.html", index, ".");
  if (!index.includes('href="privacidade.html"')) addError("index.html", "privacidade.html não linkada no rodapé");
  if (!index.includes('src="catalogo.js"') || !index.includes('src="site.js"')) {
    addError("index.html", "catalogo.js/site.js não carregados");
  }
  catalogo.forEach((categoria) => {
    if (!index.includes(`href="arquivos/${categoria.slug}.html"`)) {
      addError("index.html", `home sem porta para arquivos/${categoria.slug}.html`);
    }
  });
  series.forEach((serie) => {
    if (!index.includes(`href="series/${serie.slug}.html"`)) {
      addError("index.html", `home sem link para series/${serie.slug}.html`);
    }
  });
  const linksCapituloNaHome = (index.match(/href="posts\//g) || []).length;
  if (linksCapituloNaHome > 0) {
    addError("index.html", `home despejando capítulos (${linksCapituloNaHome} links posts/) — capítulo mora na página da série`);
  }

  // Páginas de arquivo e de série
  catalogo.forEach((categoria) => {
    const rel = path.join("arquivos", `${categoria.slug}.html`);
    if (!existe(rel)) { addError(rel, "página do arquivo ausente"); return; }
    const html = ler(rel);
    conferirMeta(rel, html);
    conferirLinks(rel, html, "arquivos");
    categoria.series.forEach((serie) => {
      if (!html.includes(`href="../series/${serie.slug}.html"`)) {
        addError(rel, `sem link para a série ${serie.slug}`);
      }
    });
  });
  catalogo.forEach((categoria) => {
    categoria.series.forEach((serie) => {
      const rel = path.join("series", `${serie.slug}.html`);
      if (!existe(rel)) { addError(rel, "página da série ausente"); return; }
      const html = ler(rel);
      conferirMeta(rel, html);
      conferirLinks(rel, html, "series");
      serie.capitulos.forEach((arq) => {
        if (!html.includes(`href="../posts/${arq}"`)) {
          addError(rel, `sem link para o capítulo posts/${arq}`);
        }
      });
    });
  });

  // Capítulos
  const titulos = new Set();
  arquivosPosts.forEach((arq) => {
    const html = ler(path.join("posts", arq));
    const f = `posts/${arq}`;
    const titulo = (html.match(/<title>(.*?)<\/title>/s) || [])[1];
    if (!titulo) addError(f, "title ausente");
    else if (titulos.has(titulo)) addError(f, `title duplicado: ${titulo}`);
    else titulos.add(titulo);
    conferirMeta(f, html);
    conferirLinks(f, html, "posts");
    if (!html.includes('href="../privacidade.html"')) addError(f, "privacidade.html não linkada no rodapé");
    if (!html.includes('src="../catalogo.js"') || !html.includes('src="../site.js"')) {
      addError(f, "catalogo.js/site.js não carregados");
    }
    if (!/<main class="conteudo">[\s\S]*<\/main>/.test(html)) addError(f, "<main class=\"conteudo\"> ausente");
    if (!html.includes("nav-capitulos")) addError(f, "nav-capitulos ausente");
    if (!html.includes("btnVoltar")) addError(f, "btnVoltar ausente");
    if (!html.includes('class="trilha"')) addError(f, "trilha de navegação ausente");
    if (/(?<!&lt;a )href=["']posts\//.test(html)) addError(f, "link interno com prefixo posts/ (quebra dentro de posts/)");
    if (html.includes("posts&amp;#x2F;")) addError(f, "entidade escapada posts&#x2F; no texto");
  });

  const status = errors.length === 0 ? "SAUDAVEL" : "QUEBRADO";
  try {
    fs.writeFileSync(
      path.join(ROOT, ".validate-last-status"),
      JSON.stringify({ status, timestamp: new Date().toISOString() }, null, 2)
    );
  } catch (e) { addWarn(".validate-last-status", `não pôde gravar: ${e.message}`); }

  console.log(`\n=== RESULTADO ===\nStatus: ${status}\nErros: ${errors.length} | Warnings: ${warnings.length}`);
  if (errors.length) { console.log("\nERROS:"); errors.forEach((e) => console.log("  - " + e)); }
  if (warnings.length) { console.log("\nWARNINGS:"); warnings.forEach((w) => console.log("  - " + w)); }
  process.exit(errors.length ? 1 : 0);
}

validar();
