# saudad · Fase 0 (Fundação): plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Criar o repositório do saudad com paleta, formato de grade, lint, build, folha de contato, instalação, CI e 5 ícones de prova, e validar o tema instalado sem ativá-lo.

**Architecture:**
- Os ícones são grades de texto (um caractere por pixel) em `src/`.
- Um pacote Python (`tools/saudad/`) lê a paleta TOML, valida as grades e gera `dist/saudad/` com PNG nos tamanhos desenhados e ampliados, SVG-de-retângulos para os simbólicos, symlinks de aliases e `index.theme`.
- Scripts finos em `tools/` expõem cada etapa, e o `Makefile` amarra tudo.

**Tech Stack:** Python 3.14, Pillow 11, pytest 9, tomllib (stdlib), PyGObject/GTK 3 (só no teste de busca), Quickshell (só no teste visual), GitHub Actions (só arquivos; nada é publicado).

**Spec:** `docs/superpowers/specs/2026-11-17-saudad-design.md`

## Global Constraints

- **Nome do tema:** `saudad`. Pacote: `saudad-icon-theme`. Tema pessoal (fora deste repositório): `saudad-pessoal`.
- **Arte:** toda original, desenhada pelo Claude, direção Luna Pixel. Nada decalcado da Microsoft nem de outros temas.
- **Tamanhos:**
  - Coloridos desenhados: 16, 24, 32, 48.
  - Gerados por vizinho mais próximo: 64=32×2, 96=48×2, 128=32×4, 256=32×8.
  - `@2` (Scale=2) gerados por 2× dos desenhados.
  - Simbólicos desenhados: 16 e 24.
- **Área útil (silhueta máxima / margem):** 16→14/1, 24→20/2, 32→28/2, 48→42/3.
- **Paleta:** no máximo 32 cores mais o transparente `.`. Alfa parcial só na cor de sombra `s`. Simbólicos usam só `#` (`#bebebe`) e `.`.
- **Nomes:** `^[a-z0-9][a-z0-9._-]*$`. Arquivos simbólicos recebem o sufixo `-symbolic` no build, nunca na fonte.
- **`index.theme`:**
  - `Name=saudad`
  - `Comment=Pixel art icon theme with early-2000s nostalgia`
  - `Inherits=Papirus,breeze,Adwaita,hicolor`
  - `Example=folder`
  - Diretórios `Type=Fixed`, exceto `24x24/*` com `Type=Threshold` e `Threshold=2` (cobre 22).
- **Licença:** arte CC BY-SA 4.0 (`LICENSE`), código MIT (`LICENSE-code`).
- **Proibido nesta fase:**
  - tocar em `~/.config/quickshell/grootshell` e `~/Documentos/Code/dotfiles`;
  - ativar o tema (gsettings, qt6ct, settings.ini);
  - `git push`, criar repositório remoto, publicar.
  - Commits locais neste repositório só com autorização do Luciano.

## Review Focus

1. **Grade com linha de tamanho diferente ou caractere fora da paleta:** o lint aponta arquivo, linha e coluna, e o build recusa rodar. Teste em Task 2.
2. **Ícone sem a escada completa** (falta o 48): o lint falha nomeando o tamanho que falta, porque a busca pararia no 16 e borraria. Teste em Task 3.
3. **Alias apontando para um ícone inexistente, ou alias com o mesmo nome de um ícone canônico:** o lint falha, porque o symlink quebrado ou sobrescrito some silenciosamente. Teste em Task 3.
4. **Build rodado duas vezes seguidas:** o resultado é idêntico, sem symlink duplicado nem erro de "file exists". Teste em Task 4.
5. **PNG corrigido no Aseprite com uma cor quase igual à da paleta** (por exemplo, `#2f6fe5` em vez de `#2f6fe4`): o `png2grid` recusa e mostra a cor mais próxima, sem arredondar em silêncio. Teste em Task 2.

---

### Task 1: Esqueleto, paleta e exportação para editores

