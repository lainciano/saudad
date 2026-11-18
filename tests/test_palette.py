from pathlib import Path
import pytest
from saudad.palette import load_palette, to_gpl, to_hex, PALETTE_PATH

def test_loads_all_chars():
    pal = load_palette(PALETTE_PATH)
    assert len(pal) == 29
    assert pal["B"].rgba == (0x2F, 0x6F, 0xE4, 255)
    assert pal["s"].rgba[3] == 0x55
    assert pal["."].rgba == (0, 0, 0, 0)

def _write(tmp_path, body):
    p = tmp_path / "p.toml"; p.write_text("[colors]\n" + body); return p

def test_rejects_over_32_colors(tmp_path):
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFG"
    body = "".join(f'{c} = ["#000000", "c{i}"]\n' for i, c in enumerate(chars))
    with pytest.raises(ValueError, match="32"):
        load_palette(_write(tmp_path, body))

@pytest.mark.parametrize("key", ['"ab"', '"."'])
def test_rejects_multichar_key_and_dot(tmp_path, key):
    with pytest.raises(ValueError):
        load_palette(_write(tmp_path, f'{key} = ["#000000", "x"]\n'))

def test_gpl_roundtrip_names():
    gpl = to_gpl(load_palette(PALETTE_PATH))
    assert gpl.startswith("GIMP Palette\nName: saudad\n")
    assert " 47 111 228\tB azul-medio" in gpl

def test_hex_has_alpha_only_for_shadow():
    lines = to_hex(load_palette(PALETTE_PATH)).splitlines()
    assert "10142055" in lines
    assert all(len(l) == 6 for l in lines if l != "10142055")
