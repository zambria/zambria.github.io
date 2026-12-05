#!/usr/bin/env python3
"""Gerador do SITE_CONTEXT v2.0 — snapshot de estado do site Zambria.

Uso (a partir da raiz do repositório):
    python3 scripts/atualizar-site-context.py

Saída: SITE_CONTEXT.md na raiz do repositório (o snapshot gerado).
Este script NÃO edita prompt/SITE_CONTEXT.md — esse arquivo é a
especificação v2.0 (o que cada seção contém) e só muda por commit
de revisão do design.

Dono único: Publisher (AGENT_CRON_PUBLISHER_DEPLOYER). Researcher e
Writer apenas LEEM o snapshot; nunca o escrevem.

Regras duras (v2.0):
- Saúde vem SOMENTE de .validate-last-status (rastreado no repo).
  PROIBIDO: agencia/integracao/status-site.json — nunca foi rastreado
  (.gitignore lista agencia/) e nunca deve ser lido como fonte.
- Listas JSON são resumidas em CONTAGENS por status. NUNCA despejar
  o conteúdo das listas (foi isso que inflou o snapshot v1.0 para
  736 KB, publicado via Pages).
- Contagens são lidas a cada execução (SERIES_CONFIG, posts/,
  index.html). Nenhum número é congelado no script.
- .md contados recursivamente, incluindo os avulsos na raiz de
  HISTÓRIAS ORIGINAIS/ (o `ls "$d"/*.md` do v1.0 os perdia).
- Checks do validador lidos por completo, sem truncar em 30.
- Falha numa seção NÃO aborta o resto: a seção recebe o marcador
  "SECTION FAILED" com o motivo, e o script sai com código 1.
- Somente caminhos relativos, derivados de __file__. Nenhum
  caminho absoluto (nenhum caminho Windows fixo).
- Nunca inventar "Warnings: 0": .validate-last-status só traz
  status + timestamp; se um campo não existe, ele é omitido.
"""

from __future__ import annotations

import ast
import json
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "SITE_CONTEXT.md"

LISTAS = [
    "agencia/axxa/listas/series-em-desenvolvimento.json",
    "agencia/axxa/listas/temas-ja-pesquisados.json",
    "agencia/axxa/listas/temas-potenciais.json",
]

FAILED_MARKER = "⚠️ SECTION FAILED"


def _head_sha() -> str:
    """HEAD atual via git; falha vira texto, nunca exceção."""
    try:
        r = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        )
        return r.stdout.strip() if r.returncode == 0 else "HEAD desconhecido (git indisponível)"
    except Exception as exc:  # noqa: BLE001 - qualquer falha vira texto
        return f"HEAD desconhecido ({exc})"


def _section(title: str, fn) -> list[str]:
    """Roda uma seção; qualquer exceção vira marcador, não aborta."""
    lines = [f"## {title}", ""]
    try:
        lines.extend(fn())
    except Exception as exc:  # noqa: BLE001 - falha isolada por seção
        lines.append(f"{FAILED_MARKER} — {title}: {exc}")
        lines.append("Os demais números deste snapshot continuam válidos; "
                     "esta seção deve ser investigada, não ignorada.")
    lines.append("")
    return lines


def _sec_saude() -> list[str]:
    """Saúde a partir do rastreado .validate-last-status (modo degradado se falhar)."""
    path = ROOT / ".validate-last-status"
    if not path.exists():
        return [
            "status: DEGRADED — .validate-last-status ausente; saúde desconhecida.",
            "Nenhuma outra fonte de saúde é consultada (status-site.json é proibido).",
        ]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - JSON inválido = degradado, não crash
        return [
            f"status: DEGRADED — .validate-last-status inválido ({exc}); saúde desconhecida.",
            "Nenhuma outra fonte de saúde é consultada (status-site.json é proibido).",
        ]
    lines = [f"status: {data.get('status', 'DESCONHECIDO')}"]
    if "timestamp" in data:
        lines.append(f"timestamp: {data['timestamp']}")
    if "erros" in data:
        lines.append(f"erros: {data['erros']}")
    if "warnings" in data:
        lines.append(f"warnings: {data['warnings']}")
    return lines


def _parse_series_config() -> dict:
    """Extrai SERIES_CONFIG de rebuild_all.py (dict literal, sem executar o arquivo)."""
    content = (ROOT / "rebuild_all.py").read_text(encoding="utf-8")
    start = content.find("SERIES_CONFIG = {")
    if start == -1:
        raise ValueError("SERIES_CONFIG não encontrado em rebuild_all.py")
    depth = 0
    end = None
    for i, ch in enumerate(content[start:], start):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    if end is None:
        raise ValueError("SERIES_CONFIG com chaves desbalanceadas em rebuild_all.py")
    return ast.literal_eval(content[start + len("SERIES_CONFIG = "):end])