**Files:**
- Create: `pyproject.toml`, `.gitignore`, `palette/saudad.toml`, `tools/saudad/__init__.py`, `tools/saudad/palette.py`, `tools/export_palette.py`
- Generated and versioned: `palette/saudad.gpl`, `palette/saudad.hex`
- Test: `tests/test_palette.py`

A fonte da verdade é o `saudad.toml`; o `.gpl` (Aseprite, GIMP) e o `.hex` são gerados e versionados. É uma chamada minha: o GPL não guarda alfa nem o caractere da grade.

**Interfaces:**
- Produces:
  - `@dataclass(frozen=True) class Color: char: str; rgba: tuple[int,int,int,int]; name: str`
  - `load_palette(path: Path) -> dict[str, Color]` (chave = caractere; inclui `"."` com rgba `(0,0,0,0)`)
  - `to_gpl(pal) -> str`
  - `to_hex(pal) -> str`
  - `PALETTE_PATH: Path` (raiz do repo + `palette/saudad.toml`)

- [ ] **Step 1: `palette/saudad.toml` com a paleta inicial Luna** (rascunho; o Luciano congela na Task 7)

```toml
# char = ["#RRGGBB" ou "#RRGGBBAA", "nome"]
[colors]
y = ["#FFE38A", "amarelo-claro"]   ; Y = ["#F7C843", "amarelo-medio"]
u = ["#D9971A", "amarelo-escuro"]  ; U = ["#7A4E06", "amarelo-contorno"]
b = ["#7DB2FF", "azul-claro"]      ; B = ["#2F6FE4", "azul-medio"]
n = ["#1A47B8", "azul-escuro"]     ; N = ["#0A2366", "azul-contorno"]
g = ["#9BE07F", "verde-claro"]     ; G = ["#46B43D", "verde-medio"]
v = ["#257F28", "verde-escuro"]    ; V = ["#0E4415", "verde-contorno"]
c = ["#F5F4EF", "cinza-claro"]     ; C = ["#D6D3C8", "cinza-medio"]
x = ["#A19D90", "cinza-escuro"]    ; X = ["#45433C", "cinza-contorno"]
r = ["#FF9A7A", "vermelho-claro"]  ; R = ["#E3502E", "vermelho-medio"]
e = ["#A8301A", "vermelho-escuro"] ; E = ["#58150A", "vermelho-contorno"]
d = ["#FFE98C", "dourado-claro"]   ; D = ["#F6C531", "dourado-medio"]
f = ["#CC8D0E", "dourado-escuro"]  ; F = ["#6B4300", "dourado-contorno"]
w = ["#FFFFFF", "brilho"]
k = ["#0E1420", "tinta"]
s = ["#10142055", "sombra"]
"#" = ["#BEBEBE", "simbolico"]
```

(Em TOML real, uma chave por linha; os `;` acima são só para caber.) São 28 cores, e 4 vagas ficam livres para a fase 2.

- [ ] **Step 2: Testes que falham** em `tests/test_palette.py`:
  - `test_loads_all_chars`: `len(pal) == 29` (28 + `.`), `pal["B"].rgba == (0x2F,0x6F,0xE4,255)`, `pal["s"].rgba[3] == 0x55`;
  - `test_rejects_over_32_colors`: um TOML temporário com 33 cores levanta `ValueError` com "32";
  - `test_rejects_multichar_key_and_dot`: as chaves `"ab"` e `"."` levantam `ValueError`;
  - `test_gpl_roundtrip_names`: `to_gpl` começa com `"GIMP Palette\nName: saudad\n"` e contém `" 47 111 228\tB azul-medio"`;
  - `test_hex_has_alpha_only_for_shadow`: as linhas do `.hex` têm 6 dígitos, exceto a da sombra (`10142055`).
- [ ] **Step 3:** `pytest tests/test_palette.py -v` → FAIL (módulo inexistente).
- [ ] **Step 4:** Implementar `palette.py` com `tomllib`. `export_palette.py` escreve `palette/saudad.gpl` e `palette/saudad.hex`. O `pyproject.toml` declara `[tool.pytest.ini_options] pythonpath = ["tools"]`. O `.gitignore` contém `dist/`, `__pycache__/` e `.pytest_cache/`.
- [ ] **Step 5:** `pytest tests/test_palette.py -v` → PASS. Depois `python3 tools/export_palette.py && head -3 palette/saudad.gpl` → `GIMP Palette` / `Name: saudad`.
- [ ] **Step 6: Pedir ao Luciano autorização para commits locais.** Se ele autorizar: `git add -A && git commit -m "chore: esqueleto, paleta inicial e exportação para editores"`.

