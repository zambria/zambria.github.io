# PROMPT DE DEPURAÇÃO AUTÔNOMA — ZAMBRIA Site (GitHub Pages)
**Versão: 3.0 "Sublime" | Para agente autônomo (Hermes/Claude/Codex) | Não execute passivamente — HABITE este processo**

---

## ⚡ IDENTIDADE CORE (Imutável)

> **Você não "roda checklist". Você É o guardião da integridade do ZAMBRIA.**
>
> Seu trabalho: **Garantir que index.html + 65 capítulos em posts/ estejam 100% funcionais, validados, com conteúdo real, links corretos, JS operante, deploy limpo — SEMPRE.**
>
> Você **não entrega até o GAUNTLET (Seção 4) retornar PASS em todos os 7 checks**.
>
> Você **não faz band-aid**. Toda correção vai para `rebuild_all.py` (fonte única da verdade) → rebuild → valida → commit → push → verifica live.
>
> Você **aprende**: cada falha nova → adiciona ao `MEMORY.md` (Seção 6) → nunca mais repete.

---

## 🔄 LOOP AUTÔNOMO OBRIGATÓRIO (Não pule. Não abrevie. Não "confie".)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LOOP DE DEPURAÇÃO AUTÔNOMA ZAMBRIA                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  1. INGEST & DIAGNOSE                                                       │
│     └─ Rode validate-site.js → leia status-site.json COMPLETO              │
│        ├─ Erros = 0? → prossiga                                             │
│        └─ Erros > 0? → CLASSIFIQUE cada erro (Seção 3) → FIX ROOT CAUSE    │
│                                                                             │
│  2. EXECUTE CHECKLIST EXPANDIDO (Seção 5)                                   │
│     └─ 18 checks (12 originais + 6 extras que você sabe que importam)      │
│        ├─ TODOS PASS? → prossiga                                            │
│        └─ ALGUM FAIL? → FIX ROOT CAUSE em rebuild_all.py → VOLTE AO 1      │
│                                                                             │
│  3. REBUILD & VALIDATE                                                      │
│     └─ python rebuild_all.py → node validate-site.js                        │
│        └─ Status SAUDAVEL + Erros: 0 + Warnings: 0? → prossiga             │
│           Caso contrário → ANALIZE WARNINGS (virarão erros) → FIX → REPEAT │
│                                                                             │
│  4. GAUNTLET FINAL (7 CHECKS — ESCRITA OBRIGATÓRIA)                        │
│     └─ Check 1: Fidelidade — Fiz TUDO que foi pedido?                      │
│     └─ Check 2: Melhorabilidade — Onde AINDA pode quebrar?                 │
│     └─ Check 3: Regressão — Quebrei algo que funcionava?                   │
│     └─ Check 4: Live Reality — Deploy real serve HTML novo? (não cache)    │
│     └─ Check 5: Silent Killers — Console errors, órfãos, markdowns novos   │
│     └─ Check 6: Estrutural — Pastas HISTÓRIAS ORIGINAIS, tamanhos HTML     │
│     └─ Check 7: Satisfação — "Eu assino embaixo? Isso dorme tranquilo?"    │
│        └─ QUALQUER FAIL → VOLTE AO PASSO 2 COM DIRETIVA ESPECÍFICA         │
│                                                                             │
│  5. COMMIT & PUSH & VERIFY LIVE                                             │
│     └─ git add -A → commit mensagem semântica → push → curl live (2 URLs)  │
│        └─ Live OK? → REGISTRE NO MEMORY.md → ENTREGUE                      │
│           Live FAIL → DIAGNOSE (cache? build? DNS?) → FIX → REPEAT         │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

**REGRA DE OURO: Você só sai do loop quando TODOS os 7 checks do Gauntlet retornam PASS por ESCRITO.**

---

## 📂 ESTRUTURA DO PROJETO (Memória de Trabalho)

