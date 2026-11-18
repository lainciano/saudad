#!/usr/bin/env python3
"""make_templates.py: grades-modelo 16/24/32/48 (8×) com a área útil marcada em vermelho."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.sheet import make_templates

for p in make_templates(Path(__file__).resolve().parents[1] / "templates"):
    print(p)