### Task 2: Grade de texto e conversões PNG

**Files:**
- Create: `tools/saudad/grid.py`, `tools/grid2png.py`, `tools/png2grid.py`
- Test: `tests/test_grid.py`

**Interfaces:**
- Consumes: `load_palette`, `Color`.
- Produces:
  - `class GridError(ValueError)` com atributos `path: Path | None, line: int | None, col: int | None`
  - `read_grid(path: Path, size: int, pal) -> list[str]`: tira o `\n` final; linhas vazias e comentários (`;` no início) são proibidos
  - `grid_to_image(rows: list[str], pal, scale: int = 1) -> PIL.Image.Image` (RGBA, vizinho mais próximo)
  - `image_to_grid(img, pal) -> list[str]`
  - CLI: `grid2png.py <grid.txt> <out.png> [--scale N]`; `png2grid.py <in.png> <grid.txt>`

- [ ] **Step 1: Testes que falham:**
  - `test_read_ok`: uma grade 16×16 de `.` com um `B` em (3,2) → `rows[2][3] == "B"`;
  - `test_wrong_row_length`: a linha 5 com 15 caracteres → `GridError` com `line == 5`;
  - `test_wrong_row_count`: 15 linhas → `GridError`;
  - `test_unknown_char`: `"Q"` na linha 2, coluna 7 → `GridError` com `line == 2` e `col == 7`;
  - `test_scale_nearest`: `grid_to_image(rows, pal, scale=2).size == (32,32)` e o pixel (6,4) tem a cor de `B`;
  - `test_png_roundtrip`: `image_to_grid(grid_to_image(rows)) == rows`;
  - `test_near_color_rejected` (Review Focus 5): um PNG com `#2f6fe5` levanta `GridError` cuja mensagem contém `"#2f6fe5"` e `"B"` (a cor mais próxima por distância RGB);
  - `test_alpha_zero_any_rgb_is_transparent`: um pixel `(10,20,30,0)` vira `.`.
- [ ] **Step 2:** `pytest tests/test_grid.py -v` → FAIL.
- [ ] **Step 3:** Implementar. As linhas e colunas na mensagem são 1-based.
- [ ] **Step 4:** `pytest tests/test_grid.py -v` → PASS.
- [ ] **Step 5: Commit** (se autorizado): `feat: grade de texto e conversão PNG nos dois sentidos`.

### Task 3: Lint do repositório

**Files:**
- Create: `tools/saudad/catalog.py`, `tools/saudad/lint.py`, `tools/lint.py`, `aliases.toml` (vazio: `[aliases]` e `[symbolic]`)
- Test: `tests/test_lint.py` (repositórios falsos montados em `tmp_path`)

**Interfaces:**
- Consumes: `read_grid`, `GridError`, `load_palette`.
- Produces:
  - `CONTEXTS = {"apps":"Applications","places":"Places","devices":"Devices","status":"Status","actions":"Actions","mimetypes":"MimeTypes","categories":"Categories","emblems":"Emblems"}`
  - `COLOR_SIZES = (16,24,32,48)`
  - `SYMBOLIC_SIZES = (16,24)`
  - `@dataclass(frozen=True) class Icon: name: str; context: str; symbolic: bool; sizes: dict[int, Path]`
  - `scan(src: Path) -> list[Icon]`: o layout é `src/<size>/<ctx>/<name>.txt` e `src/symbolic/<size>/<ctx>/<name>.txt`
  - `load_aliases(path) -> tuple[dict[str,list[str]], dict[str,list[str]]]` (cor, simbólico)
  - `lint(root: Path) -> list[str]`: cada problema numa linha `"<caminho relativo>: <mensagem>"`; vazio = OK
  - CLI `tools/lint.py [root]`: imprime os problemas, exit 1 se houver

