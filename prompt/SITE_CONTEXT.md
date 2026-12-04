# ZAMBRIA SITE CONTEXT — Estado Atual Extraído Automaticamente
**Versão: 1.0 | Atualizado a cada ciclo pelo Publisher/Researcher/Writer**
**NÃO EDITE MANUALMENTE — Este arquivo é gerado/atualizado pelos agentes via comandos mestres.**

---

## ⚡ COMO USAR (Agentes)

> **No INÍCIO de cada ciclo, RODE O COMANDO DE ATUALIZAÇÃO ABAIXO.**
> Isso regenera este arquivo com o estado REAL do site agora.
> Depois LEIA este arquivo completo antes de tomar qualquer decisão.

---

## 🔄 COMANDO DE ATUALIZAÇÃO (Copie/Cole — Rode no Início de Cada Ciclo)

```bash
cd C:/Users/erico/zambria.github.io && \
echo "# ZAMBRIA SITE CONTEXT — Atualizado em $(date '+%Y-%m-%d %H:%M:%S')" > SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 1. SERIES_CONFIG (Extraído de rebuild_all.py)" >> SITE_CONTEXT.md && \
python3 -c "
import re, json, sys
with open('rebuild_all.py', 'r', encoding='utf-8') as f:
    content = f.read()
# Extrair SERIES_CONFIG dict
start = content.find('SERIES_CONFIG = {')
if start != -1:
    brace_count = 0
    end = start
    for i, ch in enumerate(content[start:], start):
        if ch == '{': brace_count += 1
        elif ch == '}': brace_count -= 1
        if brace_count == 0:
            end = i + 1
            break
    config_str = content[start:end]
    # Simplificar para exibição
    lines = config_str.split('\n')
    for line in lines[:80]:
        print(line)
    if len(lines) > 80:
        print(f'... ({len(lines)} linhas total)')
" >> SITE_CONTEXT.md 2>&1 && \
echo "" >> SITE_CONTEXT.md && \
echo "## 2. VALIDADOR — Regras Críticas (Extraído de validate-site.js)" >> SITE_CONTEXT.md && \
python3 -c "
with open('validate-site.js', 'r', encoding='utf-8') as f:
    content = f.read()
# Extrair checks principais
import re
checks = re.findall(r'addError\([^)]+\)|addWarn\([^)]+\)', content)
for c in checks[:30]:
    print(f'- {c.strip()}')
if len(checks) > 30:
    print(f'... ({len(checks)} checks total)')
" >> SITE_CONTEXT.md 2>&1 && \
echo "" >> SITE_CONTEXT.md && \
echo "## 3. STATUS SITE ATUAL (status-site.json)" >> SITE_CONTEXT.md && \
cat agencia/integracao/status-site.json >> SITE_CONTEXT.md 2>/dev/null || echo "ARQUIVO NÃO ENCONTRADO" >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 4. HISTÓRIAS ORIGINAIS — Pastas e Contagem de .mds" >> SITE_CONTEXT.md && \
for d in "HISTÓRIAS ORIGINAIS/"*/; do \
  count=$(ls "$d"/*.md 2>/dev/null | wc -l); \
  echo "- $(basename \"$d\"): $count arquivos .md"; \
done >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 5. POSTS GERADOS — Contagem e Tamanhos" >> SITE_CONTEXT.md && \
echo "- Total capítulos em posts/: $(ls posts/capitulo-*.html 2>/dev/null | wc -l)" >> SITE_CONTEXT.md && \
for f in posts/capitulo-*.html; do \
  s=$(stat -c%s "$f" 2>/dev/null || stat -f%z "$f"); \
  c=$(grep -c 'cap-paragrafo' "$f" 2>/dev/null || echo 0); \
  echo "  - $(basename \"$f\"): ${s} bytes, ${c} parágrafos"; \
done >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 6. SUGESTÕES DE TEMA — Relatórios por Categoria" >> SITE_CONTEXT.md && \
for d in "SUGESTÕES DE TEMA/"*/; do \
  count=$(ls "$d"/*.md 2>/dev/null | wc -l); \
  echo "- $(basename \"$d\"): $count relatórios"; \
done >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 7. LISTAS DE CONTROLE (agencia/axxa/listas/)" >> SITE_CONTEXT.md && \
for f in agencia/axxa/listas/*.json; do \
  echo "### $(basename \"$f\")"; \
  cat "$f" 2>/dev/null | python3 -m json.tool 2>/dev/null || cat "$f" 2>/dev/null; \
  echo ""; \
done >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 8. CAIXA DE MENSAGENS — Estado das Filas" >> SITE_CONTEXT.md && \
echo "### entrada/ (prontos para publicar)" >> SITE_CONTEXT.md && \
ls -la caixa-de-mensagens/entrada/ 2>/dev/null >> SITE_CONTEXT.md || echo "vazia ou inexistente" >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "### saida/ (respostas do publicador)" >> SITE_CONTEXT.md && \
ls -la caixa-de-mensagens/saida/ 2>/dev/null >> SITE_CONTEXT.md || echo "vazia ou inexistente" >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "### rejeitados/" >> SITE_CONTEXT.md && \
ls -la caixa-de-mensagens/rejeitados/ 2>/dev/null >> SITE_CONTEXT.md || echo "vazia ou inexistente" >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "### arquivo/" >> SITE_CONTEXT.md && \
ls -la caixa-de-mensagens/arquivo/ 2>/dev/null >> SITE_CONTEXT.md || echo "vazia ou inexistente" >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 9. BG IMAGEM — Estado" >> SITE_CONTEXT.md && \
ls -la bg-zambria.jpg >> SITE_CONTEXT.md && \
curl -sI https://zambria.github.io/bg-zambria.jpg 2>/dev/null | head -1 >> SITE_CONTEXT.md && \
echo "" >> SITE_CONTEXT.md && \
echo "## 10. GIT STATUS — Últimos Commits" >> SITE_CONTEXT.md && \
git log --oneline -5 >> SITE_CONTEXT.md 2>/dev/null && \
echo "" >> SITE_CONTEXT.md && \
echo "---" >> SITE_CONTEXT.md && \
echo "*Fim do contexto. Agente: leia COMPLETO antes de decidir.*" >> SITE_CONTEXT.md && \
echo "SITE_CONTEXT.md atualizado com sucesso."
```

