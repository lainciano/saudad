import os, subprocess
from pathlib import Path
from PIL import Image
from saudad.build import build
from saudad.sheet import contact_sheet, DARK, LIGHT
from conftest import add_icon, REPO

def test_sheet_size(fake_repo, tmp_path):
    add_icon(fake_repo, "places", "folder")
    theme = build(fake_repo, tmp_path / "dist")
    img = Image.open(contact_sheet(theme, tmp_path / "sheet.png")).convert("RGB")
    assert img.width >= (16 + 24 + 32 + 48) * 5
    assert img.getpixel((0, 0)) == DARK
    assert img.getpixel((img.width - 1, img.height - 1)) == LIGHT

def test_install_user_tmp_home(fake_repo, tmp_path):
    add_icon(fake_repo, "places", "folder")
    build(fake_repo, tmp_path / "dist")
    home = tmp_path / "home"; home.mkdir()
    env = {**os.environ, "HOME": str(home)}
    script = REPO / "install.sh"
    subprocess.run([script, "--user", "--dist", tmp_path / "dist"], check=True, env=env)
    assert (home / ".local/share/icons/saudad/index.theme").exists()
    created = [p for p in home.rglob("*") if not str(p).startswith(str(home / ".local/share/icons"))]
    assert all(p in (home / ".local", home / ".local/share") for p in created)
    subprocess.run([script, "--user", "--uninstall"], check=True, env=env)
    assert not (home / ".local/share/icons/saudad").exists()

def test_symbolic_sheet_renders_pixels(fake_repo, tmp_path):
    from saudad.sheet import symbolic_sheet
    from conftest import add_icon
    add_icon(fake_repo, "status", "network-wired", sizes=(16, 24), symbolic=True)
    out = symbolic_sheet(fake_repo / "src", tmp_path / "s.png")
    from PIL import Image
    im = Image.open(out).convert("RGB")
    assert im.size[0] > 100 and len({im.getpixel((x, y)) for x in range(0, im.size[0], 3) for y in range(0, im.size[1], 3)}) >= 3

def test_pill_resample_keeps_stroke_and_size():
    from saudad.pills import resample
    bits = [[x in (11, 12) for x in range(24)] for y in range(24)]  # traço vertical de 2 px em 24
    out = resample(bits, 14)
    assert len(out) == 14 and all(len(r) == 14 for r in out)
    assert any(out[7]) and sum(out[7]) in (1, 2)

def test_pill_build_is_square_and_rounded():
    from saudad.pills import build
    rows = build(32, [[True] * 24 for _ in range(24)], "blue", "w")
    assert len(rows) == 32 and all(len(r) == 32 for r in rows)
    assert rows[2][2] == "."          # canto arredondado
    assert "N" in rows[16] and "s" in "".join(rows)

def test_compose_places_glyph_inside_pill():
    from saudad.pills import compose, double
    rows = compose(24, ["###", "#.#"], "blue", {"#": "w"})
    assert len(rows) == 24 and "w" in "".join(rows) and rows[0] == "." * 24
    assert double(["#."]) == ["##..", "##.."]