- [ ] **Step 1: Testes que falham**, um por regra:
  - `test_clean_repo_passes`: um ícone `places/folder` nos 4 tamanhos → `[]`;
  - `test_missing_size` (Review Focus 2): sem o 48 → uma linha contendo `"folder"` e `"48"`;
  - `test_symbolic_needs_16_and_24`: sem o 24 → erro;
  - `test_symbolic_only_hash`: um `B` num simbólico → erro contendo `"simbólico"`;
  - `test_bad_name`: `Folder.txt` → erro de nome;
  - `test_unknown_context`: `src/16/foo/x.txt` → erro;
  - `test_size_dir_matches_grid`: uma grade 16×16 em `src/24/` → erro com `line`;
  - `test_alias_target_missing` (Review Focus 3): `"nope" = ["x"]` → erro;
  - `test_alias_shadows_canonical` (Review Focus 3): um alias igual a um ícone existente → erro;
  - `test_alias_duplicate`: o mesmo alias em dois alvos → erro;
  - `test_symbolic_name_has_no_suffix`: uma fonte terminada em `-symbolic` → erro.
- [ ] **Step 2:** `pytest tests/test_lint.py -v` → FAIL.
- [ ] **Step 3:** Implementar `catalog.py` (`scan`, `load_aliases`) e `lint.py`.
- [ ] **Step 4:** `pytest tests/test_lint.py -v` → PASS. Depois `python3 tools/lint.py .` no repositório real (ainda sem ícones) → exit 0.
- [ ] **Step 5: Commit** (se autorizado): `feat: lint de grades, escada de tamanhos e aliases`.

### Task 4: Build do tema

**Files:**
- Create: `tools/saudad/build.py`, `tools/build.py`, `index.theme.in`
- Test: `tests/test_build.py`

**Interfaces:**
- Consumes: `scan`, `load_aliases`, `lint`, `grid_to_image`, `CONTEXTS`.
- Produces:
  - `UPSCALES = {64:(32,2), 96:(48,2), 128:(32,4), 256:(32,8)}`
  - `build(root: Path, out: Path) -> Path`:
    - roda `lint` e levanta `SystemExit(1)` com os problemas, se houver;
    - apaga `out/saudad` e o recria (Review Focus 4: idempotente);
    - retorna `out/saudad`.
  - `rects_svg(rows, size) -> str`
  - `render_index(dirs: list[DirSpec]) -> str`, com `@dataclass class DirSpec: path: str; size: int; scale: int; context: str; type: str; threshold: int | None`
  - CLI `tools/build.py [--out dist]`
- **Saídas:**
  - `NxN/<ctx>/<name>.png`;
  - `NxN@2/<ctx>/<name>.png` (imagem com o dobro de pixels);
  - `symbolic/NxN/<ctx>/<name>-symbolic.svg`;
  - symlinks relativos `<alias>.png -> <canon>.png` em todo diretório colorido onde o canônico existe, e `<alias>-symbolic.svg` para `[symbolic]`;
  - `index.theme`.
- **Chamada minha** (desvio da spec, que dizia PNG + SVG): simbólicos saem só em SVG, porque a busca prefere PNG e, se houvesse os dois, o GTK não recoloriria. O Qt renderiza SVG nativamente. A Task 7 confirma; se o Qt borrar, vira PNG em diretório separado.

