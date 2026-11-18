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
    add_icon(fake_repo, "places", "Folder")
    assert any("nome" in p for p in lint(fake_repo))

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
