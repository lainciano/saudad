"""Gera dist/saudad a partir de src/."""
from __future__ import annotations

import os
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

from .catalog import CONTEXTS, load_aliases, scan
from .grid import grid_to_image, read_grid
from .lint import lint
from .palette import load_palette

THEME = "saudad"
UPSCALES = {64: (32, 2), 96: (48, 2), 128: (32, 4), 256: (32, 8)}
SYMBOLIC_FILL = "#bebebe"


@dataclass
class DirSpec:
    path: str
    size: int
    scale: int
    context: str
    type: str
    threshold: int | None = None

    def section(self) -> str:
        lines = [f"[{self.path}]", f"Size={self.size}"]
        if self.scale != 1:
            lines.append(f"Scale={self.scale}")
        lines += [f"Context={self.context}", f"Type={self.type}"]
        if self.threshold is not None:
            lines.append(f"Threshold={self.threshold}")
        return "\n".join(lines)


def rects_svg(rows: list[str], size: int) -> str:
    rects = []
    for y, row in enumerate(rows):
        x = 0
        while x < size:
            if row[x] == "#":
                start = x
                while x < size and row[x] == "#":
                    x += 1
                rects.append(f'<rect x="{start}" y="{y}" width="{x - start}" height="1"/>')
            else:
                x += 1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 {size} {size}" shape-rendering="crispEdges">'
            f'<g fill="{SYMBOLIC_FILL}">{"".join(rects)}</g></svg>\n')


def render_index(template: str, dirs: list[DirSpec]) -> str:
    plain = [d.path for d in dirs if d.scale == 1]
    scaled = [d.path for d in dirs if d.scale != 1]
    head = template.format(directories=",".join(plain), scaled=",".join(scaled)).rstrip("\n")
    return head + "\n\n" + "\n\n".join(d.section() for d in dirs) + "\n"


def _spec(path: str, size: int, scale: int, ctx: str) -> DirSpec:
    if size == 24:
        return DirSpec(path, size, scale, CONTEXTS[ctx], "Threshold", 2)
    return DirSpec(path, size, scale, CONTEXTS[ctx], "Fixed")


def _theme_name(root: Path) -> str:
    """Nome do tema = Name= do index.theme.in (o pacote pessoal usa outro nome)."""
    m = re.search(r"^Name=(.+)$", (Path(root) / "index.theme.in").read_text(), re.M)
    return m.group(1).strip() if m else THEME


def build(root: Path, out: Path) -> Path:
    root, out = Path(root), Path(out)
    probs = lint(root)
    if probs:
        print("\n".join(probs), file=sys.stderr)
        raise SystemExit(1)
    pal = load_palette(root / "palette" / "saudad.toml")
    theme = out / _theme_name(root)
    if theme.exists():
        shutil.rmtree(theme)
    dirs: dict[str, DirSpec] = {}
    icons = scan(root / "src")
    aliases, sym_aliases = load_aliases(root / "aliases.toml")

    def put(img, path: str, size: int, scale: int, ctx: str, name: str):
        d = theme / path
        d.mkdir(parents=True, exist_ok=True)
        img.save(d / f"{name}.png")
        dirs.setdefault(path, _spec(path, size, scale, ctx))
        for alt in aliases.get(name, []):
            os.symlink(f"{name}.png", d / f"{alt}.png")

    for icon in icons:
        if icon.symbolic:
            for s, p in icon.sizes.items():
                path = f"symbolic/{s}x{s}/{icon.context}"
                d = theme / path
                d.mkdir(parents=True, exist_ok=True)
                fname = f"{icon.name}-symbolic.svg"
                (d / fname).write_text(rects_svg(read_grid(p, s, pal), s))
                dirs.setdefault(path, _spec(path, s, 1, icon.context))
                for alt in sym_aliases.get(icon.name, []):
                    os.symlink(fname, d / f"{alt}-symbolic.svg")
            continue
        grids = {s: read_grid(p, s, pal) for s, p in icon.sizes.items()}
        for s, rows in grids.items():
            put(grid_to_image(rows, pal), f"{s}x{s}/{icon.context}", s, 1, icon.context, icon.name)
            put(grid_to_image(rows, pal, 2), f"{s}x{s}@2/{icon.context}", s, 2, icon.context, icon.name)
        for big, (base, k) in UPSCALES.items():
            put(grid_to_image(grids[base], pal, k), f"{big}x{big}/{icon.context}", big, 1, icon.context, icon.name)

    ordered = sorted(dirs.values(), key=lambda d: (d.path.startswith("symbolic"), d.scale, d.size, d.path))
    (theme / "index.theme").write_text(render_index((root / "index.theme.in").read_text(), ordered))
    return theme
