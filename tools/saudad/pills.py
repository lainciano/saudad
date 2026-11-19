"""Base das pílulas coloridas (status e ações): quadrado arredondado Luna + glifo reamostrado do simbólico.
É só um ponto de partida: depois de gerar, as grades são retocadas à mão (Aseprite)."""
from __future__ import annotations

from pathlib import Path

PAL = {"gray": "cCxX", "blue": "bBnN", "red": "rReE", "yellow": "yYuU", "green": "gGvV", "gold": "dDfF"}
BADGE = {16: (1, 14, [1]), 24: (2, 20, [2, 1]), 32: (2, 28, [3, 1]), 48: (3, 42, [6, 3, 1])}
GLYPH = {16: 10, 24: 14, 32: 20, 48: 30}   # lado do glifo dentro da pílula
SRC_FOR = {16: 16, 24: 24, 32: 24, 48: 24}  # de qual simbólico reamostrar


def read_bits(path: Path) -> list[list[bool]]:
    return [[ch == "#" for ch in row] for row in Path(path).read_text().splitlines()]


def resample(bits: list[list[bool]], m: int, thr: float = 0.45) -> list[list[bool]]:
    """Reduz/amplia a grade para m×m por cobertura de área e limiar (preserva a espessura do traço)."""
    n = len(bits)
    ys = [y for y in range(n) if any(bits[y])]
    xs = [x for x in range(n) if any(bits[y][x] for y in range(n))]
    if not ys:
        return [[False] * m for _ in range(m)]
    out = [[False] * m for _ in range(m)]
    f = n / m
    for y in range(m):
        for x in range(m):
            y0, y1, x0, x1 = y * f, (y + 1) * f, x * f, (x + 1) * f
            tot = cov = 0.0
            yy = int(y0)
            while yy < y1 and yy < n:
                xx = int(x0)
                while xx < x1 and xx < n:
                    w = (min(y1, yy + 1) - max(y0, yy)) * (min(x1, xx + 1) - max(x0, xx))
                    tot += w
                    cov += w if bits[yy][xx] else 0
                    xx += 1
                yy += 1
            out[y][x] = tot > 0 and cov / tot >= thr
    return out


def rrect(x0: int, y0: int, w: int, h: int, ins: list[int]) -> set[tuple[int, int]]:
    m = set()
    for r in range(h):
        i = ins[r] if r < len(ins) else (ins[h - 1 - r] if h - 1 - r < len(ins) else 0)
        for x in range(x0 + i, x0 + w - i):
            m.add((x, y0 + r))
    return m


def build(size: int, glyph_bits: list[list[bool]], color: str, glyph_char: str) -> list[str]:
    lo, mid, dk, ol = PAL[color]
    m, sz, ins = BADGE[size]
    g = [["."] * size for _ in range(size)]
    for x, y in rrect(m, m, sz, sz, ins):
        g[y][x] = ol
    for x, y in rrect(m + 1, m + 1, sz - 2, sz - 2, ins):
        k = (y - (m + 1)) / (sz - 2)
        g[y][x] = lo if k < 0.18 else (mid if k < 0.72 else dk)
    gs = GLYPH[size]
    gb = resample(glyph_bits, gs)
    off = m + (sz - gs) // 2
    for y in range(gs):
        for x in range(gs):
            if gb[y][x]:
                g[off + y][off + x] = glyph_char
    if size >= 32:
        body = {(x, y) for y in range(size) for x in range(size) if g[y][x] != "."}
        for x, y in body:
            if x + 1 < size and y + 1 < size and (x + 1, y + 1) not in body:
                g[y + 1][x + 1] = "s"
    return ["".join(r) for r in g]


def compose(size: int, glyph: list[str], color: str, chars: dict[str, str]) -> list[str]:
    """Pílula com glifo multicolor desenhado à mão. `glyph` usa símbolos mapeados por `chars` ('.' = fundo da pílula)."""
    lo, mid, dk, ol = PAL[color]
    m, sz, ins = BADGE[size]
    g = [["."] * size for _ in range(size)]
    for x, y in rrect(m, m, sz, sz, ins):
        g[y][x] = ol
    for x, y in rrect(m + 1, m + 1, sz - 2, sz - 2, ins):
        k = (y - (m + 1)) / (sz - 2)
        g[y][x] = lo if k < 0.18 else (mid if k < 0.72 else dk)
    gh, gw = len(glyph), max(len(r) for r in glyph)
    ox = m + 1 + (sz - 2 - gw) // 2
    oy = m + 1 + (sz - 2 - gh) // 2
    for y, row in enumerate(glyph):
        for x, ch in enumerate(row):
            if ch != "." and ch in chars:
                g[oy + y][ox + x] = chars[ch]
    if size >= 32:
        body = {(x, y) for y in range(size) for x in range(size) if g[y][x] != "."}
        for x, y in body:
            if x + 1 < size and y + 1 < size and (x + 1, y + 1) not in body:
                g[y + 1][x + 1] = "s"
    return ["".join(r) for r in g]


def double(glyph: list[str]) -> list[str]:
    """Ampliação por vizinho mais próximo (2×)."""
    out = []
    for row in glyph:
        d = "".join(c * 2 for c in row)
        out += [d, d]
    return out
