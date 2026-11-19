#!/usr/bin/env python3
"""contact_sheet.py [tema] [saida.png]: folha de contato sobre vidro escuro e claro."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.sheet import contact_sheet, symbolic_sheet

root = Path(__file__).resolve().parents[1]
if "--symbolic" in sys.argv:
    root = Path(__file__).resolve().parents[1]
    print(symbolic_sheet(root / "src", root / "dist" / "symbolic-sheet.png")); sys.exit(0)
theme = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "dist" / "saudad"
out = Path(sys.argv[2]) if len(sys.argv) > 2 else root / "dist" / "contact-sheet.png"
print(contact_sheet(theme, out))
