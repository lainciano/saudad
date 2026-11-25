from saudad.lint import lint
from conftest import add_icon, grid

def test_clean_repo_passes(fake_repo):
    add_icon(fake_repo, "places", "folder")
    assert lint(fake_repo) == []

def test_missing_size(fake_repo):
    add_icon(fake_repo, "places", "folder", sizes=(16, 24, 32))
    probs = lint(fake_repo)
    assert len(probs) == 1 and "folder" in probs[0] and "48" in probs[0]

def test_symbolic_needs_16_and_24(fake_repo):
    add_icon(fake_repo, "status", "network-wired", sizes=(16,), symbolic=True)
    assert any("24" in p for p in lint(fake_repo))

def test_symbolic_only_hash(fake_repo):
    add_icon(fake_repo, "status", "network-wired", sizes=(16, 24), symbolic=True, fill="B")
    assert any("simbólico" in p for p in lint(fake_repo))

def test_bad_name(fake_repo):
    add_icon(fake_repo, "places", "my folder")
    assert any("nome" in p for p in lint(fake_repo))

def test_capitals_allowed_in_name(fake_repo):
    add_icon(fake_repo, "apps", "com.spotify.Client")
    assert not any("nome" in p for p in lint(fake_repo))

def test_unknown_context(fake_repo):
    add_icon(fake_repo, "foo", "x")
    assert any("contexto" in p for p in lint(fake_repo))

def test_size_dir_matches_grid(fake_repo):
    add_icon(fake_repo, "places", "folder")
    (fake_repo / "src/24/places/folder.txt").write_text(grid(16))
    assert any("24/places/folder.txt" in p for p in lint(fake_repo))

def test_alias_target_missing(fake_repo):
    (fake_repo / "aliases.toml").write_text('[aliases]\n"nope" = ["x"]\n[symbolic]\n')
    assert any("nope" in p for p in lint(fake_repo))

def test_alias_shadows_canonical(fake_repo):
    add_icon(fake_repo, "places", "folder"); add_icon(fake_repo, "places", "user-home")
    (fake_repo / "aliases.toml").write_text('[aliases]\n"folder" = ["user-home"]\n[symbolic]\n')
    assert any("user-home" in p for p in lint(fake_repo))

def test_alias_duplicate(fake_repo):
    add_icon(fake_repo, "places", "folder"); add_icon(fake_repo, "places", "user-home")
    (fake_repo / "aliases.toml").write_text('[aliases]\n"folder" = ["x"]\n"user-home" = ["x"]\n[symbolic]\n')
    assert any("duplicado" in p for p in lint(fake_repo))

def test_symbolic_name_has_no_suffix(fake_repo):
    add_icon(fake_repo, "status", "network-wired-symbolic", sizes=(16, 24), symbolic=True)
    assert any("-symbolic" in p for p in lint(fake_repo))

def test_alias_allows_app_id_capitals(fake_repo):
    add_icon(fake_repo, "apps", "utilities-terminal")
    (fake_repo / "aliases.toml").write_text('[aliases]\n"utilities-terminal" = ["org.gnome.Ptyxis"]\n[symbolic]\n')
    assert lint(fake_repo) == []

def test_alias_rejects_spaces(fake_repo):
    add_icon(fake_repo, "apps", "utilities-terminal")
    (fake_repo / "aliases.toml").write_text('[aliases]\n"utilities-terminal" = ["org gnome"]\n[symbolic]\n')
    assert any("nome inválido" in p for p in lint(fake_repo))

def test_alias_must_be_a_list(fake_repo):
    add_icon(fake_repo, "places", "folder")
    (fake_repo / "aliases.toml").write_text('[aliases]\n"folder" = "vlc"\n[symbolic]\n')
    assert any("lista" in p for p in lint(fake_repo))

def _with_shadow(fake_repo, mutate):
    add_icon(fake_repo, "places", "folder")
    p = fake_repo / "src/32/places/folder.txt"
    rows = [list(r) for r in p.read_text().splitlines()]
    mutate(rows)
    p.write_text("\n".join("".join(r) for r in rows) + "\n")

def test_shadow_down_right_ok(fake_repo):
    def m(r):  # corpo ocupa 1..30; sombra em x=31 e y=31 só cabe se houver espaço: reduz o corpo
        for y in range(32):
            for x in range(32):
                r[y][x] = "B" if 2 <= x < 29 and 2 <= y < 29 else "."
        for y in range(3, 30): r[y][29] = "s"
        for x in range(3, 30): r[29][x] = "s"
    _with_shadow(fake_repo, m)
    assert lint(fake_repo) == []

def test_shadow_halo_left_is_flagged(fake_repo):
    def m(r):
        for y in range(32):
            for x in range(32):
                r[y][x] = "B" if 4 <= x < 29 and 4 <= y < 29 else "."
        for y in range(4, 29): r[y][3] = "s"
    _with_shadow(fake_repo, m)
    assert any("sombra" in p for p in lint(fake_repo))
