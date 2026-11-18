#!/usr/bin/env python3
"""png2grid.py <entrada.png> <grade.txt>: traz a correção feita no Aseprite de volta para a grade."""
import sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.palette import PALETTE_PATH, load_palette
from saudad.grid import GridError, image_to_grid

if len(sys.argv) != 3:
    sys.exit(__doc__)
try:
    rows = image_to_grid(Image.open(sys.argv[1]), load_palette(PALETTE_PATH))
except GridError as e:
    sys.exit(f"{sys.argv[1]}{e}")
Path(sys.argv[2]).write_text("\n".join(rows) + "\n")