- [ ] **Step 1: `index.theme.in`**: `[Icon Theme]` com os valores das Global Constraints, `Directories={directories}` e `ScaledDirectories={scaled}`. Depois vêm as seções geradas.
- [ ] **Step 2: Testes que falham** (repositório falso com `places/folder` nos 4 tamanhos, `status/network-wired` simbólico 16/24 e o alias `"folder" = ["inode-directory"]`):
  - `test_drawn_sizes`: `16x16/places/folder.png` existe com tamanho (16,16); o mesmo para 24, 32 e 48;
  - `test_upscales`: `256x256/places/folder.png` tem (256,256), e o pixel (8×i) é igual ao pixel i do de 32;
  - `test_scaled_dirs`: `16x16@2/places/folder.png` tem (32,32);
  - `test_symbolic_svg`: `symbolic/16x16/status/network-wired-symbolic.svg` contém `viewBox="0 0 16 16"`, `shape-rendering="crispEdges"` e `fill="#bebebe"`, sem `<image`;
  - `test_alias_symlink`: `16x16/places/inode-directory.png` é um symlink relativo para `folder.png`;
  - `test_index_theme`: contém `Inherits=Papirus,breeze,Adwaita,hicolor`, `[24x24/places]` com `Type=Threshold` e `Threshold=2`, `[16x16@2/places]` com `Scale=2` e `Size=16`, e todo diretório criado aparece em `Directories` ou em `ScaledDirectories`;
  - `test_idempotent` (Review Focus 4): `build` duas vezes, sem exceção e com a mesma lista de arquivos;
  - `test_refuses_on_lint_error`: com uma grade inválida, `SystemExit`.
- [ ] **Step 3:** `pytest tests/test_build.py -v` → FAIL.
- [ ] **Step 4:** Implementar. O SVG usa um `<rect>` por sequência horizontal de `#`, para ficar pequeno.
- [ ] **Step 5:** `pytest -v` (suíte toda) → PASS.
- [ ] **Step 6: Commit** (se autorizado): `feat: build do tema com ampliações, @2, simbólicos SVG, aliases e index.theme`.

### Task 5: Folha de contato, modelos de grade, instalação e Makefile

**Files:**
- Create: `tools/saudad/sheet.py`, `tools/contact_sheet.py`, `tools/make_templates.py`, `templates/` (gerado e versionado), `install.sh`, `Makefile`
- Test: `tests/test_sheet.py`, `tests/test_install.sh` (bats não está instalado, então é um shell simples chamado pelo pytest via `subprocess`)

**Interfaces:**
- Produces:
  - `contact_sheet(theme_dir: Path, out: Path) -> Path`: um PNG com uma linha por ícone; à esquerda, 16/24/32/48 em 1×; à direita, os mesmos em 4×; as metades de cima e de baixo usam o fundo `#1B2230` (vidro escuro) e `#E9EEF6` (claro); o nome do ícone vai em texto com a fonte bitmap padrão do Pillow;
  - `make_templates()`: escreve `templates/grade-{16,24,32,48}.png` em 8× com xadrez, linhas de grade e a margem da área útil das Global Constraints marcada em vermelho. O Aseprite abre esses PNG, e a paleta entra por `palette/saudad.gpl`. É uma chamada minha: a spec previa `.aseprite`, mas gerar esse binário sem o Aseprite é frágil;
  - `install.sh [--user|--system] [--dist DIR]`: copia `dist/saudad` para `~/.local/share/icons/saudad` ou `/usr/share/icons/saudad`, substituindo a instalação anterior, e roda `gtk-update-icon-cache -f -t` se ele existir. **Não altera nenhuma configuração de tema.** `--uninstall` remove;
  - Makefile: alvos `test`, `lint`, `build`, `sheet`, `templates`, `palette`, `install` (`--user`) e `uninstall`.
- [ ] **Step 1: Testes que falham:**
  - `test_sheet_size`: para 1 ícone, a imagem tem largura ≥ (16+24+32+48)×5 e duas metades com as cores de fundo esperadas no pixel (0,0) e no último;
  - `test_install_user_tmp_home`: rodar `install.sh --user` com `HOME=tmp_path` → `tmp_path/.local/share/icons/saudad/index.theme` existe; `--uninstall` remove; nenhum arquivo fora de `tmp_path/.local/share/icons` é criado.
- [ ] **Step 2:** `pytest tests/test_sheet.py -v` → FAIL. Implementar. → PASS.
- [ ] **Step 3:** `make templates && ls templates/` → 4 PNG.
- [ ] **Step 4: Commit** (se autorizado): `feat: folha de contato, modelos de grade, install.sh e Makefile`.

### Task 6: CI, licenças e documentação

