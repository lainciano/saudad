import tomllib
from conftest import REPO

def test_every_mapped_glyph_has_a_symbolic_icon():
    d = tomllib.loads((REPO / "docs" / "glifos.toml").read_text())
    have = {p.stem for s in (16, 24) for p in (REPO / "src" / "symbolic" / str(s)).glob("*/*.txt")}
    missing = {g: n for g, n in d["glifos"].items() if n not in have}
    assert not missing, missing

def test_no_glyph_is_both_mapped_and_pending():
    d = tomllib.loads((REPO / "docs" / "glifos.toml").read_text())
    assert not set(d["glifos"]) & set(d["pendentes"])
