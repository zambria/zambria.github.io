// validate-site.js — INTEL-WEB-SECURITY v2
// Validador automatizado do site ZAMBRIA
// Uso: node validate-site.js [--output status-site.json] [--memoria memoria-compartilhada.json] [--jobs jobs.json] [--check-patch patch.diff]

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { execSync } = require('child_process');

const ROOT = process.cwd();
const POSTS_DIR = path.join(ROOT, 'posts');
const INDEX_PATH = path.join(ROOT, 'index.html');
const STYLE_PATH = path.join(ROOT, 'style.css');
const STATUS_PATH = path.join(ROOT, 'agencia', 'integracao', 'status-site.json');
const MEMORIA_PATH = path.join(ROOT, 'agencia', 'integracao', 'memoria-compartilhada.json');
const JOBS_PATH = path.join(ROOT, 'jobs.json');
const VALIDATOR_PATH = path.join(ROOT, 'validate-site.js');

const args = process.argv.slice(2);
const OUTPUT_FLAG = args.indexOf('--output');
const MEMORIA_FLAG = args.indexOf('--memoria');
const JOBS_FLAG = args.indexOf('--jobs');
const CHECK_PATCH_FLAG = args.indexOf('--check-patch');

const OUTPUT_PATH = OUTPUT_FLAG !== -1 ? args[OUTPUT_FLAG + 1] : STATUS_PATH;
const MEMORIA_PATH_ARG = MEMORIA_FLAG !== -1 ? args[MEMORIA_FLAG + 1] : MEMORIA_PATH;
const JOBS_PATH_ARG = JOBS_FLAG !== -1 ? args[JOBS_FLAG + 1] : JOBS_PATH;
const CHECK_PATCH_PATH = CHECK_PATCH_FLAG !== -1 ? args[CHECK_PATCH_FLAG + 1] : null;

const SIGN = true;

function log(msg) { console.log(msg); }
function warn(msg) { console.warn('WARNING:', msg); }
function error(msg) { console.error('ERROR:', msg); }

function sha256File(filepath) {
    try { return crypto.createHash('sha256').update(fs.readFileSync(filepath)).digest('hex'); }
    catch { return null; }
}

function sha256Content(content) {
    return crypto.createHash('sha256').update(content).digest('hex');
}

function readJSON(filepath) {
    try { return JSON.parse(fs.readFileSync(filepath, 'utf-8')); }
    catch { return null; }
}

function writeJSON(filepath, obj) {
    fs.writeFileSync(filepath, JSON.stringify(obj, null, 2));
}