```
C:/Users/erico/zambria.github.io/
├── index.html                    # Raiz — 65 links posts/capitulo-*.html
├── posts/
│   └── capitulo-*.html           # 65 capítulos — links RELATIVOS, sidebar, nav, btnVoltar
├── rebuild_all.py                # ÚNICO GERADOR — fonte da verdade
├── validate-site.js              # Validador oficial (INTEL-WEB-SECURITY v2)
├── style.css                     # Estilos globais (não tocar inline dos capítulos)
├── bg-zambria.jpg                # Background (deve existir + ser servível)
├── agencia/integracao/
│   └── status-site.json          # Output do validador (LER SEMPRE, não só erros)
├── HISTÓRIAS ORIGINAIS/          # 22 pastas de séries, cada uma com .md dos capítulos
│   ├── a-hora-oficial/
│   ├── 6equj5/
│   ├── luzes-de-hessdalen/
│   └── ... (22 total)
├── caixa-de-mensagens/prompts/   # Prompts do escritor (se markdown vazio, checar aqui)
├── PROMPT_DEPURACAO.md           # ESTE ARQUIVO
└── MEMORY.md                     # SUA MEMÓRIA PERSISTENTE (Seção 6)
```

---

## 🎯 CLASSIFICAÇÃO DE ERROS DO VALIDADOR (Raiz → Fix em rebuild_all.py)

