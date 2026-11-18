#!/usr/bin/env python3
"""lint.py [raiz]: valida grades, escada de tamanhos e aliases."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.lint import lint

probs = lint(Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]))
for p in probs:
    print(p)
print(f"{len(probs)} problema(s)" if probs else "lint ok")
sys.exit(1 if probs else 0)