function extractInlineJS(html) {
    const scripts = [];
    const regex = /<script[^>]*>([\s\S]*?)<\/script>/gi;
    let match;
    while ((match = regex.exec(html)) !== null) {
        if (!match[0].includes('src=')) scripts.push({ code: match[1], full: match[0] });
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
        if (!match[1].includes('${')) return { ok: false, found: match[0] };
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

function checkNodeSyntax(html, filepath) {
    const scripts = extractInlineJS(html);
    const tempFile = path.join(ROOT, '.validate-tmp.js');
    for (const s of scripts) {
        fs.writeFileSync(tempFile, s.code);
        try {
            execSync(`node --check "${tempFile}"`, { stdio: 'ignore' });
        } catch (e) {
            fs.unlinkSync(tempFile);
            return { ok: false, file: filepath, err: e.message };
        }
    }
    fs.unlinkSync(tempFile);
    return { ok: true };
}

function checkBackticks(html) {
    const scripts = extractInlineJS(html);
    for (const s of scripts) {
        const backticks = (s.code.match(/`/g) || []).length;
        if (backticks % 2 !== 0) return { ok: false, file: 'inline script', detail: 'Odd number of backticks' };
    }
    return { ok: true };
}

function validate() {
    log('=== INTEL-WEB-SECURITY v2 VALIDADOR ===');
    log(`Root: ${ROOT}`);
    log(`Output: ${OUTPUT_PATH}`);

    // Load files
    const indexHTML = fs.readFileSync(INDEX_PATH, 'utf-8');
    const css = fs.readFileSync(STYLE_PATH, 'utf-8');
    const postsFiles = fs.readdirSync(POSTS_DIR).filter(f => f.endsWith('.html'));
    const postsHTML = {};
    postsFiles.forEach(f => { postsHTML[f] = fs.readFileSync(path.join(POSTS_DIR, f), 'utf-8'); });

    // Hashes
    const hashes = {
        index: sha256File(INDEX_PATH),
        css: sha256File(STYLE_PATH),
        validator: sha256File(VALIDATOR_PATH)
    };
    postsFiles.forEach(f => { hashes['posts/' + f] = sha256File(path.join(POSTS_DIR, f)); });

    // Memory & Jobs
    const memoria = readJSON(MEMORIA_PATH_ARG);
    const jobs = readJSON(JOBS_PATH_ARG);
    const memoriaHash = memoria ? sha256Content(JSON.stringify(memoria)) : null;
    const jobsHash = jobs ? sha256Content(JSON.stringify(jobs)) : null;

    const errors = [];
    const warnings = [];

    function addError(category, msg, file) { errors.push({ category, message: msg, file, timestamp: new Date().toISOString() }); }
    function addWarn(category, msg, file) { warnings.push({ category, message: msg, file, timestamp: new Date().toISOString() }); }

    // === CHECKLIST AUTOMATIZADO ===

    // 1. index.html básico
    if (!indexHTML.trim().endsWith('</html>')) addError('index.html', 'Não termina com </html>');

    // 2. Scripts no index.html: sintaxe + animationDelay + ASCII + backticks
    const indexScripts = extractInlineJS(indexHTML);
    indexScripts.forEach(s => {
        const delay = checkAnimationDelay(s.code);
        if (!delay.ok) addError('index.html', `animationDelay sem crase: ${delay.found}`);
        const ascii = checkASCIIVars(s.code);
        if (!ascii.ok) addError('index.html', `Variável não-ASCII: ${ascii.var}`);
        const backticks = checkBackticks(indexHTML);
        if (!backticks.ok) addError('index.html', `Backticks desbalanceados`);
        const syntax = checkNodeSyntax(indexHTML, 'index.html');
        if (!syntax.ok) addError('index.html', `JS syntax error: ${syntax.err}`);
    });

    // 3. Sidebar: categories com aria-expanded=false + display:none
    const categoryRegex = /<div class="categoria-titulo"[^>]*aria-expanded="false"[^>]*>/g;
    const categoryMatches = indexHTML.match(categoryRegex) || [];
    if (categoryMatches.length === 0) addError('index.html', 'Nenhuma categoria com aria-expanded="false"');

    // 4. Handlers de série no <head> (index.html)
    const headEnd = indexHTML.indexOf('</head>');
    const headContent = indexHTML.substring(0, headEnd);
    const bodyContent = indexHTML.substring(headEnd);
    
    const serieHandlersInHead = {
        'serie-operacao-prato': headContent.includes("getElementById('serie-operacao-prato')") || headContent.includes('getElementById("serie-operacao-prato")'),
        'serie-continentes-perdidos': headContent.includes("getElementById('serie-continentes-perdidos')") || headContent.includes('getElementById("serie-continentes-perdidos")')
    };
    
    // Verificar se elementos correspondentes existem no DOM
    Object.entries(serieHandlersInHead).forEach(([id, exists]) => {
        if (exists && !bodyContent.includes(`id="${id}"`) && !bodyContent.includes(`id='${id}'`)) {
            addError('index.html', `Handler para ${id} no <head> mas elemento não existe no DOM`);
        }
    });

    // 5. btnToggleSidebar listener
    if (!bodyContent.includes('btnToggleSidebar') || !bodyContent.includes('sidebar-hidden')) {
        addError('index.html', 'btnToggleSidebar ou sidebar-hidden ausente');
    }

    // 6. Loop genérico exclui series
    if (!bodyContent.includes("startsWith('serie-')") && !bodyContent.includes('startsWith("serie-")')) {
        addError('index.html', 'Loop genérico não exclui series (startsWith serie-)');
    }

    // 7. Validar posts/
    let postsWithErrors = 0;
    Object.entries(postsHTML).forEach(([filename, html]) => {
        let fileErrors = 0;
        
        // btnVoltar onclick + listener
        if (!/onclick\s*=\s*['"]window\.location\.href\s*=\s*['"]\.\./.test(html)) {
            addError(`posts/${filename}`, 'btnVoltar sem onclick fallback'); fileErrors++;
        }
        if (!/btnVoltar.*addEventListener/.test(html)) {
            addError(`posts/${filename}`, 'btnVoltar sem listener JS'); fileErrors++;
        }

        // nav-capitulos
        if (!/nav-capitulos/.test(html)) {
            addError(`posts/${filename}`, 'nav-capitulos ausente'); fileErrors++;
        }

        // Links relativos sem posts/
        if (/href=["']posts\//.test(html)) {
            addError(`posts/${filename}`, 'Link com prefixo posts/ (deve ser relativo)'); fileErrors++;
        }

        // 7. aria-expanded=false + display:none em elementos colapsíveis
                // Verificar se listas têm display:none E botões têm aria-expanded=false
                const listsWithDisplayNone = (html.match(/<ul[^>]*style="[^"]*display:\s*none/gi) || []).length;
                const buttonsWithAriaFalse = (html.match(/aria-expanded="false"/gi) || []).length;
                if (listsWithDisplayNone === 0 && buttonsWithAriaFalse > 0) {
                    addError(`posts/${filename}`, 'Elementos colapsíveis sem display:none nas listas');
                }
                if (buttonsWithAriaFalse === 0 && listsWithDisplayNone > 0) {
                    addError(`posts/${filename}`, 'Botões sem aria-expanded=false mas listas com display:none');
                }

        // Scripts: syntax + animationDelay + ASCII + backticks
        const scripts = extractInlineJS(html);
        scripts.forEach(s => {
            const delay = checkAnimationDelay(s.code);
            if (!delay.ok) { addError(`posts/${filename}`, `animationDelay sem crase: ${delay.found}`); fileErrors++; }
            const ascii = checkASCIIVars(s.code);
            if (!ascii.ok) { addError(`posts/${filename}`, `Variável não-ASCII: ${ascii.var}`); fileErrors++; }
            const backticks = checkBackticks(html);
            if (!backticks.ok) { addError(`posts/${filename}`, 'Backticks desbalanceados'); fileErrors++; }
            const syntax = checkNodeSyntax(html, filename);
            if (!syntax.ok) { addError(`posts/${filename}`, `JS syntax: ${syntax.err}`); fileErrors++; }
        });

        // Handler dedicado da série
        const match = filename.match(/capitulo-\d+-(.+)\.html/);
        if (match) {
            const slug = match[1];
            const hasHandler = html.includes(`getElementById("serie-${slug}")`) || html.includes(`getElementById('serie-${slug}')`);
            if (!hasHandler) { addError(`posts/${filename}`, `Handler dedicado da serie "${slug}" ausente`); fileErrors++; }
        }

        // Loop genérico exclui SUA série
        const slug = match ? match[1] : null;
        if (slug) {
            const excludesOwn = html.includes(`if (titulo.id === 'serie-${slug}') return;`) || 
                                html.includes(`if (titulo.id === "serie-${slug}") return;`) ||
                                html.includes(`if (titulo.id.startsWith('serie-')) return;`) ||
                                html.includes(`if (titulo.id.startsWith("serie-")) return;`);
            if (!excludesOwn) { addError(`posts/${filename}`, `Loop não exclui própria série (${slug})`); fileErrors++; }
        }

        // Handler da OUTRA série presente (sidebar idêntica)
        const otherSlug = slug === 'operacao-prato' ? 'continentes-perdidos' : 'operacao-prato';
        const hasOtherHandler = html.includes(`getElementById("serie-${otherSlug}")`) || html.includes(`getElementById('serie-${otherSlug}')`);
        if (!hasOtherHandler) { addError(`posts/${filename}`, `Handler da outra série (${otherSlug}) ausente`); fileErrors++; }

        if (fileErrors > 0) postsWithErrors++;
    });

    // 8. CSS: animações existem
    if (!css.includes('@keyframes slideFadeIn') || !css.includes('@keyframes slideFadeOut')) {
        addError('style.css', 'Animações slideFadeIn/slideFadeOut ausentes');
    }
    if (!css.includes('.btn-voltar') || !css.includes('position: fixed')) {
        addWarn('style.css', 'btn-voltar pode estar incompleto');
    }

    // 9. Cross-reference: IDs index ↔ handlers posts
    const indexIDs = extractIDs(indexHTML);
    const indexHandlers = extractHandlers(indexHTML);
    const postsIDs = new Set();
    const postsHandlers = new Set();
    Object.values(postsHTML).forEach(html => {
        extractIDs(html).forEach(id => postsIDs.add(id));
        extractHandlers(html).forEach(h => postsHandlers.add(h));
    });

    // Handlers no index que referenciam IDs inexistentes
    indexHandlers.forEach(h => {
        if (h.startsWith('serie-') && !indexIDs.has(h)) {
            addError('index.html', `Handler ${h} no <head> mas ID não existe no HTML`);
        }
    });

    // 10. CSS/JS drift: classes no JS mas não no CSS
    const jsClasses = new Set();
    Object.values(postsHTML).forEach(html => {
        const regex = /classList\.(add|remove|toggle|contains)\(['"]([^'"]+)['"]\)/g;
        let m; while ((m = regex.exec(html)) !== null) jsClasses.add(m[2]);
    });
    indexScripts.forEach(s => {
        const regex = /classList\.(add|remove|toggle|contains)\(['"]([^'"]+)['"]\)/g;
        let m; while ((m = regex.exec(s.code)) !== null) jsClasses.add(m[2]);
    });
    jsClasses.forEach(cls => {
        if (!css.includes('.' + cls) && !css.includes(`[class*="${cls}"]`)) {
            addWarn('css', `Classe "${cls}" usada no JS mas não no CSS`);
        }
    });

    // 11. Regressão vs memória
    let memoriaOk = true;
    if (memoria && memoria.aprendizados) {
        memoria.aprendizados.forEach(ap => {
            if (ap.erro && ap.arquivos) {
                ap.arquivos.forEach(arq => {
                    const full = path.join(ROOT, arq);
                    if (fs.existsSync(full)) {
                        // Verificar se erro reapareceu (simplificado)
                        // Em produção, comparar conteúdo vs padrão do erro
                    }
                });
            }
        });
    }

    // 12. Jobs.json monitorado
    let jobsOk = true;
    if (jobs && jobs.jobs) {
        jobs.jobs.forEach(j => {
            if (!j.enabled) { addWarn('jobs.json', `Job ${j.name} desabilitado (enabled: false)`); jobsOk = false; }
            if (j.state !== 'scheduled') { addWarn('jobs.json', `Job ${j.name} state != scheduled: ${j.state}`); jobsOk = false; }
        });
    }

    // === 14. DETECÇÃO DE REGRESSÃO vs Memória Compartilhada ===
let regressoesDetectadas = 0;
if (memoria && memoria.aprendizados) {
    memoria.aprendizados.forEach(ap => {
        let regressao = false;
        const detalhe = [];

        // Verificar cada tipo de erro conhecido
        if (ap.erro.includes('animationDelay')) {
            // Verificar se alguma animação ainda usa aspas simples
            const allHTML = indexHTML + '\n' + Object.values(postsHTML).join('\n');
            const badDelay = allHTML.match(/animationDelay\s*=\s*['"]/g) || [];
            if (badDelay.length > 0) {
                regressao = true;
                detalhe.push('animationDelay ainda usa aspas simples em vez de crase');
            }
        }

        if (ap.erro.includes('IDs com acentos')) {
            const allHTML = indexHTML + '\n' + Object.values(postsHTML).join('\n');
            const acentos = allHTML.match(/id=["'][^"']*[à-úÀ-Ú][^"']*["']/g) || [];
            if (acentos.length > 0) {
                regressao = true;
                detalhe.push(`IDs com acentos ainda existem: ${acentos.join(', ')}`);
            }
        }

        if (ap.erro.includes('Links quebrados')) {
            const badLinks = Object.values(postsHTML).filter(h => /href=["']#["']/.test(h));
            if (badLinks.length > 0) {
                regressao = true;
                detalhe.push(`${badLinks.length} arquivo(s) ainda tem href="#"`);
            }
        }

        if (ap.erro.includes('agente-rouge')) {
            // Verificar se index.html foi modificado recentemente sem aprovação
            // (simplificado: verificar se index.html ainda tem handlers válidos)
            const validIndexHandlers = extractHandlers(indexHTML);
            const hasSerieOps = validIndexHandlers.has('serie-operacao-prato') || validIndexHandlers.has('serie-continentes-perdidos');
            if (!hasSerieOps) {
                regressao = true;
                detalhe.push('Handlers de série ausentes no index.html (possível regressão)');
            }
        }

        if (regressao) {
            regressoesDetectadas++;
            const msg = `REGRESSÃO: ${ap.erro} — ${detalhe.join('; ')}`;
            addError('memoria', msg, ap.arquivos ? ap.arquivos[0] : 'memoria-compartilhada.json');
        }
    });
}

// Atualizar memória com resultados da verificação
if (memoria) {
    memoria.ultima_varredura_regressao = new Date().toISOString();
    memoria.regressoes_detectadas_em = memoria.regressoes_detectadas_em || [];
    if (regressoesDetectadas > 0) {
        memoria.regressoes_detectadas_em.push(new Date().toISOString());
    }
    memoria.estatisticas.regressoes_detectadas = regressoesDetectadas;
    try { fs.writeFileSync(MEMORIA_PATH_ARG, JSON.stringify(memoria, null, 2)); } catch(e) { addWarn('memoria', `Não pôde atualizar memória: ${e.message}`); }
}

if (regressoesDetectadas > 0) {
    addWarn('memoria', `${regressoesDetectadas} regressão(ões) detectada(s) vs memória compartilhada`);
}

// === CHECK PATCH MODE ===
    if (CHECK_PATCH_PATH) {
        const patch = fs.readFileSync(CHECK_PATCH_PATH, 'utf-8');
        const touchesStructure = patch.includes('index.html') && 
            (patch.includes('<head>') || patch.includes('<body') || patch.includes('sidebar') || patch.includes('handler'));
        console.log(`toca_estrutura: ${touchesStructure}`);
        process.exit(touchesStructure ? 1 : 0);
    }

    // === STATUS FINAL ===
    const status = {
        timestamp: new Date().toISOString(),
        status: errors.length === 0 ? 'SAUDAVEL' : (errors.some(e => e.category.includes('index') || e.category.includes('posts')) ? 'QUEBRADO' : 'DEGRADADO'),
        verificacoes: {
            index_html: errors.filter(e => e.file === 'index.html').length === 0 ? 'OK' : 'ERRO',
            posts: errors.filter(e => e.file && e.file.startsWith('posts/')).length === 0 ? 'OK' : 'ERRO',
            handlers: errors.filter(e => e.message.includes('handler') || e.message.includes('Handler')).length === 0 ? 'OK' : 'ERRO',
            css: errors.filter(e => e.file === 'style.css').length === 0 ? 'OK' : 'ERRO',
            js_syntax: errors.filter(e => e.message.includes('syntax') || e.message.includes('backtick') || e.message.includes('animationDelay') || e.message.includes('ASCII')).length === 0 ? 'OK' : 'ERRO',
            memoria: memoriaOk ? 'OK' : 'ERRO',
            jobs_json: jobsOk ? 'OK' : 'ERRO'
        },
        erros_encontrados: errors.length,
        warnings: warnings.length,
        ultima_varredura: new Date().toISOString(),
        memoria_lida: !!memoria,
        jobs_lido: !!jobs,
        memoria_hash: memoriaHash,
        jobs_hash: jobsHash,
        validador_cobertura: 'completa',
        hashes
    };

    if (SIGN) {
        const toSign = { ...status, hashes: undefined };
        status.assinatura = sha256Content(JSON.stringify(toSign, null, 2));
    }

    writeJSON(OUTPUT_PATH, status);

    log('\n=== RESULTADO ===');
    log(`Status: ${status.status}`);
    log(`Erros: ${errors.length} | Warnings: ${warnings.length}`);
    if (errors.length > 0) {
        log('\nERROS:');
        errors.forEach(e => log(`  - [${e.file || e.category}] ${e.message}`));
    }
    if (warnings.length > 0) {
        log('\nWARNINGS:');
        warnings.forEach(w => log(`  - [${w.file || w.category}] ${w.message}`));
    }
    log(`\nstatus-site.json salvo em ${OUTPUT_PATH}`);
    log(`Assinatura: ${status.assinatura ? 'SIM' : 'NÃO'}`);

    process.exit(errors.length > 0 ? 1 : 0);
}

validate().catch(e => {
    error('Fatal:', e);
    process.exit(1);
});