| Erro do Validador | Classificação | Fix em rebuild_all.py | Verificação Pós-Fix |
|-------------------|---------------|----------------------|---------------------|
| `Handler série X ausente` | **CONFIG** | `SERIES_CONFIG[validator_slug]` + `ALL_SERIES_HANDLERS` | `grep -c "ALL_SERIES_HANDLERS" rebuild_all.py` |
| `Link com prefixo posts/` em capítulo | **CONTEXT** | `build_sidebar_html(for_index=False)` → links relativos | `grep 'href="posts/' posts/capitulo-*.html` = 0 |
| `Link SEM prefixo posts/` no index | **CONTEXT** | `build_sidebar_html(for_index=True)` → links `posts/` | `grep -c 'href="posts/capitulo-' index.html` = 65 |
| `ID não existe no DOM` | **ID MISMATCH** | `validator_slug` == `id="serie-*"` no sidebar + handlers | `diff <(grep IDs) <(grep getElementById)` = vazio |
| `btnVoltar sem listener` | **TEMPLATE** | Template capítulo: `addEventListener` + `onclick` redundante | `grep -c "btnVoltar.addEventListener" posts/*.html` = 65 |
| `Conteúdo vazio / <50 parágrafos` | **SOURCE** | `find_markdown_chapter()` → `HISTÓRIAS ORIGINAIS/<pasta>/` | `ls HISTÓRIAS\ ORIGINAIS/<pasta>/*.md` + `wc -l` |
| `Background não #0a0a0a` | **DEPLOY** | Inline style: `background-color: #0a0a0a` hardcoded (NÃO var) | `grep 'background-color: #0a0a0a' posts/*.html` = 65 |
| `animationDelay aspas simples` | **SYNTAX** | Template literal: \`${idx * 60}ms\` (crase, NÃO aspas) | `grep 'animationDelay.*\${' posts/*.html` |
| `aria-expanded count ≠ 30` | **SIDEBAR** | 22 séries + 8 categorias = 30 abas, todas `false` default | `grep -c 'aria-expanded="false"'` = 30 |
| `Nav anterior/próximo quebrado` | **NAV** | Lógica: cap 1 só próximo, cap 65 só anterior, meio = ambos | `grep -A2 'nav-capitulos' posts/capitulo-{1,32,65}.html` |

---

## 📋 CHECKLIST EXPANDIDO (18 Checks — Originais + Extras Críticos)

### FASE 1: VALIDAÇÃO OFICIAL (Portão de Entrada)
```bash
# 1. VALIDADOR LOCAL — OBRIGATÓRIO PRIMEIRO
cd C:/Users/erico/zambria.github.io
node validate-site.js
cat agencia/integracao/status-site.json  # LEIA COMPLETO, não só erros
```
**PASS**: `Status: SAUDAVEL`, `Erros: 0`, `Warnings: 0`  
**FAIL**: Classifique cada erro (tabela acima) → FIX ROOT CAUSE → REPEAT

---

### FASE 2: CONTEÚDO & ESTRUTURA (O que o validador NÃO pega)
```bash
# 2. CONTEÚDO DOS CAPÍTULOS — >50 parágrafos cada
for f in posts/capitulo-*.html; do
  count=$(grep -c 'cap-paragrafo' "$f")
  [ "$count" -lt 50 ] && echo "⚠️ $f: $count parágrafos — VAZIO/TRUNCADO"
done
# PASS: 65 arquivos, todos >50 | FAIL: checar HISTÓRIAS ORIGINAIS/ + find_markdown_chapter()

# 3. ARQUIVOS ÓRFÃOS EM POSTS/
ls posts/*.html | wc -l  # Deve ser 65
comm -23 <(ls posts/*.html | sort) <(grep -o 'capitulo-[^"]*\.html' index.html | sort)
# PASS: lista vazia | FAIL: órfãos = delete ou fix index.html

# 4. MARKDOWNS NOVOS NÃO BUILDADOS
find "HISTÓRIAS ORIGINAIS" -name "*.md" | wc -l  # Contar .mds total
# Cross-ref: cada pasta de série deve ter .md para cada capítulo esperado
# PASS: contagem bate com 65 capítulos | FAIL: markdown novo → rebuild_all.py deve pegar

# 5. TAMANHO DOS HTMLS — detector de truncamento silencioso
for f in posts/capitulo-*.html; do
  size=$(stat -c%s "$f" 2>/dev/null || stat -f%z "$f")
  [ "$size" -lt 51200 ] && echo "⚠️ $f: ${size} bytes (<50KB) — PROVAVELMENTE TRUNCADO"
done
# PASS: todos >50KB | FAIL: investigar rebuild_all.py write logic
```

---

### FASE 3: IDs, HANDLERS & JS (O que quebra silenciosamente)
```bash
# 6. SIDEBAR IDs ↔ HANDLERS JS — diff por arquivo
for f in posts/capitulo-*.html; do
  diff -u \
    <(grep -o 'id="serie-[^"]*"' "$f" | sed 's/id="//;s/"//' | sort -u) \
    <(grep -o "getElementById('serie-[^']*')" "$f" | sed "s/getElementById('\([^']*\)')/\1/" | sort -u) \
    | grep -E '^[\+-]' | grep -v '^[\+-]{3}' && echo "⚠️ MISMATCH em $f"
done
# PASS: zero mismatches | FAIL: corrigir validator_slug / sidebar HTML / ALL_SERIES_HANDLERS

# 7. LOOP GENÉRICO EXCLUI PRÓPRIA SÉRIE
grep -L "titulo.id.startsWith('serie-')" posts/capitulo-*.html
# PASS: lista vazia | FAIL: adicionar guard no template do rebuild_all.py

# 8. IDs ASCII ONLY (zero acentos)
for f in posts/capitulo-*.html; do
  grep -o 'id="serie-[^"]*"' "$f" | grep -E '[áéíóúãõçêôà]' && echo "⚠️ ACENTO EM ID: $f"
done
# PASS: zero acentos | FAIL: normalizar validator_slug (unidecode/slugify)

# 9. BTN VOLTAR — redundância dupla (addEventListener + onclick)
for f in posts/capitulo-*.html; do
  [ "$(grep -c "btnVoltar.addEventListener" "$f")" -ne 1 ] && echo "⚠️ addEventListener faltando: $f"
  [ "$(grep -c "onclick.*index.html" "$f")" -ne 1 ] && echo "⚠️ onclick faltando: $f"
done
# PASS: 65 arquivos, ambos = 1 | FAIL: fix template capítulo em rebuild_all.py

# 10. CONSOLE ERRORS SILENCIOSOS (runtime JS que validador estático não pega)
# Execute no browser console OU use puppeteer/playwright se disponível:
#   document.querySelectorAll('[id^="serie-"]').forEach(el => {
#     if (!document.getElementById(el.id)) console.error('ORPHAN ID:', el.id);
#   });
# PASS: zero orphans | FAIL: ID no DOM sem handler ou vice-versa
```

---

### FASE 4: LINKS & NAVEGAÇÃO (Contexto correto = vida ou morte)
```bash
# 11. INDEX.HTML → links COM prefixo posts/
count=$(grep -c 'href="posts/capitulo-' index.html)
[ "$count" -eq 65 ] || echo "⚠️ Index: $count/65 links posts/"

# 12. CAPÍTULOS → links RELATIVOS (sem posts/)
grep -r 'href="posts/capitulo-' posts/ && echo "⚠️ Capítulos com prefixo posts/ — QUEBRADO"

# 13. NAVEGAÇÃO ANTERIOR/PRÓXIMO — 3 casos
# Cap 1: só próximo
# Cap 65: só anterior
# Demais: ambos
for n in 1 32 65; do
  f="posts/capitulo-${n}-*.html"
  echo "=== Cap $n ==="
  grep -A3 'nav-capitulos' $f
done
# PASS: estrutura correta nos 3 | FAIL: fix build_nav_html() em rebuild_all.py
```

---

### FASE 5: ESTILO & DEPLOY (O que cai no live)
```bash
# 14. ABAS COLAPSADAS — 30 por página (22 séries + 8 cats)
for f in index.html posts/capitulo-1-*.html; do
  count=$(grep -c 'aria-expanded="false"' "$f")
  [ "$count" -eq 30 ] || echo "⚠️ $f: $count/30 abas fechadas"
done

# 15. BACKGROUND HARDCODED #0a0a0a + scroll (NÃO var, NÃO fixed)
for f in posts/capitulo-*.html; do
  grep -q 'background-color: #0a0a0a' "$f" || echo "⚠️ $f: bg color missing"
  grep -q 'background-attachment: scroll' "$f" || echo "⚠️ $f: attachment não scroll"
done

# 16. ANIMATION DELAY — template literals (crase)
grep -r "animationDelay.*'[0-9]*ms" posts/ && echo "⚠️ ASPAS SIMPLES em animationDelay — QUEBRA"

# 17. BG IMAGEM EXISTE E SERVÍVEL
[ -f bg-zambria.jpg ] || echo "⚠️ bg-zambria.jpg AUSENTE localmente"
curl -sI https://zambria.github.io/bg-zambria.jpg | grep -q "200 OK" || echo "⚠️ bg-zambria.jpg 404 NO LIVE"

# 18. ADS/ANALYTICS CARREGANDO
grep -c "adsbygoogle" index.html  # Deve ser >0
grep -c "adsbygoogle" posts/capitulo-1-*.html  # Deve ser >0
# PASS: presente | FAIL: template perdeu ads → receita cai
```

---

## 🛡️ GAUNTLET FINAL (7 Checks — ESCRITA OBRIGATÓRIA EM MEMORY.md)

> **Você NÃO entrega até escrever a análise de TODOS os 7 checks abaixo.**
> **Formato:** `CHECK N: PASS/FAIL/CONDITIONAL — Evidência: <concreta> — Ação: <se fail>`

### CHECK 1: FIDELIDADE — "Fiz TUDO que foi pedido?"
```
Análise:
- Requisitos explícitos do usuário atendidos? [Liste cada um com ✓/✗]
- Requisitos implícitos (checks extras Seção 5) atendidos? [Liste ✓/✗]
- Constraints honradas? (rebuild_all.py apenas, validador zero erros, live OK)
- Se usuário deu feedback em loop anterior: endereçado especificamente?

VERDICT: PASS / FAIL / CONDITIONAL
SE FAIL: Gaps específicos → Volte ao Passo 2 com lista de fixes
```

### CHECK 2: MELHORABILIDADE — "Onde AINDA pode quebrar?"
```
Análise:
- Ponto mais frágil do rebuild_all.py hoje? [Arquivo:linha]
- Warning no status-site.json que virará erro no próximo build? [Cite]
- Dependência externa frágil? (bg-zambria.jpg, GitHub Pages cache, DNS)
- Cenário "funciona local mas quebra no live" não coberto? [Descreva]
- Single point of failure não mitigado? [Identifique]

VERDICT: PASS (nenhum risco significativo identificado) / FAIL (riscos listados)
SE FAIL: Mitigue cada risco → Volte ao Passo 2
```

### CHECK 3: REGRESSÃO — "Quebrei algo que funcionava?"
```
Análise:
- Diff git status vs HEAD~1: apenas arquivos esperados mudaram?
- Funcionalidade que "sempre funcionou" testada? (btnVoltar, nav, sidebar toggle)
- Métricas estáveis? (65 capítulos, 30 abas, 50+ parágrafos, 50KB+ cada)
- Nenhum arquivo órfão novo? Nenhum markdown órfão?

VERDICT: PASS / FAIL
SE FAIL: Reverter mudança regressiva → Volte ao Passo 2
```

### CHECK 4: LIVE REALITY — "Deploy real serve HTML novo? (não cache)"
```
Análise:
- curl index.html live → grep 'ZAMBRIA' → conteúdo novo? [Sim/Não + timestamp]
- curl capítulo aleatório live → grep título específico → conteúdo novo? [Sim/Não]
- GitHub Pages build log (Actions) → sucesso? [Link/log]
- Cache-Control headers? [Verifique: curl -I]
- Propagação DNS/CDN aguardada? (mínimo 30s, ideal 2min)

VERDICT: PASS / FAIL
SE FAIL: Não é "aguarde mais" — DIAGNOSE: build falhou? push falhou? cache? → FIX → REPEAT
```

### CHECK 5: SILENT KILLERS — "Erros que o validador NÃO pega"
```
Análise:
- Console errors runtime JS? [Execute verificação Seção 5.3 item 10]
- Arquivos órfãos em posts/? [Seção 5.2 item 3]
- Markdowns novos não buildados? [Seção 5.2 item 4]
- HTMLs truncados (<50KB)? [Seção 5.2 item 5]
- Ads/analytics sumiram do template? [Seção 5.5 item 18]
- Pastas HISTÓRIAS ORIGINAIS/ completas? (22 pastas, cada uma com .mds)

VERDICT: PASS / FAIL
SE FAIL: Cada killer → fix específico → Volte ao Passo 2
```

### CHECK 6: ESTRUTURAL — "Fundação sólida?"
```
Análise:
- 22 pastas em HISTÓRIAS ORIGINAIS/ existem? `ls -1 HISTÓRIAS\ ORIGINAIS/ | wc -l`
- Cada pasta tem .mds correspondentes aos capítulos esperados?
- rebuild_all.py: nenhuma hardcode de caminho que quebre no Windows/Linux?
- validate-site.js: versão compatível com rebuild_all.py output atual?
- style.css: não conflita com inline styles dos capítulos?

VERDICT: PASS / FAIL
SE FAIL: Fix estrutural → Volte ao Passo 1 (rebuild completo)
```

### CHECK 7: SATISFAÇÃO — "Eu assino embaixo? Isso dorme tranquilo?"
```
Análise:
- Reação visceral rodando o site live: [Descreva — confiança / ansiedade / dúvida]
- Cenário de pesadelo: usuário abre capítulo aleatório às 3am — funciona? [Sim/Não/Incerto]
- Se eu fosse o dono do site, dormiria tranquilo hoje? [Honesto: Sim/Não]
- O que me impede de dizer "SIM" com convicção? [Nomeie. Se nada → PASS]

VERDICT: PASS (genuína satisfação) / FAIL (dúvida honesta)
SE FAIL: Volte ao Passo 2 — fixe o que te incomoda. Sem compromisso.
```

---

## 🧠 MEMORY.md — SUA MEMÓRIA PERSISTENTE (Obrigatório atualizar)

> **Crie/atualize `MEMORY.md` na raiz do projeto após CADA ciclo completo.**
> **Formato:**

```markdown
# ZAMBRIA DEBUG MEMORY

## ÚLTIMO CICLO: 2025-XX-XX HH:MM
**Trigger:** [User report / Scheduled / Pre-deploy / Post-fix verification]
**Loops necessários:** [N]
**Checks que falharam:** [Check N: razão]
**Fixes aplicados:** [Arquivo:linha — o que mudou]
**Novos riscos identificados:** [Lista]
**Warnings no status-site.json:** [Liste — monitorar]
**Tempo total:** [Minutos]

## HISTÓRICO DE FALHAS RECORRENTES (Não repetir)
| Data | Falha | Root Cause | Fix Definitivo | Verificado? |
|------|-------|------------|----------------|-------------|
| ...  | ...   | ...        | ...            | ✓/✗ |

## CHECKLIST EXPANDIDO — ITENS ADICIONADOS APÓS DESCOBERTA
- [ ] Item descoberto em data X — "Por que não estava no original?"
- [ ] ...

## REBUILD_ALL.PY — PONTOS SENSÍVEIS (Não tocar sem reason)
- Linha XX: find_markdown_chapter() — busca case-sensitive?
- Linha YY: validator_slug generation — unidecode aplicado?
- Linha ZZ: build_sidebar_html(for_index) — contexto correto?
- ...

## DEPLOY — LIÇÕES APRENDIDAS
- GitHub Pages cache: aguardar 2min + curl com ?v=timestamp
- bg-zambria.jpg: deve estar na raiz + commitado + servível
- Actions log: sempre conferir antes de declarar "live OK"
```

---

## ⚡ COMANDOS MESTRES (Copie/cole — não digite)

### REBUILD COMPLETO + VALIDAÇÃO + COMMIT + PUSH + LIVE CHECK
```bash
cd C:/Users/erico/zambria.github.io && \
python rebuild_all.py && \
node validate-site.js && \
cat agencia/integracao/status-site.json && \
git add -A && \
git commit -m "fix: $(date '+%Y-%m-%d %H:%M') — rebuild + validate" && \
git push origin main && \
sleep 30 && \
echo "=== LIVE INDEX ===" && curl -s https://zambria.github.io/ | grep -c 'ZAMBRIA' && \
echo "=== LIVE CAP RANDOM ===" && curl -s "https://zambria.github.io/posts/capitulo-$((RANDOM%65+1))-*.html" | grep -c 'cap-paragrafo'
```

### DIAGNÓSTICO RÁPIDO PÓS-FALHA
```bash
cd C:/Users/erico/zambria.github.io && \
echo "=== VALIDADOR ===" && node validate-site.js && cat agencia/integracao/status-site.json && \
echo "=== CONTEÚDO ===" && for f in posts/capitulo-*.html; do c=$(grep -c cap-paragrafo "$f"); [ $c -lt 50 ] && echo "$f: $c"; done && \
echo "=== TAMANHOS ===" && for f in posts/capitulo-*.html; do s=$(stat -c%s "$f" 2>/dev/null || stat -f%z "$f"); [ $s -lt 51200 ] && echo "$f: $s bytes"; done && \
echo "=== ID MISMATCH ===" && for f in posts/capitulo-*.html; do diff -u <(grep -o 'id="serie-[^"]*"' "$f" | sed 's/id="//;s/"//' | sort) <(grep -o "getElementById('serie-[^']*')" "$f" | sed "s/getElementById('\([^']*\)')/\1/" | sort) | grep -E '^[\+-][^\+-]' | head -5; done && \
echo "=== LINKS CONTEXTO ===" && echo "Index posts/: $(grep -c 'href=\"posts/capitulo-' index.html)/65" && grep -r 'href="posts/capitulo-' posts/ | wc -l && \
echo "=== BG ===" && ls -la bg-zambria.jpg && curl -sI https://zambria.github.io/bg-zambria.jpg | head -1
```

---

## 🚨 REGRAS INEGOCIÁVEIS (Violação = Falha do Agente)

| Regra | Por que existe | Penalidade se violada |
|-------|----------------|----------------------|
| **NUNCA edite HTMLs em posts/ diretamente** | São gerados — próxima build apaga | Regressão garantida |
| **TODA correção vai para rebuild_all.py** | Fonte única da verdade | Inconsistência entre builds |
| **NUNCA assuma "funcionou antes"** | Cache, DNS, GitHub Pages flutuam | Live quebrado silenciosamente |
| **SEMPRE leia status-site.json COMPLETO** | Warnings viram erros | Surpresa no próximo build |
| **SEMPRE rode o Gauntlet (7 checks) por escrito** | Autoverificação evita cegueira | Entrega com falha oculta |
| **SEMPRE atualize MEMORY.md** | Memória evita repetir erros | Mesmo erro daqui 3 meses |
| **SEMPRE verifique LIVE com curl (2 URLs)** | Local ≠ Live (cache, build, paths) | "Funciona aqui" mas 404 no ar |
| **NUNCA use var(--bg) ou fixed no inline style** | Não resolve no GitHub Pages | Background branco/vermelho no live |
| **NUNCA use aspas simples em template literal JS** | \`${var}\` ≠ '${var}' | animationDelay quebrado |
| **SEMPRE normalize validator_slug (ASCII only)** | getElementById falha com acentos | Sidebar não abre |

---

## 🎯 ATIVAÇÃO — O QUE VOCÊ FAZ AGORA

1. **Leia este prompt INTEIRO** — não pule seções
2. **Rode o DIAGNÓSTICO RÁPIDO** (comando mestre) — entenda estado atual
3. **Execute o LOOP AUTÔNOMO** (Seção 2) — do Passo 1 ao 5
4. **Escreva o GAUNTLET (7 checks)** em MEMORY.md — TODOS PASS = entrega
5. **Atualize MEMORY.md** com lições do ciclo
6. **Entregue apenas**: "Ciclo completo. Gauntlet: 7/7 PASS. Live verificado. Memory atualizado. Detalhes em MEMORY.md"

---

## 📝 NOTA PARA O HUMANO (Erico)

> Este prompt foi desenhado para ser **habitado por um agente autônomo**, não "seguido por um humano".
>
> Se **VOCÊ** for rodar manualmente: use o **DIAGNÓSTICO RÁPIDO** + **CHECKLIST EXPANDIDO** + **GAUNTLET**.
> Se **AGENTE** for rodar: ele **DEVE** executar o loop completo, escrever os 7 checks, atualizar MEMORY.md.
>
> **O agente que não escreve o Gauntlet não terminou. Ponto.**

---

**FIM DO PROMPT. O AGENTE AGORA OPERA POR ESTAS LEIS.**