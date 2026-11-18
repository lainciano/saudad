#!/usr/bin/env python3
"""grid2png.py <grade.txt> <saida.png> [--scale N]: exporta para abrir no Aseprite."""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.palette import PALETTE_PATH, load_palette
from saudad.grid import read_grid, grid_to_image

ap = argparse.ArgumentParser(); ap.add_argument("grid"); ap.add_argument("out"); ap.add_argument("--scale", type=int, default=1)
a = ap.parse_args()
pal = load_palette(PALETTE_PATH)
size = len(Path(a.grid).read_text().splitlines())
grid_to_image(read_grid(Path(a.grid), size, pal), pal, a.scale).save(a.out)
