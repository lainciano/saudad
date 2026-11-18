"""Folha de contato e modelos de grade."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

DARK = (0x1B, 0x22, 0x30)
LIGHT = (0xE9, 0xEE, 0xF6)
SIZES = (16, 24, 32, 48)
AREA = {16: 1, 24: 2, 32: 2, 48: 3}   # margem da área útil, em pixels
ZOOM, PAD, LABEL_W = 4, 8, 220


def _icons(theme: Path) -> list[tuple[str, str]]:
    names = set()
    for p in (theme / "16x16").glob("*/*.png"):
        if not p.is_symlink():
            names.add((p.parent.name, p.stem))
    return sorted(names)


def contact_sheet(theme_dir: Path, out: Path) -> Path:
    theme = Path(theme_dir)
    icons = _icons(theme)
    row_h = 48 * ZOOM + 2 * PAD
    width = LABEL_W + sum(SIZES) + PAD * 5 + sum(s * ZOOM + PAD for s in SIZES) + PAD
    half = max(1, len(icons)) * row_h
    sheet = Image.new("RGB", (width, half * 2), DARK)
    sheet.paste(LIGHT, (0, half, width, half * 2))
    draw = ImageDraw.Draw(sheet)
    for band, (y0, fg) in enumerate(((0, LIGHT), (half, DARK))):
        for i, (ctx, name) in enumerate(icons):
            y = y0 + i * row_h + PAD
            draw.text((PAD, y), f"{ctx}/{name}", fill=fg)
            x = LABEL_W
            for s in SIZES:
                img = Image.open(theme / f"{s}x{s}/{ctx}/{name}.png").convert("RGBA")
                sheet.paste(img, (x, y), img); x += s + PAD
            x += PAD
            for s in SIZES:
                img = Image.open(theme / f"{s}x{s}/{ctx}/{name}.png").convert("RGBA")
                img = img.resize((s * ZOOM, s * ZOOM), Image.Resampling.NEAREST)
                sheet.paste(img, (x, y), img); x += s * ZOOM + PAD
    sheet.save(out)
    return Path(out)


def make_templates(dest: Path, zoom: int = 8) -> list[Path]:
    dest.mkdir(parents=True, exist_ok=True)
    out = []
    for s in SIZES:
        img = Image.new("RGB", (s * zoom, s * zoom))
        d = ImageDraw.Draw(img)
        for y in range(s):
            for x in range(s):
                c = (0xD8, 0xDC, 0xE4) if (x + y) % 2 else (0xEE, 0xF0, 0xF4)
                d.rectangle([x * zoom, y * zoom, (x + 1) * zoom - 1, (y + 1) * zoom - 1], fill=c)
        for i in range(s + 1):
            d.line([(i * zoom, 0), (i * zoom, s * zoom)], fill=(0xB8, 0xBE, 0xCA))
            d.line([(0, i * zoom), (s * zoom, i * zoom)], fill=(0xB8, 0xBE, 0xCA))
        m = AREA[s]
        d.rectangle([m * zoom, m * zoom, (s - m) * zoom - 1, (s - m) * zoom - 1], outline=(0xE0, 0x30, 0x30), width=2)
        p = dest / f"grade-{s}.png"; img.save(p); out.append(p)
    return out
