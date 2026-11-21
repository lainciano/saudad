import os
import pytest
from PIL import Image
from saudad.build import build
from conftest import add_icon

@pytest.fixture
def built(fake_repo, tmp_path):
    add_icon(fake_repo, "places", "folder")
    add_icon(fake_repo, "status", "network-wired", sizes=(16, 24), symbolic=True)
    (fake_repo / "aliases.toml").write_text('[aliases]\n"folder" = ["inode-directory"]\n[symbolic]\n"network-wired" = ["nm-device-wired"]\n')
    return build(fake_repo, tmp_path / "dist"), fake_repo, tmp_path / "dist"

def test_drawn_sizes(built):
    out, *_ = built
    for s in (16, 24, 32, 48):
        assert Image.open(out / f"{s}x{s}/places/folder.png").size == (s, s)

def test_upscales(built):
    out, *_ = built
    big = Image.open(out / "256x256/places/folder.png").convert("RGBA")
    small = Image.open(out / "32x32/places/folder.png").convert("RGBA")
    assert big.size == (256, 256)
    for i in (0, 1, 5, 31):
        assert big.getpixel((8 * i, 8 * i)) == small.getpixel((i, i))

def test_scaled_dirs(built):
    out, *_ = built
    assert Image.open(out / "16x16@2/places/folder.png").size == (32, 32)

def test_symbolic_svg(built):
    out, *_ = built
    svg = (out / "symbolic/16x16/status/network-wired-symbolic.svg").read_text()
    assert 'viewBox="0 0 16 16"' in svg and 'shape-rendering="crispEdges"' in svg and 'fill="#bebebe"' in svg
    assert "<image" not in svg
    link = out / "symbolic/24x24/status/nm-device-wired-symbolic.svg"
    assert link.is_symlink() and os.readlink(link) == "network-wired-symbolic.svg"

def test_alias_symlink(built):
    out, *_ = built
    link = out / "16x16/places/inode-directory.png"
    assert link.is_symlink() and os.readlink(link) == "folder.png"

def test_index_theme(built):
    out, *_ = built
    idx = (out / "index.theme").read_text()
    assert "Inherits=Papirus,breeze,Adwaita,hicolor" in idx
    sec = idx.split("[24x24/places]")[1].split("\n[")[0]
    assert "Type=Threshold" in sec and "Threshold=2" in sec
    sec2 = idx.split("[16x16@2/places]")[1].split("\n[")[0]
    assert "Scale=2" in sec2 and "Size=16" in sec2
    listed = set()
    for line in idx.splitlines():
        if line.startswith(("Directories=", "ScaledDirectories=")):
            listed |= set(line.split("=", 1)[1].split(","))
    dirs = {str(p.parent.relative_to(out)) for p in out.rglob("*") if p.suffix in (".png", ".svg")}
    assert dirs <= listed

def test_idempotent(built):
    out, repo, dist = built
    before = sorted(str(p.relative_to(out)) for p in out.rglob("*"))
    build(repo, dist)
    assert sorted(str(p.relative_to(out)) for p in out.rglob("*")) == before

def test_refuses_on_lint_error(fake_repo, tmp_path):
    add_icon(fake_repo, "places", "folder", sizes=(16,))
    with pytest.raises(SystemExit):
        build(fake_repo, tmp_path / "dist")

def test_theme_name_comes_from_index_theme(tmp_path, fake_repo):
    from conftest import add_icon
    from saudad.build import build
    add_icon(fake_repo, "apps", "demo")
    (fake_repo / "index.theme.in").write_text("[Icon Theme]\nName=meu-tema\nInherits=hicolor\nDirectories={directories}\nScaledDirectories={scaled}\n")
    out = build(fake_repo, tmp_path / "dist")
    assert out.name == "meu-tema" and (out / "index.theme").exists()

def test_real_repo_resolves_common_system_apps(tmp_path):
    import os
    from conftest import REPO
    from saudad.build import build
    out = build(REPO, tmp_path / "dist")
    expect = {"firefox": "web-browser", "org.gnome.Nautilus": "system-file-manager", "org.gnome.Ptyxis": "utilities-terminal",
              "vlc": "multimedia-video-player", "com.spotify.Client": "multimedia-audio-player", "thunderbird": "internet-mail",
              "steam": "applications-games", "org.gnome.Calculator": "accessories-calculator", "org.gnome.Software": "system-software-install"}
    for alias, canon in expect.items():
        link = out / "48x48/apps" / f"{alias}.png"
        assert link.is_symlink() and os.readlink(link) == f"{canon}.png", alias