---

## 📋 ESTRUTURA DO ARQUIVO GERADO (O Que Você Vai Encontrar Após Rodar)

```
# ZAMBRIA SITE CONTEXT — Atualizado em 2025-XX-XX HH:MM:SS

## 1. SERIES_CONFIG (Extraído de rebuild_all.py)
SERIES_CONFIG = {
    "operacao-prato": {
        "title": "Operação Prato",
        "validator_slug": "operacao-prato",
        "folder": "operacao-prato",
        "chapters": 6,
        ...
    },
    "hora-oficial": {
        "validator_slug": "a-hora-oficial",  # ← DIFERENTE DA KEY!
        ...
    },
    ...
}

## 2. VALIDADOR — Regras Críticas
- addError("index.html", "Não termina com </html>")
- addError("index.html", "animationDelay sem crase: ...")
- addError("posts/...", "ID não existe no DOM: serie-xyz")
- addWarn("posts/...", "Background usa var(--bg) em vez de #0a0a0a")
...

## 3. STATUS SITE ATUAL
{
  "status": "SAUDAVEL",
  "erros": 0,
  "warnings": 0,
  "timestamp": "2025-XX-XXTHH:MM:SS"
}

## 4. HISTÓRIAS ORIGINAIS — Pastas e .mds
- hora-oficial: 1
- operacao-prato: 3
- sinal-wow: 2
- varginha-1996: 1
- mapinguari: 1
- a-biblioteca-dos-nomes-apagados: 1
- o-silencio-de-blackwood: 1
- o-algoritmo-da-memoria: 1
- a-ultima-estacao: 1
- o-homem-que-sonhava-numeros: 1
- colares-prato: 1
- a-luz-que-chama-pelo-nome: 1
- o-cartorio-dos-vivos: 1
- continentes-perdidos: 1
- civilizacao-amazonica-pre-colombiana: 1
- arquivo-inga: 1
- evento-tunguska-1908: 1
- luzes-hessdalen: 1
- projeto-blue-book-eua: 1
Total: 21 pastas, ~20 arquivos .md

## 5. POSTS GERADOS
- Total capítulos em posts/: 65
- capitulo-1-varginha-1996.html: 124567 bytes, 87 parágrafos
- capitulo-2-operacao-prato.html: 118934 bytes, 82 parágrafos
...

## 6. SUGESTÕES DE TEMA
- UFOLOGIA: 3 relatórios
- SOBRENATURAL: 1
- FENOMENOS-INEXPLICAVEIS: 2
- CRIPTOZOOLOGIA: 1
- ARQUEOLOGIA-ANTIGA: 1
- ARTE-ANTIGA-ANOMALA: 0
- CONSPIRACOES: 1

## 7. LISTAS DE CONTROLE
### temas-ja-pesquisados.json
[{"tema": "operacao-prato-colares", "status": "concluido", ...}]

### temas-potenciais.json
[{"tema": "arquivos-pentagono-uap-2023", "pontuacao": 87, "status": "pendente", ...}]

### series-em-desenvolvimento.json
[{"serie": "operacao-prato", "capitulos_publicados": 3, "status": "ativa", ...}]

## 8. CAIXA DE MENSAGENS
### entrada/ (prontos para publicar)
- 20251129_0300_publicacao_operacao-prato-cap4.md

### saida/
- 20251129_0315_publicador_escritor_operacao-prato-cap4.md

### rejeitados/
- 20251128_1400_REJEITADO_capitulo-invalido.md

### arquivo/
- 20251128_... (histórico)

## 9. BG IMAGEM
- bg-zambria.jpg: 1778150 bytes
- Live: HTTP/2 200 OK

## 10. GIT STATUS
a1b2c3d deploy: 2025-11-29 03:15 — operacao-prato cap 3
e4f5g6h feat: novo capitulo sinal-wow cap 2
...
```