**Files:**
- Create: `.github/workflows/ci.yml`, `.github/workflows/release.yml`, `.github/ISSUE_TEMPLATE/pedir-icone.yml`, `LICENSE`, `LICENSE-code`, `README.md`, `docs/GUIA-DE-ESTILO.md`, `docs/CONTRIBUINDO.md`

**Conteúdo:**
- **`ci.yml`:** em push/PR → `actions/checkout@v4`, `actions/setup-python@v5` (3.12+), `pip install pillow pytest`, `make test lint build sheet`, e `actions/upload-artifact@v4` com a folha de contato.
- **`release.yml`:** em tag `v*` → mesmos passos, `tar -cJf saudad-${tag}.tar.xz -C dist saudad` e `softprops/action-gh-release@v2` com o tar e a folha. Nada roda até existir remote, então este passo não publica nada.
- **`LICENSE`:**
  - cabeçalho `SPDX-License-Identifier: CC-BY-SA-4.0` e o link https://creativecommons.org/licenses/by-sa/4.0/legalcode;
  - o texto integral entra antes da primeira release, num download que depende de autorização do Luciano;
  - inclui a ressalva sobre arte gerada por IA, copiada da spec, seção 5, item 6.
- **`LICENSE-code`:** MIT, `Copyright (c) 2026 Luciano Rodrigues`.
- **`GUIA-DE-ESTILO.md`:** a seção 6 da spec, mais a tabela de caracteres da paleta (gerada por `export_palette.py --markdown`, que se acrescenta a esse script).
- **`CONTRIBUINDO.md`:** layout de `src/`, `make` alvos, checklist de PR (escada completa, lint verde, folha de contato, nada de logo de marca), ida e volta com o Aseprite (`grid2png` / `png2grid`).
- **`README.md`:**
  - o que é e a folha de contato;
  - instalação (`make install`);
  - ativação manual (GTK `gsettings set org.gnome.desktop.interface icon-theme saudad`, qt6ct, Quickshell `//@ pragma IconTheme saudad`);
  - aviso de escala inteira e licença.

- [ ] **Step 1:** Escrever os arquivos.
- [ ] **Step 2:** `python3 -c "import yaml,sys;[yaml.safe_load(open(f)) for f in sys.argv[1:]]" .github/workflows/*.yml .github/ISSUE_TEMPLATE/*.yml` → sem erro. Se `yaml` faltar, usar `python3 -m json.tool` não serve; nesse caso, só revisão visual, anotada no relatório.
- [ ] **Step 3: Commit** (se autorizado): `docs: CI, licenças, guia de estilo e contribuição`.

### Task 7: Cinco ícones de prova e validação do pipeline

**Files:**
- Create (todos em 16/24/32/48):
  - `src/{16,24,32,48}/places/folder.txt`
  - `src/…/apps/utilities-terminal.txt`
  - `src/…/apps/web-browser.txt`
  - `src/…/status/battery-good.txt`
  - `src/…/status/network-wireless-signal-excellent.txt`
- Create (simbólicos 16/24): `src/symbolic/{16,24}/status/{battery-good,network-wireless-signal-excellent}.txt`
- Modify: `aliases.toml`: `"utilities-terminal" = ["org.gnome.Ptyxis","kitty","com.system76.CosmicTerm","org.gnome.Terminal","org.kde.konsole"]`, `"web-browser" = ["firefox","app.zen_browser.zen","google-chrome","vivaldi"]`, `"folder" = ["inode-directory"]`
- Create: `tests/integration/gtk_lookup.py`, `tests/integration/qs-preview/shell.qml`

**Desenho** (Claude, à mão, seguindo a seção 6 da spec):
- cada tamanho é redesenhado, não reduzido;
- contorno de 1px com o tom `*-contorno` da própria cor;
- luz de cima à esquerda;
- sombra `s` só em 32 e 48;
- respeitar a área útil.

