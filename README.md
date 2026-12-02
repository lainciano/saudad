# saudad

Tema de ícones em pixel art com a nostalgia do Windows XP (estilo Luna), para Linux: GTK, Qt/KDE, Quickshell e qualquer ambiente que siga a especificação freedesktop.

![Prévia dos ícones](docs/previa.png)

Cada ícone colorido é desenhado à mão em quatro grades próprias (16, 24, 32 e 48 px), com cantos sempre arredondados e uma paleta congelada de 28 cores. Os tamanhos maiores (64 a 256 px e as variantes @2) saem por ampliação em escala inteira. Os ícones de status e ação têm versões simbólicas em 16 e 24 px.

## O que tem

- Status e ações: rede, áudio, bateria, brilho, Bluetooth, armazenamento, periféricos, clima e mais, em versões simbólicas e coloridas.
- Lugares e tipos de arquivo: pastas, lixeira, documentos, PDF, imagem, áudio, pacotes.
- Apps genéricos e dispositivos: navegador, terminal, editor, gerenciador de arquivos, jogos, e computador, teclado, mouse, impressora, pendrive.
- Cerca de 280 apelidos (`aliases.toml`) que ligam nomes de apps comuns (Firefox, Nautilus, VLC e outros) aos ícones genéricos. O tema herda `Papirus`, `breeze`, `Adwaita` e `hicolor` para tudo que ainda não foi desenhado.

Marcas de apps e de jogos ficam fora deste pacote por causa de direitos de terceiros.

## Instalar

```bash
make install          # copia para ~/.local/share/icons/saudad, sem ativar
```

Depois, ative onde quiser:

```bash
gsettings set org.gnome.desktop.interface icon-theme saudad   # GTK
```

- **GTK 3 e 4:** `gtk-icon-theme-name=saudad` em `settings.ini`.
- **Qt/KDE:** `icon_theme=saudad` no `qt6ct.conf`, ou `Theme=saudad` em `[Icons]` do `kdeglobals`.
- **Quickshell:** `//@ pragma IconTheme saudad` no `shell.qml`.
- **Flatpak:** os apps só enxergam o tema se tiverem acesso à pasta de ícones, por exemplo com `flatpak override --user --filesystem=xdg-data/icons:ro`.

Instalação do sistema inteiro: `./install.sh --system` (precisa de permissão de escrita em `/usr/share/icons`). Para remover: `make uninstall`.

## Escala

Pixel art só fica nítida em escala inteira (100%, 200%). Em 125% ou 150%, os ícones borram, e nenhum tema resolve isso.

## Desenvolvimento

```bash
make test        # testes
make lint        # confere as grades, a paleta e as regras de estilo
make build       # gera dist/saudad
make sheet       # folha de contato em dist/
```

As fontes são grades de texto, uma por ícone e tamanho, em `src/<tamanho>/<contexto>/<nome>.txt`, com um caractere de paleta por pixel. Veja `docs/GUIA-DE-ESTILO.md` e `docs/CONTRIBUINDO.md`.

## Licença

- Arte: CC BY-SA 4.0, texto completo em `LICENSE`. Os ícones foram desenhados pelo Claude (IA) sob a direção de arte e as correções de Luciano Rodrigues; a ressalva sobre direito autoral de arte gerada por IA está no `LICENSE`.
- Ferramentas: MIT, em `LICENSE-code`.