def _sec_series() -> list[str]:
    cfg = _parse_series_config()
    total_caps = sum(
        v.get("chapters", 0) for v in cfg.values() if isinstance(v, dict)
    )
    categorias = sorted({v.get("category", "?") for v in cfg.values() if isinstance(v, dict)})
    mismatches = [
        (k, v["validator_slug"]) for k, v in cfg.items()
        if isinstance(v, dict) and v.get("validator_slug") and v["validator_slug"] != k
    ]
    lines = [
        f"séries: {len(cfg)}",
        f"capítulos (soma de chapters no SERIES_CONFIG): {total_caps}",
        f"categorias: {len(categorias)} — {', '.join(categorias)}",
        f"key ≠ validator_slug: {len(mismatches)}",
    ]
    for key, slug in mismatches:
        lines.append(f"  - `{key}` → validator_slug `{slug}`")
    return lines


def _sec_validador() -> list[str]:
    """Todos os checks addError/addWarn de validate-site.js (sem truncar)."""
    lines = []
    counts = Counter()
    for raw in (ROOT / "validate-site.js").read_text(encoding="utf-8").splitlines():
        stripped = raw.strip()
        if "function addError" in stripped or "function addWarn" in stripped:
            continue  # definição da função, não um check
        for kind in ("addError", "addWarn"):
            if f"{kind}(" in stripped:
                counts[kind] += 1
                lines.append(f"- {kind}: {stripped[:160]}")
    total = sum(counts.values())
    return [
        f"checks: {total} ({counts['addError']} addError + {counts['addWarn']} addWarn)",
        "",
    ] + lines


def _sec_historias() -> list[str]:
    base = ROOT / "HISTÓRIAS ORIGINAIS"
    loose = list(base.glob("*.md"))
    folders = sorted(d for d in base.iterdir() if d.is_dir())
    direct = sum(len(list(d.glob("*.md"))) for d in folders)
    total = len(list(base.rglob("*.md")))
    lines = [
        f"pastas: {len(folders)}",
        f".md avulsos na raiz: {len(loose)}",
        f".md diretos nas pastas: {direct}",
        f".md total (recursivo): {total}",
    ]
    nested = total - direct - len(loose)
    if nested:
        lines.append(f".md em subpastas: {nested}")
    lines.append("")
    for d in folders:
        lines.append(f"- {d.name}: {len(list(d.glob('*.md')))} .md")
    return lines


def _sec_posts() -> list[str]:
    posts = sorted((ROOT / "posts").glob("capitulo-*.html"))
    sizes = [p.stat().st_size for p in posts]
    index_text = (ROOT / "index.html").read_text(encoding="utf-8")
    links = {part.split('"')[0] for part in index_text.split("posts/capitulo-")[1:]}
    lines = [
        f"posts/: {len(posts)} capítulos HTML",
        f"tamanho total: {sum(sizes)} bytes",
    ]
    if sizes:
        lines.append(f"menor: {min(sizes)} bytes | maior: {max(sizes)} bytes")
    lines.append(f"links de capítulos em index.html: {len(links)}")
    if len(links) != len(posts):
        lines.append("ATENÇÃO: index.html e posts/ divergem em contagem — verificar rebuild.")
    return lines


def _sec_sugestoes() -> list[str]:
    base = ROOT / "SUGESTÕES DE TEMA"
    cats = sorted(d for d in base.iterdir() if d.is_dir())
    total = 0
    lines = []
    for d in cats:
        n = len(list(d.glob("*.md")))
        total += n
        lines.append(f"- {d.name}: {n} relatórios")
    return [f"categorias: {len(cats)} | relatórios .md: {total}", ""] + lines


def _summarize_lista(path: Path) -> list[str]:
    """Resume UM arquivo de lista em contagens por status — nunca despeja itens."""
    data = json.loads(path.read_text(encoding="utf-8"))
    lines = []
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list):
                counts = Counter(
                    item.get("status", "<sem status>") if isinstance(item, dict)
                    else "<item sem status>"
                    for item in value
                )
                breakdown = ", ".join(f"{s}: {n}" for s, n in sorted(counts.items()))
                lines.append(f"- {key}: {len(value)} itens ({breakdown})")
            elif isinstance(value, dict):
                lines.append(f"- {key}: dicionário com {len(value)} chaves "
                             "(entradas avulsas, conteúdo não despejado)")
            else:
                lines.append(f"- {key}: {value}")
    elif isinstance(data, list):
        counts = Counter(
            item.get("status", "<sem status>") if isinstance(item, dict)
            else "<item sem status>"
            for item in data
        )
        breakdown = ", ".join(f"{s}: {n}" for s, n in sorted(counts.items()))
        lines.append(f"- lista: {len(data)} itens ({breakdown})")
    else:
        lines.append(f"- valor escalar: {data!r}")
    return lines


