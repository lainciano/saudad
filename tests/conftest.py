import shutil
from pathlib import Path
import pytest

REPO = Path(__file__).resolve().parents[1]

def grid(size, fill="B"):
    m = 1
    rows = []
    for y in range(size):
        rows.append("".join(fill if m <= x < size - m and m <= y < size - m else "." for x in range(size)))
    return "\n".join(rows) + "\n"

@pytest.fixture
def fake_repo(tmp_path):
    root = tmp_path / "repo"
    (root / "palette").mkdir(parents=True)
    shutil.copy(REPO / "palette" / "saudad.toml", root / "palette" / "saudad.toml")
    (root / "aliases.toml").write_text("[aliases]\n[symbolic]\n")
    shutil.copy(REPO / "index.theme.in", root / "index.theme.in") if (REPO / "index.theme.in").exists() else None
    return root

def add_icon(root, ctx, name, sizes=(16, 24, 32, 48), symbolic=False, fill=None):
    for s in sizes:
        d = root / "src" / ("symbolic/" if symbolic else "") / str(s) / ctx
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{name}.txt").write_text(grid(s, fill or ("#" if symbolic else "B")))
