# Achados da Fase 0

Validação feita em 2026-11-17, com o tema instalado em `~/.local/share/icons/saudad` e **sem ativá-lo** (gsettings continuou `WhiteSur-dark`).

## GTK (`tests/integration/gtk_lookup.py`)
- `folder@16/48/256` → o arquivo do mesmo tamanho. ✔
- `folder@22` → `24x24/places/folder.png` (o `Threshold=2` cobre o 22). ✔ Não é preciso desenhar o 22.
- `kitty@32` → symlink do saudad para `utilities-terminal` (depois de cadastrar o alias). ✔
- `org.gnome.Nautilus@48` → arquivo do Papirus (herança funcionando). ✔
- `nao-existe-xyz@16` → nenhum. ✔
- Simbólicos → o SVG do saudad. ✔

## Quickshell (`tests/integration/qs-preview`, janela descartável)
- `Quickshell.iconPath` encontra os ícones do saudad em 16/24/32/48, os aliases (`kitty`, `firefox`) e a herança (Nautilus vem do Papirus). ✔
- **Os simbólicos não são recoloridos no Qt:** aparecem no cinza `#bebebe` do arquivo. Para o grootshell, o `Icon.qml` precisará de recolor próprio (por exemplo `MultiEffect` ou `ColorOverlay`) quando a troca for aprovada.

## Não verificado
- Recolor dos simbólicos pelo GTK com um tema ativo (só a busca foi testada).
- Dolphin e Nautilus com o tema ativado.
- Qt com `Threshold` de 22px fora do Quickshell.
- Os 4 tamanhos foram desenhados com um gerador descartável de formas; o 16px da bateria e os continentes do globo merecem redesenho à mão.

## Fechamento da Fase 0 (2026-11-18)
- Paleta v1 congelada (28 cores) e estilo dos 5 ícones de prova aprovado pelo Luciano, depois da revisão visual (Opus) e da rodada de correção (e1e5afc).
- Ciclo Aseprite verificado em modo headless (grid2png → edição → png2grid, diff de 1 linha; cor fora da paleta recusada). Interface gráfica ainda não testada.
- Não verificado: GTK/Qt com o tema ativo (Nautilus, Dolphin), Flatpak, recolor de simbólicos.
- Próximo: Fase 1 (cerca de 60 ícones simbólicos e de status para a shell). Nada aplicado no sistema.

## Fase 1: pílulas coloridas (2026-11-19)
- 82 ícones de status/ação em pílula Luna (16/24/32/48), com glifo reamostrado do simbólico (`tools/make_pills.py`, `saudad/pills.py`). Ficam sem versão colorida só setas, chevrons, fechar, mais/menos e check (continuam simbólicos).
- Os de 16 px foram redesenhados à mão (glifo 10×10); 24/32/48 são a base gerada e precisam de retoque no Aseprite onde a reamostragem ficou fraca (sinais, links, VPN).
- Cores: azul = rede/áudio/sistema, verde = bateria/mídia, amarelo = clima/aviso, dourado = notificação/multimídia, vermelho = erro/desligar/apagar, cinza = estados desativados.