def _sec_listas() -> list[str]:
    lines = ["Contagens por status. O conteúdo dos itens NÃO é despejado neste arquivo."]
    for rel in LISTAS:
        path = ROOT / rel
        lines.append("")
        lines.append(f"### {rel}")
        if not path.exists():
            lines.append(f"{FAILED_MARKER} — arquivo ausente: {rel}")
            continue
        try:
            lines.extend(_summarize_lista(path))
        except Exception as exc:  # noqa: BLE001 - JSON inválido isola só este arquivo
            lines.append(f"{FAILED_MARKER} — {rel}: {exc}")
    return lines


def _sec_caixa() -> list[str]:
    queues = [
        ("entrada/", "handoffs Escritor → Publisher (Publisher cria se inexistente)"),
        ("saida/", "pautas do Researcher aguardando o Escritor"),
        ("saída/", "pautas do Researcher — diretório legado com acento, mesmo sentido de saida/"),
        ("rejeitados/", "itens rejeitados pelo Publisher"),
        ("arquivo/", "histórico de mensagens processadas"),
        ("arquivo-antigo/", "histórico antigo de mensagens"),
        ("prompts/", "backups de prompts (era AXXA), não é fila de trabalho"),
    ]
    lines = []
    for name, label in queues:
        path = ROOT / "caixa-de-mensagens" / name
        if not path.exists():
            lines.append(f"- {name}: inexistente — {label}")
        else:
            n = len([p for p in path.rglob("*") if p.is_file()])
            lines.append(f"- {name}: {n} arquivos — {label}")
    return lines


def _sec_bg() -> list[str]:
    path = ROOT / "bg-zambria.jpg"
    if not path.exists():
        return ["bg-zambria.jpg: AUSENTE no repo"]
    return [f"bg-zambria.jpg: {path.stat().st_size} bytes (checar live é tarefa do Publisher)"]


def _sec_git() -> list[str]:
    r = subprocess.run(
        ["git", "log", "--oneline", "-5"],
        cwd=ROOT, capture_output=True, text=True, timeout=15,
    )
    if r.returncode != 0:
        raise RuntimeError(f"git log falhou: {r.stderr.strip() or 'sem stderr'}")
    return r.stdout.strip().splitlines()


def main() -> int:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    head = _head_sha()
    out: list[str] = [
        "# ZAMBRIA SITE CONTEXT — snapshot gerado",
        f"Gerado em: {now} | HEAD: {head}",
        "Gerador: scripts/atualizar-site-context.py (v2.0) | "
        "Dono: Publisher | NÃO EDITE MANUALMENTE — regenere com o script.",
        "",
    ]
    sections = [
        ("1. SAÚDE DO SITE (.validate-last-status)", _sec_saude),
        ("2. SÉRIES (SERIES_CONFIG, lido de rebuild_all.py)", _sec_series),
        ("3. VALIDADOR (checks de validate-site.js, sem truncar)", _sec_validador),
        ("4. HISTÓRIAS ORIGINAIS — .md por pasta + avulsos", _sec_historias),
        ("5. POSTS GERADOS + index.html", _sec_posts),
        ("6. SUGESTÕES DE TEMA", _sec_sugestoes),
        ("7. LISTAS DE CONTROLE (contagens por status, sem dumps)", _sec_listas),
        ("8. CAIXA DE MENSAGENS — filas", _sec_caixa),
        ("9. BG IMAGEM", _sec_bg),
        ("10. GIT — últimos 5 commits", _sec_git),
    ]
    failed = 0
    for title, fn in sections:
        block = _section(title, fn)
        out.extend(block)
        if any(FAILED_MARKER in line for line in block):
            failed += 1
    out.append("---")
    out.append("*Fim do snapshot. Agente: leia antes de decidir; "
               "números acima são o estado desta execução, nunca metas.*")
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"SITE_CONTEXT.md gerado: {len(out)} linhas, "
          f"{OUT.stat().st_size} bytes, {failed} seção(ões) com falha.")
    if failed:
        print(f"ATENÇÃO: {failed} seção(ões) marcada(s) com SECTION FAILED — ver o arquivo.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
