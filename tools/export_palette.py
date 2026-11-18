#!/usr/bin/env python3
"""Gera palette/saudad.gpl e palette/saudad.hex (ou a tabela Markdown com --markdown)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.palette import PALETTE_PATH, load_palette, to_gpl, to_hex, to_markdown

pal = load_palette(PALETTE_PATH)
if "--markdown" in sys.argv:
    sys.stdout.write(to_markdown(pal))
else:
    PALETTE_PATH.with_suffix(".gpl").write_text(to_gpl(pal))
    PALETTE_PATH.with_suffix(".hex").write_text(to_hex(pal))
    print(f"{len(pal) - 1} cores exportadas")