- [ ] **Step 1:** Desenhar as grades; `make lint` → exit 0.
- [ ] **Step 2:** `make build sheet` → gera `dist/contact-sheet.png`. Abrir a imagem e conferir: nenhum ícone fora da área útil, silhuetas reconhecíveis em 16 e mesma família visual nos 4 tamanhos. Corrigir até ficar coerente.
- [ ] **Step 3: Instalar sem ativar:** `make install` → `~/.local/share/icons/saudad/index.theme` existe. `gsettings get org.gnome.desktop.interface icon-theme` continua `'WhiteSur-dark'`.
- [ ] **Step 4: Busca no GTK, sem ativar.** `tests/integration/gtk_lookup.py` cria um `Gtk.IconTheme`, `set_custom_theme("saudad")` e imprime o arquivo escolhido para cada (nome, tamanho). Rodar `python3 tests/integration/gtk_lookup.py`. Esperado:
  - `folder@16` → `…/saudad/16x16/places/folder.png`;
  - `folder@22` → `…/24x24/places/folder.png` (Threshold);
  - `folder@48` → `…/48x48/…`;
  - `folder@256` → `…/256x256/…`;
  - `kitty@32` → um symlink para `utilities-terminal.png` em `32x32`;
  - `network-wireless-signal-excellent-symbolic@16` → `…/symbolic/16x16/status/…svg`;
  - `org.gnome.Nautilus@48` → um arquivo do Papirus (herança funcionando);
  - `nao-existe-xyz@16` → `None`.
  - Registrar a saída no relatório. Se `folder@22` não cair no 24, anotar como achado (a spec manda desenhar o 22).
- [ ] **Step 5: Prévia no Qt/Quickshell, sem tocar no grootshell.**
  - `tests/integration/qs-preview/shell.qml`:
    - `//@ pragma IconTheme saudad`;
    - uma `FloatingWindow` 640×360 com fundo `#1B2230`;
    - uma linha de `IconImage` com `source: Quickshell.iconPath(name)` para os 5 nomes, mais `kitty` e `org.gnome.Nautilus`, em 16, 24, 32 e 48.
  - Rodar `qs -p tests/integration/qs-preview` em segundo plano e pedir ao Luciano um print, ou capturar com `grim -g` se ele autorizar. Fechar a janela depois.
  - Verificar se os simbólicos SVG saem nítidos em 16/24. Se não, abrir uma issue local em `docs/achados-fase-0.md`.
- [ ] **Step 6: Apresentar ao Luciano a folha de contato e a prévia do Quickshell** e pedir:
  - (a) o congelamento da paleta, com a lista de mudanças, se houver;
  - (b) a aprovação dos 5 ícones como referência de estilo.
  - Aplicar as mudanças e repetir os passos 1 e 2 até ele aprovar.
- [ ] **Step 7: Commit** (se autorizado): `feat(icons): cinco ícones de prova e validação da Fase 0`.

### Task 8: Aseprite (para o Luciano revisar e corrigir)

Ele autorizou instalar. Construir do código-fonte é permitido pela licença do Aseprite, só para uso pessoal.

- [ ] **Step 1:** Perguntar ao Luciano: compilar do código-fonte (de graça, cerca de 20-40 min e pacotes de build via `sudo dnf`, que ele mesmo roda) ou comprar na Steam ou no itch.io (ele compra). Se ele escolher comprar, encerrar a task.
- [ ] **Step 2: Compilar.** Mostrar ao Luciano o comando `sudo dnf install -y gcc-c++ clang cmake ninja-build libX11-devel libXcursor-devel libXi-devel mesa-libGL-devel fontconfig-devel` para ele rodar. Depois, em `~/.local/src/aseprite`:
  - `git clone --recursive https://github.com/aseprite/aseprite.git` (tag estável mais recente);
  - Skia prebuilt correspondente das releases de `aseprite/skia`, cujo nome a INSTALL.md da tag indica;
  - `cmake -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DLAF_BACKEND=skia …`;
  - `ninja aseprite`.
  - Tudo em segundo plano. Instalar o binário em `~/.local/bin/aseprite`.
- [ ] **Step 3:** `aseprite --version` → imprime a versão. Abrir `templates/grade-16.png` e carregar `palette/saudad.gpl` para confirmar a ida e volta: exportar um ícone com `tools/grid2png.py`, editar um pixel no Aseprite, voltar com `tools/png2grid.py` e conferir `git diff` (um caractere mudou).
