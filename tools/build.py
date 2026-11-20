#!/usr/bin/env python3
"""build.py [--out dist]: gera dist/saudad."""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.build import build

root = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser(); ap.add_argument("--root", default=str(root)); ap.add_argument("--out", default=None)
a = ap.parse_args(); r = Path(a.root).resolve()
print(build(r, Path(a.out) if a.out else r / "dist"))
