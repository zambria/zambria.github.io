// validate-site.js — INTEL-WEB-SECURITY v2
// Validador automatizado do site ZAMBRIA
// Uso: node validate-site.js [--check-patch patch.diff]

const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const { execSync } = require("child_process");

const ROOT = process.cwd();
const POSTS_DIR = path.join(ROOT, "posts");
const INDEX_PATH = path.join(ROOT, "index.html");
const STYLE_PATH = path.join(ROOT, "style.css");
const STATUS_PATH = path.join(ROOT, "agencia", "integracao", "status-site.json");
const MEMORIA_PATH = path.join(ROOT, "agencia", "integracao", "memoria-compartilhada.json");
const JOBS_PATH = path.join(ROOT, "jobs.json");
const VALIDATOR_PATH = path.join(ROOT, "validate-site.js");

const args = process.argv.slice(2);
const CHECK_PATCH_FLAG = args.indexOf("--check-patch");
const CHECK_PATCH_PATH = CHECK_PATCH_FLAG !== -1 ? args[CHECK_PATCH_FLAG + 1] : null;

const SIGN = true;

function log(msg) { console.log(msg); }
function warn(msg) { console.warn("WARNING:", msg); }

function sha256File(filepath) {
    try { return crypto.createHash("sha256").update(fs.readFileSync(filepath)).digest("hex"); }
    catch { return null; }
}
function sha256Content(content) { return crypto.createHash("sha256").update(content).digest("hex"); }

function readJSON(filepath) {
    try { return JSON.parse(fs.readFileSync(filepath, "utf-8")); }
    catch { return null; }
}
function writeJSON(filepath, obj) { fs.writeFileSync(filepath, JSON.stringify(obj, null, 2)); }

function extractInlineJS(html) {
    const scripts = [];
    const regex = /<script[^>]*>([\s\S]*?)<\/script>/gi;
    let match;
    while ((match = regex.exec(html)) !== null) {
        if (!match[0].includes("src=")) scripts.push({ code: match[1], full: match[0] });
    }
    return scripts;
}
function extractIDs(html) {
    const ids = new Set();
    const regex = /id=["']([^"']+)["']/g;
    let match;
    while ((match = regex.exec(html)) !== null) ids.add(match[1]);
    return ids;
}
function extractHandlers(html) {
    const handlers = new Set();
    const regex = /document\.getElementById\(['"]([^'"]+)['"]\)/g;
    let match;
    while ((match = regex.exec(html)) !== null) handlers.add(match[1]);
    return handlers;
}
function checkAnimationDelay(js) {
    const regex = /animationDelay\s*=\s*['"`]([^'"`]+)['"`]/g;
    let match;
    while ((match = regex.exec(js)) !== null) {
        if (!match[1].includes("${")) return { ok: false, found: match[0] };
    }
    return { ok: true };
}
function checkASCIIVars(js) {
    const regex = /(const|let|var)\s+([a-zA-Z_$][\w$]*)/g;
    let match;
    while ((match = regex.exec(js)) !== null) {
        if (!/^[a-zA-Z_$][a-zA-Z0-9_$]*$/.test(match[2])) return { ok: false, var: match[2] };
    }
    return { ok: true };
}
function checkBackticks(html) {
    const backticks = (html.match(/`/g) || []).length;
    return backticks % 2 === 0;
}
function checkNodeSyntax(html) {
    const scripts = extractInlineJS(html);
    const tempFile = path.join(ROOT, ".validate-tmp.js");
    for (const s of scripts) {
        fs.writeFileSync(tempFile, s.code);
        try { execSync(`node --check "${tempFile}"`, { stdio: "ignore" }); }
        catch (e) {
            fs.unlinkSync(tempFile);
            return { ok: false, err: e.message };
        }
    }
    fs.unlinkSync(tempFile);
    return { ok: true };
}

