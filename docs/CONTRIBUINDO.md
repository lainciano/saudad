# Contribuindo com o saudad

## Onde ficam os ícones

```
src/<tamanho>/<contexto>/<nome>.txt            ícones coloridos (16, 24, 32, 48)
src/symbolic/<tamanho>/<contexto>/<nome>.txt   simbólicos (16, 24), sem o sufixo -symbolic
aliases.toml                                   nome desenhado → outros nomes (.desktop, classe da janela, id Flatpak)
```

Cada `.txt` é uma grade: uma linha por linha de pixels e um caractere da paleta por pixel (`.` é transparente). Os contextos válidos são `apps`, `places`, `devices`, `status`, `actions`, `mimetypes`, `categories` e `emblems`.

## Comandos

| Comando | O que faz |
|---|---|
| `make test` | testes das ferramentas |
| `make lint` | valida grades, escada de tamanhos e aliases |
| `make build` | gera `dist/saudad` |
| `make sheet` | gera `dist/contact-sheet.png` |
| `make install` | instala em `~/.local/share/icons` sem ativar |

## Editar no Aseprite

```bash
python3 tools/grid2png.py src/16/places/folder.txt /tmp/folder.png
# edite /tmp/folder.png com a paleta palette/saudad.gpl carregada
python3 tools/png2grid.py /tmp/folder.png src/16/places/folder.txt
```

O `png2grid` recusa qualquer cor fora da paleta e mostra a mais próxima.

## Checklist do PR

- [ ] Escada completa: 16, 24, 32 e 48 (simbólicos: 16 e 24)
- [ ] `make lint` verde
- [ ] Folha de contato anexada
- [ ] Nenhum logo de marca nem arte de terceiros
- [ ] Você concorda em licenciar a arte sob CC BY-SA 4.0