---

## 🎯 REGRAS DE USO PARA OS AGENTES

| Agente | Quando Atualiza | O Que Lê Obrigatoriamente |
|--------|-----------------|---------------------------|
| **Researcher** | Início do ciclo | Seções 1, 4, 6, 7 (SERIES_CONFIG, pastas .mds, sugestões, listas) |
| **Writer** | Início do ciclo | Seções 1, 4, 7 (SERIES_CONFIG, validator_slugs exatos, séries ativas) |
| **Publisher** | Início do ciclo + pós-deploy | **TODAS** (estado completo antes e depois) |
| **Debug** | Sob demanda | Seções 2, 3, 5, 9 (validador, status, posts, bg) |

---

## ⚠️ DIFERENÇAS CRÍTICAS QUE O CONTEXTO REVELA (E Que Quebram Se Ignoradas)

| Key no SERIES_CONFIG | validator_slug (O Validador Espera) | Folder em HISTÓRIAS ORIGINAIS |
|----------------------|-------------------------------------|------------------------------|
| `hora-oficial` | `a-hora-oficial` | `hora-oficial` |
| `colares-prato` | `colares-1977` | `colares-prato` |
| `sinal-wow` | `6equj5` | `sinal-wow` |
| `luzes-hessdalen` | `luzes-de-hessdalen` | `luzes-hessdalen` |

**continentes-perdidos** tem `chapter_titles` FIXOS para caps 1, 2, 3 — **NÃO INVENTE TÍTULOS**.

---

## 🚀 AUTOMAÇÃO SUGERIDA (Para Não Esquecer)

Adicione no início de **CADA prompt de agente** (já incluí nos 3 prompts):

> **PRIMEIRA AÇÃO OBRIGATÓRIA:** Rode o COMANDO DE ATUALIZAÇÃO acima → Leia SITE_CONTEXT.md COMPLETO → Só então decida/aja.

---

## 📝 NOTA PARA O HUMANO (Erico)

> Este arquivo **não existe ainda** — ele é **gerado na hora** pelo comando de atualização.
> 
> **Para testar agora:** copie o COMANDO DE ATUALIZAÇÃO, cole no terminal, rode. Vai criar `SITE_CONTEXT.md` na raiz do site com o estado REAL atual.
> 
> Depois, qualquer agente que rodar o comando no início do ciclo terá a verdade absoluta do site — não documentação velha, não memória falha, **a realidade dos arquivos agora**.
>
> **É assim que o agente "sabe" o site: lendo a realidade a cada ciclo.**

---

**FIM. Este arquivo é a ponte entre "prompts que descrevem" e "agente que conhece".**