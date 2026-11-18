# saudad

Tema de ícones em pixel art com a nostalgia do Windows XP, para Linux (GTK, Qt/KDE, Quickshell e qualquer ambiente que siga a especificação freedesktop).

> Em construção (Fase 0). Ainda não há release.

## Instalar

```bash
make install          # copia para ~/.local/share/icons/saudad sem ativar
```

Depois, ative onde quiser:

```bash
gsettings set org.gnome.desktop.interface icon-theme saudad   # GTK
```

- **Qt/KDE:** `icon_theme=saudad` no `qt6ct.conf`, ou nas Configurações do KDE.
- **Quickshell:** `//@ pragma IconTheme saudad` no `shell.qml`.

## Escala

Pixel art só fica nítida em escala inteira (100%, 200%). Em 125% ou 150%, os ícones borram, e nenhum tema resolve isso.

## Licença

- Arte: CC BY-SA 4.0 (veja `LICENSE`).
- Ferramentas: MIT (veja `LICENSE-code`).

Para contribuir, veja `docs/CONTRIBUINDO.md` e `docs/GUIA-DE-ESTILO.md`.
