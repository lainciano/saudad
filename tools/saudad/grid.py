"""Grades de texto: um caractere da paleta por pixel."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

from .palette import Color, TRANSPARENT


class GridError(ValueError):
    def __init__(self, msg: str, path: Path | None = None, line: int | None = None, col: int | None = None):
        where = ""
        if path is not None:
            where = str(path)
        if line is not None:
            where += f":{line}" + (f":{col}" if col is not None else "")
        super().__init__(f"{where}: {msg}" if where else msg)
        self.path, self.line, self.col = path, line, col


def read_grid(path: Path, size: int, pal: dict[str, Color]) -> list[str]:
    rows = Path(path).read_text(encoding="utf-8").split("\n")
    if rows and rows[-1] == "":
        rows.pop()
    if len(rows) != size:
        raise GridError(f"esperava {size} linhas, achei {len(rows)}", path)
    for y, row in enumerate(rows, 1):
        if len(row) != size:
            raise GridError(f"linha com {len(row)} caracteres; esperava {size}", path, y)
        for x, ch in enumerate(row, 1):
            if ch not in pal:
                raise GridError(f"caractere {ch!r} fora da paleta", path, y, x)
    return rows


def grid_to_image(rows: list[str], pal: dict[str, Color], scale: int = 1) -> Image.Image:
    h, w = len(rows), len(rows[0])
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != TRANSPARENT:
                img.putpixel((x, y), pal[ch].rgba)
    if scale != 1:
        img = img.resize((w * scale, h * scale), Image.Resampling.NEAREST)
    return img


def image_to_grid(img: Image.Image, pal: dict[str, Color]) -> list[str]:
    img = img.convert("RGBA")
    lookup = {c.rgba: c.char for c in pal.values() if c.char != TRANSPARENT}
    rows = []
    for y in range(img.height):
        row = []
        for x in range(img.width):
            px = img.getpixel((x, y))
            if px[3] == 0:
                row.append(TRANSPARENT)
            elif px in lookup:
                row.append(lookup[px])
            else:
                near = min(lookup.items(), key=lambda kv: sum((a - b) ** 2 for a, b in zip(kv[0], px)))
                hexv = "#%02x%02x%02x" % px[:3] + ("%02x" % px[3] if px[3] != 255 else "")
                hint = ""
                for c in pal.values():
                    if c.rgba[3] not in (0, 255) and c.rgba[:3] == px[:3]:
                        hint = f"; para a sombra {c.char!r} pinte com alfa 0x{c.rgba[3]:02x}, não opaco"
                raise GridError(f"cor {hexv} fora da paleta (a mais próxima é {near[1]!r}){hint}", None, y + 1, x + 1)
        rows.append("".join(row))
    return rows
