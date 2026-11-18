"""Descobre os ícones em src/ e lê os aliases."""
from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path

CONTEXTS = {"apps": "Applications", "places": "Places", "devices": "Devices", "status": "Status",
            "actions": "Actions", "mimetypes": "MimeTypes", "categories": "Categories", "emblems": "Emblems"}
COLOR_SIZES = (16, 24, 32, 48)
SYMBOLIC_SIZES = (16, 24)


@dataclass(frozen=True)
class Icon:
    name: str
    context: str
    symbolic: bool
    sizes: dict[int, Path] = field(hash=False, compare=False)


def scan(src: Path) -> list[Icon]:
    found: dict[tuple[str, str, bool], dict[int, Path]] = {}
    if not src.exists():
        return []
    for path in sorted(src.rglob("*.txt")):
        parts = path.relative_to(src).parts
        symbolic = parts[0] == "symbolic"
        if symbolic:
            parts = parts[1:]
        if len(parts) != 3 or not parts[0].isdigit():
            continue
        size, ctx, fname = int(parts[0]), parts[1], parts[2]
        found.setdefault((path.stem, ctx, symbolic), {})[size] = path
    return [Icon(n, c, s, sizes) for (n, c, s), sizes in sorted(found.items())]


def load_aliases(path: Path) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    data = tomllib.loads(Path(path).read_text(encoding="utf-8")) if Path(path).exists() else {}
    return dict(data.get("aliases", {})), dict(data.get("symbolic", {}))
