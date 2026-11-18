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
