"""Regras do repositório. Cada problema é uma linha '<caminho>: <mensagem>'."""
from __future__ import annotations

import re
from pathlib import Path

from .catalog import COLOR_SIZES, CONTEXTS, SYMBOLIC_SIZES, load_aliases, scan
from .grid import GridError, read_grid
from .palette import load_palette

NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")  # Icon= de apps usa maiúsculas (com.spotify.Client)
ALIAS_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def lint(root: Path) -> list[str]:
    root = Path(root)
    pal = load_palette(root / "palette" / "saudad.toml")
    probs: list[str] = []
    rel = lambda p: str(Path(p).relative_to(root))
    icons = scan(root / "src")
    for icon in icons:
        any_path = next(iter(icon.sizes.values()))
        if not NAME_RE.match(icon.name):
            probs.append(f"{rel(any_path)}: nome inválido '{icon.name}' (use {NAME_RE.pattern})")
        if icon.symbolic and icon.name.endswith("-symbolic"):
            probs.append(f"{rel(any_path)}: a fonte não leva o sufixo -symbolic; o build o acrescenta")
        if icon.context not in CONTEXTS:
            probs.append(f"{rel(any_path)}: contexto desconhecido '{icon.context}'")
        need = SYMBOLIC_SIZES if icon.symbolic else COLOR_SIZES
        for s in need:
            if s not in icon.sizes:
                kind = "simbólico" if icon.symbolic else "colorido"
                probs.append(f"{rel(any_path)}: ícone {kind} '{icon.name}' sem o tamanho {s}")
        for s, path in icon.sizes.items():
            if s not in need:
                probs.append(f"{rel(path)}: tamanho {s} não faz parte da escada")
                continue
            try:
                rows = read_grid(path, s, pal)
            except GridError as e:
                probs.append(f"{rel(path)}:{e.line or ''}:{e.col or ''} {e.args[0].split(': ', 1)[-1]}")
                continue
            if icon.symbolic and set("".join(rows)) - {".", "#"}:
                probs.append(f"{rel(path)}: ícone simbólico só pode usar '#' e '.'")
            if not icon.symbolic:
                probs.extend(f"{rel(path)}:{y}:{x} {m}" for y, x, m in _shadow_problems(rows))

    color_names = {i.name for i in icons if not i.symbolic}
    sym_names = {i.name for i in icons if i.symbolic}
    aliases, sym_aliases = load_aliases(root / "aliases.toml")
    for table, names, label in ((aliases, color_names, "aliases"), (sym_aliases, sym_names, "symbolic")):
        seen: dict[str, str] = {}
        for canon, alts in table.items():
            if not isinstance(alts, list) or not all(isinstance(a, str) for a in alts):
                probs.append(f"aliases.toml: [{label}] '{canon}' precisa ser uma lista de nomes, como [\"a\", \"b\"]")
                continue
            if canon not in names:
                probs.append(f"aliases.toml: [{label}] '{canon}' não existe em src/")
            for alt in alts:
                if not ALIAS_RE.match(alt):
                    probs.append(f"aliases.toml: [{label}] nome inválido '{alt}'")
                if alt in names:
                    probs.append(f"aliases.toml: [{label}] '{alt}' já é um ícone desenhado; o alias o sobrescreveria")
                if alt in seen:
                    probs.append(f"aliases.toml: [{label}] alias duplicado '{alt}' ('{seen[alt]}' e '{canon}')")
                seen[alt] = canon
    return probs


def _shadow_problems(rows: list[str]):
    """Sombra 's' só cai para baixo e à direita: cada 's' tem de ter corpo em (x-1,y), (x,y-1) ou (x-1,y-1)."""
    n = len(rows)
    body = lambda x, y: 0 <= x < n and 0 <= y < n and rows[y][x] not in ".s"
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == "s" and not (body(x - 1, y) or body(x, y - 1) or body(x - 1, y - 1)):
                yield y + 1, x + 1, "sombra fora do deslocamento para baixo e à direita (halo)"