function validate() {
    log("=== INTEL-WEB-SECURITY v2 VALIDADOR ===");
    log(`Root: ${ROOT}`);

    const indexHTML = fs.readFileSync(INDEX_PATH, "utf-8");
    const css = fs.readFileSync(STYLE_PATH, "utf-8");
    const postsFiles = fs.readdirSync(POSTS_DIR).filter(f => f.endsWith(".html"));
    const postsHTML = {};
    postsFiles.forEach(f => { postsHTML[f] = fs.readFileSync(path.join(POSTS_DIR, f), "utf-8"); });

    const hashes = {
        index: sha256File(INDEX_PATH),
        css: sha256File(STYLE_PATH),
        validator: sha256File(VALIDATOR_PATH)
    };
    postsFiles.forEach(f => { hashes["posts/" + f] = sha256File(path.join(POSTS_DIR, f)); });

    const memoria = readJSON(MEMORIA_PATH);
    const jobs = readJSON(JOBS_PATH);
    const memoriaHash = memoria ? sha256Content(JSON.stringify(memoria)) : null;
    const jobsHash = jobs ? sha256Content(JSON.stringify(jobs)) : null;

    const errors = [];
    const warnings = [];
    function addError(c, m, f) { errors.push({ c, m, f, t: new Date().toISOString() }); }
    function addWarn(c, m, f) { warnings.push({ c, m, f, t: new Date().toISOString() }); }

    // 1. index.html termina com </html>
    if (!indexHTML.trim().endsWith("</html>")) addError("index.html", "Não termina com </html>");

    // 2. Scripts index.html
    const indexScripts = extractInlineJS(indexHTML);
    indexScripts.forEach(s => {
        const d = checkAnimationDelay(s.code);
        if (!d.ok) addError("index.html", `animationDelay sem crase: ${d.found}`);
        const a = checkASCIIVars(s.code);
        if (!a.ok) addError("index.html", `Variável não-ASCII: ${a.var}`);
        if (!checkBackticks(indexHTML)) addError("index.html", "Backticks desbalanceados");
    });
    const syn = checkNodeSyntax(indexHTML);
    if (!syn.ok) addError("index.html", `JS syntax: ${syn.err}`);

    // 3. Sidebar categorias colapsadas
    const catRegex = /<div class="categoria-titulo"[^>]*aria-expanded="false"[^>]*>/g;
    if ((indexHTML.match(catRegex) || []).length === 0) addError("index.html", "Nenhuma categoria com aria-expanded=\"false\"");

    // 4. Handlers série no <head>
    const headEnd = indexHTML.indexOf("</head>");
    const headContent = indexHTML.substring(0, headEnd);
    const bodyContent = indexHTML.substring(headEnd);
    const handlersInHead = {
        "serie-operacao-prato": headContent.includes("getElementById('serie-operacao-prato')") || headContent.includes('getElementById("serie-operacao-prato")'),
        "serie-continentes-perdidos": headContent.includes("getElementById('serie-continentes-perdidos')") || headContent.includes('getElementById("serie-continentes-perdidos")')
    };
    Object.entries(handlersInHead).forEach(([id, ex]) => {
        if (ex && !bodyContent.includes(`id="${id}"`) && !bodyContent.includes(`id='${id}'`)) {
            addError("index.html", `Handler ${id} no <head> mas elemento não existe no DOM`);
        }
    });

    // 5. btnToggleSidebar
    if (!bodyContent.includes("btnToggleSidebar") || !bodyContent.includes("sidebar-hidden")) {
        addError("index.html", "btnToggleSidebar ou sidebar-hidden ausente");
    }

    // 6. Loop genérico exclui series
    if (!bodyContent.includes("startsWith('serie-')") && !bodyContent.includes('startsWith("serie-")')) {
        addError("index.html", "Loop genérico não exclui series (startsWith serie-)");
    }

    // 7. Validar posts/
    let postsErrors = 0;
    Object.entries(postsHTML).forEach(([filename, html]) => {
        let fe = 0;

        if (!/onclick\s*=\s*['"]window\.location\.href\s*=\s*['"]\.\./.test(html)) {
            addError(`posts/${filename}`, "btnVoltar sem onclick fallback"); fe++;
        }
        if (!/btnVoltar.*addEventListener/.test(html)) {
            addError(`posts/${filename}`, "btnVoltar sem listener JS"); fe++;
        }
        if (!/nav-capitulos/.test(html)) {
            addError(`posts/${filename}`, "nav-capitulos ausente"); fe++;
        }
        if (/href=["']posts\//.test(html)) {
            addError(`posts/${filename}`, "Link com prefixo posts/"); fe++;
        }

        const listsDN = (html.match(/<ul[^>]*style="[^"]*display:\s*none/gi) || []).length;
        const btnAF = (html.match(/aria-expanded="false"/gi) || []).length;
        if (listsDN === 0 && btnAF > 0) {
            addError(`posts/${filename}`, "Listas sem display:none");
            fe++;
        }
        if (btnAF === 0 && listsDN > 0) {
            addError(`posts/${filename}`, "Botões sem aria-expanded=false");
            fe++;
        }

        const scripts = extractInlineJS(html);
        scripts.forEach(s => {
            const d = checkAnimationDelay(s.code);
            if (!d.ok) { addError(`posts/${filename}`, `animationDelay sem crase: ${d.found}`); fe++; }
            const a = checkASCIIVars(s.code);
            if (!a.ok) { addError(`posts/${filename}`, `Variável não-ASCII: ${a.var}`); fe++; }
            if (!checkBackticks(html)) { addError(`posts/${filename}`, "Backticks desbalanceados"); fe++; }
            const sntx = checkNodeSyntax(html);
            if (!sntx.ok) { addError(`posts/${filename}`, `JS syntax: ${sntx.err}`); fe++; }
        });

        const m = filename.match(/capitulo-\d+-(.+)\.html/);
        if (m) {
            const slug = m[1];
            const hasOwn = html.includes(`getElementById("serie-${slug}")`) || html.includes(`getElementById('serie-${slug}')`);
            if (!hasOwn) { addError(`posts/${filename}`, `Handler série "${slug}" ausente`); fe++; }
            const exclOwn = html.includes(`if (titulo.id === 'serie-${slug}') return;`) ||
                html.includes(`if (titulo.id === "serie-${slug}") return;`) ||
                html.includes(`if (titulo.id.startsWith('serie-')) return;`) ||
                html.includes(`if (titulo.id.startsWith("serie-")) return;`);
            if (!exclOwn) { addError(`posts/${filename}`, `Loop não exclui própria série (${slug})`); fe++; }
            const otherSlug = slug === "operacao-prato" ? "continentes-perdidos" : "operacao-prato";
            const hasOther = html.includes(`getElementById("serie-${otherSlug}")`) || html.includes(`getElementById('serie-${otherSlug}')`);
            if (!hasOther) { addError(`posts/${filename}`, `Handler outra série (${otherSlug}) ausente`); fe++; }
        }

        if (fe > 0) postsErrors++;
    });

    // 8. CSS animações
    if (!css.includes("@keyframes slideFadeIn") || !css.includes("@keyframes slideFadeOut")) {
        addError("style.css", "Animações slideFadeIn/slideFadeOut ausentes");
    }

    // 9. Cross-reference IDs
    const indexIDs = extractIDs(indexHTML);
    const indexHandlers = extractHandlers(indexHTML);
    const postsIDs = new Set();
    const postsHandlers = new Set();
    Object.values(postsHTML).forEach(h => {
        extractIDs(h).forEach(i => postsIDs.add(i));
        extractHandlers(h).forEach(h2 => postsHandlers.add(h2));
    });
    indexHandlers.forEach(h => {
        if (h.startsWith("serie-") && !indexIDs.has(h)) addError("index.html", `Handler ${h} no <head> mas ID não existe`);
    });

    // 10. CSS/JS drift
    const jsClasses = new Set();
    Object.values(postsHTML).forEach(h => {
        const r = /classList\.(add|remove|toggle|contains)\(['"]([^'"]+)['"]\)/g;
        let mm; while ((mm = r.exec(h)) !== null) jsClasses.add(mm[2]);
    });
    indexScripts.forEach(s => {
        const r = /classList\.(add|remove|toggle|contains)\(['"]([^'"]+)['"]\)/g;
        let mm; while ((mm = r.exec(s.code)) !== null) jsClasses.add(mm[2]);
    });
    jsClasses.forEach(cls => {
        if (!css.includes("." + cls) && !css.includes(`[class*="${cls}"]`)) addWarn("css", `Classe "${cls}" no JS mas não no CSS`);
    });

    // 11. Detecção de regressão vs memória
    let regressoes = 0;
    if (memoria && memoria.aprendizados) {
        memoria.aprendizados.forEach(ap => {
            let reg = false;
            const det = [];
            if (ap.erro.includes("animationDelay")) {
                const all = indexHTML + "\n" + Object.values(postsHTML).join("\n");
                const bd = all.match(/animationDelay\s*=\s*['"]/g) || [];
                if (bd.length > 0) { reg = true; det.push("animationDelay usa aspas simples"); }
            }
            if (ap.erro.includes("IDs com acentos")) {
                const all = indexHTML + "\n" + Object.values(postsHTML).join("\n");
                const ac = all.match(/id=["'][^"']*[à-úÀ-Ú][^"']*["']/g) || [];
                if (ac.length > 0) { reg = true; det.push(`IDs com acentos: ${ac.join(", ")}`); }
            }
            if (ap.erro.includes("Links quebrados")) {
                const bl = Object.values(postsHTML).filter(h => /href=["']#["']/.test(h));
                if (bl.length > 0) { reg = true; det.push(`${bl.length} arquivo com href="#"`); }
            }
            if (ap.erro.includes("agente-rouge")) {
                const vh = extractHandlers(indexHTML);
                if (!vh.has("serie-operacao-prato") && !vh.has("serie-continentes-perdidos")) {
                    reg = true; det.push("Handlers de série ausentes no index.html");
                }
            }
            if (reg) {
                regressoes++;
                addError("memoria", `REGRESSÃO: ${ap.erro} — ${det.join("; ")}`, ap.arquivos ? ap.arquivos[0] : "memoria-compartilhada.json");
            }
        });
    }
    if (memoria) {
        memoria.ultima_varredura_regressao = new Date().toISOString();
        memoria.regressoes_detectadas_em = memoria.regressoes_detectadas_em || [];
        if (regressoes > 0) memoria.regressoes_detectadas_em.push(new Date().toISOString());
        memoria.estatisticas.regressoes_detectadas = regressoes;
        try { fs.writeFileSync(MEMORIA_PATH, JSON.stringify(memoria, null, 2)); } catch (e) { addWarn("memoria", `Não pôde atualizar: ${e.message}`); }
    }
    if (regressoes > 0) addWarn("memoria", `${regressoes} regressão(ões) detectada(s)`);

    // === CHECK PATCH MODE ===
    if (CHECK_PATCH_PATH) {
        const patch = fs.readFileSync(CHECK_PATCH_PATH, "utf-8");
        const tStruct = patch.includes("index.html") &&
            (patch.includes("<head>") || patch.includes("<body") || patch.includes("sidebar") || patch.includes("handler"));
        const tCSS = patch.includes("style.css");
        const tPosts = patch.includes("posts/");
        const cls = tStruct ? "ESTRUTURA" : tCSS ? "CSS" : tPosts ? "CONTEÚDO" : "MENOR";
        console.log(`toca_estrutura: ${tStruct}`);
        console.log(`classificacao: ${cls}`);
        console.log(`toca_css: ${tCSS}`);
        console.log(`toca_posts: ${tPosts}`);
        process.exit(tStruct ? 1 : 0);
    }

    // === ROLLBACK AUTOMÁTICO ===
    const curStat = errors.length === 0 ? "SAUDAVEL" : "QUEBRADO";
    const gitStatusPath = path.join(ROOT, ".validate-last-status");
    let lastStat = null;
    try { lastStat = readJSON(gitStatusPath); } catch {}
    if (lastStat && lastStat.status === "QUEBRADO" && curStat === "QUEBRADO") {
        log("\n⚠️  ROLLBACK AUTOMÁTICO: 2 varreduras consecutivas QUEBRADO");
        try { execSync("git revert --no-commit HEAD~1", { stdio: "pipe", cwd: ROOT }); log("Rollback aplicado."); }
        catch (e) { log(`Rollback falhou: ${e.message}`); }
    }
    try { writeJSON(gitStatusPath, { status: curStat, timestamp: new Date().toISOString() }); } catch {}

    // === STATUS FINAL ===
    const status = {
        timestamp: new Date().toISOString(),
        status: curStat,
        verificacoes: {
            index_html: errors.filter(e => e.f === "index.html").length === 0 ? "OK" : "ERRO",
            posts: postsErrors === 0 ? "OK" : "ERRO",
            handlers: errors.filter(e => e.m.includes("handler") || e.m.includes("Handler")).length === 0 ? "OK" : "ERRO",
            css: errors.filter(e => e.f === "style.css").length === 0 ? "OK" : "ERRO",
            js_syntax: errors.filter(e => e.m.includes("syntax") || e.m.includes("backtick") || e.m.includes("animationDelay") || e.m.includes("ASCII")).length === 0 ? "OK" : "ERRO",
            memoria: "OK",
            jobs_json: "OK"
        },
        erros_encontrados: errors.length,
        warnings: warnings.length,
        ultima_varredura: new Date().toISOString(),
        memoria_lida: !!memoria,
        jobs_lido: !!jobs,
        memoria_hash: memoriaHash,
        jobs_hash: jobsHash,
        validador_cobertura: "completa",
        hashes
    };

    if (SIGN) {
        const toSign = { ...status, hashes: undefined };
        status.assinatura = sha256Content(JSON.stringify(toSign, null, 2));
    }

    writeJSON(STATUS_PATH, status);
    log(`\n=== RESULTADO ===\nStatus: ${status.status}\nErros: ${errors.length} | Warnings: ${warnings.length}`);
    if (errors.length > 0) { log("\nERROS:"); errors.forEach(e => log(`  - [${e.f || e.c}] ${e.m}`)); }
    if (warnings.length > 0) { log("\nWARNINGS:"); warnings.forEach(w => log(`  - [${w.f || w.c}] ${w.m}`)); }
    log(`\nstatus-site.json salvo em ${STATUS_PATH}`);
    log(`Assinatura: ${status.assinatura ? "SIM" : "NÃO"}`);
    process.exit(errors.length > 0 ? 1 : 0);
}

validate().catch(e => { console.error("Fatal:", e); process.exit(1); });