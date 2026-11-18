"""Paleta do saudad: um caractere de grade por cor."""
from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PALETTE_PATH = ROOT / "palette" / "saudad.toml"
MAX_COLORS = 32
TRANSPARENT = "."


@dataclass(frozen=True)
class Color:
    char: str
    rgba: tuple[int, int, int, int]
    name: str


def _parse_hex(value: str) -> tuple[int, int, int, int]:
    h = value.lstrip("#")
    if len(h) not in (6, 8):
        raise ValueError(f"cor inválida: {value}")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) if len(h) == 8 else 255
    return (r, g, b, a)


def load_palette(path: Path) -> dict[str, Color]:
    data = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    colors = data.get("colors", {})
    if len(colors) > MAX_COLORS:
        raise ValueError(f"a paleta tem {len(colors)} cores; o máximo é {MAX_COLORS}")
    pal: dict[str, Color] = {TRANSPARENT: Color(TRANSPARENT, (0, 0, 0, 0), "transparente")}
    for char, (hexv, name) in colors.items():
        if len(char) != 1 or char == TRANSPARENT or char.isspace():
            raise ValueError(f"caractere de paleta inválido: {char!r}")
        pal[char] = Color(char, _parse_hex(hexv), name)
    return pal


def _colors(pal):
    return [c for c in pal.values() if c.char != TRANSPARENT]


def to_gpl(pal: dict[str, Color]) -> str:
    lines = ["GIMP Palette", "Name: saudad", "Columns: 4", "#"]
    for c in _colors(pal):
        r, g, b, _ = c.rgba
        lines.append(f"{r:3d} {g:3d} {b:3d}\t{c.char} {c.name}")
    return "\n".join(lines) + "\n"


def to_hex(pal: dict[str, Color]) -> str:
    out = []
    for c in _colors(pal):
        r, g, b, a = c.rgba
        out.append(f"{r:02x}{g:02x}{b:02x}" + (f"{a:02x}" if a != 255 else ""))
    return "\n".join(out) + "\n"


def to_markdown(pal: dict[str, Color]) -> str:
    rows = ["| Caractere | Cor | Nome |", "|---|---|---|"]
    for c in _colors(pal):
        r, g, b, a = c.rgba
        hexv = f"#{r:02X}{g:02X}{b:02X}" + (f"{a:02X}" if a != 255 else "")
        rows.append(f"| `{c.char}` | `{hexv}` | {c.name} |")
    return "\n".join(rows) + "\n"
